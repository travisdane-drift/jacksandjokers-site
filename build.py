#!/usr/bin/env python3
"""Builds the static pages. Run: python3 build.py  (writes *.html next to this file)."""
import pathlib

HERE = pathlib.Path(__file__).parent
NAV = [("team.html", "Team"), ("schedule.html", "Schedule"), ("media.html", "Media"), ("parts.html", "Parts"),
       ("index.html#ride", "Ride Along"), ("https://slidestarapparel.com", "Shop"), ("partners.html", "Partners")]
PLAY = '<span class="play"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="#0A0A0C"><path d="M7 4l14 8-14 8z"/></svg></span>'


def FLIP(style):
    """Corey's car: the real photo cross-fading with the 2027 concept livery composited onto it."""
    return (f'<div class="flip" style="{style}"><img src="img/corey-real.jpg" alt="Corey&#39;s black and red New Edge Mustang mid-slide in front of a crowd" loading="lazy">'
            '<img class="b" src="img/corey-livery.jpg" alt="The same shot with the planned 2027 livery mocked up on the car" loading="lazy">'
            '<span class="lab a">As raced</span><span class="lab b">2027 concept livery</span></div>')


def T(text):
    """Marks a detail that still needs the team's input."""
    return f'<span class="todo">[{text}]</span>'


def page(fname, title, desc, body, hero=False):
    links = "".join(
        f'<a href="{h}"{" class=quiet" if l == "Partners" and h != fname else ""}{" aria-current=page" if h == fname else ""}>{l}</a>'
        for h, l in NAV)
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Jacks &amp; Jokers Garage">
<meta property="og:url" content="https://jacksandjokersgarage.com/{'' if fname == 'index.html' else fname}">
<meta property="og:image" content="https://jacksandjokersgarage.com/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Two Jacks &amp; Jokers Mustangs drifting together at night in tire smoke">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A0A0C">
<!-- Remove the next line at launch so search engines can list the site -->
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="css/site.css">
<!-- Google Analytics (GA4). Only runs on the live domain, so deploy previews are not counted. -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-PEKT16LLR1"></script>
<script>
if (location.hostname.endsWith('jacksandjokersgarage.com')) {{
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-PEKT16LLR1');
}}
</script>
</head>
<body>
<header class="site-head">
<div class="wrap">
<a class="logo" href="index.html"><img src="img/logo.svg" alt="Jacks and Jokers Garage" width="198" height="58"></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{links}</nav>
</div>
</header>
<main>
{body}
</main>
<footer class="site-foot">
<div class="wrap">
<img src="img/logo.svg" alt="Jacks and Jokers Garage" width="218" height="64">
<div class="row" style="gap:8px 22px">
<a href="https://instagram.com/jacksandjokersgarage">@jacksandjokersgarage</a>
<a href="https://instagram.com/mylittleponycar">@mylittleponycar</a>
<a href="https://instagram.com/stroup_performance">@stroup_performance</a>
<a href="https://www.youtube.com/@racefuelonly">Race Fuel Only on YouTube</a>
<a href="https://slidestarapparel.com">Shop Slide Star</a>
<a href="partners.html">Partners</a>
</div>
<p>No cars were treated gently in the making of this website.</p>
</div>
</footer>
<script src="js/site.js"></script>
</body>
</html>
"""
    (HERE / fname).write_text(html, encoding="utf-8")


DRIVERS = f"""
<article class="card" style="--c:var(--pink)"><img src="img/mlp-smoke.jpg" alt="Pink My Little Pony Mustang drifting with a wall of tire smoke" loading="lazy">
<div class="body"><p class="k">The My Little Pony car</p><h3 class="d h3" style="margin-top:8px">Travis</h3>
<p class="small soft" style="margin-top:12px">Pink, loud and usually surrounded by kids who want a photo. It makes strangers smile right before it makes them cover their ears.</p><a href="travis.html" style="display:inline-block;margin-top:14px;padding:10px 0;font-size:14px;font-weight:700">Driver and car details</a></div></article>
<article class="card" style="--c:var(--blue)"><img src="img/fox-pan.jpg" alt="Dark blue Fox body Mustang mid-drift with tire smoke" loading="lazy">
<div class="body"><p class="k">EcoBoost Fox body</p><h3 class="d h3" style="margin-top:8px">Dalton</h3>
<p class="small soft" style="margin-top:12px">A turbo EcoBoost where the V8 is supposed to be, built by the guy who designs the swap kits. He has a habit of ending up on the broadcast.</p><a href="dalton.html" style="display:inline-block;margin-top:14px;padding:10px 0;font-size:14px;font-weight:700">Driver and car details</a></div></article>
<article class="card" style="--c:var(--purple)">{FLIP("height:250px")}
<div class="body"><p class="k">Widebody New Edge · 4.6</p><h3 class="d h3" style="margin-top:8px">Corey</h3>
<p class="small soft" style="margin-top:12px">The newest build on the team and the widest thing in the paddock. Shown as raced, and with the livery planned for 2027.</p><a href="corey.html" style="display:inline-block;margin-top:14px;padding:10px 0;font-size:14px;font-weight:700">Driver and car details</a></div></article>
"""

NUMS = """
<div class="wrap row nums">
<div><b class="d pink">36</b><p class="k" style="margin-top:6px">Times on the GRIDLIFE<br>broadcast in 2026</p></div>
<div><b class="d blue">13</b><p class="k" style="margin-top:6px">Weekends on the<br>2027 calendar</p></div>
<div><b class="d teal">3</b><p class="k" style="margin-top:6px">Mustangs built in<br>our own garage</p></div>
<div><b class="d purple">0</b><p class="k" style="margin-top:6px">Hotel rooms booked.<br>The van is fine.</p></div>
</div>"""

PARTNER_STRIP = """
<section id="partners"><div class="wrap" style="padding-top:72px;padding-bottom:40px">
<div class="row rule" style="gap:24px 56px;align-items:center;justify-content:space-between">
<div style="flex:1 1 420px"><p class="k">Partners</p>
<p class="d" style="font-size:clamp(34px,3.8vw,52px);font-weight:800;margin-top:12px">There is still room on the cars for 2027.</p>
<p class="small soft" style="margin-top:12px;max-width:520px">We build every partnership around what you need, from a decal to a full day at the track for your people.</p></div>
<a class="btn sm" href="partners.html">Partner with us</a>
</div></div></section>"""

# ---------------------------------------------------------------- Home
page("index.html", "Jacks & Jokers Garage | All-Mustang drift team",
     "Three drivers, three Mustangs. Schedule, media and free ride-alongs from the Jacks & Jokers drift team.", f"""
<section class="hero">
<img src="img/hero-tandem.jpg" alt="The Fox body and the My Little Pony car drifting together at night, underglow lit, in a cloud of tire smoke">
<div class="wrap">
<p class="k" style="color:var(--ink)">All-Mustang drift team</p>
<h1 class="d h1 big" style="margin-top:18px">Build. <span class="pink">Drift.<br>Destroy. Repeat.</span></h1>
<div class="row hero-foot">
<div class="row" style="gap:14px"><a class="btn primary" href="schedule.html">See the 2027 schedule</a><a class="btn" href="#ride">Ride along for free</a></div>
<a class="count" href="schedule.html" data-countdown><b class="d blue" data-days>–</b>
<span><span class="k" style="display:block">Days until we slide again</span><span style="display:block;font-weight:700;margin-top:4px" data-next></span></span></a>
</div></div>
</section>

<section class="sec" id="team"><div class="wrap">
<div class="row split"><div><p class="k">The team</p><h2 class="d h2" style="margin-top:14px">Three drivers.<br>Three ponies.</h2></div>
<p class="soft">Every car here is built, wired, tuned and fixed by the people who drive it. We mount our own tires, sleep in the van and film the whole thing, because half the fun is watching it back.</p></div>
<div class="row cards">{DRIVERS}</div>
<p class="small mute" style="margin-top:24px">And Adam, who is behind the camera for all of it and is the reason any of us look good. <a href="team.html" style="font-weight:700">Meet the team</a></p>
</div></section>

<section class="sec" id="latest"><div class="wrap">
<div class="row" style="gap:20px;justify-content:space-between;align-items:flex-end">
<div><p class="k">News and media</p><h2 class="d h2" style="margin-top:14px">Fresh off the trailer.</h2></div>
<a href="media.html" class="mute" style="font-weight:600;padding:12px 0">All photos and video</a></div>
<div class="row grid" style="margin-top:44px">
<a class="feature" href="media.html" style="flex:2 1 480px"><img src="img/foxpan.jpg" alt="Dark blue Fox body Mustang mid-drift with tire smoke" loading="lazy">{PLAY}
<span class="cap"><span class="k" style="display:block;color:var(--ink)">Race Fuel Recap · Watkins Glen</span>
<span class="d" style="display:block;font-size:38px;font-weight:800;margin-top:8px">On the broadcast 20 times in one weekend</span></span></a>
<div class="news" style="flex:1 1 300px">
<div><span class="k blue">Schedule</span><b>The 2027 calendar is set: five GRIDLIFE rounds, Pro-Am and a summer at Lake Erie</b></div>
<div><span class="k pink">Build log</span><b>The MLP car gets a Cobra IRS this winter</b></div>
<div><span class="k purple">Build log</span><b>Corey’s New Edge goes under the knife for its Pro-Am safety build</b></div>
</div></div>
<div class="row grid strip" style="margin-top:16px">
<img src="img/tandem-night-1.jpg" alt="Both cars sliding through smoke under the lights" loading="lazy">
<img src="img/mlp-side.jpg" alt="The My Little Pony car side-on at full lock with smoke pouring off the rear tires" loading="lazy">
<img src="img/team-glow.jpg" alt="The two cars parked together at dusk with their underglow on" loading="lazy">
</div></div></section>

<section style="padding:80px 0 24px">{NUMS}</section>

<section class="sec" id="schedule" style="padding-top:80px"><div class="wrap">
<div class="row" style="gap:20px;justify-content:space-between;align-items:flex-end">
<div><p class="k">2027 season</p><h2 class="d h2" style="margin-top:14px">Come find us.</h2></div>
<a href="schedule.html" class="mute" style="font-weight:600;padding:12px 0">Full schedule, including Lake Erie</a></div>
<div class="events" data-events="short"></div>
</div></section>

