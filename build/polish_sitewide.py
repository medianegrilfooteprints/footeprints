#!/usr/bin/env python3
"""Site-wide polish (Karina's list of 17 Dec 2026, evening: section 1, plus 2.6 and 2.7).
Every page of public/ (all index.html and 404.html). Re-runnable: a second run changes nothing.
Runs at the very END of the chain, after rhythm_c.py:
  ... -> design_sitewide -> fix_round2 -> fix_round3 -> feature_dates -> rhythm_a -> rhythm_b -> rhythm_c -> polish_sitewide
  python3 build/polish_sitewide.py
Always re-run it after any earlier script. Nothing in public/assets is touched.

What it does
  1.1 FAQ: the most asked questions come first (FAQ below), the list shows the first few and a button
      "Show all N questions" opens the rest in place (the button lives inside <div class="faq">, the questions
      are hidden by the script only, so without JavaScript every question is visible). "Ask Doctor Bird" sits
      right under the short list on every page with questions.
  1.2 Contacts: the same three groups as on the home page (Email -> Phone and WhatsApp -> Address), built from the
      page's own cards (its email, subjects, WhatsApp text and analytics names are kept), the map under them.
  1.3 Airport transfer and All-Inclusive Plan get that contacts block before the footer.
  1.4 Menu: "Home" stays in the menu on the home page too (marked as the current page).
  1.5 Menu: "On this page" as chips, WhatsApp and Call as buttons with icons.
  1.6 Photos appear softly on scroll (class set by the script only; first screen, heroes, room cards, menus skipped).
  1.7 Short card texts wrap without a lonely last word (text-wrap: balance / pretty, a small fallback for old Safari).
  1.8 Galleries open a photo large on click (the look of the home page viewer): Dining, Day Pass, Soundscape,
      Celebrations, Retreats, Work with us. Home and Stay already have it (site-2).
  2.6 Home, Good to know, "Your day": the four tags get air and fill the card.
"""
import pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'polish_sitewide'
log = []


def note(s): log.append(s)


def section(h, sid):
    m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % re.escape(sid), h, flags=re.S)
    return (m.start(), m.end()) if m else None


# ------------------------------------------------------------------ icons (the ones the home page contacts use)
I_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/></svg>'
I_TEL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M5 3h3.5l1.7 4.3-2.2 1.4a11 11 0 0 0 5.3 5.3l1.4-2.2L19 13.5V17a2 2 0 0 1-2 2A15 15 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>'
I_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></svg>'
I_DOWN = '<svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M4 7l5 5 5-5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

MAPS = 'https://maps.google.com/?cid=14330021778143336711'
MAP = ('<div class="c-map"><iframe title="Map: FootePrints on Seven Mile Beach, Negril" loading="lazy" referrerpolicy="no-referrer" '
       'src="https://maps.google.com/maps?q=18.30826,-78.33790&amp;t=k&amp;z=17&amp;hl=en&amp;ie=UTF8&amp;iwloc=&amp;output=embed"></iframe>'
       '<a class="c-map-link" href="' + MAPS + '" target="_blank" rel="noopener" data-umami-event="map-open">Open in Google Maps</a></div>')


# ------------------------------------------------------------------ 1.2 / 1.3 contacts
def c_wa(ev, text):
    return (f'<a class="cc" href="https://wa.me/18558223591?text={text}" target="_blank" rel="noopener" data-umami-event="{ev}">'
            f'<span class="k">{I_WA}WhatsApp · for quick questions</span><b>+1 (855) 822-3591</b></a>')


def c_us(ev):
    return f'<a class="cc" href="tel:+17187850558" data-umami-event="{ev}"><span class="k">{I_TEL}Call from the US</span><b>+1 (718) 785-0558</b></a>'


def c_jm(p):
    return (f'<div class="cc"><span class="k">{I_TEL}<span>Local calls in Jamaica · <span class="ct-nb">phone calls only</span></span></span>'
            f'<a class="ct-main" href="tel:+18766010028" data-umami-event="{p}-phone-jm"><b>+1 (876) 601-0028</b></a>'
            f'<span class="ct-also">Also <a href="tel:+18769406707" data-umami-event="{p}-phone-2">+1 (876) 940-6707</a> · '
            f'<a href="tel:+18769406487" data-umami-event="{p}-phone-3">+1 (876) 940-6487</a></span></div>')


def c_addr(ev):
    return (f'<a class="cc addr" href="{MAPS}" target="_blank" rel="noopener" data-umami-event="{ev}">'
            f'<span class="k">{I_PIN}Negril FootePrints Hotel</span><b>Norman Manley Blvd, Seven Mile Beach, Negril, Jamaica</b></a>')


