#!/usr/bin/env python3
"""Round 4a: page fixes from Karina's list of 17 Dec 2026 (evening), without mock-ups.
Pages: spa, soundscape, all-inclusive, airport-transfer, stay, index.html (one line), 404.html, and the
Doctor Bird data in public/assets/bird.b2d484fe.js (patched in place).
Re-runnable: a second run changes nothing. Runs at the END of the chain:
  ... -> rhythm_c -> polish_sitewide -> fix_round4a -> fix_round4b
  python3 build/fix_round4a.py
Always re-run it after any earlier script (they put back some of the things this one removes).

What it does (numbers from the list)
  3.1  Stay: the All-Inclusive link is removed from the five room cards (the line above the rooms and the big block stay).
  5.1  All-Inclusive: "Three ways to add the plan" says how: at the Extras step of our booking page, or by email.
  5.3  All-Inclusive: the photo band shows Blushy's Bar & Grill and Gatsby's Restaurant side by side.
  5.4  All-Inclusive: "One day on the plan" is smaller, heading to "All of it on the plan" fits one laptop screen.
  5.5  All-Inclusive: the gap between included / not included and the price block is the gap between the cards.
  5.6  All-Inclusive: the Blushy's photo shows more table, less ceiling.
  6.1  Airport transfer: "each extra person $25" is a tile of the price strip.
  8.1  Spa hero: the two notes under the facts are removed.
  8.2  Spa: every Request button is a link to the hotel's spa booking page.
  8.3  Spa "Choose by time": one "Book online" button for the block.
  8.4  Spa "How booking works": rebuilt, the real online process.
  8.5  Spa Good to know: the notes of the cards are set apart from the rows.
  Spa FAQ: "What if I'm late or need to cancel?" is third; answers describe online booking.
  9.1  Soundscape: the early-list form on the first screen is compact.
  13.2 404: the old strings of the room sheets are the current ones.
  14.1 Sports Complex & Fitness Centre: a card on Stay, a line on the home page, a Doctor Bird answer.
  10.7 Doctor Bird: "our event coordinator" instead of the name.
"""
import html as htmlmod, json, pathlib, re, urllib.parse

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'fix_round4a'
log = []


def note(s): log.append(s)


def section(h, sid):
    m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % re.escape(sid), h, flags=re.S)
    return (m.start(), m.end()) if m else None


def rep(h, old, new, name, count=1):
    """old -> new; quiet when it is already done."""
    if old in h:
        note(f'    {name}'); return h.replace(old, new, count)
    if new and new in h:
        note(f'    {name} (already done)'); return h
    note(f'    !! NOT FOUND: {name}'); return h


def assets(h, css, js=''):
    h = re.sub(r'<style id="%s-css">.*?</style>\n?' % SID, '', h, flags=re.S)
    h = re.sub(r'<script id="%s-js">.*?</script>\n?' % SID, '', h, flags=re.S)
    if '</head>' not in h or '</body>' not in h:
        note('    !! NOT FOUND: </head> or </body>'); return h
    h = h.replace('</head>', f'<style id="{SID}-css">{css}</style>\n</head>', 1)
    if js:
        i = h.rfind('</body>')
        h = h[:i] + f'<script id="{SID}-js">{js}</script>\n' + h[i:]
    return h


ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ====================================================================== SPA
SPA_URL = 'https://reserve.negrilfooteprints.com/spa/'
UTM = 'utm_source=website&utm_medium=site&utm_campaign=spa'


# The name of a row of the site's menu -> the exact name on the booking page (reserve.../api/spa/menu, read 18 Dec 2026).
# The booking page preselects by the start of the name. None: an add-on there (chosen after a treatment), so the link has no name.
BOOK_NAME = {'Body Scrub & Massage': 'Body Scrub and Massage', 'Refresh & Renew': 'Refresh and Renew',
             'Signature Facial + Back Massage': 'Signature Facial and Back Massage', 'Reflexology Massage': 'Reflexology',
             'Aloe Mint': 'Aloe Mint Soother', 'Couples Massage': 'Couples Massage, side by side',
             'Scalp Massage': None, 'Foot Scrub': None, 'Foot Massage': None}


def spa_href(treatment=None):
    if treatment:
        t = htmlmod.unescape(treatment)
        t = BOOK_NAME.get(t, t)
        if t: return SPA_URL + '?treatment=' + urllib.parse.quote(t) + '&amp;' + UTM.replace('&', '&amp;')
    return SPA_URL + '?' + UTM.replace('&', '&amp;')


def spa_link(cls, ev, text, treatment=None):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{spa_href(treatment)}" target="_blank" rel="noopener" data-umami-event="{ev}">{text}</a>'


SPA_EV = {'spa-hero-book': ('book-spa-hero', 'Book a treatment'), 'spa-book-doors': ('book-spa-doors', 'Book online'),
          'spa-book-menu': ('book-spa-menu', 'Book a treatment'), 'spa-book-bar': ('book-spa-bar', 'Book a treatment'),
          'spa-menu-book': ('book-spa-menu-sheet', 'Book a treatment'), 'spa-row-request': ('book-spa-row', 'Book')}


