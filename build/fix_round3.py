#!/usr/bin/env python3
"""Karina's decisions after the second review (18 Dec 2026), round 3: content fixes. Re-runnable: a second run changes nothing.
Runs at the very END of the chain:
  audit_fixes -> fix_home_stay -> fix_dining -> fix_daypass_spa_etc -> fix_events_work_privacy -> fix_sitewide
  -> design_home -> design_stay -> design_dining -> design_daypass -> design_spa -> design_plan_transfer
  -> design_soundscape -> design_celebrations -> design_retreats -> design_work -> menu_sync -> design_menus
  -> design_sitewide -> fix_round2 -> fix_round3
  python3 build/fix_round3.py
Always re-run it after any of the scripts above (they re-create the blocks it patches and put "US$" back).

What it does (public/**/index.html and public/404.html, plus assets/bird.b2d484fe.js patched in place). Numbers = the decisions file.
  3. All-Inclusive Plan: "$165 per adult and $100 per child (4–12), per night, are final prices: no tax or service is added."
     (Stay block, plan window, room request, All-Inclusive page, FAQ, Doctor Bird). The plan as an upsell: a line above
     the rooms and in each room card on Stay, a line under the tiles on the home page.
  5. Room occupancy (hotel rate sheet, "Max Occupants"): king/queen rooms 2 adults + 1 child, two-double rooms 2 adults + 2 children.
     Room card chips, the FAQ "Which rooms fit a family of four?", Doctor Bird.
 10. Privacy policy: what Doctor Bird counts.
 11. Stay first screen: the caption "Oceanfront Room, king bed" on the room photo.
 15. Menus (breakfast, lunch, drinks, kids): the bottom button says "Book a table for dinner at Gatsby's".
 16. Celebrations: the cheapest wedding package is the featured one (ascending prices); "How it works" in four steps.
 19. "$" instead of "US$" in every visible text (kept: the exchange rate "J$160 = US$1"; the footer line "US dollars (USD)").
 20. Day Pass: final prices. All-Inclusive Plan: everything on the restaurants' menus except what is listed as not included.
 21. Dining: a photo on the first screen, under the title and the buttons.
 23. Retreats: "32 rooms: up to 64 guests at two per room"; events outside for up to 120 guests.
 25. Soundscape: food and drinks are not included in the Access Pass or the package.
"""
import json, pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
BIRD = PUB / 'assets' / 'bird.b2d484fe.js'
SID = 'fix_round3'
MENUS4 = {'dining/breakfast', 'dining/lunch', 'dining/drinks', 'dining/kids'}
log = []

FINAL = '$165 per adult and $100 per child (4–12), per night, are final prices: no tax or service is added.'
AI_LINE = 'all meals and drinks, $165 per adult per night'
MENU_ALL = 'Everything on our restaurants’ menus is included, except what is listed as not included.'
CAP64 = '32 rooms: up to 64 guests at two per room'
FAMILY_Q = 'Which rooms fit a family of four?'
FAMILY_A = ('Rooms with <strong>two double beds</strong>: the Hotel Suite Double, Ocean View Double and Pool Walk-out Double take '
            '<strong>two adults and two children</strong>. Children 12 and under stay free.')
SS_FOOD = 'Food and drinks are not included: you order and pay as you go.'
SS_FOOD_Q = 'Are food and drinks included?'
SS_FOOD_A = ('<strong>No.</strong> Food and drinks are not included in the Access Pass or the Stay + Access Package: you order and pay as you go. '
             'The package includes continental breakfast with your room.')
DP_FINAL = 'Final prices: no tax or service is added.'
PM = '<span aria-hidden="true" class="pm"></span>'


def note(s): log.append(s)


def rep(t, old, new, name, required=True):
    """Plain replacement; the new text must not contain the old one (so a second run finds nothing)."""
    assert old not in new, f'{name}: the new text contains the old one'
    if old in t:
        note(f'    {name}: {t.count(old)}')
        return t.replace(old, new)
    if required and new not in t:
        note(f'    !! NOT FOUND: {name}')
    return t


def wrap(key, block): return f'<!--r3:{key}-->{block}<!--/r3:{key}-->'


