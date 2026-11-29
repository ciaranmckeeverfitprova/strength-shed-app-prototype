"""Writes caption.md and publishing_instructions.md for each day, plus the master overview.
Run after build.py:  python3 write_docs.py"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTA_STD = ("Want five weeks of content taken care of so you can actually enjoy Christmas?\n\n"
           "DM me the word CHRISTMAS and I'll personally be in touch with the details.")
BASE_TAGS = "#fitnessbusiness #gymowner #personaltrainer #onlinecoach #ptbusiness #gymownersuk #personaltraineruk #irishfitness #fitnessmarketing #founderfreedomai"

DAYS = [
 dict(key='mon', folder='01_Monday_Announcement', date='Monday 30 November 2026', theme='The official announcement',
  objective='Introduce the Christmas Content Takeover and make fitness business owners aware of it. Establish what is included, how simple the process is, the four-business limit and the Friday 6pm deadline.',
  post='12:30', stories=[('S1_attention', '09:00', 'Add a POLL sticker in the empty lower half: "Are you taking Christmas off?" with the options "Fully off" and "Laptop\'s coming too".'),
                          ('S2_desire', '13:00', 'Optional: add a link sticker to the Monday carousel post.'),
                          ('S3_action', '19:30', 'Optional: add a COUNTDOWN sticker named "Christmas Content Takeover closes", set to Fri 4 Dec, 18:00.')],
  actions=['Set up a saved reply (quick reply) for the keyword CHRISTMAS so you can respond fast and personally.',
           'Have your Google Drive template ready (folders: Videos / Images / Branding) to share once someone secures a space.',
           'Pin this carousel to your profile for the week.',
           'Tell me as soon as a space is confirmed and paid, so the status file stays accurate.'],
  urgency='Four fitness businesses in total. Closes Friday 4 December at 6pm (UK), or sooner if all four spaces are filled. Do not state a "remaining spaces" number today.',
  caption="""Fitness business owners: what if you could take Christmas off without your marketing taking Christmas off too? 🎄

Introducing the Christmas Content Takeover, my final offer of 2026.

For five full weeks, from Monday 7 December to Sunday 10 January, my AI team plans, designs, edits and writes your content, under my personal supervision. You approve it, and I schedule it. One post, every single day. 35 posts in total.

Here's what's included:
• Content strategy and planning
• Professionally designed, branded carousels
• Reels edited from your existing footage, with subtitles, titles and hooks
• Image-based posts
• Captions written in your tone of voice
• Christmas and New Year content
• Strategic January lead-generation content
• Approval and scheduling

Your part is simple. Upload your existing photos and videos to your own Google Drive, join one onboarding call on Saturday 5 December, and approve your content. Nothing goes live without your OK.

I'm only taking on four fitness businesses, because I personally supervise every account and everything has to be ready before Christmas.

Applications close on Friday 4 December at 6pm (UK), or as soon as all four spaces are filled.

""" + CTA_STD, tags=BASE_TAGS + " #contentcreation"),

 dict(key='tue', folder='02_Tuesday_Client_Results', date='Tuesday 1 December 2026', theme='Client results and credibility',
  objective='Build trust by showing the practical value of having content managed: no editing, designing or caption-writing, less decision fatigue, consistent posting and more time for coaching, the business and life. Then connect it to the Christmas Content Takeover.',
  post='12:30', stories=[('S1_attention', '09:00', 'Add an EMOJI SLIDER sticker (😩) in the lower half: "How much of your week goes on content?"'),
                          ('S2_desire', '13:00', 'No sticker needed.'),
                          ('S3_action', '19:30', 'Optional: COUNTDOWN sticker to Fri 4 Dec, 18:00.')],
  actions=['No verified testimonials or results were found in the project assets, so this carousel shows practical benefits only, with no statistics. If you have a genuine client testimonial or screenshot (with their permission), send it and I will add it as an extra slide.',
           'Tell me about any confirmed, paid bookings.'],
  urgency='Closes Friday 4 December at 6pm (UK). Four businesses in total. No remaining-space numbers unless confirmed.',
  caption="""What would you do with the time you currently spend creating content?

Be honest. How many evenings this month went on editing a reel, fiddling with a carousel or staring at a blank caption?

