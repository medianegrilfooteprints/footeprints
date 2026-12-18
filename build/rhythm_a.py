#!/usr/bin/env python3
"""Page rhythm, the galleries and "Make more of it" (Karina's decision 27, 18 Dec 2026).
Pages: soundscape, spa, day-pass, dining. Re-runnable: a second run changes nothing.
Runs at the very END of the chain, after fix_round3.py:
  ... -> design_sitewide -> fix_round2 -> fix_round3 -> rhythm_a
  python3 build/rhythm_a.py
Always re-run it after any earlier script: design_soundscape / design_dining / design_daypass put sections back
in their old order and rebuild the FAQ head; on pages already treated they print a few "NOT FOUND" lines about
the gallery and the "Make more of it" links (expected: these blocks have a new form now).

What it does
  1. GALLERIES: each page keeps its own character (Karina, 18 Dec, second decision: not one gallery for the whole site).
       soundscape  "The feeling": the six arches, as designed (only its place in the page changes)
       dining      "From our kitchen": the zigzag of seven photos, as designed (new place, Ocean background)
       day-pass    "Your day, in pictures": a masonry of the 9 photos with their captions (was a slider of three)
     The film strip of the first pass (fp-strip-css / fp-strip-js) is taken out of every page.
  2. MAKE MORE OF IT (id fp-more-css): three cards, one canonical photo and text per destination.
       soundscape  Stay · Dining · Audrey's Spa (Soundscape palette)
       spa         Stay · Day Pass · Dining
       day-pass    Stay · Dining · Audrey's Spa
       dining      Stay · Day Pass · Celebrations (/celebrations/#ev-dinner)
  3. RHYTHM
       soundscape  the gallery moves down: arches -> two ways to come -> gallery -> early-list band -> FAQ
       dining      the gallery moves down: two sides -> hours -> menus -> reviews -> gallery -> good to know
       all four    one real photo beside the questions (laptop: under the heading; phone: a small band)
"""
import pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'rhythm_a'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ------------------------------------------------------------------ Make more of it (shared: the same on every page)
MORE_CSS = '''<style id="fp-more-css">
/* fp-more: "Make more of it", three next steps. Palette through --fm-* (defaults: cards on a light background). */
.fp-more{--fm-card:#FDFCFA; --fm-ink:#16343A; --fm-soft:#4A5F63; --fm-accent:#0C4A3F; --fm-focus:#0F3D44; --fm-shadow:rgba(10,44,50,.14); --fm-head:"Fraunces",Georgia,serif; display:grid; grid-template-columns:minmax(0,1fr); gap:12px; min-width:0}
.fp-more-card{display:grid; grid-template-columns:118px minmax(0,1fr); min-height:104px; border-radius:20px; overflow:hidden; background:var(--fm-card); color:var(--fm-ink); text-decoration:none; transition:transform .2s ease, box-shadow .2s ease}
.fp-more-card:hover{transform:translateY(-2px); box-shadow:0 14px 34px var(--fm-shadow)}
.fp-more-card:focus-visible{outline:3px solid var(--fm-focus); outline-offset:3px}
.fp-more-ph{display:block; position:relative; min-height:100%; overflow:hidden}
.fp-more-ph img{position:absolute; inset:0; display:block; width:100%; height:100%; object-fit:cover}
.fp-more-ph img[src$="d-spa-stones.webp"]{object-position:50% 36%}
.fp-more-ph img[src$="d-celebrations-couple.webp"]{object-position:50% 34%}
.fp-more-ph img[src$="d-allinclusive-lunch.webp"]{object-position:50% 72%}
.fp-more-tx{display:grid; gap:5px; align-content:center; padding:16px 18px}
.fp-more-t{display:block; font:400 20px/1.2 var(--fm-head); letter-spacing:-.005em; color:var(--fm-ink)}
.fp-more-t svg{margin-left:6px; color:var(--fm-accent); transition:transform .2s ease}
.fp-more-card:hover .fp-more-t svg{transform:translateX(3px)}
.fp-more-m{display:block; font:400 14.5px/1.45 "Figtree",system-ui,sans-serif; color:var(--fm-soft)}
@media (min-width:700px){
  .fp-more{grid-template-columns:repeat(3,minmax(0,1fr)); gap:20px}
  .fp-more-card{grid-template-columns:minmax(0,1fr); grid-template-rows:auto 1fr; min-height:0; border-radius:22px}
  .fp-more-ph{min-height:0; aspect-ratio:4 / 3}
  .fp-more-tx{align-content:start; gap:7px; padding:20px 22px 24px}
  .fp-more-t{font-size:23px}
  .fp-more-m{font-size:15px}
}
@media (prefers-reduced-motion:reduce){ .fp-more-card, .fp-more-t svg{transition:none} .fp-more-card:hover{transform:none} }
</style>'''

