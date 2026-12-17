#!/usr/bin/env python3
"""design_home.py (17 Dec 2026): the chosen design of the HOME page (choice of 16-17 Dec, item 1).

Blocks, top to bottom:  A1 first screen (drone video, text on the left on laptops)  ->  A2 date bar + second actions
+ the tiles "What brings you here?" (the page's main navigation, on Sand)  ->  A3 the day by the hours
->  C5 guest book (the existing reviews and ratings)  ->  B2 the family names (merged with the existing "Since 1985"
section)  ->  Why book with us (its own dark band)  ->  What's on  ->  Getting here  ->  Good to know  ->  Questions
->  A look around  ->  Contacts.

Polish pass (17 Dec 2026): the whole page in one visual language, backgrounds alternate, repeats merged:
  - the tiles moved up, right under the date bar;
  - "Why book with us" left the tiles block and became its own band;
  - What's on: the "Dinner at Gatsby's" card and the Saturday bonfire card go (both are stops of the day timeline, which
    now also says "indoors and air-conditioned"); home_edits.py / fix_home_stay.py put them back on each run, this
    script takes them out again;
  - Good to know: the "Food & drink" card goes (every time in it is in the day timeline);
  - A look around: the two photos already shown above (front desk, the hotel from above) go.

Re-runnable: a second run gives a byte-identical file. It edits ONLY public/index.html.
Run order: make_kids.py -> home_edits.py -> launch_links.py -> audit_fixes.py -> fix_*.py -> fix_sitewide.py
           -> design_home.py -> menu_sync.py
  python3 build/design_home.py
Everything this script adds sits between <!--dh:NAME--> ... <!--/dh:NAME--> or in <style id="design_home-css"> /
<script id="design_home-js">; each run takes those out first and puts them back.
home_edits.py rewrites the What's on cards on each run (Day Pass "9 AM - 5 PM"): re-run this script after it.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / 'public' / 'index.html'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CAL = ('<svg class="dh-ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>')
PPL = ('<svg class="dh-ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.2-5.5 6.5-5.5s5.9 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.400M18.500 14.900c1.700.900 2.700 2.600 3 5.100"/></svg>')
TABLE = 'https://reserve.negrilfooteprints.com/table/?utm_source=website&utm_medium=site&utm_campaign=gatsbys&amp;utm_content=day'


def blk(name, html):
    return f'<!--dh:{name}-->{html}<!--/dh:{name}-->'


def put(t, anchor, name, html, before=False, start=0):
    """Insert a marked block right after (or before) the first `anchor` found from `start`."""
    i = t.find(anchor, start)
    if i < 0:
        log.append(f'  !! NOT FOUND: anchor for {name}'); return t
    j = i if before else i + len(anchor)
    log.append(f'  {name}: placed')
    return t[:j] + '\n' + blk(name, html) + t[j:]


def rep(t, old, new, label, required=True):
    if old in t:
        log.append(f'  {label}'); return t.replace(old, new, 1)
    if new in t: return t
    if required: log.append(f'  !! NOT FOUND: {label}')
    return t


# ------------------------------------------------------------------ A2: the date bar
def bar(rate):
    return f'''<section class="dh-bar" aria-label="Check availability"><div class="dh-w">
<form class="dh-dates" id="dh-dates" novalidate>
<label class="dh-f is-empty">{CAL}<span class="dh-fl">Check-in</span><span class="dh-fv"><input type="date" name="dhin" aria-label="Check-in date"><i aria-hidden="true">Add date</i></span></label>
<label class="dh-f is-empty">{CAL}<span class="dh-fl">Check-out</span><span class="dh-fv"><input type="date" name="dhout" aria-label="Check-out date"><i aria-hidden="true">Add date</i></span></label>
<label class="dh-f dh-fg">{PPL}<span class="dh-fl">Guests</span><span class="dh-fv"><select name="dhg" aria-label="Guests"><option value="2-0" selected>2 adults</option><option value="1-0">1 adult</option><option value="2-1">2 adults, 1 child</option><option value="2-2">2 adults, 2 children</option><option value="1-1">1 adult, 1 child</option><option value="1-2">1 adult, 2 children</option></select></span></label>
<button type="submit" class="dh-go" data-umami-event="home-bar-check">Check availability {ARROW}</button>
</form><button type="button" id="dh-sheet" data-dates-open="" hidden tabindex="-1" aria-hidden="true"></button>
<div class="dh-under">
<a class="dh-price" href="/stay/" data-umami-event="home-bar-rooms"><span>Rooms from <b><span class="rate">{rate}</span></b> per night for two · Continental breakfast included · plus 25% taxes and service</span><span class="dh-few" hidden></span></a>
<p class="dh-links"><span>Open to everyone</span><a class="dh-chip" href="/day-pass/" data-umami-event="home-bar-daypass">Day Pass · $30 per adult {ARROW}</a><a class="dh-chip" href="/dining/" data-umami-event="home-bar-dining">Dining {ARROW}</a><a class="dh-chip" href="/spa/" data-umami-event="home-bar-spa">Audrey’s Spa {ARROW}</a></p>
</div>
</div></section>'''


FILM = ('<button type="button" class="dh-film" data-umami-event="hero-film" aria-pressed="false"><i aria-hidden="true"></i><span>Pause the film</span></button>')

# ------------------------------------------------------------------ A3: the day by the hours (real things only)
STOPS = [
    ('7:30 – 11 AM', '/img/d-home-breakfast.webp', 'A breakfast plate and fruit on a table at Blushy’s Bar &amp; Grill', '50% 50%',
     'Breakfast at Blushy’s', 'Continental breakfast is included with every room, at Blushy’s Bar &amp; Grill.',
     'Breakfast menu', '/dining/breakfast/', 'day-breakfast', False),
    ('9 AM – 5 PM', '/img/d-home-pool.webp', 'The infinity pool with the Skywalk above it and the sea behind', '50% 50%',
     'The infinity pool', 'For hotel guests and Day Pass guests, with loungers, towels and a lifeguard on duty.',
     'Day Pass', '/day-pass/', 'day-pool', False),
    ('11 AM – 6 PM', '/img/lunch.webp', 'Lunch and a fruit punch carried across the sand', '50% 60%',
     'Lunch on the sand', 'At Blushy’s Bar &amp; Grill, open to everyone.',
     'Lunch menu', '/dining/lunch/', 'day-lunch', False),
    ('4 – 6 PM', '/img/wk-2.webp', 'A guest with a cocktail by the pool, the beach behind', '50% 40%',
     'Happy hour', 'Two for one on ten marked drinks at Blushy’s Bar &amp; Grill, every day.',
     'Drinks menu', '/dining/drinks/', 'day-happyhour', False),
    ('At sunset', '/img/g10.webp', 'The sun setting into the sea off Seven Mile Beach', '50% 55%',
     'Sunset on the beach', 'From the sand in front of the hotel. Day Pass guests can stay on for it.',
     'What’s on', '#w-h', 'day-sunset', False),
    ('6 – 10 PM', '/img/gatsbys.webp', 'A table set for dinner at Gatsby’s Restaurant', '50% 60%',
     'Dinner at Gatsby’s', 'Jamaican and Caribbean flavours with international dishes, indoors and air-conditioned. Last seating at 9 PM.',
     'Book a table', TABLE, 'day-dinner', True),
    ('Saturday · 7 PM', '/img/on-bonfire.webp', 'A bonfire on Seven Mile Beach at night', '40% 50%',
     'Bonfire on the beach', 'A fire on the sand every Saturday evening, free for hotel guests and visitors.',
     '', None, 'day-bonfire', False),
]


def day():
    li = []
    for when, img, alt, pos, title, text, link, href, ev, ext in STOPS:
        x = ' target="_blank" rel="noopener"' if ext else ''
        inner = (f'<span class="dh-time">{when}</span>'
                 f'<span class="dh-ph"><img src="{img}" alt="{alt}" loading="lazy" decoding="async" style="object-position:{pos}"></span>'
                 f'<div class="dh-tx"><h3>{title}</h3><span class="dh-sp">{text}</span>')
        if href:
            li.append(f'<li><a class="dh-stop" href="{href}"{x} data-umami-event="{ev}">{inner}<span class="dh-sl">{link} {ARROW}</span></div></a></li>')
        else:   # the bonfire has no page of its own and is no longer repeated under What's on
            li.append(f'<li><div class="dh-stop">{inner}</div></div></li>')
    return ('<section class="dh-day" id="day" aria-labelledby="dh-day-h"><div class="dh-w dh-wide">\n'
            '<div class="dh-head"><div><p class="dh-eb">One day at FootePrints</p>'
            '<h2 class="dh-h" id="dh-day-h">From breakfast by the sea <em class="dh-u">to the Saturday bonfire</em></h2></div>'
            '<p class="dh-lead">Calm and easy, with a little more life around the table and at sunset. Every stop is open to hotel guests, and most are open to everyone.</p></div>\n'
            '<ol class="dh-tl">\n' + '\n'.join(li) + '\n</ol>\n</div></section>')


# ------------------------------------------------------------------ C5: guest book (the existing reviews, restyled)
BOOK_PH = ('<figure class="dh-book-ph"><img src="/img/g01.webp" alt="A guest being welcomed with a drink at the front desk of Negril FootePrints Hotel" loading="lazy" decoding="async"></figure>')
BOOK_T = '<p class="dh-h dh-book-t">Small enough <em class="dh-u">to know your name</em></p>'

# ------------------------------------------------------------------ B2: the family names (passport, section 2)
NAMES_T = '<p class="dh-h dh-names-t">A family hotel, <em class="dh-u">with the family’s names on the doors</em></p>'
CORE = ('<figure class="dh-core"><blockquote>“The core of this business is the family.”</blockquote>'
        '<figcaption>Dr. Andre Foote, owner</figcaption></figure>')
TREE = ('<div class="dh-tree">'
        '<div class="dh-p"><div class="dh-mono" aria-hidden="true">B</div><small>The founder</small><h3>Blushy’s Bar &amp; Grill</h3>'
        '<p>Named after Dane “Blushy” Foote, the father and founder, who opened the hotel in 1985 with twelve rooms, together with his wife, Audrey. '
        'An easy-going beach bar for a laid-back, easy-going man.</p>'
        f'<a href="/dining/" data-umami-event="names-blushys">Breakfast and lunch on the sand {ARROW}</a></div>'
        '<div class="dh-p"><div class="dh-mono" aria-hidden="true">A</div><small>The matriarch</small><h3>Audrey’s Spa</h3>'
        '<p>Named after Audrey Foote, his wife: the matriarch and the mainstay of the hotel, who ran it together with her daughter. Serene, like the spa.</p>'
        f'<a href="/spa/" data-umami-event="names-audreys">Massages and treatments {ARROW}</a></div>'
        '<div class="dh-p"><div class="dh-mono" aria-hidden="true">G</div><small>Their daughter</small><h3>Gatsby’s Restaurant</h3>'
        '<p>Named after their daughter, Ingrid Foote, known to family and friends as “Gatsby” — not after the book. She ran the hotel with her mother for many years.</p>'
        f'<a href="/dining/dinner/" data-umami-event="names-gatsbys">Dinner, 6 – 10 PM {ARROW}</a></div>'
        '</div>')

# ------------------------------------------------------------------ polish pass: titles of the sections below
def st(html):
    return f'<p class="dh-h dh-st">{html}</p>'


TITLES = [  # (block name, the h2 it follows, title)
    ('on-t', '<h2 class="label" id="w-h">What’s on</h2>', 'Sunsets, music <em class="dh-u">and days by the sea</em>'),
    ('gh-t', '<h2 class="label" id="g-h">Getting here</h2>', 'An hour and a half <em class="dh-u">from Montego Bay airport</em>'),
    ('gk-t', '<h2 class="label" id="k-h">Good to know</h2>', 'The practical <em class="dh-u">details</em>'),
    ('faq-t', '<h2 class="label" id="f-h">Questions we get asked</h2>', 'Good questions, <em class="dh-u">plain answers</em>'),
    ('ct-t', '<h2 class="label" id="c-h">Contacts</h2>', 'Talk to <em class="dh-u">the hotel directly</em>'),
]
GAL_T = st('The hotel, <em class="dh-u">in pictures</em>')
WHY_O = '<section class="dh-why" aria-label="Why book with us"><div class="dh-w">'
WHY_C = '</div></section>'

CSS = r'''<style id="design_home-css">
/* design_home.py (17 Dec 2026): the chosen design of the home page */
.dh-w{max-width:1080px; margin:0 auto; padding-inline:18px}
.dh-h{margin:0; font-family:var(--display); font-weight:360; font-size:clamp(29px,7.4vw,42px); line-height:1.12; letter-spacing:-.012em; text-wrap:balance; color:inherit}
.dh-u{font-style:italic; font-weight:300; text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:2px; text-underline-offset:.2em}
.dh-eb{margin:0 0 12px; font-size:11.5px; font-weight:600; letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink)}
.hub-hero h1 .dh-u{font-style:normal; font-weight:inherit; text-decoration:none}
.dh-film{display:none}

/* ---------- A2: date bar ---------- */
.dh-bar{position:relative; z-index:3; padding:16px 0 4px}
.dh-dates{display:grid; grid-template-columns:1fr 1fr; background:var(--shell); border:1px solid var(--line); border-radius:18px; box-shadow:0 10px 30px rgba(10,44,50,.10); padding:6px; color:var(--ink)}
.dh-f{position:relative; display:grid; grid-template-columns:auto minmax(0,1fr); column-gap:12px; align-items:center; padding:10px 12px; min-height:60px; cursor:pointer; border-bottom:1px solid var(--line); min-width:0}
.dh-f:first-child{border-right:1px solid var(--line)}
.dh-fg{grid-column:1 / -1}
.dh-ic{grid-row:1 / span 2; width:22px; height:22px; stroke:var(--seafoam-ink); stroke-width:1.6; fill:none; stroke-linecap:round; stroke-linejoin:round}
.dh-fl{font-size:10.5px; font-weight:600; letter-spacing:.18em; text-transform:uppercase; color:var(--ink-soft); line-height:1.3}
.dh-fv{position:relative; display:block; min-width:0}
.dh-f input, .dh-f select{-webkit-appearance:none; appearance:none; display:block; width:100%; min-width:0; max-width:100%; height:26px; margin:0; padding:0; border:0; border-radius:0; background:transparent; font:500 16px/26px var(--body); color:var(--ink); text-align:left; cursor:pointer}
.dh-f input::-webkit-date-and-time-value{text-align:left}
.dh-f input::-webkit-calendar-picker-indicator{position:absolute; inset:0; width:100%; height:100%; margin:0; padding:0; opacity:0; cursor:pointer}
.dh-f input:focus, .dh-f select:focus{outline:none}
.dh-f:focus-within{outline:2px solid var(--seafoam-ink); outline-offset:-2px; border-radius:12px}
.dh-fv i{position:absolute; left:0; top:0; font:500 16px/26px var(--body); font-style:normal; color:var(--ink); pointer-events:none; display:none}
.dh-f.is-empty:not(:focus-within) input{color:transparent}
.dh-f.is-empty:not(:focus-within) .dh-fv i{display:block}
.dh-go{grid-column:1 / -1; display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:52px; margin:6px 0 0; padding:0 26px; border:0; border-radius:999px; background:var(--seafoam); color:var(--ocean-deep); font:600 16px var(--body); white-space:nowrap; cursor:pointer; transition:background-color .2s ease}
.dh-go:hover{background:#6cc7af}
.dh-go:focus-visible{outline:2px solid var(--ocean-deep); outline-offset:2px}
.dh-under{display:none}
@media (min-width:600px){
  .dh-w{padding-inline:28px}
  .dh-dates{grid-template-columns:1fr 1fr 1fr auto; align-items:center; border-radius:22px; padding:10px 10px 10px 6px}
  .dh-f{border-bottom:0; border-right:1px solid var(--line); padding:8px 18px}
  .dh-fg{grid-column:auto; border-right:0}
  .dh-go{grid-column:auto; margin:0 0 0 6px; min-height:56px}
}
@media (min-width:900px){
  .dh-bar{margin-top:-58px; padding:0}
  .dh-dates{border:0; box-shadow:0 18px 50px rgba(10,44,50,.18); padding:12px 12px 12px 8px}
  .dh-f{padding:8px 24px; column-gap:14px}
  .dh-f input, .dh-f select, .dh-fv i{font-size:17.5px}
  .dh-fl{font-size:11px; letter-spacing:.2em}
  .dh-go{min-height:60px; padding:0 30px}
  .dh-under{display:flex; justify-content:space-between; align-items:center; gap:14px 28px; flex-wrap:wrap; margin-top:20px; padding:0 8px; font-size:15px; color:var(--ink-soft)}
  .dh-price{display:grid; gap:2px; align-content:center; min-height:44px; color:inherit}
  .dh-price b{font-weight:600; color:var(--ink)}
  .dh-price:hover > span:first-child{text-decoration:underline; text-underline-offset:3px; text-decoration-color:var(--seafoam)}
  .dh-few{font-size:13.5px; font-weight:600; color:var(--seafoam-ink)}
  .dh-links{display:flex; flex-wrap:wrap; align-items:center; gap:8px 10px; margin:0}
  .dh-links > span{margin-right:4px}
  .dh-chip{display:inline-flex; align-items:center; gap:8px; min-height:44px; padding:0 18px; border:1.3px solid #c9d3d1; border-radius:999px; background:var(--shell); color:var(--ink); font-weight:500; font-size:15px; white-space:nowrap; transition:border-color .2s ease}
  .dh-chip:hover{border-color:var(--seafoam-ink)}
}

/* ---------- A1: first screen on laptops: the film, text on the left ---------- */
@media (min-width:900px){
  .hub-hero{min-height:max(660px,88vh); justify-content:center}
  .hub-hero::after{background:linear-gradient(100deg,rgba(10,44,50,.86) 0%,rgba(10,44,50,.62) 34%,rgba(10,44,50,.10) 64%,rgba(10,44,50,0) 100%),linear-gradient(180deg,rgba(10,44,50,.55) 0,rgba(10,44,50,0) 170px),linear-gradient(0deg,rgba(10,44,50,.45) 0,rgba(10,44,50,0) 190px)}
  .hub-hero .inner{width:100%; max-width:1080px; padding:120px 28px 110px; text-align:left; justify-items:start; gap:0}
  .hub-hero .tag{margin:0; padding:0; border:0; background:none; font-size:12.5px; font-weight:600; letter-spacing:.24em; color:var(--seafoam)}
  .hub-hero h1{margin:20px 0 22px; font-size:clamp(46px,4.3vw,60px); line-height:1.08; max-width:13.5ch; font-weight:360; letter-spacing:-.012em}
  .hub-hero h1 .dh-u{font-style:italic; font-weight:300; text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:2px; text-underline-offset:.16em}
  .hub-hero .inner > h1 + p{font-size:20px; line-height:1.5; max-width:27ch; color:rgba(255,255,255,.92)}
  .hub-hero .rooms-pill, .hub-hero .strip-sub{display:none}
  .hub-hero.has-v .dh-film{position:absolute; z-index:3; right:28px; bottom:86px; display:inline-flex; align-items:center; gap:12px; min-height:44px; padding:0 18px 0 10px; border:0; border-radius:999px; background:rgba(10,44,50,.55); color:#fff; font:500 12.5px var(--body); letter-spacing:.14em; text-transform:uppercase; cursor:pointer; -webkit-backdrop-filter:blur(6px); backdrop-filter:blur(6px)}
  .dh-film:hover{background:rgba(10,44,50,.75)}
  .dh-film:focus-visible{outline:2px solid #fff; outline-offset:2px}
  .dh-film i{width:26px; height:26px; border:1.6px solid #fff; border-radius:50%; display:flex; align-items:center; justify-content:center; gap:4px}
  .dh-film i::before, .dh-film i::after{content:""; width:1.6px; height:9px; background:#fff}
  .dh-film[aria-pressed="true"] i::before{width:0; height:0; background:none; border-left:8px solid #fff; border-top:5px solid transparent; border-bottom:5px solid transparent; margin-left:3px}
  .dh-film[aria-pressed="true"] i::after{display:none}
}

/* ---------- A3: the day by the hours ---------- */
.dh-day{padding:44px 0 46px}
.dh-head{display:grid; gap:14px; margin-bottom:28px}
.dh-lead{margin:0; color:var(--ink-soft); font-size:16px; line-height:1.55; max-width:44ch}
.dh-tl{list-style:none; margin:0; padding:0; display:grid}
.dh-tl li{position:relative; padding:0 0 22px 24px; border-left:1.6px solid #c9d3d1; margin-left:6px}
.dh-tl li:last-child{padding-bottom:0}
.dh-tl li::before{content:""; position:absolute; left:-7.5px; top:2px; width:11px; height:11px; border-radius:50%; background:var(--seafoam); border:2px solid var(--shell); box-shadow:0 0 0 1.6px var(--seafoam-ink)}
.dh-stop{display:grid; grid-template-columns:minmax(0,1fr) 104px; grid-template-areas:"time ph" "tx ph"; grid-template-rows:auto 1fr; column-gap:16px; row-gap:8px; color:var(--ink)}
.dh-time{grid-area:time; font-size:12px; font-weight:600; letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam-ink); white-space:nowrap; line-height:1.3}
.dh-ph{grid-area:ph; display:block; border-radius:16px; overflow:hidden; aspect-ratio:4/5; background:var(--sand); align-self:start}
.dh-ph img{width:100%; height:100%; object-fit:cover; transition:transform .5s ease}
.dh-tx{grid-area:tx; display:block; min-width:0}
.dh-tx h3{margin:0 0 5px; font-family:var(--display); font-weight:400; font-size:21px; line-height:1.15; letter-spacing:-.01em}
.dh-sp{display:block; font-size:14.5px; line-height:1.45; color:var(--ink-soft)}
.dh-sl{display:inline-flex; align-items:center; gap:8px; min-height:32px; margin-top:6px; font-size:14.5px; font-weight:600; color:var(--seafoam-ink)}
.dh-stop:hover .dh-ph img{transform:scale(1.04)}
.dh-stop:hover .dh-sl{text-decoration:underline; text-underline-offset:3px}
.dh-stop:focus-visible{outline:2px solid var(--seafoam-ink); outline-offset:6px; border-radius:10px}
@media (min-width:600px){
  .dh-day{padding:64px 0 68px}
  .dh-tl{grid-template-columns:repeat(4,minmax(0,1fr)); row-gap:44px}
  .dh-tl li{margin:0; padding:30px 18px 0 0; border-left:0; border-top:1.6px solid #c9d3d1}
  .dh-tl li:last-child{padding-bottom:0}
  .dh-tl li::before{left:0; top:-6.5px}
  .dh-stop{display:block}
  .dh-ph{margin-top:14px; border-radius:18px}
  .dh-tx{margin-top:16px}
  .dh-tx h3{font-size:20px}
}
@media (min-width:900px){
  .dh-day{padding:92px 0 96px}
  .dh-head{grid-template-columns:minmax(0,1fr) minmax(0,400px); align-items:end; gap:60px; margin-bottom:50px}
}
@media (min-width:1100px){
  .dh-w.dh-wide{max-width:1296px}
  .dh-wide .dh-head{max-width:1024px; margin-inline:auto}
  .dh-tl{grid-template-columns:repeat(7,minmax(0,1fr))}
  .dh-tl li{padding-right:16px}
  .dh-tl li:last-child{padding-right:0}
  .dh-tl li:nth-child(even) .dh-ph{aspect-ratio:4/5.8}
  .dh-time{font-size:11.5px; letter-spacing:.14em}
  .dh-tx h3{font-size:19.5px}
  .dh-sp{font-size:14px}
}

/* ---------- C5: guest book (the reviews section, restyled and moved up) ---------- */
#reviews.dh-book{margin-top:0; background:var(--sand) url(/img/d-home-waves-sand.webp) center/cover; color:var(--ink)}
#reviews.dh-book > .wrap.block{max-width:1080px; padding:48px 18px 50px; display:grid; grid-template-columns:minmax(0,1fr); gap:0}
#reviews.dh-book .label{color:var(--seafoam-ink); font-size:11.5px; letter-spacing:.22em}
#reviews.dh-book .label::after{opacity:.3}
#reviews.dh-book .dh-book-t{margin:14px 0 22px; color:var(--ink)}
.dh-book-ph{margin:0 0 18px; border-radius:20px; overflow:hidden; aspect-ratio:1/1; background:var(--shell)}
.dh-book-ph img{width:100%; height:100%; object-fit:cover; object-position:50% 18%}
#reviews.dh-book .rev-row{margin-top:0; gap:12px}
#reviews.dh-book .rev-row > .review{background:var(--shell); border-radius:20px; padding:24px 22px 22px; gap:16px}
#reviews.dh-book .rev-row .review.big blockquote{font-family:var(--display); font-style:italic; font-weight:300; font-size:19px; line-height:1.4; color:var(--ink)}
#reviews.dh-book .review blockquote strong{font-weight:300; background:linear-gradient(transparent 68%, rgba(125,211,188,.5) 68%)}
#reviews.dh-book .review .src{color:var(--seafoam-ink)}
#reviews.dh-book .gal-head{margin:0 0 10px}
#reviews.dh-book .swipe-hint, #reviews.dh-book .gal-head .count{color:var(--ink-soft)!important}
#reviews.dh-book .label{order:1} #reviews.dh-book .dh-book-t{order:2} #reviews.dh-book .dh-book-ph{order:3} #reviews.dh-book .gal-head{order:4} #reviews.dh-book .rev-row{order:5} #reviews.dh-book .ratings{order:6} #reviews.dh-book .fx-rev-links{order:7}
#reviews.dh-book .fx-arr{border-color:rgba(22,52,58,.32); color:var(--ink); width:44px; height:44px; background:rgba(253,252,250,.6)}
#reviews.dh-book .fx-arr:hover{background:var(--shell)}
#reviews.dh-book .fx-arr:disabled{background:transparent}
#reviews.dh-book .ratings{margin-top:16px; grid-template-columns:1fr 1fr; gap:10px; background:none; border:0; border-radius:0; overflow:visible; color:var(--ink)}
#reviews.dh-book .rt{background:var(--shell); border:0!important; border-radius:16px; padding:16px 16px 15px; text-align:left; gap:4px; align-content:start}
#reviews.dh-book .rt b{font-size:30px; color:var(--seafoam-ink)}
#reviews.dh-book .rt span{font-size:13px; line-height:1.35; color:var(--ink-soft)}
#reviews.dh-book a.rt:hover span{text-decoration:underline; text-underline-offset:3px}
#reviews.dh-book .fx-rev-links{margin-top:22px}
#reviews.dh-book .fx-rev-links .act{color:var(--seafoam-ink); border-color:rgba(12,74,63,.4); min-height:32px}
@media (min-width:600px){
  #reviews.dh-book > .wrap.block{padding:64px 28px 68px}
  #reviews.dh-book .ratings{grid-template-columns:repeat(4,1fr); gap:12px}
  .dh-book-ph{aspect-ratio:16/9}
  .dh-book-ph img{object-position:50% 30%}
  #reviews.dh-book .rev-row > .review{flex:0 0 100%; padding:32px 34px 28px}
  #reviews.dh-book .rev-row .review.big blockquote{font-size:24px; line-height:1.36}
}
@media (min-width:760px){
  #reviews.dh-book > .wrap.block{padding:clamp(64px,9vw,96px) 28px clamp(68px,9.4vw,100px); grid-template-columns:minmax(0,.62fr) minmax(0,1fr); column-gap:clamp(28px,5vw,64px); align-items:start}
  #reviews.dh-book > .wrap.block > *{grid-column:2}
  #reviews.dh-book > .wrap.block > .dh-book-ph{grid-column:1; grid-row:1 / span 4; align-self:stretch; aspect-ratio:auto; min-height:440px; margin:0; border-radius:24px; position:relative}
  .dh-book-ph img{position:absolute; inset:0; object-position:50% 40%}
  #reviews.dh-book .label{grid-row:1}
  #reviews.dh-book .dh-book-t{grid-row:2; margin:16px 0 30px}
  #reviews.dh-book .rev-row{grid-row:3}
  #reviews.dh-book .gal-head{grid-row:4; display:flex!important; justify-content:flex-end; margin:14px 0 0}
  #reviews.dh-book .gal-head .count{display:inline!important}
  #reviews.dh-book .gal-head .swipe-hint{display:none}
  #reviews.dh-book .fx-arrows{display:inline-flex; margin-left:0}
  #reviews.dh-book > .wrap.block > .ratings{grid-column:1 / -1; grid-row:5; margin-top:40px; gap:16px}
  #reviews.dh-book > .wrap.block > .fx-rev-links{grid-column:1 / -1; grid-row:6}
  #reviews.dh-book .rev-row > .review{border-radius:24px; padding:clamp(28px,3.4vw,38px) clamp(28px,3.6vw,42px) clamp(24px,3vw,32px); gap:20px}
  #reviews.dh-book .rev-row .review.big blockquote{font-size:clamp(22px,2.3vw,27px); line-height:1.34}
  #reviews.dh-book .review figcaption{display:flex; flex-wrap:wrap; align-items:baseline; gap:4px 10px}
  #reviews.dh-book .review figcaption b{font-size:15px}
  #reviews.dh-book .review figcaption span{font-size:14px}
  #reviews.dh-book .rt{padding:20px 22px 18px; border-radius:20px}
  #reviews.dh-book .rt b{font-size:36px}
  #reviews.dh-book .rt span{font-size:14px}
}

/* ---------- B2: the family names, merged with "Since 1985" ---------- */
section.dh-names{margin-top:0; background:var(--shell); color:var(--ink)}
section.dh-names > .wrap.block{max-width:1080px; padding:52px 18px 30px; display:grid; grid-template-columns:minmax(0,1fr); gap:0}
section.dh-names .label{color:var(--seafoam-ink); font-size:11.5px; letter-spacing:.22em}
section.dh-names .label::after{opacity:.3}
section.dh-names .dh-names-t{margin:14px 0 16px; color:var(--ink); font-size:clamp(29px,7.4vw,42px); line-height:1.12}
section.dh-names .story-p{order:1; margin:0; font-size:16.5px; line-height:1.6; color:var(--ink-soft)}
section.dh-names .dh-core{order:2; margin:26px 0 0}
section.dh-names .dh-core blockquote{margin:0; padding:2px 0 2px 18px; border-left:2px solid var(--seafoam); font-family:var(--display); font-style:italic; font-weight:300; font-size:24px; line-height:1.3; color:var(--ink)}
.dh-core figcaption{margin:10px 0 0 20px; font-size:14px; color:var(--ink-soft)}
.dh-tree{order:3; position:relative; display:grid; gap:14px; margin-top:22px}
.dh-p{position:relative; display:flex; flex-direction:column; align-items:center; margin-top:46px; padding:0 22px 22px; background:var(--sand); border-radius:22px; text-align:center}
.dh-mono{width:92px; height:92px; margin:-46px auto 16px; border-radius:50%; background:var(--shell); border:1.4px solid var(--seafoam-ink); display:flex; align-items:center; justify-content:center; font-family:var(--display); font-style:italic; font-weight:300; font-size:44px; line-height:1; color:var(--seafoam-ink)}
.dh-p small{font-size:11.5px; font-weight:600; letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink)}
.dh-p h3{margin:8px 0 10px; font-family:var(--display); font-weight:400; font-size:25px; line-height:1.15; letter-spacing:-.01em; color:var(--ink)}
section.dh-names .dh-p p{margin:0; flex:1; font-size:15.5px; line-height:1.55; color:var(--ink-soft)}
.dh-p a{display:inline-flex; align-items:center; gap:8px; min-height:44px; margin-top:10px; font-size:15px; font-weight:600; color:var(--seafoam-ink)}
.dh-p a:hover{text-decoration:underline; text-underline-offset:3px}
section.dh-names .story-photo{order:4; margin-top:30px; border-radius:20px; overflow:hidden}
@media (min-width:600px){
  section.dh-names > .wrap.block{padding:68px 28px 40px}
}
@media (min-width:720px){
  .dh-tree{grid-template-columns:repeat(3,minmax(0,1fr)); gap:16px}
  .dh-p{padding:0 18px 22px}
}
@media (min-width:900px){
  section.dh-names > .wrap.block{padding:96px 28px 56px; grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:80px; align-items:start}
  section.dh-names .label{grid-column:1; grid-row:1}
  section.dh-names .dh-names-t{grid-column:1; grid-row:2; margin:16px 0 0}
  section.dh-names .dh-core{grid-column:2; grid-row:1 / span 2; align-self:end; margin:0}
  section.dh-names .dh-core blockquote{font-size:30px; padding-left:24px}
  .dh-core figcaption{margin-left:26px; font-size:14.5px}
  section.dh-names .story-p{grid-column:1 / -1; grid-row:3; margin-top:26px; max-width:62ch; font-size:17.5px}
  .dh-tree{grid-column:1 / -1; grid-row:4; gap:22px; margin-top:34px}
  .dh-tree::before{content:""; position:absolute; left:16%; right:16%; top:46px; height:1.4px; background:var(--seafoam-ink); opacity:.35}
  .dh-p{padding:0 28px 26px}
  .dh-p h3{font-size:27px}
  section.dh-names .story-photo{grid-column:1 / -1; grid-row:5; margin-top:56px; border-radius:24px}
}

/* ================= polish pass (17 Dec 2026): the whole page in one language =================
   Sand: date bar + tiles  |  Shell: the day  |  Sand waves: guest book  |  Shell: names  |  Ocean waves: why book
   Sand waves: what's on  |  Shell: getting here  |  Ocean: good to know  |  Sand: questions  |  Ocean: gallery  |  Shell: contacts */
#view-home .band{margin-top:0}
#view-home .label{font-size:11.5px; letter-spacing:.22em; color:var(--seafoam-ink)}
#view-home .label::after{opacity:.3}
#view-home .band.dark .label{color:var(--seafoam)}
#view-home .band.dark .label::after{opacity:.4}
.dh-st{margin:2px 0 12px}
#view-home .band.dark .dh-st{color:#fff}
.dh-day{background:var(--shell)}
/* the old sections sit in the same column as the new blocks, at every width */
#view-home > .wrap, #view-home .band > .wrap, #view-home .wo-band > .wrap{max-width:1080px}
@media (min-width:600px){ #view-home > .wrap, #view-home .band > .wrap, #view-home .wo-band > .wrap{padding-inline:28px} }
@media (min-width:720px) and (max-width:899px){ #view-home .tiles .tile:not(.hm-half) .t{font-size:18px} #view-home .tiles .tile:not(.hm-half) .txt{padding:12px 12px 12px} }

/* ---------- the tiles, right under the date bar, on Sand ---------- */
.dh-bar{background:var(--sand); padding:16px 0 0}
#view-home .menu{padding-block:26px 44px; gap:14px; background:var(--sand); box-shadow:0 0 0 100vmax var(--sand); clip-path:inset(0 -100vmax)}
#view-home .menu .tile:focus-visible{outline:3px solid var(--seafoam-ink); outline-offset:3px}
@media (max-width:719px){
  #view-home .tiles .tile.hm-half{aspect-ratio:16/10}
}
@media (min-width:900px){
  .dh-bar{background:linear-gradient(180deg,transparent 58px,var(--sand) 58px); padding:0}
  #view-home .menu{padding-block:44px 84px; gap:18px}
}

/* ---------- Why book with us: its own band ---------- */
.dh-why{background:var(--ocean-deep) url(/img/d-stay-waves-ocean.webp) center/cover no-repeat; color:#fff; padding:48px 0 52px}
.dh-why .bd{margin:0; padding:0; border-radius:0; background:none; gap:24px}
.dh-why .bd-h{font-family:var(--display); font-weight:360; font-size:clamp(29px,7.4vw,42px); line-height:1.12; letter-spacing:-.012em; color:#fff}
.dh-why .bd-l{grid-template-columns:1fr 1fr; gap:24px 18px}
.dh-why .bd-l li{gap:6px}
.dh-why .bd-l svg{color:var(--seafoam); width:26px; height:26px; margin-bottom:6px}
.dh-why .bd-l b{font-size:16px; color:#fff}
.dh-why .bd-l span{font-size:14.5px; line-height:1.5; color:rgba(255,255,255,.86)}
.dh-why .bd-l a{color:#fff; text-decoration-color:var(--seafoam)}
.dh-why .bd .fx-local{padding-top:20px; border-top:1px solid rgba(255,255,255,.18); font-size:15px; color:rgba(255,255,255,.86)}
.dh-why .bd .fx-local b, .dh-why .bd .fx-local a{color:#fff}
.dh-why .bd .fx-local a{display:inline-block; padding-block:6px}
.dh-why .bd .btn{min-height:52px; padding:0 28px; border-radius:999px}
.dh-why .bd a:focus-visible{outline:2px solid #fff; outline-offset:3px}
@media (min-width:600px){ .dh-why{padding:64px 0 68px} }
@media (min-width:900px){
  .dh-why{padding:88px 0 92px}
  .dh-why .bd{gap:34px}
  .dh-why .bd-l{grid-template-columns:repeat(4,1fr); gap:32px}
}

/* ---------- What's on ---------- */
#view-home .wo-band{background:var(--sand) url(/img/d-home-waves-sand.webp) center/cover; padding-block:48px 52px}
#view-home .wo-band .block{gap:14px}
#view-home .wo-band .on-card{border-radius:20px}
#view-home .wo-band .on-card .on-btn{border-radius:999px}
@media (min-width:600px){ #view-home .wo-band{padding-block:64px 68px} }
@media (min-width:720px){
  #view-home .wo-band .on-row.on-sell{grid-template-columns:repeat(3,minmax(0,1fr)); gap:18px}
  #view-home .wo-band .on-card img{aspect-ratio:4/3}
}
@media (min-width:900px){ #view-home .wo-band{padding-block:88px 92px} #view-home .wo-band .on-row.on-sell{gap:22px} }

/* ---------- Getting here ---------- */
#view-home #faq.gh{margin-top:0; padding-block:48px 52px}
#view-home #faq .route, #view-home #faq .more > *{border-radius:16px}
#view-home #faq.gh > .place{padding:0; border:0; background:var(--sand); border-radius:20px}
#view-home #faq .btn-line{border-radius:999px; min-height:50px}
@media (min-width:600px){ #view-home #faq.gh{padding-block:64px 68px} }
@media (min-width:880px){
  #view-home #faq.gh > .label{grid-row:1}
  #view-home #faq.gh > .dh-st{grid-column:1 / -1; grid-row:2}
  #view-home #faq.gh > .place{grid-row:3 / span 4; border-radius:24px}
}
@media (min-width:900px){ #view-home #faq.gh{padding-block:88px 92px; column-gap:40px} }

/* ---------- Good to know (two cards: the meal times live in the day timeline) ---------- */
#view-home [aria-labelledby="k-h"] > .wrap.block{padding-block:48px 52px}
#view-home [aria-labelledby="k-h"] .gk{border-radius:20px}
@media (min-width:600px){ #view-home [aria-labelledby="k-h"] > .wrap.block{padding-block:64px 68px} }
@media (min-width:900px){
  #view-home [aria-labelledby="k-h"] > .wrap.block{padding-block:88px 92px}
  #view-home [aria-labelledby="k-h"] .gtk{grid-template-columns:repeat(2,minmax(0,1fr)); gap:22px}
  #view-home [aria-labelledby="k-h"] .gk{padding:26px 28px}
}

/* ---------- Questions, on Sand ---------- */
#view-home #questions{padding-block:48px 52px; background:var(--sand); box-shadow:0 0 0 100vmax var(--sand); clip-path:inset(0 -100vmax)}
#view-home #questions .qa, #view-home #questions .bird-door{background:var(--shell); border-radius:16px}
#view-home #questions .qa summary{min-height:56px}
#view-home #questions .qa summary:focus-visible{outline:2px solid var(--seafoam-ink); outline-offset:2px; border-radius:16px}
#view-home #questions .bird-door .btn{border-radius:999px}
@media (min-width:600px){ #view-home #questions{padding-block:64px 68px} }
@media (min-width:900px){ #view-home #questions{padding-block:88px 92px} #view-home #questions .qa summary{padding:18px 22px} #view-home #questions .qa .ans{padding:0 22px 22px} }

/* ---------- A look around ---------- */
#view-home #gallery > .wrap.block{padding-block:48px 52px; gap:14px}
#view-home #gallery .dh-st{margin-bottom:8px}
@media (min-width:600px){ #view-home #gallery > .wrap.block{padding-block:64px 68px} }
@media (min-width:900px){ #view-home #gallery > .wrap.block{padding-block:88px 92px} }

/* ---------- Contacts ---------- */
#view-home #contacts{padding-block:48px 56px}
#view-home #contacts .cc, #view-home #contacts .c-map, #view-home #contacts .ask{border-radius:16px}
#view-home #contacts .ask .btn{border-radius:999px}
@media (min-width:720px) and (max-width:979px){ #view-home #contacts .ct-row:not(.ct-one){grid-template-columns:1fr 1fr} }
@media (min-width:600px){ #view-home #contacts{padding-block:64px 72px} }
@media (min-width:900px){ #view-home #contacts{padding-block:88px 96px} }
</style>
'''

JS = r'''<script id="design_home-js">
/* design_home.py: the date bar opens the booking engine through the site's own "Check dates" form (same link, same tracking) */
(function(){
  var bar = document.getElementById('dh-dates');
  if (bar) {
    var ci = bar.elements.dhin, co = bar.elements.dhout, g = bar.elements.dhg;
    function today(){ return new Date(Date.now() - 5 * 3600e3).toISOString().slice(0, 10); }
    function add(sd, n){ var t = new Date(sd + 'T12:00:00Z'); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); }
    function sync(){
      var t = today(); ci.min = t;
      if (ci.value && (!co.value || co.value <= ci.value)) co.value = add(ci.value, 1);
      co.min = ci.value ? add(ci.value, 1) : add(t, 1);
      ci.closest('.dh-f').classList.toggle('is-empty', !ci.value);
      co.closest('.dh-f').classList.toggle('is-empty', !co.value);
    }
    [ci, co].forEach(function(i){
      i.addEventListener('change', sync); i.addEventListener('input', sync);
      i.closest('.dh-f').addEventListener('click', function(){ if (i.showPicker) { try { i.showPicker(); } catch(x){} } });
    });
    sync();
    bar.addEventListener('submit', function(e){
      e.preventDefault();
      var f = document.getElementById('dates-form'), go = document.getElementById('dates-go'), open = document.getElementById('dh-sheet');
      if (!f || !go || !open) { location.href = '/stay/#rooms'; return; }
      var p = g.value.split('-');
      f.checkin.value = ci.value; f.checkout.value = co.value; f.adults.value = p[0]; f.children.value = p[1];
      f.checkin.dispatchEvent(new Event('change'));
      if (ci.value && co.value && co.value > ci.value) go.click(); else open.click();
    });
  }
  /* "only a few rooms left" from the hero button, repeated under the date bar on laptops */
  var few = document.querySelector('.rooms-pill .few'), mine = document.querySelector('.dh-few');
  if (few && mine && window.MutationObserver) {
    var copy = function(){ mine.textContent = few.textContent; mine.hidden = few.hidden || !few.textContent; };
    new MutationObserver(copy).observe(few, {attributes: true, childList: true, characterData: true, subtree: true}); copy();
  }
  /* pause / play the film */
  var b = document.querySelector('.dh-film'), v = document.querySelector('.hub-hero > video.bg-v');
  if (b && v) b.addEventListener('click', function(){
    var off = b.getAttribute('aria-pressed') !== 'true';
    if (off) v.pause(); else { var p = v.play(); if (p && p.catch) p.catch(function(){}); }
    b.setAttribute('aria-pressed', off ? 'true' : 'false');
    b.querySelector('span').textContent = off ? 'Play the film' : 'Pause the film';
  });
})();
</script>
'''


def cut(t, pattern, label):
    m = re.search(pattern, t, flags=re.S)
    if not m:
        log.append(f'  !! NOT FOUND: {label}'); return t, ''
    return t[:m.start()] + t[m.end():], m.group(0)


def main():
    s = t = PAGE.read_text(encoding='utf-8')

    # 0. take out everything this script added before
    t = re.sub(r'\n?<!--dh:([a-z0-9-]+)-->.*?<!--/dh:\1-->', '', t, flags=re.S)
    t = re.sub(r'<style id="design_home-css">.*?</style>\n', '', t, flags=re.S)
    t = re.sub(r'<script id="design_home-js">.*?</script>\n', '', t, flags=re.S)

    # 1. styles and script
    t = t.replace('</head>', CSS + '</head>', 1)
    t = t.replace('</body>', JS + '</body>', 1)

    # 2. A1: the last part of the title in italics (laptops), the pause button
    t = rep(t, '<h1>Stay the night, spend the day, or come for dinner.</h1>',
            '<h1>Stay the night, spend the day, <em class="dh-u">or come for dinner.</em></h1>', 'hero: title accent')
    h = t.find('<header class="hub-hero">')
    if h < 0:
        log.append('  !! NOT FOUND: hero')
    else:
        t = put(t, '</header>', 'film', FILM, before=True, start=h)
        # 3. A2: the date bar right under the first screen
        m = re.search(r'<span class="rate">(\$\d+)</span>', t[h:])
        rate = m.group(1) if m else ''
        if not m: log.append('  !! NOT FOUND: room rate in the hero')
        t = put(t, '</header>', 'bar', bar(rate), start=h)

    # 4. C5: the reviews become the guest book; B2: "Since 1985" becomes the family names. Both move up.
    t = re.sub(r'<section class="band (?:dark )?trust(?: dh-book)?" id="reviews"', '<section class="band trust dh-book" id="reviews"', t, count=1)
    t = re.sub(r'<section class="band (?:dark )?story(?: dh-names)?" aria-labelledby="s-h">', '<section class="band story dh-names" aria-labelledby="s-h">', t, count=1)
    t, rev = cut(t, r'<section class="band trust dh-book" id="reviews".*?</div></section>\n', 'reviews section')
    t, sto = cut(t, r'<section class="band story dh-names" aria-labelledby="s-h">.*?</div></section>\n', 'Since 1985 section')
    if rev:
        rev = put(rev, '<div class="wrap block">', 'book-ph', BOOK_PH)
        rev = put(rev, '<h2 class="label" id="t-h">What guests say</h2>', 'book-t', BOOK_T)
        m = re.search(r'(<div class="swipe rev-row" data-count>)(.*?)(</div>\n  <div class="fx-rev-links">)', rev, flags=re.S)
        if not m:
            log.append('  !! NOT FOUND: review cards')
        else:
            figs = re.findall(r'<figure class="review big">.*?</figure>', m.group(2), flags=re.S)
            if ''.join(figs) != m.group(2):
                log.append('  !! NOT FOUND: review cards (unexpected markup, order kept)')
            else:
                first = [f for f in figs if 'Lorraine Carrasco' in f]
                if first and figs[0] != first[0]:
                    figs = first + [f for f in figs if f not in first]; log.append('  guest book: the "remembered our names" review first')
                rev = rev[:m.start(2)] + ''.join(figs) + rev[m.end(2):]
    if sto:
        sto = put(sto, '<h2 class="label" id="s-h">Since 1985</h2>', 'names-t', NAMES_T)
        sto = put(sto, '</p>\n</div></section>', 'names', CORE + TREE, before=True)
    # 4b. polish pass: every section below is taken out and the page is put together again in its final order
    t, why = cut(t, r'<div class="bd"><h3 class="bd-h">Why book with us</h3>.*?data-umami-event="bd-rooms">See rooms and rates</a></div>', 'Why book with us')
    t, tiles = cut(t, r'<div class="wrap">\n  <section class="menu" aria-labelledby="m-h">.*?</section>\n+</div>\n?', 'the tiles')
    t, wo = cut(t, r'<div class="wo-band"><div class="wrap">.*?</section>\n</div></div>\n?', 'What’s on')
    t, gh = cut(t, r'<div class="wrap">\n  <section class="block gh" id="faq".*?</section>\n</div>\n?', 'Getting here')
    t, gtk = cut(t, r'<section class="band dark" aria-labelledby="k-h">.*?</div></section>\n?', 'Good to know')
    t, faq = cut(t, r'<div class="wrap">\n  <section class="block" id="questions".*?</section>\n</div>\n?', 'Questions')
    t, gal = cut(t, r'<section class="band dark gallery[^"]*" id="gallery".*?</div></div></section>\n?', 'A look around')
    t, ct = cut(t, r'<div class="wrap">\n  <section class="block" id="contacts".*?</section>\n</div>\n?', 'Contacts')
    n0 = t.find('<nav class="navstrip'); n1 = t.find('</nav>', n0) + len('</nav>') if n0 >= 0 else -1
    f0 = t.find('<footer', max(n1, 0))
    parts = [tiles, rev, sto, why, wo, gh, gtk, faq, gal, ct]
    if n0 < 0 or f0 < 0 or not all(parts) or t[n1:f0].strip():
        log.append('  !! NOT FOUND: the sections between the first screen and the footer (page left as it was)')
        print('design_home.py'); print('\n'.join(log)); return

    def drop(x, pattern, label, count=1):
        y, n = re.subn(pattern, '', x, count=count, flags=re.S)
        log.append(f'  {label}: taken out' if n else f'  ({label}: not on the page)')
        return y
    # repeats: the day timeline already has the dinner and the bonfire; meal times; photos shown above
    wo = drop(wo, r'    <div class="on-card"><img src="/img/dish\.webp"(?:(?!<div class="on-card").)*?data-umami-event="whatson-dinner">Book a table</a></div>\n', 'What’s on: Dinner at Gatsby’s card (in the day timeline)')
    wo = drop(wo, r'<div class="on-card fx-bonfire">.*?<!--/fx-bonfire-->\n  ', 'What’s on: bonfire card (in the day timeline)')
    gtk = drop(gtk, r'    <details class="gk"[^>]*><summary><span><h3>Food &amp; drink</h3>.*?</details>\n', 'Good to know: Food & drink card (times are in the day timeline)')
    gal = drop(gal, r'<figure class="shot-card"><img src="/img/g01\.webp".*?</figure>', 'gallery: front desk photo (in the guest book)')
    gal = drop(gal, r'<figure class="shot-card"><img src="/img/place-wide\.webp".*?</figure>', 'gallery: the hotel from above (in Getting here)')
    # titles
    pieces = {'wo': wo, 'gh': gh, 'gtk': gtk, 'faq': faq, 'ct': ct}
    for (name, h2, title), key in zip(TITLES, ('wo', 'gh', 'gtk', 'faq', 'ct')):
        pieces[key] = put(pieces[key], h2, name, st(title))
    gal = put(gal, '<div class="swipe gal-row"', 'gal-t', GAL_T, before=True)
    # ('\n' first: taking a marked block out also takes the line break before it, which must not be the end of a section)
    why = '\n' + blk('why-o', WHY_O) + why + blk('why-c', WHY_C)
    order = [tiles, '\n' + blk('day', day()), rev, sto, why, pieces['wo'], pieces['gh'], pieces['gtk'], pieces['faq'], gal, pieces['ct']]
    t = t[:n1] + '\n' + ''.join(x.rstrip('\n') + '\n' for x in order) + t[f0:]
    log.append('  order: first screen, date bar, tiles, the day, guest book, family names, why book, what’s on, getting here, good to know, questions, gallery, contacts')

    # 5. Day Pass hours (GM, 16 Dec 2026): from 7 AM until 10 PM. The pool and the spa keep 9 AM - 5 PM.
    t = rep(t, 'Day Pass · beach, infinity pool, loungers · 9 AM – 5 PM</span>', 'Day Pass · beach, infinity pool, loungers · 7 AM – 10 PM</span>', 'Day Pass hours: tile')
    t = rep(t, '<span class="when">Every day · 9 AM – 5 PM</span><span class="what">Day Pass on Seven Mile Beach</span>',
            '<span class="when">Every day · 7 AM – 10 PM</span><span class="what">Day Pass on Seven Mile Beach</span>', 'Day Pass hours: What’s on')
    t = rep(t, '<div><dt>Day Pass</dt><dd>9 AM – 5 PM daily</dd></div>', '<div><dt>Day Pass</dt><dd>7 AM – 10 PM daily</dd></div>', 'Day Pass hours: Good to know')
    t = rep(t, '<span class="gk-key">Day Pass and spa, 9 AM – 5 PM</span>', '<span class="gk-key">Day Pass, spa and pool hours</span>', 'Day Pass hours: Good to know heading')

    if t != s:
        PAGE.write_text(t, encoding='utf-8'); log.append('  index.html written')
    else:
        log.append('  index.html: no change')
    print('design_home.py'); print('\n'.join(log))


if __name__ == '__main__':
    main()
