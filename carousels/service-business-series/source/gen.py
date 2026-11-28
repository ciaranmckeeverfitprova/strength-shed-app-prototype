"""Generates three Founder Freedom AI carousels as 1080x1350 HTML artboards.

a01-a08  The Christmas Rota   - your AI team covers Christmas
b01-b10  The Invoice          - getting over the fear of investing in your time
c01-c08  The Field Manual     - 5 jobs you should never do by hand again
"""
import random, pathlib

ROOT = pathlib.Path(__file__).parent

FLAKE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
         '<path d="M12 2v20M3.3 7l17.4 10M20.7 7 3.3 17M9 4l3 3 3-3M9 20l3-3 3 3"/></svg>')
TICK = ('<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" '
        'stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')


def arrow(color="#fff"):
    return (f'<svg class="arrow" viewBox="0 0 74 48" fill="none" stroke="{color}" stroke-width="5" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M10 6l18 18-18 18M36 6l18 18-18 18"/></svg>')


def snow(seed, n=40):
    r = random.Random(seed)
    dots = []
    for _ in range(n):
        s = r.choice([3, 4, 5, 6, 8, 10])
        blur = 'filter:blur(2px);' if s >= 8 else ''
        dots.append(f'<i style="left:{r.randint(0,1075)}px;top:{r.randint(0,1345)}px;'
                    f'width:{s}px;height:{s}px;opacity:{r.uniform(.2,.75):.2f};{blur}"></i>')
    return '<div class="snow">' + ''.join(dots) + '</div>'


def page(name, i, n, ground, body, chip=False, last=False, arrow_color="#fff", flakes=0):
    head = ('<!doctype html><html><head><meta charset="utf-8">'
            '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Instrument+Serif:ital@0;1'
            '&family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@500;700;800&display=block" rel="stylesheet">'
            '<link rel="stylesheet" href="base.css"><link rel="stylesheet" href="series.css"></head>')
    prog = '<div class="prog">' + ''.join(
        f'<b class="{"on" if k == i else "done" if k < i else ""}"></b>' for k in range(1, n + 1)) + '</div>'
    html = (head + f'<body class="{ground}">' + (snow(hash(name) % 997, flakes) if flakes else '')
            + f'<div class="logo{" chip" if chip else ""}"></div>'
            + f'<div class="count">{i:02d} <span>/ {n:02d}</span></div>'
            + body + prog + ('' if last else arrow(arrow_color)) + '</body></html>')
    (ROOT / f'{name}.html').write_text(html, encoding='utf-8')


def cutout(right, height, img_h, extra=''):
    return (f'<div class="abs" style="right:{right}px;bottom:0;width:640px;height:{height}px;z-index:4;'
            f'background:url(assets/studio_cut.png) center top/auto {img_h}px no-repeat;'
            f'filter:drop-shadow(0 20px 40px rgba(0,20,70,.5));{extra}"></div>')


def cta(name, i, n, lead, word, after, note):
    page(name, i, n, 'g-cta', f'''
<div class="abs s" style="left:var(--m);top:200px;font-size:78px;line-height:1">{lead}</div>
<div class="abs d" style="left:66px;top:300px;font-size:142px;white-space:nowrap">DM me the word</div>
<div class="abs" style="left:56px;top:490px;z-index:8">
  <div style="position:relative;background:#fff;border-radius:34px;padding:30px 54px 22px;box-shadow:0 24px 50px rgba(0,20,70,.4)">
    <div class="d" style="font-size:180px;color:var(--blue)">&ldquo;{word}&rdquo;</div>
    <i style="position:absolute;left:70px;bottom:-34px;width:0;height:0;border-left:22px solid transparent;border-right:30px solid transparent;border-top:40px solid #fff"></i>
  </div></div>
<div class="abs" style="left:var(--m);top:800px;width:520px;font:600 40px/1.3 var(--sans)">{after}</div>
<div class="abs mono" style="left:var(--m);top:1150px;width:560px;font:700 20px/1.4 var(--mono);letter-spacing:.14em;color:#d8e9ff">{note}</div>
{cutout(-150, 700, 920)}
''', chip=True, last=True)


# ---------------------------------------------------------------- A. The Christmas Rota
A = 8
ROTA_TASKS = ["New enquiries", "Failed payments", "Client check-ins", "Reschedules", "Content"]


