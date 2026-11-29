"""The Christmas Content Takeover - Founder Freedom AI.

Builds every carousel slide (1080x1350) and Story (1080x1920) as editable HTML
in each day's source/ folder, then renders PNGs into carousel/ and stories/.

    python3 build.py              # all days
    python3 build.py --day fri    # one day (mon tue wed thu fri sat)
    python3 build.py --no-render  # HTML only

Availability wording is read from 08_Campaign_Status/campaign_status.json.
A "remaining spaces" number is only ever shown when the owner has verified it.
"""
import argparse, datetime, json, pathlib, random, subprocess, zlib

BUILD = pathlib.Path(__file__).resolve().parent
ROOT = BUILD.parent
STATUS = json.loads((ROOT / '08_Campaign_Status' / 'campaign_status.json').read_text())

DAYS = {
    'mon': '01_Monday_Announcement', 'tue': '02_Tuesday_Client_Results', 'wed': '03_Wednesday_Pain_Points',
    'thu': '04_Thursday_Behind_The_Scenes', 'fri': '05_Friday_Final_Deadline', 'sat': '06_Saturday_Conditional_Offer',
}
PREFIX = {k: k.capitalize() for k in DAYS}
PREFIX['sat'] = 'CONDITIONAL_DO-NOT-PUBLISH_Sat'

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Anton&family=Instrument+Serif:ital@0;1'
         '&family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@500;700;800&display=block" rel="stylesheet">')
TICK = ('<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" '
        'stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
STAR = '&#10022;'
CLOSES = 'CLOSES FRI 4 DEC &middot; 6PM UK'


def availability():
    """Public availability wording. Numbers only when verified by the owner."""
    s = STATUS
    rem, total = s.get('remaining_spaces'), s.get('total_spaces', 4)
    if s.get('availability_verified') and isinstance(rem, int) and 0 < rem < total:
        return f'{rem} of {total} spaces remaining', True
    return 'Four spaces in total. Once they&rsquo;re filled, the offer closes.', False


# ------------------------------------------------------------------ primitives
def snow(seed, n, h):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        s = r.choice([2, 3, 3, 4, 5, 6])
        out.append(f'<i style="left:{r.randint(0, 1078)}px;top:{r.randint(0, h - 2)}px;width:{s}px;height:{s}px;'
                   f'opacity:{r.uniform(.12, .5):.2f}"></i>')
    return '<div class="snow">' + ''.join(out) + '</div>'


def nodes(x, y, seed):
    r = random.Random(seed)
    pts = [(r.randint(0, 300), r.randint(0, 220)) for _ in range(7)]
    lines = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a, b in zip(pts, pts[1:] + pts[:2]))
    dots = ''.join(f'<circle cx="{p[0]}" cy="{p[1]}" r="{r.choice([3, 4, 6])}"/>' for p in pts)
    return (f'<svg class="nodes" style="left:{x}px;top:{y}px" width="310" height="230" viewBox="-5 -5 310 230">'
            f'<g stroke="#4aa8ff" stroke-width="1.2" stroke-opacity=".5">{lines}</g><g fill="#7fc0ff">{dots}</g></svg>')


def arrow():
    return ('<svg class="arrow" viewBox="0 0 74 48" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" '
            'stroke-linejoin="round"><path d="M10 6l18 18-18 18M36 6l18 18-18 18"/></svg>')


def lock():
    return f'<span class="lock"><i>{STAR}</i>The Christmas Content Takeover</span>'


def cut(right, height, top=None):
    pos = f'top:{top}px;' if top is not None else ''
    return f'<div class="cut" style="right:{right}px;width:640px;height:{height}px;{pos}"></div>'


def ticks(items, top, size=33, gap=19):
    rows = ''.join(f'<div class="row" style="font-size:{size}px;padding:{gap}px 0"><span class="tick">{TICK}</span><span>{t}</span></div>'
                   for t in items)
    return f'<div class="list" style="top:{top}px">{rows}</div>'


def doc(cls, ground, body, seed):
    h = 1350 if cls == 'c' else 1920
    return ('<!doctype html><html><head><meta charset="utf-8"><base href="../../_build/">' + FONTS +
            '<link rel="stylesheet" href="takeover.css"></head>'
            f'<body class="{cls} {ground}">' + snow(seed, 46 if cls == 'c' else 60, h) +
            '<img class="logo" src="assets/logo_plate.png" alt="Founder Freedom AI">' + body + '</body></html>')


# ------------------------------------------------------------------ registry
JOBS = []


def carousel(day, slides):
    total = len(slides)
    for i, (slug, ground, body) in enumerate(slides, 1):
        prog = '<div class="prog">' + ''.join(
            f'<b class="{"on" if k == i else "done" if k < i else ""}"></b>' for k in range(1, total + 1)) + '</div>'
        furniture = f'<div class="count">{i:02d} <span>/ {total:02d}</span></div>' + prog + ('' if i == total else arrow())
        name = f'{PREFIX[day]}_C{i:02d}_{slug}'
        JOBS.append((day, 'carousel', name, doc('c', ground, body + furniture, zlib.crc32(name.encode()) % 9973), 1350))


def stories(day, items):
    for name_suffix, ground, body in items:
        name = f'{PREFIX[day]}_{name_suffix}'
        main, _, fixed = body.partition('<!--FIXED-->')
        shift = 90 if fixed else 150
        body = (f'<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform:translateY({shift}px)">'
                f'{main}</div>{fixed}')
        JOBS.append((day, 'stories', name, doc('s', ground, body, zlib.crc32(name.encode()) % 9973), 1920))


# ------------------------------------------------------------------ shared slides
def cta_c(lead, note, after='and I&rsquo;ll personally be in touch with the details.'):
    return ('cta', 'g-blue', f'''
<div class="abs s-it" style="left:72px;top:196px;width:940px;font-size:62px;line-height:1.04">{lead}</div>
<div class="abs d" style="left:66px;top:410px;font-size:140px;white-space:nowrap">DM me the word</div>
<div class="abs" style="left:56px;top:575px;z-index:8"><div class="bubble"><div class="d" style="font-size:168px">&ldquo;CHRISTMAS&rdquo;</div></div></div>
<div class="abs" style="left:72px;top:870px;width:560px;font:600 38px/1.3 var(--sans)">{after}</div>
<div class="abs" style="left:72px;top:1120px;width:560px;font:700 20px/1.5 var(--mono);letter-spacing:.14em;color:#dcecff">{note}</div>
{cut(-150, 640)}''')


