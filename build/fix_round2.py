#!/usr/bin/env python3
"""Second review (18 Dec 2026), block 1: the critical fixes. Re-runnable: a second run changes nothing.
Runs at the very END of the chain:
  audit_fixes -> fix_home_stay -> fix_dining -> fix_daypass_spa_etc -> fix_events_work_privacy -> fix_sitewide
  -> design_home -> design_stay -> design_dining -> design_daypass -> design_spa -> design_plan_transfer
  -> design_soundscape -> design_celebrations -> design_retreats -> design_work -> menu_sync -> design_menus
  -> design_sitewide -> fix_round2
  python3 build/fix_round2.py
Always re-run it after any of the scripts above (they re-create the footer, the popup, the blocks it patches).

What it does (public/**/index.html and public/404.html, plus assets/site-0.d5387779.js patched in place)
 1. Cookie notice: a slim strip docked to the very bottom on every width; while it is visible the sticky bottom
    bar sits above it and the home hero is shorter on laptops. Text, link, both buttons and the consent logic stay.
    The email-list popup is taken off /soundscape/ (the page has its own form).
 2. Home: the line about rooms requested directly under the date bar; on phones the hero rooms pill becomes
    the secondary (outline) action, "Check availability" stays the one Seafoam button.
 3. Stay: "$165 is the final price: no tax or service is added." (passport, section 9: stated for $165 only);
    every control that opens the room request form is called "Request this room" (all pages: the room sheets are shared).
 4. Dining: "One day, from breakfast to dinner"; "My order" bar with a solid background on the five menu pages;
    Kids: "Explore with a grown-up." and stops that don't send a child to the water.
 5. Retreats, phone: the Call / WhatsApp contact cards.
 6. Spa: "For today or tomorrow, call +1 (876) 601-0028." next to the 24–48 hours promise.
 7. Footer and menu drawer: All-Inclusive Plan, Airport transfer; the phone in the footer.
 8. Doctor Bird: the visitor's typed words are no longer sent to the analytics counter (site-0.d5387779.js).
"""
import pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
JS_ASSET = PUB / 'assets' / 'site-0.d5387779.js'
SID = 'fix_round2'
MENUS = {'dining/breakfast', 'dining/lunch', 'dining/dinner', 'dining/drinks', 'dining/kids'}
log = []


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


def ins(t, key, block, anchor, before=True, name=None):
    """Insert <!--r2:key-->block<!--/r2:key--> before/after the first anchor (own old copy is stripped first)."""
    i = t.find(anchor)
    if i < 0:
        note(f'    !! NOT FOUND: {name or key}'); return t
    if not before: i += len(anchor)
    note(f'    {name or key}')
    return t[:i] + f'<!--r2:{key}-->{block}<!--/r2:{key}-->' + t[i:]


def strip_own(t):
    t = re.sub(r'<style id="%s-css">.*?</style>\n?' % SID, '', t, flags=re.S)
    t = re.sub(r'<script id="%s-js">.*?</script>\n?' % SID, '', t, flags=re.S)
    t = re.sub(r'<!--r2:([a-z0-9-]+)-->.*?<!--/r2:\1-->', '', t, flags=re.S)
    return t


def put(t, block, before):
    i = t.rfind(before)
    if i < 0: note(f'    !! NOT FOUND: {before}'); return t
    return t[:i] + block + t[i:]