def ins(t, key, block, anchor, before=True, name=None, start=0, every=False):
    """Insert <!--r3:key-->block<!--/r3:key--> before/after the first anchor found from `start` (or after every anchor)."""
    i = t.find(anchor, start)
    if i < 0:
        note(f'    !! NOT FOUND: {name or key}'); return t
    if every:
        n = t.count(anchor)
        note(f'    {name or key}: {n}')
        return t.replace(anchor, (wrap(key, block) + anchor) if before else (anchor + wrap(key, block)))
    if not before: i += len(anchor)
    note(f'    {name or key}')
    return t[:i] + wrap(key, block) + t[i:]


def strip_own(t):
    t = re.sub(r'<style id="%s-css">.*?</style>\n?' % SID, '', t, flags=re.S)
    t = re.sub(r'<script id="%s-js">.*?</script>\n?' % SID, '', t, flags=re.S)
    t = re.sub(r'<!--r3:([a-z0-9-]+)-->.*?<!--/r3:\1-->', '', t, flags=re.S)
    return t


def put(t, block, before):
    i = t.rfind(before)
    if i < 0: note(f'    !! NOT FOUND: {before}'); return t
    return t[:i] + block + t[i:]


def qa(event, q, a, links=''):
    return (f'<details class="qa" data-umami-event="{event}"><summary><span>{q}</span>{PM}</summary>'
            f'<div class="ans"><p>{a}</p>{links}</div></details>')


# ---------------------------------------------------------------- CSS
LINK = ('color:var(--seafoam-ink,#0C4A3F); font-weight:600; text-decoration:underline; text-underline-offset:3px; '
        'text-decoration-color:var(--seafoam,#7DD3BC)')

CSS_ALL = r'''
/* fix_round3.py (18 Dec 2026) — the All-Inclusive Plan window: final prices, what the plan covers */
.ai-sheet .r3-final{margin:12px 0 0; font-size:14.5px; line-height:1.5; font-weight:600; color:var(--ink,#16343A)}
.ai-sheet .r3-inc{margin:0 0 8px; font-size:15px; line-height:1.5; color:var(--ink-soft,#4A5F63)}
'''

CSS_HOME = r'''
/* 3. home: the All-Inclusive Plan, one calm line under the tiles */
.menu .r3-plan{margin:8px auto 0; max-width:760px; font-size:15.5px; line-height:1.55; color:var(--ink-soft,#4A5F63); text-align:center; text-wrap:pretty}
.menu .r3-plan b{font-weight:600; color:var(--ink,#16343A)}
.menu .r3-plan a{display:inline-block; padding:6px 0; margin:-6px 0; ''' + LINK + r'''}
.menu .r3-plan a:focus-visible{outline:2px solid var(--ocean-deep,#0A2C32); outline-offset:2px; border-radius:4px}
@media (min-width:900px){ .menu .r3-plan{margin-top:14px; font-size:16.5px} }
'''

CSS_STAY = r'''
/* 11. Stay first screen: which room the photo shows */
#view-stay > .sec-hero .ds-col .ds-a .r3-cap{position:absolute; right:12px; bottom:12px; z-index:1; padding:6px 12px; border-radius:999px; background:rgba(10,44,50,.72);
  color:#fff; font:600 12.5px/1.3 var(--body,Figtree,sans-serif); letter-spacing:.01em; -webkit-backdrop-filter:blur(4px); backdrop-filter:blur(4px)}
@media (min-width:900px){ #view-stay > .sec-hero .ds-col .ds-a .r3-cap{right:16px; bottom:16px; font-size:13px} }
/* 3. Stay: the All-Inclusive Plan above the rooms and in each room card */
#rooms .r3-plan{grid-column:1 / -1; margin:18px 0 18px; padding:14px 18px; border-radius:16px; background:var(--sand,#EFEBE3); font-size:15px; line-height:1.55; color:var(--ink-soft,#4A5F63); text-wrap:pretty}
#rooms .r3-plan b{font-weight:600; color:var(--ink,#16343A)}
#rooms .r3-plan a{display:inline-block; padding:6px 0; margin:-6px 0; ''' + LINK + r'''}
#rooms .r3-ai{display:block; margin:10px 0 0; padding:4px 0; font-size:13px; line-height:1.45; color:var(--seafoam-ink,#0C4A3F); font-weight:600; text-decoration:underline; text-underline-offset:3px; text-decoration-color:var(--seafoam,#7DD3BC)}
#rooms .r3-ai:hover{text-decoration-color:currentColor}
#rooms .r3-plan a:focus-visible, #rooms .r3-ai:focus-visible{outline:2px solid var(--ocean-deep,#0A2C32); outline-offset:2px; border-radius:4px}
@media (min-width:900px){ #rooms .r3-plan{margin:22px 0 24px; padding:16px 22px; font-size:16px} }
'''