def spa_buttons(h):
    """8.2 every button that opened the request sheet -> a link to the spa booking page."""
    n = [0]

    def one(m):
        tag = m.group(0)
        cls = re.search(r'\bclass="([^"]*)"', tag)
        ev = re.search(r'data-umami-event="([^"]*)"', tag)
        pick = re.search(r'data-spa-pick="([^"]*)"', tag)
        new_ev, text = SPA_EV.get(ev.group(1) if ev else '', ('book-spa', 'Book a treatment'))
        n[0] += 1
        return spa_link(cls.group(1) if cls else '', new_ev, text, pick.group(1) if pick else None)
    h = re.sub(r'<button\b[^>]*\bdata-spa-book\b[^>]*>.*?</button>', one, h, flags=re.S)
    # the button of the top bar (audit_fixes.py sets it back to "Request a treatment" when it is re-run)
    top = (f'<a class="bk" href="{spa_href()}" target="_blank" rel="noopener" data-umami-event="book-spa-topbar">'
           '<span>Book</span><span class="bk-x">&nbsp;a treatment</span></a>')
    h, k = re.subn(r'<a class="bk"[^>]*\bdata-spa-book\b[^>]*>.*?</a>', top, h, flags=re.S)
    # links made by an earlier run: the names of the booking page
    fixed = [0]

    def href(m):
        new = 'href="' + spa_href(urllib.parse.unquote(m.group(1))) + '"'
        if new != m.group(0): fixed[0] += 1
        return new
    h = re.sub(r'href="' + re.escape(SPA_URL) + r'\?treatment=([^&"]+)&amp;' + re.escape(UTM.replace('&', '&amp;')) + '"', href, h)
    if fixed[0]: note(f'    8.2 {fixed[0]} links: the treatment names of the booking page')
    if n[0] or k: note(f'    8.2 {n[0]} buttons and {k} top-bar button(s) -> links to the spa booking page')
    elif 'data-umami-event="book-spa-hero"' in h and 'data-umami-event="book-spa-topbar"' in h: note('    8.2 booking links (already done)')
    else: note('    !! NOT FOUND: 8.2 the Request buttons')
    if 'data-spa-book' in h[h.find('id="view-spa"'):h.find('<dialog', h.find('id="view-spa"'))]:
        note('    !! NOT DONE: 8.2 something on the page still opens the request sheet')
    return h


def spa_hero(h):
    """8.1 the two notes under the facts of the first screen."""
    a = len(h)
    h = re.sub(r'<p class="cta-note">It takes a minute\.[^<]*</p>', '', h)
    h = re.sub(r'<!--r2:spa-soon-\d-->.*?<!--/r2:spa-soon-\d-->', '', h, flags=re.S)
    note('    8.1 hero: "It takes a minute…" and "For today or tomorrow, call…" removed' + (' (already done)' if len(h) == a else ''))
    # design_spa.py rebuilds the first screen only when it finds a <p class="cta-note"> there (without one it leaves the page
    # without its styles), so an empty one stays in its place; it is not shown
    i = h.find('<header class="sec-hero"'); j = h.find('</header>', i)
    if i < 0 or j < 0: note('    !! NOT FOUND: the first screen'); return h
    if '<p class="cta-note"></p>' not in h[i:j]:
        k = h.find('<div class="hero-cta">', i, j)
        if k < 0: note('    !! NOT FOUND: the button of the first screen'); return h
        h = h[:k] + '<p class="cta-note"></p>' + h[k:]
    return h


TWO_OLD = '<p class="n24">You can also ask for any treatment for two people: choose <b>For 2 people</b> in the request form.</p>'
TWO_NEW = ('<p class="n24">The Couples Massage is requested on the same booking page: choose the time you’d like and we reply by email to confirm.</p>'
           '<p class="n24">You can also ask for any treatment for two people: tell us in the notes when you book, or ask our front desk.</p>')


def spa_doors(h):
    """8.3 Choose by time: no "See all treatments" in the cards, one "Book online" for the block."""
    s = section(h, 'spa-doors')
    if not s: note('    !! NOT FOUND: section #spa-doors'); return h
    sec = h[s[0]:s[1]]
    new, k = re.subn(r'<a class="dsp-more"[^>]*>See all treatments.*?</a>', '', sec, flags=re.S)
    note(f'    8.3 Choose by time: {k} "See all treatments" links removed' + ('' if k else ' (already done)'))
    new = rep(new, TWO_OLD, TWO_NEW, '8.3 the card "For two": how to ask for two')
    return h[:s[0]] + new + h[s[1]:]


def spa_how(h):
    """8.4 How booking works: three steps on the left, the two photos on the right."""
    s = section(h, 'spa-how')
    if not s: note('    !! NOT FOUND: section #spa-how'); return h
    sec = h[s[0]:s[1]]
    head = '<!--/pz-h:sph-h-->'
    ph = re.search(r'<div class="pz-how-ph">.*?</figure></div>', sec, flags=re.S)
    i = sec.find(head)
    if i < 0 or not ph or not sec.endswith('</div></section>'):
        note('    !! NOT FOUND: 8.4 the heading or the photos of "How booking works"'); return h
    block = ('<!--r4:spa-how--><div class="r4-how"><div class="r4-how-t"><ol class="r4-steps">'
             '<li><h3>Choose your treatment and time</h3><p>On our booking page, pick a treatment, then a day and a free time.</p></li>'
             '<li><h3>Get your confirmation by email</h3><p>It comes with a link to change the time or cancel.</p></li>'
             '<li><h3>Come 10 minutes early</h3><p>You pay at the spa, by card.</p></li></ol>'
             '<div class="r4-how-cta">' + spa_link('dsp-btn', 'book-spa-how', 'Book online')
             + '<p>Walk-ins are welcome when a time is free.</p></div>'
             '<p class="r4-how-two"><b>For two?</b> The Couples Massage is requested on the same page: choose the time you’d like '
             'and we reply by email to confirm. Please give us 24 hours’ notice.</p></div>'
             + ph.group(0) + '</div><!--/r4:spa-how-->')
    new = sec[:i + len(head)] + '\n  ' + block + '\n</div></section>'
    note('    8.4 How booking works: rebuilt' + (' (already done)' if new == sec else ''))
    return h[:s[0]] + new + h[s[1]:]


LEADS = [('<p class="gk-note">Open to hotel guests, Day Pass guests and visitors.</p>',
          '<p class="gk-note"><b class="r4-lead">Open to</b> hotel guests, Day Pass guests and visitors.</p>'),
         ('<p class="gk-note">Running late? Your treatment may be shortened so the next guest starts on time.</p>',
          '<p class="gk-note"><b class="r4-lead">Running late?</b> Your treatment may be shortened so the next guest starts on time.</p>'),
         ('<p class="gk-note">All prices in US dollars (USD)</p>',
          '<p class="gk-note"><b class="r4-lead">All prices</b> in US dollars (USD)</p>')]