# ---------------------------------------------------------------- CSS
CSS_ALL = r'''
/* fix_round2.py (18 Dec 2026) — 1. cookie notice: a slim strip docked to the bottom, never over the first-screen actions */
body .cookie#cookie:not([hidden]){left:0; right:0; bottom:0; width:auto; max-width:none; margin:0; border-radius:0; display:grid; grid-template-columns:minmax(0,1fr) auto; align-items:center; gap:8px;
  padding:6px 10px calc(6px + env(safe-area-inset-bottom,0px)) 14px; border-top:1px solid rgba(255,255,255,.16); box-shadow:0 -6px 22px rgba(0,0,0,.16)}
body .cookie#cookie p{font-size:11px; line-height:1.32; text-wrap:pretty}
body .cookie#cookie .cookie-b{gap:2px; align-items:center}
body .cookie#cookie button{min-height:44px; font-size:13.5px}
body .cookie#cookie button.ck-out{min-height:44px; padding:0 9px; font-size:12.5px; white-space:nowrap}
body .cookie#cookie button.ok{min-width:54px; padding:0 16px}
body .cookie#cookie a:focus-visible, body .cookie#cookie button:focus-visible{outline:2px solid #fff; outline-offset:2px}
html.r2-ck .bar{bottom:var(--r2-ck,72px)}
html.r2-ck .bird-fab{opacity:0; pointer-events:none}
html.r2-ck body{padding-bottom:var(--r2-ck,72px)}
@media (min-width:760px){
  body .cookie#cookie:not([hidden]){gap:22px; padding:4px max(22px, calc((100vw - 1180px) / 2)) calc(4px + env(safe-area-inset-bottom,0px))}
  body .cookie#cookie p{font-size:12.5px; line-height:1.4}
  body .cookie#cookie .cookie-b{gap:8px}
  body .cookie#cookie button.ok{min-height:36px; margin:4px 0; padding:0 22px}
}
/* 7. footer: the phone sits with the address and the email */
.dsw-f .dsw-f-ic.r2-tel span{white-space:nowrap}
'''

CSS_HOME = r'''
/* 2. home: the rooms that are requested directly + one primary action on the phone first screen */
.dh-bar .r2-req{margin:14px 4px 2px; font-size:14px; line-height:1.5; color:var(--ink-soft,#4A5F63); text-align:center}
.dh-bar .r2-req a{display:inline-block; padding:6px 0; margin:-6px 0; color:var(--seafoam-ink,#0C4A3F); font-weight:600; text-decoration:underline; text-underline-offset:3px; text-decoration-color:var(--seafoam,#7DD3BC); white-space:nowrap}
.dh-bar .r2-req a:focus-visible{outline:2px solid var(--ocean-deep,#0A2C32); outline-offset:2px; border-radius:4px}
@media (max-width:899px){
  .dh-bar{padding-bottom:14px}
  .hub-hero{transition:min-height .25s ease}
  html.r2-ck .hub-hero{min-height:calc(72vh - var(--r2-ck,72px)); min-height:calc(72svh - var(--r2-ck,72px))}
  .hub-hero a.rooms-pill{background:rgba(10,44,50,.38); border:1.4px solid rgba(255,255,255,.78); color:#fff; box-shadow:none; -webkit-backdrop-filter:blur(6px); backdrop-filter:blur(6px)}
  .hub-hero a.rooms-pill .l1, .hub-hero a.rooms-pill .l1 b, .hub-hero a.rooms-pill .rate{color:#fff}
  .hub-hero a.rooms-pill .l2, .hub-hero a.rooms-pill .l3{color:rgba(255,255,255,.88)}
  .hub-hero a.rooms-pill:hover{background:rgba(10,44,50,.55)}
}
@media (min-width:900px){
  .dh-bar .r2-req{margin:6px 8px 0; text-align:left; font-size:14.5px}
  .dh-under{margin-top:16px}
  .hub-hero{min-height:max(600px, calc(88vh - 44px))}
  html.r2-ck .hub-hero{min-height:max(560px, calc(88vh - 44px - var(--r2-ck,46px)))}
}
'''

CSS_STAY = r'''
/* 3. Stay: the plan price is final */
.r2-final{margin:10px 0 0; font-weight:600; color:var(--ink,#16343A)}
'''