When I manage a client's content, those jobs leave their to-do list completely:
✔️ Reels, edited
✔️ Carousels, designed
✔️ Captions, written
✔️ Every post, planned in advance
✔️ Everything, scheduled

No more deciding what to post every day. No more guilt when the feed goes quiet. Just consistent content, and more time for coaching, running the business and actually having a life.

The Christmas Content Takeover gives you exactly that for five full weeks over Christmas and New Year: 35 posts, from Monday 7 December to Sunday 10 January.

Four fitness businesses only. Closes Friday 4 December at 6pm (UK).

Want five weeks of content off your plate this Christmas?

DM me the word CHRISTMAS and I'll personally be in touch with the details.""", tags=BASE_TAGS + " #socialmediamanagement"),

 dict(key='wed', folder='03_Wednesday_Pain_Points', date='Wednesday 2 December 2026', theme='Pain points and emotional connection',
  objective='Make fitness business owners recognise their own December: reels at 10pm, carousels between sessions, guilt about inconsistency, the laptop on Christmas Eve and a January with no plan. Contrast it with five weeks managed, and sell the emotional outcome: being present with family.',
  post='19:30', stories=[('S1_attention', '09:00', 'Add a POLL sticker: "Been there?" with the options "Every year" and "Not me".'),
                          ('S2_desire', '13:00', 'No sticker needed.'),
                          ('S3_action', '20:00', 'Optional: COUNTDOWN sticker to Fri 4 Dec, 18:00.')],
  actions=['Evening posting is recommended today, when your audience is most likely to feel this (it is a recommendation, not analytics-based).',
           'Tell me about any confirmed, paid bookings.'],
  urgency='Applications close this Friday, 4 December, at 6pm (UK).',
  caption="""Are you actually taking Christmas off, or just working from a different room?

I spent years as a PT and online fitness coach, so I know how December goes. Reels edited at 10pm. Carousels thrown together between sessions. That nagging guilt when you haven't posted for a few days. The laptop coming out on Christmas Eve, "just for ten minutes".

Then January lands, the month your audience is most ready to start, and you're building content from scratch.

This year can be different.

With the Christmas Content Takeover, five weeks of your content is planned, created and approved before Christmas. Your business stays visible. Your posts go out every day. And you get to be properly present with your family.

Four fitness businesses only. Applications close this Friday, 4 December, at 6pm (UK).

Want a Christmas that actually feels like Christmas?

DM me the word CHRISTMAS and I'll personally be in touch with the details.""", tags=BASE_TAGS + " #businessowner"),

 dict(key='thu', folder='04_Thursday_Behind_The_Scenes', date='Thursday 3 December 2026', theme='Curiosity and behind the scenes',
  objective='Show exactly how the service works (raw files, brand analysis, strategy, creation, approval, scheduling), how little the client has to do, and remove the "generic AI content" objection with personal supervision and client approval. Remind people applications close tomorrow at 6pm.',
  post='12:30', stories=[('S1_attention', '09:00', 'Add a QUESTIONS sticker: "Ask me anything about how it works".'),
                          ('S2_desire', '13:00', 'Reply to any questions from S1 as follow-up Stories if useful.'),
                          ('S3_action', '19:30', 'Add a COUNTDOWN sticker to Fri 4 Dec, 18:00 (recommended today).')],
  actions=['Block out time on Saturday 5 December for onboarding calls.',
           'Tell me about any confirmed, paid bookings before Friday 8am, so Friday\'s availability wording is accurate.'],
  urgency='Applications close TOMORROW, Friday 4 December, at 6pm (UK), or sooner if all four spaces are filled.',
  caption="""What actually happens when you hand your content over to my AI team? 👀

Here's the whole process:
1. You upload your existing videos, images and branding to your own Google Drive
2. We have one onboarding call on Saturday 5 December
3. My AI team analyses your posts, branding and tone of voice
4. We plan, design, edit and write five weeks of content
5. You approve it (nothing goes live without your OK)
6. I schedule it, and publishing starts on Monday 7 December

"Won't it look like generic AI content?" Fair question. Everything is built from your footage, your branding and your voice. Every account is supervised by me personally. And you keep full creative control through the approval process.

AI does the heavy lifting. You get your time back.

Applications close tomorrow, Friday 4 December, at 6pm (UK), or sooner if all four spaces are filled.

Want to hand your content over this Christmas?

DM me the word CHRISTMAS and I'll personally be in touch with the details.""", tags=BASE_TAGS + " #aiautomation"),

 dict(key='fri', folder='05_Friday_Final_Deadline', date='Friday 4 December 2026', theme='Final opportunity',
  objective='Convert interested prospects before the 6pm deadline: summarise everything included and the timeline (onboarding Saturday, publishing Monday), show the cost of doing nothing in time and workload, and close with a calm, genuine deadline.',
  post='09:00', stories=[('S1_attention', '08:30', 'Add a COUNTDOWN sticker set to Fri 4 Dec, 18:00.'),
                          ('S2_desire', '11:00', 'No sticker needed.'),
                          ('R1_midday_reminder_OPTIONAL', '12:00', 'OPTIONAL. Post only if spaces remain. Do not post if the offer has sold out.'),
                          ('S3_action', '15:00', 'Check the availability line matches reality before posting.'),
                          ('R2_final_hour_reminder_OPTIONAL', '17:00', 'OPTIONAL. Post only if spaces remain. Do not post if the offer has sold out.')],
  actions=['Before posting slide 6 (availability) and Story S3: confirm the number of paid bookings. If you have confirmed it, both show "X of 4 spaces remaining"; otherwise they show the general "four spaces in total" wording.',
           'If all four spaces are filled at any point today, stop posting and post nothing further.',
           'At 6pm, the offer closes. Tell me the final number of bookings and whether you want the Saturday contingency.'],
  urgency='Closes TONIGHT at 6pm (UK), or sooner if all four spaces are filled.',
  caption="""At 6pm tonight, my final offer of 2026 closes.

The Christmas Content Takeover:
📅 Five weeks of content, Monday 7 December to Sunday 10 January
📲 35 posts, one every day
🎨 Branded carousels
🎬 Reels edited from your footage
✍️ Captions in your tone of voice, plus scheduling
🎄 Christmas, New Year and January lead-generation content

Onboarding is tomorrow, Saturday 5 December. Publishing starts on Monday.

If you leave it, the next five weeks still need content. It either comes out of your evenings and your Christmas, or your feed goes quiet right before January.

If you'd rather spend the break with your family while your business stays visible, this is the last chance this year.

Four fitness businesses only. Closes at 6pm (UK) tonight, or as soon as the spaces are filled.

""" + CTA_STD, tags=BASE_TAGS + " #christmasmarketing"),

 dict(key='sat', folder='06_Saturday_Conditional_Offer', date='Saturday 5 December 2026', theme='Conditional final opportunity',
  objective='Only if you have personally confirmed that one genuine space remains: secure one final client who can pay by 1pm (UK) and onboard the same afternoon.',
  post='08:30', stories=[('S1_attention', '08:45', 'Add a COUNTDOWN sticker to Sat 5 Dec, 13:00.'),
                          ('S2_desire', '10:00', 'No sticker needed.'),
                          ('S3_action', '11:30', 'No sticker needed.')],
  actions=['CONDITIONAL. DO NOT PUBLISH WITHOUT YOUR APPROVAL.',
           'Publish only if you have personally confirmed that exactly one genuine space remains, and you have authorised the contingency (saturday_contingency_authorised = true in the status file).',
           'Never say the original spaces sold out, or that a space was "released", unless you confirm that is true.',
           'Be ready to run an onboarding call on Saturday afternoon.'],
  urgency='Secure by 1pm (UK) today. Onboarding this afternoon. Publishing begins Monday 7 December, subject to receiving assets and approvals.',
  caption="""One final space. One final opportunity.

I have one space left on the Christmas Content Takeover.

Five weeks of done-for-you content, one post every day, from Monday 7 December to Sunday 10 January. Branded carousels, edited reels, captions in your voice, Christmas and January content, plus approval and scheduling.

Because everything has to be ready before Christmas, this one moves fast:
• Secure your space by 1pm (UK) today
• Onboarding call this afternoon
• Publishing begins Monday 7 December (subject to receiving your assets and approvals)

Want the final space?

DM me the word CHRISTMAS and I'll personally be in touch straight away.""", tags=BASE_TAGS + " #christmasmarketing"),
]


