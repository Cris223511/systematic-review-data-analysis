import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFICATION = ROOT / "data" / "verification_authors.csv"
REPORT = ROOT / "results" / "rescreening_agreement.txt"
OPPOSITE = {"Eligible": "Excluded", "Excluded": "Eligible"}


def cohen_kappa(pairs):
    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum(first[c] * second[c] for c in set(first) | set(second)) / (n * n)
    return observed, (observed - expected) / (1 - expected) if expected < 1 else 1.0


def main():
    lines = ["Agreement between the AI decisions and the authors' verification (V4.1)"]
    if not VERIFICATION.exists():
        lines.append("No verification imported yet (run pipeline/import_screening.py).")
    else:
        with open(VERIFICATION, encoding="utf-8", newline="") as handle:
            rows = [r for r in csv.DictReader(handle) if r["author_answer"]]
        lines.append(f"Verified rows: {len(rows)}")
        for sheet in sorted({r["sheet"] for r in rows}):
            part = [r for r in rows if r["sheet"] == sheet]
            agree = sum(r["author_answer"] == "Agree" for r in part)
            lines.append(f"  {sheet}: {len(part)} verified, {agree} agree ({agree / len(part):.1%})")
        pairs = [(r["ai_decision"], r["ai_decision"] if r["author_answer"] == "Agree" else OPPOSITE[r["ai_decision"]]) for r in rows]
        if pairs:
            observed, kappa = cohen_kappa(pairs)
            lines += [f"Observed agreement: {observed:.1%}", f"Cohen's kappa: {kappa:.2f}",
                      "Contingency (AI / authors):", *[f"  {a} / {b}: {c}" for (a, b), c in sorted(Counter(pairs).items())]]
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