<section class="sec" id="ride" style="padding-top:80px"><div class="wrap"><div class="row panel">
<div style="flex:1 1 360px"><p class="k teal">Always free</p><h2 class="d h2" style="margin-top:14px">Ride shotgun.</h2>
<p class="soft" style="margin-top:22px;max-width:460px">Every car on the team has a passenger seat, and at GRIDLIFE and Lake Erie grassroots weekends we fill them with whoever asks nicely. It costs nothing and you will not stop grinning for a day.</p></div>
<div style="flex:1 1 360px;align-self:center">
<p class="d" style="font-size:34px;font-weight:800">Sign-ups open before the season starts.</p>
<p class="small soft" style="margin-top:12px">You will be able to pick your event, car and time right here, and we will text you when you are up. Until then, follow along and we will shout when booking opens.</p>
<a class="btn sm" style="margin-top:22px" href="https://instagram.com/jacksandjokersgarage">Follow @jacksandjokersgarage</a></div>
</div></div></section>
{PARTNER_STRIP}
""")

# ---------------------------------------------------------------- Team
def bio(color, kicker, name, img, alt, paras, season, flip=False, link=""):
    pic = FLIP("flex:1 1 420px;min-width:0;height:400px;border-radius:6px") if img == "corey-flip" else f'<img src="img/{img}" alt="{alt}" loading="lazy" style="flex:1 1 420px;min-width:0;height:400px;object-fit:cover;border-radius:6px">' if img else f'<div class="ph" style="flex:1 1 420px;height:400px;border-radius:6px">{alt}</div>'
    text = f"""<div style="flex:1 1 420px"><p class="k" style="color:var(--{color})">{kicker}</p>
<h2 class="d h2" style="margin-top:12px">{name}</h2>{"".join(f'<p class="soft" style="margin-top:18px">{p}</p>' for p in paras)}
<p class="small mute" style="margin-top:18px"><b style="color:var(--ink)">2026:</b> {season}</p>
<a class="btn sm" style="margin-top:22px" href="{link}">{name}'s full profile</a></div>"""
    return f'<section class="sec" style="padding-top:72px"><div class="wrap row" style="gap:40px 64px;align-items:center{";flex-direction:row-reverse" if flip else ""}">{pic}{text}</div></section>'


page("team.html", "The team | Jacks & Jokers Garage",
     "Meet Travis, Dalton, Corey and Adam: three drivers, three Mustangs and the one behind the camera.", f"""
<section><div class="wrap" style="padding-top:64px">
<p class="k">The team</p>
<h1 class="d h1" style="margin-top:16px">We do the work. <span class="pink">Then we do donuts.</span></h1>
<p class="lead" style="margin-top:24px">Jacks &amp; Jokers is three drivers and one camera guy who build, wire, tune and fix every car themselves. No shop bill, no hired crew, no hotel. Just Mustangs, a lot of tires and people who like each other.</p>
</div></section>
{bio("pink", "The My Little Pony car", "Travis", "mlp-side.jpg", "The My Little Pony car at full lock with smoke pouring off the rear tires",
     ["Travis started Jacks &amp; Jokers in 2009 building trucks, off-roaders and more than 100 caf&eacute; racers. He is an electrician by trade who pulled a 2003 Mustang GT out of a junkyard, put a Coyote in it and made it look like a cartoon pony. Kids line up for photos with it at every event, which is the whole point."],
     "GRIDLIFE CMP, Gingerman, Watkins Glen and Lime Rock, Carlisle Ford Nationals, Holley Ford Fest", link="travis.html")}
{bio("blue", "EcoBoost Fox body", "Dalton", "fox-side.jpg", "Dark blue Fox body notchback sliding past in a blur",
     ["Dalton Stroup, No. 80, from Kittanning, PA. An electronics engineer by day, the team's lead mechanic and fabricator on weekends, and the founder of Stroup Performance. His 1988 notchback runs a 400-horsepower turbocharged EcoBoost where everyone expects a V8, on mounts he designed himself."],
     "GRIDLIFE Gingerman, Watkins Glen and Lime Rock, Carlisle Ford Nationals, Holley Ford Fest", flip=True, link="dalton.html")}
{bio("purple", "Widebody New Edge · 4.6", "Corey", "corey-flip", "",
     ["Corey Grzywacz, No. 32, from Pittsburgh. He rode along with Dalton once, bought a Mustang by the end of that year and drove his first event in July 2025. His 1999 GT wears a widebody kit and is getting a full safety build over the winter. He's also the team's mechanic, apparel designer and occasional cameraman."],
     "GRIDLIFE Watkins Glen, Carlisle Ford Nationals, Holley Ford Fest", link="corey.html")}
<section class="sec" style="padding-top:72px"><div class="wrap">
<p class="k teal">Behind the camera · Media lead</p><h2 class="d h2" style="margin-top:12px">Adam Peffer</h2>
<div class="row" style="gap:32px 64px;margin-top:8px">
<div style="flex:1 1 420px">
<p class="soft" style="margin-top:18px">Adam is from Butler, PA and has been shooting since 2012, when he got serious about filming skateboarding on a Canon GL2. The gear got better and the subjects got faster. He first pointed a camera at the My Little Pony car as a piece for his portfolio and enjoyed it so much that the team became his main focus.</p>
<p class="soft" style="margin-top:18px">His weekend starts days before anyone loads a trailer, with the cameras and gear prepped. On site he hunts for angles, checks what the drivers want, rigs GoPros in the cars and shoots from his main camera all day. If there is enough downtime, a short edit goes out before the event is over. Short videos land the same day and the longer ones within a week.</p>
<p class="soft" style="margin-top:18px">Off the camera he does whatever is needed: cooking, cleaning up, running for parts or lending a hand on a car. The drivers all film and edit too, which is how a three-car team puts out content like a much bigger one.</p>
<div class="row" style="gap:12px;margin-top:24px"><a class="btn sm" href="media.html">See the work</a><a class="btn sm" href="https://instagram.com/racefuelonly.tv">@racefuelonly.tv on Instagram</a><a class="btn sm" href="https://www.instagram.com/reel/DXc9RZ2h_q5/">Adam's pick of 2026</a></div>
</div>
<div style="flex:1 1 420px"><div class="qa" style="--c:var(--teal);margin-top:18px;grid-template-columns:1fr">
<div><h3 class="d">The shot I'm proudest of</h3><p>A camera rigged on the quarter panel of the My Little Pony car at Watkins Glen. I'd just met Dennis, who was also shooting media there. We were brainstorming it and realized we had ten minutes until the cars had to be on track. We slammed it together just in time for them to leave. The shot was awesome.</p></div>
<div><h3 class="d">What I want you to feel</h3><p>I want someone to wish they were at that event with us. Maybe it makes them want to take up driving themselves, or plan to go to one of the events we showed.</p></div>
<div><h3 class="d">What a partner gets from our media</h3><p>You see multiple sides of the event. You get a lot of drifting while still seeing the personal side of it.</p></div>
<div><h3 class="d">Who I want to thank</h3><p>My wife, who is always supportive and understanding with schedules to make it all work. And Travis, Corey and Dalton, for trusting me to show them in the right light.</p></div>
</div></div>
</div>
<div class="facts" style="margin-top:40px"><div><span class="k">Hometown</span><b>Butler, PA</b></div><div><span class="k">Day job</span><b>Outside sales</b></div><div><span class="k">Shooting since</span><b>2012</b></div><div><span class="k">First drift event shot</span><b>Holley Ford Fest</b></div><div><span class="k">Favourite track to shoot</span><b>Watkins Glen</b></div><div><span class="k">Favourite corner</span><b>The Bus Stop, Watkins Glen</b></div><div><span class="k">2026 events</span><b>GRIDLIFE CMP, GRIDLIFE Watkins Glen, Carlisle Ford Nationals, Holley Ford Fest</b></div><div><span class="k">Videos posted in 2026</span><b>25</b></div><div><span class="k">Reposted by</span><b>Carlisle Ford Nationals</b></div><div><span class="k">Camera</span><b>Panasonic G85, 45&ndash;150 mm</b></div><div><span class="k">Drone</span><b>DJI Mini 3 Pro</b></div><div><span class="k">In-car</span><b>GoPro</b></div><div><span class="k">Gimbal and audio</span><b>DJI Ronin, DJI mics</b></div><div><span class="k">Edits in</span><b>CapCut and DaVinci Resolve</b></div><div><span class="k">Photo or video</span><b>Video</b></div><div><span class="k">Edits to</span><b>Zedd, &ldquo;I Want You to Know&rdquo;</b></div><div><span class="k">Track-day food</span><b>Hot dogs</b></div><div><span class="k">Closest call</span><b>The My Little Pony car, at Ford Nationals</b></div><div><span class="k">Dream car to film</span><b>Adam LZ's four-rotor Supra</b></div><div><span class="k">Golden hour or night</span><b>Golden hour</b></div><div><span class="k">Style in three words</span><b>Aggressive, cinematic, immersive</b></div><div><span class="k">Chasing in 2027</span><b>The best shot</b></div></div>
</div></section>
<section style="padding:56px 0 0">{NUMS}</section>
{PARTNER_STRIP}
""")

# ---------------------------------------------------------------- Schedule
page("schedule.html", "2027 schedule | Jacks & Jokers Garage",
     "Where to find the Jacks & Jokers drift team in 2027: GRIDLIFE, Great Lakes Pro-Am and Lake Erie Speedway.", f"""
<section><div class="wrap" style="padding-top:64px">
<p class="k">2027 season</p>
<h1 class="d h1" style="margin-top:16px">Come <span class="pink">find us.</span></h1>
<p class="lead" style="margin-top:24px">Thirteen weekends, three series and a lot of time at Lake Erie Speedway. Dates marked TBD go up the day the series posts them.</p>
<div class="row chips" style="margin-top:36px" data-filter="events" role="group" aria-label="Filter by series">
<button class="chip" type="button" value="all" aria-pressed="true">Everything</button>
<button class="chip" type="button" value="GRIDLIFE" aria-pressed="false">GRIDLIFE</button>
<button class="chip" type="button" value="Pro-Am" aria-pressed="false">Pro-Am</button>
<button class="chip" type="button" value="Grassroots" aria-pressed="false">Grassroots</button>
</div>
<div class="events" data-events="full" style="margin-top:28px"></div>
<p class="small mute" style="margin-top:24px">Come say hi in the paddock. Look for the pink one.</p>
</div></section>
<section class="sec" style="padding-top:72px"><div class="wrap"><div class="row panel" style="align-items:center;justify-content:space-between">
<div style="flex:1 1 420px"><p class="k teal">Always free</p><p class="d h3" style="margin-top:10px">Ride-alongs at GRIDLIFE and grassroots weekends.</p>
<p class="small soft" style="margin-top:12px">Booking opens before the season starts.</p></div>
<a class="btn sm" href="index.html#ride">How it works</a></div></div></section>
{PARTNER_STRIP}
""")