def rota(top, cell, tasks=ROTA_TASKS, extra_row=''):
    head = ('<div class="row"><div class="hd">TASK</div><div class="hd">24 DEC</div>'
            '<div class="hd">25 DEC</div><div class="hd">26 DEC</div></div>')
    rows = ''.join(f'<div class="row"><div class="task">{t}</div>' + ''.join(
        f'<div class="cell">{cell}</div>' for _ in range(3)) + '</div>' for t in tasks)
    return f'<div class="rota" style="top:{top}px">{head}{rows}{extra_row}</div>'


page('a01', 1, A, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">Christmas 2026</div>
<div class="abs d" style="left:66px;top:250px;font-size:128px">Who&rsquo;s covering<br>your business</div>
<div class="abs s" style="left:70px;top:494px;font-size:118px;line-height:1;color:var(--blue-hi)">this Christmas?</div>
{rota(650, '<span class="chip you">YOU</span>')}
<div class="abs" style="left:var(--m);top:1140px;font:800 30px/1 var(--sans);letter-spacing:.02em;color:#ff8a96">Every. Single. Slot.</div>
''', flakes=34)

page('a02', 2, A, 'g-dark', f'''
<div class="abs" style="left:0;top:0;width:1080px;height:600px;z-index:2;background:url(assets/laptop.jpg) 46% 32%/cover no-repeat"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:240px;z-index:3;background:linear-gradient(180deg,rgba(4,6,11,.7),transparent)"></div>
<div class="abs" style="left:0;top:300px;width:1080px;height:320px;z-index:3;background:linear-gradient(180deg,transparent,#06101f 92%)"></div>
<div class="abs kick" style="left:var(--m);top:560px;z-index:6">Sound familiar?</div>
<div class="abs d glow" style="left:64px;top:610px;font-size:190px;color:var(--blue);z-index:6">1 in 3</div>
<div class="abs" style="left:580px;top:626px;width:430px;z-index:6;font:600 33px/1.3 var(--sans)">business owners have given up time on <span class="hi">Christmas Day</span> to check or send work emails.</div>
<div class="abs" style="left:var(--m);top:850px;width:936px;height:1.5px;background:rgba(255,255,255,.14);z-index:6"></div>
<div class="abs d glow" style="left:64px;top:890px;font-size:190px;color:var(--blue);z-index:6">70%</div>
<div class="abs" style="left:490px;top:920px;width:520px;z-index:6;font:600 33px/1.3 var(--sans)">feel <span class="hi">guilty</span> taking time off from their business at all.</div>
<div class="abs src" style="left:var(--m);top:1150px;width:936px;z-index:6">Sources: UK survey of 1,000+ SME owners; Uswitch survey of UK business leaders, 2025.</div>
''', chip=True)

page('a03', 3, A, 'g-dark', f'''
<div class="abs s" style="left:var(--m);top:200px;font-size:84px;line-height:1;color:var(--ice)">The problem isn&rsquo;t you.</div>
<div class="abs d" style="left:66px;top:330px;font-size:150px">Your business<br>has one<br>employee</div>
<div class="abs s" style="left:70px;top:735px;font-size:112px;line-height:1;color:var(--blue-hi)">who never clocks off.</div>
<div class="abs" style="left:var(--m);top:930px;width:900px;font:400 40px/1.4 var(--sans);color:#c6d2e4">You don&rsquo;t need more discipline over Christmas.</div>
<div class="abs" style="left:var(--m);top:1000px;width:900px;font:800 52px/1.2 var(--sans)">You need <span class="hi">cover.</span></div>
''', flakes=30)

BADGES = [("Role 01", "Front desk", "Replies to enquiries and DMs, answers FAQs and books calls."),
          ("Role 02", "Accounts", "Catches failed payments early and sends the polite chase."),
          ("Role 03", "Client care", "Onboards new clients and runs every check-in on time."),
          ("Role 04", "Content", "Creates, proofs and schedules a full week of posts.")]
badges = ''.join(
    f'<div class="badge" style="left:{72 + (k % 2) * 486}px;top:{440 + (k // 2) * 372}px">'
    f'<div class="role">{r.upper()}</div><div class="nm">{nm}</div><p>{d}</p><div class="on">ON SHIFT 24/7</div></div>'
    for k, (r, nm, d) in enumerate(BADGES))
page('a04', 4, A, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">Meet your Christmas cover</div>
<div class="abs d" style="left:66px;top:250px;font-size:150px">Your AI <span class="blue glow">team.</span></div>
{badges}
''', flakes=20)

