"""2.91: språkpaket (Andreas 2026-11-23/24 och 2026-12-03: "Allting i hela programmet ska alltid följa språkvalet").

Programmet skrivs på svenska. Allt som lämnar programmet (HTML-sidor med inbäddad JavaScript, JSON till sidorna,
sessionsfilen, djupanalysens filer, exporter) översätts efteråt, segment för segment, med en katalog per språk:
`plo_leak/lang/<kod>.json` = {"segments": {svensk text: översättning}}.

* Ett segment är en textnod i HTML, ett attribut som visas (title, placeholder, aria-label, alt), en strängliteral i
  JavaScript eller en cell/del av en rad i Markdown/text.
* Tal byts mot platshållare innan uppslaget: "1 315 händer" → "{0} händer" → "{0} hands" → "1 315 hands". Talen
  själva ändras aldrig (samma siffror i alla språk).
* Saknas ett segment i katalogen visas den svenska texten och segmentet loggas i `missing()` (för tester och
  nästa katalogversion).
* Svenska är källan: i svenskt läge görs ingenting (utdata exakt som före 2.91).
* Ett nytt språk = en ny fil i lang/ och en rad i LANGS – ingen annan kodändring.
"""
from __future__ import annotations

import html as _html
import json
import re
import threading
from pathlib import Path

LANGS = [("sv", "🇸🇪", "Svenska"), ("en", "🇬🇧", "English"), ("de", "🇩🇪", "Deutsch"),
         ("es", "🇪🇸", "Español"), ("fr", "🇫🇷", "Français"), ("nl", "🇳🇱", "Nederlands")]
CODES = [c for c, _, _ in LANGS]
DEFAULT = "sv"
LANG_DIR = Path(__file__).resolve().parent / "lang"

_CAT: dict = {}
_LOCK = threading.Lock()
_MISSING: dict = {}          # språk -> {segment: antal}
COLLECT: set | None = None   # sätts till set() för att samla segment (katalogbygget)
_STATE = {"lang": DEFAULT}

# Tal: tusental med mellanslag ("1 315"), decimaler med punkt eller komma, tecken, $ och unicode-minus.
# 2.91: också kort (A♥️, T🔷, 9☘️ …), hand-id (OM119178853) och positionsnamn – lika i alla språk.
_CARD = r"(?:10|[2-9TJQKA])(?:♠|♥|♦|♣|🔷|☘)\ufe0f?"
_NUM = re.compile(r"(?<![\w{])(?:PLO Mastermind|" + _CARD + r"|#?(?:OM|PS|RC|HD|TM)\d+|(?:UTG|HJ|LJ|MP|EP|CO|BTN|SB|BB)(?![a-zåäö])"
                  r"|[−+\-]?\$?(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+)(?:[.,]\d+)?)(?![\w}])")
_LETTER = re.compile(r"[A-Za-zÅÄÖåäöÉé]")


def set_lang(code: str) -> str:
    _STATE["lang"] = code if code in CODES else DEFAULT
    return _STATE["lang"]


def get_lang() -> str:
    return _STATE["lang"]


def lang_info(code: str | None = None) -> tuple:
    code = code or get_lang()
    for c in LANGS:
        if c[0] == code:
            return c
    return LANGS[0]


def catalog(code: str) -> dict:
    if code == DEFAULT:
        return {}
    with _LOCK:
        if code not in _CAT:
            p = LANG_DIR / f"{code}.json"
            try:
                _CAT[code] = json.loads(p.read_text(encoding="utf-8")).get("segments", {})
            except (OSError, ValueError):
                _CAT[code] = {}
        return _CAT[code]


def reload() -> None:
    with _LOCK:
        _CAT.clear()


def missing(code: str | None = None) -> dict:
    return dict(_MISSING.get(code or get_lang(), {}))


def pattern(seg: str) -> tuple:
    """("{0} händer", ["1 315"]) – talen ersatta med numrerade platshållare."""
    nums = []

    def rep(m):
        nums.append(m.group(0))
        return "{%d}" % (len(nums) - 1)
    return _NUM.sub(rep, seg), nums


def _fill(tpl: str, nums: list) -> str:
    def rep(m):
        i = int(m.group(1))
        return nums[i] if i < len(nums) else m.group(0)
    return re.sub(r"\{(\d+)\}", rep, tpl)