def ct(emails, us, jm, wa, addr):
    one = ' ct-one' if len(emails) == 1 else ''
    return ('<!--pw:ct--><div class="ct pw-ct">'
            f'<div class="ct-g"><h3 class="ct-h">Email</h3><div class="ct-row{one}">{"".join(emails)}</div></div>'
            f'<div class="ct-g"><h3 class="ct-h">Phone and WhatsApp</h3><div class="ct-row">{us}{jm}{wa}</div></div>'
            f'<div class="ct-g"><h3 class="ct-h">Address</h3><div class="ct-row ct-one">{addr}</div></div>'
            '</div><!--/pw:ct-->')


CARD = re.compile(r'((?:<!--[^/>][^>]*-->)?<(a|button)\b[^>]*\bclass="cc\b[^"]*"[^>]*>.*?</\2>(?:<!--/[^>]*-->)?)', re.S)
OLD = re.compile(r'<div class="cgrid dpc">(.*?)</div>\s*<div class="c-more">.*?</div>\s*</div>', re.S)


def contacts(h, sid):
    """The page's old grid (cgrid + the three Jamaican numbers) -> the three groups of the home page."""
    s = section(h, sid)
    if not s:
        note(f'    !! NOT FOUND: section #{sid}'); return h
    sec = h[s[0]:s[1]]
    if 'class="ct pw-ct"' in sec:
        note(f'    contacts #{sid}: the three groups (already done)'); return h
    m = OLD.search(sec)
    if not m:
        note(f'    !! NOT FOUND: the contact cards of #{sid}'); return h
    emails, us, wa, addr = [], None, None, None
    for card, _tag in CARD.findall(m.group(1)):
        href = re.search(r'href="([^"]*)"', card)
        href = href.group(1) if href else ''
        ev = re.search(r'data-umami-event="([^"]*)"', card).group(1)
        if href.startswith('https://wa.me'):
            wa = c_wa(ev, href.split('?text=', 1)[1] if '?text=' in href else 'Hello%20FootePrints%21')
        elif href.startswith('tel:'):
            us = c_us(ev)
        elif 'maps.google' in href:
            addr = c_addr(ev)
        else:   # an email or a form button: kept byte for byte (earlier scripts look for these cards when they are re-run)
            emails.append(card)
    jm = re.search(r'data-umami-event="([a-z-]+)-phone-jm"', sec)
    if not (emails and us and wa and jm):
        note(f'    !! NOT FOUND: email / phone / WhatsApp cards of #{sid}'); return h
    p = jm.group(1)
    new = sec[:m.start()] + ct(emails, us, c_jm(p), wa, addr or c_addr(p + '-address')) + sec[m.end():]
    note(f'    contacts #{sid}: {len(emails)} email card(s) -> Email / Phone and WhatsApp / Address' + ('' if addr else ' (address card added)'))
    return h[:s[0]] + new + h[s[1]:]


def new_contacts(h, sid, after, p, label, subject, wa_text, sand):
    """Airport transfer, All-Inclusive Plan: a contacts section before the footer."""
    if section(h, sid):
        note(f'    contacts #{sid}: the section (already there)'); return h
    s = section(h, after)
    if not s:
        note(f'    !! NOT FOUND: section #{after} (the contacts go after it)'); return h
    email = (f'<a class="cc" href="mailto:reservations@negrilfooteprints.com?subject={subject}" data-umami-event="{p}-email">'
             f'<span class="k">{I_MAIL}{label}</span><b>reservations@negrilfooteprints.com</b></a>')
    block = (f'<section class="dpt-sec pw-ctsec{" sand" if sand else ""}" id="{sid}" aria-labelledby="{sid}-h"><div class="dpt-in">'
             f'<p class="dpt-eb line">Contacts</p><h2 class="dpt-h2 gap" id="{sid}-h">Talk to <em class="dpt-u">the hotel directly</em></h2>'
             + ct([email], c_us(p + '-phone'), c_jm(p), c_wa(p + '-whatsapp', wa_text), c_addr(p + '-address')) + MAP + '</div></section>')
    note(f'    contacts #{sid}: new section after #{after}')
    return h[:s[1]] + block + h[s[1]:]