page('a05', 5, A, 'g-dark', f'''
<div class="abs kick" style="left:var(--m);top:200px">The new rota</div>
<div class="abs d" style="left:66px;top:250px;font-size:128px">Same business.</div>
<div class="abs s" style="left:70px;top:372px;font-size:112px;line-height:1;color:var(--blue-hi)">Different Christmas.</div>
{rota(510, '<span class="chip ai">AI</span>', extra_row='<div class="row" style="background:rgba(255,193,77,.1)"><div class="task" style="font-weight:800;color:var(--gold)">You</div>' + ''.join('<div class="cell"><span class="chip off">OFF</span></div>' for _ in range(3)) + '</div>')}
<div class="abs" style="left:var(--m);top:1080px;width:936px;font:800 42px/1.25 var(--sans)">Everything still gets done.<br><span class="hi">Just not by you.</span></div>
''', flakes=34)

page('a06', 6, A, 'g-dark', f'''
<div class="abs" style="inset:0;z-index:2;background:url(assets/dog.jpg) 50% 22%/cover no-repeat"></div>
<div class="abs" style="left:0;bottom:0;width:1080px;height:640px;z-index:3;background:linear-gradient(180deg,transparent,rgba(4,6,11,.94) 58%)"></div>
<div class="abs d glow" style="left:64px;top:860px;font-size:210px;z-index:6">Present.</div>
<div class="abs s" style="left:72px;top:1060px;font-size:76px;line-height:1;z-index:6;color:var(--ice)">Not &ldquo;just checking something.&rdquo;</div>
''', chip=True)

STEPS = [("We map it", "One call to find the admin and repetitive tasks eating your week."),
         ("I build it", "I personally install your AI team into your business."),
         ("You switch off", "It runs. You check in because you want to, not because you have to.")]
steps = ''.join(
    f'<div style="display:flex;gap:34px;align-items:flex-start;padding:34px 0;border-top:2px solid rgba(10,27,56,.12)">'
    f'<div class="d" style="font-size:120px;line-height:.8;color:var(--blue);width:150px">0{k}</div>'
    f'<div><div class="d" style="font-size:62px;color:var(--navy)">{t}</div>'
    f'<div style="font:500 31px/1.38 var(--sans);color:#33415a;margin-top:8px;width:700px">{d}</div></div></div>'
    for k, (t, d) in enumerate(STEPS, 1))
page('a07', 7, A, 'g-light', f'''
<div class="abs kick" style="left:var(--m);top:200px">How it works</div>
<div class="abs d" style="left:66px;top:250px;font-size:150px;color:var(--navy)">Three <span class="blue">steps.</span></div>
<div class="abs" style="left:var(--m);top:470px;width:936px">{steps}</div>
''', chip=True, arrow_color="#0a1b38")

cta('a08', 8, A, 'Want this Christmas off?', 'ROTA',
    'and I&rsquo;ll show you exactly what your AI team would cover.',
    'LIMITED INSTALLS<br>BEFORE 25 DECEMBER')

# ---------------------------------------------------------------- B. The Invoice
B = 10

page('b01', 1, B, 'g-black', f'''
<div class="abs" style="left:0;top:0;width:1080px;height:860px;z-index:2;background:url(assets/ship.jpg) 30% 18%/cover no-repeat"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:220px;z-index:3;background:linear-gradient(180deg,rgba(5,7,11,.65),transparent)"></div>
<div class="abs" style="left:0;top:440px;width:1080px;height:440px;z-index:3;background:linear-gradient(180deg,transparent,#06080c 86%)"></div>
<div class="abs d" style="left:66px;top:700px;font-size:120px;z-index:6">The most expensive<br>employee in your<br>business is <span class="s blue glow" style="text-transform:none;font-size:190px;line-height:0">you.</span></div>
''', chip=True)