def spa_good(h):
    """8.5 Good to know: the note of each card is set apart from the rows."""
    s = section(h, 'spa-good')
    if not s: note('    !! NOT FOUND: section #spa-good'); return h
    sec = h[s[0]:s[1]]
    for a, b in LEADS: sec = rep(sec, a, b, '8.5 Good to know: ' + re.sub(r'<[^>]+>', '', a)[:28] + '…')
    return h[:s[0]] + sec + h[s[1]:]


FAQ_FIRST = ['spa-faq-0', 'spa-faq-1', 'spa-faq-9', 'spa-faq-5', 'spa-faq-6']
FAQ_TEXT = [
    # Can I just walk in?
    ('<p>Send a request with the <strong>Request a treatment</strong> button and our front desk will confirm your time.</p>',
     '<p>Book online with the <strong>Book a treatment</strong> button: you choose a free time and get your confirmation by email.</p>'),
    # How do I pay?
    ('<strong>plus 10% government tax and 15% service charge</strong>: the request form shows your total before you send it.</p>',
     '<strong>plus 10% government tax and 15% service charge</strong>. Nothing is charged online: you pay at the spa.</p>'),
    # Do you have a couples massage?
    ('<p>You can also ask for <strong>any treatment for two people</strong>: choose <strong>For 2 people</strong> in the request form. '
     'When two of our therapists are free at your time, we’ll do it side by side.</p>',
     '<p>The Couples Massage is requested on the same booking page: choose the time you’d like and we reply by email to confirm.</p>'
     '<p>You can also ask for <strong>any treatment for two people</strong>: tell us in the notes when you book, or ask our front desk. '
     'When two of our therapists are free at your time, we’ll do it side by side.</p>'),
    # Does the request confirm my booking?
    ('<summary><span>Does the request confirm my booking?</span>', '<summary><span>Is my booking confirmed when I book online?</span>'),
    ('<p><strong>Not yet.</strong> The form sends your wishes to our front desk; it doesn’t show live availability.</p>'
     '<p>We <strong>reply to confirm your time</strong>, or suggest the closest one that’s free.</p>',
     '<p><strong>Yes.</strong> You choose a free time on our booking page and get your confirmation by email, with a link to change the time or cancel.</p>'
     '<p>A <strong>treatment for two</strong> is arranged by request: we <strong>reply by email to confirm your time</strong>, or suggest the closest one that’s free.</p>'),
    # Can I have a massage while pregnant?
    ('depending on your health. Please mention it in your request.</p>', 'depending on your health. Please mention it in the notes when you book.</p>'),
    # What if I'm late or need to cancel?
    ('<p>Please tell us as early as you can if you need to cancel or move your time, so another guest can take it.</p>',
     '<p>To cancel or move your time, use the link in your confirmation email, or tell us. Please do it as early as you can, so another guest can take the time.</p>'),
]


def spa_faq(h):
    """The questions once each, "late or cancel" third, the answers about online booking."""
    s = section(h, 'spa-faq')
    if not s: note('    !! NOT FOUND: section #spa-faq'); return h
    sec = h[s[0]:s[1]]
    m = re.search(r'(<div class="faq">)(.*)(</div>\n</div></section>)$', sec, flags=re.S)
    if not m: note('    !! NOT FOUND: the list of #spa-faq'); return h
    inner = m.group(2)
    ctl = re.search(r'<!--pw:faq-->.*?<!--/pw:faq-->', inner, flags=re.S)
    body = re.sub(r'<!--pw:faq-->.*?<!--/pw:faq-->', '', inner, flags=re.S)
    body = re.sub(r'<!--/?c-spa-faq-->', '', body)       # fix_daypass_spa_etc.py puts its three questions back at the end when re-run
    items = re.findall(r'<details class="qa".*?</details>', body, flags=re.S)
    if ''.join(items) != body.strip():
        note('    !! NOT FOUND: a clean list of questions in #spa-faq (left as it is)'); return h
    done = 0
    for a, b in FAQ_TEXT:
        hit = False
        for k, x in enumerate(items):
            if a in x: items[k] = x.replace(a, b); hit = True
        if hit: done += 1
        elif not any(b in x or b.replace('Book a treatment', 'Request a treatment') in x for x in items): note('    !! NOT FOUND: FAQ text: ' + re.sub(r'<[^>]+>', '', a)[:50])
    name = lambda x: re.search(r'data-umami-event="([^"]*)"', x).group(1)
    seen, uniq = set(), []
    for x in items:
        if name(x) not in seen: seen.add(name(x)); uniq.append(x)
    for f in FAQ_FIRST:
        if f not in seen: note(f'    !! NOT FOUND: question {f}')
    rank = {f: i for i, f in enumerate(FAQ_FIRST)}
    uniq.sort(key=lambda x: rank.get(name(x), len(FAQ_FIRST)))
    c = ctl.group(0) if ctl else ''
    c = re.sub(r'Show all \d+ questions', f'Show all {len(uniq)} questions', c)
    new = sec[:m.start(2)] + ''.join(uniq) + c + sec[m.start(3):]
    note(f'    FAQ: {len(uniq)} questions, "late or cancel" third, {done} answers about online booking' + (' (no change)' if new == sec else ''))
    return h[:s[0]] + new + h[s[1]:]