def files(folder, sub):
    return sorted(p.name for p in (ROOT / folder / sub).glob('*.png'))


for d in DAYS:
    f = ROOT / d['folder']
    conditional = d['key'] == 'sat'
    head = '> **CONDITIONAL — DO NOT PUBLISH WITHOUT MY APPROVAL.**\n\n' if conditional else ''
    (f / 'caption.md').write_text(f"# Caption: {d['date']}\n\n{head}Copy everything between the lines.\n\n---\n\n{d['caption']}\n\n.\n.\n.\n{d['tags']}\n\n---\n", encoding='utf-8')
    car = files(d['folder'], 'carousel')
    st = files(d['folder'], 'stories')
    story_rows = '\n'.join(f"| {t} | `stories/{next((n for n in st if s in n), s)}` | {note} |" for s, t, note in d['stories'])
    (f / 'publishing_instructions.md').write_text(f"""# {d['date']}: {d['theme']}

{head}**Objective:** {d['objective']}

**Urgency / availability:** {d['urgency']}

## Carousel ({len(car)} slides)
- **Recommended posting time:** {d['post']} UK. This is a recommendation; no audience analytics were available. Check Instagram Insights > Most active times and adjust if different.
- **Upload in this order:**
""" + ''.join(f"  {k}. `carousel/{n}`\n" for k, n in enumerate(car, 1)) + f"""- **Caption:** `caption.md`, ready to paste (it includes the hashtags).

## Stories (1080 x 1920)
| Time (UK) | File | Sticker / note |
|---|---|---|
{story_rows}

Keep sticker placement in the empty lower-middle area, above the reply bar.

## Action required from you
""" + ''.join(f"- {a}\n" for a in d['actions']) + """
## Checks before posting
- The keyword is **CHRISTMAS**: no price, no Calendly link, no "book a call" link.
- Nothing is published automatically. You post everything yourself.
""", encoding='utf-8')