page('b02', 2, B, 'g-black', f'''
<div class="abs kick" style="left:var(--m);top:200px">The invoice you never see</div>
<div class="receipt" style="left:150px;top:270px;width:780px;transform:rotate(-1.5deg)">
  <div style="display:flex;justify-content:space-between;font-weight:800;letter-spacing:.08em"><span>INVOICE #0001</span><span>BILL TO: YOU</span></div>
  <hr>
  <div class="ln"><span>Admin &amp; backend</span><span class="dots"></span><span>11 hrs/wk*</span></div>
  <div class="ln"><span>Your time</span><span class="dots"></span><span>&times; &pound;75/hr**</span></div>
  <div class="ln"><span>Per week</span><span class="dots"></span><span>&pound;825</span></div>
  <hr>
  <div style="font-weight:800;letter-spacing:.08em">PER YEAR (52 WEEKS)</div>
  <div class="d" style="font-size:150px;color:#0a1b38;margin:6px 0 4px">&pound;42,900</div>
  <hr>
  <div style="font-size:24px;line-height:1.4">PAID IN: evenings, weekends,<br>and Christmas.</div>
</div>
<div class="stamp" style="left:610px;top:900px;transform:rotate(-12deg)">Unpaid</div>
<div class="abs src" style="left:var(--m);top:1150px;width:936px">* Avg UK owner on admin &amp; finance (Amex / Small Business Saturday UK, 1,000 owners). ** Example rate. Use your own.</div>
''')

page('b03', 3, B, 'g-black', f'''
<div class="abs s" style="left:var(--m);top:200px;font-size:96px;line-height:1;color:var(--ice)">So why haven&rsquo;t you</div>
<div class="abs d" style="left:66px;top:300px;font-size:150px">fixed it yet?</div>
<div class="abs" style="left:var(--m);top:520px;width:936px">
  <div style="font:700 22px/1 var(--mono);letter-spacing:.14em;color:#ff8a96">HOW SPENDING &pound;X FEELS</div>
  <div style="height:56px;width:900px;border-radius:12px;background:linear-gradient(90deg,#ff3b4e,#ff7a5c);margin:16px 0 34px;box-shadow:0 0 30px rgba(255,59,78,.4)"></div>
  <div style="font:700 22px/1 var(--mono);letter-spacing:.14em;color:var(--blue-hi)">HOW GAINING &pound;X OF TIME FEELS</div>
  <div style="height:56px;width:450px;border-radius:12px;background:var(--blue);margin-top:16px;box-shadow:0 0 30px rgba(10,132,255,.5)"></div>
</div>
<div class="abs" style="left:var(--m);top:820px;width:936px;font:400 34px/1.45 var(--sans);color:#c6d2e4">It&rsquo;s called <b style="color:#fff">loss aversion</b>: a loss feels roughly twice as strong as an equal gain. So money leaving your account feels huge, and the hours you lose every week feel normal.</div>
<div class="abs" style="left:var(--m);top:1080px;width:936px;font:800 42px/1.25 var(--sans)">It&rsquo;s not a money problem.<br><span class="hi">It&rsquo;s a wiring problem.</span></div>
''')

FEARS = [
    ("I can&rsquo;t afford it right now.",
     "You&rsquo;re already paying. Just in evenings instead of pounds.",
     "Every week you wait costs the same hours. The only choice is what you pay with."),
    ("What if it doesn&rsquo;t work for my business?",
     "Then you&rsquo;ve lost some money. Doing nothing guarantees you lose the time.",
     "Start with the one task that drains you most. Prove it there, then build on it."),
    ("My clients will feel the difference.",
     "They will. Faster replies, no missed check-ins, and an owner who isn&rsquo;t running on empty.",
     "Automate the admin. Never the relationship."),
    ("I don&rsquo;t have time to set it up.",
     "That&rsquo;s exactly why it&rsquo;s done for you.",
     "I personally install it into your business. Your only job is to stop doing the task."),
]
for k, (fear, reframe, support) in enumerate(FEARS, 1):
    page(f'b{3 + k:02d}', 3 + k, B, 'g-black', f'''
<div class="stamp" style="left:72px;top:190px;transform:rotate(-6deg)">Fear #{k}</div>
<div class="abs s" style="left:var(--m);top:330px;width:936px;font-size:96px;line-height:1.05;color:#e8edf6"><span class="strike">&ldquo;{fear}&rdquo;</span></div>
<div class="abs kick" style="left:var(--m);top:640px">The reframe</div>
<div class="abs" style="left:var(--m);top:695px;width:936px;font:800 52px/1.2 var(--sans)">{reframe}</div>
<div class="abs" style="left:var(--m);top:990px;width:936px;padding-left:26px;border-left:5px solid var(--blue);font:400 33px/1.4 var(--sans);color:#c6d2e4">{support}</div>
''')