# ------------------------------------------------------------------ 1.1 FAQ
# page -> [(section id, index of the list in the section, how many stay visible, the first questions by their analytics name,
#           Doctor Bird row: None = the page has one already, 'sand' / 'shell' = add one of that colour)]
FAQ = {
    'index.html': [('questions', 0, 5, ['faq-1', 'faq-8', 'faq-0', 'faq-2', 'faq-9'], None)],
    'stay/index.html': [('st-faq', 0, 5, ['st-faq-0', 'st-faq-1', 'st-faq-2', 'st-faq-family', 'st-faq-6'], 'shell')],
    'day-pass/index.html': [('dp-faq', 0, 5, ['dp-faq-0', 'dp-faq-1', 'dp-faq-7', 'dp-faq-6', 'dp-faq-2'], 'sand')],
    'dining/index.html': [('dn-faq', 0, 5, ['dn-faq-1', 'dn-faq-2', 'dn-faq-9', 'dn-faq-10', 'dn-faq-4'], None)],
    'spa/index.html': [('spa-faq', 0, 5, ['spa-faq-0', 'spa-faq-1', 'spa-faq-5', 'spa-faq-6', 'spa-faq-3'], 'sand')],
    'soundscape/index.html': [('ss-faq', 0, 5, ['ss-faq-0', 'ss-faq-1', 'ss-faq-2', 'ss-faq-4', 'ss-faq-food'], None)],
    'retreats/index.html': [('rt-faq', 0, 4, ['rt-corp-faq-0', 'rt-corp-faq-1', 'rt-corp-faq-2', 'rt-corp-faq-5'], None),
                            ('rt-faq', 1, 4, [], 'sand')],
    'all-inclusive/index.html': [('ai-faq', 0, 5, [], 'shell')],
}
ONE = r'(?:\s*<!--[^/>][^>]*-->)?\s*<details class="qa".*?</details>(?:\s*<!--/[^>]*-->)?'   # a question with the markers of earlier scripts
QA = re.compile('(' + ONE + ')', re.S)
OWN = r'<!--pw:faq-->.*?<!--/pw:faq-->'    # our button row; earlier scripts may append a question after it when they are re-run
LIST = re.compile(r'<div class="faq">((?:' + ONE + '|' + OWN + r')+)(\s*)</div>', re.S)
BIRD = '<div class="bird-door pw-bd pw-bd-%s"><span>Didn’t find your question?</span><button type="button" class="btn btn-line" data-bird-open>Ask Doctor Bird</button></div>'


def faq(h, sid, idx, n, first, bird):
    s = section(h, sid)
    if not s:
        note(f'    !! NOT FOUND: section #{sid}'); return h
    sec = h[s[0]:s[1]]
    lists = list(LIST.finditer(sec))
    if idx >= len(lists):
        note(f'    !! NOT FOUND: question list {idx + 1} of #{sid}'); return h
    m = lists[idx]
    inner = re.sub(OWN, '', m.group(1), flags=re.S)
    items = QA.findall(inner)
    if ''.join(items) != inner:
        note(f'    !! NOT FOUND: a clean list of questions in #{sid} (left as it is)'); return h

    def name(x): return re.search(r'data-umami-event="([^"]*)"', x).group(1)
    for f in first:
        if f not in [name(x) for x in items]: note(f'    !! NOT FOUND: question {f} in #{sid}')
    rank = {f: i for i, f in enumerate(first)}
    was = items
    items = sorted(items, key=lambda x: rank.get(name(x), len(first)))    # a stable sort: the rest keep their order
    # a pair of marker comments of an earlier script around several questions must still enclose the same questions
    for mk in re.findall(r'<!--([^/>][^>]*)-->', inner):
        a, z = f'<!--{mk}-->', f'<!--/{mk}-->'
        if z not in inner: continue
        cut = lambda s: s[s.find(a):s.find(z) + len(z)] if a in s and z in s else None
        if cut(''.join(items)) != cut(inner):
            note(f'    !! NOT DONE: the order of #{sid} would split the block {mk} of an earlier script (order left as it is)')
            items = was; break
    total = len(items)
    more = total > n + 1                                                  # never hide a single question
    ctl = ''
    if more or bird:
        btn = (f'<button type="button" class="pw-faq-btn" hidden aria-expanded="false" data-umami-event="{sid}-show-all">'
               f'<span>Show all {total} questions</span>{I_DOWN}</button>') if more else ''
        ctl = f'<!--pw:faq--><div class="pw-faq-ctl" data-n="{n}">{btn}{BIRD % bird if bird else ""}</div><!--/pw:faq-->'
    new = '<div class="faq">' + ''.join(items) + m.group(2) + ctl + '</div>'
    q = [re.sub(r'<[^>]+>', '', re.search(r'<summary[^>]*>(.*?)</summary>', x, flags=re.S).group(1)).strip() for x in items]
    note(f'    FAQ #{sid}' + (f' list {idx + 1}' if idx else '') + f': {total} questions, ' + (f'{n} shown' if more else 'all shown')
         + (', Doctor Bird row added' if bird else '') + (' (no change)' if new == m.group(0) else ''))
    if more:
        for x in q[:n]: note(f'        · {x}')
    sec = sec[:m.start()] + new + sec[m.end():]
    return h[:s[0]] + sec + h[s[1]:]


# ------------------------------------------------------------------ 1.4 the menu on the home page
def menu_home(h):
    a = '<a href="/" class="ov-home" data-umami-event="menu-homepage">'
    b = '<a href="./" class="ov-home" aria-current="page" data-umami-event="menu-homepage">'   # "./" is not removed by site-2
    if b in h:
        note('    menu: Home stays on the home page (already done)'); return h
    if a not in h:
        note('    !! NOT FOUND: the Home item of the menu'); return h
    note('    menu: Home stays on the home page, marked as current')
    return h.replace(a, b, 1)


