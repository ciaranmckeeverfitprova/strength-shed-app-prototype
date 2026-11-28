"""d01-d09  Christmas, Scheduled - the Christmas content offer (reuses gen.py helpers)."""
import datetime
from gen import page, cta, cutout, TICK

D = 9
PRICE = "&pound;297"
SPOTS = "CLOSES FRI 4 DEC, 12PM &middot; 5 SPACES"

CAMERA = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2">'
          '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="#fff"/></svg>')


def notif(top, app, when, title, body):
    icon = f'<div class="ic ig">{CAMERA}</div>' if app == 'Instagram' else '<div class="ic fb">f</div>'
    return (f'<div class="notif" style="top:{top}px">{icon}<div style="flex:1">'
            f'<div class="top"><span>{app}</span><span>{when}</span></div>'
            f'<div class="t">{title}</div><div class="b">{body}</div></div></div>')


def calendar(top, cell_class):
    start = datetime.date(2026, 11, 30)
    head = '<div class="r">' + ''.join(f'<div class="h">{d}</div>' for d in 'MTWTFSS') + '</div>'
    cells = []
    for k in range(42):
        day = start + datetime.timedelta(days=k)
        label = day.day if day.day != 1 else day.strftime('1 %b').upper()
        cells.append(f'<div class="d {cell_class(day)}">{label}</div>')
    return f'<div class="cal" style="top:{top}px">{head}<div class="r">{"".join(cells)}</div></div>'


XMAS_BREAK = (datetime.date(2026, 12, 21), datetime.date(2027, 1, 3))
START = datetime.date(2026, 12, 7)
in_break = lambda d: XMAS_BREAK[0] <= d <= XMAS_BREAK[1]

# 01 - lock screen hook
page('d01', 1, D, 'g-dark', f'''
<div class="clock" style="top:150px;font:600 34px/1 var(--sans);color:#dfe8f6">Friday 25 December</div>
<div class="clock" style="top:196px;font:700 200px/1 var(--sans);letter-spacing:-.04em">09:00</div>
{notif(440, 'Instagram', 'now', 'Your carousel has been published', 'Scheduled post &middot; 1 of 3 today')}
{notif(590, 'Facebook', 'now', 'Your reel has been published', 'Scheduled post &middot; 2 of 3 today')}
{notif(740, 'Instagram', '18:30', 'Your reel has been published', 'Scheduled post &middot; 3 of 3 today')}
<div class="abs d" style="left:66px;top:930px;font-size:112px;z-index:6;white-space:nowrap">Post all Christmas.</div>
<div class="abs s" style="left:70px;top:1046px;font-size:82px;line-height:1;z-index:6;color:var(--blue-hi)">Without opening Instagram once.</div>
''', flakes=40)

# 02 - the December problem
page('d02', 2, D, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">The December problem</div>
<div class="abs d" style="left:66px;top:250px;font-size:150px">Your content<br>goes quiet</div>
<div class="abs s" style="left:70px;top:528px;font-size:96px;line-height:1.02;color:var(--blue-hi);width:900px">right before your<br>busiest month.</div>
<div class="abs" style="left:var(--m);top:780px;width:936px;font:400 37px/1.42 var(--sans);color:#c6d2e4">January is when people finally book the gym membership, the coach, the clinic appointment. Most service businesses go silent for the weeks right before it.</div>
<div class="abs" style="left:var(--m);top:1070px;width:936px;font:800 46px/1.2 var(--sans)">Then they start January <span class="hi">cold.</span></div>
''', flakes=24)

# 03 - the Christmas gap calendar
page('d03', 3, D, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">The Christmas gap</div>
<div class="abs d" style="left:66px;top:250px;font-size:112px">Two weeks of<br><span class="red">nothing.</span></div>
{calendar(480, lambda d: 'dead' if in_break(d) else '')}
<div class="abs" style="left:var(--m);top:1080px;width:936px;font:600 36px/1.3 var(--sans);color:#e6ecf6">Right when your audience is scrolling most and <span class="hi">deciding who to book in January.</span></div>
''', flakes=20)

# 04 - the offer
page('d04', 4, D, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">My Christmas offer</div>
<div class="abs d" style="left:66px;top:250px;font-size:170px">Christmas,</div>
<div class="abs s glow" style="left:70px;top:405px;font-size:170px;line-height:1;color:var(--blue)">scheduled.</div>
<div class="abs" style="left:var(--m);top:640px;width:560px;font:500 36px/1.42 var(--sans);color:#dbe4f1;z-index:6">My AI team creates your content from <b style="color:#fff">your own photos and videos</b>, and schedules it to <b style="color:#fff">Facebook and Instagram</b> for 5 weeks: Monday 7 December to Sunday 10 January.</div>
<div class="abs" style="left:var(--m);top:1050px;display:flex;flex-direction:column;gap:14px;z-index:6">
  <span class="chip ai" style="font-size:19px;justify-content:flex-start;width:max-content">7 DEC &rarr; 10 JAN</span>
  <span class="chip off" style="font-size:19px;justify-content:flex-start;width:max-content">YOU DON&rsquo;T POST ONCE</span></div>
{cutout(-170, 760, 980)}
''', flakes=24)

# 05 - what's included
rows = ''.join(
    f'<div style="display:flex;gap:22px;align-items:center;padding:22px 0;border-top:1.5px solid rgba(255,255,255,.12);font:600 35px/1.2 var(--sans)">'
    f'<span class="tick">{TICK}</span>{t}</div>'
    for t in ["Carousels designed from your own images", "Reels edited and ready to publish",
              "Captions written for every post", "All scheduled to Facebook &amp; Instagram"])
page('d05', 5, D, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">What&rsquo;s included</div>
<div class="tile" style="left:72px;top:260px;background-image:url(assets/balcony.jpg);background-position:60% 30%;transform:rotate(-3deg)"><span class="lbl">CAROUSEL</span></div>
<div class="tile" style="left:397px;top:250px;background-image:url(assets/ship.jpg);background-position:30% 20%"><div class="play"></div><span class="lbl">REEL</span></div>
<div class="tile" style="left:722px;top:260px;background-image:url(assets/event.jpg);background-position:50% 30%;transform:rotate(3deg)"><span class="lbl">&#10003; SCHEDULED</span></div>
<div class="abs" style="left:var(--m);top:690px;width:936px">{rows}</div>
<div class="abs" style="left:var(--m);top:1130px;width:936px;font:800 40px/1.2 var(--sans)">Your job? Send your photos. <span class="hi">That&rsquo;s it.</span></div>
''')