page('b08', 8, B, 'g-black', f'''
<div class="abs s" style="left:var(--m);top:200px;font-size:84px;line-height:1;color:#9fb0c8">Stop asking</div>
<div class="abs d" style="left:66px;top:296px;font-size:100px;color:#9fb0c8;white-space:nowrap"><span class="strike">&ldquo;Can I afford this?&rdquo;</span></div>
<div class="abs s" style="left:var(--m);top:520px;font-size:84px;line-height:1;color:var(--ice)">Start asking</div>
<div class="abs d glow" style="left:66px;top:616px;font-size:122px;color:var(--blue)">&ldquo;What is another<br>year of this<br>costing me?&rdquo;</div>
''')

page('b09', 9, B, 'g-black', f'''
<div class="abs kick" style="left:var(--m);top:200px">What you&rsquo;re actually buying</div>
<div class="abs d" style="left:66px;top:250px;font-size:150px">Not software.</div>
<div class="abs s" style="left:70px;top:390px;font-size:120px;line-height:1;color:var(--blue-hi)">Your week back.</div>
<div class="abs" style="left:var(--m);top:570px;width:936px">
''' + ''.join(
    f'<div style="display:flex;gap:22px;align-items:center;padding:24px 0;border-top:1.5px solid rgba(255,255,255,.12);font:600 36px/1.2 var(--sans)">'
    f'<span class="tick">{TICK}</span>{t}</div>'
    for t in ["Evenings that are actually yours", "Friday afternoons off", "A team that never forgets a check-in",
              "Time to grow the business, not run it"]) + '''</div>
<div class="abs" style="left:var(--m);top:1110px;width:936px;font:800 40px/1.25 var(--sans)">My clients save <span class="hi">20+ hours</span> every single week.</div>
''')

cta('b10', 10, B, 'Ready to get your time back?', 'TIME',
    'and I&rsquo;ll map where your hours are going and what it takes to get them back.',
    'FOR GYM OWNERS, COACHES,<br>CONSULTANTS &amp; CLINICS')

# ---------------------------------------------------------------- C. The Field Manual
C = 8
JOBS = [
    ("Replying to<br>new enquiries",
     "Leads message at 9pm. You reply at 9am. By then they&rsquo;ve booked with someone else.",
     "Replies in seconds, 24/7. Answers the FAQs, qualifies the lead and books the call into your diary.",
     "GYM", "&ldquo;How much is membership?&rdquo; answered and a trial booked before you&rsquo;ve finished your session."),
    ("Onboarding<br>new clients",
     "Forms, welcome emails, contracts, app set-up. Copy and paste, for every single client.",
     "One trigger sends it all: welcome, forms, payment set-up and first booking. Nobody lifts a finger.",
     "COACH", "Client pays, and the welcome pack, intake form and kick-off call go out on their own."),
    ("Chasing failed<br>payments",
     "Cards expire. Payments fail. Nobody notices until the money&rsquo;s been missing for months.",
     "Audits your Stripe, catches failed payments early and sends the polite chase for you.",
     "MEMBERSHIPS", "A failed payment is flagged and chased the same day, not at month-end."),
    ("Client<br>check-ins",
     "You mean to check in. Then the week happens. Clients drift, and quietly cancel.",
     "Sends personal check-ins, reminders and rebooking nudges on schedule. Nobody has to chase.",
     "CLINIC", "Appointment reminders and &ldquo;time to rebook&rdquo; messages go out automatically."),
    ("Writing a week<br>of content",
     "10pm, blank screen, trying to think of something to post. Again.",
     "Creates, proofs and schedules a full week of content in your voice. You just approve it.",
     "CONSULTANT", "A week of posts ready to approve on Monday morning."),
]