# ------------------------------------------------------------------ CSS (the same on every page)
CSS = r'''
/* polish_sitewide.py */
/* 1.1 FAQ: "Show all N questions" and Doctor Bird under the short list */
.pw-faq-ctl{display:grid; gap:10px; min-width:0; margin-top:6px}
.pw-faq-ctl:empty{display:none}
.pw-faq-btn{display:flex; align-items:center; justify-content:center; gap:10px; width:100%; min-height:54px; margin:0; padding:0 20px; box-sizing:border-box; border:1.3px solid rgba(22,52,58,.24); border-radius:var(--r-card,16px); background:transparent; color:inherit; font:600 15px/1.2 var(--body,"Figtree",system-ui,sans-serif); cursor:pointer; -webkit-tap-highlight-color:transparent; transition:border-color .2s ease, background-color .2s ease}
@supports (color:color-mix(in srgb, red 50%, blue)){ .pw-faq-btn{border-color:color-mix(in srgb, currentColor 26%, transparent)} }
.pw-faq-btn[hidden]{display:none}
.pw-faq-btn:hover{border-color:currentColor; background:rgba(125,211,188,.14)}
.pw-faq-btn:focus-visible{outline:2px solid currentColor; outline-offset:3px}
.pw-faq-btn svg{width:16px; height:16px; flex:none; transition:transform .25s ease}
.pw-faq-btn[aria-expanded="true"] svg{transform:rotate(180deg)}
.pw-faq-ctl .bird-door{margin-top:0}
.bird-door.pw-bd-shell{background:var(--shell,#FDFCFA)}
.bird-door.pw-bd-sand{background:var(--sand,#EFEBE3)}
.bird-door.pw-bd .btn{border-radius:999px}
@media (min-width:720px){ .faq + .bird-door, .pw-faq-ctl .bird-door{flex-wrap:nowrap; gap:16px; padding:14px 16px 14px 22px} .faq + .bird-door .btn, .pw-faq-ctl .bird-door .btn{width:auto; flex:none; min-height:46px; padding-inline:26px} }

/* 1.2 / 1.3 Contacts: Email -> Phone and WhatsApp -> Address (the home page block) */
.pw-ct{display:block; grid-column:1 / -1; min-width:0}
.pw-ct .ct-g + .ct-g{margin-top:16px}
.pw-ct .ct-h{margin:0 0 8px; padding:0; border:0; font:600 11px/1.4 var(--body,"Figtree",system-ui,sans-serif); letter-spacing:.16em; text-transform:uppercase; color:var(--ink-soft,#4A5F63)}
.pw-ct .ct-row{display:grid; grid-template-columns:minmax(0,1fr); gap:8px}
.pw-ct .cc{grid-column:auto; order:0; box-sizing:border-box; align-content:start}
.pw-ct a.cc, .pw-ct button.cc{color:inherit; text-decoration:none}
.pw-ct .ct-main{color:inherit; text-decoration:none}
.pw-ct .ct-nb{white-space:nowrap}
.pw-ct .ct-also{font-size:12.5px; line-height:1.5; color:var(--ink-soft,#4A5F63)}
.pw-ct .ct-also a{display:inline-block; padding-block:5px; color:inherit; font-weight:600; text-decoration:none; white-space:nowrap}
.pw-ct .ct-also a:hover, .pw-ct .ct-main:hover b{text-decoration:underline}
.pw-ct div.cc:hover > .ct-main b{text-decoration:none}
.pw-ct div.cc:hover > .ct-main:hover b{text-decoration:underline}
.pw-ct button.cc b{color:var(--seafoam-ink,#0C4A3F)}
.pw-ct .cc b{overflow-wrap:normal; word-break:normal; white-space:normal}
.pw-ct .cc:focus-visible, .pw-ct .cc a:focus-visible{outline:2px solid currentColor; outline-offset:2px}
@media (max-width:380px){ .pw-ct .cc b{overflow-wrap:anywhere} }
@media (min-width:720px){
  .pw-ct .ct-row{grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px}
  .pw-ct .ct-row.ct-one{grid-template-columns:minmax(0,1fr)}
}
@media (min-width:720px) and (max-width:979px){ .pw-ct .ct-row:not(.ct-one){grid-template-columns:minmax(0,1fr) minmax(0,1fr)} }
/* the map sits under the three groups, as on the home page */
.pw-ct ~ .c-map{grid-column:1 / -1!important; grid-row:auto!important; align-self:auto!important; min-height:0!important; margin-top:14px!important}
.pw-ct ~ .c-map iframe{height:220px!important; min-height:0!important}
@media (min-width:720px){ .pw-ct ~ .c-map iframe{height:280px!important} }
.pw-ct ~ .dp-ask{grid-column:1 / -1}
/* Soundscape keeps its own colours; the map goes under the contacts there too */
#view-soundscape #ss-contacts .ssd-ct-g{grid-template-columns:minmax(0,1fr); gap:14px}
#view-soundscape #ss-contacts .ssd-ct-l{display:block}
#view-soundscape #ss-contacts .pw-ct .ct-h{color:var(--clay,#8a4b2a)}
#view-soundscape #ss-contacts .pw-ct .ct-also{color:rgba(56,22,8,.78)}
#view-soundscape #ss-contacts .c-map, #view-soundscape #ss-contacts .c-map iframe{min-height:0; height:280px}
@media (max-width:719px){ #view-soundscape #ss-contacts .c-map, #view-soundscape #ss-contacts .c-map iframe{height:220px} }
/* the new sections on Airport transfer and the All-Inclusive Plan */
.dpt .pw-ctsec{background:var(--shell,#FDFCFA); color:var(--ink,#16343A)}
.dpt .pw-ctsec.sand{background:var(--sand,#EFEBE3)}
.dpt .pw-ctsec.sand .cc{background:var(--shell,#FDFCFA)}
.dpt .pw-ctsec .cc, .dpt .pw-ctsec .c-map{border-radius:18px}
.dpt .pw-ctsec .cc{padding:16px 18px}

/* 1.5 Menu: "On this page" as chips, WhatsApp and Call as buttons; two columns under the two columns of pages */
#fp-menu .ov-foot{justify-self:center; width:100%; max-width:900px; box-sizing:border-box; display:grid; grid-template-columns:minmax(0,1fr); gap:22px; justify-items:start; align-items:start; text-align:left}
#fp-menu .ov-on{display:flex; flex-wrap:wrap; justify-content:flex-start; align-items:center; gap:8px; font-size:14px}
#fp-menu .ov-on[hidden]{display:none}
#fp-menu .ov-on .k, #fp-menu .ov-c::before{flex:0 0 100%; margin:0 0 4px; font:600 11px/1.4 var(--body,"Figtree",system-ui,sans-serif); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam,#7DD3BC)}
#fp-menu .ov-on a{display:inline-flex; align-items:center; min-height:40px; padding:0 16px; box-sizing:border-box; border:1px solid rgba(255,255,255,.26); border-radius:999px; color:#fff; font:500 14px/1.2 var(--body,"Figtree",system-ui,sans-serif); text-decoration:none; white-space:nowrap; transition:border-color .2s ease, color .2s ease, background-color .2s ease}
#fp-menu .ov-on a:hover{border-color:var(--seafoam,#7DD3BC); color:var(--seafoam,#7DD3BC); background:rgba(125,211,188,.08)}
#fp-menu .ov-c{display:grid; grid-template-columns:minmax(0,1fr); gap:8px; width:100%; font-size:14.5px; color:#fff}
#fp-menu .ov-c::before{content:"Get in touch"}
#fp-menu .ov-c a{display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:50px; padding:0 22px; box-sizing:border-box; border:1.3px solid rgba(255,255,255,.34); border-radius:999px; color:#fff; font:600 14.5px/1.2 var(--body,"Figtree",system-ui,sans-serif); font-variant-numeric:tabular-nums; text-decoration:none; white-space:nowrap; transition:border-color .2s ease, background-color .2s ease, color .2s ease}
#fp-menu .ov-c a::before{content:""; width:18px; height:18px; flex:none; background:var(--seafoam,#7DD3BC); -webkit-mask:var(--pw-i) center / contain no-repeat; mask:var(--pw-i) center / contain no-repeat; transition:background-color .2s ease}
#fp-menu .ov-c a[href^="https://wa.me"]{--pw-i:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z'/%3E%3C/svg%3E")}
#fp-menu .ov-c a[href^="tel:"]{--pw-i:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.9' stroke-linejoin='round'%3E%3Cpath d='M5 3h3.5l1.7 4.3-2.2 1.4a11 11 0 0 0 5.3 5.3l1.4-2.2L19 13.5V17a2 2 0 0 1-2 2A15 15 0 0 1 3 5a2 2 0 0 1 2-2z'/%3E%3C/svg%3E")}
#fp-menu .ov-c a:hover{border-color:var(--seafoam,#7DD3BC); background:var(--seafoam,#7DD3BC); color:var(--ocean-deep,#0A2C32)}
#fp-menu .ov-c a:hover::before{background:var(--ocean-deep,#0A2C32)}
#fp-menu .ov-on a:focus-visible, #fp-menu .ov-c a:focus-visible{outline:2px solid var(--seafoam,#7DD3BC); outline-offset:3px}
@media (min-width:720px){
  #fp-menu .ov-foot{grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 72px}
  #fp-menu .ov-c{grid-template-columns:max-content; width:auto}
  #fp-menu .ov-c a{min-height:46px}
  #fp-menu .ov-on[hidden] + .ov-c{grid-column:1 / -1; grid-template-columns:max-content max-content; gap:8px 10px}
  #fp-menu .ov-on[hidden] + .ov-c::before{grid-column:1 / -1}
}
@media (min-width:720px) and (max-height:820px){
  #fp-menu .ov-nav a{padding:10px 0; gap:3px}
  #fp-menu .ov-nav .n{font-size:30px}
}
@media (max-width:719px){
  #fp-menu .ov-foot{gap:20px; padding-top:14px}
  #fp-menu .ov-on a{min-height:44px}
}

/* 1.6 photos appear softly on scroll: the hidden state exists only while the script holds the class */
@media (prefers-reduced-motion:no-preference){
  .pw-rv{opacity:0!important; translate:0 18px!important; filter:blur(7px)!important; transition:opacity .65s cubic-bezier(.22,.61,.36,1), translate .65s cubic-bezier(.22,.61,.36,1), filter .65s cubic-bezier(.22,.61,.36,1)!important; will-change:opacity}
  .pw-rv.pw-in{opacity:1!important; translate:none!important; filter:none!important}
}
@media print{ .pw-rv{opacity:1!important; translate:none!important; filter:none!important} }

/* 1.7 short card texts: no lonely last word */
.gk dd, .gk dt, .gk h3, .gk .gk-note, .gk .gk-sub, .fp-more-m, .fp-more-t, .route span, .bird-door > span, .ask-t span, .shot-card figcaption, .dp-pin figcaption{text-wrap:balance}
.view p, .view li, .qa .ans p{text-wrap:pretty}

/* 1.8 the photo viewer (the look of the home page one) with the caption */
.pw-zoom{cursor:zoom-in}
.pw-zoom:focus-visible{outline:2px solid var(--seafoam,#7DD3BC); outline-offset:3px}
.fp-lb.pw-lb{background:rgba(6,28,32,.98)}
html.lb-open .bar{visibility:hidden}
.fp-lb.pw-lb img{max-height:78vh}
.fp-lb.pw-lb .fp-lb-t{position:absolute; left:74px; right:74px; bottom:40px; text-align:center; font-family:var(--display,"Fraunces",Georgia,serif); font-weight:400; font-size:17px; line-height:1.3; color:#fff; text-wrap:balance}
.fp-lb.pw-lb .fp-lb-c{bottom:16px}
.fp-lb.pw-lb button:focus-visible{outline:2px solid var(--seafoam,#7DD3BC); outline-offset:3px}
.fp-lb.pw-lb.pw-one .fp-lb-p, .fp-lb.pw-lb.pw-one .fp-lb-n, .fp-lb.pw-lb.pw-one .fp-lb-c{display:none}
@media (max-width:719px){
  .fp-lb.pw-lb img{max-height:70vh}
  .fp-lb.pw-lb .fp-lb-t{left:18px; right:18px; bottom:74px; font-size:16px}
  .fp-lb.pw-lb .fp-lb-c{bottom:30px}
}

/* 2.6 home, Good to know, "Your day": the four tags get air and fill the card */
#view-home [aria-labelledby="k-h"] .gk-sub{margin:14px 0 0; padding-top:16px; border-top:1px solid rgba(255,255,255,.1)}
#view-home [aria-labelledby="k-h"] .gk-tags{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; margin-top:4px}
#view-home [aria-labelledby="k-h"] .gk-tags span{display:flex; align-items:center; gap:10px; min-height:46px; padding:8px 14px; box-sizing:border-box; border-radius:14px; font-size:14.5px; line-height:1.3; text-wrap:balance}
#view-home [aria-labelledby="k-h"] .gk-tags span::before{content:""; width:6px; height:6px; flex:none; border-radius:50%; background:var(--seafoam,#7DD3BC)}
@media (max-width:380px){ #view-home [aria-labelledby="k-h"] .gk-tags{grid-template-columns:minmax(0,1fr)} }
'''

