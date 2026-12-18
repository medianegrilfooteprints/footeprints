#!/usr/bin/env python3
"""Page rhythm and "Make more of it", part B (Karina's decision 27, 18 Dec 2026).
Pages: celebrations, retreats, work-with-us, all-inclusive, airport-transfer. Re-runnable: a second run changes nothing.
Runs at the END of the chain, after rhythm_a.py:
  ... -> design_sitewide -> fix_round2 -> fix_round3 -> feature_dates -> rhythm_a -> rhythm_b
  python3 build/rhythm_b.py
Always re-run it after any earlier script: design_celebrations drops the "Make more of it" section, design_work puts
the gallery back above "Get to know us", design_plan_transfer drops the photo band and the photo beside the questions.
On pages already treated design_plan_transfer prints "NOT FOUND: the links of #ai-more / #tr-more" (expected).

The cards (fp-more-css) are the SAME BYTES as in rhythm_a.py (reference copy: "fp-more — эталон Make more of it.html");
main() checks it. Galleries are NOT touched: by the owner's decision (18 Dec) every page keeps its own gallery design.

What it does
  1. MAKE MORE OF IT: three cards, one canonical photo and text per destination.
       celebrations      Stay · Dining · Retreats          (new section, before the contacts)
       retreats          Stay · Celebrations · Dining
       work-with-us      Stay · Dining · Day Pass          ("Get to know us", now on Sand)
       all-inclusive     Stay · Dining · Airport transfer
       airport-transfer  Stay · All-Inclusive Plan · Dining
  2. RHYTHM
       work-with-us   the gallery (its own design) moves up between "Create with us" and "Partner with us"
                      (it was right above the cards: two rows of photos one after another)
       all-inclusive  a photo band between the price and "Three ways to add the plan"; a photo beside the questions
  3. The review by Philip P is dated April 2026 (checked at Tripadvisor), wherever it stands on these pages.
"""
import pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'rhythm_b'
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


# ------------------------------------------------------------------ one real photo beside the questions
SIDE_CSS = '''
/* one real photo beside the questions */
.fp-side{margin:0; min-width:0}
.fp-side img{display:block; width:100%; height:auto; aspect-ratio:16 / 9; object-fit:cover; border-radius:18px}
.fp-side figcaption{margin:0; padding:9px 2px 0; font:400 13.5px/1.4 "Figtree",system-ui,sans-serif; color:var(--fp-side-cap,#4A5F63)}
'''


# ------------------------------------------------------------------ helpers
def section(h, sid):
    """(start, end) of the whole <section id=sid>…</section> (no nested sections inside)."""
    m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % re.escape(sid), h, flags=re.S)
    return (m.start(), m.end()) if m else None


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



# ------------------------------------------------------------------ page CSS (per page, id rhythm_b-css)
DARK_MORE = ('--fm-card:rgba(255,255,255,.09); --fm-ink:#fff; --fm-soft:rgba(255,255,255,.86); --fm-accent:var(--seafoam); '
             '--fm-focus:var(--seafoam); --fm-shadow:rgba(4,22,26,.45)')

PAGE_CSS = {
'celebrations': '''
#view-events #ev-more{background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat; color:#fff}
#view-events #ev-more .rb-more-h{display:grid; gap:12px; margin:0 0 26px}
#view-events #ev-more .dce-eb{color:var(--seafoam)}
#view-events #ev-more .dce-h2{color:#fff; margin:0}
#view-events #ev-more .fp-more{''' + DARK_MORE + '''}
#view-events #ev-more .fp-more-card:hover{background:rgba(255,255,255,.14)}
@media (min-width:900px){ #view-events #ev-more .rb-more-h{margin-bottom:34px} }
''',
'retreats': '''
#view-retreats #rt-more .fp-more{''' + DARK_MORE + '''; margin-top:26px}
#view-retreats #rt-more .fp-more-card:hover{background:rgba(255,255,255,.14)}
''',
'work-with-us': '''
#view-work #wk-more{background:var(--sand); color:var(--ink)}
#view-work #wk-more .label{color:var(--seafoam-ink)}
#view-work #wk-more .fp-more{margin-top:18px}
''',
'all-inclusive': SIDE_CSS + '''
/* a photo band between the price and "Three ways to add the plan" */
.dpt .rb-band{position:relative; margin:0; background:var(--ocean-deep); overflow:hidden}
.dpt .rb-band img{display:block; width:100%; height:240px; object-fit:cover; object-position:50% 58%}
.dpt .rb-band figcaption{position:absolute; inset:auto 0 0 0; margin:0; padding:56px 20px 16px; background:linear-gradient(rgba(10,44,50,0), rgba(10,44,50,.82)); color:#fff; font:400 14.5px/1.4 "Figtree",system-ui,sans-serif}
.dpt .rb-band figcaption span{display:block; max-width:1136px; margin:0 auto}
@media (min-width:700px){ .dpt .rb-band img{height:340px} .dpt .rb-band figcaption{padding:70px 32px 20px; font-size:15px} }
@media (min-width:1200px){ .dpt .rb-band img{height:420px} }
.dpt #ai-more .fp-more{--fm-card:var(--sand)}
.dpt #ai-more .fp-more-card:hover{background:#e6e0d4}
.dpt #ai-faq .fp-side{margin:22px 0 0}
.dpt #ai-faq .fp-side img{object-position:50% 62%}
@media (min-width:900px){ .dpt #ai-faq .fp-side{margin-top:28px} .dpt #ai-faq .fp-side img{aspect-ratio:4 / 3; object-position:50% 70%} }
''',
'airport-transfer': '''
''',
}


