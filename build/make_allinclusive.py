"""All-Inclusive Plan page (15 Dec 2026, Karina): one page with everything about the plan, for ManyChat, captions and the site.
Facts only from the passport, section 9, and Studio facts/allinclusive (23 Nov 2026). The hotel is not an all-inclusive resort: say so.
Built from the privacy page, so it shares the header, navigation, dialogs and footer. Run after make404.py, before launch_links.py.
"""
import pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SM = 'https://direct-book.com/properties/footeprintshotelnegril?locale=en&currency=USD&utm_source=website&utm_medium=site&utm_campaign=allinclusive'
WA = 'https://wa.me/18558223591?text=' + 'Hello!%20I%E2%80%99d%20like%20to%20add%20the%20All-Inclusive%20Plan%20to%20my%20stay.'
TITLE = 'All-Inclusive Plan | Negril FootePrints Hotel'
DESC = ('Negril FootePrints Hotel is a boutique hotel, not an all-inclusive resort. Add the optional All-Inclusive Plan: '
        'breakfast, lunch, dinner, drinks and your minibar, from US$165 per adult per night.')

BODY = f'''<div class="wrap sec-body dp-top legal">
<style>.legal a.btn{{text-decoration:none;display:inline-flex;width:auto;margin:6px 8px 6px 0}}</style>
<p class="lede">Negril FootePrints Hotel is a boutique hotel, <b>not an all-inclusive resort</b>. Every room rate already includes Continental breakfast. If you’d rather not think about the bill at all, add the <b>All-Inclusive Plan</b> to your stay.</p>
<p><a class="btn btn-main" href="{SM}" target="_blank" rel="noopener" data-umami-event="ai-book">Book your room</a> <a class="btn btn-line" href="{WA}" target="_blank" rel="noopener" data-umami-event="ai-whatsapp">Ask us on WhatsApp</a></p>

<h2>What’s included</h2>
<ul>
<li><b>Breakfast, lunch and dinner</b></li>
<li><b>Drinks:</b> water, soft drinks, juices, coffee and tea, beer, wine by the glass, cocktails and all spirits by the glass</li>
<li><b>Your minibar</b>, restocked once a day</li>
</ul>

<h2>Not included</h2>
<p>Anything not listed above, for example bottles of alcohol, treatments at Audrey’s Spa, airport transfers, excursions and experiences marked as extra.</p>

<h2>Price</h2>
<ul>
<li><b>Adults (13 and over):</b> US$165 per person, per night</li>
<li><b>Children 4 to 12:</b> US$100 per child, per night</li>
<li><b>Children 3 and under:</b> free when sharing the room with two adults on the plan</li>
</ul>
<p>These are final prices: no tax or service charge is added.</p>

<h2>How it works</h2>
<ul>
<li>The plan is for your <b>whole stay</b> and for <b>everyone staying in your room</b>.</li>
<li>It starts at check-in at <b>3 PM</b> on your arrival day, with lunch, dinner and the next morning’s breakfast, and ends at check-out at <b>12 PM</b>.</li>
<li>A late check-out extends your room, not the plan, so lunch on your departure day is charged separately.</li>
<li>Sign your check as usual at Blushy’s Bar &amp; Grill and Gatsby’s Restaurant: the plan takes care of the rest.</li>
</ul>

<h2>How to add it</h2>
<p>Book your room online, then tell us you’d like the plan, or ask us before you book. Our team adds it to your reservation and explains everything when you arrive.</p>
<p><a class="btn btn-main" href="{SM}" target="_blank" rel="noopener" data-umami-event="ai-book-2">Book your room</a> <a class="btn btn-line" href="/stay/" data-umami-event="ai-rooms">See the rooms</a></p>
</div>
'''

def main():
    s = (PUB / 'privacy-policy' / 'index.html').read_text(encoding='utf-8')
    a = s.index('<section class="view dp" id="view-privacy"')
    b = s.index('<div class="wrap sec-body dp-top legal">', a)
    c = s.index('<footer>', b)
    hero_old = s[s.index('<header class="sec-hero">', a):s.index('</header>', a) + 9]
    hero = ('<header class="sec-hero"><picture><source media="(min-width:720px)" srcset="/img/dining-hero-hd.webp">'
            '<img src="/img/dining-hero.webp" alt="Dinner at Negril FootePrints Hotel" decoding="async"></picture>'
            '<div class="cap"><div class="wrap"><span class="eyebrow">All-Inclusive Plan</span>'
            '<h1>Everything covered, <span class="h1b">at your own pace.</span></h1></div></div></header>')
    head = s[:a].replace('id="view-privacy"', 'id="view-allinclusive"')
    view = s[a:b].replace(hero_old, hero).replace('id="view-privacy" data-title="Privacy policy"', 'id="view-allinclusive" data-title="All-Inclusive Plan"')
    t = head + view + BODY + s[c:]
    t = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', t, 1)
    t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', t, 1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="All-Inclusive Plan">', t, 1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', t, 1)
    t = t.replace('https://negrilfooteprints.com/privacy-policy/"', 'https://negrilfooteprints.com/all-inclusive/"')
    t = t.replace('<meta property="og:image" content="https://negrilfooteprints.com/img/home-hero.webp">', '<meta property="og:image" content="https://negrilfooteprints.com/img/dining-hero.webp">', 1)
    out = PUB / 'all-inclusive'; out.mkdir(exist_ok=True)
    (out / 'index.html').write_text(t, encoding='utf-8')
    # the sitemap lists it
    sm = PUB / 'sitemap.xml'; x = sm.read_text(encoding='utf-8')
    if '/all-inclusive/' not in x:
        x = x.replace('  <url><loc>https://negrilfooteprints.com/privacy-policy/</loc></url>', '  <url><loc>https://negrilfooteprints.com/all-inclusive/</loc></url>\n  <url><loc>https://negrilfooteprints.com/privacy-policy/</loc></url>')
        sm.write_text(x, encoding='utf-8')
    print('all-inclusive/index.html', len(t))

if __name__ == '__main__':
    main()