# ------------------------------------------------------------------ JS (the same on every page)
JS = r'''
/* polish_sitewide.py */
(function(){
  var d = document, R = d.documentElement, each = function(l, f){ Array.prototype.forEach.call(l, f); };
  /* 1.1 FAQ: the first questions, the rest behind "Show all N questions" */
  each(d.querySelectorAll('.pw-faq-ctl'), function(c, ci){
    var f = c.parentNode, n = +c.getAttribute('data-n') || 5, b = c.querySelector('.pw-faq-btn'); if (!b) return;
    var l = b.querySelector('span'), q = Array.prototype.filter.call(f.children, function(x){ return x.tagName === 'DETAILS'; });
    if (q.length <= n + 1) return;
    if (!f.id) f.id = 'pw-faq-' + ci;
    b.setAttribute('aria-controls', f.id);
    var set = c.pwSet = function(o){ q.forEach(function(x, i){ if (i >= n) x.hidden = !o; });
      b.setAttribute('aria-expanded', o ? 'true' : 'false'); l.textContent = o ? 'Show fewer questions' : 'Show all ' + q.length + ' questions'; };
    set(false); b.hidden = false;
    b.addEventListener('click', function(){ var o = b.getAttribute('aria-expanded') !== 'true'; set(o);
      if (o) { var s = q[n].querySelector('summary'); if (s) try { s.focus({preventScroll: true}); } catch (e) {} }
      else if (b.getBoundingClientRect().top < 80) b.scrollIntoView({block: 'center'}); });
  });
  var deep = function(){ var t = null; try { t = d.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) {}
    var x = t && t.closest && t.closest('details[hidden]'), c = x && x.parentNode.querySelector('.pw-faq-ctl');
    if (c && c.pwSet) { c.pwSet(true); x.open = true; t.scrollIntoView(); } };
  if (location.hash.length > 1) deep();
  addEventListener('hashchange', deep);

  /* 1.7 a time, "Apple Pay" and "Google Pay" never break in two in the small cards */
  each(d.querySelectorAll('.gk dd, .gk .gk-note, .fp-more-m'), function(e){ var w = d.createTreeWalker(e, 4, null), n;
    while ((n = w.nextNode())) { var v = n.nodeValue.replace(/(\d) (AM|PM)\b/g, '$1\u00a0$2').replace(/\b(Apple|Google) Pay\b/g, '$1\u00a0Pay'); if (v !== n.nodeValue) n.nodeValue = v; } });
  /* 1.7 browsers without text-wrap: balance: keep the last two words of a short card text together */
  if (!(window.CSS && CSS.supports && CSS.supports('text-wrap', 'balance')))
    each(d.querySelectorAll('.gk dd, .gk .gk-note, .fp-more-m'), function(e){ var t = e.lastChild;
      if (t && t.nodeType === 3 && e.textContent.trim().split(/\s+/).length > 2) t.nodeValue = t.nodeValue.replace(/\s+(\S+)\s*$/, ' $1'); });

  /* 1.8 galleries: a photo opens large (Esc, a click outside or the cross closes; arrows and swipe move on) */
  var items = Array.prototype.filter.call(d.querySelectorAll('.gallery:not(.gal-pin) .shot-card, .dp-pin figure'), function(f){ return f.querySelector('img'); });
  if (items.length) {
    var lb, im, cap, cnt, bt, set = [], k = 0, back = null;
    var ar = function(p){ return '<svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="' + p + '" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'; };
    var show = function(n){ k = (n + set.length) % set.length; var s = set[k].querySelector('img'), c = set[k].querySelector('figcaption');
      im.src = s.currentSrc || s.src; im.alt = s.alt; cap.textContent = c ? c.textContent : s.alt; cnt.textContent = (k + 1) + ' / ' + set.length; };
    var shut = function(){ lb.classList.remove('open'); R.classList.remove('lb-open'); setTimeout(function(){ lb.hidden = true; }, 220);
      if (back) try { back.focus({preventScroll: true}); } catch (e) {} };
    var build = function(){ lb = d.createElement('div'); lb.className = 'fp-lb pw-lb'; lb.hidden = true;
      lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Photo');
      lb.innerHTML = '<img alt=""><button class="fp-lb-x" type="button" aria-label="Close">' + ar('M4 4l10 10M14 4L4 14') + '</button><button class="fp-lb-p" type="button" aria-label="Previous photo">' + ar('M11 4L6 9l5 5') + '</button><button class="fp-lb-n" type="button" aria-label="Next photo">' + ar('M7 4l5 5-5 5') + '</button><div class="fp-lb-t"></div><div class="fp-lb-c" aria-live="polite"></div>';
      d.body.appendChild(lb); im = lb.querySelector('img'); cap = lb.querySelector('.fp-lb-t'); cnt = lb.querySelector('.fp-lb-c'); bt = lb.querySelectorAll('button');
      bt[0].onclick = shut; bt[1].onclick = function(){ show(k - 1); }; bt[2].onclick = function(){ show(k + 1); };
      lb.addEventListener('click', function(e){ if (e.target === lb) shut(); });
      var x0 = null; lb.addEventListener('touchstart', function(e){ x0 = e.touches[0].clientX; }, {passive: true});
      lb.addEventListener('touchend', function(e){ if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40 && set.length > 1) show(k + (dx < 0 ? 1 : -1)); x0 = null; }); };
    var open = function(f){ if (!lb) build(); var g = f.closest('section') || d; set = items.filter(function(x){ return g.contains(x); });
      back = f; lb.classList.toggle('pw-one', set.length < 2); show(set.indexOf(f)); lb.hidden = false; R.classList.add('lb-open');
      requestAnimationFrame(function(){ lb.classList.add('open'); }); bt[0].focus(); };
    items.forEach(function(f){ var s = f.querySelector('img'); f.tabIndex = 0; f.setAttribute('role', 'button'); f.setAttribute('aria-label', 'Open photo: ' + s.alt); f.classList.add('pw-zoom');
      f.addEventListener('click', function(){ open(f); });
      f.addEventListener('keydown', function(e){ if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(f); } }); });
    d.addEventListener('keydown', function(e){ if (!lb || lb.hidden) return;
      if (e.key === 'Escape') shut(); else if (e.key === 'ArrowLeft') show(k - 1); else if (e.key === 'ArrowRight') show(k + 1);
      else if (e.key === 'Tab') { var v = Array.prototype.filter.call(bt, function(x){ return x.offsetParent !== null; }), i = v.indexOf(d.activeElement);
        e.preventDefault(); v[(i + (e.shiftKey ? -1 : 1) + v.length) % v.length].focus(); } });
  }

  /* 1.6 photos below the first screen appear softly, once. Nothing is hidden unless this script hides it. */
  if (!('IntersectionObserver' in window) || !window.matchMedia || matchMedia('(prefers-reduced-motion: reduce)').matches || d.querySelector('[id^="view-menu-"]')) return;
  var vh = innerHeight, seen = [];
  var io = new IntersectionObserver(function(es){ var j = 0; es.forEach(function(e){ if (!e.isIntersecting) return; var t = e.target, w = Math.min(j++, 4) * 70;
    io.unobserve(t); t.style.transitionDelay = w + 'ms'; t.classList.add('pw-in');
    setTimeout(function(){ t.classList.remove('pw-rv', 'pw-in'); t.style.transitionDelay = ''; }, 900 + w); }); }, {rootMargin: '0px 0px -7% 0px', threshold: .08});
  each(d.querySelectorAll('.view img'), function(g){
    if (g.closest('header, footer, dialog, template, [hidden], details:not([open]), .topbar, .navstrip, .sec-hero, .hub-hero, .ov, .fp-lb, #rooms, .rcard, [data-fd-slot], .c-map')) return;
    var t = g.closest('.swipe') || g.closest('figure, .shot-card, .fp-more-card, .ssd-arch') || g, o = g.offsetParent;
    /* a photo laid under a card's text: the whole card appears, not the photo behind ready text */
    if (t === g && o && o !== d.body && getComputedStyle(g).position === 'absolute' && o.offsetHeight < vh * 1.1 && !/^(SECTION|MAIN|HEADER|BODY)$/.test(o.tagName)) t = o;
    if (seen.indexOf(t) > -1) return; seen.push(t);
    var r = t.getBoundingClientRect(), cs = getComputedStyle(t);
    if (r.width < 120 || r.top < vh * 1.02 || cs.opacity !== '1' || cs.filter !== 'none' || cs.position === 'fixed' || cs.position === 'sticky') return;
    t.classList.add('pw-rv'); io.observe(t);
  });
  addEventListener('beforeprint', function(){ each(d.querySelectorAll('.pw-rv'), function(t){ t.classList.remove('pw-rv'); }); });
})();
'''


