"""Builds tracker/ADHD-Masters-Lead-Tracker.xlsx (empty template with formulas)."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = Path(__file__).resolve().parent.parent / "tracker" / ("ADHD-Masters-Lead-Tracker-GoogleSheets.xlsx" if "--google" in sys.argv else "ADHD-Masters-Lead-Tracker.xlsx")
STAGES = ["Joined trial", "Contacted", "Replied", "Call booked", "Call held", "Converted", "Churned"]
FOCUS = ["Health", "Wealth", "Relationships"]
CHANNELS = ["Skool DM", "Email", "Call", "Community post"]
OUTCOMES = ["No-show", "Held - staying", "Held - unsure", "Held - leaving", "Rescheduled"]
YESNO = ["Yes", "No"]

COLS = [  # (header, width)
    ("Joined at", 17), ("Name", 20), ("Email", 28), ("Main bottleneck", 36),
    ("Focus", 13), ("Trial ends", 12), ("Trial day", 8), ("Stage", 14),
    ("First DM at", 17), ("Mins to first DM", 9), ("Replied?", 9), ("Last contact", 17),
    ("Last channel", 13), ("Next touch (seq. day)", 12), ("Call booked for", 17),
    ("Call outcome", 15), ("Upsell offered", 10), ("Upsell $", 10), ("Paid after trial?", 9),
    ("Churn reason", 26), ("Notes", 40),
]
H = {h: i + 1 for i, (h, _) in enumerate(COLS)}
L = {h: chr(64 + i) if i <= 26 else None for h, i in H.items()}
N_ROWS = 1000

wb = Workbook()
ws = wb.active
ws.title = "Leads"
head_fill = PatternFill("solid", fgColor="1F2937")
for (h, w), c in zip(COLS, range(1, len(COLS) + 1)):
    cell = ws.cell(1, c, h)
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = head_fill
    cell.alignment = Alignment(wrap_text=True, vertical="center")
    ws.column_dimensions[cell.column_letter].width = w
ws.row_dimensions[1].height = 32
ws.freeze_panes = "C2"
ws.auto_filter.ref = f"A1:{chr(64+len(COLS))}{N_ROWS}"

GOOGLE = "--google" in sys.argv
if GOOGLE:
    # Zapier appends after the last non-empty row, so per-row formulas would push new leads to row 1001.
    # Google Sheets: one ARRAYFORMULA in the header row per computed column; empty rows stay truly empty.
    a, i_, st_, td_ = L["Joined at"], L["First DM at"], L["Stage"], L["Trial day"]
    arr = {
        "Trial ends": f'=ARRAYFORMULA(IF(ROW({a}:{a})=1,"Trial ends",IF({a}:{a}="",,{a}:{a}+7)))',
        "Trial day": f'=ARRAYFORMULA(IF(ROW({a}:{a})=1,"Trial day",IF({a}:{a}="",,IF(INT(TODAY()-INT({a}:{a}))>8,8,INT(TODAY()-INT({a}:{a}))))))',
        "Mins to first DM": f'=ARRAYFORMULA(IF(ROW({a}:{a})=1,"Mins to first DM",IF(({a}:{a}="")+({i_}:{i_}=""),,ROUND(({i_}:{i_}-{a}:{a})*1440,0))))',
        "Next touch (seq. day)": f'=ARRAYFORMULA(IF(ROW({a}:{a})=1,"Next touch (seq. day)",IF({a}:{a}="",,IF(REGEXMATCH({st_}:{st_}&"","Call booked|Call held|Converted|Churned"),"-","Day "&{td_}:{td_}))))',
    }
    for h, f in arr.items():
        ws[f"{L[h]}1"] = f

for r in range(2, N_ROWS + 1):
    A = f"{L['Joined at']}{r}"
    if GOOGLE:
        for h in ("Joined at", "First DM at", "Last contact", "Call booked for"):
            ws[f"{L[h]}{r}"].number_format = "yyyy-mm-dd hh:mm"
        ws[f"{L['Trial ends']}{r}"].number_format = "yyyy-mm-dd"
        continue
    ws[f"{L['Trial ends']}{r}"] = f'=IF({A}="","",{A}+7)'
    ws[f"{L['Trial day']}{r}"] = f'=IF({A}="","",MIN(8,INT(TODAY()-INT({A}))))'
    ws[f"{L['Mins to first DM']}{r}"] = (
        f'=IF(OR({A}="",{L["First DM at"]}{r}=""),"",ROUND(({L["First DM at"]}{r}-{A})*1440,0))')
    ws[f"{L['Next touch (seq. day)']}{r}"] = (
        f'=IF({A}="","",IF(OR({L["Stage"]}{r}="Call booked",{L["Stage"]}{r}="Call held",'
        f'{L["Stage"]}{r}="Converted",{L["Stage"]}{r}="Churned"),"-","Day "&{L["Trial day"]}{r}))')
    for h in ("Joined at", "First DM at", "Last contact", "Call booked for"):
        ws[f"{L[h]}{r}"].number_format = "yyyy-mm-dd hh:mm"
    ws[f"{L['Trial ends']}{r}"].number_format = "yyyy-mm-dd"
    ws[f"{L['Upsell $']}{r}"].number_format = '"$"#,##0'

def dv(col, opts):
    v = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
    v.add(f"{L[col]}2:{L[col]}{N_ROWS}")
    ws.add_data_validation(v)

dv("Stage", STAGES); dv("Focus", FOCUS); dv("Last channel", CHANNELS)
dv("Call outcome", OUTCOMES)
for c in ("Replied?", "Upsell offered", "Paid after trial?"):
    dv(c, YESNO)

rng = f"A2:{chr(64+len(COLS))}{N_ROWS}"
st, td = L["Stage"], L["Trial day"]
red = PatternFill("solid", fgColor="FDE2E2")
green = PatternFill("solid", fgColor="DCFCE7")
amber = PatternFill("solid", fgColor="FEF3C7")
ws.conditional_formatting.add(rng, FormulaRule(
    formula=[f'AND(${td}2<>"",${td}2>=4,OR(${st}2="Joined trial",${st}2="Contacted",${st}2="Replied"))'],
    fill=red))  # at risk: day 4+ and no call booked
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'OR(${st}2="Call booked",${st}2="Call held",${st}2="Converted")'], fill=green))
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'${st}2="Replied"'], fill=amber))

# Dashboard
d = wb.create_sheet("Dashboard")
d.column_dimensions["A"].width = 38
d.column_dimensions["B"].width = 14
S = f"Leads!{st}2:{st}{N_ROWS}"
A_ = f"Leads!{L['Joined at']}2:{L['Joined at']}{N_ROWS}"
rows = [
    ("ADHD Masters: Trial → Call Dashboard", None),
    ("Monthly price ($)", 25),
    ("Ad cost per trial ($): fill in", 0),
    ("", None),
    ("Total trials", f'=COUNT({A_})'),
    ("Trials last 7 days", f'=COUNTIFS({A_},">="&(TODAY()-7))'),
    ("Replied", f'=COUNTIF(Leads!{L["Replied?"]}2:{L["Replied?"]}{N_ROWS},"Yes")'),
    ("Calls booked (ever)", f'=COUNTA(Leads!{L["Call booked for"]}2:{L["Call booked for"]}{N_ROWS})'),
    ("Calls held", f'=COUNTIF(Leads!{L["Call outcome"]}2:{L["Call outcome"]}{N_ROWS},"Held*")'),
    ("Converted (paid after trial)", f'=COUNTIF(Leads!{L["Paid after trial?"]}2:{L["Paid after trial?"]}{N_ROWS},"Yes")'),
    ("Churned", f'=COUNTIF({S},"Churned")'),
    ("", None),
    ("Reply rate", "=IFERROR(B7/B5,0)"),
    ("Call booked rate", "=IFERROR(B8/B5,0)"),
    ("Trial → paid conversion", "=IFERROR(B10/B5,0)"),
    ("Conversion WITH call held", f'=IFERROR(COUNTIFS(Leads!{L["Call outcome"]}2:{L["Call outcome"]}{N_ROWS},"Held*",Leads!{L["Paid after trial?"]}2:{L["Paid after trial?"]}{N_ROWS},"Yes")/B9,0)'),
    ("Conversion WITHOUT call", f'=IFERROR((B10-COUNTIFS(Leads!{L["Call outcome"]}2:{L["Call outcome"]}{N_ROWS},"Held*",Leads!{L["Paid after trial?"]}2:{L["Paid after trial?"]}{N_ROWS},"Yes"))/(B5-B9),0)'),
    ("Avg minutes to first DM", f'=IFERROR(AVERAGE(Leads!{L["Mins to first DM"]}2:{L["Mins to first DM"]}{N_ROWS}),"")'),
    ("At risk now (day 4+, no call)", f'=COUNTIFS(Leads!{td}2:{td}{N_ROWS},">=4",Leads!{td}2:{td}{N_ROWS},"<=7",{S},"Joined trial")+COUNTIFS(Leads!{td}2:{td}{N_ROWS},">=4",Leads!{td}2:{td}{N_ROWS},"<=7",{S},"Contacted")+COUNTIFS(Leads!{td}2:{td}{N_ROWS},">=4",Leads!{td}2:{td}{N_ROWS},"<=7",{S},"Replied")'),
    ("", None),
    ("Upsell revenue ($)", f'=SUM(Leads!{L["Upsell $"]}2:{L["Upsell $"]}{N_ROWS})'),
    ("Month-1 revenue per trial ($)", "=IFERROR((B10*B2+B21)/B5,0)"),
    ("Break-even ad cost per trial ($)", "=B22"),
    ("Self-liquidating?", '=IF(B3=0,"fill in ad cost",IF(B22>=B3,"YES ✅","NOT YET"))'),
]
for i, (k, v) in enumerate(rows, 1):
    d.cell(i, 1, k)
    if v is not None:
        d.cell(i, 2, v)
d["A1"].font = Font(bold=True, size=14)
for r in (13, 14, 15, 16, 17):
    d[f"B{r}"].number_format = "0%"
for r in (2, 3, 21, 22, 23):
    d[f"B{r}"].number_format = '"$"#,##0.00'
for r in (2, 3):
    d[f"B{r}"].fill = amber

# Touch log
t = wb.create_sheet("Touch log")
for c, (h, w) in enumerate([("Date/time", 17), ("Email", 28), ("Name", 20), ("Channel", 13),
                            ("Direction (in/out)", 10), ("Sent by (Jorick/agent)", 12),
                            ("Message (short)", 60)], 1):
    cell = t.cell(1, c, h); cell.font = Font(bold=True, color="FFFFFF"); cell.fill = head_fill
    t.column_dimensions[cell.column_letter].width = w
t.freeze_panes = "A2"

OUT.parent.mkdir(exist_ok=True)
wb.save(OUT)
print("saved", OUT)
