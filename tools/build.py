"""Builds the static pahub.ai site. Run: python3 tools/build.py  (from the repo root)."""
import json, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://pahub.ai"
EMAIL = "hello@pahub.ai"   # where briefs and applications go
UPDATED = datetime.date.today().isoformat()

NAV = [("/aircraft-leasing-pa/", "Aircraft leasing"), ("/family-office-pa/", "Family offices"), ("/for-pas/", "For PAs")]


def page(path, title, desc, body, brief=None):
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    cfg = f'<script type="application/json" id="brief-config">{json.dumps(brief)}</script>' if brief else ""
    org = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "PAHub.ai",
                      "url": SITE + "/", "logo": SITE + "/assets/icon-512.png", "email": EMAIL,
                      "description": "Specialist PA search for executives, lessors and family offices."})
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PAHub.ai">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/icon-512.png">
<meta name="theme-color" content="#0D3E79">
<meta name="pahub-email" content="{EMAIL}">
<link rel="icon" href="/assets/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=4">
<script type="application/ld+json">{org}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<nav class="top" aria-label="Main"><div class="wrap"><a class="logo" href="/" aria-label="PAHub.ai home"><picture><source srcset="/assets/pahub-mark-192.webp" type="image/webp"><img src="/assets/pahub-mark-96.png" alt="" width="52" height="52"></picture><span class="wm">PAHub<span>.ai</span></span></a>
<ul>{nav}<li><a class="cta" href="/#brief">Start a brief</a></li></ul></div></nav>
<main id="main">
{body}
</main>
<footer class="band"><div class="wrap">
<nav class="links" aria-label="Footer"><span>© 2026 PAHub.ai</span><a href="/about/">About</a><a href="/privacy/">Privacy</a></nav>
<a class="endorse" href="https://nightingales.ai/"><img src="/assets/nightingale-bird-96.png" alt="" width="28" height="42"><span><span class="a">a</span> <span class="n">Nightingale</span></span></a>
</div></footer>
{cfg}
<script src="/assets/site.js?v=2" defer></script>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/404.html" else ROOT / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


def chat(heading, sub):
    return f"""<div class="chat" id="chat" aria-live="polite">
<div><h2 id="brief">{heading}</h2><p class="sub">{sub}</p></div>
<div class="prog" aria-hidden="true"><i></i></div>
<div class="log"></div>
<div class="chips"></div>
<noscript><p>Email us at <a href="mailto:{EMAIL}">{EMAIL}</a> and tell us about the role.</p></noscript>
</div>"""


HOW = """<section class="band"><div class="wrap">
<h2>How it works</h2>
<div class="how">
<div><h3>1. The brief</h3><p>A two-minute conversation, then a 15-minute call to agree what you really need.</p></div>
<div><h3>2. The search</h3><p>We look for people who can do the work and actively want it. AI does the legwork; a person makes every call.</p></div>
<div><h3>3. Your shortlist</h3><p>Up to three people, each with a note on why they fit and what still needs checking.</p></div>
<div><h3>4. Placed and looked after</h3><p>We onboard your PA and stay alongside you until you are comfortable running it yourself.</p></div>
</div></div></section>"""

FEE = """<section class="band green"><div class="wrap split">
<div><h2>One fee, agreed before we start</h2>
<p style="margin-top:12px">Every search is a retained search: part of the fee when we start, the rest when you hire. We quote after the brief call, once we both know what the role really is. No hourly surprises, no ongoing commission on the person you hire.</p>
<p>If a placement doesn't work out in the early months, we search again.</p></div>
<div class="card"><h3>Questions people ask</h3>
<details><summary>Can I browse your PAs?</summary><p>No. The roster is private, so nobody's details are on show. We do the searching and you meet a shortlist.</p></details>
<details><summary>Do you only do permanent hires?</summary><p>Mostly. For a single deal, project or busy season, tell us in the brief and we will say honestly whether we can help.</p></details>
<details><summary>Remote, hybrid or on site?</summary><p>Any of them. We only shortlist people who want the arrangement you offer.</p></details>
<details><summary>Where do you work?</summary><p>Anywhere English is the working language, with Spanish next. We look for PAs who work across several languages and time zones.</p></details>
</div></div></section>"""