SPA_CSS = r'''
/* fix_round4a.py: Audrey's Spa */
#dsp-hero .cta-note:empty{display:none}
/* 8.2 the booking links keep the look of the buttons they replace */
#view-spa a.dsp-btn, #view-spa a.btn, #view-spa .bar a.a1, .spamenu-sheet a.sm-book{text-decoration:none}
#view-spa .bar a.a1{display:flex; align-items:center; justify-content:center; flex:0 0 320px; max-width:100%; font-weight:600}
#view-spa #spa-menu a.tr-req{text-decoration:none}
/* 8.3 Choose by time: the cards end with their lists */
#view-spa .dsp-door .dsp-rows:last-child, #view-spa .dsp-door .n24:last-child{margin-bottom:4px}
/* 8.4 How booking works */
#view-spa .r4-how{display:grid; gap:36px; min-width:0}
#view-spa .r4-how-t{min-width:0}
#view-spa .r4-steps{list-style:none; margin:0; padding:0; counter-reset:r4; border-top:1px solid rgba(22,52,58,.14)}
#view-spa .r4-steps li{counter-increment:r4; display:grid; grid-template-columns:50px minmax(0,1fr); column-gap:14px; align-items:center; padding:18px 0; border-bottom:1px solid rgba(22,52,58,.14)}
#view-spa .r4-steps li::before{content:counter(r4); grid-row:1 / span 2; font-family:var(--display); font-style:italic; font-weight:300; font-size:44px; line-height:1; color:var(--seafoam-ink)}
#view-spa .r4-steps h3{margin:0; font:600 17px/1.35 var(--body); color:var(--ink); letter-spacing:0}
#view-spa .r4-steps p{margin:3px 0 0; font-size:15.5px; line-height:1.5; color:var(--ink-soft)}
#view-spa .r4-how-cta{display:flex; flex-wrap:wrap; align-items:center; gap:14px 22px; margin-top:26px}
#view-spa .r4-how-cta p{margin:0; font-size:15px; line-height:1.45; color:var(--ink-soft)}
#view-spa .r4-how-two{margin:22px 0 0; padding:14px 18px; border-radius:16px; background:var(--sand,#EFEBE3); font-size:14.5px; line-height:1.55; color:var(--ink-soft); text-wrap:pretty}
#view-spa .r4-how-two b{font-weight:600; color:var(--ink)}
@media (max-width:519px){ #view-spa .r4-how-cta .dsp-btn{width:100%; box-sizing:border-box} }
@media (min-width:900px){
  #view-spa .r4-how{grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr); gap:72px; align-items:center}
  #view-spa .r4-steps li{grid-template-columns:64px minmax(0,1fr); padding:22px 0}
  #view-spa .r4-steps li::before{font-size:54px}
  #view-spa .r4-steps h3{font-size:19px}
  #view-spa .r4-steps p{font-size:16.5px}
}
/* 8.5 Good to know: the note of a card stands apart from its rows */
#view-spa #spa-good .gk{display:flex; flex-direction:column}
#view-spa #spa-good .gk .gk-note{margin:auto 0 0; padding-top:18px; font-size:13.5px; line-height:1.5}
#view-spa #spa-good .gk .gk-note{border-top:0}
#view-spa #spa-good .gk .gk-note .r4-lead{font-weight:600; color:var(--seafoam-ink,#0C4A3F)}
@media (min-width:900px){ #view-spa #spa-good .gk .gk-note .r4-lead{color:var(--seafoam,#7DD3BC)} }
'''


def spa(h):
    h = spa_hero(h)
    h = spa_doors(h)
    h = spa_how(h)
    h = spa_buttons(h)
    h = spa_good(h)
    h = spa_faq(h)
    # audit_fixes.py turns every "Book a treatment" back into "Request a treatment" when it is re-run:
    # on the page itself and in the treatment-menu window the word is "Book" (the request window keeps its own title)
    i = h.find('id="view-spa"'); j = h.find('<dialog', i)
    if i < 0 or j < 0: note('    !! NOT FOUND: the view of the page')
    else:
        n = h[i:j].count('Request a treatment')
        h = h[:i] + h[i:j].replace('Request a treatment', 'Book a treatment') + h[j:]
        k = len(re.findall(r'data-umami-event="book-spa-menu-sheet">Request a treatment</a>', h))
        h = h.replace('data-umami-event="book-spa-menu-sheet">Request a treatment</a>', 'data-umami-event="book-spa-menu-sheet">Book a treatment</a>')
        if n or k: note(f'    8.2 "Request a treatment" -> "Book a treatment": {n + k} place(s)')
    return assets(h, SPA_CSS)


# ====================================================================== SOUNDSCAPE
def soundscape(h):
    """9.1 the early-list form of the first screen: name + group size, the two emails, WhatsApp in one line."""
    name = '<label class="ssd-f">Your name<input type="text" name="name" autocomplete="name" required></label>'
    size = ('<label class="ssd-f">How many people are coming?<select name="size"><option>Just me</option><option>2</option>'
            '<option>3–4</option><option>5–10</option><option>11–20</option></select></label>')
    m1 = '<label class="ssd-f">Email<input type="email" name="email" autocomplete="email" required></label>'
    m2 = '<label class="ssd-f">Confirm email<input type="email" name="email2" autocomplete="off" required></label>'
    wa = '<label class="ssd-f"><span>WhatsApp <i>(optional)</i></span><input type="tel" name="phone" autocomplete="tel"></label>'
    old = f'{name}\n<div class="ssd-two">\n{m1}\n{m2}\n{size}\n{wa}\n</div>'
    new = (f'<div class="ssd-two r4-two">\n{name}\n{size}\n{m1}\n{m2}\n</div>\n'
           + wa.replace('class="ssd-f"', 'class="ssd-f r4-row"'))
    h = rep(h, old, new, '9.1 form: name + group size, email + confirm email, WhatsApp in one line')
    return assets(h, SS_CSS)


