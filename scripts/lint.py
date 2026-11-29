"""腳本 lint：AGENTS.md 第 7 節第 1-8 項。全過 exit 0，否則 exit 1。
報告同時寫到 reports/lint-時間.md，作為檢查紀錄。
用法：python3 scripts/lint.py
"""
import re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI, RAW = ROOT / "wiki", ROOT / "raw"
CITE = re.compile(r"\[src:\s*([\w-]+)\s+((?:¶\d+(?:-\d+)?(?:,\s*)?)+)\]")
QUOTE = re.compile(r"[\"“]([^\"“”]+)[\"”]\s*\[src:\s*([\w-]+)\s+((?:¶\d+(?:-\d+)?(?:,\s*)?)+)\]")
LINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")

def norm(t):
    for a, b in [("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("﻿", ""), ("‑", "-"), ("…", "..."), ("*", ""), ("_", "")]:
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()

def paras(spec):
    out = []
    for part in re.findall(r"¶(\d+)(?:-(\d+))?", spec):
        a = int(part[0]); b = int(part[1]) if part[1] else a
        out += list(range(a, b + 1))
    return out

def load_raw():
    raw = {}
    for f in (RAW / "potter").glob("*.md"):
        d = {}
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"¶(\d+) (.*)", line)
            if m:
                d[int(m.group(1))] = norm(re.sub(r"^〔[^〕]+〕 ", "", m.group(2)))
        raw[f.stem] = d
    return raw

def main():
    raw = load_raw()
    m_al = re.search(r"^允許的標籤：(.+)$", (ROOT / "AGENTS.md").read_text(encoding="utf-8"), re.M)
    allowed = set(x.strip() for x in m_al.group(1).split("、")) if m_al else set()
    sources_txt = (WIKI / "sources.md").read_text(encoding="utf-8")
    src_ids = set(re.findall(r"^\| `([\w-]+)` \|", sources_txt, re.M))
    pages = {p.stem: p for p in WIKI.rglob("*.md")}
    texts = {k: p.read_text(encoding="utf-8") for k, p in pages.items()}
    fails = {i: [] for i in range(1, 11)}; warns = []; nq = nc = 0

    for name, t in texts.items():
        if name in ("log", "sources"):
            continue
        rel = pages[name].relative_to(ROOT)
        for m in CITE.finditer(t):
            nc += 1; sid = m.group(1)
            if sid not in src_ids or sid not in raw:
                fails[2].append(f"{rel}: 短 ID `{sid}` 不在 sources.md 或 raw/potter/"); continue
            for n in paras(m.group(2)):
                if n not in raw[sid]:
                    fails[2].append(f"{rel}: `{sid} ¶{n}` 段落不存在（該篇只有 ¶1-¶{max(raw[sid])}）")
        for m in QUOTE.finditer(t):
            nq += 1; sid = m.group(2)
            if sid not in raw:
                continue
            body = " ".join(raw[sid].get(n, "") for n in paras(m.group(3)))
            for seg in [s.strip() for s in norm(m.group(1)).split("...") if s.strip()]:
                if seg not in body:
                    fails[1].append(f"{rel}: 引句片段「{seg}」不在 `{sid} {m.group(3)}`")
        if pages[name].is_relative_to(WIKI / "books"):
            parts = t.split("---", 2)
            body = parts[2] if t.startswith("---") and len(parts) == 3 else t
            blines = body.splitlines()
            sep = re.compile(r"\|[\s:|-]+\|?")
            for li, line in enumerate(blines):
                s = line.strip()
                nxt = blines[li + 1].strip() if li + 1 < len(blines) else ""
                if not s or s.startswith("#"):
                    continue
                if s.startswith("|"):
                    if sep.fullmatch(s) or sep.fullmatch(nxt):
                        continue
                    kind = "表格"
                elif re.match(r"([-*]|\d+\.)\s", s):
                    kind = "條列"
                else:
                    fails[2].append(f"{rel}: 自由段落（books/ 只能用標題、條列、表格）→ {s[:50]}"); continue
                if "[src:" in s:
                    continue
                rest = LINK.sub("", s)
                rest = re.sub(r"^([-*]|\d+\.)\s*", "", rest)
                mlab = re.match(r"^([^：:]{0,15})[：:]", rest)
                rest = re.sub(r"^[^：:]{0,15}[：:]", "", rest)
                if re.sub(r"[\s、，,;；。.|*-]", "", rest) == "":
                    if mlab and mlab.group(1).strip() not in allowed:
                        fails[2].append(f"{rel}: 連結條列的標籤「{mlab.group(1).strip()}」不在 AGENTS.md 白名單 → {s[:60]}")
                    continue
                fails[2].append(f"{rel}: {kind}缺出處 → {s[:60]}")

    inbound = {k: set() for k in pages}
    for name, t in texts.items():
        t = re.sub(r"`[^`\n]*`", "", t)
        for m in LINK.finditer(t):
            tgt = m.group(1).strip()
            if tgt not in pages:
                fails[3].append(f"{pages[name].relative_to(ROOT)}: [[{tgt}]] 指向不存在的頁面")
            elif name not in ("index", tgt):
                inbound[tgt].add(name)
    for k, p in pages.items():
        if p.is_relative_to(WIKI / "books") and not inbound[k]:
            fails[4].append(f"{p.relative_to(ROOT)}: 孤兒頁（除 index 外沒有任何頁面連到它）")
    idx_links = {m.group(1).strip() for m in LINK.finditer(texts.get("index", ""))}
    for k, p in pages.items():
        if k != "index" and k not in idx_links:
            fails[5].append(f"{p.relative_to(ROOT)}: 沒有列在 index.md")
    for sid in raw:
        if sid not in src_ids:
            fails[6].append(f"raw/potter/{sid}.md: sources.md 沒有版權紀錄")
    for f in (RAW / "original").iterdir():
        if f.name not in sources_txt:
            fails[6].append(f"raw/original/{f.name}: sources.md 沒有紀錄")

    # 第 7 項：故事頁每一條有出處的條列，本身或下面的子條列要有英文原句（2026-11-29 加，檢查往前移）
    # 第 8 項：角色、地點、整合、總覽頁引用的段落，故事頁也要引用（故事頁是總表，2026-11-29 加）
    story_cited = set()
    for name, p in pages.items():
        if not p.is_relative_to(WIKI / "books" / "potter" / "stories"):
            continue
        rel = p.relative_to(ROOT)
        lines = texts[name].splitlines()
        for li, line in enumerate(lines):
            for sid, spec in CITE.findall(line):
                story_cited |= {(sid, n) for n in paras(spec)}
            if not line.startswith("- ") or "[src:" not in line:
                continue
            block = [line]
            j = li + 1
            while j < len(lines) and lines[j].startswith("  "):
                block.append(lines[j]); j += 1
            if not any(QUOTE.search(b) for b in block):
                fails[7].append(f"{rel} 第 {li + 1} 行: 沒有英文原句 → {line[:50]}")
    for name, p in pages.items():
        if not p.is_relative_to(WIKI / "books") or p.is_relative_to(WIKI / "books" / "potter" / "stories") \
                or "/vocabulary/" in p.as_posix():
            continue
        rel = p.relative_to(ROOT)
        miss = sorted({(sid, n) for sid, spec in CITE.findall(texts[name]) for n in paras(spec)} - story_cited)
        for sid, n in miss:
            fails[8].append(f"{rel}: `{sid} ¶{n}` 故事頁沒有引用這一段")

    # 第 9 項：狀態一致。stories/ 有頁的篇章，sources.md 狀態要寫 ingest；寫 ingest 的篇章，stories/ 要有頁（2026-11-30 加）
    status = dict(re.findall(r"^\|\s*`([\w-]+)`\s*\|.*\|\s*([^|]*?)\s*\|\s*$", (WIKI / "sources.md").read_text(encoding="utf-8"), re.M))
    story_ids = {p.stem for p in pages.values() if p.is_relative_to(WIKI / "books" / "potter" / "stories")}
    for sid in sorted(story_ids):
        if "ingest" not in status.get(sid, ""):
            fails[9].append(f"wiki/sources.md: `{sid}` 已有故事頁，但狀態寫「{status.get(sid, '沒有這一列')}」")
    for sid, st in sorted(status.items()):
        if "ingest" in st and sid not in story_ids:
            fails[9].append(f"wiki/sources.md: `{sid}` 狀態寫 ingest，但 stories/ 沒有這一頁")
    # 第 10 項：故事摘要依段落順序。「## 故事摘要」裡每條（標推論的除外）引用本篇的最小段落，不能比前一條小（2026-11-30 加）
    for name, p in pages.items():
        if not p.is_relative_to(WIKI / "books" / "potter" / "stories"):
            continue
        lines = texts[name].splitlines(); inside = False; last = 0; last_line = ""
        for li, line in enumerate(lines):
            if line.startswith("## "):
                inside = line.startswith("## 故事摘要")
                continue
            if not inside or not line.startswith("- ") or line.startswith("- （推論）"):
                continue
            own = [n for sid, spec in CITE.findall(line) if sid == p.stem for n in paras(spec)]
            if not own:
                continue
            if min(own) < last:
                fails[10].append(f"{p.relative_to(ROOT)} 第 {li + 1} 行: ¶{min(own)} 排在 ¶{last} 那條後面 → {line[:40]}")
            last = max(last, min(own))
    names = {1: "英文引句在所標段落找得到", 2: "出處 ID 與段落存在", 3: "連結不斷", 4: "沒有孤兒頁",
             5: "index.md 列出所有頁面", 6: "raw/ 都有版權紀錄",
             7: "故事頁每條都有英文原句", 8: "其他頁引用的段落故事頁都有",
             9: "sources.md 狀態和故事頁一致", 10: "故事摘要依段落順序"}
    ok = not any(fails.values())
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S")
    out = [f"# Lint 報告 {now}", "", f"結果：{'✅ 全部通過' if ok else '❌ 有失敗項目'}",
           f"檢查範圍：{len(pages)} 個 wiki 頁面、{nc} 個出處、{nq} 個英文引句", "",
           "| # | 項目 | 結果 |", "|---|---|---|"]
    out += [f"| {i} | {names[i]} | {'✅' if not fails[i] else '❌ ' + str(len(fails[i])) + ' 處'} |" for i in names]
    for i in names:
        if fails[i]:
            out += ["", f"## 第 {i} 項失敗：{names[i]}"] + [f"- {x}" for x in fails[i]]
    report = "\n".join(out) + "\n"
    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "reports" / f"lint-{now.replace(' ', '_').replace(':', '')}.md").write_text(report, encoding="utf-8")
    print(report)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
