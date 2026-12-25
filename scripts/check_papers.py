#!/usr/bin/env python3
"""Kiểm papers.json: schema, trùng lặp, và đối chiếu DOI/arXiv với bản ghi gốc.

  python3 scripts/check_papers.py                 # chỉ kiểm offline
  python3 scripts/check_papers.py --online [thư mục chủ đề ...]
"""
import argparse, difflib, html, json, pathlib, re, sys, time
import urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = ["key", "title", "authors", "year", "venue", "type", "doi", "arxiv", "url",
          "subtopic", "method", "data", "finding", "limitation", "read_level"]
TYPES = {"journal", "conference"}
# DOI và trang chỉ chứa preprint / working paper, không tính là đã xuất bản
UNPUBLISHED = re.compile(r"10\.(48550|2139|3386|31219|21203|20944|36227|31235)/|arxiv\.org|ssrn\.com|nber\.org", re.I)
UNPUBLISHED_TYPES = {"posted-content", "report", "article", "preprint", "dissertation", "dataset"}
UA = {"User-Agent": "paper-metadata-check/1.0"}


def norm(s):
    return re.sub(r"\W+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).lower().strip()


def similar(a, b):
    a, b = norm(a), norm(b)
    # Crossref thường tách phụ đề ra khỏi tiêu đề
    if a and b and min(len(a), len(b)) > 15 and (a.startswith(b) or b.startswith(a)):
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def get(url, accept=None, tries=4):
    headers = dict(UA, **({"Accept": accept} if accept else {}))
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or i == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if i == tries - 1:
                raise
        time.sleep(5 * (i + 1))


def doi_record(doi):
    raw = get("https://doi.org/" + urllib.parse.quote(doi, safe="/"),
              accept="application/vnd.citationstyles.csl+json")
    m = json.loads(raw)
    t = m.get("title") or ""
    t = t[0] if isinstance(t, list) and t else t
    parts = (m.get("issued") or {}).get("date-parts") or [[None]]
    return t, parts[0][0], m.get("type"), m.get("container-title")


def try_doi(doi):
    try:
        return doi_record(doi)
    except Exception as e:
        return e


def arxiv_doi(pid):
    # Tra qua DataCite thay vì API arXiv, vốn giới hạn tần suất rất chặt
    return "10.48550/arXiv." + re.sub(r"v\d+$", "", pid)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="*")
    ap.add_argument("--online", action="store_true")
    args = ap.parse_args()
    dirs = [pathlib.Path(d) for d in args.dirs] or sorted((ROOT / "topics").glob("[0-9]*"))
    errors, notes, papers = [], [], []
    seen = {}
    for d in dirs:
        for p in json.loads((d / "papers.json").read_text(encoding="utf-8")):
            tag = f"{d.name}/{p.get('key')}"
            papers.append((tag, p))
            missing = [f for f in FIELDS if f not in p]
            if missing:
                errors.append(f"{tag}: thiếu {missing}")
                continue
            if not 2023 <= p["year"] <= 2026:
                errors.append(f"{tag}: năm {p['year']} ngoài phạm vi")
            if p["type"] not in TYPES or p["read_level"] not in {"abstract", "full-text"}:
                errors.append(f"{tag}: type/read_level sai")
            if p["doi"] and UNPUBLISHED.search(p["doi"]):
                errors.append(f"{tag}: DOI là của preprint/working paper: {p['doi']}")
            if not p["doi"] and (not p["url"] or UNPUBLISHED.search(p["url"])):
                errors.append(f"{tag}: không có bằng chứng đã xuất bản")
            for k in {p["key"], norm(p["title"])}:
                if k in seen and seen[k] != tag:
                    notes.append(f"{tag}: trùng với {seen[k]}")
                seen.setdefault(k, tag)
    checked = 0
    if args.online:
        dois = sorted({p["doi"] for _, p in papers if p.get("doi")}
                      | {arxiv_doi(p["arxiv"]) for _, p in papers if p.get("arxiv")})
        with ThreadPoolExecutor(4) as ex:
            doi_recs = dict(zip(dois, ex.map(try_doi, dois)))
        for tag, p in papers:
            found = []
            if p.get("arxiv"):
                rec = doi_recs[arxiv_doi(p["arxiv"])]
                if isinstance(rec, Exception):
                    errors.append(f"{tag}: arXiv {p['arxiv']} lỗi: {rec}")
                else:
                    found.append(("arXiv", rec))
            if p.get("doi"):
                rec = doi_recs[p["doi"]]
                if isinstance(rec, Exception):
                    errors.append(f"{tag}: DOI {p['doi']} lỗi: {rec}")
                else:
                    found.append(("DOI", rec))
            if not p.get("doi"):
                notes.append(f"{tag}: không có DOI, kiểm tay việc xuất bản: {p['venue']} | {p['url']}")
            checked += bool(found)
            for src, (title, year, kind, venue) in found:
                if similar(title, p["title"]) < 0.8:
                    errors.append(f"{tag}: tiêu đề lệch {src}: {p['title']!r} | {title!r}")
                if src == "DOI" and (kind in UNPUBLISHED_TYPES or not venue):
                    errors.append(f"{tag}: DOI không phải bài tạp chí/hội nghị (type={kind}, venue={venue})")
                if src == "DOI" and year and abs(year - p["year"]) > 1:
                    errors.append(f"{tag}: năm lệch DOI: {p['year']} | {year}")
    print(f"{len(papers)} paper, đối chiếu online {checked}")
    for n in notes: print("NOTE ", n)
    for e in errors: print("ERROR", e)
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