SS_CSS = r'''
/* fix_round4a.py: Soundscape, 9.1 the early-list form of the first screen is compact */
#view-soundscape .ssd-form label.r4-row{flex-direction:row; align-items:center; justify-content:flex-start; gap:14px}
#view-soundscape .ssd-form label.r4-row > span{flex:none}
#view-soundscape .ssd-form label.r4-row input{margin-top:0; flex:1 1 auto; min-width:0; width:auto}
@media (min-width:940px){
  #view-soundscape .ssd-hero-in{grid-template-columns:minmax(0,1fr) minmax(0,520px); gap:56px; padding-block:22px 26px; min-height:min(680px, calc(100svh - 58px))}
  #view-soundscape .ssd-card{padding:20px 28px 10px; border-radius:26px}
  #view-soundscape .ssd-card h2{font-size:25px}
  #view-soundscape .ssd-form{gap:8px}
  #view-soundscape .ssd-note{font-size:13.5px; line-height:1.4}
  #view-soundscape .ssd-form legend{margin-bottom:5px}
  #view-soundscape .ssd-opt{grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px}
  #view-soundscape .ssd-opt label:nth-child(3){grid-column:auto}
  #view-soundscape .ssd-opt span, #view-soundscape .ssd-opt label:nth-child(3) span{display:block; min-height:0; padding:9px 11px 10px; font-size:12.5px; line-height:1.35; border-radius:13px}
  #view-soundscape .ssd-opt b, #view-soundscape .ssd-opt label:nth-child(3) b{margin:0 0 3px; font-size:15.5px; line-height:1.2}
  #view-soundscape .ssd-form input[type=text], #view-soundscape .ssd-form input[type=email], #view-soundscape .ssd-form input[type=tel], #view-soundscape .ssd-form select{height:40px; margin-top:4px; border-radius:12px; font-size:15.5px}
  #view-soundscape .ssd-form label.ssd-f{font-size:10.5px; letter-spacing:.1em; white-space:nowrap}
  #view-soundscape .ssd-two{gap:8px 12px}
  #view-soundscape .ssd-ck{font-size:13px; line-height:1.4; min-height:0; padding-block:2px}
  #view-soundscape .ssd-ck input{width:18px; height:18px}
  #view-soundscape .ssd-form .ssd-btn{min-height:48px; border-radius:15px}
  #view-soundscape .ssd-fine{margin:0; font-size:13px}
  #view-soundscape .ssd-priv{margin-top:-6px; font-size:12.5px}
  #view-soundscape .ssd-priv summary{min-height:28px}
}
@media (max-width:719px){
  #view-soundscape .ssd-card{padding:20px 18px 10px}
  #view-soundscape .ssd-form{gap:9px}
  #view-soundscape .ssd-card h2{font-size:25px}
  #view-soundscape .ssd-note{font-size:14px; line-height:1.4}
  #view-soundscape .ssd-opt{gap:8px}
  #view-soundscape .ssd-opt span{padding:9px 13px}
  #view-soundscape .ssd-opt label:nth-child(3) span{min-height:44px}
  #view-soundscape .ssd-two.r4-two{grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:9px 10px}
  #view-soundscape .ssd-two.r4-two label:first-child{grid-column:1 / -1}
  #view-soundscape .ssd-two.r4-two label:nth-child(2){grid-column:1 / -1; flex-direction:row; align-items:center; justify-content:space-between; gap:12px}
  #view-soundscape .ssd-two.r4-two label:nth-child(2) select{margin-top:0; width:132px; flex:none}
  #view-soundscape .ssd-form input[type=text], #view-soundscape .ssd-form input[type=email], #view-soundscape .ssd-form input[type=tel], #view-soundscape .ssd-form select{height:44px; margin-top:5px}
  #view-soundscape .ssd-form label.r4-row input, #view-soundscape .ssd-two.r4-two label:nth-child(2) select{margin-top:0}
  #view-soundscape .ssd-fine{font-size:13.5px}
}
'''

# ====================================================================== ALL-INCLUSIVE
AI_NOTE_OLD = 'Booking online? Add the All-Inclusive Plan as an extra when you book. Already booked?'
AI_NOTE_NEW = 'Booking online? Add the All-Inclusive Plan at the <b>Extras</b> step of our booking page. Prefer email, or already booked?'
AI_W1_OLD = '<h3>Booking online</h3><p>Choose your room and add the <b>All-Inclusive Plan</b> as an extra when you book.</p>'
AI_W1_NEW = ('<h3>Booking online</h3><p>Choose your room and dates on our booking page. At the second step, <b>Extras</b>, '
             'add the <b>All-Inclusive Plan</b>.</p><ol class="r4-flow" aria-label="The three steps of our booking page">'
             '<li>Your details</li><li class="on">Extras</li><li>Review</li></ol>')
AI_W3_OLD = '<h3>Already booked</h3><p>Email <a'
AI_W3_NEW = '<h3>By email</h3><p>Already booked, or would you rather we add it for you? Email <a'
BAND = ('<!--rb:ai-band--><div class="rb-band r4-duo" id="ai-band">'
        '<figure><img src="/img/d-dining-blushys.webp" alt="A table under the roof at Blushy’s Bar &amp; Grill, with the pool and the sea behind it" '
        'width="1440" height="960" loading="lazy" decoding="async"><figcaption><span>Blushy’s Bar &amp; Grill: breakfast and lunch on the plan</span></figcaption></figure>'
        '<figure><img src="/img/d-dining-gatsbys.webp" alt="Tables set outside for dinner at Gatsby’s Restaurant, under string lights at dusk" '
        'width="1440" height="960" loading="lazy" decoding="async"><figcaption><span>Gatsby’s Restaurant: dinner on the plan</span></figcaption></figure>'
        '</div><!--/rb:ai-band-->')