def page_rate(h):
    """The live room rate span exactly as this page already has it (the site script fills every .rate)."""
    r = re.search(r'<span class="rate">[^<]*</span>', h)
    if r: return r.group(0)
    # celebrations has it only in the site menu's room list (<b class="rate" data-t="1">, the lowest rate): same fallback text
    r = re.search(r'<b class="rate" data-t="1">([^<]*)</b>', h)
    return f'<span class="rate">{r.group(1)}</span>' if r else None


def more_cards(h, sid, cards):
    """Replace the cards of an existing "Make more of it" section (old .more-img or .fp-more)."""
    s = section(h, sid)
    if not s:
        log.append(f'    !! NOT FOUND: section #{sid}'); return h
    old = h[s[0]:s[1]]
    r = re.search(r'<span class="rate">[^<]*</span>', old)
    rate = r.group(0) if r else page_rate(h)
    if not rate:
        log.append(f'    !! NOT FOUND: the room rate for #{sid}'); return h
    block = more(cards, rate)
    new, k = re.subn(r'<div class="more-img">.*?</a></div>|<div class="fp-more">.*?<!--/fp-more-->', lambda m: block, old, count=1, flags=re.S)
    if not k:
        log.append(f'    !! NOT FOUND: the cards of #{sid}'); return h
    log.append(f'    Make more of it #{sid}: ' + ' · '.join(c[0] for c in cards) + (' (already done)' if new == old else ''))
    return h[:s[0]] + new + h[s[1]:]


def put(h, name, html, before_pat):
    """Our own block <!--rb:name-->…<!--/rb:name-->: taken out wherever it is, put back right before before_pat."""
    cur = re.sub(r'<!--rb:%s-->.*?<!--/rb:%s-->' % (name, name), '', h, flags=re.S)
    m = re.search(before_pat, cur)
    if not m:
        log.append(f'    !! NOT FOUND: the place for {name}'); return h
    new = cur[:m.start()] + f'<!--rb:{name}-->' + html + f'<!--/rb:{name}-->' + cur[m.start():]
    log.append(f'    {name} in place' + (' (already done)' if new == h else ''))
    return new


def philip(h):
    new, k = re.subn(r'(<b>Philip P[^<]*</b><span>[^<]*?)May 2026', r'\g<1>April 2026', h)
    if k: log.append(f'    review by Philip P: May 2026 -> April 2026 ({k})')
    return new


def assets_b(h, page):
    for pat in (r'<style id="fp-more-css">.*?</style>\n?', r'<style id="%s-css">.*?</style>\n?' % SID):
        h = re.sub(pat, '', h, flags=re.S)
    css = MORE_CSS + '\n' + f'<style id="{SID}-css">{PAGE_CSS[page]}</style>\n'
    if '</head>' not in h:
        log.append('    !! NOT FOUND: </head>'); return h
    return h.replace('</head>', css + '</head>', 1)


# ------------------------------------------------------------------ pages
def celebrations(h):
    # Make more of it: a new section between the questions and the contacts (design_celebrations.py drops it on a re-run)
    rate = page_rate(h)
    if not rate:
        log.append('    !! NOT FOUND: the room rate on the page (Make more of it not added)'); return h
    cards = [('stay', 'more-celebrations-stay', None), ('dining', 'more-celebrations-dining', None), ('retreats', 'more-celebrations-retreats', None)]
    sec = ('<section class="band dark" id="ev-more" aria-labelledby="ev-more-h"><div class="wrap block dp-w">'
           '<div class="rb-more-h"><p class="dce-eb">Negril FootePrints Hotel</p>'
           '<h2 class="dce-h2" id="ev-more-h">Make more <em class="dce-u">of it</em></h2></div>'
           + more(cards, rate) + '</div></section>')
    h = put(h, 'ev-more', sec, r'<section\b[^>]*\bid="ev-contacts"')
    log.append('    Make more of it #ev-more: stay · dining · retreats')
    return h


