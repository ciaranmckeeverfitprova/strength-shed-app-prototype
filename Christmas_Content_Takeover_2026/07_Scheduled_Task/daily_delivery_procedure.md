# Daily delivery procedure (run at 08:00 Europe/London)

The scheduled task "Founder Freedom AI — Christmas Campaign Daily Delivery" fires into the owner's Claude Code session each morning with a day key (`mon` to `sat`). Follow these steps exactly. **Never publish anything to social media.**

1. **Get the latest files.** In the repository, run `git fetch origin claude/instagram-carousel-rebuild-2z6gvu`, check out that branch and pull it. All paths below are under `Christmas_Content_Takeover_2026/`.
2. **Read** `08_Campaign_Status/campaign_status.json`.
   - If `remaining_spaces` is 0, or `confirmed_paid_bookings` ≥ `total_spaces`: **send no promotional assets.** Tell the owner the campaign has reached capacity and that no further posts are needed. Stop.
   - If `offer_open` is `false` on Monday to Friday: send no assets. Tell the owner the offer is marked closed and ask them to confirm. Stop.
   - If the day is `sat` and `saturday_contingency_authorised` is not `true`: **do not deliver the Saturday assets as ready to publish.** Remind the owner the contingency needs their explicit confirmation (one genuine space left), and what to say to authorise it. Stop.
   - If `availability_verified` is `false`: deliver as normal, but say clearly that the availability wording is the general "four spaces in total" and no remaining-space number is shown.
3. **Rebuild the day** so its availability wording matches the status file: `python3 _build/build.py --day <key>` (needs Node, Playwright and network for Google Fonts). If the build fails, use the committed PNGs and say so.
4. **Send the files** with SendUserFile (`status: proactive`, `display: render`):
   - Call 1: every PNG in `<day folder>/stories/` (on Friday, label the two `OPTIONAL` reminders as optional).
   - Call 2: every PNG in `<day folder>/carousel/`, in filename order.
5. **Send one short message** in this order:
   - The day, the theme and its one-line marketing objective
   - The recommended carousel time and Story times, with stickers (from `publishing_instructions.md`)
   - The caption from `caption.md`, in a fenced block so it's easy to copy on a phone
   - Deadline and availability reminders, including the status summary (bookings, remaining, verified yes/no)
   - The action required before publishing (from `publishing_instructions.md`)
6. If a PushNotification tool is available, also send one short push ("Today's Christmas Content Takeover assets are ready") so it reaches the owner's phone.
7. **Never** change the status numbers without the owner's explicit confirmation. Never state a remaining-space number that isn't verified. Never add pricing or booking links.