# destination -> (href, canonical photo, title, one line). {rate} = the live room rate span, as the page has it.
DEST = {
    'stay':         ('/stay/', 'd-stay-balcony.webp', 'Stay with us', 'Rooms from {rate} per night, continental breakfast included'),
    'dining':       ('/dining/', 'd-dining-gatsbys.webp', 'Dinner at Gatsby’s', 'Gatsby’s Restaurant, 6 – 10 PM, last seating 9 PM'),
    'daypass':      ('/day-pass/', 'd-daypass-ticket.webp', 'Spend the day', 'Day Pass from $30, 7 AM – 10 PM'),
    'spa':          ('/spa/', 'd-spa-stones.webp', 'Audrey’s Spa', 'Massages and treatments from $45'),
    'allinclusive': ('/all-inclusive/', 'd-allinclusive-lunch.webp', 'All-Inclusive Plan', 'Optional: all meals and drinks, $165 per adult per night'),
    'transfer':     ('/airport-transfer/', 'd-transfer-arrival.webp', 'Airport transfer', 'Private car from Montego Bay airport, $125 one way'),
    'celebrations': ('/celebrations/', 'd-celebrations-couple.webp', 'Celebrating?', 'Weddings, birthdays and private dinners by the sea'),
    'retreats':     ('/retreats/', 'd-retreats-pool-skywalk.webp', 'Retreats and groups', 'The whole hotel can be yours: 32 rooms'),
}


def more(cards, rate):
    """cards: [(destination, analytics name, href or None)]."""
    out = ''
    for dest, ev, href in cards:
        h, img, t, m = DEST[dest]
        if not (PUB / 'img' / img).exists(): log.append(f'    !! NOT FOUND: img/{img}')
        out += (f'<a class="fp-more-card" href="{href or h}" data-umami-event="{ev}"><span class="fp-more-ph">'
                f'<img src="/img/{img}" alt="" loading="lazy" decoding="async"></span><span class="fp-more-tx">'
                f'<span class="fp-more-t">{t} {ARROW}</span><span class="fp-more-m">{m.format(rate=rate)}</span></span></a>')
    return f'<div class="fp-more">{out}</div><!--/fp-more-->'


# ------------------------------------------------------------------ page CSS (per page, id rhythm_a-css)
SIDE_CSS = '''
/* one real photo beside the questions */
.fp-side{margin:0; min-width:0}
.fp-side img{display:block; width:100%; height:auto; aspect-ratio:16 / 9; object-fit:cover; border-radius:18px}
.fp-side figcaption{margin:0; padding:9px 2px 0; font:400 13.5px/1.4 "Figtree",system-ui,sans-serif; color:var(--fp-side-cap,#4A5F63)}
'''