# ---------------------------------------------------------------- Media
def tile(kind, color, img, alt, title):
    return f"""<figure class="tile" data-kind="{kind}" style="margin:0;--c:var(--{color})"><img src="img/{img}" alt="{alt}" loading="lazy"><span class="tag">{kind}</span>
<figcaption class="cap"><b style="display:block">{title}</b></figcaption></figure>"""


TILES = "".join([
    tile("Photo", "teal", "hero-tandem.jpg", "Both team cars drifting together at night with underglow lit", "Neon and tire smoke"),
    tile("Photo", "teal", "mlp-smoke.jpg", "The My Little Pony car trailing a wall of smoke", "The MLP car doing MLP car things"),
    tile("Photo", "teal", "fox-pan.jpg", "Fox body mid-drift with tire smoke", "Sixty feet of smoke"),
    tile("Photo", "teal", "tandem-night-2.jpg", "The Fox body leading the My Little Pony car through smoke", "Door to door"),
    tile("Photo", "teal", "fox-cone.jpg", "Fox body sliding past a cone with a second car in the smoke", "Cone, meet door"),
    tile("Photo", "teal", "team-glow.jpg", "Both cars parked at dusk with underglow on", "After hours"),
    tile("Photo", "teal", "tandem.jpg", "Two Mustangs in tandem in front of a grandstand", "Tandem in front of a full house"),
    tile("Photo", "teal", "fox-dirt.jpg", "Fox body kicking up dirt off the edge of the track", "Dalton goes gardening"),
    tile("Photo", "teal", "mlp-paddock.jpg", "The My Little Pony car parked in the paddock", "Paddock parking, pony edition"),
    tile("Photo", "teal", "mlp-holley-1.jpg", "The My Little Pony car sliding along the wall under a Holley banner", "Under the Holley banner"),
    tile("Photo", "teal", "fox-bw.jpg", "Black and white shot of the Fox body throwing smoke past empty grandstands", "In black and white"),
    tile("Photo", "teal", "mlp-holley-2.jpg", "The My Little Pony car at full lock in front of a crowd on the hill", "Ford Fest, full lock"),
])

B = "https://youtu.be/"
BROADCAST = [
 ("CMP", [("Travis, kart track", "arZmPuTaDyk?t=1594", 0)]),
 ("Gingerman", [("Dalton goes off", "sElSvNxOb8s?t=6082", 0), ("Travis, Turn 1", "sElSvNxOb8s?t=6271", 0), ("Travis, mid-corner", "vQdPiYNeICY?t=34309", 0), ("Dalton, back half", "vQdPiYNeICY?t=34540", 0)]),
 ("Watkins Glen", [("Travis, Bus Stop", "etVATwq4bdM?t=5937", 0), ("Travis and Dalton, Turns 8–9", "etVATwq4bdM?t=6006", 0), ("Travis and Dalton, Turns 8–9", "etVATwq4bdM?t=6188", 0), ("Dalton, Carousel", "etVATwq4bdM?t=6924", 0),
   ("Dalton and Faruk", "a8C1vR99ywM?t=6148", 0), ("Dalton, Carousel", "a8C1vR99ywM?t=10299", 0), ("Dalton, Bus Stop", "a8C1vR99ywM?t=10467", 0), ("Travis, Turn 9", "a8C1vR99ywM?t=20395", 0),
   ("Travis and Dalton with T-Pain", "a8C1vR99ywM?t=20601", 0), ("Dalton and Travis, Turns 10–11", "a8C1vR99ywM?t=20791", 0), ("Corey, skidpad", "a8C1vR99ywM?t=26377", 0), ("Travis, Turn 9", "a8C1vR99ywM?t=26911", 0),
   ("Travis, Carousel", "a8C1vR99ywM?t=27207", 0), ("Travis, Turn 9", "a8C1vR99ywM?t=27280", 0), ("Dalton, Turn 7", "z8tM-wdWCH4?t=7668", 0), ("Dalton and Faruk, Turns 8–9", "z8tM-wdWCH4?t=7692", 0),
   ("Travis, Bus Stop", "z8tM-wdWCH4?t=7770", 0), ("Travis, Turn 8", "z8tM-wdWCH4?t=7852", 1), ("Dalton and Travis, Turns 8–9", "z8tM-wdWCH4?t=7862", 0), ("Dalton, camera car", "z8tM-wdWCH4?t=11680", 0)]),
 ("Lime Rock", [("Dalton and Travis, Turn 1", "L3ZaQwAnEw0?t=7682", 0), ("Dalton, Turns 1–2", "L3ZaQwAnEw0?t=8000", 0), ("Dalton and Travis, Turn 1", "L3ZaQwAnEw0?t=19943", 0), ("Travis shout-out", "L3ZaQwAnEw0?t=20201", 0),
   ("Travis, Turn 1", "L3ZaQwAnEw0?t=20363", 0), ("Travis, Turn 2", "L3ZaQwAnEw0?t=21004", 0), ("Dalton and Justin &ldquo;JTP&rdquo; Pawlak, Turn 2", "L3ZaQwAnEw0?t=31396", 0), ("Dalton, Turn 5", "L3ZaQwAnEw0?t=31427", 0),
   ("Travis, Turns 1–2", "ww9aPrlUUd0?t=24178", 1), ("Dalton, Turns 1–2", "ww9aPrlUUd0?t=24855", 0), ("Dalton, Turn 3", "ww9aPrlUUd0?t=24872", 0)]),
]
TRI = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l14 8-14 8z"/></svg>'
BCAST_HTML = "".join(
    f'<details><summary><span class="d">{ev}</span><span class="n">{len(clips)} {"clip" if len(clips) == 1 else "clips"}</span></summary><ul class="clips">' +
    "".join(f'<li><a href="{B}{u}"{" class=pick" if pick else ""}>{label}{TRI}</a></li>' for label, u, pick in clips) +
    '</ul></details>' for ev, clips in BROADCAST)
PICKS = [
 ("pink", "Watkins Glen", "Travis sends Turn 8", "The one we keep rewatching.", "z8tM-wdWCH4?t=7852", "clip-travis-turn8.jpg", "Broadcast frame of the My Little Pony car from behind, sideways in a cloud of tire smoke at Watkins Glen"),
 ("teal", "Watkins Glen", "Tandem with T-Pain", "Travis and Dalton share the track with a guest.", "a8C1vR99ywM?t=20601", "clip-tpain-tandem.jpg", "Broadcast frame of the Fox body and the My Little Pony car side by side at Watkins Glen with a wall of smoke behind them"),
 ("blue", "Watkins Glen", "Dalton and Faruk", "Chasing through the smoke at Watkins Glen.", "a8C1vR99ywM?t=6148", "clip-dalton-faruk.jpg", "Broadcast frame of the Fox body from behind, sideways through a corner, following another car into a cloud of tire smoke"),
 ("pink", "Lime Rock", "Travis, Turns 1 and 2", "Linked, on camera, start to finish.", "ww9aPrlUUd0?t=24178", "clip-travis-limerock.jpg", "Broadcast frame of the My Little Pony car coming at the camera sideways through its own smoke at Lime Rock Park"),
 ("purple", "Watkins Glen", "Corey on the skidpad", "The New Edge gets its screen time.", "a8C1vR99ywM?t=26377", "clip-corey-skidpad.jpg", "Broadcast frame of Corey's black and red New Edge Mustang sliding past the barriers on the Watkins Glen skidpad"),
 ("blue", "Lime Rock", "Dalton and JTP", "On track with Formula Drift winner Justin Pawlak.", "L3ZaQwAnEw0?t=31396", "clip-dalton-jtp.jpg", "Aerial broadcast frame at Lime Rock Park: a teal Mustang leads through a long corner with a group of cars, including the Fox body, sliding behind it"),
]
PICKS_HTML = "".join(
    f'<a href="{B}{p[4]}" style="--c:var(--{p[0]})"{" class=img" if len(p) > 5 else ""}>' + (f'<img src="img/{p[5]}" alt="{p[6]}" loading="lazy">' if len(p) > 5 else "") +
    f'<span class="top"><span class="k" style="color:var(--{p[0]})">{p[1]}</span><span class="go"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="#0A0A0C"><path d="M7 4l14 8-14 8z"/></svg></span></span><span><b>{p[2]}</b><small>{p[3]}</small></span></a>'
    for p in PICKS)
BCAST_TOTAL = sum(len(c) for _, c in BROADCAST)

page("media.html", "Media | Jacks & Jokers Garage",
     "Photos, video and broadcast clips from the Jacks & Jokers drift team, shot and edited in-house.", f"""
<section><div class="wrap" style="padding-top:64px">
<p class="k">Media</p>
<h1 class="d h1" style="margin-top:16px">Shot, cut and posted <span class="pink">by us.</span></h1>
<p class="lead" style="margin-top:24px">Every weekend we come home with a few hundred gigabytes and a sunburn. The video is all ours. The photos are ours and the event photographers'.</p>
</div></section>
<section><div class="wrap" style="padding-top:40px">
<a class="feature" href="https://www.youtube.com/@racefuelonly" target="_blank" rel="noopener" style="min-height:520px"><img src="img/foxpan.jpg" alt="Dark blue Fox body Mustang mid-drift with tire smoke">{PLAY}
<div class="cap"><p class="k" style="color:var(--ink)">Race Fuel Recap · Watch on Race Fuel Only</p>
<p class="d" style="font-size:clamp(34px,4vw,56px);margin-top:8px">GRIDLIFE Watkins Glen</p>
<p class="small soft" style="margin-top:8px">Three cars, one very fast carousel and a camera car that worked harder than anyone.</p></div></a>
</div></section>
<section><div class="wrap" style="padding-top:56px">
<div class="row chips" data-filter="media" role="group" aria-label="Filter media">
<button class="chip" type="button" value="all" aria-pressed="true">Everything</button>
<button class="chip" type="button" value="Photo" aria-pressed="false">Photos</button>
<button class="chip" type="button" value="Video" aria-pressed="false">Video</button>
<button class="chip" type="button" value="Broadcast" aria-pressed="false">Broadcast clips</button>
</div>
<div class="row grid" style="margin-top:28px">{TILES}</div>
<p class="small mute" style="margin-top:24px">More goes up after every event.</p>
</div></section>
<section class="sec" id="broadcast" data-kind="Broadcast" style="padding-top:72px"><div class="wrap">
<p class="k blue">GRIDLIFE livestream · 2026</p>
<h2 class="d h2" style="margin-top:14px">From the broadcast.</h2>
<p class="soft" style="max-width:620px;margin-top:20px">The cameras found us {BCAST_TOTAL} times in 2026. Start with these six. Each one opens the official GRIDLIFE stream at the moment we come on screen.</p>
<div class="picks">{PICKS_HTML}</div>
<p class="k" style="margin-top:64px">Every appearance, by event</p>
<div class="evs" style="margin-top:16px">{BCAST_HTML}</div>
</div></section>
<section class="sec" style="padding-top:64px"><div class="wrap"><div class="row" style="gap:20px">
<div class="card" style="--c:var(--blue);flex:1 1 380px"><div class="body" style="padding:32px"><p class="k">Press and promoters</p>
<p class="d h3" style="margin-top:10px">Need photos or logos?</p>
<p class="small soft" style="margin-top:12px">Logos, driver bios, car specs and approved photos are available on request. Use them, tag us and credit the photographer.</p>
<a class="btn sm" style="margin-top:20px" href="partners.html#build">Ask for the press kit</a></div></div>
<div class="card" style="--c:var(--pink);flex:1 1 380px"><div class="body" style="padding:32px"><p class="k">Partners</p>
<p class="d h3" style="margin-top:10px">Want this for your brand?</p>
<p class="small soft" style="margin-top:12px">Our partners get their own library after every event, full resolution and ready to post. It is the same crew you are looking at here.</p>
<a class="btn sm" style="margin-top:20px" href="partners.html">How partnerships work</a></div></div>
</div></div></section>
""")

