#!/usr/bin/env python3
"""Site-wide pass after the eight-lens audit (16 Dec 2026): what is repeated on every page.
Re-runnable: a second run changes nothing. It edits all 17 pages (public/**/index.html) and two shared files,
in place, the way home_edits.py and make_kids.py already do:
  public/assets/bird.b2d484fe.js    Doctor Bird's answers
  public/assets/site-0.d5387779.js  two strings in the room request (tax name, phone format)

Run order (this script is last but one):
  make_kids -> home_edits -> launch_links -> (make_allinclusive) -> audit_fixes -> fix_home_stay -> fix_dining
  -> fix_daypass_spa_etc -> fix_events_work_privacy -> fix_sitewide -> menu_sync
  python3 build/fix_sitewide.py
Always re-run it after home_edits.py (which rewrites some of Doctor Bird's answers) and after any script that
re-creates a page.

What it does
 1. Doctor Bird: outdated answers brought in line with the passport and the pages (happy hour, tipping, dietary
    labels, paying, accommodation tax, weddings without a guest number, free parking, "Request this room",
    "Request a treatment", contacts in the full phone format, no link to the old menu site).
 2. Shared windows on every page (room windows, Compare rooms, Check dates, spa request, spa menu, group table,
    the menu drawer): the same wording as on the Stay and Spa pages.
 3. Titles of the hidden windows are no longer <h2> (they were about 30 extra h2 on every page): same look,
    <div role="heading" aria-level="2">.
 4. "Open on Instagram" goes to the hotel's profile; no link to menus.negrilfooteprints.com is left.

Facts: 00 Опорные файлы/01 Паспорт отеля.md and "Состояние.md" (15-16 Dec 2026). Nothing unconfirmed is added.
"""
import json, pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
BIRD = PUB / 'assets' / 'bird.b2d484fe.js'
SITE0 = PUB / 'assets' / 'site-0.d5387779.js'
IG = 'https://www.instagram.com/negrilfooteprintshotel/'
log = []


def note(s): log.append(s)


# ---------------------------------------------------------------- helpers
def rep(t, old, new, name, required=False):
    """Replace old with new everywhere. Already replaced (or not on this page) = fine, unless required."""
    assert old not in new, f'{name}: the new text contains the old one (a second run would change it again)'
    if old in t:
        note(f'    {name}: {t.count(old)}')
        return t.replace(old, new)
    if required and new not in t:
        note(f'    !! NOT FOUND: {name}')
    return t


def text_nodes(t, fn):
    """Apply fn to text between tags only (never inside <script>, <style> or a tag's attributes)."""
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', t, flags=re.S)
    n = 0
    for i in range(0, len(parts), 2):
        new = fn(parts[i])
        if new != parts[i]:
            n += 1; parts[i] = new
    return ''.join(parts), n


DIALOG = re.compile(r'<dialog\b[^>]*>.*?</dialog>', re.S)


def dialog(t, did):
    """(start, end) of the <dialog id="did">…</dialog>, or None."""
    for m in DIALOG.finditer(t):
        if re.search(r'\bid="%s"' % re.escape(did), m.group(0)[:m.group(0).index('>') + 1]):
            return m.start(), m.end()
    return None


# ---------------------------------------------------------------- 1. Doctor Bird
MENUS_OLD = re.compile(r'https://menus\.negrilfooteprints\.com/[^"\s<]*')
MENU_HASH = {'drinks': '#menu-drinks', 'breakfast': '#menu-breakfast', 'lunch': '#menu-lunch', 'dinner': '#menu-dinner', 'kids': '#menu-kids'}
MENU_PATH = {'drinks': '/dining/drinks/', 'breakfast': '/dining/breakfast/', 'lunch': '/dining/lunch/', 'dinner': '/dining/dinner/', 'kids': '/dining/kids/'}


def strip(h): return re.sub(r'<[^>]+>', ' ', h)   # the way home_edits.py fills the "a" field from "h"