# ---------------- Home
home_brief = {"title": "specialist PA", "hello": "Hello. Five quick questions and you will have a written brief to send us.", "q": [
    {"k": "Supports", "q": "Who will the PA support?", "o": ["A founder or CEO", "A family or private office", "A deal or leadership team", "Several executives"]},
    {"k": "Kind of help", "q": "What kind of help do you need?", "o": ["A permanent PA", "Ongoing part-time support", "One project or deal", "Not sure yet"]},
    {"k": "Field", "q": "Which world will they work in?", "o": ["Aviation and leasing", "Family office or private household", "Law or finance", "Something else"]},
    {"k": "Matters most", "q": "What matters most?", "o": ["Absolute discretion", "Calm under pressure", "Languages", "Runs things without me"]},
    {"k": "Arrangement", "q": "How would they work?", "o": ["On site", "Hybrid", "Remote", "Not sure yet"]}]}

page("/", "PAHub.ai | Specialist PAs, found for you and looked after",
     "Senior specialist PAs for executives, aircraft lessors and family offices. A private search, up to three people who want your work, and support until it works.",
     f"""<header class="band hero"><div class="wrap hgrid">
<div>
<p class="eyebrow">Specialist PA search</p>
<h1>The right PA, found for you and looked after</h1>
<p class="lead">PAHub places senior specialist PAs with people whose work is too important for a temp agency or a freelancer marketplace. You tell us what you need. We find up to three people who can do it and want to. Then we stay with you until it works.</p>
<ul class="points">
<li>A private roster. No browsing, no bidding.</li>
<li>You only meet PAs who passed the PAHub Challenge. It is demanding, and anyone who doesn't pass waits six months before they can try again. <a href="/challenge/">How the Challenge works</a></li>
<li>Matched on what they can do and what they want to do.</li>
</ul>
</div>
{chat("Tell us what you need", "Two minutes. We turn your answers into a written brief.")}
</div></header>

<div class="band photo-band"><div class="wrap"><img class="photo" src="/assets/img/home-1000.webp" srcset="/assets/img/home-1000.webp 1000w, /assets/img/home-2000.webp 2000w" sizes="(min-width:1260px) 1180px, 92vw" width="2000" height="712" alt="A smiling professional on the phone outside a glass office" decoding="async"></div></div>

<section class="band"><div class="wrap split">
<div><h2>Replace your secretary, hand-held</h2>
<p style="margin-top:12px">Hiring a new right hand is a risk most busy people put off. So we don't just send CVs. A named lead runs your search from first call to the day you no longer need us, with AI doing the legwork in the background.</p>
<p>Once your PA starts, we set up how you will work together, check in through the first months, and step in early if something isn't right. You hand over only when you are comfortable.</p></div>
<div class="tablewrap"><table class="vs">
<thead><tr><th scope="col"></th><th scope="col">Marketplaces and temp agencies</th><th scope="col">PAHub</th></tr></thead>
<tbody>
<tr><th scope="row">Who you see</th><td>Hundreds of profiles</td><td>Up to three people</td></tr>
<tr><th scope="row">Vetting</th><td>A profile and reviews</td><td>The PAHub Challenge</td></tr>
<tr><th scope="row">Fit</th><td>Who is free</td><td>Who wants your work</td></tr>
<tr><th scope="row">After the hire</th><td>You're on your own</td><td>We stay until it works</td></tr>
</tbody></table></div>
</div></section>

<section class="band blue"><div class="wrap">
<h2>Specialists, not generalists</h2>
<p style="margin-top:12px;max-width:44em">We are starting with a few specialist worlds, and take on a small number of searches at a time.</p>
<div class="cols">
<div class="card has-img"><img class="card-img" src="/assets/img/card-airliner-900.webp" width="900" height="600" alt="An airliner parked beside a hangar" loading="lazy" decoding="async"><h3>Aircraft leasing</h3><p>PAs who already know deal closings, lease transitions and three time zones.</p><a class="more" href="/aircraft-leasing-pa/">Aircraft leasing PAs</a></div>
<div class="card has-img"><img class="card-img" src="/assets/img/card-villa-900.webp" width="900" height="600" alt="A modern white family home with a pool" loading="lazy" decoding="async"><h3>Family offices</h3><p>Discreet, multilingual PAs for principals, families and private offices.</p><a class="more" href="/family-office-pa/">Family office PAs</a></div>
<div class="card has-img"><img class="card-img" src="/assets/img/card-city-900.webp" width="900" height="600" alt="Glass office towers against a blue sky" loading="lazy" decoding="async"><h3>Something else?</h3><p>If your world needs a specialist, tell us in the brief. We will say honestly if we are the right people.</p><a class="more" href="#brief">Start a brief</a></div>
</div></div></section>

<section class="band"><div class="wrap split">
<div><h2>Almost impossible to get in</h2>
<p style="margin-top:12px">Every PA must pass the PAHub Challenge before joining the roster: a live video interview about what they want from work, a specialist skills test, a paid real task done live, a reliability check, references and ID, and a final human decision.</p>
<p>It is deliberately hard. That is the point.</p></div>
<div class="card"><h3>Are you a senior PA?</h3><p>If you are excellent at what you do and know exactly who you want to do it for, take the Challenge.</p><a class="more" href="/for-pas/">Apply as a PA</a></div>
</div></section>
{HOW}
{FEE}""", home_brief)

