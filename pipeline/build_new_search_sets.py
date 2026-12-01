import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from deduplicate_records import DATA, ROOT, normalize_doi, normalize_title

NO_OA = DATA / "scopus-search-no-oa-2026-11-27.csv"
YEARS = DATA / "scopus-search-2018-2026-2026-11-27.csv"
UPDATE = DATA / "update_search_candidates.csv"
NON_OA = DATA / "sensitivity_non_oa.csv"
REPORT = ROOT / "results" / "scopus_new_searches.txt"
REVIEW = ["reviewer_a_decision", "reviewer_a_criterion", "reviewer_a_evidence", "reviewer_a_date",
          "reviewer_b_decision", "reviewer_b_criterion", "reviewer_b_evidence", "reviewer_b_date",
          "agreement", "adjudicator", "final_decision", "final_criterion", "final_date"]
FIELDS = ["record_id", "search", "eid", "doi", "title", "year", "source_title", "document_type", "open_access", "abstract", *REVIEW]


def read(path, encoding="utf-8"):
    with open(path, encoding=encoding, newline="") as handle:
        return list(csv.DictReader(handle))


def keys(doi, title, year):
    return normalize_doi(doi), (normalize_title(title), (year or "").strip())


def main():
    known = read(DATA / "records_deduplicated.csv")
    eids = {r["source_id"] for r in known if r["database"] == "Scopus"}
    dois = {r["doi"] for r in known if r["doi"]}
    titles = {(normalize_title(r["title"]), r["year"]) for r in known if r["title"]}
    previous = {}
    for path in (UPDATE, NON_OA):
        if path.exists():
            previous.update({r["eid"]: r for r in read(path)})

    seen, update, non_oa, counts = set(), [], [], {}
    for label, path in (("2018 and 2026", YEARS), ("Without open access filter", NO_OA)):
        rows = read(path, "utf-8-sig")
        counts[label] = {"retrieved": len(rows), "in original Scopus export": 0, "in other databases": 0, "repeated across new searches": 0}
        for row in rows:
            doi, title_key = keys(row.get("DOI", ""), row.get("Title", ""), row.get("Year", ""))
            if row["EID"] in eids:
                counts[label]["in original Scopus export"] += 1
                continue
            if (doi and doi in dois) or (title_key[0] and title_key in titles):
                counts[label]["in other databases"] += 1
                continue
            if row["EID"] in seen:
                counts[label]["repeated across new searches"] += 1
                continue
            seen.add(row["EID"])
            open_access = bool(row.get("Open Access", "").strip())
            target = update if (label == "2018 and 2026" or open_access) else non_oa
            prefix = "UPD" if target is update else "SEN"
            kept = previous.get(row["EID"], {})
            target.append({
                "record_id": f"{prefix}-{len(target) + 1:04d}", "search": label, "eid": row["EID"], "doi": doi,
                "title": row.get("Title", "").strip(), "year": row.get("Year", "").strip(),
                "source_title": row.get("Source title", "").strip(), "document_type": row.get("Document Type", "").strip(),
                "open_access": row.get("Open Access", "").strip() or "No", "abstract": row.get("Abstract", "").strip(),
                **{field: kept.get(field, "") for field in REVIEW},
            })

    for path, rows in ((UPDATE, update), (NON_OA, non_oa)):
        with open(path, "w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    lines = ["Scopus searches of 2026-11-27 (17:51, Lima time)", ""]
    for label, c in counts.items():
        lines.append(f"{label}: " + "; ".join(f"{k} {v}" for k, v in c.items()))
    lines += ["",
              f"Update search candidates (open access, within 2018-2026, not yet screened): {len(update)} -> {UPDATE.relative_to(ROOT).as_posix()}",
              f"  from 2018 and 2026: {sum(r['search'] == '2018 and 2026' for r in update)}",
              f"  open access records added to Scopus after the original search: {sum(r['search'] != '2018 and 2026' for r in update)}",
              f"Sensitivity set (subscription-only, 2019-2025): {len(non_oa)} -> {NON_OA.relative_to(ROOT).as_posix()}"]
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