def tr(seg: str, code: str | None = None) -> str:
    """Översätt ett segment (blanktecken före och efter behålls)."""
    code = code or get_lang()
    if not seg or not _LETTER.search(seg):
        return seg
    a = len(seg) - len(seg.lstrip())
    b = len(seg.rstrip())
    core = seg[a:b]
    pat, nums = pattern(core)
    if COLLECT is not None:
        COLLECT.add(pat)
    if code == DEFAULT:
        return seg
    cat = catalog(code)
    out = cat.get(core)
    if out is None:
        t = cat.get(pat)
        if t is not None:
            out = _fill(t, nums)
    if out is None:
        m = _MISSING.setdefault(code, {})
        if pat in m or len(m) < 5000:
            m[pat] = m.get(pat, 0) + 1
        return seg
    return seg[:a] + out + seg[b:]


# ---------------------------------------------------------------- JavaScript
_NONASCII = re.compile(r"[^\x00-\x7f]")
_REGEX_BEFORE = set("(,=:[!&|?{};+-*%<>~^")
_KEY_BEFORE = re.compile(r"(?:===?|!==?|\bcase|\bin|\bincludes\(|indexOf\(|getElementById\(|querySelector(?:All)?\("
                         r"|addEventListener\(|removeEventListener\(|classList\.\w+\(|setAttribute\(|getAttribute\("
                         r"|removeAttribute\(|\.get\(|\.has\(|\.set\(|\.delete\(|localStorage\.\w+\(|dataset\[|\[)\s*$")
_KEY_AFTER = re.compile(r"^\s*(?:===?|!==?|\])")


def _scan_js(src: str, i: int = 0, stop: str | None = None):
    """Hitta strängliteraler i JavaScript (2.91, efter granskningen): kommentarer och regex-literaler hoppas över,
    template-literaler delas i fasta delar och ${…}-uttryck (som skannas rekursivt).
    Ger (typ, start, slut, citattecken) där typ är "str" (innehållet src[start:slut]) eller "tpl" (en fast del)."""
    n = len(src)
    out = []
    prev = ""            # senaste icke-blanka tecken (för att skilja regex från division)
    prev_word = ""
    depth = 0
    while i < n:
        c = src[i]
        if stop and c == "}" and depth == 0:
            return out, i
        if c in " \t\r\n":
            i += 1
            continue
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == "/" and i + 1 < n and src[i + 1] == "*":
            j = src.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if c == "/" and (prev == "" or prev in _REGEX_BEFORE or prev_word in ("return", "typeof", "case", "in", "of")):
            j = i + 1
            cls = False
            while j < n:
                d = src[j]
                if d == "\\":
                    j += 2
                    continue
                if d == "[":
                    cls = True
                elif d == "]":
                    cls = False
                elif d == "/" and not cls:
                    break
                elif d == "\n":
                    break
                j += 1
            i = j + 1
            while i < n and src[i].isalpha():
                i += 1
            prev, prev_word = "x", ""
            continue
        if c in "'\"":
            j = i + 1
            while j < n and src[j] != c:
                if src[j] == "\\":
                    j += 1
                elif src[j] == "\n":
                    break
                j += 1
            out.append(("str", i + 1, j, c))
            i = j + 1
            prev, prev_word = "x", ""
            continue
        if c == "`":
            j = i + 1
            exprs = []
            while j < n and src[j] != "`":
                if src[j] == "\\":
                    j += 2
                    continue
                if src[j] == "$" and j + 1 < n and src[j + 1] == "{":
                    e0 = j
                    _, j = _scan_js(src, j + 2, stop="}")
                    exprs.append((e0, j + 1))
                    j += 1
                    continue
                j += 1
            out.append(("tpl", i + 1, j, exprs))
            i = j + 1
            prev, prev_word = "x", ""
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        if c.isalnum() or c in "_$":
            j = i
            while j < n and (src[j].isalnum() or src[j] in "_$"):
                j += 1
            prev_word = src[i:j]
            prev = "x"
            i = j
            continue
        prev, prev_word = c, ""
        i += 1
    return out, i


def _is_key(src: str, a: int, b: int) -> bool:
    """Literal som används som nyckel/jämförelse i logiken (k==='ö', x.status==='väntar', getElementById('…'),
    {'nyckel': …}) – får aldrig översättas, annars ändras programmets beteende."""
    before = src[max(0, a - 40):a - 1]
    after = src[b + 1:b + 8]
    if _KEY_BEFORE.search(before) or _KEY_AFTER.match(after):
        return True
    if re.match(r"^\s*:(?!:)", after) and re.search(r"[{,]\s*$", before):
        return True
    return False


def _visible_js(s: str) -> bool:
    if not _LETTER.search(s):
        return False
    st = s.strip()
    if st[:1] in ".#/" or st.startswith("[") or re.search(r"=>|\bfunction\b|document\.|querySelector|^[\w-]+:[\w-]", st):
        return False
    if re.fullmatch(r"[a-z][\w-]*", st) and not _NONASCII.search(st):
        return False   # gemener utan mellanslag (css-klass, händelse, id): kod
    return True