# ---------------------------------------------------------------- Partners
GOALS = ["Get our name seen", "A track day for clients or staff", "Photos and video we can use",
         "Reach people near one event", "Recruiting", "Family and community", "Show our product working"]
page("partners.html", "Partner with us | Jacks & Jokers Garage",
     "Put your brand on three Mustangs, in the content and in front of the crowd. Partnerships built around what you need.", f"""
<section><div class="wrap row" style="gap:40px 64px;align-items:center;padding-top:56px;padding-bottom:72px">
<div style="flex:1 1 480px"><p class="k">Partner with Jacks &amp; Jokers</p>
<h1 class="d h1" style="margin-top:16px">Your brand, <span class="pink">sideways,</span> in front of a crowd.</h1>
<p class="lead" style="margin-top:26px">We are three drivers and a media crew. We put your name on the cars, in the content and in front of the people at the fence, then we hand you the footage.</p>
<div class="row" style="gap:14px;margin-top:34px"><a class="btn primary" href="#build">Build your partnership</a></div></div>
<img src="img/tandem.jpg" alt="Two team Mustangs drifting door to door in front of a full grandstand" style="flex:1 1 420px;min-width:0;height:440px;object-fit:cover;border-radius:6px">
</div></section>
<section style="border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:36px 0">
<div class="wrap row nums">
<div><b class="d pink">36</b><p class="k" style="margin-top:6px">Times on the GRIDLIFE<br>broadcast in 2026</p></div>
<div><b class="d blue">13</b><p class="k" style="margin-top:6px">Event weekends<br>in 2027</p></div>
<div><b class="d teal">3</b><p class="k" style="margin-top:6px">Cars, each with a<br>passenger seat</p></div>
<div><b class="d purple">0</b><p class="k" style="margin-top:6px">Outside crews. We film<br>and edit it ourselves</p></div>
</div></section>
<section class="sec"><div class="wrap">
<p class="k">How it works</p><h2 class="d h2" style="margin-top:14px;max-width:900px">No menu. We build it around you.</h2>
<p class="soft" style="max-width:620px;margin-top:22px">Tell us what you are trying to get done and we shape the cars, the content and the weekends to fit. Most partnerships start from one of these.</p>
<div class="row cards" style="margin-top:48px">
<article class="card" style="--c:var(--pink)"><div class="body"><p class="k">All season</p><h3 class="d h3" style="margin-top:10px">Season partner</h3>
<p class="small soft" style="margin-top:14px">Your logo on one car or all three for every weekend on the calendar, in every recap we publish, and a library of photos and clips that is yours to use.</p></div></article>
<article class="card" style="--c:var(--blue)"><div class="body"><p class="k">One weekend</p><h3 class="d h3" style="margin-top:10px">Event partner</h3>
<p class="small soft" style="margin-top:14px">Own a single GRIDLIFE or Pro-Am weekend near your customers. Prominent logo placement, callouts in all of that weekend's media, event shirts and a cookout with the drivers for up to 15 guests.</p></div></article>
<article class="card" style="--c:var(--purple)"><div class="body"><p class="k">Product and support</p><h3 class="d h3" style="margin-top:10px">Technical partner</h3>
<p class="small soft" style="margin-top:14px">Tires, safety gear, transport or parts. We run it hard all season, show it working on camera and tell people honestly how it held up.</p></div></article>
</div></div></section>
<section style="padding-top:64px"><div class="wrap"><div class="row" style="background:var(--panel);border-radius:8px;overflow:hidden">
<img src="img/foxerie.jpg" alt="Fox body Mustang drifting in front of a packed grandstand" loading="lazy" style="flex:1 1 420px;min-width:0;min-height:380px;object-fit:cover">
<div style="flex:1 1 420px;padding:48px 40px"><p class="k teal">The part people remember</p>
<h2 class="d" style="font-size:clamp(40px,4.6vw,68px);margin-top:14px">Bring your people to the track.</h2>
<p class="soft" style="margin-top:20px">Your customers, your crew or your best clients spend the day in our paddock. They meet the drivers, eat with us, and ride in the passenger seat while we do what we do. Nobody forgets their first ride-along, and they will remember who took them.</p>
<a class="btn sm" style="margin-top:24px" href="#build">Plan a track day</a></div>
</div></div></section>
<section class="sec" style="padding-top:72px"><div class="wrap row" style="gap:32px 64px;align-items:center">
<div style="flex:1 1 380px"><p class="k">Proof</p><h2 class="d" style="font-size:clamp(40px,4.6vw,68px);margin-top:14px">We already do this for ourselves.</h2>
<p class="soft" style="margin-top:20px">Every video on this site was shot, cut and published by the team. At GRIDLIFE Watkins Glen in 2026 the cars were on the broadcast 20 times in one weekend.</p>
<div class="row" style="gap:8px 28px;margin-top:22px"><a href="media.html#broadcast" style="font-weight:700;padding:12px 0">Watch all 36 broadcast clips</a><a href="media.html" style="font-weight:700;padding:12px 0">See the media library</a></div></div>
<img src="img/tandem-night-2.jpg" alt="The two team cars in tandem under the lights" loading="lazy" style="flex:1 1 420px;min-width:0;height:320px;object-fit:cover;border-radius:6px">
</div></section>
<section class="sec" id="build" style="padding-top:80px"><div class="wrap"><div class="row" style="gap:40px 64px">
<div style="flex:1 1 360px"><p class="k">Start here</p><h2 class="d h2" style="margin-top:14px">Build your partnership.</h2>
<p class="soft" style="margin-top:22px;max-width:440px">Pick what matters to you. A real person on the team reads every one of these and comes back with ideas, not a rate card.</p>
<p class="small mute" style="margin-top:18px">Rather just email? <a href="mailto:partners@jacksandjokersgarage.com" style="font-weight:700;color:var(--ink)">partners@jacksandjokersgarage.com</a></p></div>
<form class="form" style="flex:1 1 440px" name="partnership" method="POST" data-netlify="true" netlify-honeypot="website" data-inquiry>
<input type="hidden" name="form-name" value="partnership"><input type="hidden" name="subject" value="New partnership inquiry from the website (%{{submissionId}})"><input type="hidden" name="goals" value="">
<p hidden><label>Leave this empty <input name="website"></label></p>
<div><p class="k" style="margin-bottom:10px" id="goals-l">What are you after? Pick any.</p>
<div class="row chips" data-goals role="group" aria-labelledby="goals-l">{"".join(f'<button class="chip" style="font-weight:600" type="button" aria-pressed="false">{g}</button>' for g in GOALS)}</div></div>
<div class="row" style="gap:16px"><div style="flex:1 1 200px"><label class="k" for="nm">Your name</label><input class="field" id="nm" name="name" autocomplete="name" required></div>
<div style="flex:1 1 200px"><label class="k" for="co">Company</label><input class="field" id="co" name="company" autocomplete="organization"></div></div>
<div><label class="k" for="em">Email</label><input class="field" id="em" name="email" type="email" autocomplete="email" required></div>
<div><label class="k" for="ms">Anything else we should know</label><textarea class="field" id="ms" name="message" rows="4"></textarea></div>
<button class="btn primary" type="submit" style="align-self:flex-start">Send it</button>
<p data-form-msg role="status" hidden></p>
</form></div></div></section>
""")

