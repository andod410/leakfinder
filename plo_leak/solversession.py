"""2.90 (Andreas 2026-12-03): preflop mot solvern per session.

"Jag vill att alla händer benchas mot solverns öppningsrange/% så att vi kan diskutera det efter varje session."

Bygger på solverfacit.build (D): ett beslut per rad med solverns frekvens [fold, syn, höj] för handens grupp.

* Tabell per läge: din fördelning i passet, solverns snitt för just de händer du fick i passet och ditt eget
  snitt i hela urvalet.
* Avvikelser i passet: spelade händer som solvern spelar handlingen < 10 % (klart fel < 1 %) och foldade händer
  som solvern spelar > 70 %.
* Blandning per handgrupp: för grupper med minst MIX_MIN beslut i ett läge (hela urvalet) jämförs din fördelning
  med solverns snitt. En blandad strategi (t.ex. 3-bet 10 % / syn 90 %) går inte att bedöma hand för hand –
  varje enskilt beslut kan vara "ok" fast du alltid väljer samma handling.
* Historik per vecka.

Solvern jämförs per handgrupp (snittfrekvens i gruppen), inte hand för hand. Resultat mot fold = handens all-in EV
i bb plus det som var insatt före beslutet (samma mått som solverfacit och Solver-sidan).
"""
from __future__ import annotations

import numpy as np

from .solvergroups import ALL_NODES, EXTRA_NODES, NODE_LABEL, OPEN_NODES

PLAY_DEV = 10.0     # spelad hand som solvern spelar handlingen < 10 % = avvikelse
FEL = 1.0           # < 1 % = klart fel (samma gräns som solverfacit)
FOLD_DEV = 70.0     # foldad hand som solvern spelar (syn + höj) > 70 % = avvikelse
MIX_MIN = 20        # minsta antal beslut i en grupp för blandningsjämförelsen
MIX_MARGIN = 10.0   # flagga när ditt 95 %-intervall ligger helt utanför solverns snitt ± så många procentenheter
MIX_DAYS = 60       # blandningen räknas på de senaste så många dagarna före passets slut


def act_names(nd: str) -> tuple:
    """Namn på handlingarna 0/1/2 i läget."""
    if nd in OPEN_NODES:
        return ("fold", "limp", "öppna")
    if nd in EXTRA_NODES:
        return ("fold", "syn", "höj")
    return ("fold", "syn", "3-bet")


def _window(D, t0: int, t1: int, parts=None) -> np.ndarray:
    ts = D["ts"]
    if parts:
        m = np.zeros(len(ts), bool)
        for a, b in parts:
            m |= (ts >= int(a)) & (ts <= int(b))
        return m
    return (ts >= int(t0)) & (ts <= int(t1))


def _dist(act: np.ndarray) -> list:
    n = len(act)
    return [100.0 * float((act == a).sum()) / n if n else 0.0 for a in range(3)]


def deviation_masks(D) -> tuple:
    """(spelad avvikelse, klart fel, foldad avvikelse) för alla rader i D.

    Klart fel = solvern gör din handling < 1 % – spelad ELLER foldad, samma definition som solverfacit
    ("Preflop mot solvern: X klara fel" överst i sessionsfilen). En fold där solvern foldar < 1 % spelar
    handen > 99 % och är alltså också en foldad avvikelse."""
    act, sf = D["act"], D["sf"]
    s_act = sf[np.arange(len(act)), act]
    played = act > 0
    pdev = played & (s_act < PLAY_DEV)
    pfel = s_act < FEL
    fdev = (act == 0) & ((100.0 - sf[:, 0]) > FOLD_DEV)
    return pdev, pfel, fdev


