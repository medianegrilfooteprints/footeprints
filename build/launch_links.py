"""Launch links (15 December 2026): the built site in public/ stops sending guests to WordPress, Eat App and Ticket Tailor.
- rooms: SiteMinder (direct-book.com), the hotel's only room booking from now on (Ramoy, 14 December 2026)
- Gatsby's tables and Day Pass: the hotel's own booking at reserve.negrilfooteprints.com
- /api/availability (read the WordPress engine) is switched off in _worker.js: the dates form opens SiteMinder with the dates filled in
Run after any rebuild (split.py, make404.py). Safe to run twice: it only replaces old addresses.
  python3 build/launch_links.py            links only
  python3 build/launch_links.py --launch   also lets search engines in (no noindex, robots.txt allows, sitemap listed)
"""
import pathlib, re, sys

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SM = 'https://direct-book.com/properties/footeprintshotelnegril'
RES = 'https://reserve.negrilfooteprints.com'
UTM = 'utm_source=website&utm_medium=site'

def rooms(m):
    return f'{SM}?locale=en&currency=USD&{UTM}&utm_campaign=rooms&utm_content={m.group(1)}'

RULES = [
    (re.compile(r'https://negrilfooteprints\.com/accommodation/([a-z0-9-]+)/'), rooms),
    (re.compile(r'https://negrilfooteprints\.com/search-results/'), SM),
    (re.compile(r'negrilfooteprints\.com/search-results'), 'direct-book.com/properties/footeprintshotelnegril'),   # the click tracking in site-0
    (re.compile(r'https://eatapp\.co/reserve/gatsby-s-restaurant-at-negril-footeprints-hotel-fa5d27[^"\'\s<)]*'), f'{RES}/table/?{UTM}&utm_campaign=gatsbys'),
    (re.compile(r'https://www\.tickettailor\.com/events/negrilfooteprintshotel/2452834[^"\'\s<)]*'), f'{RES}/daypass/?{UTM}&utm_campaign=daypass'),
    (re.compile(r'eatapp\.co/reserve'), 'reserve.negrilfooteprints.com/table'),                  # click tracking checks
    (re.compile(r'tickettailor\.com/events/negrilfooteprintshotel'), 'reserve.negrilfooteprints.com/daypass'),
]
# the dates form: MotoPress parameters -> SiteMinder parameters
FORM_OLD = ("var u = window.FP_BOOK + '?mphb_check_in_date=' + f.checkin.value + '&mphb_check_out_date=' + f.checkout.value +\n"
            "              '&mphb_adults=' + ad + '&mphb_children=' + ch;")
FORM_NEW = ("var u = window.FP_BOOK + '?locale=en&currency=USD&checkInDate=' + f.checkin.value + '&checkOutDate=' + f.checkout.value +\n"
            "              '&items[0][adults]=' + ad + '&items[0][children]=' + ch + '&items[0][infants]=0&utm_source=website&utm_medium=site&utm_campaign=dates';")

# Text fixes from the launch check (15 Dec 2026), each one backed by the passport, Своя бронь.md or the rules
TEXT = [
    ('<span>Andre Foote, owner</span>', '<span>Dr. Andre Foote, owner</span>'),
    ('alt="Andre Foote, owner of FootePrints', 'alt="Dr. Andre Foote, owner of FootePrints'),
    ('Sunset &amp; dinner', 'Dinner at Gatsby’s'),                                  # Gatsby's has no sea view
    ('On private event days, when the hotel is fully booked, and on some holidays.', '24 December – 1 January, on Jamaican public holidays and on private event days.'),
    ('on private event days, on fully booked days and on some holidays', 'from 24 December to 1 January, on Jamaican public holidays and on private event days'),
    ('<strong>on private event days</strong>, <strong>when the hotel is fully booked</strong>, and <strong>on some holidays</strong>', '<strong>from 24 December to 1 January</strong>, <strong>on Jamaican public holidays</strong> and <strong>on private event days</strong>'),
    (' on private event days ,  when the hotel is fully booked , and  on some holidays ', ' from 24 December to 1 January ,  on Jamaican public holidays  and  on private event days '),
    ('Online booking on Eat App is for', 'Online booking is for'),
    ('send us a group request and we’ll set up your table and reply to confirm.</p>', 'send us a group request and we’ll set up your table and reply to confirm. A <strong>US$100 non-refundable deposit</strong> holds a table for 6 or more.</p>'),
    ('<li><span>Daily breakfast included</span></li>', '<li><span>Continental breakfast included</span></li>'),
    ('data-mail="negrilfooteprintshotel@gmail.com"', 'data-mail="admin@negrilfooteprints.com"'),   # only hotel addresses
    ('a real meeting room', 'a professional event space'), ('A real meeting room', 'A professional event space'),
    ('What’s in the meeting room?', 'What’s in the event space?'), ('Our meeting room has Wi-Fi too', 'Our event space has Wi-Fi too'),
    ('value="Meeting room"><span>Meeting room</span>', 'value="Event space"><span>Event space</span>'),
    # All-Inclusive Plan page (15 Dec 2026): in the page map, so #allinclusive on any page opens it
    ('"privacy": "/privacy-policy/"}, "key"', '"privacy": "/privacy-policy/", "allinclusive": "/all-inclusive/"}, "key"'),
    ('"/privacy-policy/": "privacy"}, "title"', '"/privacy-policy/": "privacy", "/all-inclusive/": "allinclusive"}, "title"'),
    ('"privacy": "Privacy Policy | Negril FootePrints Hotel"}}', '"privacy": "Privacy Policy | Negril FootePrints Hotel", "allinclusive": "All-Inclusive Plan | Negril FootePrints Hotel"}}'),
    ('<a href="/stay/#rooms" data-umami-event="bd-plan">All-Inclusive Plan</a>', '<a href="/all-inclusive/" data-umami-event="bd-plan">All-Inclusive Plan</a>'),
    # privacy page: who handles bookings now
    ('Some buttons take you to services that handle the booking for us: our online booking engine for rooms, Eat App for dinner at Gatsby’s and Ticket Tailor for the Day Pass. They collect your details under their own privacy policies. When you choose dates on this site, we look up the free rooms for those dates on our booking engine: only the dates are sent, never your details.',
     'Rooms are booked on our online booking engine, SiteMinder, which collects your details under its own privacy policy. Tables at Gatsby’s and the Day Pass are booked on our own booking page, reserve.negrilfooteprints.com: we use your details only for your booking, its confirmation and reminder emails.'),
    ('Formspark, Google, Microsoft (our email), Meta, Eat App, Ticket Tailor and our booking engine', 'Formspark, Google, Microsoft (our email), Meta, Cloudflare and SiteMinder'),
]
PAY_OLD = 'the request form shows your total before you send it.'
PAY_NEW = 'it’s all on your bill.'

