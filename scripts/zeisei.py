"""税制改正タブ：令和9年度税制改正の大綱（閣議決定）の個人所得課税の部分を整理する。

  python3 scripts/zeisei.py            # .cache の PDF を使う（なければ取得）
  python3 scripts/zeisei.py --refresh  # PDF を取り直す

財務省が公表した「令和9年度税制改正の大綱」（令和8年12月25日閣議決定）の PDF を取得し、pdftotext（poppler-utils）で
文字にしてから、一 個人所得課税（金融・証券税制、住宅・土地税制、租税特別措置等、その他）の各措置を項目に分けて
data/zeisei_kaisei.json に書き出す。build_dictionary.py はこの JSON を読む。
（閣議決定前は、自由民主党・日本維新の会の与党大綱（令和8年12月18日）から、基本的考え方・検討事項も含めて速報として作っていた。
BASIC・STUDY に見出しを入れると、それらの部分も取り出す。）
"""

import argparse
import json
import re
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "zeisei"
OUT = ROOT / "data" / "zeisei_kaisei.json"

SOURCE = {
    "title": "令和9年度税制改正の大綱",
    "publisher": "財務省",
    "date": "令和8年12月25日閣議決定",
    "page": "https://www.mof.go.jp/tax_policy/tax_reform/outline/fy2027/index.html",
    "pdf": "https://www.mof.go.jp/tax_policy/tax_reform/outline/fy2027/20261225taikou.pdf",
    "status": "閣議決定",
    "badge": "閣議決定",
    "note": "今後の国会審議を経て法律等で定められます。",
}
# 基本的考え方・検討事項（与党大綱にある部分）の見出し。閣議決定の大綱にはないので空にしている
BASIC = []
STUDY = []
MARKS = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮"


def fetch(refresh=False):
    CACHE.mkdir(parents=True, exist_ok=True)
    pdf, txt = CACHE / "taikou_mof.pdf", CACHE / "taikou_mof.txt"
    if refresh or not pdf.exists():
        req = urllib.request.Request(SOURCE["pdf"], headers={"User-Agent": "income-tax-dictionary"})
        with urllib.request.urlopen(req, timeout=180) as r:
            pdf.write_bytes(r.read())
    if refresh or not txt.exists():
        subprocess.run(["pdftotext", "-layout", str(pdf), str(txt)], check=True)
    return txt.read_text(encoding="utf-8").split("\n")


def _clean(lines):
    """ページ番号の行と空行を除き、行頭の空白を取る。"""
    out = []
    for l in lines:
        s = l.strip()
        if not s or re.fullmatch(r"[－\-]\s*[0-9０-９]+\s*[－\-]", s):
            continue
        out.append(s)
    return out


def to_md(lines):
    """PDF の行を段落にまとめる。①・（注）・イロハ・（イ）などは新しい段落にする。"""
    paras, cur = [], ""
    for s in lines:
        if re.match(rf"^([{MARKS}]|（注[０-９0-9]*）|（[イロハニホヘトチリヌ]）|[イロハニホヘトチリヌ]\s|〔)", s) and cur:
            paras.append(cur)
            cur = ""
        cur += s
    if cur:
        paras.append(cur)
    out = []
    for p in paras:
        p = re.sub(r"\s{2,}", "　", p)
        if re.match(r"^[イロハニホヘトチリヌ]　|^（[イロハニホヘトチリヌ]）", p):
            p = "　" + p
        out.append(p)
    return "\n\n".join(out)


def headline(text):
    """項目の見出し。「〜の創設①…」は①の前まで、「〜について、」はその前まで、それ以外は最初の文。"""
    raw = re.sub(r"\s+", "", text)
    t = re.sub(r"^(関係法令|所要の法令|[^、。]{2,30}法(等)?)の改正を前提に、", "", raw)
    t = re.sub(r"^所要の経過措置を講じた上、", "", t)

    def ok(h):
        return len(h) >= 4 and h != "個人住民税" and not h.startswith("次の") and not h.endswith("次の")

    m = re.match(rf"^([^。①]{{4,70}}?)[{MARKS}]", t)
    if m and "、" not in m.group(1) and ok(m.group(1)):
        return m.group(1)
    m = re.match(r"^(.{4,60}?)について", t)
    if m and ok(m.group(1)):
        return m.group(1)
    first = raw.split("。")[0]
    return first if len(first) <= 60 else first[:58] + "…"