B_GLOBAL = [  # in every answer, note and route
    ('the US$1 per night Jamaica hospitality tax', 'US$1 per room per night Jamaica accommodation tax'),
    ('hospitality tax', 'accommodation tax'),
    ('Request these dates', 'Request this room'),
    ('a large private balcony', 'a large balcony'),
    ('has a large private one', 'has a large one'),
    ('Book a treatment', 'Request a treatment'),
    ('cereals and whole grains', 'cereals and granola'),
]

# answers shown as HTML ("h"); "a" is the same text without tags (used for search)
B_H = {
    ('stay', 'What should I know before I arrive?'):
        '<p>Check-in is <strong>from 3 PM</strong> and check-out is <strong>by 12 PM</strong>.</p>'
        '<p>Late check-out is <strong>$60 until 3 PM</strong> or <strong>$120 until 6 PM</strong>, taxes included, when the hotel isn’t fully booked '
        'and your room isn’t needed for arriving guests. Add it to your room request, or ask the front desk.</p>'
        '<p>We’re a <strong>cashless property</strong>: cards, Apple Pay and Google Pay. Paying in Jamaican dollars by card works at '
        '<strong>J$160 = US$1</strong>. Hotel guests have a <strong>$200 card pre-authorisation</strong> at check-in, released within 24 hours of check-out.</p>',
    ('dining', 'Is there a happy hour?'):
        '<p>Yes, <strong>every day from 4 to 6 PM at Blushy’s Bar &amp; Grill</strong>: <strong>two for one on the ten drinks marked on the menu</strong>: '
        'Footesie, Blushy’s Special, Smile Jamaica, Purple Rain, Rum Punch, Daiquiri, Bartender’s Special, Espresso Martini, Shirley Temple and Red Stripe.</p>',
    ('dining', 'How many people can you seat together?'):
        '<p>Up to <strong>10 guests at one table</strong>. Online booking is for up to 5 guests. For <strong>6 or more</strong>, send a group table request '
        'on the Dining page: a <strong>US$100 non-refundable deposit</strong> holds the table.</p><p>For a bigger group, contact us and we’ll plan it with you.</p>',
    ('dining', 'Do you have vegetarian, vegan and gluten-free dishes?'):
        '<p>Yes. Dinner has a <strong>vegetarian section</strong>, and dishes are marked <strong>Vegan</strong>, <strong>Vegetarian</strong> and '
        '<strong>Gluten-free</strong> in words on the breakfast, lunch and dinner menus.</p>',
    ('dining', 'How do I pay?'):
        '<p>By <strong>card, Apple Pay or Google Pay</strong>: Negril FootePrints Hotel is <strong>cashless</strong>. Hotel guests can also charge a meal to their room.</p>'
        '<p>Prices are in US dollars, <strong>plus 10% government tax and 15% service charge</strong>: it’s all on your bill. '
        'You can pay by card in Jamaican dollars, at <strong>J$160 = US$1</strong>.</p>',
    ('spa', 'Do you have a couples massage?'):
        '<p>Yes. Our <strong>Couples Massage</strong> is <strong>60 minutes, $250</strong>, for two, side by side in the same room.</p>'
        '<p><strong>Couples Massage and selected body treatments for two need at least 24 hours’ notice</strong>, so we can arrange two therapists and the room.</p>'
        '<p>You can also ask for <strong>any treatment for two people</strong>: choose <strong>For 2 people</strong> in the request form. '
        'When two of our therapists are free at your time, we’ll do it side by side.</p>',
    ('spa', 'Can I have a massage while pregnant?'):
        '<p>Yes, we offer a <strong>Pregnancy Massage</strong>, <strong>60 minutes, $110</strong>. It is offered <strong>after the first trimester</strong>, '
        'depending on your health. Please mention it in your request.</p>',
    ('spa', 'How do I pay?'):
        '<p>By <strong>card, Apple Pay or Google Pay</strong>, at the hotel: Negril FootePrints Hotel is <strong>cashless</strong>. '
        'Hotel guests can charge a treatment to their room.</p>'
        '<p>Prices are in US dollars, <strong>plus 10% government tax and 15% service charge</strong>: the request form shows your total before you send it. '
        'You can pay by card in Jamaican dollars, at <strong>J$160 = US$1</strong>.</p>',
    ('events', 'How many guests can you host?'):
        '<p>From <strong>just the two of you</strong> to <strong>a larger celebration with the whole hotel</strong>: tell us your number and we’ll tell you what works.</p>'
        '<p>For your guests to stay with you, you can book <strong>the whole hotel: all 32 rooms</strong>, around 64 guests.</p>',
}
# answers kept as text with blank lines between paragraphs ("a" only)
B_A = {
    ('dining', 'Should I tip my server?'):
        'A <strong>15% service charge</strong> is already on your bill. A tip for your server is <strong>at your discretion</strong>.',
    ('events', 'Can we celebrate or get married with you?'):
        'We’d love that. Birthdays, anniversaries, baby showers and private dinners are all welcome.\n\n'
        'For weddings, we host everything from <strong>an elopement for two</strong> to <strong>a larger celebration with the whole hotel</strong>, '
        'with <strong>all 32 rooms</strong> for your guests: tell us your number and we’ll tell you what works. Wedding packages start at <strong>US$1,999</strong>.',
    ('here', 'Is there parking?'):
        'Yes, and it’s <strong>free</strong>. There is <strong>one car park on site</strong>, shared by hotel guests and visitors.',
    ('here', 'Do you take cash?'):
        '<strong>No.</strong> Negril FootePrints Hotel is a <strong>cashless property</strong>: we take cards, Apple Pay and Google Pay. '
        'Paying in Jamaican dollars by card works at <strong>J$160 = US$1</strong>.',
    ('here', 'How do I contact the hotel?'):
        'By email: <strong>reservations@negrilfooteprints.com</strong> for rooms; <strong>frontdesk@negrilfooteprints.com</strong> for dining, the spa, '
        'candlelight dinners and general questions; <strong>media@negrilfooteprints.com</strong> for brands, press and creators.\n\n'
        '<strong>Call</strong> +1 (718) 785-0558. Calling from Jamaica: +1 (876) 601-0028, +1 (876) 940-6707 or +1 (876) 940-6487 '
        '(<strong>phone calls only</strong>, no WhatsApp).\n\n'
        '<strong>WhatsApp</strong> +1 (855) 822-3591, for quick questions.\n\n'
        'For weddings and celebrations, send a celebration request on our Celebrations page.',
}
B_LINKS = {
    ('dining', 'Is there a happy hour?'): [['See the drinks menu', '#menu-drinks']],
    ('here', 'How do I contact the hotel?'): [['Email the front desk', 'mailto:frontdesk@negrilfooteprints.com'], ['Call', 'tel:+17187850558'],
                                              ['WhatsApp', 'https://wa.me/18558223591'], ['Weddings and celebrations', '#events']],
}


