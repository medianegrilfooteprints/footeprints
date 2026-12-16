#!/usr/bin/env python3
"""Audit fixes for Day Pass, Audrey's Spa, Soundscape, All-Inclusive Plan and Airport transfer
(report C of the eight-lens review, 15-16 Dec 2026). Re-runnable: the output is the same on every run.
Run order: make_kids.py -> home_edits.py -> launch_links.py -> audit_fixes.py -> fix_daypass_spa_etc.py -> menu_sync.py
Usage: python3 build/fix_daypass_spa_etc.py
Touches only: public/day-pass, public/spa, public/soundscape, public/all-inclusive, public/airport-transfer.
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'fix_daypass_spa_etc'
log = []

BOOK = 'https://direct-book.com/properties/footeprintshotelnegril?locale=en&currency=USD&utm_source=website&utm_medium=site&utm_campaign='
MAIL = 'reservations@negrilfooteprints.com'
TR_MAIL = ('mailto:reservations@negrilfooteprints.com?subject=Airport%20transfer&body=Hello%20FootePrints!%20I%E2%80%99d%20like%20to%20book%20an%20airport%20transfer.'
           '%0A%0AName%3A%0ADates%20of%20my%20stay%3A%0AFlight%20number%20and%20arrival%20time%3A%0ANumber%20of%20people%3A%0AOne%20way%20or%20round%20trip%3A%0A')
AI_MAIL = ('mailto:reservations@negrilfooteprints.com?subject=All-Inclusive%20Plan&body=Hello!%20I%E2%80%99d%20like%20to%20add%20the%20All-Inclusive%20Plan%20to%20my%20stay.'
           '%0A%0AName%3A%0ADates%20of%20my%20stay%3A%0AAdults%20(13%20and%20over)%3A%0AChildren%204%20to%2012%3A%0AChildren%203%20and%20under%3A%0A')
MAPS = 'https://maps.google.com/?cid=14330021778143336711'
ARROW = ('<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
ARROW_S = ('<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')


def ic(path):
    return ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{path}</svg>')


IC_FOOD = ic('<path d="M7 3v7a2 2 0 0 0 2 2v9M5 3v5M9 3v5M17 3c-1.7 1.5-2.5 3.6-2.5 6.5V13H17v8"/>')
IC_GLASS = ic('<path d="M6 4h12l-1.2 6.5a4.9 4.9 0 0 1-9.6 0L6 4zM12 15v5M8.5 20h7"/>')
IC_BAR = ic('<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M6 10h12M9 6.5V8M9 13v3"/>')
IC_NO = ic('<path d="M7 7l10 10M17 7L7 17"/>')

CSS = r'''<style id="fix_daypass_spa_etc-css">
/* --- shared by the five pages (report C) --- */
.hero-note{margin:8px 0 0; font-size:13.5px; font-weight:500; color:rgba(255,255,255,.92); text-shadow:0 1px 8px rgba(6,38,44,.5)}
.c-more .cm-p{display:inline}
@media (max-width:719px){ .c-more .cm-row{grid-template-columns:1fr} .c-more .cm-row a{font-size:14.5px; padding:11px 8px} }
@media (max-width:719px){ .cgrid.dpc{grid-template-columns:1fr 1fr} .cgrid.dpc .cc.wide{grid-column:1 / -1} .cgrid.dpc a[href^="tel"] b, .cgrid.dpc a[href^="https://wa.me"] b{white-space:nowrap; font-size:clamp(13px,3.9vw,16px)} }
@media (min-width:900px){
  #dp-reviews .gal-head, #spa-reviews .gal-head{display:none}
  #dp-reviews .rev-row, #spa-reviews .rev-row{align-items:start}
}
@media (min-width:720px){ #view-spa .bar button.a1, #view-soundscape .bar button.a1{flex:0 0 320px} }
/* Day Pass */
#dp-good .gtk.four{grid-template-columns:1fr}
@media (min-width:720px){ #dp-good .gtk.four{grid-template-columns:repeat(2,1fr)} }
@media (min-width:1180px){ #dp-good .gtk.four{grid-template-columns:repeat(4,1fr)} #dp-good .gk dd{font-size:14px} #dp-good .gk dt{font-size:13.5px} }
.more-img a[href="/dining/"] img[src$="gatsbys.webp"]{object-position:50% 70%}
/* Spa */
.spa-facts .sf-x{display:block; font-size:12px; line-height:1.35; margin-top:2px}
#spa-menu .menu-group h3{font-family:var(--display); font-weight:400; font-size:24px; line-height:1.2; margin:0; padding-bottom:8px; color:#fff; border-bottom:1px solid rgba(255,255,255,.35)}
#spa-menu .treat .desc{color:var(--on-dark-soft); font-size:14px; line-height:1.5; max-width:62ch}
#spa-menu .tr-req{display:inline; margin-left:6px; padding:0; background:none; border:0; border-bottom:1.5px solid rgba(125,211,188,.55); font:600 13.5px/1.3 var(--body); color:var(--seafoam); cursor:pointer; white-space:nowrap}
#spa-menu .tr-req:hover{border-bottom-color:var(--seafoam)}
#spa-good .gk dd{max-width:62%}
/* All-Inclusive Plan and Airport transfer */
.fc-top{display:grid; gap:16px}
.fc-prices .price b{font-size:clamp(21px,6.2vw,30px)!important; white-space:nowrap}
.fc-prices .price span{line-height:1.35}
@media (max-width:719px){ .fc-prices .price{padding:14px 10px} .fc-prices .price span{font-size:12px} }
.fc-prices .note b{font-weight:600; color:var(--ink)}
.fc-btns{display:flex; flex-wrap:wrap; gap:10px; align-items:center}
.fc-btns .btn{width:auto; flex:0 0 auto; padding:0 24px; text-decoration:none}
@media (max-width:719px){ .fc-btns .btn{flex:1 1 100%} }
.band.dark .fc-btns .btn-line{background:transparent; color:#fff; border-color:rgba(255,255,255,.55)}
.fc-note{margin:0; font-size:13.5px; line-height:1.5; color:var(--ink-soft)}
.fc-note a, .fc-mail a, .fc-p a{color:var(--seafoam-ink); text-decoration:underline; text-underline-offset:2px; font-weight:600}
.band.dark .fc-p a{color:var(--seafoam)}
.fc-p{margin:0; font-size:16px; line-height:1.6; max-width:70ch}
.band.dark .fc-p{color:var(--on-dark)}
.fc-mail{margin:6px 0 0; font-size:15.5px; line-height:1.6}
.ai-cards{display:grid; gap:12px}
@media (min-width:720px){ .ai-cards{grid-template-columns:1fr 1fr} }
.ai-card{background:var(--shell); color:var(--ink); border-radius:var(--r-card); padding:22px 22px 22px; display:grid; gap:16px; align-content:start}
.ai-card h3{font-family:var(--display); font-weight:400; font-size:23px; line-height:1.2; margin:0; color:var(--ink)}
.ai-card ul{list-style:none; margin:0; padding:0; display:grid; gap:14px}
.ai-card li{display:grid; grid-template-columns:42px 1fr; gap:14px; align-items:center; font-size:15.5px; line-height:1.5}
.ai-card li b{font-weight:600}
.ai-card .ic{display:grid; place-items:center; width:42px; height:42px; border-radius:50%; background:var(--ocean); color:var(--seafoam)}
.ai-card.no{background:rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.16); color:var(--on-dark)}
.ai-card.no h3{color:#fff}
.ai-card.no p{margin:0; font-size:15px; line-height:1.5; color:var(--on-dark-soft)}
.ai-card.no ul{gap:9px}
.ai-card.no li{grid-template-columns:22px 1fr; gap:10px}
.ai-card.no .ic{width:22px; height:22px; background:none; color:var(--seafoam)}
.ai-card.no .ic svg{width:18px; height:18px}
.fc-points{list-style:none; margin:0; padding:0; display:grid}
.fc-points li{padding:13px 0; border-bottom:1px solid var(--line); font-size:15.5px; line-height:1.6; max-width:78ch}
.fc-points li:last-child{border-bottom:0}
.fc-points li b{font-weight:600}
.fc-ways{display:grid; gap:10px}
@media (min-width:900px){ .fc-ways{grid-template-columns:repeat(3,1fr)} .fc-ways.two{grid-template-columns:1fr 1.25fr; align-items:start} }
.fc-ways .gk p{margin:0; font-size:15px; line-height:1.55; color:var(--on-dark)}
#view-transfer .fc-ways .gk .steps a{color:var(--seafoam); text-decoration:underline; text-underline-offset:2px; font-weight:600; overflow-wrap:anywhere}
.fc-ways .gk p a{color:var(--seafoam); text-decoration:underline; text-underline-offset:2px; font-weight:600; overflow-wrap:anywhere}
.fc-ways .gk .steps li{font-size:15px; padding:11px 0}
#view-allinclusive .band, #view-transfer .band{margin-top:0}
#view-allinclusive .fc-top, #view-transfer .fc-top{padding-bottom:34px}
</style>'''

JS = r'''<script id="fix_daypass_spa_etc-js">
(function(){
  document.addEventListener('click', function(e){
    var t = e.target.closest ? e.target : null; if (!t) return;
    var a = t.closest('a[data-spa-book]'); if (a) e.preventDefault();
    var b = t.closest('[data-spa-pick]'); if (!b) return;
    var f = document.getElementById('spa-form'); if (!f || !f.t1) return;
    var n = b.getAttribute('data-spa-pick') + ' · ', o = f.t1.options;
    for (var i = 0; i < o.length; i++) {
      if (o[i].value.indexOf(n) === 0) { f.t1.selectedIndex = i; f.t1.dispatchEvent(new Event('change', {bubbles:true})); break; }
    }
  });
})();
</script>'''


# ---------------------------------------------------------------- helpers
def rep(html, old, new, name, count=0):
    """Replace old with new. Quiet when the page already has the new text."""
    if new and new in html and (old not in new):
        if old in html:
            log.append(f'    {name}: {html.count(old)}')
            return html.replace(old, new) if not count else html.replace(old, new, count)
        return html
    if new and new in html and old in new:
        return html                      # already applied (the new text contains the old one)
    if old in html:
        log.append(f'    {name}: {html.count(old) if not count else count}')
        return html.replace(old, new) if not count else html.replace(old, new, count)
    log.append(f'    !! NOT FOUND: {name}')
    return html


def meta(html, title=None, desc=None):
    if title:
        html, n = re.subn(r'<title>.*?</title>', f'<title>{title}</title>', html, count=1, flags=re.S)
        if not n: log.append('    !! NOT FOUND: <title>')
    if desc:
        html, n1 = re.subn(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', html, count=1)
        html, n2 = re.subn(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', html, count=1)
        if not (n1 and n2): log.append('    !! NOT FOUND: meta description')
    return html


def view_span(html):
    a = html.find('<body>'); b = html.find('<footer', a)
    return a, b


def tidy_view(html):
    """Inside the page's own content (body to footer): curly apostrophes and full phone format."""
    a, b = view_span(html)
    if a < 0 or b < 0:
        log.append('    !! NOT FOUND: view'); return html
    seg = html[a:b]
    parts = re.split(r'(<style.*?</style>|<script.*?</script>|<[^>]+>)', seg, flags=re.S)
    n = 0
    for i, p in enumerate(parts):
        if i % 2 == 0:
            q = re.sub(r"(?<=\w)'(?=\w)", '’', p)
        elif p.startswith('<img') or p.startswith('<iframe'):
            q = re.sub(r'((?:alt|title)="[^"]*")', lambda m: re.sub(r"(?<=\w)'(?=\w)", '’', m.group(1)), p)
        else:
            q = p
        if q != p: n += 1; parts[i] = q
    seg = ''.join(parts)
    if n: log.append(f'    curly apostrophes: {n} places')
    for old, new in (('<b>+1 855 822-3591</b>', '<b>+1 (855) 822-3591</b>'), ('<b>+1 718 785-0558</b>', '<b>+1 (718) 785-0558</b>'),
                     ('</span>876 601-0028</a>', '</span>(876) 601-0028</a>'), ('</span>876 940-6707</a>', '</span>(876) 940-6707</a>'),
                     ('</span>876 940-6487</a>', '</span>(876) 940-6487</a>')):
        if old in seg:
            seg = seg.replace(old, new); log.append(f'    phone format: {new[-22:]}')
    return html[:a] + seg + html[b:]


