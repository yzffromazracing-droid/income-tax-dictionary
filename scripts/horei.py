"""法令タブ：所得税法・所得税法施行令・所得税法施行規則と、租税特別措置法・同施行令・同施行規則の所得税の部分を
e-Gov 法令API（v2）から取得し、条ごとに整理する。

  本則（MainProvision）の条を対象にする。附則・別表は含めない。
  租税特別措置法・同施行令・同施行規則は、第一章 総則と第二章 所得税法の特例だけを入れる。
  取得したデータは .cache/egov/<法令ID>.json に保存し、--refresh のときだけ取り直す。
"""

import json
import re
import urllib.request

from build_dictionary import CACHE

API = "https://laws.e-gov.go.jp/api/2/law_data/{}?law_full_text_format=json"
VIEW = "https://laws.e-gov.go.jp/law/{}"

# (タブのID, 法令名, 法令ID, 略称, 入れる章（None ならすべて）)
LAWS = [
    ("shotokuzeiho", "所得税法", "340AC0000000033", "所法", None),
    ("sekorei", "所得税法施行令", "340CO0000000096", "所令", None),
    ("sekokisoku", "所得税法施行規則", "340M50000040011", "所規", None),
    ("sochiho", "租税特別措置法", "332AC0000000026", "措法", {"1", "2"}),
    ("sochirei", "租税特別措置法施行令", "332CO0000000043", "措令", {"1", "2"}),
    ("sochikisoku", "租税特別措置法施行規則", "332M50000040015", "措規", {"1", "2"}),
]
# 項目IDに使う略号（URL の # に漢字を使わない）。検索ページの条文番号のリンクも同じ略号を使う
ID_PREFIX = {"所法": "lw-h", "所令": "lw-r", "所規": "lw-k", "措法": "lw-sh", "措令": "lw-sr", "措規": "lw-sk"}
# 検索用の別の呼び方（「措置法第41条」など）
ALT_NAMES = {"措法": ["措置法"], "措令": ["措置法施行令"], "措規": ["措置法施行規則"]}
# 条の上の階層（編・章・節・款・目）と、e-Gov の表示ページのアンカーでの略号
LEVELS = [("Part", "PartTitle", "Pa"), ("Chapter", "ChapterTitle", "Ch"), ("Section", "SectionTitle", "Se"),
          ("Subsection", "SubsectionTitle", "Ss"), ("Division", "DivisionTitle", "Di")]
KANSUJI = "〇一二三四五六七八九"