def short(x, n=150):
    x = re.sub(r'\s+', ' ', strip(x)).strip()
    return x if len(x) <= n else x[:n] + '…'


def bird():
    s = BIRD.read_text(encoding='utf-8')
    pre = 'window.FP_BIRD='; i = s.index(pre) + len(pre)
    D, end = json.JSONDecoder().raw_decode(s[i:]); tail = s[i + end:]
    ch = []

    def setf(it, f, new, why):
        old = it.get(f)
        if old != new:
            it[f] = new
            if f != 'a' or 'h' not in it:
                ch.append(f'    [{it.get("q", "route")}] {why}: {short(old) if isinstance(old, str) else old} -> {short(new) if isinstance(new, str) else new}')

    def every(fn, why):
        for it in D['items'] + D['routes']:
            for f in ('a', 'h'):
                if isinstance(it.get(f), str): setf(it, f, fn(it[f]), why)
            if isinstance(it.get('n'), list):
                new = [fn(x) for x in it['n']]
                if new != it['n']:
                    ch.append(f'    [{it.get("q", "route")}] note, {why}'); it['n'] = new
            if isinstance(it.get('l'), list):
                new = [[fn(l[0]), l[1]] for l in it['l']]
                if new != it['l']:
                    ch.append(f'    [{it.get("q", "route")}] button, {why}'); it['l'] = new

    for old, new in B_GLOBAL:
        every(lambda x, old=old, new=new: x.replace(old, new), f'"{old}" -> "{new}"')
    # no guest number for weddings (reception capacity is not confirmed)
    every(lambda x: re.sub(r'\s*\(up to about 150 guests\)', '', x), 'no "up to about 150 guests"')
    # happy hour in "What's on": the ten marked drinks
    every(lambda x: x.replace('with 2-for-1 on selected drinks.', 'with two for one on the ten drinks marked on the menu.'), 'happy hour: the ten marked drinks')

    Q = {(it['t'], it['q']): it for it in D['items']}
    for key, h in B_H.items():
        it = Q.get(key)
        if not it: ch.append(f'    !! NOT FOUND: bird question {key}'); continue
        setf(it, 'h', h, 'answer'); setf(it, 'a', strip(h), 'answer')
    for key, a in B_A.items():
        it = Q.get(key)
        if not it: ch.append(f'    !! NOT FOUND: bird question {key}'); continue
        if 'h' in it: del it['h']; ch.append(f'    [{key[1]}] old html answer dropped')
        setf(it, 'a', a, 'answer')
    for key, l in B_LINKS.items():
        it = Q.get(key)
        if it: setf(it, 'l', l, 'buttons')
    # any link to the old menu site -> the menu page on this site; one button per address
    for it in D['items'] + D['routes']:
        l2 = []
        for lab, href in it.get('l', []):
            m = MENUS_OLD.fullmatch(href)
            if m:
                key = next((k for k in MENU_HASH if href.endswith('#' + k)), None)
                href = MENU_HASH.get(key, '#dining')
            if all(href != x[1] for x in l2): l2.append([lab, href])
        if l2 != it.get('l', []): setf(it, 'l', l2, 'buttons')
    # the All-Inclusive Plan has its own page now
    it = Q.get(('stay', 'Is FootePrints all-inclusive?'))
    if it and not any(l[1] == '#allinclusive' for l in it['l']):
        setf(it, 'l', [['The All-Inclusive Plan', '#allinclusive']] + it['l'], 'buttons')

    t = s[:i] + json.dumps(D, ensure_ascii=False) + tail
    left = [w for w in ('hospitality tax', 'Request these dates', 'menus.negrilfooteprints', 'about 150', 'never expected', 'Book a treatment', 'Finkel',
                        'V (vegan)', '855 822-3591', '718 785-0558', 'selected cocktails') if w in t]
    if left: ch.append('    !! still in the bird data: ' + ', '.join(left))
    note('Doctor Bird (assets/bird.b2d484fe.js): ' + ('nothing to change' if t == s and not left else f'{len(ch)} changes'))
    log.extend(ch)
    if t != s: BIRD.write_text(t, encoding='utf-8')