def assets(html):
    html = re.sub(r'<style id="%s-css">.*?</style>' % SID, '', html, flags=re.S)
    html = re.sub(r'<script id="%s-js">.*?</script>' % SID, '', html, flags=re.S)
    if '</head>' not in html or '</body>' not in html:
        log.append('    !! NOT FOUND: </head> or </body>'); return html
    html = html.replace('</head>', CSS + '</head>', 1)
    i = html.rfind('</body>')
    return html[:i] + JS + html[i:]


def hero_block(html, block, marker, name):
    """Put block right before the end of the hero caption; marker ends the block (re-runnable)."""
    html = re.sub(r'<div class="hero-cta">(?:(?!<div class="hero-cta">).)*?</div><!--/%s-->' % marker, '', html, flags=re.S)
    m = re.search(r'(<header class="sec-hero".*?)(</div></div></header>)', html, flags=re.S)
    if not m:
        log.append(f'    !! NOT FOUND: hero ({name})'); return html
    log.append(f'    hero buttons: {name}')
    return html[:m.end(1)] + block + f'<!--/{marker}-->' + html[m.start(2):]


def more_cards(cards):
    out = ''
    for href, img, t, m, ev in cards:
        out += (f'<a href="{href}" data-umami-event="{ev}"><img src="/img/{img}" alt="" loading="lazy" decoding="async">'
                f'<span class="mi-t"><span class="t">{t} {ARROW_S}</span><span class="m">{m}</span></span></a>')
    return f'<div class="more-img">{out}</div>'