def fix_text(name, t):
    for a, b in TEXT:
        t = t.replace(a, b)
    # "How do I pay?" on Dining was copied from Spa: there is no request form for a meal
    t = re.sub(r'(data-umami-event="dn-faq-10">.{0,600}?)' + re.escape(PAY_OLD), lambda m: m.group(1) + PAY_NEW, t, flags=re.S)
    t = re.sub(r'(\{"t": "dining", "s": "", "q": "How do I pay\?"[^{}]*?)' + re.escape(PAY_OLD), lambda m: m.group(1) + PAY_NEW, t)
    t = re.sub(r'(\{"t": "dining", "s": "", "q": "How do I pay\?"[^{}]*?)' + re.escape(PAY_OLD), lambda m: m.group(1) + PAY_NEW, t)
    if name.endswith('.html') and name != 'index.html':
        # inner pages carried a second canonical pointing at Home: keep only their own
        home = '<link rel="canonical" href="https://negrilfooteprints.com/">'
        if t.count('rel="canonical"') > 1 and home in t:
            t = t.replace(home + '\n', '', 1) if (home + '\n') in t else t.replace(home, '', 1)
    if name == '404.html':
        t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Page not found. Find your way to the rooms, dining, Day Pass and more at Negril FootePrints Hotel.">', t)
        t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Page not found · Negril FootePrints Hotel">', t)
        t = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Page not found. Find your way to the rooms, dining, Day Pass and more.">', t)
    return t

def main():
    changed = {}
    for p in sorted(PUB.rglob('*')):
        if p.suffix not in ('.html', '.js', '.xml', '.txt') or not p.is_file():
            continue
        s = t = p.read_text(encoding='utf-8')
        if p.name != '_worker.js':
            for rx, to in RULES:
                t = rx.sub(to, t)
            t = t.replace(FORM_OLD, FORM_NEW)
            t = fix_text(str(p.relative_to(PUB)), t)
        else:
            # availability came from the WordPress engine, which goes away: answer at once so the page never waits
            a = 'async function availability(url, env, ctx) {\n'
            if a in t and 'engine moved to SiteMinder' not in t:
                t = t.replace(a, a + "  return reply({ ok: false, why: 'engine moved to SiteMinder' }, 503, 60);   // 15 Dec 2026\n", 1)
            # WordPress booking and payment addresses -> SiteMinder
            t = t.replace("const BOOK = 'https://book.negrilfooteprints.com';", "const BOOK = 'https://direct-book.com/properties/footeprintshotelnegril';   // was book.negrilfooteprints.com (never set up)")
            t = t.replace("headers: { location: BOOK + p + url.search, 'cache-control': 'no-store' }", "headers: { location: BOOK + '?locale=en&currency=USD&utm_source=website&utm_medium=old-link', 'cache-control': 'no-store' }")
        if '--launch' in sys.argv:
            if p.suffix == '.html':
                t = t.replace('<meta name="robots" content="noindex, nofollow">\n', '').replace('<meta name="robots" content="noindex, nofollow">', '')
            if p.name == 'robots.txt':
                t = 'User-agent: *\nAllow: /\n\nSitemap: https://negrilfooteprints.com/sitemap.xml\n'
        if t != s:
            p.write_text(t, encoding='utf-8'); changed[str(p.relative_to(PUB))] = True
    print(len(changed), 'files changed'); [print(' ', k) for k in changed]

if __name__ == '__main__':
    main()