def site0():
    s = t = SITE0.read_text(encoding='utf-8')
    note('site-0.js (room request)')
    t = rep(t, "L.push(['Jamaica hospitality tax · '", "L.push(['Jamaica accommodation tax · '", 'price lines: accommodation tax', required=True)
    t = rep(t, 'or WhatsApp us on +1 855 822-3591.', 'or WhatsApp us on +1 (855) 822-3591.', 'error message: phone format', required=True)
    if t != s: SITE0.write_text(t, encoding='utf-8')


# ---------------------------------------------------------------- 2. shared windows
DELUXE_NEW = ('Two Deluxe Junior Suites with a king bed, and one Deluxe Hotel Suite. The Deluxe Hotel Suite is the only room at the hotel with a bathtub, '
              'and it has a large balcony.</p>')
TAX_NEW = 'US$1 per room per night Jamaica accommodation tax'
NOTE = '<p class="fine fsw-note">No payment now. We check your dates and reply by email within 24–48 hours.</p>'
DEPOSIT = ('<!--fsw:grp-deposit--><p class="fine tight">A <b>US$100 non-refundable deposit</b> holds a table for 6 or more. Our largest table seats 10.</p>'
           '<!--/fsw:grp-deposit-->')
GRP_ANCHOR = '<b>This is a request, not a confirmed booking.</b> Our team will set up your table and reply to confirm.</p>'