def qa(key, i, q, a):
    return (f'<details class="qa" data-umami-event="{key}-faq-{i}"><summary><span>{q}</span><span aria-hidden="true" class="pm"></span></summary>'
            f'<div class="ans">{a}</div></details>')


def rebuild_body(html, new_body, name):
    """Replace everything between the hero's nav strip and the footer with new_body."""
    m = re.search(r'(</nav>)(<div class="wrap sec-body dp-top[^"]*"[^>]*>.*?)(<footer>)', html, flags=re.S)
    if not m:
        log.append(f'    !! NOT FOUND: body ({name})'); return html
    log.append(f'    body rebuilt: {name}')
    return html[:m.end(1)] + new_body + html[m.start(3):]


# ---------------------------------------------------------------- Day Pass
def day_pass(h):
    h = meta(h, desc='Spend the day at Negril FootePrints Hotel on Seven Mile Beach, 9 AM – 5 PM: beach, infinity pool, loungers, towels and a welcome drink. '
                     'US$30 adults, US$20 ages 4–12.')
    # 2. a small price line under the first-screen button
    h = re.sub(r'<p class="hero-note">.*?</p>', '', h, flags=re.S)
    if '<!--/hero-cta-->' in h:
        h = h.replace('<!--/hero-cta-->', '<!--/hero-cta--><p class="hero-note">$30 per adult · no payment online, you pay at the hotel</p>', 1)
        log.append('    2 hero note')
    else:
        log.append('    !! NOT FOUND: hero-cta (run audit_fixes.py first)')
    # 8. lunch to the lounger: said in the "not included" block and the gallery, not three times
    h = rep(h, 'Order lunch to your chair from Blushy\'s Bar &amp; Grill and stay until five.',
            'Order lunch from Blushy’s Bar &amp; Grill and stay until five.', '8 lede')
    # 5. adults are 13 and over
    h = rep(h, '<div class="price"><b>$30</b><span>per adult</span></div>', '<div class="price"><b>$30</b><span>per adult, 13 and over</span></div>', '5 adult 13+')
    # 7. the real limit instead of "limited spaces"
    h = rep(h, 'Limited spaces each day. Reserve ahead to secure yours.', '20 guests a day, up to 10 per booking. Reserve ahead.', '7 limit')
    # 10. payment said once here (under the button); the freed line carries the exchange rate
    h = rep(h, '<div class="note">Paid at the hotel by card on the day. The property is cashless.</div>',
            '<div class="note">Paying in Jamaican dollars? The hotel rate is J$160 = US$1.</div>', '10 price-strip note')
    # 9. "space to change" is not confirmed
    h = rep(h, '<span>Restrooms by the beach, with space to change</span>', '<span>Restrooms by the beach</span>', '9 restrooms')
    # 11. happy hour + full names
    h = rep(h, 'order a drink or a snack from Blushy’s (open until 6), and stay on for dinner at Gatsby’s from 6 PM.',
            'order a drink or a snack from Blushy’s Bar &amp; Grill (open until 6 PM), and stay on for dinner at Gatsby’s Restaurant from 6 PM. '
            'Happy hour at Blushy’s Bar &amp; Grill is 4 – 6 PM daily.', '11 after five')
    # 15 + 7. Good to know: your day
    h = rep(h, '<div><dt>Spaces</dt><dd>Limited, reserve ahead</dd></div>\n        <div><dt>Price</dt><dd>Same for the whole day</dd></div>',
            '<div><dt>Spaces</dt><dd>20 guests a day</dd></div>\n        <div><dt>One booking</dt><dd>Up to 10 guests</dd></div>', '7 good to know')
    h = rep(h, '<p class="gk-note">Arrive late or leave early, the price stays the same.</p>',
            '<p class="gk-note">One price, whether you come for an hour or the whole day.</p>', '15 one price')
    h = rep(h, '<div><dt>Parking</dt><dd>On site</dd></div>', '<div><dt>Parking</dt><dd>Free, on site</dd></div>', 'parking is free')
    # 16
    h = rep(h, '<p class="gk-sub">Closed to day visitors</p>', '<p class="gk-sub">No Day Pass on these days</p>', '16 closed days')
    # 13. With children (all from the passport)
    h = re.sub(r'<div class="gk gk-kids">.*?</div><!--/gk-kids-->', '', h, flags=re.S)
    kids = ('<div class="gk gk-kids"><h3>With children</h3><dl>'
            '<div><dt>Ages 0–3</dt><dd>Free</dd></div>'
            '<div><dt>Ages 4–12</dt><dd>$20</dd></div>'
            '<div><dt>Pool</dt><dd>Up to 4.5 ft deep</dd></div>'
            '<div><dt>High chairs</dt><dd>Yes</dd></div></dl>'
            '<p class="gk-note">A lifeguard is on duty and children swim with an adult. Baby food and toddler snacks are welcome.</p></div><!--/gk-kids-->')
    m = re.search(r'(<section class="band dark" id="dp-good".*?<div class="gtk)( four)?(">.*?)(\n  </div>\n</div></section>)', h, flags=re.S)
    if m:
        h = h[:m.end(1)] + ' four' + m.group(3) + kids + h[m.start(4):]
        log.append('    13 With children card')
    else:
        log.append('    !! NOT FOUND: 13 Good to know grid')
    # FAQ wording
    h = rep(h, 'Day Pass spaces are <strong>limited each day</strong>, and the beach closes to day visitors',
            'We welcome <strong>20 Day Pass guests a day</strong>, and there is no Day Pass', 'faq limit')
    h = rep(h, 'A meal at Blushy’s or Gatsby’s <strong>doesn’t include', 'A meal at Blushy’s Bar &amp; Grill or Gatsby’s Restaurant <strong>doesn’t include', 'faq full names')
    h = rep(h, 'and a <strong>free ticket for ages 0–3</strong>, so we know how many of you are coming.</p>',
            'and a <strong>free ticket for ages 0–3</strong>, so we know how many of you are coming. Guests 13 and over book as adults.</p>', 'faq 13+')
    # 3. the Gatsby's card shows Gatsby's (the photo was the candlelight dinner on the beach)
    h = rep(h, '<a href="/dining/" data-umami-event="daypass-to-dining"><img src="/img/g08.webp"',
            '<a href="/dining/" data-umami-event="daypass-to-dining"><img src="/img/gatsbys.webp"', '3 Gatsby’s card photo')
    # 12
    h = rep(h, '<span class="m">Massages and treatments, from $45</span>', '<span class="m">Treatments from $45, massages from $90</span>', '12 spa card')
    return tidy_view(h)