def retreats(h):
    h = more_cards(h, 'rt-more', [('stay', 'retreats-to-stay', None), ('celebrations', 'retreats-to-events', None),
                                  ('dining', 'more-retreats-dining', None)])
    return h


def work(h):
    # the gallery (in its own design) moves up, between "Create with us" and "Partner with us"
    g = section(h, 'wk-gallery')
    if g:
        gal = h[g[0]:g[1]]
        rest = h[:g[0]] + h[g[1]:]
        c = section(rest, 'wk-creators')
        if c:
            h = rest[:c[1]] + gal + rest[c[1]:]
            log.append('    order: doors -> creators -> gallery -> press -> team -> careers -> get to know us -> contacts')
        else:
            log.append('    !! NOT FOUND: section #wk-creators (the gallery stays where it was)')
    # the on-page nav follows the new order
    a = re.search(r'<a href="#wk-gallery"[^>]*>Gallery</a>', h)
    if a:
        link = a.group(0)
        t = h[:a.start()] + h[a.end():]
        b = re.search(r'<a href="#wk-creators"[^>]*>.*?</a>', t)
        if b:
            h = t[:b.end()] + link + t[b.end():]
        else:
            log.append('    !! NOT FOUND: the Creators link of the on-page nav')
    else:
        log.append('    !! NOT FOUND: the Gallery link of the on-page nav')
    h = more_cards(h, 'wk-more', [('stay', 'work-to-stay', None), ('dining', 'work-to-dining', None), ('daypass', 'work-to-daypass', None)])
    return h


def allinclusive(h):
    band = ('<figure class="rb-band" id="ai-band"><img src="/img/d-dining-blushys.webp" '
            'alt="A table under the roof at Blushy’s Bar &amp; Grill, with the pool and the sea behind it" '
            'width="1440" height="960" loading="lazy" decoding="async">'
            '<figcaption><span>Blushy’s Bar &amp; Grill: breakfast and lunch on the plan</span></figcaption></figure>')
    h = put(h, 'ai-band', band, r'<section\b[^>]*\bid="ai-add"')
    h = set_side(h, 'ai-faq', r'<p class="fc-mail">.*?</p>',
                 side_photo('poolfruit.webp', 'Two guests with drinks by the pool', 'By the pool at Negril FootePrints Hotel'))
    h = more_cards(h, 'ai-more', [('stay', 'ai-to-stay', None), ('dining', 'ai-to-dining', None), ('transfer', 'ai-to-transfer', None)])
    return h


AI_LINE = DEST['allinclusive'][3]
AI_NOTE = AI_LINE + '. We’re a boutique hotel, not an all-inclusive resort.'


def transfer(h):
    h = more_cards(h, 'tr-more', [('stay', 'tr-to-stay', None), ('allinclusive', 'tr-to-ai', None), ('dining', 'tr-to-dining', None)])
    # brand rule: wherever the plan is mentioned, say the hotel is not an all-inclusive resort (the page says it nowhere else)
    s = section(h, 'tr-more')
    if s:
        sec = h[s[0]:s[1]]
        a, b = f'<span class="fp-more-m">{AI_LINE}</span>', f'<span class="fp-more-m">{AI_NOTE}</span>'
        if a in sec:
            h = h[:s[0]] + sec.replace(a, b, 1) + h[s[1]:]; log.append('    All-Inclusive Plan card: "not an all-inclusive resort" added')
        else:
            log.append('    !! NOT FOUND: the All-Inclusive Plan card of #tr-more')
    return h


PAGES = [('celebrations', celebrations), ('retreats', retreats), ('work-with-us', work),
         ('all-inclusive', allinclusive), ('airport-transfer', transfer)]


def same_as_a():
    """The shared blocks must be the same bytes as in rhythm_a.py."""
    try:
        import importlib.util
        sp = importlib.util.spec_from_file_location('rhythm_a', pathlib.Path(__file__).with_name('rhythm_a.py'))
        a = importlib.util.module_from_spec(sp); sp.loader.exec_module(a)
    except Exception as e:
        log.append(f'shared blocks: rhythm_a.py not read ({e})'); return
    bad = [n for n in ('MORE_CSS', 'DEST', 'ARROW') if getattr(a, n, None) != globals()[n]]
    log.append('shared blocks: ' + ('!! DIFFER from rhythm_a.py: ' + ', '.join(bad) if bad else 'the same as in rhythm_a.py'))


def main():
    same_as_a()
    for page, fn in PAGES:
        f = PUB / page / 'index.html'
        log.append(f'{page}/index.html')
        if not f.exists():
            log.append('    !! NOT FOUND: the page'); continue
        old = f.read_text(encoding='utf-8')
        new = assets_b(philip(fn(old)), page)
        if new != old:
            f.write_text(new, encoding='utf-8'); log.append('    written')
        else:
            log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