def menu_links(t):
    """Any link to the old menu site -> the matching page here."""
    def one(m):
        href = m.group(1)
        key = next((k for k in MENU_PATH if href.endswith('#' + k) or ('/' + k) in href), None)
        return 'href="%s"' % MENU_PATH.get(key, '/dining/')
    t2, n = re.subn(r'href="(https?://menus\.negrilfooteprints\.com[^"]*)"', one, t)
    if n: note(f'    links to the old menu site: {n}')
    return t2


def spa_descriptions():
    """name -> one-line description, from the Spa page (the reference)."""
    t = (PUB / 'spa' / 'index.html').read_text(encoding='utf-8')
    m = re.search(r'<section class="band dark" id="spa-menu".*?</div></section>', t, flags=re.S)
    out = {}
    if m:
        for li in re.finditer(r'<li class="treat"><span class="name">(.*?)</span>.*?<span class="desc">(.*?)</span></li>', m.group(0), flags=re.S):
            d = re.sub(r'\s*<button\b.*?</button>', '', li.group(2), flags=re.S).strip()
            if d: out[li.group(1)] = d
    return out


def sheets(t, rel, DESC):
    t = rep(t, '<a class="reel-ig" target="_blank" rel="noopener" href="/">', f'<a class="reel-ig" target="_blank" rel="noopener" href="{IG}">', 'Open on Instagram -> the hotel profile')
    t = menu_links(t)
    # room windows, Compare rooms, Check dates
    t = rep(t, '>Request these dates</button>', '>Request this room</button>', 'room windows: Request this room')
    t = rep(t, 'use <b>Request these dates</b> on the room', 'use <b>Request this room</b> on the room', 'Check dates: Request this room')
    t = rep(t, 'Two Deluxe Junior Suites with a king bed, and one Deluxe Hotel Suite, the only room at FootePrints with a bathtub. It also has a large private balcony.</p>',
            DELUXE_NEW, 'Deluxe window: text without "private"')
    t = rep(t, 'Large private balcony in the Deluxe Hotel Suite</span>', 'Large balcony in the Deluxe Hotel Suite</span>', 'Deluxe window: amenities')
    t = rep(t, 'the US$1 per night Jamaica accommodation tax', TAX_NEW, 'room windows: US$1 per room per night')
    t = rep(t, 'hospitality tax', 'accommodation tax', 'accommodation tax')
    # "No payment now" under the request button of the three request-only room windows
    n = 0
    for did in ('rd-deluxe', 'rd-pool-walkout', 'rd-oceanfront'):
        se = dialog(t, did)
        if not se: note(f'    !! NOT FOUND: window {did}'); continue
        d = t[se[0]:se[1]]
        if 'fsw-note' in d: continue
        d2, k = re.subn(r'(<div class="btns one"><button\b[^>]*data-room-req="[^"]*"[^>]*>Request this room</button></div>)(?=</div></dialog>$)', lambda m: m.group(1) + NOTE, d)
        if not k: note(f'    !! NOT FOUND: request button in {did}'); continue
        t = t[:se[0]] + d2 + t[se[1]:]; n += 1
    if n: note(f'    room windows: "No payment now" note: {n}')
    # spa: request, not booking
    t = rep(t, '<h2 id="spa-sh-h">Book a treatment</h2>', '<h2 id="spa-sh-h">Request a treatment</h2>', 'spa request window: title')
    t = rep(t, 'data-umami-event="spa-menu-book">Book a treatment</button>', 'data-umami-event="spa-menu-book">Request a treatment</button>', 'spa menu window: button')
    # phones in the full format (thank-you panels, the menu drawer)
    t = rep(t, 'WhatsApp us on +1 855 822-3591</a>', 'WhatsApp us on +1 (855) 822-3591</a>', 'phone in the thank-you panels')
    t = rep(t, 'data-umami-event="menu-whatsapp">WhatsApp +1 855 822-3591</a>', 'data-umami-event="menu-whatsapp">WhatsApp +1 (855) 822-3591</a>', 'menu drawer: WhatsApp number')
    t = rep(t, 'data-umami-event="menu-call">Call +1 718 785-0558</a>', 'data-umami-event="menu-call">Call +1 (718) 785-0558</a>', 'menu drawer: phone number')
    # the deposit is said in the group table request on every page (the Dining page has it from fix_dining.py)
    se = dialog(t, 'grp-sheet')
    if se and 'grp-deposit-->' not in t[se[0]:se[1]]:
        d = t[se[0]:se[1]]
        if GRP_ANCHOR in d:
            t = t[:se[0]] + d.replace(GRP_ANCHOR, GRP_ANCHOR + DEPOSIT, 1) + t[se[1]:]; note('    group table window: deposit line')
        else: note('    !! NOT FOUND: group table window intro')
    # spa menu window: the one-line descriptions of the Spa page
    se = dialog(t, 'spamenu-sheet')
    if se and DESC:
        d = t[se[0]:se[1]]; n = 0; miss = []

        def one(m):
            nonlocal n
            name = m.group(1)
            if name not in DESC: miss.append(name); return m.group(0)
            new = f'<li class="treat"><span class="name">{name}</span>{m.group(2)}<span class="desc">{DESC[name]}</span></li>'
            if new != m.group(0): n += 1
            return new
        d2 = re.sub(r'<li class="treat"><span class="name">(.*?)</span>(<span class="opts">.*?</span></span>)(?:<span class="desc">.*?</span>)?</li>', one, d, flags=re.S)
        d2 = d2.replace('<span><em>60 min</em> $250</span></span><span class="desc">For two,', '<span><em>60 min, for two</em> $250</span></span><span class="desc">For two,')
        if d2 != d:
            t = t[:se[0]] + d2 + t[se[1]:]; note(f'    spa menu window: descriptions: {n}')
        if miss: note('    !! spa menu window: no description for ' + ', '.join(miss))
    elif not se: note('    !! NOT FOUND: window spamenu-sheet')
    # Tripadvisor, as the brand writes it
    t2, n = text_nodes(t, lambda x: x.replace('TripAdvisor', 'Tripadvisor'))
    if n: note(f'    Tripadvisor spelling: {n}'); t = t2
    return t


