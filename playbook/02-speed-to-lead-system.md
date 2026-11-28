# Speed-to-Lead System

Goal: every new trial member gets a personal-feeling message **within 5 minutes**, their membership
answers are **saved forever** (Skool hides them once they leave the trial), and every reply gets
answered fast, even while Jorick is at work.

---

## Layer 1: Instant, automatic (no human needed)

| When | Channel | How | Status |
|---|---|---|---|
| 0 min | Skool DM | **Skool Auto-DM plugin** (Settings → Plugins → Auto DM new members) | ☐ set up |
| 0 min | Lead tracker | **Skool → Zapier plugin** → "New member / answered membership questions" → append row in Google Sheet | ☐ set up |
| 1–5 min | Email | Zapier → Gmail (or your email tool) → "Welcome + book your Clarity Session" | ☐ set up |
| 1–5 min | WhatsApp/SMS (optional) | Zapier → Twilio / WhatsApp Business. **Only if they gave consent** (see below) | ☐ decide |

> Check that your Skool plan includes the Zapier plugin. If it doesn't, the fallback is the
> **daily member export (CSV)**, run through `scripts/import_leads.py` into the tracker. Do this
> at least once a day so no answers are lost.

### Zap recipe (Skool → Sheet → Email)
1. **Trigger:** Skool, "Answered membership questions" (or "New member")
2. **Formatter:** split name → first name; map Q1 = email, Q2 = phone, Q3 = focus
3. **Google Sheets:** *Create spreadsheet row* in `ADHD Masters – Lead Tracker` → sheet `Leads`
   - Joined at = trigger time, Stage = `Joined trial`, Trial ends = +7 days
4. **Gmail:** send Email 1 from `03-7-day-sequence.md` (use the version matching their focus:
   Health / Wealth / Relationships)
5. (Optional) **Delay 60 min → Filter "Call booked" is empty → SMS/WhatsApp touch #1**

### Booking-link automation
- Booking tool (Calendly / Cal.com / TidyCal): call named **"ADHD Clarity Session (30 min)"**
- Booking question: "Email you used in Skool?" (this is what matches the booking to the right lead row)
- Zap: *New booking* → find row by email → Stage = `Call booked`, Call date = booking time
- Reminders from the booking tool: 24h email, 1h SMS (no-show prevention)

### Consent for phone (important)
Today the question says *"What's your phone number? (Reduces bots)"*. That is **not** consent to
be messaged. Change membership question 3 to:
> "Your WhatsApp number? (I'll send your Clarity Session invite + reminders)"

Until then: phone = reminders for calls they booked themselves only.

This covers GDPR/TCPA-style consent. Never add numbers to marketing blasts without it.

---

## Layer 2: Fast human-quality replies (the agent)

When someone **replies**, speed matters most. Options, from fastest to set up to most automated:

### Option A: Phone notifications + agent drafts (start today)
- Skool app push notifications ON for DMs.
- Paste the message to Claude with the `adhd-masters-cm` skill and get a reply in your voice in
  seconds, then copy and send. Works from the toilet at work. 😉

### Option B: Agent watches Skool in your browser (recommended next step)
- On a computer that stays on (home PC/laptop), open Claude Code with Chrome browser access,
  logged into Skool.
- Run: `/loop 5m /adhd-masters-cm check-inbox`
- Every 5 min the agent opens Skool chats, reads new messages, and:
  - **auto-sends** replies in the safe categories (welcome, booking, logistics, "where do I find…"),
  - **drafts but doesn't send** anything sensitive (refunds, price objections, health/crisis,
    anything unclear) and pings you,
  - logs every interaction in the tracker.
- Limit: it only runs while that computer and browser are on.

### Option C: Move the conversation to channels with automation
- Email replies → can be handled by an automated email assistant.
- WhatsApp Business API → can be auto-answered 24/7.
- Use Skool DM as the first touch, and pull people to WhatsApp/email/booking link as fast as possible.

---

## Layer 3: Follow-up for people who don't answer
Covered day-by-day in `03-7-day-sequence.md`. Rule of thumb:
**Every trial member gets a touch every day until they book or cancel.** Each day uses a different
channel and a different angle, and every message makes one small ask.

## Response-time standards
| Situation | Target |
|---|---|
| First DM after joining | < 5 min (automatic) |
| Reply to a lead's message, waking hours | < 5 min (Option B) / < 30 min (Option A) |
| Reply overnight | first thing in the morning, before 9:00 |
| Booking confirmation | instant (booking tool) |
