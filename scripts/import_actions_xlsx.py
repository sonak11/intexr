#!/usr/bin/env python3
"""Copy labels from the filled spreadsheet back into annotation/actions_sheet.csv (matched by the hidden key column).

  python3 scripts/import_actions_xlsx.py annotation/actions_sheet_filled.xlsx
  python3 scripts/label_actions.py score annotation/actions_sheet.csv
"""
import csv
import sys

import openpyxl

STATUSES = {"keep", "revised", "removed", "hedged"}
src = sys.argv[1]
dst = sys.argv[2] if len(sys.argv) > 2 else "annotation/actions_sheet.csv"
ws = openpyxl.load_workbook(src, data_only=True)["Labels"]
hdr = [c.value for c in ws[1]]
ki, ai, ni = hdr.index("key"), hdr.index("YOUR ANSWER (pick)"), hdr.index("Note (optional)")
got = {}
for row in ws.iter_rows(min_row=2, values_only=True):
    if row[ki]:
        a = (row[ai] or "").strip().lower()
        got[row[ki]] = (a if a in STATUSES else "", (row[ni] or "").strip())
with open(dst) as f:
    rows = list(csv.DictReader(f))
fields = list(rows[0].keys())
n = 0
for r in rows:
    if r["key"] in got and got[r["key"]][0]:
        r["human_action"], r["note"] = got[r["key"]]
        n += 1
with open(dst, "w", newline="") as f:
    w = csv.DictWriter(f, fields)
    w.writeheader()
    w.writerows(rows)
print(f"imported {n} of {len(rows)} labels into {dst}")