# ---------------------------------------------------------------- 3. titles of hidden windows are not <h2>
CSS_ID = 'fix_sitewide-css'
CSS = '''
/* fix_sitewide.py (16 Dec 2026): titles of the pop-up windows are not <h2> any more; they look the same */
dialog [data-fsw-h]{display:block; margin:0; font-family:var(--display); font-weight:400; font-size:24px; letter-spacing:-.01em; text-wrap:balance}
dialog .menu-group [data-fsw-h]{padding-bottom:8px; border-bottom:1px solid var(--ink)}
dialog .bird-id [data-fsw-h]{font-size:22px; line-height:1.1}
#ss-sheet [data-fsw-h]{font-family:"Souvenir SS",Georgia,serif; font-weight:700; font-size:28px; color:#381608}
.sheet .fsw-note{margin:10px 0 0; text-align:center}
'''
JS_ID = 'fix_sitewide-js'
JS = '''(function(){
  /* fix_sitewide.py: "Thank you, <first name>!" in the thank-you panels (their title is no longer an h2) */
  var names = {};
  document.addEventListener('submit', function(e){ var f = e.target; if (f && f.name && f.name.value !== undefined && f.id) names[f.id] = String(f.name.value).trim().split(/\\s+/)[0]; }, true);
  Array.prototype.forEach.call(document.querySelectorAll('dialog .sheet-done'), function(p){
    var f = p.parentNode.querySelector('form'); if (!f || !window.MutationObserver) return;
    new MutationObserver(function(){ if (p.hidden) return; var n = names[f.id], h = p.querySelector('[data-fsw-h]'); if (n && h) h.textContent = 'Thank you, ' + n + '!'; })
      .observe(p, {attributes: true, attributeFilter: ['hidden']});
  });
})();'''


