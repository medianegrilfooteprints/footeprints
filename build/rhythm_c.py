#!/usr/bin/env python3
"""Page rhythm and "Make more of it" (Karina's decision 27, 18 Dec 2026).
Pages: home (public/index.html) and Stay (public/stay/index.html). Re-runnable: a second run changes nothing.
Runs at the very END of the chain:
  ... -> design_home -> design_stay -> design_sitewide -> fix_round2 -> fix_round3 -> feature_dates -> rhythm_a -> rhythm_b -> rhythm_c
  python3 build/rhythm_c.py
Always re-run it after any earlier script. On a page already treated fix_home_stay.py prints two "NOT FOUND"
lines about the Stay "Make more of it" links (expected: that block has a new form now).

GALLERIES ARE NOT TOUCHED (Karina, 18 Dec, later the same day): every page keeps its own gallery style.
The home gallery "A look around" stays exactly as it is, in its place before Contacts.

The "Make more of it" cards are NOT copied here: their CSS and markup come from build/rhythm_a.py
(MORE_CSS, more()), so every page carries the same bytes.

What it does
  HOME
    1. The All-Inclusive Plan line under the tiles becomes a clear card with a photo and a button
       (same words, same link and analytics name). It also sits between the tiles and the day timeline.
  STAY
    1. All-Inclusive Plan block: a real photo under the text (the block was text only).
    2. Getting here: the hotel from above beside the driving times (the block was text only).
    3. Make more of it: three cards, Dining · Audrey's Spa · All-Inclusive Plan, with the canonical photos.
       The two other links it had (candlelight dinner on the beach, celebrations) stay as a line under the cards.
  Nothing of feature_dates.py is touched (date bars, "Your dates", the room cards and their slots).
"""
import pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rhythm_a as ra   # the shared "Make more of it" (one implementation for the whole site)

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'rhythm_c'
log = ra.log            # ra.more() writes its warnings there
ARROW = ra.ARROW


def note(s): log.append(s)


def section(h, sid):
    m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % re.escape(sid), h, flags=re.S)
    return (m.start(), m.end()) if m else None


def img_ok(name):
    if not (PUB / 'img' / name).exists(): note(f'    !! NOT FOUND: img/{name}')


# ------------------------------------------------------------------ page CSS (id rhythm_c-css)
CSS_HOME = '''
/* rhythm_c.py — home */
/* the All-Inclusive Plan under the tiles: a clear card */
.menu .rc-plan{display:grid; grid-template-columns:96px minmax(0,1fr); gap:0 16px; align-items:center; margin:18px 0 0; padding:0; border-radius:20px; overflow:hidden; background:var(--shell,#FDFCFA); color:var(--ink,#16343A); text-align:left}
.menu .rc-plan-ph{grid-row:1; align-self:stretch; position:relative; min-height:118px; overflow:hidden}
.menu .rc-plan-ph img{position:absolute; inset:0; display:block; width:100%; height:100%; object-fit:cover; object-position:50% 72%}
.menu .rc-plan-tx{display:grid; gap:4px; padding:16px 16px 14px 0; min-width:0}
.menu .rc-plan-eb{margin:0; font:600 11px/1.4 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam-ink,#0C4A3F)}
.menu .rc-plan-t{margin:0; font-family:var(--display); font-weight:400; font-size:22px; line-height:1.15; letter-spacing:-.008em; color:var(--ink,#16343A)}
.menu .rc-plan-m{margin:2px 0 0; font:400 14.5px/1.5 var(--body); color:var(--ink-soft,#4A5F63); text-wrap:pretty}
.menu .rc-plan-go{grid-column:1 / -1; display:flex; align-items:center; justify-content:center; gap:10px; min-height:50px; margin:0 14px 14px; padding:0 22px; border:1.3px solid var(--ocean,#0F3D44); border-radius:999px; font:600 15.5px/1.2 var(--body); color:var(--ocean,#0F3D44); text-decoration:none; white-space:nowrap; transition:background-color .2s ease, color .2s ease}
.menu .rc-plan-go:hover{background:var(--ocean,#0F3D44); color:#fff}
.menu .rc-plan-go:focus-visible{outline:2px solid var(--ocean-deep,#0A2C32); outline-offset:3px}
@media (min-width:760px){
  .menu .rc-plan{grid-template-columns:190px minmax(0,1fr); gap:0 28px; margin-top:26px; border-radius:22px}
  .menu .rc-plan-ph{grid-row:1 / span 2; min-height:132px}
  .menu .rc-plan-tx{padding:22px 28px 0 0}
  .menu .rc-plan-t{font-size:26px}
  .menu .rc-plan-m{font-size:15.5px; max-width:60ch}
  .menu .rc-plan-go{grid-column:2; justify-self:start; margin:14px 0 22px}
}
@media (min-width:1000px){
  .menu .rc-plan{grid-template-columns:190px minmax(0,1fr) auto}
  .menu .rc-plan-ph{grid-row:1}
  .menu .rc-plan-tx{padding:22px 0}
  .menu .rc-plan-go{grid-column:auto; justify-self:auto; margin:0 28px 0 0}
}
'''