CSS_DINING = r'''
/* 21. Dining first screen: a photo under the title and the buttons */
#view-dining > .sec-hero .r3-dph{margin:16px 0 0; width:100%; justify-self:stretch; border-radius:20px; overflow:hidden; background:#DDD8CE; aspect-ratio:3 / 2}
#view-dining > .sec-hero .r3-dph img{display:block; width:100%; height:100%; max-height:none; object-fit:cover; object-position:50% 58%}
@media (min-width:760px){
  #view-dining > .sec-hero .r3-dph{margin-top:26px; border-radius:26px; aspect-ratio:16 / 7; box-shadow:0 24px 60px rgba(10,44,50,.12)}
  #view-dining > .sec-hero .cap .wrap{padding-bottom:36px}
}
'''

CSS_DAYPASS = r'''
/* 20. Day Pass: final prices */
.ddp-t-stub .r3-final{margin:10px 0 0; font-size:13.5px; line-height:1.45; color:var(--ink-soft,#4A5F63)}
'''

CSS_CEL = r'''
/* 16. weddings: how it works (the same facts as the note under the button, which steps aside here) */
#ev-wed .dce-know .r3-how .stepper{text-align:left}
#ev-wed .dce-know .r3-how .stepper li{color:var(--ink,#16343A); font-size:16px; line-height:1.5}
@media (min-width:760px){ #ev-wed .dce-know .r3-how .stepper{gap:20px} #ev-wed .dce-know .r3-how .stepper li{padding:22px 24px; border-radius:20px; background:var(--sand,#EFEBE3)} }
#ev-wed .dce-know .fxd-note{display:none}
'''

CSS_SS = r'''
/* 25. Soundscape: food and drinks are not included */
.ssd-pn.r3-food{font-weight:600}
.ssd-ways .ssd-pn.r3-food + .ssd-pn{margin-top:8px}
'''


# ---------------------------------------------------------------- every page: the plan window, the room request, "$"
def everywhere(t):
    a = '<h3 class="rd-h">What’s included</h3><ul class="ai-list">'
    if a in t:
        h = '<h3 class="rd-h">What’s included</h3>'
        t = ins(t, 'ai-final', f'<p class="r3-final">{FINAL}</p>', a, name='plan window: final prices')
        t = ins(t, 'ai-inc', f'<p class="r3-inc">{MENU_ALL}</p>', h, before=False, name='plan window: everything on the menus', start=t.find(a))
    elif 'id="ai-sheet"' in t:
        note('    !! NOT FOUND: plan window "What’s included"')
    t = rep(t, ' and $100 per child aged 4–12, per night. Under 4 free.</span>',
            ' and $100 per child aged 4–12, per night: final prices, no tax or service is added. Under 4 free.</span>',
            'room request: the plan prices are final', required='name="ai"' in t)
    return t


def dollars(t):
    t2, n = re.subn(r'(?<!= )US\$(?=\d)', '$', t)
    if n: note(f'    "US$" -> "$": {n}')
    return t2


# ---------------------------------------------------------------- pages
def home(t):
    line = ('<p class="r3-plan"><b>Prefer everything covered?</b> Add the optional '
            '<a href="/all-inclusive/" data-umami-event="home-tiles-allinclusive">All-Inclusive Plan</a>: ' + AI_LINE +
            '. We’re a boutique hotel, not an all-inclusive resort.</p>')
    i = t.find('<nav class="tiles"')
    if i < 0: note('    !! NOT FOUND: home tiles'); return t
    return ins(t, 'home-plan', line, '</nav>', before=False, name='home: the All-Inclusive Plan under the tiles', start=i)


CHIP_BOTH = '2 adults + 1 child · or 2 adults + 2 children with two double beds'