def cta_s(lead, note, urgent=None):
    extra = (f'<div class="glass" style="left:72px;top:1290px;width:600px;padding:22px 28px;font:700 32px/1.3 var(--sans);'
             f'background:rgba(4,20,60,.35)">{urgent}</div>') if urgent else ''
    note_top = 1440 if urgent else 1300
    return ('S3_action', 'g-blue', f'''
<div class="abs s-it" style="left:72px;top:420px;width:936px;font-size:70px;line-height:1.05">{lead}</div>
<div class="abs d" style="left:66px;top:640px;font-size:140px;white-space:nowrap">DM me the word</div>
<div class="abs" style="left:56px;top:810px;z-index:8"><div class="bubble"><div class="d" style="font-size:168px">&ldquo;CHRISTMAS&rdquo;</div></div></div>
<div class="abs" style="left:72px;top:1110px;width:600px;font:600 40px/1.3 var(--sans)">and I&rsquo;ll personally be in touch with the details.</div>
{extra}
<div class="abs" style="left:72px;top:{note_top}px;width:600px;font:700 22px/1.5 var(--mono);letter-spacing:.14em;color:#dcecff">{note}</div>
<!--FIXED-->{cut(-170, 640)}''')


def calendar(top, start, weeks, active, highlight=lambda d: False):
    head = '<div class="r">' + ''.join(f'<div class="h">{d}</div>' for d in 'MTWTFSS') + '</div>'
    cells = []
    for k in range(weeks * 7):
        day = start + datetime.timedelta(days=k)
        label = day.strftime('%-d %b').upper() if day.day == 1 or k == 0 else day.day
        cls = ('p ' if active(day) else '') + ('x' if highlight(day) else '')
        cells.append(f'<div class="dd {cls}">{label}</div>')
    return f'<div class="cal" style="top:{top}px">{head}<div class="r">{"".join(cells)}</div></div>'


def pipe(stages, top, big=False):
    rows = []
    for n, title, sub, tag in stages:
        t = f'<span class="tag {"you" if tag == "YOU" else "ai"}">{tag}</span>' if tag else ''
        fs = 'font-size:56px' if big else ''
        rows.append(f'<div class="st{" you" if tag == "YOU" else ""}"><div class="dot">{n}</div>'
                    f'<div class="t" style="{fs}">{title}{t}<small>{sub}</small></div></div>')
    return f'<div class="pipe" style="top:{top}px">{"".join(rows)}</div>'


START = datetime.date(2026, 12, 7)
END = datetime.date(2027, 1, 10)
in_run = lambda d: START <= d <= END
AVAIL, AVAIL_VERIFIED = availability()