# master overview
rows = '\n'.join(f"| {d['date']} | {d['theme']} | {d['post']} | " + ', '.join(f"{t}" for _, t, _ in d['stories']) +
                 f" | `{d['folder']}/` |" for d in DAYS)
(ROOT / '00_Campaign_Overview' / 'Campaign_Overview.md').write_text(f"""# The Christmas Content Takeover: campaign overview

**Founder Freedom AI's final offer of 2026, for four fitness businesses (UK and Ireland).**

> Your business stays visible. Your content is taken care of. Your Christmas belongs to you.

## The offer (public facts)
- Five full weeks of content, **Monday 7 December 2026 to Sunday 10 January 2027**. One post every day, **35 posts**.
- Strategy and planning, branded carousels, reels edited from existing footage (subtitles, titles, hooks), image posts, captions in the client's tone of voice, Christmas, New Year and January lead-generation content, approval and scheduling.
- Produced by the AI team under personal supervision. The client approves everything.
- **Four spaces.** The deadline is **Friday 4 December 2026, 6pm UK**, or when all four are filled, whichever comes first.
- Onboarding call: **Saturday 5 December**. Publishing begins: **Monday 7 December**.
- **CTA everywhere:** DM the word **CHRISTMAS**.

## Never say publicly
Price · monthly rates · subscription options · Calendly or booking links · testimonials, results, hours saved or enquiries that aren't verified · guarantees · a remaining-space number that isn't verified · artificial scarcity.

## Publishing schedule (times are recommendations, UK)
| Day | Carousel theme | Carousel time | Stories | Folder |
|---|---|---|---|---|
{rows}

Saturday is **CONDITIONAL**: publish only with your explicit approval, and only if one genuine space remains.

## How each day arrives
At 8am (UK) each day, the scheduled delivery sends you that day's Story PNGs, carousel PNGs, caption, posting time, objective, reminders and any actions needed. It reads `08_Campaign_Status/campaign_status.json` first. See `07_Scheduled_Task/`.

## Editing
Each day's `source/` folder holds the editable HTML artboards. The design system and generator are in `_build/`:
```
cd _build
python3 build.py --day wed   # rebuild one day (or omit --day for all)
python3 write_docs.py        # refresh captions and instructions
```

## Assets and notes
- Photos are the owner's own (studio, ship, laptop, balcony, dog). The event photo with other people is deliberately not used.
- The logo is the existing Founder Freedom AI logo on its original black plate. It was recovered from an earlier slide, so it is a little soft up close. Send the original logo file to swap it in.
- No verified testimonials were found in the project, so Tuesday uses practical benefits only.
""", encoding='utf-8')
print('docs written')