def stay(t):
    # 11. caption
    t = ins(t, 'stay-cap', '<span class="r3-cap">Oceanfront Room, king bed</span>',
            'alt="An Oceanfront Room on the second floor, looking out to the sea" width="1400" height="933" fetchpriority="high" decoding="async">',
            before=False, name='stay: caption on the first-screen photo')
    # 3. upsell
    line = ('<p class="r3-plan"><b>Prefer everything covered?</b> Add the '
            '<a href="/all-inclusive/" data-umami-event="stay-rooms-allinclusive">All-Inclusive Plan</a>: ' + AI_LINE +
            '. It’s optional: we’re a boutique hotel, not an all-inclusive resort.</p>')
    t = ins(t, 'stay-plan', line, '<div class="rooms">', name='stay: the All-Inclusive Plan above the rooms')
    card = ('<a class="r3-ai" href="/all-inclusive/" data-umami-event="stay-card-allinclusive">Add the All-Inclusive Plan: ' + AI_LINE + '</a>')
    t = ins(t, 'stay-card-ai', card, 'plus 25% taxes and service</span></div>', before=False, name='stay: the plan in the room cards', every=True)
    # 3. final prices in the plan block (fix_round2.py writes the $165-only sentence inside its own markers)
    m = re.search(r'(<!--r2:stay-final-->).*?(<!--/r2:stay-final-->)', t, flags=re.S)
    new = f'<p class="small-p r2-final">{FINAL}</p>'
    if not m: note('    !! NOT FOUND: stay: the round-2 "final price" sentence')
    elif m.group(0) != m.group(1) + new + m.group(2):
        t = t[:m.start()] + m.group(1) + new + m.group(2) + t[m.end():]; note('    stay: final prices for adults and children in the plan block')
    # 20. everything on the menus
    t = ins(t, 'stay-menu-all', ' ' + MENU_ALL, 'by the glass, and a minibar restocked daily.', before=False, name='stay: plan block, everything on the menus')
    t = rep(t, '</strong>, per night, for the whole stay.</p><div class="qa-links"><a class="act" data-jump="rooms" href="#rooms">Rooms and the plan',
            '</strong>, per night, for the whole stay. These are final prices: no tax or service is added.</p><div class="qa-links"><a class="act" data-jump="rooms" href="#rooms">Rooms and the plan',
            'stay: FAQ "all-inclusive?", final prices')
    t = rep(t, '<p class="gk-note">The plan is optional. Children 3 and under are free with two adults on the plan.</p>',
            '<p class="gk-note">The plan is optional. Final prices: no tax or service is added. Children 3 and under are free with two adults on the plan.</p>',
            'stay: Good to know, final prices')
    # 5. occupancy
    t = rep(t, '<span>2 adults + 1–2 children</span>', f'<span>{CHIP_BOTH}</span>', 'stay: occupancy chips (rooms with both bed set-ups)')
    i = t.find('<span>How do room prices work, and can children stay?</span>')
    j = t.find('</details>', i) if i >= 0 else -1
    if j < 0: note('    !! NOT FOUND: stay: FAQ "How do room prices work"')
    else:
        item = qa('st-faq-family', FAMILY_Q, FAMILY_A, '<div class="qa-links"><a class="act" data-jump="rooms" href="#rooms">See the rooms</a></div>')
        t = t[:j + 10] + wrap('stay-faq-family', item) + t[j + 10:]; note('    stay: FAQ "Which rooms fit a family of four?"')
    return t


def allinclusive(t):
    t = ins(t, 'ai-menu-all', '<p>Everything on the menus at Blushy’s Bar &amp; Grill and Gatsby’s Restaurant, except what is listed as not included.</p>',
            '<div class="dai-c y"><h3>What’s included</h3>', before=False, name='all-inclusive: everything on the menus')
    t = rep(t, '<p>Anything not listed as included, for example:</p>', '<p>The plan doesn’t cover:</p>', 'all-inclusive: "Not included" lead')
    t = rep(t, 'on top of your room rate.</strong> These are final prices: no tax or service charge is added.</p>',
            f'on top of your room rate.</strong> {FINAL}</p>', 'all-inclusive: final prices under the price list')
    t, n = re.subn(r'<p><strong>No\.</strong> (?:US)?\$165 and (?:US)?\$100 are final prices per person, per night\. Your room rate is separate\.</p>',
                   f'<p><strong>No.</strong> {FINAL} Your room rate is separate.</p>', t)
    if n: note('    all-inclusive: FAQ "Is tax or service added"')
    elif f'<p><strong>No.</strong> {FINAL}' not in t: note('    !! NOT FOUND: all-inclusive: FAQ "Is tax or service added"')
    return t