# ================================================================== MONDAY
carousel('mon', [
    ('hook', 'g', f'''{nodes(740, 150, 1)}
<div class="abs" style="left:72px;top:196px">{lock()}</div>
<div class="abs s-it" style="left:72px;top:290px;font-size:64px;color:var(--ice)">Fitness business owners:</div>
<div class="abs d chrome" style="left:66px;top:375px;font-size:112px;white-space:nowrap">What if you could<br>take Christmas off</div>
<div class="abs s-it hi" style="left:72px;top:600px;font-size:76px;line-height:1.04">without your marketing<br>taking Christmas off too?</div>
<div class="abs" style="left:72px;top:880px;display:flex;flex-direction:column;gap:16px;align-items:flex-start">
  <span class="chip o">Final offer of 2026</span><span class="chip o">4 fitness businesses</span><span class="chip b">Starts Mon 7 Dec</span></div>
{cut(-150, 640)}'''),
    ('introducing', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">Introducing</div>
<div class="abs d chrome" style="left:66px;top:250px;font-size:150px">The Christmas<br>Content<br>Takeover.</div>
<div class="abs body" style="left:72px;top:700px;width:936px">Five full weeks of content for your fitness business. <b>Planned, designed, edited and written by my AI team</b>, approved by you, and scheduled for you.</div>
<div class="tile" style="left:72px;top:940px;width:290px"><div class="v">5</div><div class="k">Full weeks</div></div>
<div class="tile" style="left:395px;top:940px;width:290px"><div class="v">35</div><div class="k">Posts</div></div>
<div class="tile" style="left:718px;top:940px;width:290px"><div class="v">1</div><div class="k">Post every day</div></div>
<div class="abs" style="left:72px;top:1175px;font:700 22px/1 var(--mono);letter-spacing:.14em;color:var(--blue-hi)">MON 7 DEC 2026 &rarr; SUN 10 JAN 2027</div>'''),
    ('included', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">What&rsquo;s included</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:120px">Everything. <span class="s-it hi" style="text-transform:none;-webkit-text-fill-color:var(--blue-hi)">Handled.</span></div>
{ticks(["Content strategy and planning", "Professionally designed, branded carousels", "Reels edited from your existing footage",
        "Subtitles, titles and scroll-stopping hooks", "Image-based posts", "Captions written in your tone of voice",
        "Christmas and New Year content", "Strategic January lead-generation content", "Approval and scheduling, done for you"], 400, 30, 16)}'''),
    ('how-it-works', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">How it works</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:120px">Five simple <span class="s-it hi" style="text-transform:none;-webkit-text-fill-color:var(--blue-hi)">steps.</span></div>
<div class="abs" style="left:72px;top:400px;width:936px">''' + ''.join(
        f'<div class="step" style="padding:20px 0"><div class="n">0{k}</div><div><h4 style="font-size:46px">{h}</h4><p style="font-size:26px">{p}</p></div></div>'
        for k, (h, p) in enumerate([
            ("DM me &ldquo;CHRISTMAS&rdquo;", "I&rsquo;ll personally be in touch and help you secure your space."),
            ("Upload your files", "Your own Google Drive, with folders ready for videos, images and branding."),
            ("Onboarding call", "Saturday 5 December: your brand, audience, tone of voice, offers and goals."),
            ("My AI team gets to work", "Planning, designing, editing and writing, under my personal supervision."),
            ("Approve and relax", "You approve, I schedule. Publishing begins Monday 7 December.")], 1)) + '</div>'),
    ('why-me', 'g', f'''
<div class="ph" style="left:0;top:0;width:1080px;height:800px;background-image:url(assets/ship.jpg);background-position:30% 14%"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:220px;z-index:3;background:linear-gradient(180deg,rgba(4,6,10,.7),transparent)"></div>
<div class="abs" style="left:0;top:420px;width:1080px;height:400px;z-index:3;background:linear-gradient(180deg,transparent,#05080f 90%)"></div>
<div class="abs kick" style="left:72px;top:700px">Why I built this</div>
<div class="abs d chrome" style="left:66px;top:750px;font-size:104px">I&rsquo;ve been in<br>your shoes.</div>
<div class="abs body" style="left:72px;top:965px;width:936px;font-size:31px">As a former qualified PT and online fitness coach, I know what December looks like: sessions, check-ins, January planning, and content squeezed in late at night.</div>'''),
    ('outcome', 'g', f'''
<div class="ph" style="inset:0;background-image:url(assets/dog.jpg);background-position:50% 24%"></div>
<div class="abs" style="left:0;bottom:0;width:1080px;height:720px;z-index:3;background:linear-gradient(180deg,transparent,rgba(4,6,10,.95) 55%)"></div>
<div class="abs strong" style="left:72px;top:860px">Your business stays visible.</div>
<div class="abs strong" style="left:72px;top:925px">Your content is taken care of.</div>
<div class="abs s-it hi glow" style="left:72px;top:1010px;font-size:90px;line-height:1">Your Christmas<br>belongs to you.</div>'''),
    ('four-spaces', 'g', f'''{nodes(700, 260, 7)}
<div class="abs kick" style="left:72px;top:196px">Why only four?</div>
<div class="abs d chrome" style="left:60px;top:240px;font-size:420px;line-height:.86">4</div>
<div class="abs s-it" style="left:340px;top:300px;font-size:88px;line-height:1.02">fitness<br>businesses.<br><span class="hi">That&rsquo;s it.</span></div>
<div class="abs body" style="left:72px;top:660px;width:936px">Every account is planned and supervised by me personally, and everything has to be approved before Christmas. <b>So I&rsquo;m keeping it to four.</b></div>
<div class="glass bl" style="left:72px;top:920px;width:936px"><div class="lab">Deadline &middot; my final offer of 2026</div>
  <div style="font:800 42px/1.2 var(--sans)">Friday 4 December, 6pm (UK)</div>
  <div style="font:500 27px/1.35 var(--sans);color:#e3efff;margin-top:8px">or as soon as all four spaces are filled, whichever comes first.</div></div>'''),
    cta_c('Want five weeks of content taken care of so you can actually enjoy Christmas?', f'{CLOSES}<br>FOUR FITNESS BUSINESSES ONLY'),
])

stories('mon', [
    ('S1_attention', 'g', f'''{nodes(720, 380, 11)}
<div class="abs kick" style="left:72px;top:470px">Fitness business owners</div>
<div class="abs d chrome" style="left:66px;top:530px;font-size:170px">Taking<br>Christmas<br>off this<br>year?</div>'''),
    ('S2_desire', 'g', f'''
<div class="abs kick" style="left:72px;top:440px">Introducing</div>
<div class="abs d chrome" style="left:66px;top:500px;font-size:150px">The Christmas<br>Content<br>Takeover.</div>
<div class="tile" style="left:72px;top:1000px;width:290px"><div class="v">5</div><div class="k">Full weeks</div></div>
<div class="tile" style="left:395px;top:1000px;width:290px"><div class="v">35</div><div class="k">Posts</div></div>
<div class="tile" style="left:718px;top:1000px;width:290px"><div class="v">1</div><div class="k">Post every day</div></div>
<div class="abs body" style="left:72px;top:1260px;width:936px;font-size:40px">Planned, made and scheduled for you. <b>You just approve it.</b></div>'''),
    cta_s('Want five weeks of content<br>taken care of?', f'{CLOSES}<br>FOUR FITNESS BUSINESSES ONLY'),
])

# ================================================================== TUESDAY
EVENINGS = [("MON &middot; 21:40", "Editing a reel", 72), ("TUE &middot; 22:15", "Designing a carousel", 190),
            ("WED &middot; 20:30", "Writing captions", 110), ("THU &middot; 23:05", "&ldquo;What do I post tomorrow?&rdquo;", 230)]
HANDLED = [("Editing reels", "Edited for you"), ("Designing carousels", "Designed for you"), ("Writing captions", "Written for you"),
           ("Deciding what to post", "Planned for you"), ("Remembering to post", "Scheduled for you")]


def handled_rows(top, size=32):
    rows = ''.join(f'<div class="row" style="justify-content:space-between;font-size:{size}px"><span class="struck">{a}</span>'
                   f'<span class="chip b" style="font-size:17px">{b}</span></div>' for a, b in HANDLED)
    return f'<div class="list" style="top:{top}px">{rows}</div>'


carousel('tue', [
    ('hook', 'g', f'''{nodes(740, 150, 2)}
<div class="abs d chrome" style="left:66px;top:200px;font-size:112px">What would you do<br>with the time</div>
<div class="abs s-it hi" style="left:72px;top:430px;font-size:82px;line-height:1.04">you currently spend<br>creating content?</div>
''' + ''.join(f'<div class="msg" style="left:{x}px;top:{650 + k * 122}px"><span class="tm">{t}</span>{m}</div>'
              for k, (t, m, x) in enumerate(EVENINGS))),
    ('off-your-plate', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">What leaves your to-do list</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:110px">When your content<br>is handled&hellip;</div>
{handled_rows(520)}
<div class="abs strong" style="left:72px;top:1010px;width:936px">It&rsquo;s exactly what I already manage <span class="hi">for my clients.</span></div>'''),
    ('decision-fatigue', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">Decision fatigue</div>
<div class="abs s-it" style="left:72px;top:250px;font-size:80px;color:var(--ice)">The hardest part of content</div>
<div class="abs d chrome" style="left:66px;top:345px;font-size:150px">isn&rsquo;t making it.</div>
<div class="abs body" style="left:72px;top:530px;width:936px">It&rsquo;s deciding what to post. Every. Single. Day. On top of coaching, programming, check-ins and running the business.</div>
<div class="glass bl" style="left:72px;top:820px;width:936px"><div class="lab">When it&rsquo;s handled</div>
  <div style="font:800 40px/1.25 var(--sans)">Every post is planned before you need it. No more &ldquo;what do I post today?&rdquo;</div></div>'''),
    ('consistency', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">Consistency without the effort</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:130px">One post.</div>
<div class="abs s-it hi" style="left:72px;top:370px;font-size:96px">every single day.</div>
{calendar(510, START, 5, in_run)}
<div class="abs strong" style="left:72px;top:1000px;width:936px">35 days. 35 posts. <span class="hi">None of them made by you.</span></div>'''),
    ('what-matters', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">More time for</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:120px">What actually<br>matters.</div>
''' + ''.join(
        f'<div class="frame" style="left:{72 + k * 323}px;top:520px;width:290px;height:400px;background-image:url(assets/{img});background-position:{pos}"></div>'
        f'<div class="abs" style="left:{72 + k * 323}px;top:945px;width:290px;font:700 29px/1.25 var(--sans)">{lab}</div>'
        for k, (img, pos, lab) in enumerate([("ship.jpg", "28% 12%", "Coaching your clients"), ("laptop.jpg", "45% 30%", "Running your business"),
                                              ("dog.jpg", "45% 20%", "Being at home")])) + '''
<div class="abs body" style="left:72px;top:1080px;width:936px;font-size:32px">That&rsquo;s the real product. <b>AI is just how we get there.</b></div>'''),
    ('bridge', 'g', f'''{nodes(720, 170, 8)}
<div class="abs kick" style="left:72px;top:196px">Now imagine that over Christmas</div>
<div class="abs d chrome" style="left:66px;top:250px;font-size:130px">The Christmas<br>Content Takeover.</div>
<div class="abs body" style="left:72px;top:540px;width:936px">The same done-for-you content, for <b>five full weeks</b> over Christmas and New Year.</div>
<div class="glass" style="left:72px;top:740px;width:936px"><div class="lab">Your five weeks</div>
  <div class="d chrome" style="font-size:74px">Mon 7 Dec &rarr; Sun 10 Jan</div>
  <div style="font:500 28px/1.35 var(--sans);color:#c9d4e4;margin-top:10px">35 posts, including Christmas, New Year and January lead-generation content.</div></div>
<div class="abs" style="left:72px;top:1110px;font:700 21px/1.5 var(--mono);letter-spacing:.14em;color:var(--blue-hi)">4 FITNESS BUSINESSES &middot; {CLOSES}</div>'''),
    cta_c('Want five weeks of content off your plate this Christmas?', CLOSES),
])

stories('tue', [
    ('S1_attention', 'g', f'''{nodes(720, 380, 12)}
<div class="abs kick" style="left:72px;top:470px">Quick question</div>
<div class="abs d chrome" style="left:66px;top:530px;font-size:160px">How many<br>evenings</div>
<div class="abs s-it hi" style="left:72px;top:850px;font-size:108px;line-height:1.02">did content steal<br>from you this month?</div>'''),
    ('S2_desire', 'g', f'''
<div class="abs kick" style="left:72px;top:440px">Handled for you</div>
<div class="abs d chrome" style="left:66px;top:500px;font-size:140px">Off your<br>plate:</div>
{handled_rows(800, 34)}
<div class="abs strong" style="left:72px;top:1320px;width:936px;font-size:40px">Exactly what I manage for my clients.</div>'''),
    cta_s('Want that taken care of this Christmas?', CLOSES),
])

# ================================================================== WEDNESDAY
PAINS = [("MON &middot; 21:47", "Editing reels. Again.", 72), ("TUE &middot; 13:10", "Making carousels between sessions", 170),
         ("WED &middot; 07:02", "&ldquo;What on earth do I post today?&rdquo;", 100), ("THU &middot; 22:30", "Guilt, because you&rsquo;ve gone quiet", 200),
         ("24 DEC &middot; 20:15", "Laptop open on Christmas Eve", 90), ("1 JAN &middot; 09:00", "January arrives. No plan.", 180)]

carousel('wed', [
    ('hook', 'g', f'''
<div class="ph" style="left:0;top:0;width:1080px;height:860px;background-image:url(assets/laptop.jpg);background-position:46% 30%"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:220px;z-index:3;background:linear-gradient(180deg,rgba(4,6,10,.7),transparent)"></div>
<div class="abs" style="left:0;top:430px;width:1080px;height:460px;z-index:3;background:linear-gradient(180deg,transparent,#05080f 86%)"></div>
<div class="abs d chrome" style="left:66px;top:760px;font-size:100px">Are you actually<br>taking Christmas off,</div>
<div class="abs s-it hi" style="left:72px;top:975px;font-size:84px;line-height:1.02">or just working from<br>a different room?</div>'''),
    ('sound-familiar', 'g', '<div class="abs kick" style="left:72px;top:196px">Sound familiar?</div>' + ''.join(
        f'<div class="msg" style="left:{x}px;top:{250 + k * 150}px"><span class="tm">{t}</span>{m}</div>'
        for k, (t, m, x) in enumerate(PAINS))),
    ('real-cost', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">The real cost</div>
<div class="abs s-it" style="left:72px;top:250px;font-size:84px;color:var(--ice)">It&rsquo;s not the hours.</div>
<div class="abs d chrome" style="left:66px;top:350px;font-size:140px">It&rsquo;s where<br>they come from.</div>
<div class="abs d" style="left:66px;top:680px;font-size:104px;line-height:1.02;color:var(--muted)">Evenings.<br>Weekends.<br><span class="blue glow">Family time.</span></div>
<div class="abs body" style="left:72px;top:1060px;width:936px">Content doesn&rsquo;t just take time. <b>It takes the best bits of it.</b></div>'''),
    ('guilt-loop', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">The content guilt loop</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:120px">Round and round.</div>
<svg class="abs" style="left:240px;top:470px" width="600" height="600" viewBox="0 0 600 600"><circle cx="300" cy="300" r="250" fill="none" stroke="#0a84ff" stroke-width="3" stroke-dasharray="14 12" opacity=".8"/></svg>
<div class="glass" style="left:290px;top:410px;width:500px;text-align:center;padding:22px;font:700 30px/1.2 var(--sans);background:#0d1729">Go quiet for a few days</div>
<div class="glass" style="left:690px;top:690px;width:330px;text-align:center;padding:22px;font:700 30px/1.2 var(--sans);background:#0d1729">Feel guilty about it</div>
<div class="glass" style="left:290px;top:980px;width:500px;text-align:center;padding:22px;font:700 30px/1.2 var(--sans);background:#0d1729">Rush out a post at 11pm</div>
<div class="glass" style="left:60px;top:690px;width:330px;text-align:center;padding:22px;font:700 30px/1.2 var(--sans);background:#0d1729">Promise to be more consistent</div>
<div class="abs s-it hi glow" style="left:0;width:1080px;top:715px;text-align:center;font-size:96px">Repeat.</div>'''),
    ('january', 'g', f'''{nodes(720, 160, 9)}
<div class="abs kick" style="left:72px;top:196px">Then January arrives</div>
<div class="abs d chrome" style="left:66px;top:250px;font-size:130px">The month your<br>audience is most<br>ready to start.</div>
<div class="abs body" style="left:72px;top:660px;width:936px">And most fitness businesses walk into it with <b>no content, no plan</b>, and a December they never really switched off from.</div>
<div class="glass bl" style="left:72px;top:930px;width:936px"><div class="lab">What if</div>
  <div style="font:800 40px/1.25 var(--sans)">your January content was already planned, approved and scheduled?</div></div>'''),
    ('two-ways', 'g', '''
<div class="abs kick" style="left:72px;top:196px">This Christmas, two ways</div>
<div class="glass" style="left:72px;top:260px;width:450px;height:880px"><div class="lab" style="color:var(--muted)">As usual</div>''' + ''.join(
        f'<div style="font:600 31px/1.3 var(--sans);color:#aab6c8;padding:22px 0;border-top:1.5px solid rgba(255,255,255,.1)">{t}</div>'
        for t in ["Reels edited at 10pm", "&ldquo;What do I post?&rdquo;", "Laptop open on Christmas Eve", "Feed goes quiet over the break", "January from a blank page"]) +
     '</div><div class="glass bl" style="left:558px;top:260px;width:450px;height:880px"><div class="lab">Taken care of</div>' + ''.join(
        f'<div style="font:700 31px/1.3 var(--sans);padding:22px 0;border-top:1.5px solid rgba(255,255,255,.22)">{t}</div>'
        for t in ["35 posts planned and approved", "Nothing to decide", "Laptop shut for Christmas", "Posting every single day", "January content ready to go"]) + '</div>'),
    ('present', 'g', '''
<div class="ph" style="inset:0;background-image:url(assets/dog.jpg);background-position:50% 24%"></div>
<div class="abs" style="left:0;bottom:0;width:1080px;height:700px;z-index:3;background:linear-gradient(180deg,transparent,rgba(4,6,10,.95) 55%)"></div>
<div class="abs d chrome" style="left:62px;top:840px;font-size:210px">Present.</div>
<div class="abs s-it hi" style="left:72px;top:1045px;font-size:74px;line-height:1.04">For the people who<br>actually matter.</div>'''),
    cta_c('Want a Christmas that actually feels like Christmas?', CLOSES),
])

stories('wed', [
    ('S1_attention', 'g', f'''
<div class="abs kick" style="left:72px;top:470px">Christmas Eve &middot; 20:15</div>
<div class="abs d chrome" style="left:66px;top:530px;font-size:150px;white-space:nowrap">Laptop open.</div>
<div class="abs s-it hi" style="left:72px;top:700px;font-size:92px;line-height:1.05">&ldquo;I&rsquo;ll just quickly<br>get a post out&hellip;&rdquo;</div>'''),
    ('S2_desire', 'g', f'''{nodes(720, 380, 13)}
<div class="abs kick" style="left:72px;top:440px">This year</div>
<div class="abs d chrome" style="left:66px;top:500px;font-size:150px">Your posts<br>go out.</div>
<div class="abs s-it hi glow" style="left:72px;top:800px;font-size:120px;line-height:1">Your laptop<br>stays shut.</div>
<div class="abs body" style="left:72px;top:1110px;width:936px;font-size:40px">Five weeks of content, <b>planned, made and approved before Christmas.</b></div>'''),
    cta_s('Want a Christmas without the laptop?', CLOSES),
])

# ================================================================== THURSDAY
FLOW = ["Raw", "Brand", "Plan", "Create", "Approve", "Schedule"]
flow_teaser = ('<svg class="abs" style="left:72px;top:782px" width="936" height="4"><rect width="936" height="4" fill="#0a84ff" opacity=".6"/></svg>' +
               ''.join(f'<div class="abs" style="left:{72 + k * 172}px;top:740px;width:90px;text-align:center">'
                       f'<div style="width:90px;height:90px;border-radius:22px;display:flex;align-items:center;justify-content:center;font:800 26px/1 var(--mono);'
                       f'background:{"var(--blue)" if k in (0, 4) else "#0b1426"};border:2px solid {"#fff" if k in (0, 4) else "#9fb0c8"};box-shadow:0 0 24px rgba(10,132,255,.45)">0{k + 1}</div>'
                       f'<div style="font:700 18px/1 var(--mono);letter-spacing:.1em;margin-top:16px;text-transform:uppercase;color:#cfe0f5">{t}</div></div>'
                       for k, t in enumerate(FLOW)))
FOLDER = ('<svg width="70" height="56" viewBox="0 0 70 56"><path d="M4 10a6 6 0 0 1 6-6h16l6 7h28a6 6 0 0 1 6 6v29a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6z" '
          'fill="#0a84ff" opacity=".9"/></svg>')

carousel('thu', [
    ('hook', 'g', f'''{nodes(740, 150, 3)}
<div class="abs d chrome" style="left:66px;top:200px;font-size:112px">What actually<br>happens when</div>
<div class="abs s-it hi" style="left:72px;top:430px;font-size:82px;line-height:1.04">you hand your content<br>over to my AI team?</div>
{flow_teaser}
<div class="abs" style="left:72px;top:960px;font:700 22px/1 var(--mono);letter-spacing:.16em;color:var(--muted)">SWIPE TO SEE INSIDE THE PROCESS &rarr;</div>'''),
    ('workflow', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">The workflow</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:110px">Six stages.</div>
<div class="abs s-it hi" style="left:72px;top:352px;font-size:84px">Only two need you.</div>
{pipe([("01", "Your raw videos &amp; images", "Uploaded to your own Google Drive", "YOU"),
       ("02", "Brand analysis", "Your posts, branding and tone of voice", "AI TEAM"),
       ("03", "Content strategy", "Five weeks planned around your goals", "AI TEAM"),
       ("04", "Content creation", "Reels, carousels, image posts, captions", "AI TEAM"),
       ("05", "Your approval", "Nothing goes live without your OK", "YOU"),
       ("06", "Scheduling", "Handled by me, ready from 7 December", "DONE FOR YOU")], 480)}'''),
    ('your-part', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">Your part</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:130px">Upload.<br>One call.</div>
<div class="abs s-it hi" style="left:72px;top:500px;font-size:96px">That&rsquo;s it.</div>
''' + ''.join(f'<div class="glass" style="left:{72 + k * 323}px;top:650px;width:290px;height:200px">{FOLDER}'
              f'<div style="font:700 30px/1 var(--sans);margin-top:18px">{t}</div><div style="font:500 20px/1 var(--mono);color:var(--muted);margin-top:10px">/{t.upper()}</div></div>'
              for k, t in enumerate(["Videos", "Images", "Branding"])) + '''
<div class="glass bl" style="left:72px;top:900px;width:936px"><div class="lab">Onboarding call &middot; Saturday 5 December</div>
  <div style="font:600 30px/1.35 var(--sans)">We cover your branding, target audience, tone of voice, offers, content preferences and business goals.</div></div>'''),
    ('brand-analysis', 'g', f'''{nodes(720, 170, 10)}
<div class="abs kick" style="left:72px;top:196px">Stage 2 &middot; Brand analysis</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:130px">We learn<br>your brand</div>
<div class="abs s-it hi" style="left:72px;top:500px;font-size:84px">before we make a thing.</div>
<div class="abs body" style="left:72px;top:640px;width:936px">My AI team studies your existing posts, branding and the way you talk to your clients. Then we plan five weeks of content around <b>your offers, your audience and your January goals.</b></div>
<div class="abs" style="left:72px;top:1000px;display:flex;gap:16px"><span class="chip b">Your colours</span><span class="chip b">Your voice</span><span class="chip b">Your offers</span></div>'''),
    ('creation', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">Stage 3 &middot; Creation</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:130px">Then we make it.</div>
''' + ''.join(f'<div class="glass" style="left:{72 + (k % 2) * 486}px;top:{430 + (k // 2) * 320}px;width:450px;height:290px">'
              f'<div class="d chrome" style="font-size:76px">{t}</div><div style="font:500 28px/1.38 var(--sans);color:#c9d4e4;margin-top:14px">{d}</div></div>'
              for k, (t, d) in enumerate([("Reels", "Edited from your footage, with subtitles, titles and hooks."),
                                          ("Carousels", "Professionally designed in your branding."),
                                          ("Image posts", "Your own photos, turned into polished posts."),
                                          ("Captions", "Written in your tone of voice, ready to go.")])) + '''
<div class="abs" style="left:72px;top:1110px;font:700 22px/1 var(--mono);letter-spacing:.16em;color:var(--blue-hi)">35 POSTS &middot; 7 DEC &rarr; 10 JAN</div>'''),
    ('objection', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">The big question</div>
<div class="abs s-it" style="left:72px;top:250px;font-size:84px;color:var(--ice)">&ldquo;Won&rsquo;t it look like</div>
<div class="abs d chrome" style="left:66px;top:345px;font-size:140px">generic AI<br>content?&rdquo;</div>
{ticks(["Built from your footage, your branding and your voice", "Every account supervised by me personally", "Nothing goes live until you&rsquo;ve approved it"], 680, 32, 24)}
<div class="abs strong" style="left:72px;top:1040px;width:936px">AI does the heavy lifting. <span class="hi">You keep creative control.</span></div>'''),
    ('approve', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">Stage 5 &middot; Approve and relax</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:130px">You approve.<br>I schedule.</div>
<div class="abs s-it hi glow" style="left:72px;top:500px;font-size:100px">You switch off.</div>
<div class="abs body" style="left:72px;top:660px;width:936px">Everything for Christmas, New Year and the first week of January is <b>prepared and approved before the Christmas break.</b> Publishing starts Monday 7 December.</div>
<div class="glass bl" style="left:72px;top:960px;width:936px"><div class="lab">Deadline reminder</div>
  <div style="font:800 38px/1.25 var(--sans)">Applications close tomorrow, Friday 4 December, at 6pm (UK).</div></div>'''),
    cta_c('Want to hand your content over to my AI team this Christmas?', 'CLOSES TOMORROW<br>FRI 4 DEC &middot; 6PM UK'),
])