AI_CSS = r'''
/* fix_round4a.py: All-Inclusive Plan */
/* 5.1 the three steps of the booking page, "Extras" marked */
.dpt .dpt-ways .r4-flow{list-style:none; margin:16px 0 0; padding:0; display:flex; flex-wrap:wrap; align-items:center; gap:8px 6px; font:600 12.5px/1.2 var(--body); color:rgba(255,255,255,.78)}
.dpt .dpt-ways .r4-flow li{background:none; border:1px solid rgba(255,255,255,.26); border-radius:999px; padding:7px 12px}
.dpt .dpt-ways .r4-flow li + li{position:relative; margin-left:16px}
.dpt .dpt-ways .r4-flow li + li::before{content:""; position:absolute; left:-17px; top:50%; width:10px; height:1px; background:rgba(255,255,255,.5)}
.dpt .dpt-ways .r4-flow li.on{background:var(--seafoam); border-color:var(--seafoam); color:var(--ocean-deep)}
/* 5.3 + 5.6 two photos side by side: Blushy's (more table, less ceiling) and Gatsby's */
.dpt .r4-duo{display:grid; grid-template-columns:minmax(0,1fr); gap:3px; background:var(--shell,#FDFCFA)}
.dpt .r4-duo figure{position:relative; margin:0; min-width:0; overflow:hidden; background:var(--ocean-deep)}
.dpt .r4-duo figure:first-child img{object-position:50% 100%; transform:scale(1.16); transform-origin:50% 100%}
.dpt .r4-duo figure + figure img{object-position:50% 78%}
.dpt .r4-duo figcaption span{max-width:none}
@media (min-width:700px){
  .dpt .r4-duo{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .dpt .r4-duo figcaption{padding:70px 28px 20px}
}
@media (min-width:1264px){ .dpt .r4-duo figure:first-child figcaption{padding-left:calc(50vw - 600px + 32px)} }
/* 5.4 One day on the plan: heading to "All of it on the plan" on one laptop screen */
@media (min-width:900px){
  .dpt #dpt-ai-day{padding-block:52px 60px}
  .dpt #dpt-ai-day .dpt-hh{margin-bottom:28px}
  .dpt #dpt-ai-day .dai-fr4{max-width:1000px; margin-inline:auto; gap:16px}
  .dpt #dpt-ai-day .dai-f{min-height:clamp(300px,23.5vw,340px); padding:18px 20px 20px}
  .dpt #dpt-ai-day .dai-f:nth-child(even){margin-top:24px}
  .dpt #dpt-ai-day .dai-f:nth-child(odd){margin-bottom:24px}
  .dpt #dpt-ai-day .dai-f h3{font-size:23px}
  .dpt #dpt-ai-day .dai-f p{font-size:14px}
  .dpt #dpt-ai-day .dai-all{margin-top:30px}
}
/* 5.5 What the plan covers: the price block follows the two cards at the gap between the cards */
.dpt #ai-inc{padding-bottom:16px}
@media (min-width:900px){ .dpt #ai-inc{padding-bottom:22px} }
'''


def allinclusive(h):
    h = rep(h, AI_NOTE_OLD, AI_NOTE_NEW, '5.1 hero note: the Extras step, or email')
    h = rep(h, AI_W1_OLD, AI_W1_NEW, '5.1 Three ways: booking online, the Extras step')
    h = rep(h, AI_W3_OLD, AI_W3_NEW, '5.1 Three ways: by email')
    if 'SiteMinder' in re.sub(r'<(script|style)\b.*?</\1>', '', h, flags=re.S): note('    !! the word SiteMinder is on the page')
    new, k = re.subn(r'<!--rb:ai-band-->.*?<!--/rb:ai-band-->', lambda m: BAND, h, count=1, flags=re.S)
    if not k: note('    !! NOT FOUND: 5.3 the photo band')
    else: note('    5.3 + 5.6 photo band: Blushy’s Bar & Grill and Gatsby’s Restaurant' + (' (already done)' if new == h else ''))
    return assets(new, AI_CSS)


# ====================================================================== AIRPORT TRANSFER
TR_OLD = ('<li><b>1–4 people</b><span>in a private car</span></li><li><b>Taxes</b><span>included</span></li></ul>'
          '<p class="dtr-fine">Each extra person: $25. For more than 4 people, email us so we can arrange the right vehicle.</p>')
TR_NEW = ('<li><b>1–4 people</b><span>in a private car</span></li><li class="r4-x"><b>$25</b><span>each extra person</span></li>'
          '<li><b>Taxes</b><span>included</span></li></ul>'
          '<p class="dtr-fine">For more than 4 people, email us so we can arrange the right vehicle.</p>')
TR_CSS = r'''
/* fix_round4a.py: Airport transfer, 6.1 "each extra person" is a tile of the price strip */
.dtr-facts li:last-child:nth-child(odd){grid-column:1 / -1}
@media (min-width:900px){
  .dtr-facts{grid-template-columns:repeat(5,auto); justify-content:space-between}
  .dtr-facts li, .dtr-facts li:nth-child(even){padding-inline:26px}
  .dtr-facts li:first-child{padding-left:0}
  .dtr-facts li:last-child:nth-child(odd){grid-column:auto; padding-right:0}
}
@media (min-width:1100px){ .dtr-facts{grid-template-columns:repeat(5,1fr)} .dtr-facts li, .dtr-facts li:nth-child(even){padding-inline:24px} .dtr-facts li:first-child{padding-left:0} }
.dtr-fine{padding-top:14px}
'''


def transfer(h):
    h = rep(h, TR_OLD, TR_NEW, '6.1 price strip: "$25 each extra person" as a tile')
    return assets(h, TR_CSS)


# ====================================================================== STAY
FIT = ('<!--r4:fit--><aside class="r4-fit" aria-labelledby="r4-fit-h"><div class="r4-fit-t"><p class="r4-fit-eb">For hotel guests · nearby</p>'
       '<h3 id="r4-fit-h">Sports Complex &amp; Fitness Centre</h3>'
       '<p>Through our partnership with Couples Swept Away, guests staying with us can get day access to its Sports Complex '
       '(tennis, pickleball, squash, racquetball, basketball and other court sports) and its Fitness Centre, a fully equipped modern gym. '
       'About 450 m from the hotel: a 6-minute walk or a 1-minute drive.</p></div>'
       '<div class="r4-fit-p"><b>$39</b><span>per person, per day</span>'
       '<small>Day access to these two facilities only, not to the rest of the resort. Ask at the front desk.</small></div></aside><!--/r4:fit-->')
STAY_CSS = r'''
/* fix_round4a.py: Stay, 14.1 Sports Complex & Fitness Centre for hotel guests */
#view-stay #rooms .r4-fit{margin:14px 0 0; padding:24px 22px; border-radius:20px; background:var(--sand,#EFEBE3); color:var(--ink,#16343A); display:grid; gap:18px}
#view-stay #rooms .r4-fit-eb{margin:0 0 8px; font:600 12px/1.4 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam-ink,#0C4A3F)}
#view-stay #rooms .r4-fit h3{margin:0 0 8px; font-family:var(--display); font-weight:400; font-size:24px; line-height:1.2; letter-spacing:-.01em; color:var(--ink,#16343A)}
#view-stay #rooms .r4-fit p{margin:0; font-size:15px; line-height:1.55; color:var(--ink-soft,#4A5F63); max-width:68ch; text-wrap:pretty}
#view-stay #rooms .r4-fit-p{display:grid; gap:2px; align-content:center; padding-top:16px; border-top:1px solid rgba(22,52,58,.16)}
#view-stay #rooms .r4-fit-p b{font-family:var(--display); font-weight:400; font-size:38px; line-height:1.05; color:var(--ink,#16343A)}
#view-stay #rooms .r4-fit-p span{font-size:14.5px; color:var(--ink-soft,#4A5F63)}
#view-stay #rooms .r4-fit-p small{display:block; margin-top:10px; font-size:13.5px; line-height:1.5; color:var(--ink-soft,#4A5F63); max-width:34ch; text-wrap:pretty}
@media (min-width:900px){
  #view-stay #rooms .r4-fit{margin-top:18px; padding:28px 36px; border-radius:24px; grid-template-columns:minmax(0,1fr) 280px; gap:44px; align-items:center}
  #view-stay #rooms .r4-fit-p{padding:4px 0 4px 40px; border-top:0; border-left:1px solid rgba(22,52,58,.16)}
}
'''


