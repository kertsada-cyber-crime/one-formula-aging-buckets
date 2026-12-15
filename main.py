#!/usr/bin/env python3
"""One Formula: AR Aging Buckets in a Single Spill.

Writes the entry text (one reusable spreadsheet formula + tiny example
table + when-to-use line + error checklist) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""
import os

FORMULA = (
    '=LET(d,$E$1-B2:B100,b,B2:B100<>"",'
    'VSTACK({"Bucket","Invoices","Amount"},'
    'HSTACK("Current",SUMPRODUCT(b*(d<=0)),SUMPRODUCT(b*(d<=0)*C2:C100)),'
    'HSTACK("1-30",SUMPRODUCT(b*(d>0)*(d<=30)),SUMPRODUCT(b*(d>0)*(d<=30)*C2:C100)),'
    'HSTACK("31-60",SUMPRODUCT(b*(d>30)*(d<=60)),SUMPRODUCT(b*(d>30)*(d<=60)*C2:C100)),'
    'HSTACK("61-90",SUMPRODUCT(b*(d>60)*(d<=90)),SUMPRODUCT(b*(d>60)*(d<=90)*C2:C100)),'
    'HSTACK("90+",SUMPRODUCT(b*(d>90)),SUMPRODUCT(b*(d>90)*C2:C100))))'
)
# NOTE: VSTACK/HSTACK (not a {...} array literal with formulas inside) so the
# formula pastes cleanly into BOTH Google Sheets and Excel 365. Excel array
# constants may hold only literals, never SUMPRODUCT calls.

ENTRY = (
    "AR aging, one cell. Sheets/Excel 365. Paste in E3. "
    "A=invoice, B=due, C=amount, E1=as-of.\n"
    + FORMULA
    + "\nExample, E1=15 Dec 2026:\n"
    "101|2026-12-20|500\n"
    "102|2026-12-10|300\n"
    "103|2026-11-01|200\n"
    "104|2026-09-01|100\n"
    "Result:\n"
    "Bucket|Invoices|Amount\n"
    "Current|1|500\n"
    "1-30|1|300\n"
    "31-60|1|200\n"
    "61-90|0|0\n"
    "90+|1|100\n"
    "Use: month-end before chasing payments - one paste replaces "
    "5 manual totals.\n"
    "Check: short range - extend :100. B text - format as Date. "
    "C text - clean to numbers. B blank - row skipped, fill due date. "
    "E1 blank - enter as-of date. Locale ; - swap , for ;."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
