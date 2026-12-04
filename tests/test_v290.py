"""2.90: preflop mot solvern per session, bordet i spelordning, Timme för timme med samma kostnad som per regel,
GG-spärren aktiv igen."""
import inspect
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))


def _D(rows):
    """rows: (ts, nodindex, act, [f,s,h], lab, delta)"""
    return {"hidx": np.arange(len(rows)), "ts": np.array([r[0] for r in rows]),
            "node": np.array([r[1] for r in rows], np.int16), "act": np.array([r[2] for r in rows], np.int8),
            "sf": np.array([r[3] for r in rows], float), "lab": np.array([r[4] for r in rows], dtype=object),
            "delta": np.array([r[5] for r in rows], float)}


def test_deviation_masks_limits():
    from plo_leak import solversession as S
    D = _D([(1, 0, 2, [99.5, 0, 0.5], "g", -2.0),    # öppnar, solvern 0,5 % → spelad + klart fel
            (2, 0, 2, [91, 0, 9], "g", 1.0),          # 9 % → spelad avvikelse, inte klart fel
            (3, 0, 2, [90, 0, 10], "g", 1.0),         # 10 % → ingen avvikelse
            (4, 0, 0, [29, 0, 71], "h", np.nan),      # foldar, solvern spelar 71 % → foldad avvikelse
            (5, 0, 0, [30, 0, 70], "h", np.nan)])     # 70 % → ingen
    p, f, fo = S.deviation_masks(D)
    assert list(p) == [True, True, False, False, False]
    assert list(f) == [True, False, False, False, False]
    assert list(fo) == [False, False, False, True, False]


def test_mix_flags_always_3bet_when_solver_mixes_10_90():
    """Andreas fråga 3 dec: solvern 3-bettar 10 % och synar 90 % – du 3-bettar alltid. Varje hand är "ok",
    men blandningen ska flaggas."""
    from plo_leak import solversession as S
    from plo_leak.solvergroups import NODES
    ni = NODES.index("RC5")
    D = _D([(t, ni, 2, [0, 90, 10], "Ett par · AA", 0.0) for t in range(25)])
    p, f, fo = S.deviation_masks(D)
    assert not p.any() and not fo.any()              # inget enskilt beslut är avvikande
    M = S.mix_table(D)
    assert len(M) == 1 and M[0]["flag"] and M[0]["maxact"] == "3-bet" and M[0]["lo"] > 80
    assert abs(M[0]["du"][2] - 100) < 1e-9 and abs(M[0]["sol"][2] - 10) < 1e-9 and abs(M[0]["maxdiff"] - 90) < 1e-9
    assert S.mix_table(_D([(t, ni, 2, [0, 90, 10], "x", 0.0) for t in range(S.MIX_MIN - 1)])) == []   # för få beslut


def test_session_report_window_and_sums():
    from plo_leak import solversession as S
    D = _D([(10, 0, 2, [99.5, 0, 0.5], "g", -2.0), (20, 0, 2, [95, 0, 5], "g", -1.0), (30, 0, 0, [10, 0, 90], "h", np.nan),
            (500, 0, 2, [99.9, 0, 0.1], "g", -9.0)])                      # utanför passet
    H = {"ts": np.array([10, 20, 30, 500]), "id": np.array(["A", "B", "C", "D"], dtype=object),
         "hole": np.zeros((4, 6), np.int16)}
    st = SimpleNamespace(ft=SimpleNamespace(H=H), mask=None)
    import plo_leak.facts as F
    orig = F.decode_cards
    F.decode_cards = lambda row: []
    try:
        R = S.session_report(st, D, 0, 100)
    finally:
        F.decode_cards = orig
    assert R["n"] == 3 and R["n_play"] == 2 and R["n_fel"] == 1 and R["n_fold"] == 1
    assert abs(R["res_play"] - (-3.0)) < 1e-9 and R["res_n"] == 2
    assert [d["id"] for d in R["devs"]] == ["A", "B", "C"] and R["devs"][0]["kind"] == "fel"
    nd = R["nodes"][0]
    assert nd["n"] == 3 and abs(nd["du"][2] - 200 / 3) < 1e-9 and nd["n_avg"] == 4
    assert abs(nd["sol"][2] - (0.5 + 5 + 90) / 3) < 1e-9
    md = "\n".join(S.markdown(R, lambda c: "x"))
    assert "Preflop mot solvern" in md and "klart fel" in md and "-3.0 bb" in md


