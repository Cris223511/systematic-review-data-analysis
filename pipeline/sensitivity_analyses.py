import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
INDICATORS = {
    "Eligible studies": lambda r: True,
    "With identifiable ML architecture": lambda r: r["ml_architecture"] == "1",
    "With supervised metrics": lambda r: r["supervised_metrics"] == "1",
    "Primary evidence (D1 or D2)": lambda r: r["primary_evidence"] == "1",
    "Translational relevance": lambda r: r["translational"] == "1",
    **{f"Domain {d}": (lambda d: lambda r: r["domain"] == d)(d) for d in ("D1", "D2", "D3", "D4")},
    "Model family: CNN / Deep Learning": lambda r: r["model_family"] == "CNN / Deep Learning",
    "Model family: Traditional ML": lambda r: r["model_family"] == "Traditional ML",
    "Model family: Computer Vision pipelines": lambda r: r["model_family"] == "Computer Vision pipelines",
    "Dataset: Kaggle ASD collections": lambda r: r["dataset_category"] == "Kaggle ASD collections",
}


def read(name):
    with open(DATA / name, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def table(title, notes, base, variant, label):
    width = max(map(len, INDICATORS))
    lines = [title, *notes, "", f"{'Indicator':<{width}}  {'Corpus':>6}  {label:>9}  {'Change':>6}"]
    for name, rule in INDICATORS.items():
        full, alt = sum(map(rule, base)), sum(map(rule, variant))
        lines.append(f"{name:<{width}}  {full:>6}  {alt:>9}  {alt - full:>+6}")
    return lines


def write(name, lines):
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines), end="\n\n")


def main():
    master = read("extraction_master.csv")
    reincluded = {r["record_id"] for r in read("n10_reassessment.csv") if r["decision_v36_v4"] == "Included"}
    write("sensitivity_n10.txt", table(
        "Sensitivity analysis: former N < 10 exclusions",
        [f"Studies re-included in V3.6 and removed in this scenario: {', '.join(sorted(reincluded))}"],
        master, [r for r in master if r["record_id"] not in reincluded], "Without",
    ))
    contextual = read("sjr_contextual_coding.csv")
    undetermined = [r["study"] for r in contextual if r["translational"] not in ("0", "1")]
    write("sensitivity_sjr.txt", table(
        "Sensitivity analysis: inclusion criterion CI(3) (SJR quartile) not applied",
        [
            f"Studies moved to contextual evidence only by CI(3) and added in this scenario: {', '.join(r['study'] for r in contextual)}",
            f"Translational relevance not coded for: {', '.join(undetermined) or 'none'} (counted as 0)",
            f"Longitudinal series across sessions in the added studies: {sum(r['longitudinal_series'].startswith('Yes') for r in contextual)}",
            f"Reports excluded in full text at CI(3) in V4.1 (remaining criteria not assessed), not coded and not added in this scenario: {sum(r['ft_status'] == 'Excluded' and r['ft_criterion'].startswith('CI(3)') for r in read('fulltext_new_candidates.csv'))}",
        ],
        master, master + contextual, "No CI3",
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
