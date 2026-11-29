# The Christmas Content Takeover: campaign overview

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
| Monday 30 November 2026 | The official announcement | 12:30 | 09:00, 13:00, 19:30 | `01_Monday_Announcement/` |
| Tuesday 1 December 2026 | Client results and credibility | 12:30 | 09:00, 13:00, 19:30 | `02_Tuesday_Client_Results/` |
| Wednesday 2 December 2026 | Pain points and emotional connection | 19:30 | 09:00, 13:00, 20:00 | `03_Wednesday_Pain_Points/` |
| Thursday 3 December 2026 | Curiosity and behind the scenes | 12:30 | 09:00, 13:00, 19:30 | `04_Thursday_Behind_The_Scenes/` |
| Friday 4 December 2026 | Final opportunity | 09:00 | 08:30, 11:00, 12:00, 15:00, 17:00 | `05_Friday_Final_Deadline/` |
| Saturday 5 December 2026 | Conditional final opportunity | 08:30 | 08:45, 10:00, 11:30 | `06_Saturday_Conditional_Offer/` |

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
