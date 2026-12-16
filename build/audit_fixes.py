#!/usr/bin/env python3
"""Audit fixes, 15-16 Dec 2026 (eight-lens review). Re-runnable: the output is the same on every run.
Run order: make_kids.py -> home_edits.py -> launch_links.py -> audit_fixes.py -> menu_sync.py
Usage: python3 build/audit_fixes.py            (all pages)
       python3 build/audit_fixes.py --skip-menus   (leave the five menu pages alone)
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public'
MENUS = {'dining/breakfast', 'dining/lunch', 'dining/dinner', 'dining/drinks', 'dining/kids'}
SKIP_MENUS = '--skip-menus' in sys.argv
log = []

CSS = r'''<style id="audit-css">
/* cookie notice: a slim bar that never covers the first screen */
.cookie{max-width:none; left:10px; right:10px; padding:9px 12px; display:grid; grid-template-columns:1fr auto; align-items:center; gap:10px; border-radius:14px}
.cookie p{font-size:11.5px; line-height:1.35}
.cookie .cookie-b{gap:6px}
.cookie button{min-height:34px; padding:0 12px; font-size:13px}
body:has(.view.has-bar) .cookie{bottom:calc(80px + env(safe-area-inset-bottom,0px))}
@media (min-width:900px){
  .cookie{left:18px; right:auto; width:380px; grid-template-columns:1fr; padding:12px 14px}
  .cookie p{font-size:12.5px}
}
/* no light strip under the footer */
.view.has-bar{padding-bottom:0}
.view.has-bar footer{padding-bottom:calc(110px + env(safe-area-inset-bottom,0px))}
/* first-screen action */
#doors{scroll-margin-top:84px}
.hero-cta{display:flex; flex-wrap:wrap; gap:10px; margin-top:8px}
.hero-cta .btn{width:auto; min-height:46px; padding:0 22px; flex:0 0 auto}
.hero-cta .hc-2{display:inline-flex; align-items:center; min-height:46px; padding:0 20px; border-radius:var(--r-btn,12px); border:1px solid rgba(255,255,255,.6); color:#fff; font-weight:600; font-size:15px; background:rgba(10,44,50,.25); cursor:pointer; font-family:inherit; text-decoration:none}
@media (max-width:719px){ .hero-cta .btn, .hero-cta .hc-2{flex:1 1 auto; justify-content:center; padding:0 14px; font-size:14.5px} }
/* contacts: email first, WhatsApp after the phone */
.cgrid.dpc{grid-template-columns:2fr 1fr 1fr}
.cgrid.dpc a[href^="mailto"]{order:-2}
.cgrid.dpc a[href^="tel"]{order:-1}
/* laptop: a wider column */
@media (min-width:1180px){
  .sec-body, .wrap.sec-body, .wrap.dp-w{max-width:1120px}
  .faq{max-width:none}
  .sec-hero .cap .wrap, .topbar .wrap, .menu-head .wrap{max-width:1120px}
}
/* Stay: room cards all the same size on a laptop, photo always on the left */
@media (min-width:900px){
  #rooms .rcard, #rooms .rcard:nth-child(even){grid-template-columns:1.12fr 1fr!important; height:468px}
  #rooms .rcard:nth-child(even) .rc-pic{order:0}
  #rooms .rcard .rc-pic{min-height:0}
  #rooms .rcard .room-body{gap:10px; padding:22px 30px!important}
  #rooms .rcard h3{white-space:nowrap}
  #rooms .rcard .direct-line{padding:8px 12px; font-size:12.5px; line-height:1.4}
  #rooms .rcard .direct-line b{display:inline; margin-right:6px}
  #rooms .rcard .direct-line span{display:inline}
  #rooms .rcard .rc-facts{gap:6px}
}
@media (min-width:900px) and (max-width:1179px){ #rooms .rcard, #rooms .rcard:nth-child(even){height:548px} }
</style>'''


def sub1(html, old, new, name, required=True):
    """Replace old with new everywhere; fine if already replaced."""
    if old in html:
        log.append(f'    {name}: {html.count(old)}')
        return html.replace(old, new)
    if required and new not in html:
        log.append(f'    !! {name}: NOT FOUND')
    return html


def hero_cta(html, inner, name):
    html = re.sub(r'<div class="hero-cta">.*?</div><!--/hero-cta-->', '', html, flags=re.S)
    block = f'<div class="hero-cta">{inner}</div><!--/hero-cta-->'
    m = re.search(r'(<header class="sec-hero".*?)(</div></div></header>)', html, flags=re.S)
    if not m:
        log.append(f'    !! hero-cta {name}: hero not found')
        return html
    return html[:m.end(1)] + block + html[m.start(2):]


def topbar(html, first, rest, attrs):
    # header button = the action of this page
    return re.sub(r'<a class="bk"[^>]*>.*?</a>',
                  f'<a class="bk" {attrs}><span>{first}</span><span class="bk-x">&nbsp;{rest}</span></a>',
                  html, count=1, flags=re.S)


def doors_id(html):
    return re.sub(r'<div class="doors( two)?">', lambda m: '<div id="doors" class="doors' + (m.group(1) or '') + '">', html, count=1)


DP = 'https://reserve.negrilfooteprints.com/daypass/?utm_source=website&utm_medium=site&utm_campaign=daypass'
TB = 'https://reserve.negrilfooteprints.com/table/?utm_source=website&utm_medium=site&utm_campaign=gatsbys'


def page(rel, html):
    # ---- all pages
    html = re.sub(r'<style id="audit-css">.*?</style>', '', html, flags=re.S)
    html = html.replace('</head>', CSS + '</head>', 1)
    html = sub1(html, 'hospitality tax', 'accommodation tax', 'accommodation tax', False)
    html = re.sub(r'(<(?:span|b) class="rate"[^>]*>\$\d+</(?:span|b)>) for two', r'\1 per night for two', html)
    html = sub1(html, '<b>Our best rate</b><span>Booking with us directly always gets you our best rate.</span>',
                '<b>Book with the hotel</b><span>You deal with us directly, from your first question to check-out.</span>',
                'best rate', False)
    html = sub1(html, 'We reply within 24–48 hours.</p></div></article>',
                'No payment now. We check your dates and reply by email within 24–48 hours.</p></div></article>',
                'request note', False)

    if rel == 'stay':
        html = hero_cta(html, '<button class="btn btn-main" type="button" data-dates-open="" data-umami-event="stay-hero-dates">Check dates &amp; book</button>'
                              '<a class="hc-2" href="#rooms" data-jump="rooms" data-ev="stay-hero-rooms">See the rooms</a>', rel)
        html = sub1(html, '</span> per night for two</span><h1>', '</span> per night</span><h1>', 'eyebrow', False)
        html = sub1(html, '<span>per room for two</span>', '<span>per night, for two</span>', 'hero fact')
        html = re.sub(r'<a href="https://wa\.me/[^"]*" target="_blank" rel="noopener" data-umami-event="transfer">(<span class="t">Airport transfers</span><span class="m">)From Montego Bay: private car for up to 4 people, \$125 one way or \$250 round trip(</span></a>)',
                      r'<a href="/airport-transfer/" data-umami-event="transfer">\1From Montego Bay: private car for up to 4 people, $125 one way or $250 round trip, taxes included\2', html)
        if 'href="/airport-transfer/" data-umami-event="transfer"' not in html:
            log.append('    !! stay transfer link NOT FOUND')

    if rel == 'day-pass':
        html = topbar(html, 'Reserve', 'your day', f'href="{DP}" target="_blank" rel="noopener" data-umami-event="topbar-daypass"')
        html = hero_cta(html, f'<a class="btn btn-main" href="{DP}" target="_blank" rel="noopener" data-umami-event="daypass-hero">Reserve your day</a>', rel)
        # one action in the floating bar: WhatsApp stays in Contacts
        html = re.sub(r'(<div class="bar[^"]*"[^>]*><a class="a1"[^>]*>Reserve your day</a>)<a class="a2" href="https://wa\.me/[^"]*"[^>]*>.*?</a>', r'\1', html, flags=re.S)

    if rel == 'dining':
        html = topbar(html, 'Reserve', 'a table', f'href="{TB}" target="_blank" rel="noopener" data-umami-event="topbar-table"')
        html = hero_cta(html, f'<a class="btn btn-main" href="{TB}" target="_blank" rel="noopener" data-umami-event="dining-hero-reserve">Reserve a table at Gatsby’s</a>'
                              '<a class="hc-2" href="#dn-menus" data-jump="dn-menus" data-ev="dining-hero-menus">See the menus</a>', rel)
        html = sub1(html, 'Welcome; kids’ menu coming soon',
                    'Welcome · <a href="/dining/kids/">Little Explorers kids’ menu</a> · high chairs', 'kids menu')

    if rel == 'spa':
        html = html.replace('Book a treatment', 'Request a treatment')
        html = topbar(html, 'Request', 'a treatment', 'href="#" role="button" data-spa-book onclick="event.preventDefault()" data-umami-event="topbar-spa"')
        html = hero_cta(html, '<button class="btn btn-main" type="button" data-spa-book data-umami-event="spa-hero-book">Request a treatment</button>', rel)

    if rel == 'celebrations':
        html = doors_id(html)
        html = topbar(html, 'Plan', 'your event', 'href="#doors" data-umami-event="topbar-events"')
        html = hero_cta(html, '<button class="btn btn-main" type="button" data-cel-open="Wedding" data-umami-event="events-hero-wed">Plan your wedding</button>'
                              '<button class="hc-2" type="button" data-cel-open="Birthday" data-umami-event="events-hero-party">Plan a celebration</button>', rel)
        # capacity is not confirmed by the hotel: no number until it is
        html = sub1(html, 'From an elopement for two to a celebration for 150, with packages', 'From an elopement for two to a celebration with the whole hotel, with packages', 'cap door')
        html = sub1(html, '<b>2 to ~150</b><span>guests</span>', '<b>From 2</b><span>guests, to the whole hotel</span>', 'cap facts')
        html = sub1(html, 'or a celebration for 150 with the whole hotel for your guests', 'or a larger celebration with the whole hotel for your guests', 'cap lead')
        html = sub1(html, '<span class="ld-n">150</span><span class="ld-x"><b>Everyone you love</b><span>A custom wedding for up to about 150 guests, with all 32 rooms for your guests.</span>',
                    '<span class="ld-n">50+</span><span class="ld-x"><b>Everyone you love</b><span>A larger custom wedding, designed with you, with all 32 rooms for your guests.</span>', 'cap ladder 1')
        html = sub1(html, '<span class="ld-n">150</span><span class="ld-x"><b>A big milestone</b><span>Receptions for up to about 150 guests.</span>',
                    '<span class="ld-n">64+</span><span class="ld-x"><b>A big milestone</b><span>A bigger reception: tell us your number and we’ll tell you what works.</span>', 'cap ladder 2')
        html = sub1(html, 'to a reception for <strong>about 150 guests</strong>.', 'to <strong>a larger reception</strong>: tell us your number and we’ll tell you what works.', 'cap faq')

    if rel == 'retreats':
        html = doors_id(html)
        html = topbar(html, 'Plan', 'a retreat', 'href="#doors" data-umami-event="topbar-retreats"')
        html = hero_cta(html, '<button class="btn btn-main" type="button" data-corp-open data-umami-event="retreats-hero-corp">Plan a corporate retreat</button>'
                              '<button class="hc-2" type="button" data-host-open data-umami-event="retreats-hero-host">Host a retreat</button>', rel)

    if rel == 'work-with-us':
        html = doors_id(html)
        html = topbar(html, 'Apply', 'or get in touch', 'href="#doors" data-umami-event="topbar-work"')
        html = hero_cta(html, '<a class="btn btn-main" href="https://tally.so/r/kdpAAd" target="_blank" rel="noopener" data-umami-event="work-hero-apply">Apply as a creator or model</a>'
                              '<a class="hc-2" href="mailto:media@negrilfooteprints.com?subject=Partnership%20%2F%20press%20enquiry" data-umami-event="work-hero-media">Email our media team</a>', rel)
    return html


def main():
    for f in sorted(ROOT.rglob('index.html')):
        rel = str(f.parent.relative_to(ROOT)).replace('\\', '/')
        rel = '' if rel == '.' else rel
        if SKIP_MENUS and rel in MENUS:
            continue
        old = f.read_text(encoding='utf-8')
        log.append(f'{rel or "home"}')
        new = page(rel, old)
        if new != old:
            f.write_text(new, encoding='utf-8')
            log.append('    written')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