# ---------------------------------------------------------------- Driver pages
def driver(slug, color, name, kicker, tagline, hero, hero_alt, facts, story, video, specs, season, quick, gallery, insta, others):
    hero_html = (f'<section class="dhero"><img src="img/{hero}" alt="{hero_alt}">' if hero
                 else '<section class="dhero empty">')
    facts_html = "".join(f'<div><span class="k">{k}</span><b>{v}</b></div>' for k, v in facts)
    story_html = "".join(f'<div><h3 class="d">{q}</h3><p>{a}</p></div>' for q, a in story)
    if video:
        video_html = f'<div class="video"><iframe src="https://www.youtube.com/embed/{video}" title="{name} interview" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>'
    else:
        video_html = f'<div class="video"><div class="ph">{PLAY.replace("position:absolute;", "")}<span>{T("interview video: YouTube link")}</span></div></div>'
    half = (len(specs) + 1) // 2
    spec_tbl = lambda rows: '<table class="spec"><tbody>' + "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows) + '</tbody></table>'
    quick_html = "".join(f'<div><span class="k">{k}</span><b>{v}</b></div>' for k, v in quick)
    gal = "".join(FLIP("grid-column:1/-1;aspect-ratio:3/2;max-height:620px;border-radius:6px") if g == "corey-flip" else f'<img src="img/{g}" alt="{a}" loading="lazy"{" class=wide" if i == 0 else ""}>' for i, (g, a) in enumerate(gallery)) if gallery else f'<div class="ph" style="height:260px;border-radius:6px">{T("photos of " + name + " and the car")}</div>'
    other_html = "".join(f'<a href="{h}" style="--c:var(--{c})"><span class="k" style="color:var(--{c})">{k}</span><span class="d" style="display:block;font-size:34px;font-weight:800;margin-top:6px">{n}</span></a>' for h, c, n, k in others)
    page(f"{slug}.html", f"{name} | Jacks & Jokers Garage", f"{name} drives the {kicker} for the Jacks & Jokers drift team.", f"""
{hero_html}<div class="wrap">
<p class="k" style="color:var(--{color})">{kicker}</p>
<h1 class="d h1 big" style="margin-top:12px">{name}</h1>
<p class="lead" style="margin-top:18px;color:var(--ink)">{tagline}</p>
</div></section>
<section><div class="wrap" style="padding-top:40px"><div class="facts">{facts_html}</div></div></section>
<section class="sec" style="--c:var(--{color})"><div class="wrap">
<p class="k">The driver</p><h2 class="d h2" style="margin-top:14px">In {name}'s words.</h2>
<div class="qa">{story_html}</div>
</div></section>
<section class="sec" style="padding-top:72px"><div class="wrap">
<p class="k">Interview</p><h2 class="d h2" style="margin-top:14px">Hear it from {name}.</h2>
{video_html}
</div></section>
<section class="sec" style="padding-top:72px"><div class="wrap">
<p class="k" style="color:var(--{color})">The car</p><h2 class="d h2" style="margin-top:14px">{kicker}</h2>
<div class="specs">{spec_tbl(specs[:half])}{spec_tbl(specs[half:])}</div>
</div></section>
<section class="sec" style="padding-top:72px"><div class="wrap row" style="gap:40px 64px">
<div style="flex:1 1 340px"><p class="k">2026 season</p><h2 class="d" style="font-size:clamp(36px,4vw,56px);margin-top:14px">Where {name} drove.</h2>
<ul style="margin:22px 0 0;padding:0;list-style:none">{"".join(f'<li style="padding:12px 0;border-bottom:1px solid var(--line);font-weight:600">{e}</li>' for e in season)}</ul></div>
<div style="flex:1 1 420px"><p class="k">Quick-fire</p><div class="facts" style="margin-top:22px">{quick_html}</div></div>
</div></section>
<section class="sec" style="padding-top:72px"><div class="wrap">
<p class="k">Gallery</p><h2 class="d h2" style="margin-top:14px">Proof.</h2>
<div class="gallery">{gal}</div>
</div></section>
<section class="sec" style="padding-top:72px"><div class="wrap">
<div class="row" style="gap:16px;align-items:center;justify-content:space-between"><p class="k">Follow {name}</p>
<a class="btn sm" href="https://instagram.com/{insta.lstrip('@')}">{insta} on Instagram</a></div>
<p class="k" style="margin-top:56px">The rest of the team</p>
<div class="row others">{other_html}</div>
</div></section>
{PARTNER_STRIP}
""")


Q = ["How I got into drifting", "Why this Mustang", "My job on the team", "Best moment in the seat", "What I'm chasing in 2027", "What a partner gets from me"]
QUICK = ["Pre-run ritual", "Song in the pits", "Track-day food", "Most-broken part", "Dream tandem partner", "Driving in three words"]
blank_story = lambda who: [(q, T(f"{who}'s answer")) for q in Q]
blank_quick = [(q, T("answer")) for q in QUICK]
O = {"travis": ("travis.html", "pink", "Travis", "The My Little Pony car"), "dalton": ("dalton.html", "blue", "Dalton", "EcoBoost Fox body"), "corey": ("corey.html", "purple", "Corey", "Widebody New Edge")}
SPEC_KEYS = ["Chassis", "Engine", "Power", "Engine management", "Transmission", "Rear end", "Front suspension", "Rear suspension", "Steering angle", "Wheels", "Tires", "Cage and safety", "Fuel system", "Built by"]
spec = lambda known: [(k, known.get(k, T("from the car questionnaire"))) for k in SPEC_KEYS]

driver("travis", "pink", "Travis", "The My Little Pony car", "Travis Dane Uhl, No. 813. Started Jacks &amp; Jokers in 2009 and has been building things with engines ever since.",
       "mlp-smoke.jpg", "The My Little Pony car drifting past with a wall of tire smoke behind it",
       [("Hometown", "Butler, PA"), ("Day job", "Electrician"), ("Car number", "813"), ("Drifting since", "2022"), ("First event", "ClubLoose at Pitt Race"), ("Licence", "GRIDLIFE competition"),
        ("Favourite track", "Lake Erie Speedway"), ("Favourite corner", "Turn 9, Watkins Glen"), ("Instagram", "@mylittleponycar")],
       [("How I got into drifting", "I started at the skatepark, moved into motocross and eventually found a home in rallycross. Once we had kids I had to slow down, so I signed up for a drift event because it was close and accessible. I haven't stopped since."),
        ("Why this Mustang", "Mustangs were my dad's favorite car, so by default they were mine. This is the first Mustang I ever owned. I bought it at an insurance auction after it had been sitting in a junkyard, fixed it up, and drifted it because it was the car I had for that first event. I'm glad I did."),
        ("How Jacks &amp; Jokers started", "I started Jacks &amp; Jokers way back in 2009. At first it was older trucks and off-road builds, but the real claim to fame was caf&eacute; racers. I've built over 100 motorcycles under the name, and probably as many cars by now."),
        ("My job on the team", "I run operations and production for the team and the shop."),
        ("Best moment in the seat", "Beech Bend, in a three-car train with Hunter Hobbs and Eric Kananowicz. All of us tucked in and throwing smoke, and all three of us tapping the wall on the way out."),
        ("Worst day at the track", "Engine trouble kept me parked at GRIDLIFE Pitt Race during the full-course session. I didn't know it then, but it turned out to be my last chance to drive that track. It taught me that reliability is how you get the most time on track."),
        ("What I'm chasing in 2027", "I can't wait to get back to the GRIDLIFE tracks. I was a rookie last year and every event was my first time there, so this year I get to show up knowing the place and really drive. I'm also excited, and a little nervous, for my first season in the Great Lakes Pro-Am."),
        ("For the kid at the fence", "Motorsport should be two things: fun and accessible. I do this because it's an absolute blast and I'm always smiling. I want everyone who sees me out there to go get a car together and get on track too."),
        ("What a partner gets from me", "I am fiercely loyal. I'm always looking for a chance to tell people about our partners, teach them about the products and work the partner's goals into our program. We spend a lot of time one on one with people we meet, helping them get on track with technical info, product recommendations and sometimes showing up to help with the work."),
        ("Who I want to thank", "My wife, Courtney. She spends her summers supporting me, driving all over the country with our two kids.")],
       None,
       [("Chassis", "2003 Ford Mustang GT"), ("Engine", "Gen 1 5.0 L Coyote, naturally aspirated"), ("Power", "About 410 hp (estimate)"), ("Engine management", "Factory ECU on HP Tuners, tuned by JemSport"),
        ("Exhaust", "BBK long-tube headers and crossover"), ("Cooling", "Mishimoto radiator, Derale fan"), ("Fuel", "93 octane. Radium fuel cell, Walbro 450 lph pumps"),
        ("Transmission", "TR-3650 with a McLeod Street clutch"), ("Rear end", "Ford 8.8, welded, 4.10 gears. Factory axles and driveshaft"), ("Suspension", "Feal 441+ coilovers, front and rear"),
        ("Angle kit and handbrake", "Synergy Race Development"), ("Brakes", "Factory"), ("Wheels", "Enkei PF01, 18x9 all round"), ("Tires", "Falken Azenis 235/45R18 front, Kenda Vezda 255/35R18 rear. About 12 rears a weekend"),
        ("Body and aero", "Battle Aero chassis wing, Synergy Race Development overfenders"), ("Livery", "Pink and purple with Rainbow Dash, by Sean Woitas at Digital Designs and Graphics"),
        ("Cage", "FD-spec with ladder door bars, from Cage Kits"), ("Cockpit", "OMP seats, RaceQuip harnesses, Sparco wheel on an NRG quick release, digital CAN display"),
        ("Weight", "2,900 lb"), ("Passenger seat", "Yes. Ride-alongs welcome"), ("This winter", "Cobra independent rear suspension"), ("Built by", "Travis. All of it"),
        ("Favourite thing", "The wrap, obviously"), ("Would recommend", "Synergy Race Development, Cage Kits, Feal, Radium, PBH Performance, JemSport")],
       ["GRIDLIFE CMP", "GRIDLIFE Gingerman", "GRIDLIFE Watkins Glen", "GRIDLIFE Lime Rock Park", "Carlisle Ford Nationals", "Holley Ford Fest"],
       [("Pre-run ritual", "Quick left-right on the wheel and a double tap of the handbrake"), ("Song in the pits", "&ldquo;Pink Pony Club&rdquo;"), ("Track-day food", "Hot dawgs. All day, every day"),
        ("Most-broken part", "Power steering pump"), ("Dream tandem partner", "Adam Heishman"), ("If not a Mustang", "An 86 chassis"), ("Can't live without in the van", "AC"),
        ("Most likely to hit a cone", "Me"), ("Driving in three words", "Drive hard always"), ("Unlimited parts budget", "Link ECU and a supercharger")],
       [("mlp-side.jpg", "The My Little Pony car side-on at full lock"), ("mlp-pan.jpg", "The car mid-slide on the oval"), ("mlp-paddock.jpg", "The car parked in the paddock, showing the livery"), ("mlp-front.jpg", "The car from the front, pink with a carbon hood"), ("mlp-holley-1.jpg", "Sliding along the wall under the Holley banner"), ("mlp-holley-2.jpg", "At full lock in front of the crowd at Holley Ford Fest"), ("mlp-holley-3.jpg", "The car mid-corner at Holley Ford Fest, showing the full livery"), ("tandem-night-1.jpg", "Chasing the Fox body through smoke at night"), ("team-dusk.jpg", "Both cars at dusk with underglow lit")],
       "@mylittleponycar", [O["dalton"], O["corey"]])