def stay(h):
    new, k = re.subn(r'<!--r3:stay-card-ai-->.*?<!--/r3:stay-card-ai-->', '', h, flags=re.S)
    note(f'    3.1 room cards: {k} All-Inclusive links removed' + ('' if k else ' (already done)'))
    h = new
    if 'class="r3-plan"' not in h or 'id="st-included"' not in h: note('    !! the line above the rooms or the All-Inclusive block is missing')
    h = re.sub(r'<!--r4:fit-->.*?<!--/r4:fit-->', '', h, flags=re.S)
    m = re.search(r'<div class="every">.*?</ul></div>', h, flags=re.S)
    if not m: note('    !! NOT FOUND: 14.1 "With every room" (the fitness card goes under it)')
    else:
        h = h[:m.end()] + FIT + h[m.end():]; note('    14.1 Sports Complex & Fitness Centre: card under "With every room"')
    return assets(h, STAY_CSS)


# ====================================================================== HOME
HOME_AT = '<div class="gk-long"><dt>Getting around</dt>'
HOME_FIT = ('<!--r4:fit--><div class="gk-long"><dt>Sports &amp; fitness nearby</dt><dd>For hotel guests: day access to the Sports Complex '
            '&amp; Fitness Centre at Couples Swept Away, $39 per person per day. Ask at the front desk.</dd></div><!--/r4:fit-->')


def home(h):
    h = re.sub(r'<!--r4:fit-->.*?<!--/r4:fit-->', '', h, flags=re.S)
    i = h.find(HOME_AT)
    j = h.find('</dl>', i) if i >= 0 else -1
    if j < 0: note('    !! NOT FOUND: 14.1 Good to know, "Your stay"'); return h
    k = h.rfind('</div>', i, j) + 6            # after the last row of the card "Your stay"
    note('    14.1 Good to know, "Your stay": Sports & fitness nearby, for hotel guests')
    return h[:k] + HOME_FIT + h[k:]


# ====================================================================== 404
E404 = [
    ('the $1 per night Jamaica hospitality tax', '$1 per room per night Jamaica accommodation tax', 'tax line'),
    ('>Request these dates</button>', '>Request this room</button><p class="fine fsw-note">No payment now. We check your dates and reply by email within 24–48 hours.</p>', 'button "Request this room" and its note'),
    ('use <b>Request these dates</b> on the room', 'use <b>Request this room</b> on the room', 'the note of the dates sheet'),
    ('and one Deluxe Hotel Suite, the only room at FootePrints with a bathtub. It also has a large private balcony.',
     'and one Deluxe Hotel Suite. The Deluxe Hotel Suite is the only room at the hotel with a bathtub, and it has a large balcony.', 'Deluxe text'),
    ('Large private balcony in the Deluxe Hotel Suite', 'Large balcony in the Deluxe Hotel Suite', 'Deluxe amenity'),
    ('WhatsApp us on +1 855 822-3591', 'WhatsApp us on +1 (855) 822-3591', 'WhatsApp number format'),
]


def e404(h):
    for a, b, name in E404:
        n = h.count(a)
        if n: h = h.replace(a, b); note(f'    13.2 {name}: {n} place(s)')
        elif b in h: note(f'    13.2 {name} (already done)')
        else: note(f'    !! NOT FOUND: 13.2 {name}')
    for old in ('Request these dates', 'hospitality tax', 'US$'):
        v = re.sub(r'<(script|style)\b.*?</\1>', '', h, flags=re.S)
        if old in v and not (old == 'US$' and 'J$' in v): note(f'    !! still on the page: {old}')
    return h


# ====================================================================== DOCTOR BIRD
BIRD = PUB / 'assets' / 'bird.b2d484fe.js'
B_FIT_Q = 'Is there a gym or tennis nearby?'
B_FIT = {"t": "stay", "s": "", "q": B_FIT_Q,
         "a": ("<strong>Yes, for guests staying with us.</strong> Through our partnership with Couples Swept Away, hotel guests can get day access to its "
               "<strong>Sports Complex &amp; Fitness Centre</strong> for <strong>$39 per person, per day</strong>.\n\n"
               "The Sports Complex has tennis, pickleball, squash, racquetball, basketball and other court sports. The Fitness Centre is a fully equipped modern gym.\n\n"
               "It’s about 450 m from the hotel: a 6-minute walk or a 1-minute drive. Day access covers these two facilities only, not the rest of the resort. "
               "<strong>Ask at the front desk.</strong>"),
         "k": "gym fitness tennis pickleball squash racquetball basketball sport sports court courts workout exercise train training weights couples swept away complex centre center",
         "l": [["See the rooms", "#stay"]], "n": []}
B_ROUTE = {"need": [["gym", "fitness", "tennis", "pickleball", "squash", "racquetball", "basketball", "workout"]],
           "a": B_FIT["a"], "l": [["See the rooms", "#stay"]]}
