import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from deduplicate_records import DATA, ROOT, SOURCES

LOG = DATA / "screening_log.csv"
SCOPUS_ABSTRACTS = DATA / "scopus-abstracts.csv"
OUTPUT = DATA / "rescreening_827.csv"
BATCHES = ROOT / "results" / "scopus_eid_batches.txt"
ABSTRACT_COLUMN = {"Web of Science": "Abstract", "IEEE Xplore": "Abstract"}
REVIEW = [
    "reviewer_a_decision", "reviewer_a_criterion", "reviewer_a_evidence", "reviewer_a_date",
    "reviewer_b_decision", "reviewer_b_criterion", "reviewer_b_evidence", "reviewer_b_date",
    "agreement", "adjudicator", "final_decision", "final_criterion", "final_date",
]
FIELDS = ["record_id", "database", "source_id", "doi", "title", "year", "abstract", "abstract_source",
          "original_decision", "original_round", *REVIEW]


def read(path, encoding="utf-8"):
    with open(path, encoding=encoding, newline="") as handle:
        return list(csv.DictReader(handle))


def export_abstracts():
    abstracts = {}
    for database, filename, _ in SOURCES:
        column = ABSTRACT_COLUMN.get(database)
        if not column:
            continue
        prefix = {"Web of Science": "WOS", "IEEE Xplore": "IEEE"}[database]
        for index, row in enumerate(read(DATA / filename, "utf-8-sig"), start=1):
            abstracts[f"{prefix}-{index:04d}"] = ((row.get(column) or "").strip(), f"data/{filename}")
    return abstracts


def scopus_abstracts():
    if not SCOPUS_ABSTRACTS.exists():
        return {}
    return {row["EID"].strip(): (row.get("Abstract", "").strip(), f"data/{SCOPUS_ABSTRACTS.name}")
            for row in read(SCOPUS_ABSTRACTS, "utf-8-sig") if row.get("EID")}


def main():
    records = {r["record_id"]: r for r in read(DATA / "records_deduplicated.csv")}
    pending = [r for r in read(LOG) if r["criterion"] == "Not recorded"]
    previous = {r["record_id"]: r for r in read(OUTPUT)} if OUTPUT.exists() else {}
    from_exports, from_scopus = export_abstracts(), scopus_abstracts()

    rows, missing_eids = [], []
    for entry in pending:
        record = records[entry["record_id"]]
        abstract, source = from_exports.get(entry["record_id"]) or from_scopus.get(record["source_id"]) or ("", "")
        if not abstract and record["database"] == "Scopus":
            missing_eids.append(record["source_id"])
            source = "Pending: Scopus export with Abstract & keywords"
        kept = previous.get(entry["record_id"], {})
        rows.append({
            "record_id": entry["record_id"], "database": record["database"], "source_id": record["source_id"],
            "doi": record["doi"], "title": record["title"], "year": record["year"],
            "abstract": abstract, "abstract_source": source,
            "original_decision": entry["decision"], "original_round": entry["round"],
            **{field: kept.get(field, "") for field in REVIEW},
        })

    with open(OUTPUT, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    batches = [missing_eids[i:i + 50] for i in range(0, len(missing_eids), 50)]
    if batches:
        BATCHES.parent.mkdir(exist_ok=True)
        BATCHES.write_text("\n\n".join(" OR ".join(f"EID({eid})" for eid in batch) for batch in batches) + "\n", encoding="utf-8")

    with_abstract = sum(bool(r["abstract"]) for r in rows)
    print(f"Records to re-screen: {len(rows)}")
    print(f"With abstract: {with_abstract}")
    print(f"Without abstract (Scopus, pending export): {len(missing_eids)} in {len(batches)} batches of up to 50 EIDs")
    print(f"Written: {OUTPUT.relative_to(ROOT).as_posix()} and {BATCHES.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