driver("dalton", "blue", "Dalton", "EcoBoost Fox body", "Dalton Stroup, No. 80. Builds his own car, wrenches on everyone else's and runs a turbo four-cylinder where the V8 is supposed to be.",
       "fox-pan.jpg", "Dalton's dark blue Fox body mid-drift with smoke off the rear tires",
       [("Hometown", "Kittanning, PA"), ("Day job", "Electronics engineer"), ("Car number", "80"), ("Drifting since", "2023"), ("First event", "ClubLoose II at Pitt Race"), ("Licence", "GRIDLIFE full-course drift"),
        ("Favourite track", "Watkins Glen"), ("Favourite corner", "Turn 8, Watkins Glen"), ("Instagram", "@stroup_performance"), ("YouTube", "@stroupperformance")],
       [("How I got into drifting", "I built my Fox body to do it all. I wanted a street car that could also road race, drift, drag, whatever I could do with it. That was until Travis convinced me to come to a ClubLoose event at Pitt Race."),
        ("Why this Mustang", "Mustangs run in the family. My grandparents have a '66 coupe, one uncle has a '67 and another has a '71 Mach 1. I chose the Fox because it's my favorite generation of Mustang."),
        ("How I ended up on Jacks &amp; Jokers", "I've been here since the beginning. At one point it was just a few friends who liked drifting at local events. Now we're a team, traveling the country and putting on a show for thousands of spectators."),
        ("My job on the team", "Besides driving, I wrench on the cars. That might be swapping an EcoBoost into my own car or helping Travis pull and reinstall his engine the night before an event. I also run Stroup Performance, which makes bolt-on engine mount kits for EcoBoost swaps in Ford chassis."),
        ("Best moment in the seat", "Linking Turns 8 to 11 at Watkins Glen with my mom in the passenger seat and T-Pain trailing right behind me."),
        ("Worst day at the track", "The first day at Gingerman for GRIDLIFE Midwest Fest. It was my first full-course drift event with GRIDLIFE and I felt like I didn't have the skills the rest of the field had. Over the weekend I learned not to be intimidated by the faster cars in front of or behind me, and to drive my own line at my own pace."),
        ("What I'm chasing in 2027", "I want to be on the podium at the Great Lakes Pro-Am at least once."),
        ("For the kid at the fence", "I want that kid to see what's achievable by doing things yourself, and to go home and try to build something of their own."),
        ("What a partner gets from me", "I don't believe in handouts and I don't support companies I don't personally believe in. If there's a name on the car, I'm fully behind it."),
        ("Who I want to thank", "My parents. They make the effort to come out to any event they can, ride along in the passenger seat and cheer from the fence line. And my girlfriend, Katie. She's at every event, helping load and unload the truck and trailer, getting passengers in and out of the car, and being there no matter what happens on track.")],
       "0lumMKJw0Cg",
       [("Chassis", "1988 Ford Mustang LX coupe"), ("Engine", "2.0 L EcoBoost, turbocharged"), ("Power", "400 whp and 430 lb-ft (dyno, Carlisle 2024)"), ("Engine management", "Factory Focus ST ECU, tuned by JEMSport with Dalton's own tweaks"),
        ("Exhaust", "Custom downpipe into a Stinger Performance cat-back"), ("Cooling", "Mishimoto radiator, intercooler and oil cooler, Spal fans"), ("Fuel", "E85. Radium fuel cell, Walbro pumps"),
        ("Transmission", "Tremec TKX with a McLeod clutch and flywheel"), ("Rear end", "Ford 8.8, 3.55 gears. Factory axles, custom driveshaft from Drive Line Services of Pittsburgh"), ("Suspension", "Feal 441 coilovers front and rear, BMR rear control arms"),
        ("Angle kit", "Synergy Race Development mild kit"), ("Handbrake", "GKTech hydro on custom brackets, Synergy dual-caliper bracket"), ("Brakes", "Factory V8 Fox body"), ("Wheels", "American Racing Vintage Grooves, 18x6 front and 18x10 rear"),
        ("Tires", "Accelera 651 225/40R18 front, Accelera PHI 265/35R18 rear. One to two pairs of rears a day"), ("Body and aero", "Maier Racing 3-inch flares, Carbon Creations GT500-style hood, eBay wing and bumpers"),
        ("Livery", "Dark blue for now. Teal and black is coming, by Sean at Digital Designs and Graphics"), ("Cage", "FD-spec, from Cage Kits"), ("Cockpit", "NRG bucket seats, DND suede wheel on an NRG quick release, Dakota Digital VHX gauges"),
        ("Weight", "About 2,500 lb"), ("Passenger seat", "Yes. Ride-alongs welcome"), ("This winter", "New livery, new turbo and a reworked power steering system"), ("Built by", "Dalton, with help from Travis and Corey"),
        ("Favourite thing", "It's unique. Some people love it, some people hate it"), ("Would recommend", "Synergy Race Development, Cage Kits, Radium, Feal, JEMSport")],
       ["GRIDLIFE Gingerman", "GRIDLIFE Watkins Glen", "GRIDLIFE Lime Rock Park", "Carlisle Ford Nationals", "Holley Ford Fest", "ClubLoose II at Midvale", "MatsErie Spring, Lake Erie Speedway", "Neon Glow, Lake Erie Speedway", "MatsErie Fall, Lake Erie Speedway"],
       [("Pre-run ritual", "Hit the bathroom"), ("Song in the pits", "2010s pop or punk, most likely"), ("Track-day food", "Lake Erie Speedway's Buffalo Chicken Logs"),
        ("Most-broken part", "The passenger door handle. Sounds like a joke. It isn't"), ("Dream tandem partner", "Chelsea DeNofa"), ("If not a Mustang", "An E36"), ("Can't live without in the van", "Battery pack"),
        ("Most likely to hit a cone", "Corey"), ("Driving in three words", "Calculated, precise, consistent"), ("Unlimited parts budget", "A built 2.3 L stroker EcoBoost")],
       [("fox-cone.jpg", "The Fox body sliding past a cone with a second car in the smoke behind"), ("fox-side.jpg", "The Fox body in a panning shot"), ("fox-bank.jpg", "The Fox body on the banking under the lights"), ("fox-grid.jpg", "The Fox body side-on with a camera on the roof"), ("fox-rear.jpg", "The Fox body from behind, mid-slide"), ("fox-dirt.jpg", "The Fox body kicking up dirt off the edge of the track"), ("fox-bw.jpg", "Black and white shot of the Fox body throwing smoke past empty grandstands"), ("tandem-night-3.jpg", "Leading the My Little Pony car at night")],
       "@stroup_performance", [O["travis"], O["corey"]])

driver("corey", "purple", "Corey", "Widebody New Edge", "Corey Grzywacz, No. 32. The newest driver on the team, in the widest car in the paddock. New livery coming for 2027.",
       "corey-real.jpg", "Corey&#39;s black and red New Edge Mustang mid-slide in front of a crowd",
       [("Hometown", "Pittsburgh, PA"), ("Day job", "Panhead and tripod department supervisor at NEP"), ("Car number", "32"), ("Drifting since", "2025"), ("First event", "ClubLoose II at Pitt Race, July 2025"),
        ("Licence", "Does a forklift certification count?"), ("Favourite track", "Doesn't have one yet"), ("Instagram", "@zirgc")],
       [("How I got into drifting", "It started when my friends and I got hooked watching Formula Drift, probably around 2018. The cars were nuts, looked great and sounded sick. Fast forward to Dalton building his Fox body and deciding to go drifting in it. We spent a lot of time researching parts and driving on our sims. Once he got the hang of it in the real car, I finally made it to an event and rode as a passenger. I was sold immediately. I knew I liked drifting, but now I knew I had to do it. It was the most fun I'd ever had in a car. At the end of that year I bought my own Mustang."),
        ("Why this Mustang", "It made the most sense. Dalton has his Fox body and Travis has his New Edge, so the research was already done. All I had to do was buy the known-good parts and install them, and we can share parts at the track. As for this car in particular: it was cheap and looked ridiculous, so it caught my attention. It had a home-built time attack aero kit, bolt-on flares meant for a newer Mustang and a four-valve 4.6 already swapped in. The body was rough and the interior was mostly gutted, which was perfect. I didn't want a car I'd be precious about."),
        ("How I ended up on Jacks &amp; Jokers", "Dalton and Travis had finished their first full season: ClubLoose II, GRIDLIFE, Carlisle Ford Nationals and Holley Ford Fest. I'd only made a few events that year. During the end-of-year wrap-up they asked if I was going to commit to a full season with them. I said yes."),
        ("My job on the team", "Mechanic, apparel design and occasional cameraman."),
        ("Best moment in the seat", "Saturday evening at Holley Ford Fest 2026. I'd been held to solo runs for most of the session after a rough morning, and word got back to me that I was &ldquo;just not there yet&rdquo; to be chased. That annoyed me. Next time out I was staged behind Travis, got waved through to follow, and put down what was probably my best lap of the event. I closed the gap to about a car and a half and held it there for the rest of the lap. After that I was allowed to tandem. I was stoked."),
        ("Worst day at the track", "That same Saturday morning at Ford Fest. Friday's weather had left a big puddle on track and I'm inexperienced in the wet. I figured I'd sort it out in a few laps. I didn't. Whatever I tried, I spun in the wet spot, every lap, while everyone else on grid got through more often than not. It was humbling. It reminded me that I'm still new to this and have a lot to learn."),
        ("What I'm chasing in 2027", "At the end of the season I want to be able to say I did it. I put in the work, showed up to every event on our schedule, turned laps and had fun with my friends. Once I know I can do that, I can refine my program and be better again for 2028."),
        ("For the kid at the fence", "That perseverance gets results. I'm going to spin, make mistakes and maybe look foolish. But that kid will see me out there lap after lap trying to improve, and eventually I will."),
        ("What a partner gets from me", "I'm a hard worker and I'll put everything I can into getting the results that are asked of me. I also just want to help. I like fixing problems, not creating them. I can follow someone else's lead or take the lead myself."),
        ("Who I want to thank", "Dalton and Travis, for getting me started in this sport and for pushing me to be better. Mom and Dad, for supporting me chasing my motorsports dreams. The drifting community, for being a welcoming and friendly group of people. And the local organizations like ClubLoose II that keep the sport approachable. Without them none of us would be where we are now.")],
       None,
       [("Chassis", "1999 Ford Mustang GT"), ("Engine", "4.6 L two-valve V8, naturally aspirated"), ("Power", "About 245 hp and 260 lb-ft (butt dyno)"), ("Engine management", "Factory Ford ECU, stock tune"),
        ("Exhaust", "eBay headers, Borla X-pipe and cat-back"), ("Cooling", "Mishimoto aluminum radiator, Maradyne fan"), ("Fuel", "93 octane, factory fuel system"),
        ("Transmission", "Tremec T45 with a McLeod Super StreetPro clutch"), ("Rear end", "Ford 8.8, welded, 3.27 gears. Factory axles and driveshaft"), ("Suspension", "Feal 441 coilovers front and rear, Maximum Motorsports anti-squat brackets"),
        ("Angle kit", "Synergy Race Development, the original kit"), ("Handbrake", "Synergy dual-caliper setup, Wilwood master cylinder, Brembo pads"), ("Brakes", "Factory"), ("Wheels", "ESR CS5, 19x8.5 front. ESR CS5 18x9.5 or Cosmis CT-006R 18x9 rear"),
        ("Tires", "Atturo AZ850 255/35R19 front, Accelera 265/35R18 rear. Two to four rears a weekend"), ("Body", "Saleen bumpers front and rear, Duraflex CBR500 widebody fenders and skirts"),
        ("Colour", "Red and black. Ford painted the red parts"), ("Cage", "Cage Kits full cage, going in this winter"), ("Passenger seat", "Yes. Ride-alongs welcome"), ("This winter", "Full safety build"), ("Built by", "Corey, mostly"),
        ("Favourite thing", "I don't have to baby it"), ("Would recommend", "Feal, Synergy Race Development")],
       ["GRIDLIFE Watkins Glen", "Carlisle Ford Nationals", "Holley Ford Fest", "ClubLoose II at Midvale"],
       [("Pre-run ritual", "Overthink everything"), ("Song in the pits", "Whatever is stuck in my head"), ("Track-day food", "Smoothies"),
        ("Most-broken part", "Cylinder heads? Only because there are two of them"), ("Dream tandem partner", "James Deane"), ("If not a Mustang", "An S-chassis or a BMW"), ("Can't live without in the van", "Portable air compressor"),
        ("Most likely to hit a cone", "Me"), ("Driving in three words", "Committed, smooth, inconsistent"), ("Biggest trackside repair", "My finger, when the shift knob broke"),
        ("Unlimited parts budget", "A '68 fastback body on an S550 with an RB26. The Tokyo Drift car, but better")],
       [("corey-flip", ""), ("clip-corey-skidpad.jpg", "Broadcast frame of the New Edge on the Watkins Glen skidpad"), ("corey-concept.jpg", "Concept study sheet for the widebody New Edge: three-quarter, side, front and rear views with detail sketches")], "@zirgc", [O["travis"], O["dalton"]])