# 06 - how it works (light)
STEPS = [("Send", "Drop your photos and video clips into one folder."),
         ("Approve", "My AI team builds your carousels, reels and captions. You give them the thumbs up."),
         ("Switch off", "Everything is scheduled to Facebook &amp; Instagram for 5 weeks, 7 Dec to 10 Jan.")]
steps = ''.join(
    f'<div style="display:flex;gap:34px;align-items:flex-start;padding:32px 0;border-top:2px solid rgba(10,27,56,.12)">'
    f'<div class="d" style="font-size:120px;line-height:.8;color:var(--blue);width:150px">0{k}</div>'
    f'<div><div class="d" style="font-size:62px;color:var(--navy)">{t}</div>'
    f'<div style="font:500 31px/1.38 var(--sans);color:#33415a;margin-top:8px;width:700px">{d}</div></div></div>'
    for k, (t, d) in enumerate(STEPS, 1))
page('d06', 6, D, 'g-light', f'''
<div class="abs kick" style="left:var(--m);top:200px">How it works</div>
<div class="abs d" style="left:66px;top:250px;font-size:150px;color:var(--navy)">Three <span class="blue">steps.</span></div>
<div class="abs" style="left:var(--m);top:450px;width:936px">{steps}</div>
<div class="abs" style="left:var(--m);top:1150px;width:936px;font:700 20px/1.4 var(--mono);letter-spacing:.12em;color:#4a5a75">ORDERS CLOSE FRI 4 DEC, 12PM &middot; CONTENT STARTS MON 7 DEC</div>
''', chip=True, arrow_color="#0a1b38")

# 07 - the same calendar, full
page('d07', 7, D, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">Your Christmas, scheduled</div>
<div class="abs d" style="left:66px;top:250px;font-size:130px">No gap. <span class="s blue glow" style="text-transform:none;font-size:130px">No effort.</span></div>
{calendar(480, lambda d: '' if d < START else ('post off' if in_break(d) else 'post'))}
<div class="abs" style="left:var(--m);top:1080px;width:936px;font:600 36px/1.3 var(--sans);color:#e6ecf6">Posting every week. Starting January <span class="hi">warm, not cold.</span></div>
''', flakes=30)

# 08 - the price
page('d08', 8, D, 'g-dark', f'''
<div class="abs" style="left:0;top:0;width:1080px;height:560px;z-index:2;background:url(assets/dog.jpg) 50% 30%/cover no-repeat"></div>
<div class="abs" style="left:0;top:220px;width:1080px;height:360px;z-index:3;background:linear-gradient(180deg,transparent,#061022 92%)"></div>
<div class="abs s" style="left:var(--m);top:440px;width:936px;font-size:66px;line-height:1.05;z-index:6">I&rsquo;m taking Christmas off. <span class="hi">So should you.</span></div>
<div class="abs kick" style="left:var(--m);top:620px;z-index:6">The Christmas price</div>
<div class="abs" style="left:var(--m);top:668px;z-index:6;font:500 30px/1.3 var(--sans);color:#9fb0c8">5 weeks of content. Normally <span style="text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:4px">&pound;519</span></div>
<div class="abs d glow" style="left:60px;top:720px;font-size:250px;color:var(--blue);z-index:6">{PRICE}</div>
<div class="abs" style="left:700px;top:760px;width:310px;z-index:6;font:600 30px/1.3 var(--sans)">One-off. 5 weeks of content, 7&nbsp;Dec&nbsp;&ndash; 10&nbsp;Jan.</div>
<div class="abs" style="left:var(--m);top:1000px;width:936px;z-index:6;background:var(--gold);color:#1a1200;border-radius:18px;padding:24px 30px;font:800 34px/1.25 var(--sans)">
  Stay on in January? Your {PRICE} comes off your first month.</div>
<div class="abs" style="left:var(--m);top:1160px;z-index:6;font:700 20px/1 var(--mono);letter-spacing:.14em;color:#ffcf7a">{SPOTS}</div>
''', chip=True)

# 09 - CTA
cta('d09', 9, D, 'Want Christmas sorted?', 'SORTED',
    'and I&rsquo;ll send you everything you need to get started.', SPOTS.replace(' &middot; ', '<br>'))
print('offer ok')