def assets(h):
    h = re.sub(r'<style id="%s-css">.*?</style>\n?' % SID, '', h, flags=re.S)
    h = re.sub(r'<script id="%s-js">.*?</script>\n?' % SID, '', h, flags=re.S)
    if '</head>' not in h or '</body>' not in h:
        note('    !! NOT FOUND: </head> or </body>'); return h
    h = h.replace('</head>', f'<style id="{SID}-css">{CSS}</style>\n</head>', 1)
    i = h.rfind('</body>')
    return h[:i] + f'<script id="{SID}-js">{JS}</script>\n' + h[i:]


CONTACTS = {'stay/index.html': 'st-contacts', 'day-pass/index.html': 'dp-contacts', 'dining/index.html': 'dn-contacts',
            'spa/index.html': 'spa-contacts', 'soundscape/index.html': 'ss-contacts', 'retreats/index.html': 'rt-contacts',
            'work-with-us/index.html': 'wk-contacts', 'celebrations/index.html': 'ev-contacts'}
NEW_CONTACTS = {
    'airport-transfer/index.html': ('tr-contacts', 'tr-more', 'transfer', 'Airport transfer and reservations', 'Airport%20transfer',
                                    'Hello%20FootePrints%21%20I%20have%20a%20question%20about%20the%20airport%20transfer.', False),
    'all-inclusive/index.html': ('ai-contacts', 'ai-more', 'allinclusive', 'All-Inclusive Plan and reservations', 'All-Inclusive%20Plan',
                                 'Hello%20FootePrints%21%20I%20have%20a%20question%20about%20the%20All-Inclusive%20Plan.', True),
}


def main():
    pages = sorted(str(f.relative_to(PUB)) for f in PUB.rglob('index.html')) + ['404.html']
    for rel in pages:
        f = PUB / rel
        note(rel)
        if not f.exists():
            note('    !! NOT FOUND: the page'); continue
        old = f.read_text(encoding='utf-8')
        h = old
        if rel == 'index.html': h = menu_home(h)
        if rel in CONTACTS: h = contacts(h, CONTACTS[rel])
        if rel in NEW_CONTACTS: h = new_contacts(h, *NEW_CONTACTS[rel])
        for args in FAQ.get(rel, []): h = faq(h, *args)
        h = assets(h)
        if h != old:
            f.write_text(h, encoding='utf-8'); note('    written')
        else:
            note('    no change')
    print('\n'.join(log))
    print(f'\n{SID}: {len(pages)} pages, {len([l for l in log if "!!" in l])} warnings')


if __name__ == '__main__':
    main()