def _js_escape(s: str, q: str) -> str:
    return s.replace("\\", "\\\\").replace(q, "\\" + q)


def translate_js(src: str, code: str | None = None, attr_quote: str | None = None) -> str:
    """Översätt synliga strängliteraler i JavaScript (inte nycklar/jämförelser, kommentarer eller regex)."""
    code = code or get_lang()
    if COLLECT is None and code == DEFAULT:
        return src
    try:
        lits, _ = _scan_js(src)
    except RecursionError:
        return src
    out = []
    pos = 0
    for kind, a, b, q in lits:
        s = src[a:b]
        if not s or not _LETTER.search(s):
            continue
        if kind == "tpl":
            new = _tr_tpl(src, a, b, q, code, attr_quote)
        else:
            if _is_key(src, a, b) or not _visible_js(s):
                continue
            new = _tr_raw_js(s, code, q, attr_quote)
        if new != s:
            out.append(src[pos:a])
            out.append(new)
            pos = b
    out.append(src[pos:])
    return "".join(out)


_SENT = 9876500


def _tr_tpl(src: str, a: int, b: int, exprs: list, code: str, attr_quote: str | None) -> str:
    """Template-literal: ${…} ersätts med tal (blir platshållare), hela texten översätts (som HTML om den har
    taggar) och uttrycken sätts tillbaka oförändrade."""
    s = src[a:b]
    parts, pos = [], a
    for k, (e0, e1) in enumerate(exprs):
        parts.append(src[pos:e0])
        parts.append(str(_SENT + k))
        pos = e1
    parts.append(src[pos:b])
    flat = "".join(parts)
    if not _LETTER.search(re.sub(r"\d+", "", flat)):
        return s
    if "<" in flat:
        t = translate_html(flat, code)
    elif _visible_js(flat) and not re.search(r"[{};]", flat):
        t = tr(flat, code)
    else:
        return s
    if t == flat:
        return s
    t = t.replace("`", "\\`")          # bara i den översatta texten – uttrycken sätts tillbaka orörda
    if attr_quote:
        t = t.replace(attr_quote, "&quot;" if attr_quote == '"' else "&#39;")
    for k, (e0, e1) in enumerate(exprs):
        t = t.replace(str(_SENT + k), src[e0:e1])
    return t


def _tr_raw_js(s: str, code: str, q: str, attr_quote: str | None) -> str:
    if "\\n" in s:   # text med radbrytningar: varje rad för sig
        return "\\n".join(_tr_raw_js(p, code, q, attr_quote) for p in s.split("\\n"))
    if "\\" in s and re.search(r"\\[^'\"`\\]", s):
        return s
    plain = s.replace("\\" + q, q).replace("\\\\", "\\")
    t = tr(plain, code)
    if t == plain:
        return s
    t = _js_escape(t, q)
    if attr_quote:
        t = t.replace(attr_quote, "&quot;" if attr_quote == '"' else "&#39;")
    return t


# ---------------------------------------------------------------- HTML
_TAG = re.compile(r"<!--.*?-->|<(script|style|pre|textarea|code)\b[^>]*>.*?</\1\s*>|<[^>]+>", re.S | re.I)
_ATTR = re.compile(r"""(\s)(title|placeholder|aria-label|alt|data-tip|data-confirm|on[a-z]+)(\s*=\s*)("([^"]*)"|'([^']*)')""", re.I)


def _tr_text(text: str, code: str) -> str:
    if not _LETTER.search(text):
        return text
    # text med entiteter: slå upp som den står (katalogen har samma form)
    return tr(text, code)


def _tr_tag(tag: str, code: str) -> str:
    if tag.startswith("<!--"):
        return tag

    def one(m):
        name = m.group(2).lower()
        quote = '"' if m.group(5) is not None else "'"
        val = m.group(5) if m.group(5) is not None else m.group(6)
        if name.startswith("on"):
            new = translate_js(val, code, attr_quote=quote)
        else:
            new = _tr_text(val, code)
            if new is not val and new != val:
                new = new.replace(quote, "&quot;" if quote == '"' else "&#39;")
        return f"{m.group(1)}{m.group(2)}{m.group(3)}{quote}{new}{quote}"
    return _ATTR.sub(one, tag)


