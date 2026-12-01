import csv
import sys
from datetime import date
from pathlib import Path

from openpyxl import load_workbook

DATA = Path(__file__).resolve().parent.parent / "data"
OUTPUT = DATA / "verification_authors.csv"
SHEETS = {
    "1_Elegibles": ("Eligible", "Full text", 12, 13),
    "2_Excluidos_texto": ("Excluded", "Full text", 9, 10),
    "3_Excluidos_cribado": ("Excluded", "Title/abstract", 8, 9),
}
ANSWERS = {"de acuerdo": "Agree", "no de acuerdo": "Disagree"}
FIELDS = ["record_id", "sheet", "stage", "ai_decision", "author_answer", "comment", "reviewers", "imported_on"]


def main(workbook, reviewers):
    if not reviewers.strip():
        sys.exit("Name the people who filled in the workbook.")
    book = load_workbook(workbook, read_only=True, data_only=True)
    rows = []
    for sheet, (ai_decision, stage, answer_col, comment_col) in SHEETS.items():
        for values in book[sheet].iter_rows(min_row=2, values_only=True):
            if not values or not values[0]:
                continue
            answer = ANSWERS.get(str(values[answer_col - 1] or "").strip().lower(), "")
            rows.append({
                "record_id": values[0], "sheet": sheet, "stage": stage, "ai_decision": ai_decision,
                "author_answer": answer, "comment": values[comment_col - 1] or "",
                "reviewers": reviewers if answer else "", "imported_on": date.today().isoformat() if answer else "",
            })
    with open(OUTPUT, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    answered = [r for r in rows if r["author_answer"]]
    print(f"{OUTPUT.name}: {len(rows)} rows, {len(answered)} answered, {sum(r['author_answer'] == 'Disagree' for r in answered)} disagreements")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit('Usage: python3 pipeline/import_screening.py Verificacion_Christopher.xlsx "Reviewer names"')
    sys.exit(main(sys.argv[1], sys.argv[2]))