# ---------------- Aircraft leasing
air_brief = {"title": "aviation finance PA", "hello": "Hello. We place senior PAs with aircraft lessors. Six quick questions and you will have a written brief.", "q": [
    {"k": "Supports", "q": "Who will the PA support?", "o": ["CEO or founder", "A deal or leasing team", "Board and investors", "Several executives"]},
    {"k": "Focus", "q": "Which part of the work matters most?", "o": ["Deal closings", "Lease transitions", "Board and investor work", "Travel and diary"]},
    {"k": "Time zones", "q": "Which time zones do you work across?", "o": ["Europe only", "Europe and Asia", "Europe and the Americas", "All three"]},
    {"k": "Ideal person", "q": "What kind of person would do brilliantly here?", "o": ["Calm under deal pressure", "Detail-obsessed", "A connector who manages people", "Grows into operations"]},
    {"k": "Arrangement", "q": "How do you want them to work?", "o": ["Permanent, in the office", "Permanent, hybrid", "Permanent, remote", "Not sure yet"]},
    {"k": "Salary band", "q": "Roughly what salary band do you have in mind?", "o": ["Under €50k", "€50k to €70k", "€70k to €90k", "Over €90k or not sure"]}]}

page("/aircraft-leasing-pa/", "Aircraft leasing PA | Specialist executive assistants for lessors | PAHub.ai",
     "Senior PAs and executive assistants for aircraft lessors: deal closings, lease transitions, board work and diaries across time zones. A private search with up to three candidates.",
     f"""<header class="band hero"><div class="wrap hgrid">
<div>
<p class="eyebrow">Aviation finance</p>
<h1>Aircraft leasing PAs who already speak lessor</h1>
<p class="lead">Senior PAs who know deal closings, lease transitions and three time zones, and who actually want to work in aviation finance. You meet up to three. Never a list of freelancers.</p>
<ul class="points">
<li>You only meet PAs who passed the PAHub Challenge. It is demanding, and anyone who doesn't pass waits six months before they can try again. <a href="/challenge/">How the Challenge works</a></li>
<li>Matched on what they can do and what they want to do.</li>
<li>We look after your new PA until you are comfortable.</li>
</ul>
</div>
{chat("Tell us about the role", "Two minutes. We turn your answers into a written brief.")}
</div></header>

<div class="band photo-band"><div class="wrap"><img class="photo" src="/assets/img/aircraft-1000.webp" srcset="/assets/img/aircraft-1000.webp 1000w, /assets/img/aircraft-2000.webp 2000w" sizes="(min-width:1260px) 1180px, 92vw" width="2000" height="712" alt="A business jet on the apron under a clear blue sky" decoding="async"></div></div>

<section class="band"><div class="wrap">
<h2>What an aviation finance PA handles for you</h2>
<ul class="tasks">
<li><b>Deal closings</b>Signing schedules, conditions precedent trackers, counsel and lessee calls across time zones.</li>
<li><b>Lease transitions</b>Delivery and redelivery timelines, technical records requests, inspection travel.</li>
<li><b>Board and investor work</b>Board packs, investor meetings, quarterly reporting deadlines.</li>
<li><b>Diary across continents</b>Dublin, Singapore, New York and wherever the next airline meeting is.</li>
<li><b>Travel and conferences</b>Airline visits, industry conferences and investor roadshows, booked and re-booked.</li>
<li><b>Discretion</b>Pricing, counterparties and deal terms kept where they belong.</li>
</ul></div></section>

<section class="band blue"><div class="wrap">
<h2>Why PAHub for lessors</h2>
<div class="cols">
<div><h3>They want your world</h3><p>Our interview finds out what each PA wants from their career. You only meet people who chose aviation finance, not people who will tolerate it.</p></div>
<div><h3>Tested in the work</h3><p>Every candidate is tested on aviation finance tasks and does a paid real task live before they reach the roster.</p></div>
<div><h3>We stay with you</h3><p>We onboard your new PA and look after the first months alongside you, until you are comfortable running it yourself.</p></div>
</div></div></section>
{HOW}
{FEE}""", air_brief)