stories('thu', [
    ('S1_attention', 'g', f'''{nodes(720, 380, 14)}
<div class="abs kick" style="left:72px;top:470px">Behind the scenes</div>
<div class="abs d chrome" style="left:66px;top:530px;font-size:140px">What you<br>actually have<br>to do:</div>
<div class="abs s-it hi" style="left:72px;top:950px;font-size:96px">(it&rsquo;s a short list)</div>'''),
    ('S2_desire', 'g', '''
<div class="abs kick" style="left:72px;top:440px">Your part</div>
<div class="abs" style="left:72px;top:500px;width:936px">''' + ''.join(
        f'<div class="step" style="padding:34px 0"><div class="n" style="font-size:130px;width:160px">0{k}</div><div><h4 style="font-size:72px">{h}</h4>'
        f'<p style="font-size:32px;width:740px">{p}</p></div></div>'
        for k, (h, p) in enumerate([("Upload", "Your videos, images and branding"), ("One call", "Saturday 5 December"),
                                    ("Approve", "Your content, before it goes live")], 1)) + '''</div>
<div class="abs strong" style="left:72px;top:1290px;width:936px;font-size:42px">My AI team does the rest. <span class="hi">I schedule it.</span></div>'''),
    cta_s('Ready to hand it over?', 'FRI 4 DEC &middot; 6PM UK', urgent='Applications close <span style="color:#fff;text-decoration:underline">tomorrow</span> at 6pm.'),
])

