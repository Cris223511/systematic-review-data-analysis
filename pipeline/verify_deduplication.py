import csv
import hashlib
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from deduplicate_records import DATA, ROOT, SOURCES, deduplicate, load_records

REFERENCE = DATA / "records_deduplicated.csv"
RESULTS = ROOT / "results"
PAIRS = RESULTS / "duplicate_pairs.csv"
REPORT = RESULTS / "deduplication_check.txt"
COMPARED = ("database", "source_id", "doi", "title", "year", "document_type", "duplicate_of", "match_rule")


def sha256(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main():
    records = deduplicate(load_records())
    with open(REFERENCE, encoding="utf-8", newline="") as handle:
        reference = {row["record_id"]: row for row in csv.DictReader(handle)}

    rerun = {r["record_id"]: r for r in records}
    missing = sorted(set(reference) - set(rerun))
    extra = sorted(set(rerun) - set(reference))
    differences = [
        (record_id, field, reference[record_id][field], rerun[record_id][field])
        for record_id in sorted(set(reference) & set(rerun))
        for field in COMPARED
        if reference[record_id][field] != rerun[record_id][field]
    ]

    RESULTS.mkdir(exist_ok=True)
    pairs = [r for r in records if r["duplicate_of"]]
    with open(PAIRS, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["duplicate_id", "duplicate_database", "kept_id", "kept_database", "match_rule", "doi", "title"])
        for r in pairs:
            kept = rerun[r["duplicate_of"]]
            writer.writerow([r["record_id"], r["database"], kept["record_id"], kept["database"], r["match_rule"], r["doi"], r["title"]])

    counts = {database: sum(r["database"] == database for r in records) for database, _, _ in SOURCES}
    passed = not (missing or extra or differences)
    lines = [
        "Deduplication check",
        f"Run (UTC): {datetime.now(timezone.utc):%Y-%m-%d %H:%M}",
        f"Python: {platform.python_version()} ({platform.system()})",
        "",
        "Source exports (SHA-256 of the repository content, LF line endings; a Windows checkout with CRLF gives other bytes):",
        *[f"  {sha256(DATA / filename)}  data/{filename}  ({counts[database]} records)" for database, filename, _ in SOURCES],
        "",
        "Rules:",
        "  Precedence: Scopus, Web of Science, IEEE Xplore, ACM Digital Library; the first occurrence is kept.",
        "  DOI: first 10.xxxx/... pattern, lower case, trailing period removed.",
        "  Title and year: accents removed, lower case, only a-z and 0-9 kept, same publication year; applied only when the DOI does not match.",
        "  Records without DOI and without title are never matched.",
        "",
        f"Records identified: {len(records)}",
        f"Duplicates by DOI: {sum(r['match_rule'] == 'DOI' for r in records)}",
        f"Duplicates by title and year: {sum(r['match_rule'] == 'Title and year' for r in records)}",
        f"Unique records: {len(records) - len(pairs)}",
        "",
        f"Compared with {REFERENCE.relative_to(ROOT).as_posix()} ({len(reference)} rows, fields: {', '.join(COMPARED)})",
        f"  Missing record IDs: {len(missing)}",
        f"  Extra record IDs: {len(extra)}",
        f"  Field differences: {len(differences)}",
        *[f"    {d[0]} {d[1]}: reference={d[2]!r} rerun={d[3]!r}" for d in differences[:50]],
        f"Result: {'IDENTICAL' if passed else 'DIFFERENT'}",
        f"Pairs written: {PAIRS.relative_to(ROOT).as_posix()} ({len(pairs)} rows)",
    ]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