page('c01', 1, C, 'g-grid', f'''
<div class="abs" style="left:var(--m);top:196px"><span class="niche">GYMS</span><span class="niche">COACHES</span><span class="niche">CONSULTANTS</span><span class="niche">CLINICS</span></div>
<div class="abs d" style="left:66px;top:270px;font-size:140px">5 jobs you<br>should never<br>do by hand</div>
<div class="abs s" style="left:70px;top:650px;font-size:120px;line-height:1;color:var(--blue-hi)">again.</div>
<div class="abs" style="left:var(--m);top:810px;width:600px">''' + ''.join(
    f'<div style="display:flex;gap:24px;align-items:center;padding:12px 0;border-top:1.5px solid rgba(255,255,255,.1)">'
    f'<span class="d blue" style="font-size:48px;width:60px">0{k}</span><span class="redact" style="width:{w}px"></span></div>'
    for k, w in enumerate([420, 360, 470, 300, 390], 1)) + '''</div>
<div class="abs" style="left:650px;top:900px;width:360px;transform:rotate(6deg);z-index:8;background:var(--gold);color:#1a1200;
  padding:26px 28px;border-radius:14px;box-shadow:0 20px 40px rgba(0,0,0,.45);font:800 34px/1.2 var(--sans)">#3 is quietly costing you money every month.</div>
''')

for k, (title, hurt, ai, tag, eg) in enumerate(JOBS, 1):
    page(f'c{k + 1:02d}', k + 1, C, 'g-grid', f'''
<div class="ghost" style="right:20px;top:150px">0{k}</div>
<div class="abs kick" style="left:var(--m);top:200px;z-index:6">Job 0{k} / 05</div>
<div class="abs d" style="left:66px;top:250px;font-size:130px;z-index:6">{title}</div>
<div class="card bad" style="top:540px"><div class="lb">&#10005; Why it hurts</div><p>{hurt}</p></div>
<div class="card good" style="top:780px"><div class="lb">&#10003; What AI does instead</div><p>{ai}</p></div>
<div class="eg" style="top:1060px"><b>{tag}</b>{eg}</div>
''')

page('c07', 7, C, 'g-grid', f'''
<div class="abs kick" style="left:var(--m);top:200px">Add them up</div>
<div class="abs" style="left:var(--m);top:250px;width:936px">''' + ''.join(
    f'<div style="display:flex;gap:22px;align-items:center;padding:20px 0;border-top:1.5px solid rgba(255,255,255,.12)">'
    f'<span class="d blue" style="font-size:44px;width:60px">0{k}</span><span style="flex:1;font:600 34px/1.2 var(--sans)">{t}</span>'
    f'<span class="chip ai" style="min-width:0;font-size:18px">AUTOMATED</span></div>'
    for k, t in enumerate(["New enquiries", "Client onboarding", "Failed payments", "Client check-ins", "Weekly content"], 1)) + '''</div>
<div class="abs" style="left:var(--m);top:720px;width:936px;height:3px;background:#fff;opacity:.85"></div>
<div class="abs kick" style="left:var(--m);top:760px;color:#9fb0c8">What my clients save</div>
<div class="abs d glow" style="left:60px;top:800px;font-size:300px;color:var(--blue)">20+</div>
<div class="abs d" style="left:540px;top:850px;font-size:96px;line-height:.95">Hours every<br>single week.</div>
''')

page('c08', 8, C, 'g-dark', f'''
<div class="abs" style="inset:0;z-index:2;background:url(assets/balcony.jpg) 50% 18%/cover no-repeat"></div>
<div class="abs" style="left:0;bottom:0;width:1080px;height:760px;z-index:3;background:linear-gradient(180deg,transparent,rgba(4,6,11,.95) 50%)"></div>
<div class="abs d" style="left:66px;top:700px;font-size:128px;z-index:6">Which one is<br><span class="blue glow">eating your week?</span></div>
<div class="abs" style="left:var(--m);top:960px;display:flex;gap:18px;z-index:6">''' + ''.join(
    f'<div class="bauble" style="margin-top:0;width:92px;height:92px;font-size:42px">{k}</div>'.replace('class="bauble"', 'class="bauble nb"')
    for k in range(1, 6)) + '''</div>
<div class="abs" style="left:var(--m);top:1090px;width:936px;z-index:6;font:600 38px/1.3 var(--sans)">DM me the number and I&rsquo;ll show you <span class="hi">how I&rsquo;d automate it.</span></div>
''', chip=True, last=True)

print('ok')
