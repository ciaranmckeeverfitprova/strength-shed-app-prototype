# Scheduled task: Founder Freedom AI — Christmas Campaign Daily Delivery

**Status: configured and verified** on 29 Nov 2026. All six runs are enabled in the Claude scheduler, and `next_run_at` matches each date below.

The scheduler has no end-date setting, so the task is six one-off runs. That gives it an exact start (Mon 30 Nov) and an exact end (Sat 5 Dec), with nothing firing afterwards.

| Run | Fires (Europe/London) | UTC | Trigger ID |
|---|---|---|---|
| Day 1 · Monday announcement | Mon 30 Nov 2026, 08:00 | 08:00Z | `trig_017tvQYwRCyGfGSUMYSDb982` |
| Day 2 · Tuesday client results | Tue 1 Dec 2026, 08:00 | 08:00Z | `trig_01QDFjbFWqj975Q1sQTmeEtL` |
| Day 3 · Wednesday pain points | Wed 2 Dec 2026, 08:00 | 08:00Z | `trig_01T8pZoGBXVY2HqkP2GZeQny` |
| Day 4 · Thursday behind the scenes | Thu 3 Dec 2026, 08:00 | 08:00Z | `trig_019X365GvRMtZGsn98QjDKbo` |
| Day 5 · Friday final deadline | Fri 4 Dec 2026, 08:00 | 08:00Z | `trig_01C95wkusbe2P6J2qVumcfyg` |
| Day 6 · Saturday (CONDITIONAL) | Sat 5 Dec 2026, 08:00 | 08:00Z | `trig_019uesgDV4HFBzLaVcZf9EUf` |

The UK is on GMT throughout this period, so 08:00 London is 08:00 UTC.

## How delivery works
- Each run wakes **this Claude Code session**, which keeps the full campaign context, and follows `daily_delivery_procedure.md`.
- It checks `08_Campaign_Status/campaign_status.json`, rebuilds the day so the availability wording is right, and sends that day's Story and carousel PNGs to the Claude app as attachments, so they reach your phone.
- A short message follows with the caption to copy, posting times, stickers, the day's objective, reminders and any action needed.
- It never posts to Instagram or Facebook.
- If all four spaces are filled, it sends a "campaign at capacity" notice instead of the content.
- Saturday's assets are only sent as ready to publish once you've authorised the contingency.

## What you need to do
- **Keep this session open** until Saturday 5 December: don't archive or delete it, because each run fires into it.
- **Tell me about bookings** in this session ("1 paid", "sold out", "authorise Saturday"), so the status file is right for the next morning.
- **To cancel**, say "cancel the campaign deliveries" and I'll delete the remaining runs. You can also remove them from your scheduled tasks list in the Claude app.
