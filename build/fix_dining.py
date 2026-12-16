#!/usr/bin/env python3
"""Dining hub (/dining/): the fixes of audit report B, 16 Dec 2026. Re-runnable: the output is the same on every run.
Run order: make_kids.py -> home_edits.py -> launch_links.py -> audit_fixes.py -> fix_dining.py -> menu_sync.py
Touches only public/dining/index.html. Menu facts follow the December 2026 menu (05 Печать/Меню/_source/build15.py)
and the hotel passport; the five menu pages themselves belong to menu_sync.py.
Usage: python3 build/fix_dining.py
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'dining' / 'index.html'
log = []
TB = 'https://reserve.negrilfooteprints.com/table/?utm_source=website&utm_medium=site&utm_campaign=gatsbys'
ARROW = ('<svg width="13" height="13" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
MAINS_FROM = 18   # the lowest price in "Mains" on the dinner menu (Jerk Fish or Chicken Wrap); checked against /dining/dinner/ below

CSS = r'''<style id="fix_dining-css">
/* Dining hub, audit report B (16 Dec 2026) */
#view-dining .fd-trust{margin:0; display:grid; gap:4px; font-size:14.5px; line-height:1.5; color:var(--ink-soft)}
#view-dining .fd-trust b{font-weight:600; color:var(--ink)}
#view-dining .fd-fest{display:grid; gap:12px; margin-top:6px; padding:18px; border-radius:var(--r-card); background:var(--sand)}
#view-dining .fd-fest[hidden]{display:none}
#view-dining .fd-fest .fd-k{display:block; font-size:11.5px; font-weight:600; letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-dining .fd-fest b{display:block; margin-top:4px; font-family:var(--display); font-weight:400; font-size:21px; line-height:1.2; color:var(--ink)}
#view-dining .fd-fest .fd-d{display:block; margin-top:6px; font-size:14.5px; line-height:1.5; color:var(--ink-soft)}
#view-dining .fd-fest .fd-d span{white-space:nowrap}
#view-dining .fd-fest .btn{background:var(--shell); white-space:nowrap}
@media (min-width:720px){ #view-dining .fd-fest{grid-template-columns:1fr auto; align-items:center; gap:20px; padding:20px 22px} #view-dining .fd-fest .btn{width:auto; padding-inline:26px} }
#view-dining .fd-order{margin:18px 0 0; font-size:15px; line-height:1.5; color:var(--ink-soft)}
#view-dining .fd-order b{color:var(--ink)}
#view-dining .fd-order a{color:var(--seafoam-ink); font-weight:600; white-space:nowrap; border-bottom:1.5px solid rgba(12,74,63,.35)}
/* menu tiles: the Kids tile shows the child, not the cropped sign */
#view-dining .mcard.mc-kids img{object-position:60% 56%}
@media (min-width:900px){ #view-dining .mcard.mc-kids img{object-position:100% 88%} }
#view-dining .mcard img[src$="g02.webp"]{object-position:50% 30%}
/* Good to know: four cards, two by two */
#view-dining #dn-good .gk dd a{color:inherit; border-bottom:1px solid rgba(255,255,255,.4)}
#view-dining #dn-good .gk dt{flex:none}
#view-dining #dn-good a.gk-act{justify-self:start; text-decoration:none}
@media (max-width:719px){ #view-dining #dn-good .gtk.four{grid-template-columns:1fr} }
/* laptop: two reviews are both in view, nothing to swipe or count */
@media (min-width:900px){ #view-dining #dn-reviews .gal-head{display:none} }
/* after the questions: the way to a table */
#view-dining .fd-join{display:grid; gap:16px}
#view-dining .fd-join h2{margin:0; font-family:var(--display); font-weight:400; font-size:clamp(26px,6vw,32px); line-height:1.15; color:var(--ink)}
#view-dining .fd-join p{margin:6px 0 0; font-size:15.5px; line-height:1.5; color:var(--ink-soft)}
#view-dining .fd-join-b{display:grid; gap:8px}
#view-dining .fd-join-b .btn{width:100%}
#view-dining .fd-join-b .fd-join-n{margin:2px 0 0; font-size:12px; font-weight:600; letter-spacing:.06em; text-transform:uppercase; color:var(--ink-soft)}
@media (min-width:900px){ #view-dining .fd-join{grid-template-columns:1fr auto; align-items:center; gap:32px}
  #view-dining .fd-join-b{grid-template-columns:auto auto} #view-dining .fd-join-b .btn{width:auto; padding-inline:28px} #view-dining .fd-join-b .fd-join-n{grid-column:1 / -1; text-align:right} }
/* the review request sits at the very end, after Contacts */
#view-dining #dn-contacts .dp-ask{margin-top:18px; background:var(--sand)}
#view-dining #dn-contacts .dp-ask .btn{background:var(--shell)}
/* phone: full local numbers, two in a row and the third below */
@media (max-width:719px){ #view-dining .cgrid.dpc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)} #view-dining .cgrid.dpc .cc:not(.wide){padding-inline:12px} #view-dining .cgrid.dpc .cc:not(.wide) b{white-space:nowrap; font-size:15px} }
@media (max-width:479px){ #view-dining .cm-row{grid-template-columns:minmax(0,1fr) minmax(0,1fr)} #view-dining .cm-row a:nth-child(3){grid-column:1 / -1} #view-dining .cm-row a{font-size:13.5px} }
</style>'''

FEST_JS = ('<script id="fix_dining-js">(function(){var f=document.getElementById("fd-fest");'
           'if(f&&Date.now()>=Date.UTC(2027,0,1,11))f.hidden=true})();</script>')   # gone from 1 Jan 2027, 6 AM Jamaica time


def sub(html, old, new, name, count=0):
    """Replace old with new; fine if it is already replaced. old must not be a part of new."""
    assert old not in new, name
    if old in html:
        n = html.count(old) if not count else min(count, html.count(old))
        log.append(f'  {name}: {n}')
        return html.replace(old, new) if not count else html.replace(old, new, count)
    if new in html:
        log.append(f'  {name}: already done')
    else:
        log.append(f'  !! NOT FOUND: {name}')
    return html


def rsub(html, pattern, repl, name, done):
    """Regex replace (first match); `done` is a string that is on the page once the fix is in."""
    new, n = re.subn(pattern, repl, html, count=1, flags=re.S)
    if n and new != html:
        log.append(f'  {name}: 1'); return new
    log.append(f'  {name}: already done' if done in html else f'  !! NOT FOUND: {name}')
    return html


def block(html, name, content, anchor, before=True):
    """Put a marked block before/after an anchor string; an earlier copy of the block is taken out first."""
    a, z = f'<!--fd:{name}-->', f'<!--/fd:{name}-->'
    html, had = re.subn(re.escape(a) + r'.*?' + re.escape(z), '', html, flags=re.S)
    i = html.find(anchor)
    if i < 0:
        log.append(f'  !! NOT FOUND: anchor of block {name}'); return html
    if not before: i += len(anchor)
    log.append(f'  block {name}: ' + ('refreshed' if had else 'added'))
    return html[:i] + a + content + z + html[i:]


def curly(html):
    """Straight apostrophes in visible text become curly (text nodes only; scripts, styles and attributes are left alone)."""
    a = html.index('<body>'); head, body = html[:a], html[a:]
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', body, flags=re.S)
    n = 0
    for k in range(0, len(parts), 2):
        def text(m):
            nonlocal n
            s = re.sub(r"(?<=[A-Za-z])'(?=(?:s|t|d|ll|re|ve)\b)", '’', m.group(1))
            n += s != m.group(1)
            return '>' + s + '<'
        parts[k] = re.sub(r'>([^<>]*\'[^<>]*)<', text, parts[k])
    log.append(f'  curly apostrophes: {n} text nodes')
    return head + ''.join(parts)


def check_menu():
    """The price in "Dinner mains from" must be the lowest price of the Mains group on the dinner page."""
    try:
        d = (ROOT / 'dining' / 'dinner' / 'index.html').read_text(encoding='utf-8')
        for g in re.finditer(r'<section class="menu-group[^>]*>(.*?)</section>', d, flags=re.S):
            h = re.search(r'<h2[^>]*>(.*?)</h2>', g.group(1))
            if h and h.group(1).strip() == 'Mains':
                low = min(float(p) for p in re.findall(r'data-p="([\d.]+)"', g.group(1)))
                log.append(f'  dinner menu check: lowest main ${low:g} ' + ('= page' if low == MAINS_FROM else f'!! page says ${MAINS_FROM}'))
                return
        log.append('  !! dinner menu check: Mains group not found')
    except Exception as e:
        log.append(f'  !! dinner menu check failed: {e}')


def page(html):
    # ---- styles and the small script
    html = re.sub(r'<style id="fix_dining-css">.*?</style>', '', html, flags=re.S)
    html = html.replace('</head>', CSS + '</head>', 1)
    html = re.sub(r'<script id="fix_dining-js">.*?</script>', '', html, flags=re.S)

    # ---- 18. title: "Negril" first, short enough for search results
    html = sub(html, '<title>Gatsby’s &amp; Blushy’s: Restaurants on Seven Mile Beach | Negril FootePrints Hotel</title>',
               '<title>Restaurants in Negril on Seven Mile Beach | Negril FootePrints Hotel</title>', '18 title')
    html = sub(html, '<meta property="og:title" content="Gatsby’s &amp; Blushy’s: Restaurants on Seven Mile Beach">',
               '<meta property="og:title" content="Restaurants in Negril on Seven Mile Beach">', '18 og:title')

    # ---- 19. curly apostrophes in everything a guest reads
    html = curly(html)

    # ---- 2, 6, 7. first screen: the hero already has the button (audit_fixes), so the second copy of it below
    #      becomes a quiet line: who can come, what dinner costs, how long a table is held
    html = rsub(html, r'<div class="cta"><a class="btn btn-main btn-xl"[^>]*data-umami-event="dining-reserve">.*?</a><p class="cta-note">Dinner reservations recommended\. Walk-ins welcome\.</p></div>',
                '', '2 second copy of the hero button', 'class="fd-trust"')
    html = block(html, 'trust',
                 f'<p class="fd-trust"><span><b>Open to hotel guests and walk-in visitors.</b> Dinner mains from ${MAINS_FROM}, plus tax and service.</span>'
                 '<span>We recommend booking dinner: your table at Gatsby’s is held for 15 minutes.</span></p>',
                 '<div class="spa-facts facts3"><div><b>Breakfast</b><span>7:30 – 11 AM</span></div><div><b>Lunch</b><span>11 AM – 6 PM</span></div><div><b>Dinner</b><span>6 – 10 PM</span></div></div>',
                 before=False)

    # ---- 13. festive dinners: dates and hours only (menus and prices are not confirmed); hides itself on 1 Jan 2027
    html = block(html, 'festive',
                 '<div class="fd-fest" id="fd-fest"><div><span class="fd-k">Festive dinners</span><b>Christmas Eve, Christmas Day and New Year’s Eve</b>'
                 '<span class="fd-d">At Gatsby’s Restaurant and Blushy’s Bar &amp; Grill. <span>24 December, 6 PM – 12 AM</span> · <span>25 December, 6 – 10 PM</span> · <span>31 December, 6 PM – 1:30 AM</span>.</span></div>'
                 f'<a class="btn btn-line" href="{TB}" target="_blank" rel="noopener" data-umami-event="dining-festive-reserve">Reserve your table</a></div>' + FEST_JS,
                 '</div><section class="band dark" id="dn-where"')

    # ---- 5, 8. Blushy's card: the sea is in front of you; one main button per section, so the three menu buttons are outline
    html = sub(html, 'The casual one, on the sand. Order from your lounger',
               'The casual one, on the sand, with the sea in front of you. Order from your lounger', '5 Blushy’s card')
    html = sub(html, '<a class="btn btn-main" href="/dining/breakfast/" data-umami-event="dining-v-breakfast">',
               '<a class="btn btn-line" href="/dining/breakfast/" data-umami-event="dining-v-breakfast">', '8 breakfast button outline')
    # ---- 4. Gatsby's card (tables outside: confirmed by Karina, 15 Dec)
    html = sub(html, 'The evening room: indoor, air-conditioned tables and seating outside. Jamaican and Caribbean cooking with a few international dishes. Resort casual.',
               'Our dinner restaurant: indoors and air-conditioned, with a few tables outside. Jamaican and Caribbean cooking with a few international dishes. Dress is resort casual.', '4 Gatsby’s card')

    # ---- 17. menu tiles: no photo twice (Lunch was the hero photo, Drinks had no drink in it)
    html = sub(html, 'data-umami-event="open-menu-lunch"><img src="/img/dn-spread.webp"', 'data-umami-event="open-menu-lunch"><img src="/img/dn-salad.webp"', '17 Lunch tile photo')
    html = sub(html, 'data-umami-event="open-menu-drinks"><img src="/img/g10.webp"', 'data-umami-event="open-menu-drinks"><img src="/img/g02.webp"', '17 Drinks tile photo')

    # ---- 9. "Build your order": one line under the menus; the steps stay in the first question below
    html = rsub(html, r'<p class="ch-sub">Build your order</p><ol class="stepper" style="--n:3">.*?</ol>',
                '<p class="fd-order"><b>At the table?</b> Open a menu, tap <b>+</b> next to what you’d like and show your order to your server. '
                'Nothing is sent to the kitchen until you order. <a href="#dn-faq" data-jump="dn-faq" data-ev="dining-order-how">How “My order” works</a></p>',
                '9 Build your order', 'class="fd-order"')

    # ---- gallery: dinner on the sand is a private candlelight dinner, not the everyday table
    html = sub(html, 'alt="Dinner on the sand at sunset" loading="lazy" decoding="async"><figcaption>Dinner on the sand at sunset</figcaption>',
               'alt="A private candlelight dinner on the sand" loading="lazy" decoding="async"><figcaption>A private candlelight dinner on the sand</figcaption>', 'gallery caption')

    # ---- 20, 16. reviews
    html = sub(html, '<h2 class="label" id="dn-reviews-h">What diners say</h2>', '<h2 class="label" id="dn-reviews-h">What guests say</h2>', '20 What guests say')
    html = sub(html, '<blockquote>“…the food at Gatsby’s was the best we had in Negril. Saltfish cakes were a nice starter.”</blockquote>',
               '<blockquote>“The food at Gatsby’s was the best we had in Negril.”</blockquote>', '16 review: the phrase from the passport')
    # ---- 10. the review request moves to the very end of the page (after Contacts)
    ask = re.search(r'<div class="dp-ask"><div class="ask-t"><b>Dined with us\?</b>.*?</a></div>', html, flags=re.S)
    if ask:
        a, z = '<!--fd:ask-->', '<!--/fd:ask-->'
        if a not in html:
            html = html[:ask.start()] + html[ask.end():]
            end = '</div></div></section><footer>'
            i = html.find(end)
            if i < 0: log.append('  !! NOT FOUND: 10 end of Contacts')
            else:
                html = html[:i + len('</div>')] + a + ask.group(0) + z + html[i + len('</div>'):]
                log.append('  10 review request moved under Contacts: 1')
        else: log.append('  10 review request: already done')
    else: log.append('  !! NOT FOUND: 10 review request')

    # ---- 12, 20, 23. Good to know: payment as in the passport, Jamaican dollars, tips, the largest table, and a "Getting here" card
    html = sub(html, '<h2 class="label" id="dn-good-h">Good to know</h2><div class="gtk">', '<h2 class="label" id="dn-good-h">Good to know</h2><div class="gtk four">', '12 four cards')
    html = sub(html, '<div><dt>Payment</dt><dd>Cards only, cashless</dd></div><div><dt>Tax</dt><dd>10% government tax</dd></div><div><dt>Service</dt><dd>15% service charge</dd></div></dl>',
               '<div><dt>Payment</dt><dd>Cashless: cards, Apple Pay, Google Pay</dd></div><div><dt>Jamaican dollars</dt><dd>By card, at J$160 = US$1</dd></div>'
               '<div><dt>Tax</dt><dd>10% government tax</dd></div><div><dt>Service</dt><dd>15% service charge</dd></div><div><dt>Tips</dt><dd>At your discretion</dd></div></dl>', '12/20 Paying')
    html = sub(html, '<div><dt>Dress at Gatsby’s</dt><dd>Resort casual</dd></div><div><dt>Children</dt>',
               '<div><dt>Dress at Gatsby’s</dt><dd>Resort casual</dd></div><div><dt>Largest table</dt><dd>10 guests</dd></div><div><dt>Children</dt>', '14 largest table')
    html = block(html, 'here',
                 '<div class="gk"><h3>Getting here</h3><dl><div><dt>Parking</dt><dd>Free car park on site</dd></div>'
                 '<div><dt>Where</dt><dd>Norman Manley Blvd, Seven Mile Beach</dd></div>'
                 '<div><dt>Saturday bonfire</dt><dd>On the beach at 7 PM, free for everyone</dd></div></dl>'
                 '<a class="gk-act" href="https://maps.google.com/?cid=14330021778143336711" target="_blank" rel="noopener" data-umami-event="dining-good-map">Open in Google Maps</a></div>',
                 '</div></div></section><section class="band" id="dn-faq"')

    # ---- 14. the thirteen answers, checked against the passport and the December menu
    html = sub(html, 'and drinks can go with any of them. You see the total', 'and drinks and kids’ dishes can go with any of them. You see the total', '14 My order: kids’ dishes')
    html = sub(html, 'at Gatsby’s, especially on holidays and special days.</p><div class="qa-links"><a class="act" data-umami-event="dn-faq-link-2-0"',
               'at Gatsby’s, especially on holidays and special days. Tables are booked from 6 to 9 PM and <strong>held for 15 minutes</strong>.</p><div class="qa-links"><a class="act" data-umami-event="dn-faq-link-2-0"', '14 reservation: held 15 minutes')
    html = sub(html, '2-for-1 on selected cocktails and martinis, Red Stripe and Blushy’s Special.</p>',
               '<strong>two for one on the ten drinks marked on the menu</strong>: Footesie, Blushy’s Special, Smile Jamaica, Purple Rain, Rum Punch, Daiquiri, Bartender’s Special, Espresso Martini, Shirley Temple and Red Stripe.</p>', '14 happy hour: the ten drinks')
    html = sub(html, 'href="https://menus.negrilfooteprints.com/?from=links#drinks"', 'href="/dining/drinks/"', '14 old menu site link')
    html = sub(html, 'and dishes are marked <strong>V (vegan)</strong> and <strong>G (gluten-free)</strong> on every menu.',
               'and dishes are labelled <strong>Vegan</strong>, <strong>Vegetarian</strong> or <strong>Gluten-free</strong> on the breakfast, lunch and dinner menus.', '14 dietary labels')
    html = sub(html, '<p>By <strong>card</strong>, at the hotel. FootePrints is a <strong>cashless</strong> property. Prices are in US dollars, <strong>plus 10% government tax and 15% service charge</strong>: it’s all on your bill.</p>',
               '<p>By <strong>card, Apple Pay or Google Pay</strong>: Negril FootePrints Hotel is <strong>cashless</strong>. Hotel guests can also charge a meal to their room.</p>'
               '<p>Prices are in US dollars, <strong>plus 10% government tax and 15% service charge</strong>: it’s all on your bill. You can pay by card in Jamaican dollars, at J$160 = US$1.</p>', '14 How do I pay')
    html = sub(html, '<p>Tipping is <strong>never expected</strong>. A 15% service charge is already on your bill.</p><p>If you enjoyed your meal and the service, you’re <strong>always welcome to leave a little extra</strong> for the team. They’ll be very grateful.</p>',
               '<p>A <strong>15% service charge</strong> is already on your bill. A tip for your server is <strong>at your discretion</strong>.</p>', '14 tipping: at your discretion')
    # ---- 15. All-Inclusive Plan: what is covered (passport, section 9)
    html = block(html, 'faq-ai',
                 '<details class="qa" data-umami-event="dn-faq-ai"><summary><span>I’m on the All-Inclusive Plan. What is covered?</span><span class="pm" aria-hidden="true"></span></summary><div class="ans">'
                 '<p><strong>Breakfast, lunch and dinner</strong>, water, soft drinks, juices, coffee and tea, beer, wine by the glass, cocktails and spirits by the glass. Bottles are extra.</p>'
                 '<p>The plan is an optional add-on to your room: Negril FootePrints Hotel is <strong>not an all-inclusive resort</strong>.</p>'
                 f'<div class="qa-links"><a class="act" href="/all-inclusive/" data-umami-event="dn-faq-link-ai">The All-Inclusive Plan {ARROW}</a></div></div></details>',
                 '</div><div class="bird-door">')

    # ---- 11. after the questions: the way to a table
    html = block(html, 'join',
                 '<section class="band sand" id="dn-join" aria-labelledby="dn-join-h"><div class="wrap block dp-w"><div class="fd-join"><div>'
                 '<h2 id="dn-join-h">Join us for dinner</h2><p>Gatsby’s Restaurant, every evening from 6 to 10 PM. Last seating at 9 PM.</p></div>'
                 f'<div class="fd-join-b"><a class="btn btn-main" href="{TB}" target="_blank" rel="noopener" data-umami-event="dining-join-reserve">Reserve a table</a>'
                 '<button type="button" class="btn btn-line" data-grp-open data-umami-event="dining-join-group">Request a group table</button>'
                 '<p class="fd-join-n">Up to 5 guests online · 6 or more: US$100 non-refundable deposit</p></div></div></div></section>',
                 '<section class="band dark" id="dn-more"')

    # ---- 21, 3. Make more of it
    html = sub(html, '<a href="/celebrations/" data-umami-event="dining-to-private-dinner">', '<a href="/celebrations/#ev-dinner" data-umami-event="dining-to-private-dinner">', '21 private dinner link')
    html = sub(html, ' per night for two, breakfast included</span>', ' per night for two, continental breakfast included</span>', '3 continental breakfast')

    # ---- «Общее» 12. phone numbers in the brand format (Contacts and the group request)
    html = sub(html, '<b>+1 855 822-3591</b>', '<b>+1 (855) 822-3591</b>', 'phone WhatsApp')
    html = sub(html, '<b>+1 718 785-0558</b>', '<b>+1 (718) 785-0558</b>', 'phone US')
    for old, new in (('601-0028', '+1 (876) 601-0028'), ('940-6707', '+1 (876) 940-6707'), ('940-6487', '+1 (876) 940-6487')):
        html = sub(html, f'<span class="cm-p">+1 </span>876 {old}</a>', f'{new}</a>', f'phone {new}')
    html = sub(html, 'WhatsApp us on +1 855 822-3591</a>', 'WhatsApp us on +1 (855) 822-3591</a>', 'phone in the group request', count=0)

    # ---- group request window: the deposit is said before the guest sends it (passport: "always mentioned")
    html = block(html, 'grp-deposit',
                 '<p class="fine tight">A <b>US$100 non-refundable deposit</b> holds a table for 6 or more. Our largest table seats 10.</p>',
                 '<b>This is a request, not a confirmed booking.</b> Our team will set up your table and reply to confirm.</p>', before=False)
    return html


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('dining')
    check_menu()
    new = page(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8'); log.append('  written')
    else:
        log.append('  no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
