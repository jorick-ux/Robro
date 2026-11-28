"""Import a Skool member export (CSV) into the lead tracker, so membership answers are never lost.

Usage:  python3 scripts/import_leads.py path/to/skool-members.csv

- Matches columns by keywords (Skool's export column names can change), so it tolerates renames.
- Dedupes on email (falls back to name). Existing rows are only filled where empty, never overwritten.
- New leads get Stage = "Joined trial".
"""
import csv
import sys
from datetime import datetime
from pathlib import Path
from openpyxl import load_workbook

TRACKER = Path(__file__).resolve().parent.parent / "tracker" / "ADHD-Masters-Lead-Tracker.xlsx"

# tracker header -> keywords to look for in the CSV header (lowercase)
MAP = {
    "Joined at": ["joined", "approved", "date"],
    "Name": ["name"],
    "Email": ["best email", "email"],
    "Phone": ["phone"],
    "Focus": ["focused", "improving", "focus"],
}


def pick(headers, keys):
    low = [h.lower() for h in headers]
    for k in keys:
        for i, h in enumerate(low):
            if k in h:
                return headers[i]
    return None


def parse_date(v):
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
                "%m/%d/%Y %H:%M", "%m/%d/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(v.strip().replace("Z", "")[:19], fmt)
        except ValueError:
            pass
    return v or None


def main(csv_path):
    rows = list(csv.DictReader(open(csv_path, newline="", encoding="utf-8-sig")))
    if not rows:
        sys.exit("CSV is empty")
    headers = list(rows[0].keys())
    cols = {}
    for t, keys in MAP.items():
        cand = pick(headers, keys)
        # avoid "Email" matching "first name" etc; prefer separate first/last if present
        cols[t] = cand
    first, last = pick(headers, ["first name"]), pick(headers, ["last name"])
    print("Column mapping:", {k: v for k, v in cols.items()}, "| first/last:", first, last)

    wb = load_workbook(TRACKER)
    ws = wb["Leads"]
    head = {ws.cell(1, c).value: c for c in range(1, ws.max_column + 1)}
    existing = {}
    next_row = 2
    for r in range(2, ws.max_row + 1):
        e = ws.cell(r, head["Email"]).value
        n = ws.cell(r, head["Name"]).value
        if e or n:
            existing[(e or n).strip().lower()] = r
            next_row = r + 1

    added = updated = 0
    for row in rows:
        name = " ".join(x for x in [row.get(first, "") if first else "", row.get(last, "") if last else ""] if x).strip() \
            or (row.get(cols["Name"], "") if cols["Name"] else "")
        rec = {
            "Joined at": parse_date(row.get(cols["Joined at"], "")) if cols["Joined at"] else None,
            "Name": name,
            "Email": (row.get(cols["Email"], "") or "").strip() if cols["Email"] else "",
            "Phone": (row.get(cols["Phone"], "") or "").strip() if cols["Phone"] else "",
            "Focus": (row.get(cols["Focus"], "") or "").strip() if cols["Focus"] else "",
        }
        key = (rec["Email"] or rec["Name"]).strip().lower()
        if not key:
            continue
        if key in existing:
            r = existing[key]
            for k, v in rec.items():
                if v and not ws.cell(r, head[k]).value:
                    ws.cell(r, head[k], v); updated += 1
        else:
            r = next_row; next_row += 1; existing[key] = r
            for k, v in rec.items():
                if v:
                    ws.cell(r, head[k], v)
            ws.cell(r, head["Stage"], "Joined trial")
            ws.cell(r, head["Phone consent?"], "No")
            added += 1
    wb.save(TRACKER)
    print(f"Added {added} new leads, filled {updated} empty fields. Saved {TRACKER}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