def daypass(t):
    return ins(t, 'dp-final', f'<p class="r3-final">{DP_FINAL}</p>', '<div class="ddp-pr"><span>Ages 0–3</span><b>Free</b></div>', before=False,
               name='day pass: final prices next to the prices')


def dining(t):
    i = t.find('<header class="sec-hero">'); j = t.find('<!--/hero-cta-->', i) if i >= 0 else -1
    if j < 0: note('    !! NOT FOUND: dining: first screen'); return t
    fig = ('<figure class="r3-dph"><img src="/img/d-menu-breakfast-table.webp" '
           'alt="Breakfast for two on a garden table at Blushy’s Bar &amp; Grill: plates, coffee and water" width="1400" height="933" decoding="async"></figure>')
    if not (PUB / 'img' / 'd-menu-breakfast-table.webp').exists(): note('    !! NOT FOUND: img/d-menu-breakfast-table.webp')
    return ins(t, 'dining-photo', fig, '<!--/hero-cta-->', before=False, name='dining: photo on the first screen', start=i)


def menu4(t):
    t2, n = re.subn(r'(<a class="[^"]*\bms-book\b[^"]*"[^>]*>)Book a table(</a>)', r'\1Book a table for dinner at Gatsby’s\2', t)
    if n: note(f'    menu: bottom button "Book a table for dinner at Gatsby’s": {n}')
    elif 'Book a table for dinner at Gatsby’s</a>' not in t: note('    !! NOT FOUND: menu: bottom "Book a table" button')
    return t2


def celebrations(t):
    # the cheapest package is the featured one: the scale then shows the others in ascending order
    def f(m):
        return '<article class="dce-card%s" data-n="%s"' % (' is-sel' if m.group(2) == '10' else '', m.group(2))
    t2 = re.sub(r'<article class="dce-card( is-sel)?" data-n="(\d+)"', f, t)
    if '<article class="dce-card is-sel" data-n="10"' not in t2: note('    !! NOT FOUND: celebrations: wedding package cards')
    elif t2 != t: note('    celebrations: Intimate Escape is the featured package (ascending prices)')
    t = t2
    i = t.find('id="ev-wed"'); k = t.find('<div class="dce-know">', i) if i >= 0 else -1
    j = t.find('<div class="wk-cta">', k) if k >= 0 else -1
    if j < 0: note('    !! NOT FOUND: celebrations: wedding "Good to know" block'); return t
    how = ('<div class="r3-how"><p class="ch-sub">How it works</p><ol class="stepper" style="--n:4">'
           '<li><span>Send us your date and your guest count through the form.</span></li>'
           '<li><span>We reply by email within 24–48 hours.</span></li>'
           '<li><span>Jodi-Ann, our events coordinator, plans your wedding with you.</span></li>'
           '<li><span>On the day, a dedicated wedding coordinator is with you.</span></li></ol></div>')
    note('    celebrations: weddings, "How it works"')
    return t[:j] + wrap('cel-how', how) + t[j:]


def retreats(t):
    t = rep(t, '<div><b>32 rooms</b><span>~64 guests</span></div>', '<div><b>32 rooms</b><span>up to 64 guests, two per room</span></div>', 'retreats: first-screen fact')
    t = rep(t, '<span>32 rooms, around 64 guests, and nobody else.</span>', f'<span>{CAP64}, and nobody else.</span>', 'retreats: the whole hotel')
    t = rep(t, 'all 32 rooms for around 64 guests.</span>', 'all 32 rooms, up to 64 guests at two per room.</span>', 'retreats: group stays')
    t = rep(t, 'The whole hotel is <strong>32 rooms, around 64 guests</strong>. Smaller groups are welcome too.',
            f'The whole hotel is <strong>{CAP64}</strong>. Events outside can host <strong>up to 120 guests</strong>. Smaller groups are welcome too.',
            'retreats: FAQ "How many people can you host?"')
    t = rep(t, 'We have 32 rooms, around 64 guests, steps from the beach.', f'We have {CAP64}, steps from the beach.', 'retreats: FAQ "Can my guests stay?"')
    return t


