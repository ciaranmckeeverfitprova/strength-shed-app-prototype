# Founder Freedom AI: service-business carousel series

Three carousels for owners of service businesses (gyms, coaches, consultants, clinics). All slides are 1080x1350, numbered in posting order. Each deck folder has a matching `.zip`.

| Deck | Slides | Job | Hook type | CTA |
|---|---|---|---|---|
| 01 The Christmas Rota | 8 | Your AI team covers Christmas | Recognition plus a visual pattern interrupt (a rota with "YOU" in every slot) | DM "ROTA" |
| 02 The Cost of Waiting | 10 | Getting over the fear of investing to get time back | Identity reversal plus loss framing ("The most expensive employee in your business is you.") | DM "TIME" |
| 03 Five Jobs | 8 | A saveable value post | Curiosity gap (5 blanked-out jobs, "#3 is quietly costing you money") | DM the number 1–5 |

## Research the decks are built on
- **Admin load.** UK owners spend about 11 hrs/week on admin and finance (Amex / Small Business Saturday UK, 1,000 owners). Another 2025 UK survey (NerdWallet) puts it at 7.3 hrs/week, or 21% of leadership time.
- **Guilt.** 70% of business leaders feel guilty taking time off (Uswitch, 2025).
- **Christmas.** Nearly a third of UK SME owners have given up time on Christmas Day to check or send work emails (UK survey of 1,000+ businesses). Older surveys found more than half plan to work through the festive period.
- **Loss aversion.** A loss feels roughly twice as strong as an equal gain (Kahneman & Tversky). In a Management Science study, framing a decision around losses made people more willing to delegate it to AI. That's why deck 02 reframes the spend as money already being lost.
- **Common objections to automating.** Cost, "what if it doesn't work", losing the human touch, and no time to set it up. These are the four fears in deck 02.
- **Hook mechanics.** Curiosity gap (Loewenstein's information-gap theory), a visual pattern interrupt on slide 1, and few words on the cover.

## Captions

### 01 The Christmas Rota
Who's covering your business this Christmas? 🎄

Be honest. It's you. Every enquiry, every failed payment, every "can I move my session?" lands on your phone. Even on the 25th.

You're not short on discipline. Your business just has one employee who never clocks off.

So I build service businesses an AI team that covers the front desk, accounts, client care and content, 24/7. Everything still gets done. Just not by you.

👉 DM me "ROTA" and I'll show you exactly what your AI team would cover this Christmas.

### 02 The Cost of Waiting
The most expensive employee in your business is you.

The average UK owner spends around 11 hours a week on admin. Price that at your hourly rate and you get an invoice you've been paying for years, in evenings, weekends and Christmases.

So why haven't you fixed it? Loss aversion. Spending money feels about twice as painful as gaining the same value back in time. Your brain protects the money and lets the hours go.

Swipe for the 4 fears that keep owners stuck, and the reframe for each.

Then stop asking "can I afford this?" and start asking "what is another year of this costing me?"

👉 DM me "TIME" and I'll map where your hours are going.

### 03 Five Jobs
5 jobs you should never do by hand again. (Save this one 📌)

If you run a gym, a clinic, a coaching or a consulting business, at least 3 of these are eating your week right now:
1. Replying to new enquiries
2. Onboarding new clients
3. Chasing failed payments (the one quietly costing you money)
4. Client check-ins
5. Writing a week of content

Together, these save my clients 20+ hours every single week.

👉 Which one is eating your week? DM me the number and I'll show you how I'd automate it.

## Re-render
```
cd source
python3 gen.py
node render.cjs out          # needs Playwright + Chromium
```

---

## 04 Christmas, Scheduled (the offer, 9 slides, DM "SORTED")
**Hook:** a phone lock screen at 09:00 on Christmas Day, with Instagram and Facebook "your post has been published" notifications. Headline: "Post all Christmas. Without opening Instagram once."

**Flow:** the December problem (feeds go quiet before January, the busiest month for booking) → calendar of the 2-week Christmas gap → the offer → what's included → 3 steps → the same calendar, now full → price → CTA.

**Pricing:** £297 one-off for 5 weeks of content, Mon 7 Dec to Sun 10 Jan (normally about £519 at £450/month). If they stay on in January, the £297 comes off their first month. Orders close at 12pm on Fri 4 Dec. 5 spaces.

**Caption**

Christmas Day, 9am. Your post goes live. You're still in your pyjamas. 🎄

Most service businesses go quiet over Christmas, right before January, when people finally book the gym, the coach, the clinic. Then they start the year cold.

This year, my AI team will create your content from your own photos and videos (carousels, edited reels, captions) and schedule it all to Facebook and Instagram for 5 weeks, from Monday 7 December to Sunday 10 January.

You send your photos. That's it.

🎁 £297 for all 5 weeks (normally £519)
✅ Stay on in January and your £297 comes off your first month
⏰ Closes 12pm this Friday (4 December), so everything's built and running before I take Christmas off too. 5 spaces.

👉 DM me "SORTED" and I'll send you everything you need to get started.

Rebuild with `python3 gen_offer.py && node render.cjs out d`.