# ---------------------------------------------------------------- Audrey's Spa
SPA_DESC = {
    'Balancing Massage': 'Our signature massage: Swedish and deep tissue techniques, with warm stones where you need them, tailored to you.',
    'Deep Tissue Massage': 'Slow, firm pressure on the deeper layers of muscle. For tight, tired muscles, or if you like a firmer touch.',
    'Hot Stone Massage': 'Smooth heated stones worked into flowing movements to warm the muscles and ease stiffness.',
    'Couples Massage': 'For two, side by side in the same room, with light to medium pressure. Please book 24 hours ahead.',
    'Reflexology Massage': 'Pressure techniques on the feet to soothe and relax. Good after long days of walking or standing.',
    'Pregnancy Massage': 'A gentle massage with comfortable positioning for mothers-to-be. Available after the first trimester.',
    'Express Back Massage': 'A quick massage for the back, shoulders and neck when time is short.',
    'Radiant Glow Facial': 'A brightening facial with vitamin C and a marine mask, for dull, tired-looking skin.',
    'Nature Pure Facial': 'A gentle facial that cleanses, exfoliates and hydrates, with a honey mask to soften and soothe.',
    'Signature Facial + Back Massage': 'A back massage, then an in-depth facial, with a hand massage while your face steams and a foot massage while the mask sets.',
    'Revitalizing Mini Facial': 'Cleansing, light exfoliation, a mask and moisturiser: a quick refresh for your skin.',
    'Coconut Cocoon': 'A full-body exfoliation and a nourishing wrap, with a scalp massage while it works. Not for coconut allergies, open wounds or skin infections.',
    'Ocean Revitalizer': 'A full-body exfoliation, a seaweed wrap and a moisturiser to finish. Not for seaweed or marine allergies, open wounds or skin infections.',
    'Aloe Mint': 'A cooling treatment with aloe vera and mint to soothe skin after the sun. For intact skin, not for severe sunburn.',
    'Coffee, Sugar or Salt Scrub': 'Your choice of scrub to polish away dry, dull skin. Good before the beach or the pool.',
    'Body Scrub &amp; Massage': 'A full-body scrub, followed by a relaxing massage.',
    'Refresh &amp; Renew': 'A 30-minute back-of-body massage, followed by a mini facial.',
    'Scalp Massage': 'Gentle circular movements to release tension. Not with scalp infections, open sores or a recent scalp injury.',
    'Foot Scrub': 'A gentle exfoliating scrub for softer, smoother feet. Not with open sores, foot infections or cracked skin.',
    'Foot Massage': 'Gentle pressure and flowing movements for tired feet. Not with foot infections, open wounds or suspected blood clots.',
}