def soundscape(t):
    t = rep(t, '<span>Food and drink by the sea</span>', '<span>Food and drink to order, by the sea</span>', 'soundscape: Access Pass list')
    t = ins(t, 'ss-food-pn', '<p class="ssd-pn r3-food">Apart from the continental breakfast in the Stay + Access Package, food and drinks are not included: '
            'you order and pay as you go.</p>', '<p class="ssd-pn">Prices will be announced', name='soundscape: under the two tickets')
    t = ins(t, 'ss-food-day', ' ' + SS_FOOD, '<p>Jamaican food, fresh juices and cocktails, all day long.', before=False, name='soundscape: food block')
    i = t.find('<span>What’s the difference between the Stay + Access Package and the Access Pass?</span>')
    j = t.find('</details>', i) if i >= 0 else -1
    if j < 0: note('    !! NOT FOUND: soundscape: FAQ'); return t
    item = qa('ss-faq-food', SS_FOOD_Q, SS_FOOD_A).replace(PM, '<span class="pm" aria-hidden="true"></span>')
    note('    soundscape: FAQ "Are food and drinks included?"')
    return t[:j + 10] + wrap('ss-faq-food', item) + t[j + 10:]


def privacy(t):
    return ins(t, 'pp-bird', ' We don’t record what you type. We only count how often Doctor Bird is used and which of our prepared answers are shown.',
               'works in your browser and we don’t keep your conversations.', before=False, name='privacy: what Doctor Bird counts')


def page(path):
    rel = path.parent.relative_to(PUB).as_posix() if path.name == 'index.html' else path.name
    if rel == '.': rel = 'home'
    t0 = path.read_text(encoding='utf-8'); n0 = len(log)
    t = strip_own(t0)
    css = CSS_ALL
    t = everywhere(t)
    if rel == 'home': t = home(t); css += CSS_HOME
    if rel == 'stay': t = stay(t); css += CSS_STAY
    if rel == 'all-inclusive': t = allinclusive(t)
    if rel == 'day-pass': t = daypass(t); css += CSS_DAYPASS
    if rel == 'dining': t = dining(t); css += CSS_DINING
    if rel in MENUS4: t = menu4(t)
    if rel == 'celebrations': t = celebrations(t); css += CSS_CEL
    if rel == 'retreats': t = retreats(t)
    if rel == 'soundscape': t = soundscape(t); css += CSS_SS
    if rel == 'privacy-policy': t = privacy(t)
    t = dollars(t)
    t = put(t, f'<style id="{SID}-css">{css}</style>\n', '</head>')
    left = len(re.findall(r'(?<!= )US\$', t))
    if left: note(f'    !! still on the page: "US$" × {left}')
    changed = t != t0
    if changed: path.write_text(t, encoding='utf-8')
    log.insert(n0, f'{rel}: {"written" if changed else "no change"}')


# ---------------------------------------------------------------- Doctor Bird
def strip(h): return re.sub(r'<[^>]+>', ' ', h)   # the way the earlier scripts fill "a" from "h"


B_APPEND = {  # question -> (marker that shows it is done, paragraph added to the answer)
    ('stay', 'Is FootePrints all-inclusive?'):
        ('are final prices', f'<p>{FINAL} Everything on our restaurants’ menus is included, except what is listed as not included: '
                             'bottles of alcohol and experiences marked as extra. Spa treatments, airport transfers and excursions are not part of the plan.</p>'),
    ('daypass', 'Can I visit for the day or just for a meal?'):
        ('final prices', '<p>$30 and $20 are final prices: no tax or service is added.</p>'),
    ('daypass', 'What does the Day Pass include?'):
        ('final prices', '<p>$30 and $20 are final prices: no tax or service is added.</p>'),
    ('soundscape', 'What’s the difference between the Stay + Access Package and the Access Pass?'):
        ('not included', 'Apart from the continental breakfast in the package, food and drinks are not included: you order and pay as you go.'),
}
B_REP = [  # (old, new, what) — in every answer
    ('daily from 7 AM to 10 PM.\n\n', 'daily from 7 AM to 10 PM. These are final prices: no tax or service is added.\n\n', 'Day Pass booking route: final prices'),
    ('The whole hotel is <strong>32 rooms, around 64 guests</strong>. Smaller groups are welcome too.',
     f'The whole hotel is <strong>{CAP64}</strong>. Events outside can host <strong>up to 120 guests</strong>. Smaller groups are welcome too.',
     'retreats: how many people'),
    ('We have 32 rooms, around 64 guests, steps from the beach.', f'We have {CAP64}, steps from the beach.', 'retreats: can my guests stay'),
]
B_NEW = [  # (after this question, the new item)
    (('stay', 'How do room prices work, and can children stay?'),
     {'t': 'stay', 's': '', 'q': FAMILY_Q, 'a': strip(f'<p>{FAMILY_A}</p>'), 'k': 'family four 4 kids children two double beds occupancy how many people sleeps fit',
      'l': [['See the rooms', '#stay']], 'n': [], 'h': f'<p>{FAMILY_A}</p>'}),
    (('soundscape', 'What’s the difference between the Stay + Access Package and the Access Pass?'),
     {'t': 'soundscape', 's': '', 'q': SS_FOOD_Q, 'a': SS_FOOD_A, 'k': 'food drinks meals bar included soundscape pass package', 'l': [], 'n': []}),
]