# ---------------- Family office
fo_brief = {"title": "family office PA", "hello": "Hello. We place senior PAs with principals and family offices. Six quick questions and you will have a written brief.", "q": [
    {"k": "Supports", "q": "Who will the PA support?", "o": ["The principal", "The principal and family", "The family office team", "Several family members"]},
    {"k": "Focus", "q": "Which part of the work matters most?", "o": ["Diary and travel", "Homes and household staff", "Advisers, banks and lawyers", "Events and family life"]},
    {"k": "Languages", "q": "Which languages do they need?", "o": ["English only", "English and Spanish", "English and another language", "Several languages"]},
    {"k": "Where", "q": "Where is the work based?", "o": ["One home or office", "Several countries", "Travelling with the family", "Mostly remote"]},
    {"k": "Ideal person", "q": "What kind of person would do brilliantly here?", "o": ["Utterly discreet", "Unflappable", "Runs things without being asked", "Warm with the whole family"]},
    {"k": "Salary band", "q": "Roughly what salary band do you have in mind?", "o": ["Under €45k", "€45k to €65k", "€65k to €90k", "Over €90k or not sure"]}]}

page("/family-office-pa/", "Family office PA | Private PAs for principals and families | PAHub.ai",
     "Discreet, senior and often multilingual PAs for principals, families and single family offices. A private search, up to three candidates, and support until it works.",
     f"""<header class="band hero"><div class="wrap hgrid">
<div>
<p class="eyebrow">Family offices and private clients</p>
<h1>A private PA who runs your world quietly</h1>
<p class="lead">Senior PAs for principals, families and family offices: diaries across several homes, staff, advisers and travel, handled with complete discretion. Languages are part of the brief. You meet up to three.</p>
<ul class="points">
<li>Nobody's details are ever on show, yours or theirs.</li>
<li>You only meet PAs who passed the PAHub Challenge. It is demanding, and anyone who doesn't pass waits six months before they can try again. <a href="/challenge/">How the Challenge works</a></li>
<li>We look after your new PA until you are comfortable.</li>
</ul>
</div>
{chat("Tell us about the role", "Two minutes. We turn your answers into a written brief.")}
</div></header>

<div class="band photo-band"><div class="wrap"><img class="photo" src="/assets/img/family-1000.webp" srcset="/assets/img/family-1000.webp 1000w, /assets/img/family-2000.webp 2000w" sizes="(min-width:1260px) 1180px, 92vw" width="2000" height="712" alt="A quiet home office lined with books" decoding="async"></div></div>

<section class="band"><div class="wrap">
<h2>What a family office PA handles for you</h2>
<ul class="tasks">
<li><b>Diary and travel</b>Several diaries, several homes, private and commercial travel, all kept in step.</li>
<li><b>Homes and staff</b>Household staff, contractors and properties across countries, coordinated without fuss.</li>
<li><b>Advisers</b>Banks, lawyers, accountants and the family office team, chased and briefed.</li>
<li><b>Family life</b>Schools, events, celebrations and the details nobody else remembers.</li>
<li><b>Languages</b>English first, with Spanish, German, French, Arabic and others where you need them.</li>
<li><b>Discretion</b>Confidentiality agreements as standard. What happens in the family stays there.</li>
</ul></div></section>

<section class="band blue"><div class="wrap">
<h2>Why PAHub for families</h2>
<div class="cols">
<div><h3>Chosen for fit</h3><p>We match on character as much as skill: how they work, who they want to work for, and how they fit a household.</p></div>
<div><h3>Checked properly</h3><p>Live interview, a paid real task, references and ID checked before anyone reaches the roster.</p></div>
<div><h3>Hand-held</h3><p>A named lead stays with you through the first months, so the new arrangement settles in without you managing it.</p></div>
</div></div></section>
{HOW}
{FEE}""", fo_brief)