def fetch(law_id, refresh=False):
    path = CACHE / "egov" / f"{law_id}.json"
    if path.exists() and not refresh:
        return json.loads(path.read_text(encoding="utf-8"))
    req = urllib.request.Request(API.format(law_id), headers={"User-Agent": "income-tax-dictionary"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = json.loads(r.read().decode("utf-8"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data


def _text(n):
    if isinstance(n, str):
        return n
    if n["tag"] == "Rt":  # ふりがなは除く
        return ""
    return "".join(_text(c) for c in n.get("children", []))


def _kids(n, tag=None):
    return [c for c in n.get("children", []) if not isinstance(c, str) and (tag is None or c["tag"] == tag)]


def _first(n, tag):
    k = _kids(n, tag)
    return k[0] if k else None


def _sentence(n):
    """ParagraphSentence・ItemSentence など。Column（列）は全角スペースでつなぐ。"""
    cols = _kids(n, "Column")
    if cols:
        return "　".join(_text(c) for c in cols)
    return _text(n)


def _table(n):
    rows = []
    for tr in [x for x in _walk(n) if x["tag"] == "TableRow"]:
        rows.append([re.sub(r"\s+", " ", _text(c)).strip().replace("|", "｜") for c in _kids(tr)])
    if not rows:
        return []
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
    return out + ["| " + " | ".join(r) + " |" for r in rows[1:]] + [""]


def _walk(n):
    if isinstance(n, str):
        return
    yield n
    for c in n.get("children", []):
        yield from _walk(c)


SUBITEMS = ["Subitem1", "Subitem2", "Subitem3", "Subitem4", "Subitem5"]


def _items(n, depth, out):
    """号（Item）と、その下のイロハ（Subitem1〜）を1行ずつ段落にする。"""
    tag = "Item" if depth == 0 else SUBITEMS[depth - 1]
    for it in _kids(n, tag):
        title = _text(_first(it, f"{tag}Title") or {"tag": "x", "children": []}).strip()
        sent = _first(it, f"{tag}Sentence")
        out.append("　" * depth + (title + "　" if title else "") + (_sentence(sent) if sent else "").strip())
        out.append("")
        for t in _kids(it, "TableStruct"):
            out += _table(t)
        if depth < len(SUBITEMS):
            _items(it, depth + 1, out)


def article_md(art):
    out = []
    for p in _kids(art, "Paragraph"):
        num = _text(_first(p, "ParagraphNum") or {"tag": "x", "children": []}).strip()
        sent = _first(p, "ParagraphSentence")
        body = _sentence(sent).strip() if sent else ""
        out.append((f"**{num}**　" if num else "") + body)
        out.append("")
        for t in _kids(p, "TableStruct"):
            out += _table(t)
        _items(p, 0, out)
        for t in [x for x in _kids(p) if x["tag"] in ("AmendProvision", "Class", "List")]:
            out += [_text(t).strip(), ""]
    return "\n".join(out).strip()


def num_label(num):
    """'6_2' → '6の2'（e-Gov の条番号の枝番）。"""
    return num.replace("_", "の")


def _parts(law):
    """本則の条を、編・章・節などの見出しとともに順に返す。"""
    body = next(x for x in _walk(law["law_full_text"]) if x["tag"] == "MainProvision")
    titles = {t: tt for t, tt, _ in LEVELS}
    abbr = {t: a for t, _, a in LEVELS}

    def rec(n, path):
        for c in _kids(n):
            if c["tag"] in titles:
                title = _text(_first(c, titles[c["tag"]]) or {"tag": "x", "children": []}).strip()
                yield from rec(c, path + [(c["tag"], c.get("attr", {}).get("Num", ""), title)])
            elif c["tag"] == "Article":
                yield c, path

    yield from rec(body, [])


def build(refresh=False):
    laws = []
    for key, name, law_id, short, chapters in LAWS:
        data = fetch(law_id, refresh)
        rev = data["revision_info"]
        caption, articles, parts = "", [], []
        for art, path in _parts(data):
            num = art.get("attr", {}).get("Num", "")
            chapter = next((p for p in path if p[0] == "Chapter"), None)
            if chapters and (not chapter or chapter[1] not in chapters):
                continue
            cap = _text(_first(art, "ArticleCaption") or {"tag": "x", "children": []}).strip()
            if cap:
                caption = cap  # 見出しは、続く見出しのない条にもかかる
            title = _text(_first(art, "ArticleTitle") or {"tag": "x", "children": []}).strip()
            md = article_md(art)
            if not md or md in ("削除",) or re.fullmatch(r"削除", md):
                continue
            # 下の段のタブは編（編のない法令は章）
            part = next((p for p in path if p[0] == "Part"), None) or chapter
            if part and (not parts or parts[-1][0] != part[1]):
                parts.append((part[1], re.sub(r"\s+", " ", part[2])))
            anchor = "Mp-" + "-".join(f"{dict((t, a) for t, _, a in LEVELS)[t]}_{n}" for t, n, _ in path) + \
                     ("-" if path else "") + f"At_{num}"
            articles.append({
                "num": num, "title": title, "caption": caption.strip("（）()"),
                "part": part[1] if part else "",
                "group": " ".join(re.sub(r"\s+", " ", p[2]) for p in path if p[0] in ("Part", "Chapter")),
                "section": " ".join(re.sub(r"\s+", " ", p[2]) for p in path if p[0] not in ("Part", "Chapter")),
                "content_md": md, "source_url": VIEW.format(law_id) + "#" + anchor,
            })
        laws.append({
            "id": key, "name": name, "law_id": law_id, "short": short, "law_num": data["law_info"]["law_num"],
            "as_of": f"{rev['amendment_enforcement_date']} 施行（{rev.get('amendment_law_num') or ''}による改正まで）",
            "url": VIEW.format(law_id), "parts": [{"id": f"{key}-p{p}", "name": t} for p, t in parts],
            "articles": articles,
        })
    return laws


def tab(laws):
    """上のタブ「法令」の定義（下のタブは法令、その下は編）。"""
    return {"id": "horei", "name": "法令", "color": "horei",
            "subtabs": [{"id": l["id"], "name": l["name"], "children": l["parts"]} for l in laws]}


def ref_alias(law, a):
    """条の呼び方（所得税法第28条・所法28条・所得税法第二十八条など）。算用数字や略称で検索しても条が出るようにする。"""
    head, *rest = a["num"].split("_")
    arabic = f"{head}条" + "".join(f"の{r}" for r in rest)
    forms = [f"{law['name']}第{arabic}", f"{law['name']}{arabic}", f"{law['short']}{arabic}",
             f"{law['short']}第{arabic}", f"{law['name']}{a['title']}", f"{law['short']}{a['title']}"]
    for alt in ALT_NAMES.get(law["short"], []):
        forms += [f"{alt}第{arabic}", f"{alt}{arabic}"]
    return " ".join(forms)


def search_items(laws):
    items = []
    for l in laws:
        for a in l["articles"]:
            items.append({
                "id": ID_PREFIX[l["short"]] + a["num"], "cat": "horei", "sub": l["id"],
                "sub2": [f"{l['id']}-p{a['part']}"] if a["part"] else [], "kind": "horei",
                "term": a["title"] + ("　" + a["caption"] if a["caption"] else ""),
                "label": l["short"] + num_label(a["num"]), "alias": ref_alias(l, a),
                "group": a["group"] or l["name"], "section": a["section"],
                "summary": "", "md": a["content_md"], "url": a["source_url"], "asOf": l["as_of"],
                "srcLabel": "e-Gov法令検索", "srcTitle": f"{l['name']}（{l['law_num']}）{a['title']}",
            })
    return items


def render_md(law):
    lines = [f"# {law['name']}", "", f"e-Gov法令検索の法令データ（{law['law_num']}、{law['as_of']}）から、本則の条を整理したもの。"
             "附則・別表は含めない。", "", f"出典：{law['url']}", ""]
    group = None
    for a in law["articles"]:
        if a["group"] != group:
            group = a["group"]
            lines += [f"## {group}", ""]
        lines += [f"### {a['title']}" + (f"（{a['caption']}）" if a["caption"] else ""), "", a["content_md"], ""]
    return "\n".join(lines).rstrip() + "\n"
