"""2.91: språkpaketet."""
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from plo_leak import i18n

LANG_DIR = Path(i18n.__file__).resolve().parent / "lang"
OTHER = [c for c in i18n.CODES if c != "sv"]


@pytest.fixture
def fake_cat(monkeypatch):
    cat = {"{0} händer": "{0} hands", "Visa urvalet": "Show selection", "Analyserar …": "L'analyse …",
           "Byt mellan mörkt och ljust tema": "Switch \"dark\" and light", "Dina kort": "Your cards",
           "Resultat mot fold": "Result vs fold", "Preflop mot solvern (2.90)": "Preflop vs the solver (2.90)",
           "Läge": "Spot", "Beslut": "Decisions"}
    monkeypatch.setitem(i18n._CAT, "en", cat)
    monkeypatch.setattr(i18n, "COLLECT", None)
    i18n._MISSING.clear()
    yield cat
    i18n.set_lang("sv")


def test_languages_and_files():
    assert [c for c, _, _ in i18n.LANGS] == ["sv", "en", "de", "es", "fr", "nl"]
    for c, flag, name in i18n.LANGS:
        assert flag and name
        if c != "sv":
            assert (LANG_DIR / f"{c}.json").is_file(), c


def test_pattern_numbers_cards_ids_positions():
    pat, nums = i18n.pattern("Pott 2: OM119277749 · CO · 1 315 händer, −$199.56 och A♥️ K🔷")
    assert pat == "Pott {0}: {1} · {2} · {3} händer, {4} och {5} {6}"
    assert nums == ["2", "OM119277749", "CO", "1 315", "−$199.56", "A♥️", "K🔷"]


def test_tr_fills_numbers_and_keeps_whitespace(fake_cat):
    assert i18n.tr("  1 315 händer ", "en") == "  1 315 hands "
    assert i18n.tr("okänd text", "en") == "okänd text"
    assert "okänd text" in i18n.missing("en")
    assert i18n.tr("1 315 händer", "sv") == "1 315 händer"


def test_html_text_attributes_js_and_pre(fake_cat):
    doc = ('<button title="Byt mellan mörkt och ljust tema" onclick="b.textContent=(x?\'Analyserar …\':\'y\')">'
           'Visa urvalet</button><pre>Visa urvalet</pre><script>var s = "12 händer"; if (k === "fold") {}</script>')
    out = i18n.translate_html(doc, "en")
    assert '>Show selection</button>' in out
    assert '<pre>Visa urvalet</pre>' in out                      # handhistorik/kod orörd
    assert 'title="Switch &quot;dark&quot; and light"' in out      # citattecken i attribut skyddas
    assert "'L\\'analyse …'" in out                                # apostrof i JS-sträng skyddas
    assert '"12 hands"' in out and '"fold"' in out                 # enstaka ASCII-ord (nycklar) lämnas


def test_markdown_tables_headings_and_code(fake_cat):
    md = "## Preflop mot solvern (2.90)\n| Läge | Beslut |\n|---|---|\n```\nVisa urvalet\n```\nDina kort: A♥️ K♥️"
    out = i18n.translate_md(md, "en")
    assert out.splitlines()[0] == "## Preflop vs the solver (2.90)"
    assert out.splitlines()[1] == "| Spot | Decisions |"
    assert out.splitlines()[2] == "|---|---|"
    assert "Visa urvalet" in out.splitlines()[4]
    assert out.splitlines()[-1].startswith("Your cards: A♥️ K♥️")


def test_json_keeps_single_word_keys(fake_cat):
    d = {"kind": "fold", "txt": "12 händer", "n": 3}
    assert i18n.translate_json(d, "en") == {"kind": "fold", "txt": "12 hands", "n": 3}


def test_swedish_is_identity():
    s = '<b title="Byt">Visa urvalet</b>\n| Läge |'
    assert i18n.translate_html(s, "sv") is s and i18n.translate_md(s, "sv") is s


