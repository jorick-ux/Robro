# Speed-to-Lead System (email + Skool only)

Goal: every new trial member gets the call invite **within 5 minutes**, their membership answers
are **saved forever** (Skool hides them once they leave the trial), and every reply gets answered fast.

Channels: **Skool DM + email**. Phone/WhatsApp dropped (bad numbers, low reach).

## Membership questions (current)
1. What are you most focused on improving? Health / Wealth / Relationships
2. What's your best email? (For bonus gifts)
3. What's your main bottleneck right now?

Question 3 is the most valuable data you have: it's the opener for the Clarity Session and for every follow-up.

---

## Layer 1: Instant (live ✅)
**Skool Auto-DM, 1–5 min after joining:**
> Hey #NAME# ❤️‍🔥
>
> Congrats on starting your adventure to master life and business with ADHD!
>
> My goal is to help you do so to the best of my ability so if you're up for it I would love to meet you.
>
> Here's my link: https://calendly.com/jorick-adhd-masters/free-clarity-session-30min
>
> See you soon?

---

## Layer 2: Zapier (to set up)

Google Sheet: **"ADHD Masters – Lead Tracker"** in your Google Drive, tab `Leads`:
https://docs.google.com/spreadsheets/d/1KV73ptWdKGrVG_dtNx0OEwF6fD8B3iBCqDj3Uy5E3zg/edit

> ⚠️ The computed columns (Trial ends, Trial day, Mins to first DM, Next touch) are **one formula in
> the header row** each. Don't type over those header cells, and don't fill formulas down: Zapier adds
> each new lead below the last non-empty row.

Columns Zapier fills: `Joined at`, `Name`, `Email`, `Main bottleneck`, `Focus`, `Stage`.
Everything else (trial day, at-risk colour, dashboard) calculates on its own.

### Zap 1: New member → Sheet → welcome email
| Step | App | Setting |
|---|---|---|
| 1. Trigger | **Skool**, *New Answered Membership Questions* (or *New Paid Member* if that's all you see) | Connect Skool: in Skool go to Settings → Plugins → **Zapier**, copy the API key, paste it in Zapier |
| 2. Action | **Google Sheets**, *Create Spreadsheet Row* | Spreadsheet = ADHD Masters – Lead Tracker, worksheet = `Leads`. Map: Joined at = *zap trigger time* (`{{zap_meta_human_now}}`), Name, Email = answer Q2, Focus = answer Q1, Main bottleneck = answer Q3, Stage = `Joined trial` |
| 3. Action | **Gmail** (or your email tool), *Send Email* | To = answer Q2. Email 1 from `03-7-day-sequence.md`, mentioning their bottleneck |

**Test:** join with a test account and answer the questions. Within a minute you should see a new
row in the sheet and the email in that inbox.

### Zap 2: Calendly booking → update the sheet
| Step | App | Setting |
|---|---|---|
| 1. Trigger | **Calendly**, *Invitee Created*. Event = Free Clarity Session 30min | |
| 2. Action | **Google Sheets**, *Lookup Spreadsheet Row* | Column = `Email`, value = invitee email |
| 3. Action | **Google Sheets**, *Update Spreadsheet Row* (only continue if found) | Stage = `Call booked`, Call booked for = event start time |

Add a question to the Calendly event: **"Email you used to join ADHD Masters?"** People often book
with a different email. If the lookup fails, Zap 2 can look up that answer instead.

### Zap 3 (optional): Calendly cancel → back to follow-up
Trigger *Invitee Canceled*, then Lookup row, then Update Stage = `Replied`, Notes = "cancelled call".

### Fallback if the Skool trigger isn't available
Export members from Skool once a day and run:
```bash
python3 scripts/import_leads.py ~/Downloads/skool-members.csv
```

---

## Layer 3: Fast replies when they answer
### Option A: Phone notifications + agent drafts (works today)
Skool app push notifications ON. Paste the message to Claude (skill `adhd-masters-cm`, command
`reply`) and get a reply in your voice, then copy and send.

### Option B: Agent watches Skool in your browser
Claude with Chrome access on a computer that stays on, logged into Skool:
`/loop 5m /adhd-masters-cm check-inbox`. Safe replies get sent, sales and sensitive ones get drafted
for you, and everything is logged. It only runs while that computer and browser are on.

## Response-time standards
| Situation | Target |
|---|---|
| Call invite after joining | < 5 min (Auto-DM ✅) |
| Reply to a lead's message, waking hours | < 5 min (B) / < 30 min (A) |
| Overnight | before 9:00 Amsterdam time |