def spa_menu(h):
    m = re.search(r'<section class="band dark" id="spa-menu".*?</div></section>', h, flags=re.S)
    if not m:
        log.append('    !! NOT FOUND: spa menu'); return h
    s = m.group(0)
    s = re.sub(r'<span class="desc">.*?</span>', '', s, flags=re.S)
    # 16. group titles are h3 (the section title "Treatments" is the h2)
    s, n = re.subn(r'(<section class="menu-group">)<h2>(.*?)</h2>', r'\1<h3>\2</h3>', s)
    if n: log.append(f'    16 group titles h2 -> h3: {n}')
    done = set()

    def row(mm):
        name = mm.group(1)
        d = SPA_DESC.get(name)
        if not d:
            log.append(f'    !! NO DESCRIPTION for: {name}'); return mm.group(0)
        done.add(name)
        pick = name.replace('"', '&quot;')
        return (f'{mm.group(0)[:-5]}<span class="desc">{d} <button type="button" class="tr-req" data-spa-book data-spa-pick="{pick}" '
                f'data-umami-event="spa-row-request">Request</button></span></li>')
    s = re.sub(r'<li class="treat"><span class="name">(.*?)</span><span class="opts">.*?</span></span></li>', row, s, flags=re.S)
    log.append(f'    2 descriptions under treatments: {len(done)} of {len(SPA_DESC)}')
    for k in SPA_DESC:
        if k not in done: log.append(f'    !! NOT FOUND: treatment {k}')
    # 6. Couples Massage is priced for two
    if '<em>60 min, for two</em> $250' not in s:
        if '<em>60 min</em> $250' in s:
            s = s.replace('<em>60 min</em> $250', '<em>60 min, for two</em> $250'); log.append('    6 Couples Massage: for two')
        else:
            log.append('    !! NOT FOUND: 6 Couples Massage price')
    return h[:m.start()] + s + h[m.end():]


def spa(h):
    h = meta(h, desc='Massages, facials, scrubs and body treatments at Audrey’s Spa, Negril FootePrints Hotel on Seven Mile Beach. '
                     'Open daily 9 AM – 5 PM to hotel guests and visitors. Treatments from US$45.')
    # 5. the header button ("Request a treatment") is set by audit_fixes.py
    # 7. taxes next to "From $45"
    h = re.sub(r'<div><b>From \$45</b><span>per treatment.*?</span></div>',
               '<div><b>From $45</b><span>per treatment<span class="sf-x">plus 10% tax and 15% service</span></span></div>', h, count=1, flags=re.S)
    if 'class="sf-x"' not in h: log.append('    !! NOT FOUND: 7 From $45 tile')
    else: log.append('    7 taxes in the From $45 tile')
    # 3 + 4. what happens after the button (24–48 hours is what the form itself promises)
    h = rep(h, '<p class="cta-note">Send a request in a minute. We reply to confirm your time.</p>',
            '<p class="cta-note">It takes a minute. Our front desk replies by email within 24–48 hours to confirm your time.</p>', '3 note under the button')
    h = spa_menu(h)
    # 13. captions
    h = rep(h, 'alt="Hands that know what they are doing" loading="lazy" decoding="async"><figcaption>Hands that know what they are doing</figcaption>',
            'alt="Unhurried, practised hands" loading="lazy" decoding="async"><figcaption>Unhurried, practised hands</figcaption>', '13 caption hands')
    h = rep(h, 'alt="Then a slow afternoon by the pool" loading="lazy" decoding="async"><figcaption>Then a slow afternoon by the pool</figcaption>',
            'alt="Hotel and Day Pass guests relaxing by the pool" loading="lazy" decoding="async"><figcaption>Afterwards, the pool for hotel and Day Pass guests</figcaption>',
            '13 caption pool')
    # 14 + 11. Good to know
    h = rep(h, '<div><dt>Booking ahead</dt><dd>Best</dd></div>\n      </dl>',
            '<div><dt>Booking ahead</dt><dd>Recommended</dd></div>\n      </dl>\n      <p class="gk-note">Open to hotel guests, Day Pass guests and visitors.</p>',
            '14 booking ahead + who can come in one line')
    h, n = re.subn(r'<div class="gk">\s*<h3>Who can come</h3>.*?</dl>\s*</div>',
                   '<div class="gk">\n      <h3>Before you come</h3>\n      <dl>\n'
                   '        <div><dt>Arrive</dt><dd>10 minutes early</dd></div>\n'
                   '        <div><dt>Wear</dt><dd>Something easy to change out of</dd></div>\n'
                   '        <div><dt>Treatments for two</dt><dd>24 hours’ notice</dd></div>\n'
                   '        <div><dt>Pregnancy Massage</dt><dd>After the first trimester</dd></div>\n'
                   '      </dl>\n      <p class="gk-note">Running late? Your treatment may be shortened so the next guest starts on time.</p>\n    </div>',
                   h, count=1, flags=re.S)
    if n: log.append('    11 card "Before you come" (spa general information)')
    elif '<h3>Before you come</h3>' not in h: log.append('    !! NOT FOUND: 11 Who can come card')
    # 15. exchange rate
    h = rep(h, '<div><dt>Taxes</dt><dd>10% tax, 15% service</dd></div>\n',
            '<div><dt>Taxes</dt><dd>10% tax, 15% service</dd></div>\n        <div><dt>Exchange rate</dt><dd>J$160 = US$1</dd></div>\n', '15 exchange rate')
    # FAQ: spa general information
    h = rep(h, 'side by side in the same room.</p><p>You can also ask for',
            'for two, side by side in the same room.</p><p><strong>Couples Massage and selected body treatments for two need at least 24 hours’ notice</strong>, '
            'so we can arrange two therapists and the room.</p><p>You can also ask for', 'faq couples: 24 hours')
    h = rep(h, '<strong>60 minutes, $110</strong>. Please mention it in your request.</p>',
            '<strong>60 minutes, $110</strong>. It is offered <strong>after the first trimester</strong>, depending on your health. Please mention it in your request.</p>',
            'faq pregnancy: after the first trimester')
    h = rep(h, 'By <strong>card</strong>, at the hotel. FootePrints is a <strong>cashless</strong> property.',
            'By <strong>card</strong>, at the hotel. Negril FootePrints Hotel is a <strong>cashless</strong> property.', 'faq full hotel name')
    h = re.sub(r'<!--c-spa-faq-->.*?<!--/c-spa-faq-->', '', h, flags=re.S)
    extra = ('<!--c-spa-faq-->'
             + qa('spa', 7, 'How early should I arrive, and what should I wear?',
                  '<p>Please arrive <strong>10 minutes before your treatment</strong> for a short consultation with your therapist.</p>'
                  '<p>Wear something comfortable that’s easy to change out of. We provide the linens and everything else you need.</p>')
             + qa('spa', 8, 'Is there a minimum age?',
                  '<p>There’s <strong>no fixed minimum age</strong>, but guests need to be able to stay comfortably still during the treatment.</p>'
                  '<p>Minors need a parent’s or guardian’s consent.</p>')
             + qa('spa', 9, 'What if I’m late or need to cancel?',
                  '<p>Please tell us as early as you can if you need to cancel or move your time, so another guest can take it.</p>'
                  '<p>If you arrive late, <strong>your treatment may be shortened</strong> so the next appointment starts on time.</p>')
             + '<!--/c-spa-faq-->')
    m = re.search(r'(<section class="band" id="spa-faq".*?<div class="faq">.*?)(</div>\n</div></section>)', h, flags=re.S)
    if m:
        h = h[:m.end(1)] + extra + h[m.start(2):]; log.append('    faq: arrive and wear, minimum age, late or cancel')
    else:
        log.append('    !! NOT FOUND: spa FAQ')
    return tidy_view(h)