CSS_MENU = r'''
/* 4. "My order" bar: a solid background, above the page text */
.menu-view .bar.ord-bar{z-index:35; background:rgba(253,252,250,.97)!important; border-top:1px solid rgba(22,52,58,.12)!important; padding-top:8px!important; box-shadow:0 -8px 22px rgba(10,44,50,.08)}
#view-menu-dinner .bar.ord-bar{background:#0A2C32!important; border-top:1px solid rgba(255,255,255,.16)!important; box-shadow:0 -8px 22px rgba(0,0,0,.28)}
#view-menu-dinner .bar.ord-bar .a1{background:#0F3D44; box-shadow:inset 0 0 0 1px rgba(255,255,255,.24)}
'''

CSS_KIDS = r'''
.dm-map .r2-grown{margin:6px 0 0; font-weight:600; font-size:15px; line-height:1.4; color:var(--seafoam-ink,#0C4A3F)}
'''

CSS_RETREATS = r'''
/* 5. Retreats, phone: Call and WhatsApp side by side, full cards */
@media (max-width:759px){
  #view-retreats .cgrid.dpc, .cgrid.dpc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .cgrid.dpc > .cc{grid-column:auto; min-width:0; padding:14px 14px}
  .cgrid.dpc > .cc.wide{grid-column:1 / -1; padding:16px 18px}
  .cgrid.dpc > .cc:not(.wide) b{font-size:15px; white-space:nowrap; letter-spacing:-.01em}
}
@media (max-width:359px){ .cgrid.dpc > .cc:not(.wide){grid-column:1 / -1} }
'''

CSS_SPA = r'''
/* 6. Spa: the quick way for today or tomorrow */
.r2-soon a{color:inherit; font-weight:600; text-decoration:underline; text-underline-offset:3px; text-decoration-color:var(--seafoam,#7DD3BC); white-space:nowrap; display:inline-block; padding:8px 0; margin:-8px 0}
p.r2-soon{margin:14px 0 0; font-size:15px; line-height:1.5}
p.cta-note.r2-soon{margin-top:4px; font-size:inherit}
p.cta-note + p.cta-note.r2-soon{font-size:13.5px}
'''

JS_ALL = r'''
(function(){  // fix_round2.py: while the cookie strip is visible, the sticky bottom bar sits above it
  var c = document.getElementById('cookie'), h = document.documentElement; if (!c) return;
  function upd(){ var on = !c.hidden; h.classList.toggle('r2-ck', on); h.style.setProperty('--r2-ck', (on ? c.offsetHeight : 0) + 'px'); }
  if (window.MutationObserver) new MutationObserver(upd).observe(c, {attributes: true, attributeFilter: ['hidden']});
  window.addEventListener('resize', upd); window.addEventListener('load', upd); upd();
})();
'''

TEL = '+1 (876) 601-0028'
TEL_HREF = 'tel:+18766010028'
I_TEL = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3.5h2.7l1.4 4-1.9 1.4a12 12 0 0 0 6.300 6.300l1.400-1.900 4 1.400v2.700'
         'a2 2 0 0 1-2.200 2A16.500 16.500 0 0 1 4.600 5.700a2 2 0 0 1 2-2.200z"/></svg>')