def bird():
    if not BIRD.exists(): note(f'!! NOT FOUND: {BIRD.name}'); return
    s = BIRD.read_text(encoding='utf-8')
    pre = 'window.FP_BIRD='; i = s.index(pre) + len(pre)
    D, end = json.JSONDecoder().raw_decode(s[i:]); tail = s[i + end:]
    ch = []
    Q = {(it['t'], it['q']): it for it in D['items']}
    for key, (mark, add) in B_APPEND.items():
        it = Q.get(key)
        if not it: ch.append(f'    !! NOT FOUND: bird question {key}'); continue
        f = 'h' if isinstance(it.get('h'), str) else 'a'
        if mark in it[f]: continue
        it[f] = it[f] + (add if f == 'h' else '\n\n' + add)
        if f == 'h': it['a'] = strip(it['h'])
        ch.append(f'    [{key[1]}] sentence added')
    hit = set()
    for it in D['items'] + D['routes']:
        for f in ('h', 'a'):
            v = it.get(f)
            if not isinstance(v, str): continue
            if f == 'a' and isinstance(it.get('h'), str): continue
            new = v
            for old, rp, why in B_REP:
                if old in new: new = new.replace(old, rp); hit.add(why); ch.append(f'    [{it.get("q", "route")}] {why}')
                elif rp in new: hit.add(why)
            if new != v:
                it[f] = new
                if f == 'h' and 'a' in it: it['a'] = strip(new)
    for old, rp, why in B_REP:
        if why not in hit: ch.append(f'    !! NOT FOUND: bird: {why}')
    for after, item in B_NEW:
        if (item['t'], item['q']) in Q: continue
        k = next((n for n, it in enumerate(D['items']) if (it['t'], it['q']) == after), None)
        if k is None: ch.append(f'    !! NOT FOUND: bird question {after}'); continue
        D['items'].insert(k + 1, item); ch.append(f'    new question: {item["q"]}')

    def usd(x): return re.sub(r'(?<!= )US\$(?=\d)', '$', x)
    n = 0
    for it in D['items'] + D['routes']:
        for f in ('a', 'h'):
            if isinstance(it.get(f), str) and usd(it[f]) != it[f]: it[f] = usd(it[f]); n += 1
        if isinstance(it.get('n'), list):
            new = [usd(x) for x in it['n']]
            if new != it['n']: it['n'] = new; n += 1
    if n: ch.append(f'    "US$" -> "$" in {n} answers and notes')
    t = s[:i] + json.dumps(D, ensure_ascii=False) + tail
    left = len(re.findall(r'(?<!= )US\$', t))
    if left: ch.append(f'    !! still in Doctor Bird: "US$" × {left}')
    note(f'assets/{BIRD.name}: ' + ('no change' if t == s else f'{len(ch)} changes'))
    log.extend(ch)
    if t != s: BIRD.write_text(t, encoding='utf-8')


def main():
    pages = sorted(PUB.glob('**/index.html')) + [PUB / '404.html']
    for p in pages: page(p)
    bird()
    print('\n'.join(log))
    bad = [l for l in log if '!!' in l]
    print(f'\nfix_round3: {len(pages)} pages, {len(bad)} warnings')


if __name__ == '__main__':
    main()