# ---------------------------------------------------------------- Parts (what we run, with partner codes)
SRD = "https://synergyracedevelopment.com"
CODE = "jacks10"
def srd(path=""):
    """Synergy runs on BigCommerce, which applies a coupon from ?couponcode= on any storefront page."""
    return f"{SRD}/{path}?couponcode={CODE}"
# Monkeyfab runs on Shopify: /discount/CODE holds the code for checkout, then sends the shopper on to ?redirect=
MONKEY = f"https://monkeyfabgarage.com/discount/{CODE.upper()}?redirect=/collections/all"
CARS = {"T": ("pink", "Travis"), "D": ("blue", "Dalton"), "C": ("purple", "Corey")}
# (part, brand, cars, note, partner link or "")
PARTS = [
 ("Steering and handbrake", [
  ("79&ndash;04 Mustang Mild angle kit", "Synergy Race Development", "D", "", srd("79-04-mustang-mild-angle-kit/")),
  ("Angle kit", "Synergy Race Development", "TC", "Corey runs Synergy's original kit, from before the Mild and Wild kits.", srd("foxsn95new-edge-mustang/angle-kits/")),
  ("Dual caliper bracket kit", "Synergy Race Development", "DC", "", srd("7904mustangdcbrackets")),
  ("Handbrake and mount", "Synergy Race Development", "TC", "", srd("foxsn95new-edge-mustang/handbrakes/")),
  ("Hydraulic handbrake", "GKTech", "D", "On custom brackets.", ""),
 ]),
 ("Suspension", [
  ("441 coilovers, front and rear", "Feal Suspension", "TDC", "Travis runs the 441+.", ""),
  ("Rear control arms", "BMR Suspension", "D", "", ""),
  ("Anti-squat brackets", "Maximum Motorsports", "C", "", ""),
 ]),
 ("Safety and cockpit", [
  ("FD-spec roll cage", "Cage Kits", "TDC", "Corey's goes in this winter.", ""),
  ("Seats", "OMP", "T", "", ""),
  ("Harnesses", "RaceQuip", "T", "", ""),
  ("Bucket seats", "NRG", "D", "", ""),
  ("Quick release", "NRG", "TD", "", ""),
  ("Steering wheel", "Sparco", "T", "", ""),
  ("Suede steering wheel", "DND", "D", "", ""),
  ("VHX gauges", "Dakota Digital", "D", "", ""),
 ]),
 ("Fuel", [
  ("Fuel cell", "Radium Engineering", "TD", "", ""),
  ("Fuel pumps", "Walbro", "TD", "", ""),
 ]),
 ("Cooling", [
  ("Aluminum radiator", "Mishimoto", "TDC", "", ""),
  ("Intercooler and oil cooler", "Mishimoto", "D", "", ""),
  ("Fans", "Spal", "D", "", ""),
  ("Fan", "Derale", "T", "", ""),
  ("Fan", "Maradyne", "C", "", ""),
 ]),
 ("Engine, tuning and exhaust", [
  ("Tuning", "JEMSport", "TD", "", ""),
  ("Tuning software", "HP Tuners", "T", "", ""),
  ("Long-tube headers and crossover", "BBK", "T", "", ""),
  ("Cat-back exhaust", "Stinger Performance", "D", "", ""),
  ("X-pipe and cat-back", "Borla", "C", "", ""),
 ]),
 ("Drivetrain", [
  ("Clutch", "McLeod", "TDC", "", ""),
  ("TKX transmission", "Tremec", "D", "", ""),
 ]),
 ("Wheels and tires", [
  ("PF01, 18x9", "Enkei", "T", "", ""),
  ("Vintage Grooves, 18x6 and 18x10", "American Racing", "D", "", ""),
  ("CS5", "ESR", "C", "", ""),
  ("CT-006R, 18x9", "Cosmis", "C", "", ""),
  ("Vezda rear tires", "Kenda", "T", "About 12 a weekend.", ""),
  ("Azenis front tires", "Falken", "T", "", ""),
  ("651 and PHI tires", "Accelera", "DC", "", ""),
  ("AZ850 front tires", "Atturo", "C", "", ""),
 ]),
 ("Body and aero", [
  ("Overfenders", "Synergy Race Development", "T", "", srd()),
  ("Chassis wing", "Battle Aero", "T", "", ""),
  ("3-inch flares", "Maier Racing", "D", "", ""),
  ("GT500-style hood", "Carbon Creations", "D", "", ""),
  ("CBR500 widebody fenders and skirts", "Duraflex", "C", "", ""),
 ]),
]
def car_tags(cars):
    return "".join(f'<span class="who" style="--c:var(--{CARS[c][0]})">{CARS[c][1]}</span>' for c in cars)
def part_row(part, brand, cars, note, link):
    shop = (f'<a class="btn sm primary" href="{link}" target="_blank" rel="noopener sponsored" data-out="synergy" data-part="{part.replace("&ndash;", "-")}">Shop with our code</a>'
            if link else "")
    return (f'<li class="part{" partner" if link else ""}"><div><p class="brand">{brand}</p><p class="name">{part}</p>'
            + (f'<p class="small mute" style="margin-top:6px">{note}</p>' if note else "")
            + f'</div><div class="whos">{car_tags(cars)}</div><div class="go">{shop}</div></li>')
PARTS_HTML = "".join(f'<section><div class="wrap" style="padding-top:64px"><h2 class="d h3">{cat}</h2><ul class="parts">{"".join(part_row(*r) for r in rows)}</ul></div></section>' for cat, rows in PARTS)
PARTS_COUNT = sum(len(r) for _, r in PARTS)

page("parts.html", "What we run | Jacks & Jokers Garage", "Every part on the three Jacks & Jokers drift Mustangs, with team discount codes for our partners.", f"""
<section><div class="wrap" style="padding-top:72px">
<p class="k">Parts</p>
<h1 class="d h1" style="margin-top:16px">What we run, <span class="pink">and why you can trust it.</span></h1>
<p class="lead" style="margin-top:24px">Every part here is on one of our three cars and gets slid, bounced off rumble strips and driven home on a trailer all season. Where a brand is a partner, the button takes you to their store with our code already applied.</p>
<p class="small mute" style="margin-top:16px">Some links use our team code. You get the discount and we may earn from the sale. We only list parts that are actually on the cars.</p>
</div></section>
<section><div class="wrap" style="padding-top:48px">
<p class="k teal">Partner codes</p>
<div class="row" style="margin-top:20px;gap:24px">
<article class="card" style="--c:var(--pink)"><div class="body"><p class="k">Angle kits, handbrakes, brackets</p><h3 class="d h3" style="margin-top:8px">Synergy Race Development</h3>
<p class="small soft" style="margin-top:12px">Steering angle and handbrake parts on all three cars. The link applies the code for you.</p>
<p class="code" style="margin-top:18px"><span>Code</span><b>{CODE.upper()}</b><button class="chip" type="button" data-copy="{CODE.upper()}">Copy</button></p>
<a class="btn sm primary" style="margin-top:18px" href="{srd()}" target="_blank" rel="noopener sponsored" data-out="synergy" data-part="store">Shop Synergy with our code</a></div></article>
<article class="card" style="--c:var(--teal)"><div class="body"><p class="k">Wiring, connectors, fabrication</p><h3 class="d h3" style="margin-top:8px">Monkeyfab Garage</h3>
<p class="small soft" style="margin-top:12px">Connectors, wire and plumbing parts for engine swaps and harness builds. The link carries the code through to checkout. If it is not showing there, type it in.</p>
<p class="code" style="margin-top:18px"><span>Code</span><b>{CODE.upper()}</b><button class="chip" type="button" data-copy="{CODE.upper()}">Copy</button></p>
<a class="btn sm primary" style="margin-top:18px" href="{MONKEY}" target="_blank" rel="noopener sponsored" data-out="monkeyfab" data-part="store">Shop Monkeyfab with our code</a></div></article>
</div></div></section>
{PARTS_HTML}
<section class="sec"><div class="wrap"><div class="row panel" style="align-items:center">
<div style="flex:1 1 420px"><p class="k">For brands</p><h2 class="d h3" style="margin-top:12px">On the cars but not a partner yet?</h2>
<p class="soft" style="margin-top:14px">There are {PARTS_COUNT} parts on this page and most of the brands behind them are not partners yet. If yours is one of them, we are already telling people about it. Let's make it official.</p></div>
<a class="btn sm" href="partners.html">Partner with us</a>
</div></div></section>
""")