PAGE_CSS = {
'soundscape': SIDE_CSS + '''
#view-soundscape .ssd-more .fp-more{--fm-card:var(--dusk-3); --fm-ink:var(--sand); --fm-soft:rgba(251,247,225,.82); --fm-accent:var(--peach); --fm-focus:var(--sand); --fm-shadow:rgba(20,6,2,.4); --fm-head:var(--ss-head); margin-top:30px}
#view-soundscape .ssd-more .fp-more-card:hover{background:#57291a}
#view-soundscape .ssd-faq .fp-side{--fp-side-cap:var(--dusk); margin-top:22px}
#view-soundscape .ssd-faq .fp-side img{filter:sepia(.14) saturate(.97)}
@media (min-width:901px){ #view-soundscape .ssd-faq .fp-side{margin-top:26px} #view-soundscape .ssd-faq .fp-side img{aspect-ratio:4 / 3} }
''',
'spa': SIDE_CSS + '''
#view-spa #spa-faq .fp-side{margin:0 0 24px}
@media (min-width:1000px){
  #view-spa #spa-faq .fp-side{grid-column:1; grid-row:2; margin:34px 0 0}
  #view-spa #spa-faq .fp-side img{aspect-ratio:4 / 5}
}
''',
'day-pass': SIDE_CSS + '''
/* Your day, in pictures: a masonry (the look of "A look around" on the home page), captions kept on the photos */
#view-daypass #dp-gallery .pz-head{margin-bottom:26px}
#view-daypass .dp-pin{--u:7.7vw; --g:8px; display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); grid-auto-rows:var(--u); gap:var(--g); margin:0; padding:0; list-style:none}
#view-daypass .dp-pin-i{position:relative; min-width:0; margin:0; border-radius:12px; overflow:hidden; background:rgba(22,52,58,.1)}
#view-daypass .dp-pin-i figure{margin:0; height:100%}
#view-daypass .dp-pin-i img{display:block; width:100%; height:100%; object-fit:cover; transition:transform .5s ease}
#view-daypass .dp-pin-i:hover img{transform:scale(1.03)}
#view-daypass .dp-pin-i::after{content:""; position:absolute; inset:0; pointer-events:none; background:linear-gradient(180deg,rgba(10,44,50,0) 58%,rgba(10,44,50,.8) 100%)}
#view-daypass .dp-pin-i figcaption{position:absolute; left:0; right:0; bottom:0; z-index:1; margin:0; padding:10px 11px 11px; font:400 14px/1.22 var(--display); color:#fff; text-wrap:balance}
/* phone: two columns, 24 rows each (left 6+5+4+5+4, right 6+7+6+5) */
#view-daypass .dp-pin-i:nth-child(1){grid-area:1 / 1 / span 6 / auto}
#view-daypass .dp-pin-i:nth-child(3){grid-area:7 / 1 / span 5 / auto}
#view-daypass .dp-pin-i:nth-child(5){grid-area:12 / 1 / span 4 / auto}
#view-daypass .dp-pin-i:nth-child(7){grid-area:16 / 1 / span 5 / auto}
#view-daypass .dp-pin-i:nth-child(9){grid-area:21 / 1 / span 4 / auto}
#view-daypass .dp-pin-i:nth-child(2){grid-area:1 / 2 / span 6 / auto}
#view-daypass .dp-pin-i:nth-child(4){grid-area:7 / 2 / span 7 / auto}
#view-daypass .dp-pin-i:nth-child(6){grid-area:14 / 2 / span 6 / auto}
#view-daypass .dp-pin-i:nth-child(8){grid-area:20 / 2 / span 5 / auto}
#view-daypass .dp-pin-i:nth-child(5) img{object-position:50% 46%}
#view-daypass .dp-pin-i:nth-child(7) img{object-position:50% 62%}
#view-daypass .dp-pin-i:nth-child(8) img{object-position:50% 40%}
#view-daypass .dp-pin-i:nth-child(9) img{object-position:50% 34%}
@media (min-width:700px){
  /* three columns, 18 rows each (7+6+5, 5+7+6, 6+5+7) */
  #view-daypass .dp-pin{--u:5.2vw; --g:12px; grid-template-columns:repeat(3,minmax(0,1fr))}
  #view-daypass .dp-pin-i{border-radius:14px}
  #view-daypass .dp-pin-i figcaption{padding:14px 15px 14px; font-size:16.5px}
  #view-daypass .dp-pin-i:nth-child(1){grid-area:1 / 1 / span 7 / auto}
  #view-daypass .dp-pin-i:nth-child(4){grid-area:8 / 1 / span 6 / auto}
  #view-daypass .dp-pin-i:nth-child(7){grid-area:14 / 1 / span 5 / auto}
  #view-daypass .dp-pin-i:nth-child(2){grid-area:1 / 2 / span 5 / auto}
  #view-daypass .dp-pin-i:nth-child(5){grid-area:6 / 2 / span 7 / auto}
  #view-daypass .dp-pin-i:nth-child(8){grid-area:13 / 2 / span 6 / auto}
  #view-daypass .dp-pin-i:nth-child(3){grid-area:1 / 3 / span 6 / auto}
  #view-daypass .dp-pin-i:nth-child(6){grid-area:7 / 3 / span 5 / auto}
  #view-daypass .dp-pin-i:nth-child(9){grid-area:12 / 3 / span 7 / auto}
}
@media (min-width:900px){ #view-daypass #dp-gallery .pz-head{margin-bottom:38px} }
@media (min-width:1100px){
  /* four columns, 12 rows each (7+5, 5+7, 6+6, 4+4+4) */
  #view-daypass .dp-pin{--u:clamp(46px,3.9vw,56px); --g:14px; grid-template-columns:repeat(4,minmax(0,1fr))}
  #view-daypass .dp-pin-i figcaption{font-size:17.5px; padding:16px 17px 16px}
  #view-daypass .dp-pin-i:nth-child(1){grid-area:1 / 1 / span 7 / auto}
  #view-daypass .dp-pin-i:nth-child(5){grid-area:8 / 1 / span 5 / auto}
  #view-daypass .dp-pin-i:nth-child(2){grid-area:1 / 2 / span 5 / auto}
  #view-daypass .dp-pin-i:nth-child(4){grid-area:6 / 2 / span 7 / auto}
  #view-daypass .dp-pin-i:nth-child(3){grid-area:1 / 3 / span 6 / auto}
  #view-daypass .dp-pin-i:nth-child(6){grid-area:7 / 3 / span 6 / auto}
  #view-daypass .dp-pin-i:nth-child(7){grid-area:1 / 4 / span 4 / auto}
  #view-daypass .dp-pin-i:nth-child(8){grid-area:5 / 4 / span 4 / auto}
  #view-daypass .dp-pin-i:nth-child(9){grid-area:9 / 4 / span 4 / auto}
}
@media (prefers-reduced-motion:reduce){ #view-daypass .dp-pin-i img{transition:none} #view-daypass .dp-pin-i:hover img{transform:none} }
#view-daypass #dp-faq .fp-side{margin:0 0 24px}
@media (min-width:1000px){
  #view-daypass #dp-faq .fp-side{grid-column:1; grid-row:2; margin:34px 0 0}
  #view-daypass #dp-faq .fp-side img{aspect-ratio:4 / 3}
}
''',
'dining': SIDE_CSS + '''
/* From our kitchen keeps its zigzag; in its new place (reviews are Shell, Good to know is Sand) it sits on Ocean */
#view-dining #dn-gallery{background:var(--ocean) url(/img/d-dining-waves-ocean.webp) center/cover no-repeat; color:#fff}
#view-dining #dn-gallery .label{color:var(--seafoam)}
#view-dining #dn-gallery .gal-head .count{color:rgba(255,255,255,.86)}
#view-dining #dn-gallery .shot-card figcaption{color:rgba(255,255,255,.88)}
#view-dining #dn-faq .fp-side{margin:0 0 24px}
@media (min-width:1000px){
  #view-dining #dn-faq .faq{grid-row:1 / span 4}
  #view-dining #dn-faq .fp-side{grid-column:1; grid-row:3; margin:26px 0 0}
  #view-dining #dn-faq .fp-side img{aspect-ratio:4 / 5}
}
''',
}