# ---------------------------------------------------------------- 7. footer + menu drawer
def footer_and_menu(t):
    a = '<a href="/stay/" data-umami-event="footer-stay">Stay</a>'
    add = ('<a href="/all-inclusive/" data-umami-event="footer-allinclusive">All-Inclusive Plan</a>'
           '<a href="/airport-transfer/" data-umami-event="footer-transfer">Airport transfer</a>')
    if add not in t:
        if a in t: t = t.replace(a, a + add, 1); note('    footer: All-Inclusive Plan, Airport transfer')
        else: note('    !! NOT FOUND: footer link "Stay"')
    mail = '<span>reservations@negrilfooteprints.com</span></a><a class="dsw-f-btn"'
    tel = (f'<a class="dsw-f-ic r2-tel" href="{TEL_HREF}" data-umami-event="footer-phone">{I_TEL}<span>{TEL}</span></a>')
    if 'data-umami-event="footer-phone"' not in t:
        if mail in t: t = t.replace(mail, mail.replace('<a class="dsw-f-btn"', tel + '<a class="dsw-f-btn"'), 1); note('    footer: phone')
        else: note('    !! NOT FOUND: footer email (for the phone)')
    if 'data-umami-event="menu-allinclusive"' not in t:
        m = re.search(r'<a href="/stay/" data-umami-event="menu-stay">.*?</a>', t, flags=re.S)
        if m:
            new = ('<a href="/all-inclusive/" data-umami-event="menu-allinclusive"><span class="n">All-Inclusive Plan</span>'
                   '<span class="d">Optional: meals and drinks for your whole stay</span></a>'
                   '<a href="/airport-transfer/" data-umami-event="menu-transfer"><span class="n">Airport transfer</span>'
                   '<span class="d">Private car from Montego Bay airport</span></a>')
            t = t[:m.end()] + new + t[m.end():]; note('    menu drawer: All-Inclusive Plan, Airport transfer')
        else: note('    !! NOT FOUND: menu drawer link "Stay"')
    return t


# ---------------------------------------------------------------- 3b. one name for the room request
def request_label(t):
    def f(m):
        return m.group(1) + 'Request this room' + m.group(3)
    t2, n = re.subn(r'(<button\b[^>]*\bdata-room-req="[^"]*"[^>]*>)(or request by email|Request by email)(</button>)', f, t)
    if n: note(f'    room request buttons renamed "Request this room": {n}')
    return t2


# ---------------------------------------------------------------- pages
def home(t):
    line = ('<p class="r2-req">Oceanfront, Pool Walk-out and Deluxe rooms are requested directly with us. '
            '<a href="/stay/#rooms" data-umami-event="home-bar-all-rooms">See all rooms</a></p>')
    return ins(t, 'home-req', line, '<div class="dh-under">', before=True, name='home: rooms requested directly (under the date bar)')


def stay(t):
    line = '<p class="small-p r2-final">$165 is the final price: no tax or service is added.</p>'
    return ins(t, 'stay-final', line, '<p class="small-p muted-p">The plan follows your room nights', before=True,
               name='stay: "$165 is the final price" in the All-Inclusive Plan block')


def dining(t):
    return rep(t, 'One day, <em class="dd-u">three tables</em>', 'One day, <em class="dd-u">from breakfast to dinner</em>',
               'dining: heading of the day ruler')


def kids(t):
    t = ins(t, 'kids-grown', '<p class="r2-grown">Explore with a grown-up.</p>', 'The explorer’s <em>map</em></h2>', before=False,
            name='kids: "Explore with a grown-up."')
    t = rep(t, '</small>Find the infinity pool and its lifeguard</span>', '</small>Spot the infinity pool and its lifeguard</span>', 'kids: pool stop')
    t = rep(t, '</small>Find the beach and spot the sea</span>', '</small>Spot the sea from where you sit</span>', 'kids: sea stop')
    return t


def spa(t):
    soon = (f'For today or tomorrow, call <a href="{TEL_HREF}" data-umami-event="spa-call-today">{TEL}</a>.')
    # a line of its own: fix_daypass_spa_etc.py and design_spa.py look for the exact <p class="cta-note">…</p>
    t = ins(t, 'spa-soon-1', f'<p class="cta-note r2-soon">{soon}</p>',
            '<p class="cta-note">It takes a minute. Our front desk replies by email within 24–48 hours to confirm your time.</p>',
            before=False, name='spa: first screen, today or tomorrow')
    a = '<li>Come to the spa at your time and pay by card.</li>'
    i = t.find(a); j = t.find('</ol>', i) if i >= 0 else -1
    if j < 0: note('    !! NOT FOUND: spa: "How booking works" steps'); return t
    note('    spa: "How booking works", today or tomorrow')
    return t[:j + 5] + f'<!--r2:spa-soon-2--><p class="r2-soon">{soon}</p><!--/r2:spa-soon-2-->' + t[j + 5:]