# ================================================================== FRIDAY
carousel('fri', [
    ('hook', 'g', f'''{nodes(740, 150, 4)}
<div class="abs" style="left:72px;top:196px">{lock()}</div>
<div class="abs d chrome" style="left:60px;top:280px;font-size:300px;line-height:.86">18:00</div>
<div class="abs d" style="left:66px;top:600px;font-size:110px">At 6pm tonight,</div>
<div class="abs s-it hi" style="left:72px;top:715px;font-size:88px;line-height:1.02">my final offer<br>of 2026 closes.</div>
<div class="abs" style="left:72px;top:960px;display:flex;flex-direction:column;gap:16px;align-items:flex-start"><span class="chip b">Friday 4 December</span><span class="chip o">4 fitness businesses</span></div>
{cut(-170, 560)}'''),
    ('everything', 'g', '''
<div class="abs kick" style="left:72px;top:196px">Everything you get</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:120px">The full list.</div>
''' + ''.join(f'<div class="tile" style="left:{72 + (k % 2) * 486}px;top:{410 + (k // 2) * 250}px;width:450px;height:220px">'
              f'<div class="v" style="font-size:{fs}px">{v}</div><div class="k">{lab}</div></div>'
              for k, (v, lab, fs) in enumerate([("5", "Weeks of content", 96), ("35", "Daily posts", 96),
                                                ("Carousels", "Branded and designed", 80), ("Reels", "Edited from your footage", 80),
                                                ("Captions", "Plus scheduling", 80), ("New Year", "Christmas &amp; January marketing", 80)]))),
    ('timeline', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">What happens next</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:120px">From tonight<br>to January.</div>
{pipe([("01", "Fri 4 Dec &middot; 6pm", "Applications close", ""),
       ("02", "Sat 5 Dec", "Your onboarding call", "YOU"),
       ("03", "Mon 7 Dec", "Publishing begins", ""),
       ("04", "Christmas", "Everything approved. You&rsquo;re offline.", ""),
       ("05", "Sun 10 Jan", "Your 35th post goes live", "")], 520)}'''),
    ('do-nothing', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">The cost of waiting</div>
<div class="abs s-it" style="left:72px;top:250px;font-size:84px;color:var(--ice)">If you do nothing,</div>
<div class="abs d chrome" style="left:66px;top:350px;font-size:104px">the next five weeks<br>still need content.</div>
<div class="list" style="top:600px">''' + ''.join(
        f'<div class="row" style="font-size:31px;color:#c9d4e4"><span style="flex:0 0 14px;height:14px;border-radius:50%;background:var(--muted)"></span>{t}</div>'
        for t in ["Every reel, carousel and caption is still on your list", "Made around sessions, family and Christmas plans",
                  "Or your feed goes quiet over the holidays", "And January starts from a blank page"]) + '''</div>
<div class="abs strong" style="left:72px;top:1020px;width:936px">The real cost is your time. <span class="hi">And your Christmas.</span></div>'''),
    ('alternative', 'g', '''
<div class="ph" style="inset:0;background-image:url(assets/balcony.jpg);background-position:50% 18%"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:220px;z-index:3;background:linear-gradient(180deg,rgba(4,6,10,.6),transparent)"></div>
<div class="abs" style="left:0;bottom:0;width:1080px;height:720px;z-index:3;background:linear-gradient(180deg,transparent,rgba(4,6,10,.95) 52%)"></div>
<div class="abs kick" style="left:72px;top:780px">Or</div>
<div class="abs d chrome" style="left:66px;top:830px;font-size:110px">Five weeks, handled.</div>
<div class="abs s-it hi" style="left:72px;top:950px;font-size:84px;line-height:1.04">Approve it.<br>Then enjoy Christmas.</div>'''),
    ('availability', 'g', f'''{nodes(700, 260, 5)}
<div class="abs kick" style="left:72px;top:196px">Availability</div>
<div class="abs d chrome" style="left:60px;top:240px;font-size:420px;line-height:.86">4</div>
<div class="abs s-it" style="left:340px;top:300px;font-size:88px;line-height:1.02">fitness<br>businesses.<br><span class="hi">One deadline.</span></div>
<div class="glass" style="left:72px;top:690px;width:936px"><div class="lab">Spaces</div><div style="font:700 36px/1.3 var(--sans)">{AVAIL}</div></div>
<div class="glass bl" style="left:72px;top:900px;width:936px"><div class="lab">Deadline</div>
  <div style="font:800 42px/1.2 var(--sans)">Today, Friday 4 December, 6pm (UK)</div>
  <div style="font:500 27px/1.35 var(--sans);color:#e3efff;margin-top:8px">or as soon as all four spaces are filled, whichever comes first.</div></div>'''),
    cta_c('Want five weeks of content taken care of so you can actually enjoy Christmas?', 'CLOSES TONIGHT<br>FRI 4 DEC &middot; 6PM UK'),
])