# ---------------- For PAs
page("/for-pas/", "Apply as a PA | The PAHub Challenge | PAHub.ai",
     "Senior specialist PAs: take the PAHub Challenge. A private roster, work you actually want, and clients who value you. Not everyone will pass.",
     f"""<header class="band hero"><div class="wrap narrow">
<p class="eyebrow">For senior PAs</p>
<h1>Not everyone will pass. That's why it's worth it.</h1>
<p class="lead">PAHub is a private roster of senior specialist PAs. We don't list you on a marketplace or make you bid. We find out what you are brilliant at and who you want to work for, and only put you forward for roles you would choose.</p>
</div></header>

<div class="band photo-band"><div class="wrap narrow"><img class="photo" src="/assets/img/for-pas-1000.webp" srcset="/assets/img/for-pas-1000.webp 1000w, /assets/img/for-pas-2000.webp 2000w" sizes="(min-width:1260px) 1180px, 92vw" width="2000" height="712" alt="A tidy desk with a laptop, notebook and coffee" decoding="async"></div></div>

<section class="band"><div class="wrap narrow">
<h2>The PAHub Challenge</h2>
<p style="margin-top:12px">Every stage is a gate. Fail one and you don't reach the roster. You can try again after six months.</p>
<ol class="gates">
<li><div><b>Live video interview.</b> What you want from work and who for. Live, so it's you we meet.</div></li>
<li><div><b>Specialist skills.</b> Tested in your field: lease paperwork, legal deadlines, household management, whatever your niche is.</div></li>
<li><div><b>A real task, paid.</b> Done in a timed session, then talked through on video.</div></li>
<li><div><b>Reliability.</b> Detail, consistency, instructions followed, response times.</div></li>
<li><div><b>Your video, references and ID.</b> We write a short script from your own interview words, and you record it. References and ID checked.</div></li>
<li><div><b>Certified.</b> A final human decision.</div></li>
</ol></div></section>

<section class="band blue"><div class="wrap narrow">
<h2>Apply</h2>
<p style="margin-top:12px">We open a small number of Challenge places at a time, starting with aviation finance and family offices. Tell us about yourself and we will reply when a place opens.</p>
<form class="apply" id="apply">
<label><span>Your name</span><input name="name" required autocomplete="name"></label>
<label><span>Your email</span><input name="email" type="email" required autocomplete="email"></label>
<label><span>Where you are based</span><input name="location" required autocomplete="address-level2"></label>
<label><span>Your specialism</span><select name="specialism" required><option value="">Choose one</option><option>Aviation finance and leasing</option><option>Family office or private household</option><option>Law or finance</option><option>Something else (say below)</option></select></label>
<label><span>Years as a PA or EA</span><input name="years" required inputmode="numeric"></label>
<label><span>Languages</span><input name="languages" required></label>
<label><span>Why do you do this work?</span><span class="hint">Start here. A few honest sentences, in your own words.</span><textarea name="why" required></textarea></label>
<label><span>The piece of work you're proudest of</span><textarea name="proudest" required></textarea></label>
<label><span>What do you want to do next, and who for?</span><span class="hint">This matters more than your CV.</span><textarea name="wants" required></textarea></label>
<label><span>LinkedIn profile (optional)</span><input name="linkedin" type="url" inputmode="url"></label>
<label class="hp" aria-hidden="true"><span>Leave this empty</span><input name="website" tabindex="-1" autocomplete="off"></label>
<div><button class="btn go" type="submit">Send my application</button></div>
<p class="after" role="status" hidden></p>
</form>
<p style="margin-top:14px;font-size:15px">How we use what you send: <a href="/privacy/">privacy notice</a>.</p>
</div></section>""")