def translate_html(doc: str, code: str | None = None) -> str:
    code = code or get_lang()
    if COLLECT is None and code == DEFAULT:
        return doc
    out = []
    pos = 0
    for m in _TAG.finditer(doc):
        if m.start() > pos:
            out.append(_tr_text(doc[pos:m.start()], code))
        tag = m.group(0)
        kind = (m.group(1) or "").lower()
        if kind == "script":
            i = tag.index(">") + 1
            j = tag.lower().rindex("</script")
            head = tag[:i]
            if re.search(r"type\s*=\s*[\"']?application/(ld\+)?json", head, re.I):
                out.append(tag)   # data, inte text
            else:
                out.append(_tr_tag(head, code) + translate_js(tag[i:j], code) + tag[j:])
        elif kind in ("style", "pre", "textarea", "code"):
            out.append(tag)   # handhistorik och kod visas exakt som de är
        else:
            out.append(_tr_tag(tag, code))
        pos = m.end()
    out.append(_tr_text(doc[pos:], code))
    return "".join(out)


# ---------------------------------------------------------------- Markdown / text
_MD_SPLIT = re.compile(r"(\*\*|`| · | — | – |: |; |\(|\)|\[|\]|<[^>]+>)")
_MD_PREFIX = re.compile(r"^(\s*(?:#{1,6}\s+|[-*]\s+|\d+\.\s+|>\s*)*)")


def _tr_inline(s: str, code: str) -> str:
    if not _LETTER.search(s):
        return s
    core = s.strip()
    pat, _ = pattern(core)
    cat = catalog(code) if code != DEFAULT else {}
    if COLLECT is None and (core in cat or pat in cat):
        return tr(s, code)
    if COLLECT is not None:
        COLLECT.add(pat)
    parts = _MD_SPLIT.split(s)
    if len(parts) == 1:
        return tr(s, code)
    out, code_span = [], False
    for p in parts:
        if p == "`":
            code_span = not code_span
            out.append(p)
        elif code_span or _MD_SPLIT.fullmatch(p) or not _LETTER.search(p):
            out.append(p)   # `…` = kolumnvärden/kod, översätts aldrig
        else:
            out.append(tr(p, code))
    return "".join(out)


def translate_md(text: str, code: str | None = None) -> str:
    """Markdown/text: rad för rad, tabellceller var för sig, kodblock (handhistorik) orörda."""
    code = code or get_lang()
    if COLLECT is None and code == DEFAULT:
        return text
    out = []
    fence = False
    lines = text.split("\n")
    # 2.91 (granskningen): en punkt som fortsätter på indragna rader översätts som en mening när katalogen har den
    merged, k = [], 0
    while k < len(lines):
        line = lines[k]
        j = k + 1
        if re.match(r"^\s*(?:\d+\.|[-*])\s+\S", line):
            while j < len(lines) and re.match(r"^ {2,}\S", lines[j]) and not lines[j].lstrip().startswith(("|", "#", "```", "-", "*")):
                j += 1
        if j > k + 1:
            whole = line.rstrip() + " " + " ".join(x.strip() for x in lines[k + 1:j])
            m = _MD_PREFIX.match(whole)
            pre = m.group(1) if m else ""
            body = whole[len(pre):]
            pat, _ = pattern(body.strip())
            if COLLECT is not None:
                COLLECT.add(pat)
            cat = catalog(code) if code != DEFAULT else {}
            if body.strip() in cat or pat in cat:
                merged.append(pre + tr(body, code))
                k = j
                continue
        merged.append(line)
        k += 1
    for line in merged:
        if line is None:
            continue
        st = line.strip()
        if st.startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if fence or not _LETTER.search(line):
            out.append(line)
            continue
        if st.startswith("<") and st.endswith(">") and not st.startswith("<details") and not st.startswith("<summary"):
            out.append(translate_html(line, code))
            continue
        if st.startswith("<details") or st.startswith("<summary") or st.startswith("</"):
            out.append(translate_html(line, code))
            continue
        if st.startswith("|"):
            cells = line.split("|")
            out.append("|".join(c if re.fullmatch(r"\s*:?-{2,}:?\s*", c) else _tr_inline(c, code) for c in cells))
            continue
        m = _MD_PREFIX.match(line)
        pre = m.group(1) if m else ""
        out.append(pre + _tr_inline(line[len(pre):], code))
    return "\n".join(out)


def translate_csv_row(cells: list, code: str | None = None) -> list:
    code = code or get_lang()
    if COLLECT is None and code == DEFAULT:
        return cells
    return [tr(c, code) if isinstance(c, str) else c for c in cells]


def translate_json(obj, code: str | None = None):
    code = code or get_lang()
    if COLLECT is None and code == DEFAULT:
        return obj
    if isinstance(obj, str):
        if "<" in obj and ">" in obj:
            return translate_html(obj, code)
        if not re.search(r"\s", obj.strip()):
            return obj   # enstaka ord (t.ex. status "väntar"): data som JavaScript jämför med – översätts aldrig
        return tr(obj, code)
    if isinstance(obj, list):
        return [translate_json(x, code) for x in obj]
    if isinstance(obj, dict):
        return {k: translate_json(v, code) for k, v in obj.items()}
    return obj