B_TXT = [
    ('Jodi-Ann, our events coordinator, plans it with you.', 'Our event coordinator plans it with you.'),
    ('<strong>Jodi-Ann</strong>, our events coordinator, and a dedicated coordinator on the day.',
     '<strong>Our event coordinator</strong>, and a dedicated coordinator on the day.'),
]
# spa answers: question -> (new question or None, new answer as HTML)
B_SPA = {
    'Can I just walk in?': (None, '<p><strong>Walk-ins are welcome</strong>, but <strong>booking ahead is best</strong>, so we can keep a time for you.</p>'
                                  '<p>Book online on the <strong>Audrey’s Spa</strong> page: you choose a free time and get your confirmation by email.</p>'),
    'Does the request confirm my booking?': ('Is my booking confirmed when I book online?',
        '<p><strong>Yes.</strong> You choose a free time on our booking page and get your confirmation by email, with a link to change the time or cancel.</p>'
        '<p>A <strong>treatment for two</strong> is arranged by request: we <strong>reply by email to confirm your time</strong>, or suggest the closest one that’s free.</p>'),
}
B_SPA_TXT = [
    ('<p>You can also ask for <strong>any treatment for two people</strong>: choose <strong>For 2 people</strong> in the request form. When two of our therapists are free at your time, we’ll do it side by side.</p>',
     '<p>The Couples Massage is requested on the same booking page: choose the time you’d like and we reply by email to confirm.</p>'
     '<p>You can also ask for <strong>any treatment for two people</strong>: tell us in the notes when you book, or ask our front desk. When two of our therapists are free at your time, we’ll do it side by side.</p>'),
    ('<strong>plus 10% government tax and 15% service charge</strong>: the request form shows your total before you send it. You can pay',
     '<strong>plus 10% government tax and 15% service charge</strong>. Nothing is charged online: you pay at the spa. You can pay'),
]
B_ROUTE_SPA_OLD = ('Choose your treatment on the <strong>Audrey’s Spa</strong> page and tap <strong>Request a treatment</strong> to send a request. '
                   'Our front desk <strong>replies to confirm your time</strong>, or suggests the closest one that’s free.')
B_ROUTE_SPA_NEW = ('Choose your treatment on the <strong>Audrey’s Spa</strong> page and tap <strong>Book a treatment</strong>: you pick a free day and time '
                   'and get your <strong>confirmation by email</strong>, with a link to change the time or cancel. You pay at the spa, by card.')


def plain(x): return re.sub(r'<[^>]+>', ' ', x)


def bird():
    s = BIRD.read_text(encoding='utf-8')
    p = 'window.FP_BIRD='
    i = s.find(p)
    if i < 0: note('    !! NOT FOUND: window.FP_BIRD'); return
    i += len(p)
    d, end = json.JSONDecoder().raw_decode(s, i)
    was = json.dumps(d, ensure_ascii=False)
    if was != s[i:end]: note('    !! the data would not be written back the same way (left as it is)'); return

    def walk(o, f):
        if isinstance(o, dict): return {k: walk(v, f) for k, v in o.items()}
        if isinstance(o, list): return [walk(v, f) for v in o]
        return f(o) if isinstance(o, str) else o
    # 10.7 the coordinator's name
    def names(x):
        for a, b in B_TXT: x = x.replace(a, b)
        return x
    d = walk(d, names)
    if 'Jodi' in json.dumps(d, ensure_ascii=False): note('    !! the coordinator’s name is still in the data')
    # spa: online booking
    for it in d['items']:
        if it.get('t') != 'spa': continue
        if it['q'] in B_SPA:
            q, hh = B_SPA[it['q']]
            if q:
                d['pages'] = walk(d['pages'], lambda x, a=it['q'], b=q: b if x == a else x); it['q'] = q
            it['h'] = hh; it['a'] = plain(hh)
        elif 'h' in it:
            for a, b in B_SPA_TXT:
                if a in it['h']: it['h'] = it['h'].replace(a, b); it['a'] = plain(it['h'])
        it['l'] = [['Book a treatment', x[1]] if x[0] == 'Request a treatment' else x for x in it.get('l', [])]
    d['routes'] = walk(d['routes'], lambda x: x.replace(B_ROUTE_SPA_OLD, B_ROUTE_SPA_NEW))
    # fix_sitewide.py turns "Book a treatment" back into "Request a treatment" when it is re-run
    fix = lambda x: x.replace('Request a treatment', 'Book a treatment')
    d['items'] = [walk(x, fix) if x.get('t') == 'spa' else x for x in d['items']]
    d['routes'] = [walk(r, fix) if 'spa' in json.dumps(r['need']) else r for r in d['routes']]
    left = [k for k in ('Request a treatment', 'request form') if k in json.dumps([x for x in d['items'] if x.get('t') == 'spa'] + d['routes'], ensure_ascii=False)]
    if left: note(f'    !! spa answers still say: {left}')
    # 14.1 the gym and the courts
    if not any(x['q'] == B_FIT_Q for x in d['items']):
        d['items'].append(B_FIT)
        for t in d['topics']:
            if t['k'] == 'stay': t['c'] += 1
    else:
        d['items'] = [B_FIT if x['q'] == B_FIT_Q else x for x in d['items']]
    d['routes'] = [r for r in d['routes'] if 'gym' not in r['need'][0]] + [B_ROUTE]
    now = json.dumps(d, ensure_ascii=False)
    if now == was: note('    Doctor Bird: no change'); return
    BIRD.write_text(s[:i] + now + s[end:], encoding='utf-8')
    note('    Doctor Bird: “our event coordinator”, spa answers about online booking, the answer about the gym and the courts')


# ====================================================================== run
PAGES = [('spa/index.html', spa), ('soundscape/index.html', soundscape), ('all-inclusive/index.html', allinclusive),
         ('airport-transfer/index.html', transfer), ('stay/index.html', stay), ('index.html', home), ('404.html', e404)]


def main():
    for rel, f in PAGES:
        p = PUB / rel
        note(rel)
        if not p.exists(): note('    !! NOT FOUND: the file'); continue
        h = p.read_text(encoding='utf-8')
        new = f(h)
        if new != h: p.write_text(new, encoding='utf-8'); note('    -> written')
        else: note('    -> no change')
    note('assets/bird.b2d484fe.js')
    bird()
    print('\n'.join(log))


if __name__ == '__main__':
    main()