# ------------------------------------------------------------------ helpers
def section(h, sid):
    """(start, end) of the whole <section id=sid>…</section> (no nested sections inside)."""
    m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % re.escape(sid), h, flags=re.S)
    return (m.start(), m.end()) if m else None


def photos_of(sec):
    """Every photo of a gallery section, old markup, film strip or masonry: [(src, alt, caption)]."""
    return re.findall(r'<img src="([^"]+)" alt="([^"]*)"[^>]*>\s*<figcaption>(.*?)</figcaption>', sec, flags=re.S)


def figures(ph):
    return ''.join(f'<figure class="shot-card"><img src="{s}" alt="{a}" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure>'
                   for s, a, c in ph)


def rebuild(h, sid, make, what, expect):
    """Rebuild section sid from its photos (whatever form it has now). make(photos) -> the inside of the section."""
    s = section(h, sid)
    if not s:
        log.append(f'    !! NOT FOUND: section #{sid}'); return h
    old = h[s[0]:s[1]]
    ph = photos_of(old)
    if len(ph) != expect:
        log.append(f'    !! gallery #{sid}: {len(ph)} photos found, {expect} expected (all {len(ph)} kept)')
    if not ph:
        return h
    new = re.match(r'<section\b[^>]*>', old).group(0) + make(ph) + '</section>'
    log.append(f'    gallery #{sid}: {what}, {len(ph)} photos' + (' (already done)' if new == old else ''))
    return h[:s[0]] + new + h[s[1]:]


