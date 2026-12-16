#!/usr/bin/env python3
"""Celebrations, Retreats, Work with us, Privacy policy: the fixes of audit report D, 16 Dec 2026.
Re-runnable: the output is the same on every run.
Run order: make_kids.py -> home_edits.py -> launch_links.py -> audit_fixes.py -> fix_events_work_privacy.py -> menu_sync.py
Touches only public/celebrations, public/retreats, public/work-with-us and public/privacy-policy (index.html).
Facts follow the hotel passport (00 Опорные файлы/01 Паспорт отеля.md) and Karina's answers of 15 Dec 2026.
Usage: python3 build/fix_events_work_privacy.py
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public'
NAME = 'fix_events_work_privacy'
log = []
VIEW_END = '<dialog class="sheet spa-sheet" id="ord-sheet"'   # the page's own content ends where the shared windows start

CSS = r'''<style id="fix_events_work_privacy-css">
/* audit report D (16 Dec 2026) */
/* block titles are h2 now; the small rubric above them is plain text */
.ch-head h2{margin:0; font-family:var(--display); font-weight:400; font-size:30px; line-height:1.1}
.band:not(.dark) .ch-head h2{color:#fff}
@media (min-width:760px){ .ch-head h2{font-size:36px} }
/* the line under a main button */
.fxd-note{margin:10px 0 0; font-size:13.5px; line-height:1.5; text-align:center; color:var(--on-dark-soft)}
.band:not(.dark) .fxd-note{color:var(--ink-soft)}
.fxd-fine{margin-top:10px}
/* phones in full international format, also on a phone screen */
.dp .c-more .cm-p{display:inline}
@media (max-width:599px){
  .dp .c-more .cm-row{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .dp .c-more .cm-row a:nth-child(3){grid-column:1 / -1}
}
/* Celebrations: wedding packages one under another on a phone, each opens on a tap */
.fxd-pk{display:none}
@media (max-width:899px){
  #ev-wed .pkgs{grid-auto-flow:row; grid-auto-columns:auto; overflow:visible; scroll-snap-type:none; padding-bottom:0}
  .fxd-js #ev-wed .pkg-hint{display:block}
  #ev-wed .pkg-hint{display:none}
  .fxd-js #ev-wed .fxd-pk{display:flex; align-items:center; justify-content:space-between; gap:10px; width:100%; min-height:44px; padding:0 14px; border:1px solid rgba(12,74,63,.3); border-radius:var(--r-btn,12px); background:#fff; color:var(--ink); font:inherit; font-weight:600; font-size:14.5px; cursor:pointer}
  .fxd-pk i{flex:none; width:9px; height:9px; margin-top:-4px; border:solid var(--seafoam-ink); border-width:0 1.8px 1.8px 0; transform:rotate(45deg); transition:transform .2s ease}
  .pkg.is-open .fxd-pk i{margin-top:4px; transform:rotate(-135deg)}
  .fxd-js #ev-wed .pkg:not(.is-open) .offer{display:none}
  #ev-wed .pkg-p{margin-bottom:0}
}
#ev-wed .pkgs + .fine{margin-top:12px}
#ev-contacts .dp-ask{margin-top:14px; background:var(--sand)}
/* Retreats */
@media (min-width:720px){ #view-retreats > .sec-hero img{object-position:50% 100%} }
#rt-groups .dp-ask{margin-top:14px}
#rt-groups .dp-ask .ask-t{display:grid; gap:6px}
#rt-groups .dp-ask .ask-t span{font-size:15px; line-height:1.55}
#rt-groups .dp-ask .btn{white-space:nowrap}
@media (min-width:900px){
  #rt-reviews .rev-row > *{flex-basis:calc((100% - 10px) / 2)}
  #rt-reviews .swipe-hint, #rt-reviews .gal-head .count{visibility:hidden}
}
/* Work with us */
#wk-creators .wk-cta .btn{flex:1 1 auto}
#wk-careers .wk-note + .wk-note{margin-top:8px}
#wk-contacts .cgrid.dpc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
#wk-contacts .cgrid.dpc .cc{grid-column:1 / -1; order:0}
#wk-contacts .cgrid.dpc .cc b{overflow-wrap:normal; word-break:normal; white-space:nowrap}
#wk-contacts .cgrid.dpc a[href^="mailto:media"]{order:1}
#wk-contacts .cgrid.dpc .fxd-ta{order:2}
#wk-contacts .cgrid.dpc button.cc{order:3}
#wk-contacts .cgrid.dpc a[href^="tel"]{order:4; grid-column:auto}
#wk-contacts .cgrid.dpc a[href^="https://wa.me"]{order:5; grid-column:auto}
@media (max-width:399px){ #wk-contacts .cgrid.dpc .cc b{font-size:14.5px} }
@media (min-width:720px){
  #wk-contacts .cgrid.dpc{grid-template-columns:repeat(6,minmax(0,1fr))}
  #wk-contacts .cgrid.dpc .cc{grid-column:1 / -1}
  /* the floating bar stays compact on a laptop */
  #ev-bar button, #rt-bar button{flex:0 0 280px}
}
@media (min-width:900px){
  #wk-contacts .cgrid.dpc .cc{grid-column:span 3}
}
@media (min-width:720px){
  #wk-contacts .cgrid.dpc button.cc, #wk-contacts .cgrid.dpc a[href^="tel"], #wk-contacts .cgrid.dpc a[href^="https://wa.me"]{grid-column:span 2}
}
</style>'''

JS = ('<script id="fix_events_work_privacy-js">(function(){document.documentElement.classList.add("fxd-js");'
      'document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".fxd-pk");if(!b)return;'
      'var p=b.closest(".pkg");if(!p)return;var on=p.classList.toggle("is-open");b.setAttribute("aria-expanded",on?"true":"false");});})();</script>')


# ---------------------------------------------------------------- helpers
def rep(html, old, new, name):
    """Replace old with new everywhere; quiet when it is already done."""
    assert old not in new, f'{name}: the old text sits inside the new one, the replacement would repeat'
    if old in html:
        log.append(f'    {name}: {html.count(old)}')
        return html.replace(old, new)
    if new not in html:
        log.append(f'    !! NOT FOUND: {name}')
    return html


def cut(html, old, name, moved_to=None):
    """Take a piece out (it is placed somewhere else by the next step)."""
    if old in html:
        log.append(f'    {name}: taken out to move')
        return html.replace(old, '')
    if moved_to is not None and moved_to not in html:
        log.append(f'    !! NOT FOUND: {name}')
    return html


def block(name, inner):
    return f'<!--fxd:{name}-->{inner}<!--/fxd:{name}-->'


def unblock(html, name):
    return re.sub(rf'<!--fxd:{re.escape(name)}-->.*?<!--/fxd:{re.escape(name)}-->', '', html, flags=re.S)


def put(html, name, inner, after=None, before=None, after_re=None):
    """Insert a marked block next to a stable anchor; the old copy of the block is removed first."""
    html = unblock(html, name)
    b = block(name, inner)
    if after_re is not None:
        m = re.search(after_re, html, flags=re.S)
        if not m:
            log.append(f'    !! NOT FOUND: anchor for {name}')
            return html
        log.append(f'    {name}: inserted')
        return html[:m.end()] + b + html[m.end():]
    anchor = after if after is not None else before
    i = html.find(anchor)
    if i < 0:
        log.append(f'    !! NOT FOUND: anchor for {name}')
        return html
    at = i + len(anchor) if after is not None else i
    log.append(f'    {name}: inserted')
    return html[:at] + b + html[at:]


def headings(html, ids):
    """Real block titles become h2; the small rubric above them becomes plain text."""
    for i in ids:
        pat = re.compile(rf'<h2 class="label" id="{i}">(.*?)</h2>', re.S)
        if pat.search(html):
            html = pat.sub(rf'<p class="label" id="{i}">\1</p>', html)
            log.append(f'    rubric {i}: h2 -> p')
        elif f'<p class="label" id="{i}">' not in html:
            log.append(f'    !! NOT FOUND: rubric {i}')
    n = len(re.findall(r'<div class="ch-t"><h3>', html))
    if n:
        html = re.sub(r'(<div class="ch-t">)<h3>(.*?)</h3>', r'\1<h2>\2</h2>', html, flags=re.S)
        log.append(f'    block titles h3 -> h2: {n}')
    elif '<div class="ch-t"><h2>' not in html:
        log.append('    !! NOT FOUND: block titles')
    return html


def phones(html):
    for a, b in (('<b>+1 855 822-3591</b>', '<b>+1 (855) 822-3591</b>'), ('<b>+1 718 785-0558</b>', '<b>+1 (718) 785-0558</b>')):
        html = rep(html, a, b, 'phone ' + b[3:-4])
    n = len(re.findall(r'<span class="cm-p">\+1 </span>876 ', html))
    if n:
        html = re.sub(r'(<span class="cm-p">\+1 </span>)876 ', r'\1(876) ', html)
        log.append(f'    local phones with (876): {n}')
    elif '<span class="cm-p">+1 </span>(876) ' not in html:
        log.append('    !! NOT FOUND: local phones')
    return html


def tripadvisor(html):
    n = html.count('TripAdvisor')
    if n:
        log.append(f'    Tripadvisor spelling: {n}')
    return html.replace('TripAdvisor', 'Tripadvisor')


def meta(html, title, og_title, desc=None):
    for pat, new, nm in ((r'<title>.*?</title>', f'<title>{title}</title>', 'title'),
                         (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{og_title}">', 'og:title')):
        m = re.search(pat, html, flags=re.S)
        if not m:
            log.append(f'    !! NOT FOUND: {nm}')
        elif m.group(0) != new:
            html = html[:m.start()] + new + html[m.end():]
            log.append(f'    {nm}')
    if desc:
        for pat, new, nm in ((r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', 'description'),
                             (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', 'og:description')):
            m = re.search(pat, html)
            if not m:
                log.append(f'    !! NOT FOUND: {nm}')
            elif m.group(0) != new:
                html = html[:m.start()] + new + html[m.end():]
                log.append(f'    {nm}')
    return html


def section(html, sid):
    """(start, end) of <section ... id="sid"> ... </section>; the bands hold no nested sections."""
    m = re.search(rf'<section class="[^"]*" id="{sid}"', html)
    if not m:
        return None
    e = html.find('</section>', m.start())
    return (m.start(), e + len('</section>')) if e > 0 else None


def move_before(html, sid, before_sid, name):
    a = section(html, sid)
    if not a:
        log.append(f'    !! NOT FOUND: section {sid}')
        return html
    piece = html[a[0]:a[1]]
    rest = html[:a[0]] + html[a[1]:]
    b = section(rest, before_sid)
    if not b:
        log.append(f'    !! NOT FOUND: section {before_sid}')
        return html
    out = rest[:b[0]] + piece + rest[b[0]:]
    if out != html:
        log.append(f'    {name}: moved')
    return out


# ---------------------------------------------------------------- Celebrations
def celebrations(v):
    # 2. photos: one shoot is no longer on every block
    v = rep(v, '<img src="/img/g08.webp" alt="A dinner table on the sand at sunset" loading="lazy" decoding="async"></div><div class="vc-x"><b>On the beach</b>',
            '<img src="/img/g04.webp" alt="Seven Mile Beach in front of the hotel" loading="lazy" decoding="async"></div><div class="vc-x"><b>On the beach</b>', '2 beach tile photo')
    v = rep(v, '<img src="/img/g10.webp" alt="The sun going down over Negril from the Skywalk"',
            '<img src="/img/on-goldenhour.webp" alt="Sofas on the Skywalk at sunset, above Seven Mile Beach"', '2 Skywalk tile photo')
    v = rep(v, '<img src="/img/wd-2.webp" alt="Long tables, flowers and candlelight" loading="lazy" decoding="async"><div class="ch-t">',
            '<img src="/img/hw-cover.webp" alt="Tables set under string lights in the courtyard at dusk" loading="lazy" decoding="async"><div class="ch-t">', '2 parties photo')
    # 4. Gatsby's: the full name (tables outside are confirmed by Karina, 15 Dec)
    v = rep(v, 'alt="Gatsby’s restaurant set for the evening" loading="lazy" decoding="async"></div><div class="vc-x"><b>Gatsby’s</b>',
            'alt="Gatsby’s Restaurant set for the evening" loading="lazy" decoding="async"></div><div class="vc-x"><b>Gatsby’s Restaurant</b>', '4 Gatsby’s Restaurant')
    # 7. reply time and the coordinator next to the main buttons
    v = put(v, 'cel-note-wed', '<p class="fxd-note">Jodi-Ann, our events coordinator, plans every event with you. We reply within 24–48 hours.</p>',
            after_re=r'<div class="wk-cta"><button type="button" class="btn btn-main" data-cel-open="Wedding" data-umami-event="events-wed">.*?</button></div>')
    v = put(v, 'cel-note-party', '<p class="fxd-note">We reply within 24–48 hours.</p>',
            after_re=r'<div class="wk-cta"><button type="button" class="btn btn-main" data-cel-open="Birthday" data-umami-event="events-party">.*?</button></div>')
    v = put(v, 'cel-note-dinner', '<p class="fxd-note">We reply within 24–48 hours.</p>',
            after_re=r'<div class="wk-cta"><button type="button" class="btn btn-main" data-cel-open="Private dinner or proposal" data-umami-event="events-dinner">.*?</button></div>')
    # 8. the deposit for tables of six or more
    v = rep(v, '<b>A dinner for a few</b><span>A table at Gatsby’s or on the Skywalk.</span>',
            '<b>A dinner for a few</b><span>A table at Gatsby’s Restaurant or on the Skywalk. Tables of 6 or more are held with a US$100 non-refundable deposit.</span>', '8 deposit')
    # 10. phone: packages one under another, the list opens on a tap
    n = len(re.findall(r'(<span class="pkg-p">from <b>US\$[\d,]+</b></span>)(<ul class="offer">)', v))
    if n:
        v = re.sub(r'(<span class="pkg-p">from <b>US\$[\d,]+</b></span>)(<ul class="offer">)',
                   r'\1<button type="button" class="fxd-pk" aria-expanded="false">What’s included<i aria-hidden="true"></i></button>\2', v)
        log.append(f'    10 package buttons: {n}')
    elif v.count('class="fxd-pk"') != 3:
        log.append('    !! NOT FOUND: 10 package buttons')
    v = rep(v, '<p class="pkg-hint">Swipe to see all three</p>', '<p class="pkg-hint">Tap a package to see what’s included</p>', '10 hint')
    # 20. the White Lux note goes under the row, so the three cards are even
    NOTE = '<p class="pkg-note">Reception décor can be added, or dinner arranged at the restaurant from the à la carte menu.</p>'
    FINE = 'bigger weddings are designed with you. With White Lux, reception décor can be added, or dinner arranged at the restaurant from the à la carte menu.</p><p class="ch-sub">Good to know</p>'
    v = cut(v, NOTE, '20 package note', moved_to=FINE)
    v = rep(v, 'bigger weddings are designed with you.</p><p class="ch-sub">Good to know</p>', FINE, '20 note under the row')
    # 12. 14. 15. 16. wording
    v = rep(v, 'as the party, breakfast included.', 'as the party, continental breakfast included.', '12 continental breakfast')
    v = rep(v, '<p class="ch-sub">Three settings</p>', '<p class="ch-sub">Where and how</p>', '14 rubric')
    v = rep(v, 'A candlelit table for two on the sand or the Skywalk.', 'A candlelight dinner for two on the sand or the Skywalk.', '15 candlelight door')
    v = rep(v, 'A private candlelit table on the beach,', 'A private candlelight dinner on the beach,', '15 candlelight lead')
    v = rep(v, 'alt="A candlelit table for two on the sand at sunset"', 'alt="A candlelight dinner for two on the sand at sunset"', '15 candlelight alt')
    v = rep(v, '<p class="ch-sub">From two of you to the whole hotel</p>', '<p class="ch-sub">How big is your day?</p>', '16 rubric')
    # 17. the floating bar in sentence case
    v = rep(v, '<span class="bl-b">Wedding</span>', '<span class="bl-b">wedding</span>', '17 bar wedding')
    v = rep(v, '<span class="bl-b">Celebration</span>', '<span class="bl-b">celebration</span>', '17 bar celebration')
    v = rep(v, '<span class="bl-b">Private dinner</span>', '<span class="bl-b">private dinner</span>', '17 bar dinner')
    # 11. reviews and the gallery straight after the weddings; the review request goes under the contacts
    ASK = re.search(r'<div class="dp-ask"><div class="ask-t"><b>Celebrated with us\?</b>.*?Leave us a review on Google</a></div>', v, flags=re.S)
    if ASK:
        ask = ASK.group(0)
        v = v.replace(ask, '')
        c = section(v, 'ev-contacts')
        if c:
            tail = '</div></section>'
            end = c[1] - len(tail)
            if v[end:c[1]] == tail:
                v = v[:end] + ask + v[end:]
            else:
                log.append('    !! NOT FOUND: 11 end of contacts')
        else:
            log.append('    !! NOT FOUND: 11 contacts')
    else:
        log.append('    !! NOT FOUND: 11 review request')
    pos = [v.find(f'id="{i}"') for i in ('ev-wed', 'ev-reviews', 'ev-gallery', 'ev-party', 'ev-dinner', 'ev-contacts')]
    if min(pos) < 0:
        log.append('    !! NOT FOUND: 11 sections')
    elif pos != sorted(pos):
        v = move_before(v, 'ev-reviews', 'ev-party', '11 reviews after weddings')
        v = move_before(v, 'ev-gallery', 'ev-party', '11 gallery after reviews')
    v = rep(v, '<a href="#ev-wed" data-jump="ev-wed" data-ev="onpage-events-weddings">Weddings</a><a href="#ev-party" data-jump="ev-party" data-ev="onpage-events-parties">Parties</a><a href="#ev-dinner" data-jump="ev-dinner" data-ev="onpage-events-private dinners">Private dinners</a><a href="#ev-reviews" data-jump="ev-reviews" data-ev="onpage-events-reviews">Reviews</a><a href="#ev-gallery" data-jump="ev-gallery" data-ev="onpage-events-gallery">Gallery</a>',
            '<a href="#ev-wed" data-jump="ev-wed" data-ev="onpage-events-weddings">Weddings</a><a href="#ev-reviews" data-jump="ev-reviews" data-ev="onpage-events-reviews">Reviews</a><a href="#ev-gallery" data-jump="ev-gallery" data-ev="onpage-events-gallery">Gallery</a><a href="#ev-party" data-jump="ev-party" data-ev="onpage-events-parties">Parties</a><a href="#ev-dinner" data-jump="ev-dinner" data-ev="onpage-events-private dinners">Private dinners</a>',
            '11 on-page links order')
    # 19. headings
    v = headings(v, ['ev-wed-h', 'ev-party-h', 'ev-dinner-h'])
    v = phones(v)
    v = tripadvisor(v)
    return v


# ---------------------------------------------------------------- Retreats
def retreats(v):
    m = re.search(r'<span class="d-go" aria-hidden="true">.*?</span>', v, flags=re.S)
    go = m.group(0) if m else ''
    # 4. a third door and a short block for families, friends and other groups
    if re.search(r'<div (id="doors" )?class="doors two">', v):
        v = re.sub(r'<div (id="doors" )?class="doors two">', lambda k: '<div ' + (k.group(1) or '') + 'class="doors">', v, count=1)
        log.append('    4 three doors')
    elif not re.search(r'<div (id="doors" )?class="doors">', v):
        log.append('    !! NOT FOUND: 4 doors')
    v = put(v, 'rt-door-groups',
            '<a class="door" href="#rt-groups" data-jump="rt-groups" data-ev="work-door-groups"><span class="d-t">Group stays</span>'
            '<span class="d-m">Coming with family or friends: a block of rooms with a group code, or the whole hotel.</span>' + go + '</a>',
            after_re=r'data-ev="work-door-host">.*?</a>')
    v = rep(v, 'Two ways to bring a group to FootePrints: a retreat for your company, or a retreat, festival or experience you host here with us.',
            'Three ways to bring a group to FootePrints: a retreat for your company; a retreat, festival or experience you host here with us; or a stay with family and friends.', '4 lede')
    v = put(v, 'rt-nav-groups', '<a href="#rt-groups" data-jump="rt-groups" data-ev="onpage-retreats-group stays">Group stays</a>',
            after='<a href="#rt-host" data-jump="rt-host" data-ev="onpage-retreats-host with us">Host with us</a>')
    v = put(v, 'rt-groups',
            '<section class="band sand" id="rt-groups" aria-labelledby="rt-groups-h"><div class="wrap block dp-w"><h2 class="label" id="rt-groups-h">Group stays</h2>'
            '<div class="dp-ask"><div class="ask-t"><b>Coming with family or friends?</b>'
            '<span>A family reunion, a trip with friends, or a group of your own. Two ways to stay together: a block of rooms, where each guest pays for their own room with a group code, or the whole hotel, all 32 rooms for around 64 guests.</span></div>'
            '<a class="btn btn-main" href="mailto:reservations@negrilfooteprints.com?subject=Group%20stay%20enquiry" data-umami-event="retreats-groups-email">Ask about a group stay</a></div>'
            '<p class="fxd-note">Write to reservations@negrilfooteprints.com with your dates and the number of rooms. We reply within 24–48 hours.</p></div></section>',
            before='<section class="band dark" id="rt-reviews"')
    # 3. the plan is optional, and the hotel is not an all-inclusive resort
    v = rep(v, '<li><span>Group meals, or the All-Inclusive Plan ($165 per adult per night)</span></li>',
            '<li><span>Group meals, or the optional All-Inclusive Plan ($165 per adult per night)</span></li>', '3 optional plan (list)')
    v = rep(v, 'from shared tables to buffets, or the All-Inclusive Plan.', 'from shared tables to buffets, or the optional All-Inclusive Plan.', '3 optional plan (tile)')
    # 15. apostrophes and full names
    v = rep(v, "Audrey's", 'Audrey’s', '15 Audrey’s Spa')
    v = rep(v, "Food and drink for your guests at Blushy's and Gatsby's", 'Food and drink for your guests at Blushy’s Bar &amp; Grill and Gatsby’s Restaurant', '15 full names')
    v = put(v, 'rt-ai-note', '<p class="fine fxd-fine">We’re not an all-inclusive resort: the All-Inclusive Plan is an optional add-on.</p>',
            after='<li><span>Treatments at Audrey’s Spa</span></li></ul>')
    # 5. the event space: details from the passport
    v = rep(v, '<span>3,300 sq ft, air-conditioned, two 75-inch screens, a projector, Wi-Fi and tech support.</span>',
            '<span>3,300 sq ft, air-conditioned, with partition walls for flexible set-ups, private rooms for smaller sessions, two 75-inch screens, a projector, Wi-Fi and tech support.</span>', '5 event space tile')
    v = rep(v, 'with flexible layouts, <strong>two 75-inch screens</strong>, a projector, Wi-Fi, a hybrid set-up and tech support on site.',
            'with partition walls for flexible layouts, private rooms for smaller sessions, <strong>two 75-inch screens</strong>, a ceiling projector, complimentary Wi-Fi, a hybrid set-up with tech support on site, and ample parking.', '5 event space answer')
    # 6. partner events: the months when they are not hosted
    v = put(v, 'rt-partner-dates', '<p class="pane-note">Partner events are not hosted from 15 December to 28 February.</p>',
            after='<li>A link to your brand, or to a past event</li></ul>')
    # 8. 9. 14. 16. wording
    v = rep(v, '<div><b>1 h 30</b><span>from MoBay airport</span></div>', '<div><b>~1 h 30</b><span>from Montego Bay airport (MBJ)</span></div>', '8 airport')
    v = v.replace('<div><b>About 1 h 30</b><span>from Montego Bay airport (MBJ)</span></div>', '<div><b>~1 h 30</b><span>from Montego Bay airport (MBJ)</span></div>')
    v = rep(v, '<span>Mornings on the Skywalk above the sea, afternoons on the beach.</span>', '<span>On the beach, with the sea in front of you.</span>', '9 sessions outside')
    v = rep(v, '<li><span>We reply with rooms, spaces, food and a group rate.</span></li>',
            '<li><span>We reply within 24–48 hours with rooms, spaces, food and a price for your group.</span></li>', '14 reply step')
    v = rep(v, '<span>32 rooms, around 64 guests: the whole place can be yours.</span>', '<span>32 rooms, around 64 guests, and nobody else.</span>', '16 whole hotel tile')
    v = put(v, 'rt-note-host', '<p class="fxd-note">We read every proposal and reply within 24–48 hours.</p>',
            after_re=r'<div class="wk-cta"><button type="button" class="btn btn-main" data-host-open data-umami-event="retreats-host">.*?</button></div>')
    # 13. the corporate card: the hotel and its pool, yoga stays with the organisers' block
    v = rep(v, '<img src="/img/rt-2.webp" alt="A morning session by the pool" loading="lazy" decoding="async"><div class="ch-t">',
            '<img src="/img/pool-day.webp" alt="The courtyard pool between the suites, with striped umbrellas and loungers" loading="lazy" decoding="async"><div class="ch-t">', '13 corporate photo')
    # 17. the floating bar: the same words as the buttons, sentence case
    v = rep(v, '<span class="bl-b">Corporate retreat</span>', '<span class="bl-b">corporate retreat</span>', '17 bar corporate')
    v = rep(v, '<span class="bl-s">Host a retreat</span><span class="bl-b">With us</span>', '<span class="bl-s">Propose</span><span class="bl-b">a retreat</span>', '17 bar host')
    v = headings(v, ['rt-corp-h', 'rt-host-h'])
    v = phones(v)
    v = tripadvisor(v)
    return v


# ---------------------------------------------------------------- Work with us
def work(v):
    # 1. 14. contacts: an even grid, addresses never break mid-word; travel advisors get their own tile
    m = re.search(r'<a class="cc wide" href="mailto:media@negrilfooteprints\.com" data-umami-event="work-email-media"><span class="k">(<svg.*?</svg>)', v, flags=re.S)
    icon = m.group(1) if m else ''
    v = put(v, 'wk-travel',
            '<a class="cc wide fxd-ta" href="mailto:reservations@negrilfooteprints.com" data-umami-event="work-email-travel"><span class="k">' + icon +
            'Travel advisors and tour operators</span><b>reservations@negrilfooteprints.com</b></a>',
            after_re=r'<a class="cc wide" href="mailto:media@negrilfooteprints\.com" data-umami-event="work-email-media">.*?</a>')
    v = rep(v, 'Careers</span><b>Apply on this page</b>', 'Careers</span><b>Apply for a job</b>', '1 careers tile')
    # 7. the last block is for people who do not know the hotel yet
    v = rep(v, '<h2 class="label" id="wk-more-h">Make more of it</h2>', '<h2 class="label" id="wk-more-h">Get to know us</h2>', '7 rubric')
    v = rep(v, "<span class=\"m\">Blushy's and Gatsby's</span>", '<span class="m">Blushy’s Bar &amp; Grill and Gatsby’s Restaurant</span>', '7 full names')
    # 8. 11. at a glance: the Tripadvisor rating and the press
    v = rep(v, '<div><b>32</b><span>Rooms on the beach</span></div>', '<div><b>32</b><span>Rooms on Seven Mile Beach, Negril</span></div>', '11 rooms tile')
    v = rep(v, '<div><b>Seven Mile Beach</b><span>Negril, Jamaica</span></div>', '<div><b>4.7</b><span>Tripadvisor, #2 of 52 B&amp;Bs and inns in Negril</span></div>', '8 rating tile')
    v = put(v, 'wk-press-line', '<p class="pane-note">In the press: Jamaica Gleaner · Jamaica Homes · Jamaica Observer.</p>',
            before='<p class="ch-sub">What to include in your email</p>')
    # 9. careers: the areas we hire for (the same list as in the questions below) and where the work is
    v = rep(v, 'with 32 rooms, a spa and two restaurants, and guests', 'with 32 rooms, Audrey’s Spa, Gatsby’s Restaurant and Blushy’s Bar &amp; Grill, and guests', '9 careers lead')
    v = put(v, 'wk-roles', '<p class="wk-note">Roles across the hotel: front desk and reservations, housekeeping, the kitchen, the restaurant and bar, the spa, and maintenance and grounds. All roles are based at the hotel in Negril.</p>',
            before='<p class="wk-note">We contact applicants only when a suitable role opens.')
    # 10. wording
    v = rep(v, '<b>Ease on camera</b><span>Experience in front of the camera, and how naturally you carry yourself.</span>',
            '<b>At ease on camera</b><span>You have experience in front of the camera and feel relaxed and natural there.</span>', '10 at ease on camera')
    # 12. the two columns start the same way: the shoot note goes to the top of Models, as the callout does in Creators
    SHOOT = '<p class="pane-note"><b>The shoot:</b> usually a full day, about 8 hours with breaks, during your stay. Photos and video are used on our social media and in advertising.</p>'
    TOP = '<div class="wk-callout"><b>The shoot.</b> Usually a full day, about 8 hours with breaks, during your stay. Photos and video are used on our social media and in advertising.</div>'
    v = cut(v, SHOOT, '12 shoot note', moved_to=TOP)
    v = put(v, 'wk-shoot', TOP, after='<h3 class="pane-h">Models</h3>')
    v = rep(v, '<summary><span>Questions about collaborating</span><span class="pm" aria-hidden="true"></span></summary>',
            '<summary><span>Questions about collaborating</span><span class="mq-n">10</span><span class="pm" aria-hidden="true"></span></summary>', '12 questions counter')
    # 13. the floating bar in sentence case
    v = rep(v, '<span class="bl-b">Creator / model</span>', '<span class="bl-b">creator or model</span>', '13 bar creators')
    v = rep(v, '<span class="bl-b">A job at the hotel</span>', '<span class="bl-b">a job at the hotel</span>', '13 bar job')
    v = headings(v, ['wk-creators-h', 'wk-press-h', 'wk-careers-h'])
    v = phones(v)
    return v


# ---------------------------------------------------------------- Privacy policy
def privacy(v):
    # 2. Tally receives the creator and model applications (the form on Work with us is on tally.so)
    v = put(v, 'pp-tally', '\n<p>Creator and model applications are sent through Tally, a form service: your name and contact details, your social media handles, and the links, photos and screenshots you add. Our media team reads them.</p>',
            after='If a form can’t send, your own email app opens with your message instead.</p>')
    v = rep(v, 'such as Formspark, Google, Microsoft', 'such as Formspark, Tally, Google, Microsoft', '2 Tally in the list')
    # 8. cards
    v = put(v, 'pp-cards', '\n<p>The forms on this website never ask for your card details. Rooms are paid for on the booking engine, and the Day Pass is paid for at the hotel.</p>',
            after='we use your details only for your booking, its confirmation and reminder emails.</p>')
    # 9. the map and the fonts come from Google
    v = put(v, 'pp-google', '<h3>Maps and fonts</h3>\n<p>Our contact sections show a Google map, and the fonts of this site are loaded from Google Fonts. When they load, Google receives your IP address.</p>\n',
            before='<h2>Analytics and cookies</h2>')
    # 10. one way to change the choice (the link in the text had no action behind it)
    v = rep(v, 'tap “Opt out” in the cookie notice, or <button type="button" class="link-btn" data-optout>opt out of ad cookies here</button>.<span data-optout-done hidden> Done: ad cookies are off in this browser.</span> Your browser remembers your choice.</p>',
            'tap “Opt out” in the cookie notice. Your browser remembers your choice. To see the notice again, use the button below.</p>', '10 one opt-out control')
    # 12. the Information Commissioner's website
    v = rep(v, 'you can contact the Office of the Information Commissioner in Jamaica.',
            'you can contact the <a href="https://oic.gov.jm" target="_blank" rel="noopener">Office of the Information Commissioner</a> in Jamaica.', '12 Information Commissioner link')
    v = rep(v, 'Last updated: 21 November 2026', 'Last updated: 16 December 2026', 'date')
    return v


PAGES = {
    'celebrations': (celebrations, dict(
        title='Beach Weddings &amp; Celebrations in Negril, Jamaica | Negril FootePrints Hotel',
        og_title='Beach Weddings &amp; Celebrations in Negril, Jamaica',
        desc='Beach weddings, vow renewals, birthdays and private dinners on Seven Mile Beach in Negril, Jamaica. Wedding packages from US$1,999, planned with our events team.')),
    'retreats': (retreats, dict(
        title='Corporate Retreats &amp; Group Stays in Negril, Jamaica | Negril FootePrints Hotel',
        og_title='Corporate Retreats &amp; Group Stays in Negril, Jamaica')),
    'work-with-us': (work, None),
    'privacy-policy': (privacy, None),
}


def main():
    for rel, (fn, mt) in PAGES.items():
        f = ROOT / rel / 'index.html'
        old = f.read_text(encoding='utf-8')
        log.append(rel)
        html = old
        # our own CSS and JS: always the last word in <head> / <body>
        html = re.sub(rf'<style id="{NAME}-css">.*?</style>', '', html, flags=re.S)
        html = re.sub(rf'<script id="{NAME}-js">.*?</script>', '', html, flags=re.S)
        if '</head>' not in html or '</body>' not in html:
            log.append('    !! NOT FOUND: </head> or </body>')
            continue
        html = html.replace('</head>', CSS + '</head>', 1)
        if rel == 'celebrations':
            i = html.rfind('</body>')
            html = html[:i] + JS + html[i:]
        if mt:
            html = meta(html, **mt)
        a = html.find('<section class="view')
        b = html.find(VIEW_END)
        if a < 0 or b < 0:
            log.append('    !! NOT FOUND: the page view')
            continue
        html = html[:a] + fn(html[a:b]) + html[b:]
        if html != old:
            f.write_text(html, encoding='utf-8')
            log.append('    written')
        else:
            log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
