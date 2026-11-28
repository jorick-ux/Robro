# Robro: ADHD Masters Community Manager

The agent and playbooks that run onboarding for the **ADHD Masters** Skool community.
**Current mission:** get every trial member on a free 30-min Clarity Session in their first 7 days,
so that at least 1 in 2 trials converts and ads pay for themselves in month 1.

| File | What it is |
|---|---|
| `playbook/00-community-profile.md` | Offer, voice, membership questions + **4 onboarding issues to fix now** |
| `playbook/01-the-math-and-the-goal.md` | Self-liquidating math and funnel targets |
| `playbook/02-speed-to-lead-system.md` | 5-minute follow-up setup (Skool Auto-DM, Zapier, email, agent inbox watch) |
| `playbook/03-7-day-sequence.md` | Day-by-day messages, trial → Clarity Session |
| `.claude/skills/adhd-masters-cm/SKILL.md` | The community-manager agent (`check-inbox`, `follow-ups`, `reply`, `daily-report`, `community-pulse`) |
| `tracker/ADHD-Masters-Lead-Tracker.xlsx` | Leads, dashboard and touch log (Excel version, used by `import_leads.py`) |
| `tracker/ADHD-Masters-Lead-Tracker-GoogleSheets.xlsx` | Google Sheets build (header-row formulas, safe for Zapier). Live copy: [Google Sheet](https://docs.google.com/spreadsheets/d/1KV73ptWdKGrVG_dtNx0OEwF6fD8B3iBCqDj3Uy5E3zg/edit) |
| `scripts/import_leads.py` | Import a Skool member CSV into the tracker (dedupes on email) |
| `scripts/build_tracker.py` | Rebuilds the blank tracker (`--google` for the Sheets version) |

```bash
python3 scripts/import_leads.py ~/Downloads/skool-members.csv
```