CSS_STAY = '''
/* rhythm_c.py — Stay */
/* All-Inclusive Plan: a photo under the text */
#view-stay #st-included .plan-intro .rc-plan-ph{margin:6px 0 0; min-width:0}
#view-stay #st-included .plan-intro .rc-plan-ph img{display:block; width:100%; height:auto; aspect-ratio:16 / 9; object-fit:cover; border-radius:20px}
@media (min-width:900px){ #view-stay #st-included .plan-intro .rc-plan-ph{margin-top:14px} #view-stay #st-included .plan-intro .rc-plan-ph img{aspect-ratio:21 / 9; object-position:50% 60%; border-radius:24px} }
/* Getting here: the hotel from above beside the driving times */
#view-stay #st-getting-s .rc-get-ph{margin:0 0 6px; min-width:0}
#view-stay #st-getting-s .rc-get-ph img{display:block; width:100%; height:auto; aspect-ratio:16 / 9; object-fit:cover; border-radius:20px}
@media (min-width:900px){
  #view-stay #st-getting-s > .wrap.block{display:grid; grid-template-columns:minmax(0,5fr) minmax(0,6fr); column-gap:40px; align-items:start}
  #view-stay #st-getting-s > .wrap.block > .label, #view-stay #st-getting-s > .wrap.block > .ds-st{grid-column:1 / -1}
  #view-stay #st-getting-s > .wrap.block > .rc-get-ph{grid-column:1; grid-row:3 / span 3; margin:0; align-self:stretch}
  #view-stay #st-getting-s > .wrap.block > .rc-get-ph img{height:100%; min-height:340px; aspect-ratio:auto; border-radius:24px}
  #view-stay #st-getting-s > .wrap.block > .routes, #view-stay #st-getting-s > .wrap.block > .fine, #view-stay #st-getting-s > .wrap.block > .more{grid-column:2}
  #view-stay #st-getting-s > .wrap.block > .more{grid-template-columns:minmax(0,1fr)}
}
/* Make more of it: three cards and the two extra links */
#view-stay #st-more .fp-more{--fm-focus:#fff; margin-top:8px}
#view-stay #st-more .rc-also{display:grid; gap:4px 36px; margin:22px 0 0; padding:0; list-style:none}
#view-stay #st-more .rc-also li{display:flex; flex-wrap:wrap; align-items:baseline; gap:0 12px; margin:0; font:400 14.5px/1.5 var(--body); color:rgba(255,255,255,.86)}
#view-stay #st-more .rc-also a{display:inline-flex; align-items:center; gap:8px; min-height:44px; font:600 15.5px/1.3 var(--body); color:#fff; text-decoration:underline; text-decoration-color:#7DD3BC; text-decoration-thickness:1.5px; text-underline-offset:4px}
#view-stay #st-more .rc-also a svg{color:#7DD3BC; flex:none}
#view-stay #st-more .rc-also a:focus-visible{outline:2px solid #fff; outline-offset:3px; border-radius:4px}
@media (min-width:900px){ #view-stay #st-more .rc-also{grid-template-columns:auto auto; justify-content:start; margin-top:28px} }
'''


def assets(h, css, with_more):
    own = [r'<style id="%s-css">.*?</style>\n?' % SID]
    if with_more: own += [r'<style id="fp-more-css">.*?</style>\n?']
    for pat in own:
        h = re.sub(pat, '', h, flags=re.S)
    if '</head>' not in h:
        note('    !! NOT FOUND: </head>'); return h
    block = (ra.MORE_CSS + '\n' if with_more else '') + f'<style id="{SID}-css">{css}</style>\n'
    return h.replace('</head>', block + '</head>', 1)


# ------------------------------------------------------------------ HOME
PLAN_HOME = ('<div class="rc-plan"><span class="rc-plan-ph"><img src="/img/d-allinclusive-lunch.webp" alt="" loading="lazy" decoding="async"></span>'
             '<div class="rc-plan-tx"><p class="rc-plan-eb">All-Inclusive Plan</p><p class="rc-plan-t">Prefer everything covered?</p>'
             '<p class="rc-plan-m">Add the optional All-Inclusive Plan: all meals and drinks, $165 per adult per night. '
             'We’re a boutique hotel, not an all-inclusive resort.</p></div>'
             f'<a class="rc-plan-go" href="/all-inclusive/" data-umami-event="home-tiles-allinclusive">See the All-Inclusive Plan {ARROW}</a></div>')


def home(h):
    # the All-Inclusive Plan under the tiles: a card (inside fix_round3's own markers, so that script still replaces it cleanly)
    img_ok('d-allinclusive-lunch.webp')
    m = re.search(r'(<!--r3:home-plan-->)(.*?)(<!--/r3:home-plan-->)', h, flags=re.S)
    if not m:
        note('    !! NOT FOUND: the All-Inclusive Plan line under the tiles (r3:home-plan)')
    else:
        if 'All-Inclusive Plan' not in m.group(2) or '$165 per adult per night' not in m.group(2):
            note('    !! the All-Inclusive Plan line under the tiles has new wording: check PLAN_HOME in rhythm_c.py')
        note('    All-Inclusive Plan under the tiles: card' + (' (already done)' if m.group(2) == PLAN_HOME else ''))
        h = h[:m.start(2)] + PLAN_HOME + h[m.end(2):]
    return h