def test_session_report_parts():
    from plo_leak import solversession as S
    D = _D([(10, 0, 2, [99.5, 0, 0.5], "g", -2.0), (50, 0, 2, [99.5, 0, 0.5], "g", -2.0), (90, 0, 2, [99.5, 0, 0.5], "g", -2.0)])
    m = S._window(D, 0, 100, [(0, 20), (80, 100)])
    assert list(m) == [True, False, True]


def test_board_in_play_order():
    from plo_leak.sessionfile import _board
    b = [(10, "d"), (12, "h"), (7, "c"), (13, "c"), (6, "d")]   # OM118118031: flop T🔷 Q♥️ 7☘️, turn K☘️, river 6🔷
    assert _board(b) == "T🔷 Q♥️ 7☘️ · K☘️ · 6🔷"
    assert _board([]) == "–"
    src = inspect.getsource(__import__("plo_leak.sessionfile", fromlist=["x"])._build)
    assert "_board(h.board)" in src


def test_hour_table_uses_rule_cost():
    """1 dec: Timme för timme gav −1,2 bb men tabellen per regel −29,0 bb för samma 36 brott (krympt kostnad mot
    regelns kostnad). session_hours ska använda regelns kostnad."""
    from plo_leak import fatigue
    assert "careful=False" in inspect.getsource(fatigue.session_hours)
    assert "careful_costs(rules, pre, vi) if careful else" in inspect.getsource(fatigue._breaks)


def test_gg_block_active():
    from plo_leak import ggguard, web
    assert ggguard.ASK_ON_START is False
    assert "ggguard.start(kill=True)" in inspect.getsource(web.main)
    ggguard.reset_for_tests()
    import builtins
    asked = []
    orig = builtins.input
    builtins.input = lambda q="": asked.append(q) or "j"
    try:
        assert ggguard.refuse_if_gg(lambda: "ja") is True and not asked   # ingen fråga, vägrar starta
    finally:
        builtins.input = orig
    ggguard.reset_for_tests()


def test_session_page_and_file_show_solver_section(monkeypatch, tmp_path):
    import json
    import re
    from plo_leak import solverref, solverfacit
    from test_v276 import _fake_raw, _client
    monkeypatch.setattr(solverfacit, "MIN_BESLUT_LAGE", 5)
    for gg, want in (("nej", True), ("ja", False)):
        (tmp_path / gg).mkdir()
        c, vid, db = _client(monkeypatch, tmp_path / gg, gg)
        from plo_leak import web
        from plo_leak.sessions import session_table
        C = web.VIEWS[vid]["C"]
        C["sessions"] = session_table(C["st"], None)
        solverref.save_upload(db, json.dumps(_fake_raw()).encode())
        keys = re.findall(r'class="spick" value="(\d+)"', c.get(f"/v/{vid}/sessioner").get_data(as_text=True))
        assert keys
        found = False
        for k in keys:
            html = c.get(f"/v/{vid}/sessioner?s={k}").get_data(as_text=True)
            md = c.get(f"/v/{vid}/sessionsfil?s={k}").get_data(as_text=True)
            if "Preflop mot solvern</b>" in html:
                found = True
                assert "## Preflop mot solvern (2.90)" in md
                break
        assert found is want, gg


def test_hour_table_sums_to_session_cost_on_real_hands():
    """Timme för timme summerar till samma kostnad och antal brott som sessionen (regelns kostnad, inte den krympta)."""
    from plo_leak.aggregate import build_stats
    from plo_leak.facts import extract
    from plo_leak.fatigue import session_hours
    from plo_leak.sessions import session_table
    from test_core import _real_hands
    hs, hero = _real_hands()
    ft = extract(hs, hero)
    st = build_stats(ft, np.ones(ft.n, bool), hero, {h.id: h for h in hs}.get)
    doc = {"rules": [{"id": "nut|alla|0", "type": "nut", "pos": "alla", "positions": ["HJ", "CO", "BTN", "SB", "BB"],
                      "nut": "0 nöt-egenskaper", "cost": -1.0, "careful": -0.1, "title": "folda 0", "why": "",
                      "level": "bekräftad"}]}
    S = session_table(st, doc)["sessions"]
    assert sum(s["dev"] for s in S) > 0
    for s in S:
        rows = session_hours(st, doc, s["t0"], s["t1"])
        assert sum(x["brk"] for x in rows) == s["dev"], s["start"]
        assert abs(sum(x["cost"] for x in rows) - s["exp_cost"]) < 1e-9, s["start"]