# ---------------------------------------------------------------- Soundscape (wording only: the programme is the partner's)
def soundscape(h):
    h = meta(h, desc='Soundscape at Negril FootePrints Hotel on Seven Mile Beach, Negril: a four-day beach club weekend, May 28 – 31, 2027. '
                     'Join the early list to hear first when tickets open.')
    # 3. the year in the main date, one way of writing the dates
    h = rep(h, '<div class="ss-box"><span>Friday – Monday</span><b>28 – 31 May</b></div>',
            '<div class="ss-box"><span>Friday – Monday</span><b>May 28 – 31, 2027</b></div>', '3 year in the main date')
    h = rep(h, '<div><b>28–31 May</b><span>2027, four days</span></div>', '<div><b>May 28 – 31</b><span>2027, four days</span></div>', '3 date tile')
    h = rep(h, '<strong>28 – 31 May 2027</strong>: DJ sets', '<strong>May 28 – 31, 2027</strong>: DJ sets', '3 date faq 0')
    h = rep(h, '<p><strong>28 – 31 May 2027</strong>, at FootePrints on Seven Mile Beach in Negril.</p>',
            '<p><strong>May 28 – 31, 2027</strong>, at Negril FootePrints Hotel on Seven Mile Beach in Negril, Jamaica.</p>', '3 date faq 1')
    # 5. full hotel name
    h = rep(h, '<span>Four days at FootePrints</span>', '<span>At Negril FootePrints Hotel</span>', '5 hero box: full name')
    h = rep(h, 'Soundscape is a four-day beach club weekend at FootePrints, on Seven Mile Beach in Negril. DJ sets by the water, wellness in the mornings, '
               'good food all day, and relaxed beach club evenings into the night.</p>',
            'Soundscape is a four-day beach club weekend at Negril FootePrints Hotel, on Seven Mile Beach in Negril, Jamaica. DJ sets by the water, wellness in the mornings, '
            'good food all day, and relaxed beach club evenings into the night. Hosted together by Soundscape and Negril FootePrints Hotel.</p>', '5 lede: full name + hosts')
    h = rep(h, 'alt="The infinity pool at FootePrints" loading="lazy" decoding="async"><figcaption>The infinity pool at FootePrints</figcaption>',
            'alt="The infinity pool at Negril FootePrints Hotel" loading="lazy" decoding="async"><figcaption>The infinity pool at Negril FootePrints Hotel</figcaption>',
            '5 gallery caption')
    h = rep(h, '<li><span>Three nights at FootePrints for two</span></li>', '<li><span>Three nights at Negril FootePrints Hotel for two</span></li>', '5 package')
    h = rep(h, 'A <strong>four-day beach club weekend</strong> at FootePrints on Seven Mile Beach in Negril,',
            'A <strong>four-day beach club weekend</strong> at Negril FootePrints Hotel on Seven Mile Beach in Negril,', '5 faq 0')
    h = rep(h, 'is three nights at FootePrints for two, with daily breakfast', 'is three nights at Negril FootePrints Hotel for two, with continental breakfast', '5 faq 3')
    # 4. no urgency
    h = rep(h, '<li><span>Book before places run out.</span></li>', '<li><span>Choose your package or pass when tickets open.</span></li>', '4 no urgency phrase')
    # common 18. who Doctor Bird is
    h = rep(h, '<div class="bird-door"><span>Didn’t find your question?</span>', '<div class="bird-door"><span>Didn’t find your question? Doctor Bird is our website assistant.</span>',
            'Doctor Bird explained')
    # 13. the dot never hangs at the end of a line
    h = rep(h, '<p class="ss-pillars">Music <i>·</i> Movement <i>·</i> Connection</p>',
            '<p class="ss-pillars"><span>Music</span> <span><i>·</i> Movement</span> <span><i>·</i> Connection</span></p>', '13 pillars line break')
    h = re.sub(r'<style id="fix-c-ss">.*?</style>', '', h, flags=re.S)
    h = h.replace('</head>', '<style id="fix-c-ss">.ss-pillars span{white-space:nowrap}'
                             '@media (max-width:719px){.ss-hero .ss-box:first-child b{font-size:clamp(13px,4vw,16px); white-space:nowrap}'
                             '.ss-pillars span{display:block}.ss-pillars i{display:none}}</style></head>', 1)
    return tidy_view(h)