def wilson(k: int, n: int, z: float = 1.96) -> tuple:
    """95 %-intervall (Wilson) för en andel k/n, i procent."""
    if n <= 0:
        return (0.0, 100.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (100.0 * max(0.0, c - h), 100.0 * min(1.0, c + h))


def mix_table(D, keys=None, since: int | None = None, until: int | None = None) -> list:
    """Blandning per (läge, grupp) där grupp = den grövre nivån (par/färger · struktur, D["g2"]); de fina grupperna
    (422 per läge) når sällan MIX_MIN beslut. keys = mängd (nodindex, grupp) att begränsa till (None = alla).
    since/until = tidsfönster (ts). Solverns siffra = snittet av solverns frekvens för just de händer du fick.

    Flagga: ditt 95 %-intervall (Wilson) för någon handling ligger helt utanför solverns snitt ± MIX_MARGIN
    procentenheter. Det tar hänsyn till antalet beslut (brus vid litet n, säkra skillnader vid stort n)."""
    node, act, sf = D["node"], D["act"], D["sf"]
    lab = D.get("g2")
    if lab is None:
        lab = D["lab"]
    ts = D["ts"]
    idx = {}
    for k in range(len(act)):
        g = lab[k]
        if not g:
            continue
        if since is not None and ts[k] < since:
            continue
        if until is not None and ts[k] > until:
            continue
        key = (int(node[k]), g)
        if keys is not None and key not in keys:
            continue
        idx.setdefault(key, []).append(k)
    rows = []
    for (ni, g), ks in idx.items():
        if len(ks) < MIX_MIN:
            continue
        ks = np.asarray(ks)
        n = len(ks)
        du = _dist(act[ks])
        so = [float(x) for x in sf[ks].mean(0)]
        ci = [wilson(int((act[ks] == a).sum()), n) for a in range(3)]
        out = [ci[a][0] > so[a] + MIX_MARGIN or ci[a][1] < so[a] - MIX_MARGIN for a in range(3)]
        diff = [du[a] - so[a] for a in range(3)]
        big = max(range(3), key=lambda a: (out[a], round(abs(diff[a]), 6), diff[a] > 0))   # lika stor: visa det du gör för ofta
        nd = ALL_NODES[ni]
        rows.append({"node": nd, "label": NODE_LABEL.get(nd, nd), "group": g, "n": n, "du": du, "sol": so,
                     "ci": ci, "names": act_names(nd), "maxdiff": float(abs(diff[big])), "maxact": act_names(nd)[big],
                     "maxsign": "" if round(abs(diff[big])) == 0 else ("+" if diff[big] > 0 else "−"),
                     "lo": ci[big][0], "hi": ci[big][1], "flag": any(out)})
    rows.sort(key=lambda r: (not r["flag"], -r["maxdiff"]))
    return rows


def _hand_ts(st, t0: int, t1: int) -> np.ndarray:
    """Tidsstämplar för händerna i urvalet med t0 <= ts < t1."""
    ts = st.ft.H["ts"]
    m = (ts >= t0) & (ts < t1)
    if getattr(st, "mask", None) is not None:
        m &= st.mask
    return ts[m]


def weekly(st, D, weeks: int = 8) -> list:
    """Avvikelser och klara fel per 100 händer, och resultat mot fold för spelade avvikelser, per 7 dygn bakåt från
    sista beslutet. Veckor med händer men utan solverbeslut visas med 0. Etiketten visar första och sista hand i
    fönstret (en ofullständig vecka syns alltså)."""
    from .facts import dt_of
    if D is None or not len(D["ts"]):
        return []
    pdev, pfel, fdev = deviation_masks(D)
    ts = D["ts"]
    last = int(ts.max())
    out = []
    for w in range(weeks - 1, -1, -1):
        lo, hi = last - (w + 1) * 7 * 86400, last - w * 7 * 86400   # fönstret (lo, hi]
        hts = _hand_ts(st, lo + 1, hi + 1)
        if not len(hts):
            continue
        m = (ts > lo) & (ts <= hi)
        nh = len(hts)
        d = D["delta"][m & pdev]
        dev = int((m & (pdev | fdev)).sum())
        fel = int((m & pfel).sum())
        out.append({"from": dt_of(int(hts.min())).strftime("%d/%m"), "to": dt_of(int(hts.max())).strftime("%d/%m"),
                    "hands": nh, "n": int(m.sum()), "dev": dev, "fel": fel,
                    "dev100": 100.0 * dev / nh, "fel100": 100.0 * fel / nh, "res": float(np.nansum(d))})
    return out


def _sum_ci(x: np.ndarray) -> float | None:
    """95 %-felmarginal för en summa av oberoende händer: 1,96 · s · √n."""
    x = x[np.isfinite(x)]
    if len(x) < 2:
        return None
    return float(1.96 * np.std(x, ddof=1) * np.sqrt(len(x)))


def _cards_txt(cards) -> str:
    """Korten i fyrfärg (samma som sessionsfilen)."""
    try:
        from .sessionfile import _cards
        return _cards(cards)
    except Exception:
        return ""


def session_report(st, D, t0: int, t1: int, parts=None) -> dict | None:
    """Allt för passet. None om solverfacit saknas."""
    from .facts import decode_cards
    if D is None or not len(D["hidx"]):
        return None
    m = _window(D, t0, t1, parts)
    if not m.any():
        return {"n": 0, "nodes": [], "devs": [], "mix": [], "weeks": weekly(st, D)}
    node, act, sf, delta = D["node"], D["act"], D["sf"], D["delta"]
    H = st.ft.H
    nodes = []
    for ni in np.unique(node[m]):
        mm = m & (node == ni)
        ma = node == ni
        nd = ALL_NODES[int(ni)]
        nodes.append({"node": nd, "label": NODE_LABEL.get(nd, nd), "names": act_names(nd), "n": int(mm.sum()),
                      "du": _dist(act[mm]), "sol": [float(x) for x in sf[mm].mean(0)],
                      "avg": _dist(act[ma]), "n_avg": int(ma.sum())})
    nodes.sort(key=lambda r: ALL_NODES.index(r["node"]))
    pdev, pfel, fdev = deviation_masks(D)
    devs = []
    for k in np.flatnonzero(m & (pdev | fdev)):
        nd = ALL_NODES[int(node[k])]
        j = int(D["hidx"][k])
        cards = decode_cards(H["hole"][j])
        devs.append({"id": str(H["id"][j]), "ts": int(D["ts"][k]), "cards": cards, "cards_txt": _cards_txt(cards),
                     "label": NODE_LABEL.get(nd, nd), "group": D["lab"][k], "sol": [float(x) for x in sf[k]],
                     "act": act_names(nd)[int(act[k])], "names": act_names(nd),
                     "kind": "fel" if pfel[k] else ("spelad" if pdev[k] else "foldad"),
                     "delta": None if not np.isfinite(delta[k]) else float(delta[k])})
    devs.sort(key=lambda d: d["ts"])
    dp = delta[m & pdev]
    g2 = D.get("g2")
    gl = g2 if g2 is not None else D["lab"]
    keys = {(int(node[k]), gl[k]) for k in np.flatnonzero(m) if gl[k]}
    t_end = int(D["ts"][m].max())
    return {"n": int(m.sum()), "nodes": nodes, "devs": devs,
            "n_play": int((m & pdev).sum()), "n_fel": int((m & pfel).sum()),
            "n_fel_play": int((m & pfel & (act > 0)).sum()), "n_fel_fold": int((m & pfel & (act == 0)).sum()),
            "n_fold": int((m & fdev).sum()),
            "res_play": float(np.nansum(dp)), "res_n": int(np.isfinite(dp).sum()), "res_ci": _sum_ci(dp),
            "mix": mix_table(D, keys, since=t_end - MIX_DAYS * 86400, until=t_end), "mix_days": MIX_DAYS,
            "weeks": weekly(st, D)}


def markdown(R: dict, cards_fn, history: bool = True) -> list:
    """Sessionsfilens avsnitt (lista av rader). history=False hoppar över veckotabellen (flera pass i samma fil)."""
    if not R:
        return []
    out = ["## Preflop mot solvern (2.90)",
           "Solvern: PLO Mastermind, GG 5-max 100 bb, öppning 3,5x, 5 % rake med tak 2 bb. Varje hand jämförs med "
           "solverns snittfrekvens för handens grupp (422 fina grupper per läge) – inte hand för hand. "
           "Triss/fyrtal på hand, straddle och limpare finns inte i solvern.", ""]
    if not R["n"]:
        return out + ["Inga beslut i solverlägena i passet.", ""]
    out += ["### Per läge (fold / syn eller limp / höj)", "| Läge | Beslut | Du i passet | Solvern (dina händer) | Ditt snitt |",
            "|---|---|---|---|---|"]
    f3 = lambda v: " / ".join(f"{x:.0f}" for x in v)
    for r in R["nodes"]:
        out.append(f"| {r['label']} | {r['n']} | {f3(r['du'])} % | {f3(r['sol'])} % | {f3(r['avg'])} % (n = {r['n_avg']}) |")
    out += ["", f"### Avvikelser i passet: {R['n_fel']} klara fel (solvern gör handlingen < 1 %: {R['n_fel_play']} spelade, "
                f"{R['n_fel_fold']} foldade) · {R['n_play']} spelade som solvern spelar < 10 % · "
                f"{R['n_fold']} foldade som solvern spelar > 70 %"]
    if R["n_play"]:
        ci = R.get("res_ci")
        out.append(f"Resultat mot fold för de spelade avvikelserna: {R['res_play']:+.1f} bb"
                   + (f" ± {ci:.0f} bb (95 %)" if ci is not None else "") + f" ({R['res_n']} händer, all-in EV). "
                   "Jämförelsen är mot fold, inte mot solverns vanligaste handling, och säger lite i ett enskilt pass – "
                   "det är frekvensen som avgör.")
    out.append("")
    if R["devs"]:
        out += ["| Hand | Kort | Läge | Grupp | Solvern f/s/h | Du | Typ | Mot fold |", "|---|---|---|---|---|---|---|---|"]
        for d in R["devs"]:
            out.append(f"| {d['id']} | {cards_fn(d['cards'])} | {d['label']} | {d['group'] or '–'} | {f3(d['sol'])} % | {d['act']} | "
                       f"{'klart fel' if d['kind'] == 'fel' else d['kind']} | {('%+.1f bb' % d['delta']) if d['delta'] is not None else '–'} |")
        out.append("")
    if R["mix"]:
        out += [f"### Blandning per handgrupp (senaste {R.get('mix_days', MIX_DAYS)} dagarna, grupper du fick i passet, minst {MIX_MIN} beslut)",
                f"Grupp = grövre nivå (par/färger · struktur). ⚠ = ditt 95 %-intervall för en handling ligger helt utanför "
                f"solverns snitt ± {MIX_MARGIN:.0f} procentenheter.",
                "| Läge | Grupp | n | Du f/s/h | Solvern f/s/h | Största skillnad (ditt 95 %-intervall) |", "|---|---|---|---|---|---|"]
        for x in R["mix"]:
            out.append(f"| {x['label']} | {x['group']} | {x['n']} | {f3(x['du'])} % | {f3(x['sol'])} % | "
                       f"{'⚠ ' if x['flag'] else ''}{x['maxact']} {x['maxsign']}{x['maxdiff']:.0f} ({x['lo']:.0f}–{x['hi']:.0f} %) |")
        out.append("")
    if history and R["weeks"]:
        out += ["### Historik per 7 dygn (hela urvalet)", "| Period | Händer | Avvikelser/100 | Klara fel/100 | Resultat spelade avvikelser |",
                "|---|---|---|---|---|"]
        for w in R["weeks"]:
            out.append(f"| {w['from']}–{w['to']} | {w['hands']} | {w['dev100']:.1f} | {w['fel100']:.1f} | {w['res']:+.1f} bb |")
        out.append("")
    return out