def soundscape(t):
    t2 = re.sub(r'<!--dsw:pop-->.*?<!--/dsw:pop-->\n?', '', t, flags=re.S)
    if t2 != t: note('    soundscape: the email-list popup removed (the page has its own form)')
    elif 'id="dsw-pop"' in t: note('    !! NOT FOUND: soundscape: popup markers')
    return t2


def page(path):
    rel = path.parent.relative_to(PUB).as_posix() if path.name == 'index.html' else path.name
    if rel == '.': rel = 'home'
    t0 = path.read_text(encoding='utf-8'); n0 = len(log)
    t = strip_own(t0)
    css = CSS_ALL
    t = footer_and_menu(t)
    t = request_label(t)
    if rel == 'home': t = home(t); css += CSS_HOME
    if rel == 'stay': t = stay(t); css += CSS_STAY
    if rel == 'dining': t = dining(t)
    if rel in MENUS: css += CSS_MENU
    if rel == 'dining/kids': t = kids(t); css += CSS_KIDS
    if rel == 'retreats':
        css += CSS_RETREATS
        if 'cgrid dpc' not in t: note('    !! NOT FOUND: retreats: contact grid .cgrid.dpc')
    if rel == 'spa': t = spa(t); css += CSS_SPA
    if rel == 'soundscape': t = soundscape(t)
    if 'id="cookie"' not in t: note('    !! NOT FOUND: cookie notice')
    t = put(t, f'<style id="{SID}-css">{css}</style>\n', '</head>')
    t = put(t, f'<script id="{SID}-js">{JS_ALL}</script>\n', '</body>')
    for w in ('399-4707', 'equest by email'):
        if w in t: note(f'    !! still on the page: {w}')
    changed = t != t0
    if changed: path.write_text(t, encoding='utf-8')
    log.insert(n0, f'{rel}: {"written" if changed else "no change"}')


# ---------------------------------------------------------------- 8. Doctor Bird: no typed words in analytics
BIRD_PATCH = [
    ("track('bird-unsure', {q: text.slice(0, 60)});", "track('bird-unsure');", 'bird-unsure without the typed question'),
    ("var t = text.slice(0, 60); if (!/@|\\d{5}/.test(t)) track('bird-nomatch', {q: t});", "track('bird-nomatch');",
     'bird-nomatch without the typed question'),
    ("track('bird-go', {to: (e.target.closest('a').getAttribute('href') || '').slice(0, 60)});",
     "track('bird-go', {to: (e.target.closest('a').getAttribute('href') || '').split('?')[0].slice(0, 60)});",
     'bird-go: the link without its query (a WhatsApp / email link carries the question)'),
]


def bird():
    if not JS_ASSET.exists(): note(f'!! NOT FOUND: {JS_ASSET.name}'); return
    t0 = JS_ASSET.read_text(encoding='utf-8'); t = t0; n0 = len(log)
    for old, new, name in BIRD_PATCH:
        if old in t: t = t.replace(old, new); note(f'    {name}')
        elif new not in t: note(f'    !! NOT FOUND: {name}')
    for w in ("{q: text", "{q: t}"):
        if w in t: note(f'    !! still in the script: {w}')
    if t != t0: JS_ASSET.write_text(t, encoding='utf-8')
    log.insert(n0, f'assets/{JS_ASSET.name}: {"written" if t != t0 else "no change"}')


def main():
    pages = sorted(PUB.glob('**/index.html')) + [PUB / '404.html']
    for p in pages: page(p)
    bird()
    print('\n'.join(log))
    bad = [l for l in log if '!!' in l]
    print(f'\nfix_round2: {len(pages)} pages, {len(bad)} warnings')


if __name__ == '__main__':
    main()