# ---------------------------------------------------------------- All-Inclusive Plan
def all_inclusive(h):
    h = meta(h, title='All-Inclusive Plan on Seven Mile Beach | Negril FootePrints Hotel',
             desc='Negril FootePrints Hotel is a boutique hotel, not an all-inclusive resort. Add the optional All-Inclusive Plan: all meals, drinks and your minibar, '
                  'US$165 per adult per night.')
    # 3. the headline does not promise "everything"
    h = rep(h, '<h1>Everything covered, <span class="h1b">at your own pace.</span></h1>',
            '<h1>Meals and drinks covered, <span class="h1b">for your whole stay.</span></h1>', '3 headline')
    h = hero_block(h, '<div class="hero-cta">'
                      f'<a class="btn btn-main" href="{BOOK}allinclusive" target="_blank" rel="noopener" data-umami-event="ai-hero-book">Book your room</a>'
                      '<a class="hc-2" href="#ai-add" data-jump="ai-add" data-ev="ai-hero-how">How to add the plan</a></div>', 'hero-cta-c', 'all-inclusive')
    body = f'''<div class="wrap sec-body dp-top fc-top">
<p class="lede">Negril FootePrints Hotel is a boutique hotel, <b>not an all-inclusive resort</b>. Every room rate already includes continental breakfast. If you’d rather not think about the bill at all, add the <b>All-Inclusive Plan</b> to your stay.</p>
<div class="prices three fc-prices">
<div class="price"><b>US$165</b><span>per adult (13 and over), per night</span></div>
<div class="price"><b>US$100</b><span>per child 4 to 12, per night</span></div>
<div class="price"><b>Free</b><span>children 3 and under, sharing the room with two adults on the plan</span></div>
<div class="note"><b>For two adults that is US$330 per night, on top of your room rate.</b> These are final prices: no tax or service charge is added.</div>
</div>
<div class="fc-btns"><a class="btn btn-main" href="{BOOK}allinclusive" target="_blank" rel="noopener" data-umami-event="ai-book">Book your room</a><a class="btn btn-line" href="{AI_MAIL}" data-umami-event="ai-email">Email us to add the plan</a></div>
<p class="fc-note">Booking online? Add the All-Inclusive Plan as an extra when you book. <a href="#ai-add" data-jump="ai-add" data-ev="ai-how-link">How to add it</a></p>
</div>
<section class="band dark" id="ai-inc" aria-labelledby="ai-inc-h"><div class="wrap block dp-w">
<h2 class="label" id="ai-inc-h">What the plan covers</h2>
<div class="ai-cards">
<div class="ai-card"><h3>What’s included</h3><ul>
<li><span class="ic">{IC_FOOD}</span><span><b>Breakfast, lunch and dinner</b></span></li>
<li><span class="ic">{IC_GLASS}</span><span><b>Drinks:</b> water, soft drinks, juices, coffee and tea, beer, wine by the glass, cocktails and all spirits by the glass</span></li>
<li><span class="ic">{IC_BAR}</span><span><b>Your minibar</b>, restocked once a day</span></li>
</ul></div>
<div class="ai-card no"><h3>Not included</h3><p>Anything not listed as included, for example:</p><ul>
<li><span class="ic">{IC_NO}</span><span>Bottles of alcohol</span></li>
<li><span class="ic">{IC_NO}</span><span>Treatments at Audrey’s Spa</span></li>
<li><span class="ic">{IC_NO}</span><span>Airport transfers</span></li>
<li><span class="ic">{IC_NO}</span><span>Excursions</span></li>
<li><span class="ic">{IC_NO}</span><span>Experiences marked as extra</span></li>
</ul></div>
</div>
</div></section>
<section class="band" id="ai-how" aria-labelledby="ai-how-h"><div class="wrap block dp-w">
<h2 class="label" id="ai-how-h">How it works</h2>
<ul class="fc-points">
<li>The plan is for your <b>whole stay</b> and for <b>everyone staying in your room</b>.</li>
<li>The plan starts when you check in at <b>3 PM</b>. Lunch is served until 6 PM, so your first day includes lunch and dinner, and breakfast the next morning. It ends at check-out at <b>12 PM</b>.</li>
<li>A late check-out extends your room, not the plan, so lunch on your departure day is charged separately.</li>
<li>Sign your check as usual at Blushy’s Bar &amp; Grill and Gatsby’s Restaurant. Meals and drinks covered by the plan are not charged to you.</li>
</ul>
</div></section>
<section class="band dark" id="ai-add" aria-labelledby="ai-add-h"><div class="wrap block dp-w">
<h2 class="label" id="ai-add-h">How to add it</h2>
<div class="fc-ways">
<div class="gk"><h3>Booking online</h3><p>Choose your room and add the <b>All-Inclusive Plan</b> as an extra when you book.</p></div>
<div class="gk"><h3>Rooms we confirm by request</h3><p>Deluxe Suites, Pool Walk-out Rooms and Oceanfront Rooms are booked with a request form. Tick the <b>All-Inclusive Plan</b> in the form.</p></div>
<div class="gk"><h3>Already booked</h3><p>Email <a href="{AI_MAIL}">{MAIL}</a> with your name and the dates of your stay, and we add the plan to your reservation.</p></div>
</div>
<div class="fc-btns"><a class="btn btn-main" href="{BOOK}allinclusive" target="_blank" rel="noopener" data-umami-event="ai-book-2">Book your room</a><a class="btn btn-line" href="/stay/#rooms" data-umami-event="ai-rooms">See the rooms</a></div>
</div></section>
<section class="band" id="ai-faq" aria-labelledby="ai-faq-h"><div class="wrap block dp-w">
<h2 class="label" id="ai-faq-h">All-Inclusive Plan questions</h2>
<div class="faq">{qa('ai', 0, 'Is Negril FootePrints Hotel an all-inclusive resort?', '<p><strong>No.</strong> We’re a boutique hotel, and every room rate includes continental breakfast. The All-Inclusive Plan is optional: you add it only if you’d like your meals and drinks covered.</p>')}{qa('ai', 1, 'Can I add the plan for part of my stay?', '<p>The plan is for your <strong>whole stay</strong>, from check-in to check-out.</p>')}{qa('ai', 2, 'Does everyone in the room need it?', '<p><strong>Yes.</strong> The plan is for everyone staying in the room: US$165 per night for adults 13 and over, US$100 for children 4 to 12, and free for children 3 and under sharing with two adults on the plan.</p>')}{qa('ai', 3, 'What about my arrival and departure days?', '<p>The plan covers each night of your stay, from check-in at 3 PM (with lunch on your arrival day, dinner and breakfast) until check-out at 12 PM.</p><p>A late check-out doesn’t extend the plan, so lunch on your departure day is charged separately.</p>')}{qa('ai', 4, 'Is tax or service added to the plan price?', '<p><strong>No.</strong> US$165 and US$100 are final prices per person, per night. Your room rate is separate.</p>')}</div>
<p class="fc-mail">More questions about the plan? Email <a href="mailto:{MAIL}?subject=All-Inclusive%20Plan" data-umami-event="ai-email-foot">{MAIL}</a>.</p>
</div></section>
<section class="band dark" id="ai-more" aria-labelledby="ai-more-h"><div class="wrap block dp-w">
<h2 class="label" id="ai-more-h">Make more of it</h2>
{more_cards([('/stay/', 'suite.webp', 'Rooms and suites', 'Rooms from <span class="rate">$259</span> per night for two, continental breakfast included', 'ai-to-stay'),
             ('/dining/', 'dn-spread.webp', 'See the menus', 'Blushy’s Bar &amp; Grill and Gatsby’s Restaurant', 'ai-to-dining'),
             ('/airport-transfer/', 'place-wide.webp', 'Airport transfer', 'A private car from Montego Bay (MBJ), US$125 one way', 'ai-to-transfer')])}
</div></section>
'''
    h = rebuild_body(h, body, 'all-inclusive')
    return h