# ---------------- Privacy
page("/privacy/", "Privacy | PAHub.ai", "How PAHub.ai uses the information you send us.",
     f"""<section class="band"><div class="wrap narrow prose">
<h1 style="color:var(--hb)">Privacy</h1>
<p>Last updated 2026-12-10.</p>
<h2>Who we are</h2>
<p>PAHub.ai is run by Stephen O'Connor, based in Spain. He is responsible for your information (the data controller). Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>What we collect</h2>
<p>Only what you choose to send us: the brief or application you send with the forms on this website, and any emails, calls or documents that follow. This website does not use cookies, analytics or tracking. Fonts are loaded from Google Fonts, which sees your IP address when the page loads.</p>
<h2>Why we use it</h2>
<ul><li>Clients: to understand the role, run your search and look after the placement.</li>
<li>PAs: to assess your application, run the PAHub Challenge and put you forward for roles you want. We never share your details with a client without telling you first.</li></ul>
<h2>Our legal basis</h2>
<ul><li>Clients: to take steps you ask for before a contract, and then to carry out our contract with you.</li>
<li>PAs: our legitimate interest in assessing applications, and your consent for videos, reference checks and each time we put you forward to a client. You can withdraw consent at any time.</li>
<li>Records we must keep by law, such as invoices: legal obligation.</li></ul>
<h2>Who we share it with</h2>
<ul><li>A client, only for a role you have agreed to be put forward for. The client must use your information only for that role and delete it if they don't hire you.</li>
<li>Service providers who help us run PAHub: Cloudflare (receives and stores what you send with our forms), Google Workspace (email and documents), GitHub (hosts this website, which stores no personal data), Google Fonts (see above) and Anthropic (the AI tools described below). They act on our instructions.</li>
<li>Some of these providers may process data outside the EU. When they do, it is protected by the EU's approved safeguards, such as the EU-US Data Privacy Framework or standard contractual clauses.</li>
<li>We never sell your information.</li></ul>
<h2 id="ai">How we use AI</h2>
<ul><li>We use AI tools to help with research, drafting and organising searches and applications.</li>
<li>A person makes every decision about who is shortlisted, put forward or certified. No decision about you is made by AI alone.</li>
<li>The brief on this website is a set of fixed questions, not an AI chat. When you press send, your answers are saved and emailed to us.</li>
<li>If we ever use an AI-written message or an AI voice when talking with you, we say so clearly, for example "Steve (AI voice)".</li></ul>
<h2>How long we keep it</h2>
<p>The copy our form saves is deleted after 90 days. The email it sends us is kept for the times below.</p>
<p>Client briefs: for as long as we work together and up to two years after. PA applications: for as long as you are on the roster or under consideration, and up to two years after our last contact. Ask us to delete your information at any time.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct, delete or take a copy of your information, or object to how we use it, by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to your data protection authority. In Spain that is the Agencia Española de Protección de Datos (aepd.es).</p>
</div></section>""")

