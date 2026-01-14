from openpyxl import load_workbook

XLSX_PATH = "Practical chess endgames (for training).xlsx"
SHEET_NAME = None
OUT_PATH = "fens_2.txt"

START_ROW = 4
END_ROW = 144
COL = 1

wb = load_workbook(XLSX_PATH, data_only=True)
ws = wb[SHEET_NAME] if SHEET_NAME else wb.active

fens = []
for row in range(START_ROW, END_ROW + 1):
    val = ws.cell(row=row, column=COL).value
    if val is None:
        continue
    s = str(val).strip()
    if s:
        fens.append(s)

with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(fens) + ("\n" if fens else ""))

print(f"{len(fens)} lines in {OUT_PATH}")