# ---------------------------------------------------------------- Airport transfer
def transfer(h):
    h = meta(h, desc='A private car from Montego Bay airport (MBJ) to Negril FootePrints Hotel on Seven Mile Beach: US$125 one way, US$250 round trip for 1–4 people, '
                     'taxes included.')
    h = hero_block(h, '<div class="hero-cta">'
                      f'<a class="btn btn-main" href="{TR_MAIL}" data-umami-event="tr-hero-email">Already booked? Email us</a>'
                      f'<a class="hc-2" href="{BOOK}transfer" target="_blank" rel="noopener" data-umami-event="tr-hero-book">Booking a room? Add it when you book</a></div>',
                   'hero-cta-c', 'airport-transfer')
    body = f'''<div class="wrap sec-body dp-top fc-top">
<p class="lede">We can arrange a <b>private car</b> from <b>Sangster International Airport (MBJ)</b> in Montego Bay to Negril FootePrints Hotel on Seven Mile Beach. The drive takes about <b>1 hour 30 minutes</b> without traffic.</p>
<div class="prices three fc-prices">
<div class="price"><b>US$125</b><span>one way, for 1 to 4 people</span></div>
<div class="price"><b>US$250</b><span>round trip, for 1 to 4 people</span></div>
<div class="price"><b>1 h 30</b><span>about, from Montego Bay (MBJ)</span></div>
<div class="note"><b>Taxes are included.</b> Each extra person: US$25. For more than 4 people, email us so we can arrange the right vehicle.</div>
</div>
<div class="fc-btns"><a class="btn btn-main" href="{TR_MAIL}" data-umami-event="tr-email">Already booked? Email us</a><a class="btn btn-line" href="{BOOK}transfer" target="_blank" rel="noopener" data-umami-event="tr-book">Booking a room? Add it when you book</a></div>
</div>
<section class="band dark" id="tr-how" aria-labelledby="tr-how-h"><div class="wrap block dp-w">
<h2 class="label" id="tr-how-h">How to book</h2>
<div class="fc-ways two">
<div class="gk"><h3>Booking your room online?</h3><p>Add <b>Airport transfer</b>, one way or round trip, as an extra when you book.</p></div>
<div class="gk"><h3>Already booked?</h3><ol class="steps">
<li><span>Email <a href="{TR_MAIL}">{MAIL}</a> with your name, the dates of your stay, your flight number and arrival time, how many people are travelling, and whether you need one way or round trip.</span></li>
<li><span>We reply within 24–48 hours to confirm your car.</span></li>
<li><span>Your driver takes you from Montego Bay (MBJ) to the hotel in about 1 hour 30 minutes.</span></li>
</ol></div>
</div>
</div></section>
<section class="band" id="tr-drive" aria-labelledby="tr-drive-h"><div class="wrap block dp-w">
<h2 class="label" id="tr-drive-h">Driving yourself?</h2>
<p class="fc-p">We’re on Norman Manley Boulevard, right in the middle of Seven Mile Beach, Negril. From Ocho Rios it’s about 3 hours, and from Kingston about 4 hours.</p>
<p class="fc-p">Parking on site is free for hotel guests and visitors. There’s one car park, shared by everyone.</p>
<div class="fc-btns"><a class="btn btn-line" href="{MAPS}" target="_blank" rel="noopener" data-umami-event="tr-maps">Open in Google Maps</a><a class="btn btn-main" href="{BOOK}transfer" target="_blank" rel="noopener" data-umami-event="tr-book-2">Book your room</a></div>
<p class="fc-mail">Questions about your transfer? Email <a href="mailto:{MAIL}?subject=Airport%20transfer" data-umami-event="tr-email-foot">{MAIL}</a>. We reply within 24–48 hours.</p>
</div></section>
<section class="band dark" id="tr-more" aria-labelledby="tr-more-h"><div class="wrap block dp-w">
<h2 class="label" id="tr-more-h">Make more of it</h2>
{more_cards([('/stay/', 'suite.webp', 'Rooms and suites', 'Rooms from <span class="rate">$259</span> per night for two, continental breakfast included', 'tr-to-stay'),
             ('/all-inclusive/', 'dn-spread.webp', 'All-Inclusive Plan', 'Optional: meals, drinks and your minibar. We’re a boutique hotel, not an all-inclusive resort', 'tr-to-ai'),
             ('/dining/', 'gatsbys.webp', 'Dining', 'Gatsby’s Restaurant and Blushy’s Bar &amp; Grill', 'tr-to-dining')])}
</div></section>
'''
    h = rebuild_body(h, body, 'airport-transfer')
    return h


PAGES = [('day-pass', day_pass), ('spa', spa), ('soundscape', soundscape), ('all-inclusive', all_inclusive), ('airport-transfer', transfer)]


def main():
    for rel, fn in PAGES:
        f = ROOT / rel / 'index.html'
        old = f.read_text(encoding='utf-8')
        log.append(rel)
        new = assets(fn(old))
        if new != old:
            f.write_text(new, encoding='utf-8'); log.append('    written')
        else:
            log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