# ------------------------------------------------------------------ STAY
PLAN_PH = ('<!--rc:plan-ph--><figure class="rc-plan-ph"><img src="/img/d-dining-blushys.webp" '
           'alt="A table under the roof at Blushy’s Bar &amp; Grill, with the pool and the sea behind it" loading="lazy" decoding="async"></figure><!--/rc:plan-ph-->')
GET_PH = ('<!--rc:get-ph--><figure class="rc-get-ph"><img src="/img/place-wide.webp" '
          'alt="Negril FootePrints Hotel from above: the rooftops, the pool and Seven Mile Beach" loading="lazy" decoding="async"></figure><!--/rc:get-ph-->')
ALSO = ('<ul class="rc-also">'
        f'<li><a href="/celebrations/#ev-dinner" data-umami-event="stay-to-candlelight">Candlelight dinner on the beach {ARROW}</a><span>A private table on the sand or on the Skywalk</span></li>'
        f'<li><a href="/celebrations/" data-umami-event="stay-to-events">Celebrating? {ARROW}</a><span>Birthdays, anniversaries, weddings</span></li>'
        '</ul><!--/rc-also-->')


def put_in(h, sid, key, block, anchor, name):
    """Put a marked block of this script into section sid, right after the first `anchor`."""
    s = section(h, sid)
    if not s:
        note(f'    !! NOT FOUND: section #{sid}'); return h
    old = h[s[0]:s[1]]
    cur = re.sub(r'<!--rc:%s-->.*?<!--/rc:%s-->' % (key, key), '', old, flags=re.S)
    i = cur.find(anchor)
    if i < 0:
        note(f'    !! NOT FOUND: the place for {name} in #{sid}'); return h
    i += len(anchor)
    new = cur[:i] + block + cur[i:]
    note(f'    {name}' + (' (already done)' if new == old else ''))
    return h[:s[0]] + new + h[s[1]:]


def stay(h):
    h = re.sub(r'<!--rc:([a-z-]+)-->.*?<!--/rc:\1-->', '', h, flags=re.S)
    # 1. All-Inclusive Plan: a photo under the text
    img_ok('d-dining-blushys.webp')
    h = put_in(h, 'st-included', 'plan-ph', PLAN_PH, 'data-umami-event="ai-info-open">What’s included in the plan</button>', 'All-Inclusive Plan: photo under the text')
    # 2. Getting here: the hotel from above
    img_ok('place-wide.webp')
    s = section(h, 'st-getting-s')
    if not s or '<div class="routes">' not in h[s[0]:s[1]]:
        note('    !! NOT FOUND: Getting here: the driving times')
    else:
        i = h.find('<div class="routes">', s[0])
        h = h[:i] + GET_PH + h[i:]; note('    Getting here: photo beside the driving times')
    # 3. Make more of it: Dining · Audrey's Spa · All-Inclusive Plan, and the two extra links as a line
    s = section(h, 'st-more')
    if not s:
        note('    !! NOT FOUND: section #st-more')
    else:
        old = h[s[0]:s[1]]
        cards = ra.more([('dining', 'stay-to-dining', None), ('spa', 'stay-to-spa', None), ('allinclusive', 'more-stay-allinclusive', None)], '')
        new, k = re.subn(r'<div class="more-img">.*?</a></div>|<div class="fp-more">.*?<!--/fp-more-->(?:<ul class="rc-also">.*?<!--/rc-also-->)?',
                         lambda m: cards + ALSO, old, count=1, flags=re.S)
        if not k:
            note('    !! NOT FOUND: the cards of #st-more')
        else:
            note('    Make more of it: dining · spa · allinclusive + candlelight dinner and celebrations as links' + (' (already done)' if new == old else ''))
            h = h[:s[0]] + new + h[s[1]:]
    for need in ('id="fd-top"', 'data-fd-slot="hotel-suite"', 'class="r3-ai"', 'id="st-included"'):
        if need not in h: note(f'    !! NOT FOUND: {need}')
    return h


PAGES = [('index.html', home, CSS_HOME, False), ('stay/index.html', stay, CSS_STAY, True)]


def main():
    for rel, fn, css, with_more in PAGES:
        f = PUB / rel
        note(rel)
        if not f.exists():
            note('    !! NOT FOUND: the page'); continue
        old = f.read_text(encoding='utf-8')
        new = assets(fn(old), css, with_more)
        if new != old:
            f.write_text(new, encoding='utf-8'); note('    written')
        else:
            note('    no change')
    print('\n'.join(log))
    print(f'\nrhythm_c: {len(PAGES)} pages, {len([l for l in log if "!!" in l])} warnings')


if __name__ == '__main__':
    main()