@pytest.mark.parametrize("code", OTHER)
def test_catalog_quality(code):
    cat = json.loads((LANG_DIR / f"{code}.json").read_text(encoding="utf-8"))["segments"]
    assert len(cat) > 2000
    for k, v in cat.items():
        assert sorted(re.findall(r"\{\d+\}", k)) == sorted(re.findall(r"\{\d+\}", v)), (k, v)
        assert sorted(re.findall(r"</?[a-zA-Z][^>]*>", k)) == sorted(re.findall(r"</?[a-zA-Z][^>]*>", v)), (k, v)
        # ord med å/ä/ö som står likadant i källan (sökvägar, filnamn, kortkommandon) är inte svensk text
        vv = v
        for w in set(re.findall(r"[\w./#-]*[åäöÅÄÖ][\w./#-]*", k)):
            vv = vv.replace(w, "")
        assert "å" not in vv.lower(), (k, v)
        if code != "de":
            assert not re.search(r"[äö]", vv.lower()), (k, v)


def test_language_switch_route_and_pages(monkeypatch, tmp_path):
    from test_v276 import _client
    from plo_leak import web, watch
    c, vid, db = _client(monkeypatch, tmp_path, "nej")
    i18n.reload()
    sv = c.get(f"/v/{vid}/oversikt").get_data(as_text=True)
    assert "Översikt" in sv
    r = c.post("/sprak", data={"lang": "en", "back": f"/v/{vid}/oversikt"})
    assert r.status_code in (302, 303)
    assert watch.load_settings(db).get("lang") == "en"
    try:
        for pg in ("oversikt", "lackor", "folj", "resultat", "sessioner", "preflop", "postflop", "rakeback"):
            html = c.get(f"/v/{vid}/{pg}").get_data(as_text=True)
            body = re.sub(r"<(script|style|pre|textarea|code)\b.*?</\1>", "", html, flags=re.S | re.I)
            body = re.sub(r"<option[^>]*>[^<]*</option>", "", body)   # språkväljaren visar språknamnen
            text = re.sub(r"<[^>]+>", " ", body)
            sw = re.findall(r"\b\w*[åäöÅÄÖ]\w*\b", text)
            assert len(sw) <= 3, (pg, sw[:20])
        assert 'lang="en"' in c.get(f"/v/{vid}/oversikt").get_data(as_text=True)
    finally:
        c.post("/sprak", data={"lang": "sv", "back": "/"})
        i18n.set_lang("sv")
    assert watch.load_settings(db).get("lang") == "sv"


def test_version():
    import plo_leak
    assert plo_leak.__version__ == "2.91"


def test_zip_readme_follows_language(monkeypatch):
    from plo_leak import i18n as I
    monkeypatch.setattr(I, "COLLECT", None)
    I.reload()
    assert I.tr("LÄS_MIG.txt", "en") == "READ_ME.txt"


@pytest.mark.parametrize("code", OTHER)
def test_zip_translates_only_texts_never_hand_history(code, monkeypatch):
    """Granskningen: handhistoriken i sessions-zippen översattes (de: 4 783 rader)."""
    from plo_leak import dataexport
    monkeypatch.setattr(i18n, "COLLECT", None)
    i18n.set_lang(code)
    try:
        hh = ("Poker Hand #OM1: PLO-6 ($0.5/$1) - 2026/12/01 10:12:06\nSeat 1: Hero ($100 in chips)\n"
              "Hero: calls $3\nHero (small blind) showed [Ah Kh] and won ($34.5) with two pair\n").encode()
        files = {"handhistorik.txt": hh, "hands.csv": "hand,par\n1,två par\n".encode(), "rules.json": b'{"a": "f\\u00e4rg"}',
                 "LÄS_MIG.txt": "Den här zip-filen".encode(), "session.md": "## Sammanfattning\n```\nHero: calls $3\n```".encode()}
        out = dataexport._translate_files(dict(files))
        assert out["handhistorik.txt"] == hh and out["hands.csv"] == files["hands.csv"] and out["rules.json"] == files["rules.json"]
        assert "Hero: calls $3" in out["session.md"].decode()
        assert i18n.tr("LÄS_MIG.txt", code) in out and i18n.tr("LÄS_MIG.txt", code) != "LÄS_MIG.txt"
        assert len(out) == len(files)
    finally:
        i18n.set_lang("sv")