# ---------------- The Challenge (client-facing explainer)
page("/challenge/", "The PAHub Challenge | How we vet every PA | PAHub.ai",
     "Every PA on the PAHub roster has passed the PAHub Challenge: a live interview, a specialist test, a real task, reliability checks, references and ID, and a final human decision.",
     """<header class="band hero"><div class="wrap narrow">
<p class="eyebrow">How we vet every PA</p>
<h1>The PAHub Challenge</h1>
<p class="lead">Every PA you meet through PAHub has passed it. It is demanding on purpose, so that the people you meet can already do the job you need done.</p>
</div></header>

<section class="band"><div class="wrap narrow">
<h2>What every PA goes through</h2>
<ol class="gates">
<li><div><b>A live video interview.</b> Why they do this work, what they are great at and who they want to work for. Nothing to prepare, and follow-up questions built from their own answers.</div></li>
<li><div><b>A specialist test.</b> Set for the field they want to work in, such as lease closings for aircraft lessors or running several homes for a family office.</div></li>
<li><div><b>A real task, done live.</b> Timed, on a shared screen, explained aloud, with questions from the interviewer.</div></li>
<li><div><b>Reliability.</b> Did they turn up on time, reply when they said they would, and do what they said? We measure it rather than ask.</div></li>
<li><div><b>References and ID.</b> Two references by phone, ID and right to work checked.</div></li>
<li><div><b>A final decision by a person.</b> Never by software.</div></li>
</ol></div></section>

<section class="band blue"><div class="wrap narrow">
<h2>Why it can't be faked</h2>
<p style="margin-top:12px">Everything after the first application is live, on camera and timed, with follow-up questions from a person. The tasks change regularly and are never published. A PA can't hand the Challenge to someone else or to an AI tool.</p>
<h2 style="margin-top:28px">If a PA doesn't pass</h2>
<p style="margin-top:12px">They get a short, honest reason in writing, and they wait six months before they can apply again. That keeps the roster to people who are ready now.</p>
<h2 style="margin-top:28px">Who decides</h2>
<p style="margin-top:12px">A person scores every stage against a written set of standards. AI may help take notes. It never decides who passes. More in our <a href="/privacy/">privacy notice</a>.</p>
</div></section>

<section class="band"><div class="wrap narrow">
<h2>Ready to meet them?</h2>
<p style="margin-top:12px">Tell us what you need and we will find up to three Challenge-certified PAs who can do it and want to.</p>
<p style="margin-top:18px"><a class="btn go" href="/#brief">Start a brief</a></p>
<p style="margin-top:14px">Are you a senior PA? <a href="/for-pas/">Take the Challenge</a>.</p>
</div></section>""")

# ---------------- About
page("/about/", "About | PAHub.ai", "Who runs PAHub.ai, how to reach us, and other ways to help.",
     f"""<section class="band"><div class="wrap narrow"><h1 style="color:var(--hb)">About PAHub.ai</h1><p style="margin:12px 0 18px">Specialist PAs, found and looked after. We search for the person, and we stay in touch once they start.</p><p><a class="btn go" href="/#brief">Start a brief</a></p>
<h2 style="margin-top:32px">Who runs it</h2><p style="margin-top:8px">Stephen O'Connor, Coalte Coworking, Calle del Marqués de Molins 22, Alicante, Spain.</p>
<h2 style="margin-top:28px">Contact us</h2><p style="margin-top:8px"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2 style="margin-top:28px">Are you a PA?</h2><p style="margin-top:8px"><a href="/for-pas/">Apply as a PA</a></p>
<h2 style="margin-top:28px">Not hiring? You can still help</h2><p style="margin-top:8px"><a href="https://nightingales.ai/help/?from=pahub">See the ways to help</a></p></div></section>""")

# ---------------- 404
page("/404.html", "Page not found | PAHub.ai", "Page not found.",
     """<section class="band"><div class="wrap narrow"><h1 style="color:var(--hb)">That page isn't here</h1><p style="margin:12px 0 18px">The address may have changed. Tell us who you need and we will take it from there.</p><p><a class="btn go" href="/#brief">Start a brief</a></p><p style="margin-top:16px"><a href="/for-pas/">I'm a PA looking for work</a></p></div></section>""")

# ---------------- Where to report a security problem (renew the date every year)
(ROOT / ".well-known").mkdir(exist_ok=True)
(ROOT / ".well-known" / "security.txt").write_text(
    f"Contact: mailto:{EMAIL}\nExpires: 2027-12-01T00:00:00.000Z\nPreferred-Languages: en\nCanonical: {SITE}/.well-known/security.txt\n")
(ROOT / ".nojekyll").touch()  # GitHub Pages hides folders that start with a dot without this

# ---------------- robots, sitemap, CNAME
urls = ["/", "/aircraft-leasing-pa/", "/family-office-pa/", "/for-pas/", "/challenge/", "/about/", "/privacy/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                  "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "CNAME").write_text("pahub.ai\n")
(ROOT / ".nojekyll").write_text("")
print("built", len(urls) + 1, "pages")
