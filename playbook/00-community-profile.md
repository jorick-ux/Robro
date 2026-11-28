# ADHD Masters: Community Profile
*Source: public Skool About page (skool.com/adhd-masters), read 2026-11-28. Chats and members not read yet (login needed).*

## Facts
| | |
|---|---|
| Owner | Jorick Sikkes, Amsterdam (Europe/Amsterdam). Bio: "I help ADHD Entrepreneurs master their curse so they can build their best life and business" |
| Audience | **ADHD entrepreneurs**, not ADHD adults in general |
| Tagline | "ADHD Entrepreneurs playing a multiplayer game where they are mastering their curse and turning it into their superpower." |
| Price shown on page | **$47/month** with free trial (Jorick says trials are coming in at $25. **Verify which price is live.**) |
| Trial framing | "7-day tutorial" |
| Members | 1,720 total, ~12 online when checked |
| Skool plan | Pro (Zapier plugin should be available) |
| The call | **"The Clarity Session": free, 30 min, "find your #1 bottleneck"** |
| Ads tracking | Google Ads + Meta Conversions plugins on |

## The offer (page wording)
Join the 7-day tutorial to:
1. Discover true consistency and how you can train it.
2. Go multiplayer with 1,700+ ADHD entrepreneurs.
3. Learn how to use AI agents to outsource repetitive boring work.
4. 🎁 Bonus: find your #1 bottleneck in a free 30-min Clarity Session.

After the tutorial: the **8 games of "Masteria"** in 3 stages:
🥉 master your personal life → 🥈 master your business → 🥇 master helping other ADHD entrepreneurs.

Benefits listed: Unlockable Mastery Games · Standard Mastery Events · ADHD Mastery Community ·
The Clarity Session · Standard Mastery Tools.

## Voice (from the lander)
- **Gaming metaphor everywhere:** tutorial, multiplayer, "ADHD debuff", unlockable games,
  levels, Masteria, "play instead of force".
- Names the pain bluntly with emojis: 😔 frustrated, 😴 tired of chasing new ideas, 😤 angry or ashamed.
- Turns pain into identity: "Good.. That means you're ready to become an ADHD Master 🥷"
- Curse → superpower framing.
- Casual punctuation ("Good..", "So..").
- Ends on a challenge question: "Are you ready to play instead of force this time?"

## Membership questions (current)
1. What are you most focused on improving? Health / Wealth / Relationships
2. What's your best email? *(For bonus gifts)*
3. What's your phone number? *(Reduces bots)*

---

## ⚠️ Issues found that hurt onboarding

1. **Phone consent.** The phone question says *"(Reduces bots)"*, so members did **not** agree to
   be contacted by WhatsApp/SMS. Texting them anyway is a GDPR risk (you're in NL) and feels creepy.
   **Fix:** change it to *"Your WhatsApp number? (I'll send your Clarity Session invite + reminders)"*.
   Until then, use phone only for reminders of calls they booked themselves.
2. **Posting is locked until level 3** (`minPostLevel = 3`). New trial members are level 1, so they
   **can't post an intro or a win** during the tutorial. That kills the "post your first win" loop.
   **Fix:** lower it to level 1, or add a "Welcome / Intro" category new members can post in, or
   make sure the tutorial gets them to level 3 on day 1.
3. **Chat may be locked by level** (the min-chat-level plugin is ON). If trial members can't DM you,
   the 5-minute reply loop breaks. **Check:** Settings → Plugins → Minimum chat level. Make sure
   new members can message (at least you).
4. **Price mismatch.** The page shows $47/month, but you said $25. Make sure the ad, the lander and
   the checkout all say the same price.