def test_js_comparisons_and_regex_untouched(fake_cat):
    fake_cat.update({"väntar": "waiting", "Pågår": "Running", "Stäng": "Close", "ö": "o"})
    js = ("function esc(s){return s.replace(/[&<>\"]/g,c=>c)} // 'Stäng'\n"
          "if(x.status==='väntar'){a='Pågår'} if(k==='ö'||k==='o'){} b='Stäng';")
    out = i18n.translate_js(js, "en")
    assert "x.status==='väntar'" in out and "k==='ö'" in out and "// 'Stäng'" in out
    assert "a='Running'" in out and "b='Close'" in out
    assert "/[&<>\"]/g" in out


def test_json_single_words_are_data(fake_cat):
    fake_cat.update({"väntar": "waiting"})
    assert i18n.translate_json({"status": "väntar", "txt": "12 händer"}, "en") == {"status": "väntar", "txt": "12 hands"}


def test_template_literal_with_expressions(fake_cat):
    fake_cat.update({"Pott {0} bb": "Pot {0} bb"})
    assert i18n.translate_js("t=`Pott ${p.toFixed(1)} bb`;", "en") == "t=`Pot ${p.toFixed(1)} bb`;"
    assert i18n.translate_js("t=`<td>${n} händer</td>`;", "en") == "t=`<td>${n} hands</td>`;"


def test_numbers_unchanged_by_translation_on_real_pages(monkeypatch, tmp_path):
    from test_v276 import _client
    c, vid, db = _client(monkeypatch, tmp_path, "nej")
    i18n.reload()
    nums = lambda t: sorted(re.findall(r"\d+(?:[.,]\d+)?", re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", "", t, flags=re.S))))
    sv = {pg: nums(c.get(f"/v/{vid}/{pg}").get_data(as_text=True)) for pg in ("oversikt", "lackor", "preflop")}
    c.post("/sprak", data={"lang": "en", "back": "/"})
    try:
        for pg, n in sv.items():
            en = nums(c.get(f"/v/{vid}/{pg}").get_data(as_text=True))
            assert en == n, pg
    finally:
        c.post("/sprak", data={"lang": "sv", "back": "/"})
        i18n.set_lang("sv")


def test_nested_template_literal_not_escaped(fake_cat):
    """Granskning/provkörning: uttryck med inre template-literaler fick \\` och blev ogiltig JavaScript."""
    fake_cat.update({"Pott": "Pot"})
    js = "x=`<b>Pott</b>${a?`<i>${b}</i>`:''}`;"
    out = i18n.translate_js(js, "en")
    assert out == "x=`<b>Pot</b>${a?`<i>${b}</i>`:''}`;"


@pytest.mark.parametrize("code", OTHER)
def test_translated_pages_are_valid_javascript(code, monkeypatch, tmp_path):
    """Varje inbäddat skript ska vara giltig JavaScript även efter översättning (node --check)."""
    import shutil
    import subprocess
    import tempfile
    node = shutil.which("node")
    if not node:
        pytest.skip("node saknas")
    from test_v276 import _client
    c, vid, db = _client(monkeypatch, tmp_path, "nej")
    i18n.reload()
    c.post("/sprak", data={"lang": code, "back": "/"})
    try:
        for pg in ("oversikt", "sessioner", "hander", "resultat", "preflop"):
            html = c.get(f"/v/{vid}/{pg}").get_data(as_text=True)
            for m in re.finditer(r"<script\b([^>]*)>(.*?)</script>", html, re.S | re.I):
                if "json" in m.group(1) or not m.group(2).strip():
                    continue
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
                    f.write(m.group(2))
                r = subprocess.run([node, "--check", f.name], capture_output=True, text=True)
                assert r.returncode == 0, (code, pg, r.stderr[:400])
    finally:
        c.post("/sprak", data={"lang": "sv", "back": "/"})
        i18n.set_lang("sv")