def parse_measures(lines):
    """第二 一 個人所得課税の各措置。"""
    start = next(i for i, l in enumerate(lines) if re.match(r"^一\s+個人所得課税\s*$", l.strip()))
    end = next(i for i, l in enumerate(lines) if i > start and re.match(r"^二\s+資産課税\s*$", l.strip()))
    items, sec, tax, kind, cur, prev = [], None, "", "", None, 0
    for s in _clean(lines[start + 1:end]):
        m = re.match(r"^([１-９])\s+(\S.{0,20})$", s)
        if m and len(s) < 25 and not s.endswith("。"):
            sec, kind, cur = m.group(2).strip(), "", None
            continue
        m = re.match(r"^（(国\s*税|地方税|国税・地方税)）$", s)
        if m:
            tax, cur, prev = m.group(1).replace(" ", ""), None, 0
            continue
        m = re.match(r"^〔([^〕]{1,12})〕$", s)
        if m:
            kind, cur, prev = m.group(1), None, 0
            continue
        m = re.match(r"^（(\d+)）(.*)$", s)
        if m and sec and int(m.group(1)) == prev + 1 and not re.match(r"^(から|まで|及び|、|①)", m.group(2)):
            prev = int(m.group(1))
            cur = {"sec": sec, "tax": tax, "kind": kind, "num": prev, "lines": [m.group(2)]}
            items.append(cur)
            continue
        if cur is not None:
            cur["lines"].append(s)
    return items


def parse_basic(lines):
    """第一 基本的考え方のうち、BASIC の見出しの項目。"""
    if not BASIC:
        return []
    # 目次の行（「- - -」を含む）を除いた本文の見出し
    start = next(i for i, l in enumerate(lines) if re.match(r"^第一\s+令和", l.strip()) and "- -" not in l)
    end = next(i for i, l in enumerate(lines) if i > start and re.match(r"^第二\s+令和", l.strip()) and "- -" not in l)
    body = _clean(lines[start:end])
    out = []
    for title in BASIC:
        i = next((k for k, s in enumerate(body) if re.match(rf"^[{MARKS}]\s*{re.escape(title)}", s)), None)
        if i is None:
            raise SystemExit(f"基本的考え方に「{title}」が見つかりません")
        j = next((k for k in range(i + 1, len(body))
                  if re.match(rf"^([{MARKS}]|（[０-９0-9]+）|[０-９0-9]+．)", body[k])), len(body))
        out.append({"title": title, "lines": body[i + 1:j]})
    return out


def parse_study(lines):
    """第三 検討事項のうち、STUDY の番号の項目。"""
    if not STUDY:
        return []
    start = max(i for i, l in enumerate(lines) if re.match(r"^第三\s+検討事項", l.strip()))
    body = _clean(lines[start + 1:])
    out = []
    for n in STUDY:
        i = next(k for k, s in enumerate(body) if re.match(rf"^{n}\s+", s))
        j = next((k for k in range(i + 1, len(body)) if re.match(r"^[１-９]\s+", body[k])), len(body))
        text = [re.sub(rf"^{n}\s+", "", body[i])] + body[i + 1:j]
        out.append({"num": n, "lines": text})
    return out


SEC_IDS = {"金融・証券税制": "kz-kinyu", "住宅・土地税制": "kz-jutaku", "租税特別措置等": "kz-sochi", "その他": "kz-sonota"}


def build(refresh=False):
    lines = fetch(refresh)
    items = []
    for k, b in enumerate(parse_basic(lines), 1):
        items.append({"id": f"kz-b{k}", "sub": "kz-kihon", "group": "基本的考え方", "term": b["title"],
                      "tax": "", "kind": "", "md": to_md(b["lines"])})
    count = {}
    for m in parse_measures(lines):
        sub = SEC_IDS.get(m["sec"], "kz-sonota")
        count[sub] = count.get(sub, 0) + 1
        group = "・".join(x for x in [m["tax"], m["kind"]] if x)
        items.append({"id": f"{sub}-{count[sub]}", "sub": sub, "group": f"{m['sec']}（{group}）" if group else m["sec"],
                      "term": headline("".join(m["lines"])), "tax": m["tax"], "kind": m["kind"],
                      "md": to_md(m["lines"])})
    for s in parse_study(lines):
        items.append({"id": f"kz-k{'１２３４５６７８９'.index(s['num']) + 1}", "sub": "kz-kento", "group": "検討事項", "term": headline("".join(s["lines"])),
                      "tax": "", "kind": "", "md": to_md(s["lines"])})
    subtabs = ([{"id": "kz-kihon", "name": "基本的考え方"}] if BASIC else []) + \
              [{"id": v, "name": k} for k, v in SEC_IDS.items()] + ([{"id": "kz-kento", "name": "検討事項"}] if STUDY else [])
    return {"source": SOURCE, "subtabs": subtabs, "items": items}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    args = ap.parse_args()
    data = build(args.refresh)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    by = {}
    for it in data["items"]:
        by[it["sub"]] = by.get(it["sub"], 0) + 1
    print(f"税制改正（{SOURCE['status']}）:", "、".join(f"{t['name']} {by.get(t['id'], 0)}" for t in data["subtabs"]))


if __name__ == "__main__":
    main()
