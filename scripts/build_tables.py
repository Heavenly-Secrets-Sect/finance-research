#!/usr/bin/env python3
"""Sinh topics/*/papers.md và docs/thong-ke-paper.md từ papers.json."""
import collections, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
YEARS = [2026, 2025, 2024, 2023]


def cell(s):
    return " ".join(str(s or "").split()).replace("|", "\\|")


def link(p):
    if p["doi"]:
        return "https://doi.org/" + p["doi"].replace("(", "%28").replace(")", "%29")
    return f"https://arxiv.org/abs/{p['arxiv']}" if p["arxiv"] else p["url"]


rows, total, unique = [], collections.Counter(), set()
for d in sorted((ROOT / "topics").glob("[0-9]*")):
    if not all((d / f).exists() for f in ("papers.json", "README.md")):
        print("bỏ qua, chưa đủ file:", d.name)
        continue
    ps = json.loads((d / "papers.json").read_text(encoding="utf-8"))
    title = (d / "README.md").read_text(encoding="utf-8")
    title = next(l[2:] for l in title.splitlines() if l.startswith("# "))
    out = [f"# Danh mục paper: {title}", "",
           "Sinh từ `papers.json` bằng `scripts/build_tables.py`. Không sửa tay.", ""]
    count = collections.Counter(p["year"] for p in ps)
    for y in YEARS:
        out += [f"## {y} ({count[y]})", ""]
        for p in sorted((p for p in ps if p["year"] == y), key=lambda p: (p["subtopic"], p["key"])):
            out += [f"### [{cell(p['title'])}]({link(p)})", "",
                    f"`{p['key']}` · {cell(p['authors'])} · *{cell(p['venue'])}* · {p['type']} · {cell(p['subtopic'])} · đã đọc: {p['read_level']}", "",
                    f"- **Phương pháp:** {cell(p['method'])}",
                    f"- **Dữ liệu:** {cell(p['data'])}",
                    f"- **Kết quả:** {cell(p['finding'])}",
                    f"- **Hạn chế:** {cell(p['limitation'])}", ""]
    (d / "papers.md").write_text("\n".join(out), encoding="utf-8")
    full = sum(p["read_level"] == "full-text" for p in ps)
    pub = sum(p["type"] == "journal" for p in ps)
    rows.append(f"| [{title}](../topics/{d.name}/papers.md) | " + " | ".join(str(count[y]) for y in reversed(YEARS)) + f" | {len(ps)} | {pub} | {len(ps) - pub} | {full} |")
    total.update(count)
    total["pub"] += pub
    total["full"] += full
    total["all"] += len(ps)
    unique |= {" ".join(p["title"].lower().split()) for p in ps}
doc = ["# Thống kê paper", "", "Sinh bằng `scripts/build_tables.py`. Không sửa tay.", "",
       "| Chủ đề | 2023 | 2024 | 2025 | 2026 | Tổng | Tạp chí | Hội nghị | Đọc full text |", "|---|" + "---:|" * 8, *rows,
       "| **Tổng** | " + " | ".join(str(total[y]) for y in reversed(YEARS)) + f" | {total['all']} | {total['pub']} | {total['all'] - total['pub']} | {total['full']} |", "",
       f"Số paper khác nhau theo tiêu đề: {len(unique)}. Danh mục chỉ gồm paper đã đăng ở tạp chí hoặc kỷ yếu hội nghị.", ""]
(ROOT / "docs" / "thong-ke-paper.md").write_text("\n".join(doc), encoding="utf-8")
print("\n".join(doc[4:]))