def set_more(h, sid, cards):
    s = section(h, sid)
    if not s:
        log.append(f'    !! NOT FOUND: section #{sid}'); return h
    old = h[s[0]:s[1]]
    r = re.search(r'<span class="rate">.*?</span>', old, flags=re.S)
    if not r:
        log.append(f'    !! NOT FOUND: the room rate in #{sid}'); return h
    new_block = more(cards, r.group(0))
    new, k = re.subn(r'<div class="more-img">.*?</a></div>|<div class="fp-more">.*?<!--/fp-more-->', lambda m: new_block, old, count=1, flags=re.S)
    if not k:
        log.append(f'    !! NOT FOUND: the cards of #{sid}'); return h
    log.append(f'    Make more of it #{sid}: ' + ' · '.join(c[0] for c in cards) + (' (already done)' if new == old else ''))
    return h[:s[0]] + new + h[s[1]:]


def side_photo(src, alt, cap):
    return (f'<figure class="fp-side"><img src="/img/{src}" alt="{alt}" loading="lazy" decoding="async">'
            f'<figcaption>{cap}</figcaption></figure><!--/fp-side-->')


def set_side(h, sid, anchor_pat, fig, where='after'):
    """Put the side photo into section sid, right after (or before) the first match of anchor_pat."""
    s = section(h, sid)
    if not s:
        log.append(f'    !! NOT FOUND: section #{sid}'); return h
    old = h[s[0]:s[1]]
    cur = re.sub(r'<figure class="fp-side">.*?<!--/fp-side-->', '', old, flags=re.S)
    m = re.search(anchor_pat, cur, flags=re.S)
    if not m:
        log.append(f'    !! NOT FOUND: the place for the photo in #{sid}'); return h
    at = m.end() if where == 'after' else m.start()
    new = cur[:at] + fig + cur[at:]
    log.append(f'    photo beside the questions #{sid}' + (' (already done)' if new == old else ''))
    return h[:s[0]] + new + h[s[1]:]


def assets(h, page):
    # the film strip of the first pass (fp-strip-*) goes out everywhere
    for pat in (r'<style id="fp-strip-css">.*?</style>\n?', r'<style id="fp-more-css">.*?</style>\n?',
                r'<style id="%s-css">.*?</style>\n?' % SID, r'<script id="fp-strip-js">.*?</script>\n?'):
        h = re.sub(pat, '', h, flags=re.S)
    css = MORE_CSS + '\n' + f'<style id="{SID}-css">{PAGE_CSS[page]}</style>\n'
    if '</head>' not in h:
        log.append('    !! NOT FOUND: </head>'); return h
    return h.replace('</head>', css + '</head>', 1)


# ------------------------------------------------------------------ pages
def soundscape(h):
    # 1. the gallery: the six arches as designed (design_soundscape.py markup), down between "Two ways to come" and the early-list band
    h = rebuild(h, 'ss-gallery', lambda ph: (
        '<div class="ssd-w"><div class="ssd-gal-in"><div class="gal-head"><h2 class="ssd-h2" id="ss-gallery-h">The <i>feeling</i></h2>'
        f'<span class="count" aria-live="polite">1 / {len(ph)}</span></div><div class="swipe gal-row" data-count>{figures(ph)}</div></div></div>'),
        'six arches', 6)
    g = section(h, 'ss-gallery')
    if g:
        gal = h[g[0]:g[1]]
        h = h[:g[0]] + h[g[1]:]
        h = h.replace('<!--ssd:gal-->', '').replace('<!--/ssd:gal-->', '')
        e = re.search(r'<section\b[^>]*\bid="ss-join-end"', h)
        p = section(h, 'ss-passes')
        if e and p and p[1] <= e.start():
            # the markers stay around it: design_soundscape.py lifts whatever is between them out of the blocks it rebuilds
            h = h[:e.start()] + '<!--ssd:gal-->' + gal + '<!--/ssd:gal-->' + h[e.start():]
            log.append('    order: arches -> two ways to come -> gallery -> early-list band')
        else:
            f = re.search(r'<section\b[^>]*\bid="ss-faq"', h)
            at = f.start() if f else g[0]
            h = h[:at] + '<!--ssd:gal-->' + gal + '<!--/ssd:gal-->' + h[at:]
            log.append('    !! NOT FOUND: #ss-passes before #ss-join-end (the gallery is kept before the questions)')
    # 2. a photo under Doctor Bird, beside the questions
    h = set_side(h, 'ss-faq', r'<div class="bird-door">.*?</button></div>',
                 side_photo('place-wide.webp', 'Negril FootePrints Hotel from above: the rooftops, the pool and Seven Mile Beach',
                            'Negril FootePrints Hotel, on Seven Mile Beach'))
    # 3. Make more of it
    h = set_more(h, 'ss-more', [('stay', 'soundscape-to-stay', None), ('dining', 'more-soundscape-dining', None), ('spa', 'soundscape-to-spa', None)])
    return h