stories('fri', [
    ('S1_attention', 'g', f'''{nodes(720, 380, 15)}
<div class="abs kick" style="left:72px;top:470px">Final day</div>
<div class="abs d chrome" style="left:60px;top:530px;font-size:360px;line-height:.86">18:00</div>
<div class="abs d" style="left:66px;top:900px;font-size:110px">Tonight, my final<br>offer of 2026 closes.</div>'''),
    ('S2_desire', 'g', f'''
<div class="abs kick" style="left:72px;top:440px">Start Monday</div>
<div class="abs d chrome" style="left:66px;top:500px;font-size:170px">35 posts.</div>
<div class="abs s-it hi" style="left:72px;top:680px;font-size:84px;line-height:1.05">Monday 7 December<br>to Sunday 10 January.</div>
{ticks(["Onboarding call on Saturday 5 December", "Everything approved before Christmas", "You enjoy the break"], 960, 38, 26)}'''),
    cta_s('Last chance to get your Christmas content sorted.', 'CLOSES TONIGHT &middot; 6PM UK', urgent=AVAIL),
    ('R1_midday_reminder_OPTIONAL', 'g', f'''
<div class="abs kick" style="left:72px;top:470px">Midday reminder</div>
<div class="abs d chrome" style="left:60px;top:530px;font-size:300px;line-height:.86">6 hours</div>
<div class="abs s-it hi" style="left:72px;top:820px;font-size:96px;line-height:1.04">until my final offer<br>of 2026 closes.</div>
<div class="abs" style="left:72px;top:1120px;font:600 40px/1.3 var(--sans);width:936px">DM me the word <span class="chip w" style="font-size:34px;padding:14px 22px">CHRISTMAS</span> and I&rsquo;ll be in touch.</div>
<div class="abs" style="left:72px;top:1300px;font:700 22px/1 var(--mono);letter-spacing:.14em;color:var(--blue-hi)">CLOSES 6PM UK TODAY</div>'''),
    ('R2_final_hour_reminder_OPTIONAL', 'g-blue', f'''
<div class="abs kick" style="left:72px;top:470px;color:#dcecff">5pm &middot; Final hour</div>
<div class="abs d" style="left:60px;top:530px;font-size:330px;line-height:.86">1 hour</div>
<div class="abs s-it" style="left:72px;top:840px;font-size:96px;line-height:1.04">left. The Christmas Content<br>Takeover closes at 6pm.</div>
<div class="abs" style="left:56px;top:1130px;z-index:8"><div class="bubble"><div class="d" style="font-size:140px">&ldquo;CHRISTMAS&rdquo;</div></div></div>
<div class="abs" style="left:72px;top:1400px;font:600 38px/1.3 var(--sans);width:936px">DM me the word, and I&rsquo;ll personally be in touch.</div>'''),
])