def test_version():
    import plo_leak
    assert tuple(int(x) for x in plo_leak.__version__.split(".")) >= (2, 90)



def test_clear_error_includes_folds_like_solverfacit():
    """Granskningen 3 dec: AAKK foldad i SB där solvern foldar 0 % räknades som klart fel överst men "foldad" i
    det nya avsnittet. Samma definition nu: solvern gör handlingen < 1 %, spelad eller foldad."""
    from plo_leak import solversession as S
    D = _D([(1, 0, 0, [0, 6, 94], "g", np.nan), (2, 0, 2, [99.5, 0, 0.5], "g", -1.0), (3, 0, 0, [20, 0, 80], "g", np.nan)])
    p, f, fo = S.deviation_masks(D)
    assert list(f) == [True, True, False] and list(fo) == [True, False, True]
    st = SimpleNamespace(ft=SimpleNamespace(H={"ts": np.array([1, 2, 3]), "id": np.array(list("ABC"), dtype=object),
                                               "hole": np.zeros((3, 6), np.int16)}), mask=None)
    import plo_leak.facts as F
    orig, F.decode_cards = F.decode_cards, (lambda row: [])
    try:
        R = S.session_report(st, D, 0, 10)
    finally:
        F.decode_cards = orig
    assert R["n_fel"] == 2 and R["n_fel_play"] == 1 and R["n_fel_fold"] == 1 and R["devs"][0]["kind"] == "fel"
    D2 = {"act": D["act"], "sf": D["sf"]}
    from plo_leak.solverfacit import FEL
    s_act = D["sf"][np.arange(3), D["act"]]
    assert list(s_act < FEL) == list(f)


def test_mix_wilson_flag_scales_with_n():
    from plo_leak import solversession as S
    ni = 4
    # n = 200, du 3-bettar 35 % mot solverns 10 % (25 procentenheter): säker skillnad → flagga
    rows = [(t, ni, 2 if t < 70 else 1, [0, 90, 10], "g", 0.0) for t in range(200)]
    assert S.mix_table(_D(rows))[0]["flag"]
    # n = 20, 6 av 20 3-bet (30 %) mot 10 %: intervallet når ner under 20 → ingen flagga
    rows = [(t, ni, 2 if t < 6 else 1, [0, 90, 10], "g", 0.0) for t in range(20)]
    assert not S.mix_table(_D(rows))[0]["flag"]
    lo, hi = S.wilson(6, 20)
    assert lo < 20 < hi
    # tidsfönster
    assert S.mix_table(_D(rows), since=100) == []


def test_weekly_shows_weeks_without_decisions_and_partial_labels():
    from plo_leak import solversession as S
    from plo_leak.facts import ts_of
    from datetime import datetime
    t_last = ts_of(datetime(2026, 12, 2, 4, 0))
    hand_ts = np.array([t_last - 10 * 86400, t_last - 9 * 86400, t_last - 86400, t_last])
    st = SimpleNamespace(ft=SimpleNamespace(H={"ts": hand_ts}), mask=None)
    D = _D([(int(t_last), 0, 2, [99.5, 0, 0.5], "g", -1.0)])
    W = S.weekly(st, D)
    assert len(W) == 2 and W[0]["n"] == 0 and W[0]["dev"] == 0 and W[0]["hands"] == 2
    assert W[1]["hands"] == 2 and W[1]["fel"] == 1 and W[1]["to"] == "02/12"


def test_session_without_decisions():
    from plo_leak import solversession as S
    D = _D([(500, 0, 2, [99.5, 0, 0.5], "g", -1.0)])
    st = SimpleNamespace(ft=SimpleNamespace(H={"ts": np.array([10, 500])}), mask=None)
    R = S.session_report(st, D, 0, 100)
    assert R["n"] == 0 and "Inga beslut" in "\n".join(S.markdown(R, str))


def test_kill_children():
    import multiprocessing as mp
    import time
    from plo_leak import ggguard
    p = mp.get_context("spawn").Process(target=time.sleep, args=(30,))
    p.start()
    assert p.is_alive()
    assert ggguard._kill_children() >= 1
    p.join(timeout=5)
    assert not p.is_alive()


def test_cli_starts_guard_and_board_run_twice_note():
    from plo_leak import cli, sessionfile
    assert "ggguard.start()" in inspect.getsource(cli.main)
    assert "run_twice" in inspect.getsource(sessionfile._build)