def spa(h):
    h = set_side(h, 'spa-faq', r'<!--/pz-h:spf-h-->',
                 side_photo('g05.webp', 'The hotel’s wave sign by the pool, with the sea just beyond', 'A few steps from the sea'))
    h = set_more(h, 'spa-more', [('stay', 'spa-to-stay', None), ('daypass', 'spa-to-daypass', None), ('dining', 'spa-to-dining', None)])
    return h


def daypass(h):
    # the closing <!--/pz-h:dpg-h--> stays right after the pz-head: design_daypass.py searches from a pz-head to the next such comment
    h = rebuild(h, 'dp-gallery', lambda ph: (
        '<div class="wrap block dp-w"><div class="pz-head"><p class="pz-eb">Gallery</p><h2 class="pz-h2" id="dpg-h">Your day, <em>in pictures</em></h2></div><!--/pz-h:dpg-h-->'
        '<ul class="dp-pin" aria-label="Photos: a day with the Day Pass">' +
        ''.join(f'<li class="dp-pin-i"><figure><img src="{s}" alt="{a}" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure></li>' for s, a, c in ph) +
        '</ul><!--/dp-pin--></div>'), 'masonry', 9)
    h = set_side(h, 'dp-faq', r'<!--/pz-h:dpf-h-->',
                 side_photo('place-wide.webp', 'Negril FootePrints Hotel from above: the rooftops, the pool and Seven Mile Beach',
                            'The pool and the beach, from above'))
    h = set_more(h, 'dp-more', [('stay', 'daypass-to-stay', None), ('dining', 'daypass-to-dining', None), ('spa', 'daypass-to-spa', None)])
    return h


def dining(h):
    # 1. the gallery: the zigzag as designed (design_dining.py markup), down between the reviews and "Good to know"
    h = rebuild(h, 'dn-gallery', lambda ph: (
        '<div class="wrap block dp-w"><div class="gal-head"><h2 class="label" id="dn-gallery-h">From our kitchen</h2>'
        f'<span class="count" aria-live="polite">1 / {len(ph)}</span></div><div class="swipe gal-row" data-count>{figures(ph)}</div></div>'),
        'zigzag', 7)
    g = section(h, 'dn-gallery')
    if g:
        gal = h[g[0]:g[1]]
        rest = h[:g[0]] + h[g[1]:]
        r = section(rest, 'dn-reviews')
        if r:
            h = rest[:r[1]] + gal + rest[r[1]:]
            log.append('    order: two sides -> hours -> menus -> reviews -> gallery -> good to know')
        else:
            log.append('    !! NOT FOUND: section #dn-reviews (the gallery stays where it was)')
    # the on-page nav follows the new order
    a = re.search(r'<a href="#dn-gallery"[^>]*>Gallery</a>', h)
    if a:
        link = a.group(0)
        t = h[:a.start()] + h[a.end():]
        b = re.search(r'<a href="#dn-reviews"[^>]*>Reviews</a>', t)
        if b:
            h = t[:b.end()] + link + t[b.end():]
        else:
            log.append('    !! NOT FOUND: the Reviews link of the on-page nav')
    else:
        log.append('    !! NOT FOUND: the Gallery link of the on-page nav')
    # 2. a photo beside the questions (laptop: under Doctor Bird)
    h = set_side(h, 'dn-faq', r'<!--/pz-h:dn-faq-h-->', side_photo('on-bonfire.webp', 'A bonfire on the beach at night',
                 'Saturday bonfire on the beach, 7 PM'))
    # 3. Make more of it
    h = set_more(h, 'dn-more', [('stay', 'dining-to-stay', None), ('daypass', 'dining-to-daypass', None),
                                ('celebrations', 'dining-to-private-dinner', '/celebrations/#ev-dinner')])
    return h


PAGES = [('soundscape', soundscape), ('spa', spa), ('day-pass', daypass), ('dining', dining)]


def main():
    for page, fn in PAGES:
        f = PUB / page / 'index.html'
        log.append(f'{page}/index.html')
        if not f.exists():
            log.append('    !! NOT FOUND: the page'); continue
        old = f.read_text(encoding='utf-8')
        new = assets(fn(old), page)
        if new != old:
            f.write_text(new, encoding='utf-8'); log.append('    written')
        else:
            log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