def headings(t):
    n = 0

    def in_dialog(m):
        nonlocal n
        d = m.group(0)

        def one(h):
            nonlocal n
            n += 1
            level = '3' if d[:h.start()].endswith('<section class="menu-group">') else '2'
            return f'<div{h.group(1)} role="heading" aria-level="{level}" data-fsw-h>{h.group(2)}</div>'
        return re.sub(r'<h2((?:\s[^>]*)?)>(.*?)</h2>', one, d, flags=re.S)
    t = DIALOG.sub(in_dialog, t)
    if n: note(f'    window titles h2 -> div role="heading": {n}')
    left = sum(len(re.findall(r'<h2\b', m.group(0))) for m in DIALOG.finditer(t))
    if left: note(f'    !! h2 still inside windows: {left}')
    return t


def block(t, tag, bid, body, before):
    """Put <tag id="bid">body</tag> right before the anchor (</head>, </body>). The other scripts take their own block
    out and put it back last on every run, so this one does the same: the order of the blocks is then the order of the chain."""
    new = f'<{tag} id="{bid}">{body}</{tag}>\n'
    m = re.search(r'<%s id="%s">.*?</%s>\n?' % (tag, re.escape(bid), tag), t, flags=re.S)
    if m:
        if m.group(0) != new: note(f'    {bid}: updated')
        t = t[:m.start()] + t[m.end():]
    else: note(f'    {bid}: added')
    i = t.rfind(before)
    if i < 0: note(f'    !! NOT FOUND: {before} for {bid}'); return t
    return t[:i] + new + t[i:]


# ---------------------------------------------------------------- run
def main():
    bird()
    site0()
    DESC = spa_descriptions()
    if len(DESC) < 20: note(f'!! Spa page: only {len(DESC)} treatment descriptions found')
    pages = sorted(PUB.glob('**/index.html'))
    for p in pages:
        rel = p.parent.relative_to(PUB).as_posix()
        rel = 'home' if rel == '.' else rel
        old = p.read_text(encoding='utf-8')
        k = len(log); note(rel)
        t = sheets(old, rel, DESC)
        t = headings(t)
        t = block(t, 'style', CSS_ID, CSS, '</head>')
        t = block(t, 'script', JS_ID, JS, '</body>')
        for w in ('Request these dates', 'hospitality tax', 'TripAdvisor', 'menus.negrilfooteprints', '+1 855 822-3591', '+1 718 785-0558', 'Book a treatment</'):
            if w in re.sub(r'<script\b.*?</script>', '', t, flags=re.S): note(f'    !! still on the page: {w}')
        if t != old: p.write_text(t, encoding='utf-8')
        if len(log) == k + 1: log.pop()   # nothing to report for this page
    print('fix_sitewide:', f'{len(pages)} pages')
    for x in log: print(x)


if __name__ == '__main__':
    main()