# ================================================================== SATURDAY (conditional)
carousel('sat', [
    ('hook', 'g', f'''{nodes(740, 150, 6)}
<div class="abs" style="left:72px;top:196px">{lock()}</div>
<div class="abs d chrome" style="left:66px;top:290px;font-size:200px">One final<br>space.</div>
<div class="abs s-it hi glow" style="left:72px;top:680px;font-size:96px;line-height:1.02">One final<br>opportunity.</div>
<div class="abs" style="left:72px;top:960px;display:flex;flex-direction:column;gap:16px;align-items:flex-start"><span class="chip b">Secure by 1pm today</span><span class="chip o">Starts Mon 7 Dec</span></div>
{cut(-170, 560)}'''),
    ('one-space', 'g', '''
<div class="abs kick" style="left:72px;top:196px">What&rsquo;s on offer</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:140px">One space<br>remains.</div>
<div class="abs body" style="left:72px;top:560px;width:936px">On the Christmas Content Takeover: <b>five weeks of done-for-you content</b>, one post every day, from Monday 7 December to Sunday 10 January.</div>
<div class="tile" style="left:72px;top:850px;width:450px"><div class="v">35</div><div class="k">Daily posts</div></div>
<div class="tile" style="left:558px;top:850px;width:450px"><div class="v">5</div><div class="k">Weeks handled</div></div>'''),
    ('included', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">What&rsquo;s included</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:120px">All of it.</div>
{ticks(["35 daily posts, planned for you", "Branded carousels", "Reels edited from your footage", "Captions in your tone of voice",
        "Christmas, New Year and January content", "Approval and scheduling, done for you"], 420, 33, 22)}'''),
    ('timing', 'g', f'''
<div class="abs kick" style="left:72px;top:196px">The timing</div>
<div class="abs d chrome" style="left:66px;top:246px;font-size:130px">Today is<br>the day.</div>
{pipe([("01", "By 1pm today", "Secure your space", "YOU"),
       ("02", "This afternoon", "Your onboarding call", "YOU"),
       ("03", "Mon 7 Dec", "Publishing begins*", "")], 540, big=True)}
<div class="abs" style="left:72px;top:1060px;width:936px;font:500 25px/1.4 var(--sans);color:var(--muted)">*Subject to receiving your assets and approvals.</div>'''),
    ('why-tight', 'g', f'''{nodes(720, 170, 12)}
<div class="abs s-it" style="left:72px;top:220px;font-size:84px;color:var(--ice)">Why so tight?</div>
<div class="abs d chrome" style="left:66px;top:330px;font-size:130px">Everything is<br>made before<br>Christmas.</div>
<div class="abs body" style="left:72px;top:740px;width:936px">So you can properly switch off over the break, every post is planned, created and approved ahead of time. <b>That&rsquo;s why this space needs securing by 1pm (UK) today.</b></div>'''),
    cta_c('Want the final space?', 'SECURE BY 1PM TODAY (UK)<br>ONBOARDING THIS AFTERNOON', after='and I&rsquo;ll personally be in touch straight away.'),
])

stories('sat', [
    ('S1_attention', 'g', f'''{nodes(720, 380, 16)}
<div class="abs d chrome" style="left:66px;top:520px;font-size:200px">One final<br>space.</div>
<div class="abs s-it hi glow" style="left:72px;top:920px;font-size:110px;line-height:1.02">One final<br>opportunity.</div>'''),
    ('S2_desire', 'g', f'''
<div class="abs kick" style="left:72px;top:440px">The timing</div>
<div class="abs d chrome" style="left:66px;top:500px;font-size:130px">Today is<br>the day.</div>
{pipe([("01", "By 1pm today", "Secure your space", "YOU"), ("02", "This afternoon", "Your onboarding call", "YOU"),
       ("03", "Mon 7 Dec", "Publishing begins*", "")], 800, big=True)}
<div class="abs" style="left:72px;top:1320px;width:936px;font:500 28px/1.4 var(--sans);color:var(--muted)">*Subject to receiving your assets and approvals.</div>'''),
    cta_s('Want the final space?', 'SECURE BY 1PM TODAY (UK)'),
])


# ------------------------------------------------------------------ write + render
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--day', choices=list(DAYS))
    ap.add_argument('--no-render', action='store_true')
    a = ap.parse_args()
    render = []
    for day, kind, name, html, h in JOBS:
        if a.day and day != a.day:
            continue
        folder = ROOT / DAYS[day]
        src = folder / 'source' / f'{name}.html'
        src.write_text(html, encoding='utf-8')
        render.append({'html': str(src), 'png': str(folder / kind / f'{name}.png'), 'w': 1080, 'h': h})
    print(f'{len(render)} artboards written; availability verified: {AVAIL_VERIFIED}')
    if not a.no_render:
        jobs = BUILD / '.jobs.json'
        jobs.write_text(json.dumps(render))
        subprocess.run(['node', str(BUILD / 'render.cjs'), str(jobs)], check=True)
        jobs.unlink()


if __name__ == '__main__':
    main()