# ---------------------------------------------------------------- Driver questionnaire (unlisted)
def slug(t):
    return "".join(ch if ch.isalnum() else "_" for ch in t.lower()).strip("_")[:60]

def fields(prefix, items, long=False):
    out = []
    for label in items:
        n = f"{prefix}_{slug(label)}"
        ctl = f'<textarea class="field" id="{n}" name="{n}" rows="4"></textarea>' if long else f'<input class="field" id="{n}" name="{n}">'
        out.append(f'<div><label class="k" for="{n}" style="letter-spacing:.06em;text-transform:none;font-size:15px;color:var(--ink)">{label}</label>{ctl}</div>')
    return "".join(out)

def block(color, kicker, title, note, inner):
    return f'<fieldset style="border:0;padding:0;margin:0;display:flex;flex-direction:column;gap:20px"><legend style="padding:0 0 14px"><span class="k {color}">{kicker}</span><span class="d" style="display:block;font-size:40px;font-weight:800;margin-top:8px">{title}</span><span class="small mute" style="display:block;margin-top:8px">{note}</span></legend>{inner}</fieldset>'

QF_BASICS = ["Name as you want it shown", "Nickname, if people actually use it", "Hometown", "Day job", "Car number", "Year you started drifting", "First event you ever drove", "Licences held (GRIDLIFE, others)", "Favourite track", "Favourite corner anywhere", "Instagram handle to show", "Other links (YouTube, TikTok)"]
QF_STORY = ["How did you get into drifting?", "Why a Mustang, and why this one?", "How did you end up on Jacks & Jokers?", "What is your job on the team besides driving?", "Best moment behind the wheel so far?", "Worst day at the track, and what did it teach you?", "What are you chasing in 2027?", "What do you want a kid at the fence to take home from watching you?", "What should a company know about working with you?", "Who do you want to thank?"]
QF_2026 = ["Events driven in 2026", "Grassroots events in 2026", "Results, awards or call-outs worth listing", "Proudest clip or photo (link or file name)"]
QF_QUICK = ["Pre-run ritual", "Song playing in the pits", "Track-day food of choice", "Part you have broken the most", "Dream tandem partner", "If it could not be a Mustang", "One thing in the van you cannot live without", "Teammate most likely to hit a cone", "Describe your driving in three words"]
QF_CAR = [
 ("Identity", ["Car name or nickname", "Year, model and trim", "Colour or livery, and who did it", "How long you have owned it, and how you got it", "What it was before it was a drift car", "Who built it, and who did what"]),
 ("Engine and power", ["Engine", "Turbo, supercharger or naturally aspirated", "Power and torque, and whether dyno or estimate", "Engine management and who tunes it", "Fuel type and fuel system", "Cooling (radiator, oil cooler, fans)", "Exhaust"]),
 ("Drivetrain", ["Transmission", "Clutch and flywheel", "Rear end, differential and gear ratio", "Axles and driveshaft"]),
 ("Chassis and suspension", ["Front suspension and coilovers", "Rear suspension", "Steering angle kit", "Brakes", "Handbrake setup", "Weight, if known", "Body, aero and widebody"]),
 ("Wheels and tires", ["Front wheels (brand, size)", "Rear wheels (brand, size)", "Front tire and size", "Rear tire and size", "Rear tires used in a typical weekend"]),
 ("Safety and cockpit", ["Roll cage (who built it, spec)", "Seats and harnesses", "Steering wheel and quick release", "Dash and gauges", "Fire system or extinguisher", "Passenger seat fitted for ride-alongs?"]),
 ("The story of the car", ["Favourite thing about it", "The thing that breaks most", "Biggest repair you have done at the track", "What is changing over winter 2026–27", "What you would do with an unlimited parts budget", "Brands on the car you would happily recommend"]),
]
car_html = "".join(block("blue", "About the car", t, "Brand and model where you know it. &ldquo;Stock&rdquo; and &ldquo;not sure&rdquo; are fine answers.", fields("car", items)) for t, items in QF_CAR)

page("questionnaire.html", "Driver questionnaire | Jacks & Jokers Garage", "Driver and car questionnaire for the Jacks & Jokers team.", f"""
<section><div class="wrap" style="padding-top:56px;max-width:820px">
<p class="k">Team only</p>
<h1 class="d h1" style="margin-top:16px">Tell us <span class="pink">everything.</span></h1>
<p class="lead" style="margin-top:24px">This fills in your driver page on the website. Write it the way you would say it in the pits and it gets tidied up afterwards. Skip anything you do not know or do not want public.</p>
<p class="small mute" style="margin-top:14px">Your answers save on this phone or computer as you type, so you can close the page and come back to it. Nothing goes on the site until Travis has read it.</p>
<form class="form" style="margin-top:48px;gap:64px" name="driver-questionnaire" method="POST" data-netlify="true" netlify-honeypot="website" data-inquiry data-autosave="jj-driver-questionnaire" data-ok="Got it, thank you. You can send it again any time if you want to add or change something.">
<input type="hidden" name="form-name" value="driver-questionnaire"><input type="hidden" name="subject" value="Driver questionnaire (%{{submissionId}})">
<p hidden><label>Leave this empty <input name="website"></label></p>
<div><label class="k" for="who" style="font-size:15px;color:var(--ink);text-transform:none;letter-spacing:.06em">Who is filling this in?</label>
<select class="field" id="who" name="driver" required><option value="">Pick your name</option><option>Travis</option><option>Dalton</option><option>Corey</option></select></div>
{block("pink", "Driver", "The basics", "These become the fact strip at the top of your page.", fields("me", QF_BASICS))}
{block("pink", "Driver", "Your story", "A few sentences each.", fields("story", QF_STORY, long=True))}
{block("pink", "Driver", "2026 results and highlights", "List what you drove and anything worth bragging about.", fields("y26", QF_2026, long=True))}
{block("pink", "Driver", "Quick-fire", "One line each. These are the fun ones.", fields("quick", QF_QUICK))}
{car_html}
<div style="display:flex;flex-direction:column;gap:16px"><button class="btn primary" type="submit" style="align-self:flex-start">Send my answers</button>
<p data-form-msg role="status" hidden></p></div>
</form>
</div></section>
""")

# ---------------------------------------------------------------- media questionnaire (Adam)
AQ_BASICS = ["Name as you want it shown", "Nickname, if people actually use it", "Hometown", "Day job", "Title you want on the site (filmer, media lead, something better)", "Year you started shooting", "First drift event you ever shot", "Favourite track to shoot", "Favourite corner to stand at", "Instagram handle to show", "Other links (YouTube, portfolio)"]
AQ_STORY = ["How did you get into photography and video?", "How did you end up on Jacks & Jokers?", "What does a race weekend look like for you, start to finish?", "What is your job on the team besides the camera?", "The shot you are proudest of, and the story behind it", "Worst day at the track, and what did it teach you?", "What makes drifting hard to shoot, and how do you get around it?", "What do you want someone to feel when they watch one of our videos?", "What are you chasing in 2027?", "What should a company know about the media they would get from this team?", "Who do you want to thank?"]
AQ_GEAR = ["Main camera bodies", "Go-to lenses", "Drone", "Action and in-car cameras", "Gimbal or stabiliser", "Audio", "Editing software", "The one piece of gear you would save from a fire", "Next thing on the gear wish list"]
AQ_2026 = ["Events you shot in 2026", "Rough numbers if you have them (videos posted, photos delivered, hours of footage)", "Your best work of 2026 (links or file names)", "Any of your work shared or reposted by GRIDLIFE, a brand or a bigger account", "How fast you usually turn a weekend around (same day clips, recap within a week, and so on)"]
AQ_QUICK = ["Photo or video, if you had to pick", "Song you edit to", "Track-day food of choice", "Closest call with a car", "Driver who is easiest to shoot", "Driver who ruins the most shots", "Dream car to film", "Golden hour or night session", "Describe your style in three words"]

page("questionnaire-adam.html", "Media questionnaire | Jacks & Jokers Garage", "Media questionnaire for the Jacks & Jokers team.", f"""
<section><div class="wrap" style="padding-top:56px;max-width:820px">
<p class="k">Team only</p>
<h1 class="d h1" style="margin-top:16px">Your turn in front <span class="teal">of the lens.</span></h1>
<p class="lead" style="margin-top:24px">This fills in your part of the Team page on the website. Write it the way you would say it in the pits and it gets tidied up afterwards. Skip anything you do not know or do not want public.</p>
<p class="small mute" style="margin-top:14px">Your answers save on this phone or computer as you type, so you can close the page and come back to it. Nothing goes on the site until Travis has read it.</p>
<form class="form" style="margin-top:48px;gap:64px" name="media-questionnaire" method="POST" data-netlify="true" netlify-honeypot="website" data-inquiry data-autosave="jj-media-questionnaire" data-ok="Got it, thank you. You can send it again any time if you want to add or change something.">
<input type="hidden" name="form-name" value="media-questionnaire"><input type="hidden" name="subject" value="Media questionnaire (%{{submissionId}})">
<p hidden><label>Leave this empty <input name="website"></label></p>
{block("teal", "Behind the camera", "The basics", "These become the fact strip next to your name.", fields("me", AQ_BASICS))}
{block("teal", "Behind the camera", "Your story", "A few sentences each.", fields("story", AQ_STORY, long=True))}
{block("teal", "Behind the camera", "The kit", "Brand and model where you know it. Leave blank what you do not use.", fields("gear", AQ_GEAR))}
{block("teal", "Behind the camera", "2026 work and highlights", "Anything worth bragging about. Rough numbers are fine.", fields("y26", AQ_2026, long=True))}
{block("teal", "Behind the camera", "Quick-fire", "One line each. These are the fun ones.", fields("quick", AQ_QUICK))}
<div style="display:flex;flex-direction:column;gap:16px"><button class="btn primary" type="submit" style="align-self:flex-start">Send my answers</button>
<p data-form-msg role="status" hidden></p></div>
</form>
</div></section>
""")

# ---------------------------------------------------------------- 404
page("404.html", "Off track | Jacks & Jokers Garage", "That page is not here.", """
<section><div class="wrap" style="padding-top:96px;padding-bottom:96px">
<p class="k">404</p><h1 class="d h1" style="margin-top:16px">We spun. <span class="pink">Our fault.</span></h1>
<p class="lead" style="margin-top:24px">That page is not here. It may have gone off at turn one. Nobody is hurt.</p>
<a class="btn primary" style="margin-top:32px" href="index.html">Back to the paddock</a>
</div></section>""")
print("built")
