"""Kids menu page /dining/kids/ (15 Dec 2026, Karina): "Little Explorers", the F&B manager's kids menu, as real HTML like the other menus.
Not confirmed yet, so said nowhere: which restaurant serves it, the hours, or whether it runs all year. Neutral wording only.
Built from the lunch page (same header, tabs, order buttons, contacts, footer); the lunch view is swapped for the kids view.
Also: a "Kids" tab on every menu, a Kids card on Dining (and its children's menu question), the page map on every page,
sitemap.xml, _worker.js PAGES, and "My order" lets kids dishes join any meal.
Safe to run twice: everything is found by a marker and rewritten whole. Run before home_edits.py and launch_links.py:
  python3 build/make_kids.py && python3 build/home_edits.py && python3 build/launch_links.py
Home FAQ and Doctor Bird answers about the kids menu live in home_edits.py (it rewrites those blocks on every run).
"""
import html, pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
MENUS = ['breakfast', 'lunch', 'dinner', 'drinks']
IMG = '/img/g01.webp'   # a family with their little girl at the front desk (from the hotel's own gallery)
TITLE = 'Kids Menu · Little Explorers | Negril FootePrints Hotel'
DESC = ('Little Explorers, the kids menu at Negril FootePrints Hotel on Seven Mile Beach: chicken tenders, a mini cheeseburger, '
        'mac &amp; cheese, sweet treats and kids drinks for little guests 12 and under.')
ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- the menu (exact, from the F&B manager's menu)
MAINS = [('Crispy Chicken Tenders', '16', 'Golden fried chicken tenders, with honey mustard or ketchup'),
         ('Mini FootePrints Cheeseburger', '17', 'Grilled beef burger with Cheddar cheese'),
         ('Creamy Mac & Cheese', '15', 'Classic macaroni in a creamy Cheddar cheese sauce')]
SIDES = 'Every main comes with one side: French Fries · Mashed Potato · Rice &amp; Peas · Steamed Vegetables'
HEALTHY = [('Little Garden Plate', '15', 'Grilled chicken strips, fresh tropical fruits, cucumber, carrots and a yogurt dip')]
SWEET = [('Ice Cream Sundae', '8', 'Vanilla or chocolate, with chocolate sauce and sprinkles'),
         ('Warm Chocolate Brownie', '8', 'Served warm, with vanilla ice cream'),
         ('Fresh Tropical Fruit Bowl', '8', 'A selection of seasonal Jamaican fruits')]
DRINKS = [('Apple Juice', '4'), ('Orange Juice', '4'), ('Pineapple Juice', '4'), ('Fruit Punch', '4'), ('Milk', '4'),
          ('Chocolate Milk', '5'), ('Soft Drink', '4')]
FINE = 'Prices in US dollars, plus 10% government tax and 15% service charge. Allergies or dietary needs? Please tell your server.'

def e(t): return html.escape(t, quote=True)

def qty(name, p, k):
    n = e(name + ' (kids)')   # the order list and the server see it's from the kids menu
    return (f'<span class="qty" data-add="{n}" data-p="{p}" data-m="Kids" data-k="{k}">'
            f'<button type="button" class="q-btn q-plus" data-d="1" aria-label="Add {n}">+</button></span>')

def cards(items):
    return '<ul class="mts">' + ''.join(
        f'<li class="mt"><span class="mt-x"><span class="d-name">{e(n)}</span><span class="d-desc">{e(d)}</span>'
        f'<span class="mt-b"><b class="d-price">${p}</b>{qty(n, p, "food")}</span></span></li>' for n, p, d in items) + '</ul>'

def rows(items):
    return '<ul class="dishes">' + ''.join(
        f'<li class="dish"><span class="d-txt"><span class="d-name">{e(n)}</span><span class="d-meta"><b class="d-price">${p}</b></span></span>'
        f'{qty(n, p, "drink")}</li>' for n, p in items) + '</ul>'

GROUPS = [('Mains', f'<p class="menu-sub">{SIDES}</p>' + cards(MAINS)),
          ('Healthy choice', cards(HEALTHY)),
          ('Sweet treats', cards(SWEET)),
          ('Kids drinks', rows(DRINKS))]
BODY = (''.join(f'<section class="menu-group" id="menu-kids-{i}"><h2>{h}</h2>{b}</section>' for i, (h, b) in enumerate(GROUPS))
        + '<section class="menu-group incl" id="menu-kids-bonus"><h2>A little bonus</h2>'
          '<p class="menu-sub">Ask your server for our complimentary colouring sheet and crayons.</p></section>'
        + f'<p class="fine">{FINE}</p>')
HEAD = ('<header class="mhead"><h1>Little Explorers</h1><p class="mh-where">Kids menu</p>'
        '<p class="mh-when">For our little guests 12 and under</p><p class="mh-intro">Ask for it when you dine with us.</p>'
        '<p class="mh-hint">Tap <b>+</b> to add a dish to your order, then show it to your server. Kids dishes go on the same order as yours.</p></header>')
CHIPS = ('<nav class="chips" aria-label="Menu sections"><div class="scroller">'
         + ''.join(f'<a class="chip" href="#menu-kids-{i}" data-jump="menu-kids-{i}">{h}</a>' for i, (h, _) in enumerate(GROUPS))
         + '</div></nav>')

def mseg(cur):
    names = {'breakfast': 'Breakfast', 'lunch': 'Lunch', 'dinner': 'Dinner', 'drinks': 'Drinks', 'kids': 'Kids'}
    return '<nav class="mseg" aria-label="Menus">' + ''.join(
        f'<a class="mseg-a is-on" href="/dining/{k}/" aria-current="page">{n}</a>' if k == cur else f'<a class="mseg-a" href="/dining/{k}/">{n}</a>'
        for k, n in names.items()) + '</nav>'

# five menus now: the switcher and the Dining cards make room for Kids (phones: tabs sized to their words)
CSS = '''<style id="kids-menu-css">
/* Kids menu (15 Dec 2026): five menus in the switcher and on Dining */
.mseg{grid-template-columns:repeat(5,1fr)}
@media (max-width:479px){ .mseg{grid-template-columns:auto auto auto auto auto} .mseg-a{padding:0 7px; font-size:13.5px} }
.mcards .mcard.mc-kids{grid-column:1 / -1; min-height:150px}
.mcard.mc-kids img{object-position:50% 50%}
@media (min-width:900px){ .mcards{grid-template-columns:repeat(5,1fr)} .mcards .mcard.mc-kids{grid-column:auto; min-height:170px}
  .mcards .mc-x .m{min-height:2.9em} }   /* five across: every title sits on the same line, whether its note takes one line or two */
.menu-group.incl#menu-kids-bonus .menu-sub{margin-top:6px; font-size:15px; color:var(--ink)}
</style>
'''

log = []
def note(m): log.append(m)

def put_css(t):
    if 'id="kids-menu-css"' in t:
        return re.sub(r'<style id="kids-menu-css">.*?</style>\n', lambda m: CSS, t, count=1, flags=re.S)
    return t.replace('</head>', CSS + '</head>', 1)

# ---------------------------------------------------------------- every menu page: a Kids tab in each switcher
def tabs(t):
    def fix(m):
        nav = m.group(0)
        if '/dining/kids/' in nav: return nav
        return nav.replace('</nav>', '<a class="mseg-a" href="/dining/kids/">Kids</a></nav>')
    return re.sub(r'<nav class="mseg" aria-label="Menus">.*?</nav>', fix, t)

def menu_pages():
    for k in MENUS:
        p = PUB / 'dining' / k / 'index.html'; s = p.read_text(encoding='utf-8')
        t = put_css(tabs(s))
        if t != s: p.write_text(t, encoding='utf-8'); note(f'  dining/{k}: Kids tab and styles')

# ---------------------------------------------------------------- the kids page, from the lunch page
def kids_page():
    s = (PUB / 'dining' / 'lunch' / 'index.html').read_text(encoding='utf-8')
    a = s.index('<section class="view has-bar menu-view" id="view-menu-lunch"')
    b = s.find('<section class="view ', a + 10)
    if b < 0: b = s.index('</section><', s.index('menu-lunch-order-bar', a)) + len('</section>')
    v = s[a:b]
    v = v.replace('id="view-menu-lunch" data-title="Lunch"', 'id="view-menu-kids" data-title="Kids"', 1)
    v = re.sub(r'<nav class="mseg" aria-label="Menus">.*?</nav>', lambda m: mseg('kids'), v, count=1)
    v = re.sub(r'<header class="mhead">.*?</header>', lambda m: HEAD, v, count=1, flags=re.S)
    v = re.sub(r'<nav class="chips" aria-label="Menu sections">.*?</nav>', lambda m: CHIPS, v, count=1, flags=re.S)
    i = v.index('<div class="wrap sec-body menu-body">') + len('<div class="wrap sec-body menu-body">')
    j = v.index('<section class="block" id="contacts-menu-lunch"')
    v = v[:i] + BODY + v[j:]
    v = v.replace('contacts-menu-lunch', 'contacts-menu-kids').replace('c-h-menu-lunch', 'c-h-menu-kids').replace('menu-lunch-order-bar', 'menu-kids-order-bar')
    left = re.findall(r'.{40}[Ll]unch.{20}', v.replace(mseg('kids'), ''))
    if left: raise SystemExit('kids view still mentions lunch: ' + repr(left[:3]))
    t = s[:a] + v + s[b:]
    t = re.sub(r'<title>[^<]*</title>', f'<title>{e(TITLE)}</title>', t, count=1)
    t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Kids Menu · Little Explorers">', t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', t, count=1)
    t = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="https://negrilfooteprints.com{IMG}">', t, count=1)
    t = t.replace('https://negrilfooteprints.com/dining/lunch/"', 'https://negrilfooteprints.com/dining/kids/"')
    t = put_css(t)
    out = PUB / 'dining' / 'kids'; out.mkdir(exist_ok=True); f = out / 'index.html'
    if not f.exists() or f.read_text(encoding='utf-8') != t:
        f.write_text(t, encoding='utf-8'); note('  dining/kids/index.html written')

# ---------------------------------------------------------------- Dining: a Kids card and the children's menu answer
CARD = (f'<a class="mcard mc-kids" href="/dining/kids/" data-umami-event="open-menu-kids"><img src="{IMG}" alt="" loading="lazy" decoding="async">'
        '<span class="mc-x"><span class="t">Kids</span><span class="m">Little Explorers · <span style="white-space:nowrap">12 and under</span></span></span>'
        f'<span class="mc-go" aria-hidden="true">{ARROW}</span></a>')
FAQ_ANS = ('<div class="ans"><p>Children are very welcome. Little ones 12 and under have their own <strong>Little Explorers kids menu</strong>, '
           'and <strong>high chairs</strong> are available.</p><div class="qa-links"><a class="act" href="/dining/kids/" data-umami-event="dn-faq-link-4-0">'
           f'Kids menu {ARROW}</a></div></div>')

def hub():
    p = PUB / 'dining' / 'index.html'; s = t = p.read_text(encoding='utf-8')
    t = re.sub(r'<a class="mcard mc-kids".*?</a>', '', t, count=1, flags=re.S)
    i = t.find('<a class="mcard" href="/dining/drinks/"')
    if i < 0: note('  !! dining: drinks card not found')
    else:
        j = t.index('</a>', i) + 4
        t = t[:j] + CARD + t[j:]
    q = t.find('<summary><span>Do you have a children’s menu?</span>')
    if q < 0: note('  !! dining: children’s menu question not found')
    else:
        a = t.index('<div class="ans">', q); b = t.index('</details>', a)
        t = t[:a] + FAQ_ANS + t[b:]
    t = put_css(t)
    if t != s: p.write_text(t, encoding='utf-8'); note('  dining: Kids card, children’s menu answer')

# ---------------------------------------------------------------- page map (every page), sitemap, worker
MAP = [('"menu-drinks": "/dining/drinks/", ', '"menu-drinks": "/dining/drinks/", "menu-kids": "/dining/kids/", '),
       ('"/dining/drinks/": "menu-drinks", ', '"/dining/drinks/": "menu-drinks", "/dining/kids/": "menu-kids", '),
       ('"menu-drinks": "Drinks Menu & Happy Hour | Negril FootePrints Hotel", ',
        '"menu-drinks": "Drinks Menu & Happy Hour | Negril FootePrints Hotel", "menu-kids": "' + TITLE + '", ')]

def page_map():
    n = 0
    for p in sorted(PUB.rglob('*.html')):
        s = t = p.read_text(encoding='utf-8')
        if 'window.FP=' not in t: continue
        for a, b in MAP:
            if b not in t:
                if a not in t: note(f'  !! page map: {a[:30]} not found in {p.relative_to(PUB)}')
                t = t.replace(a, b, 1)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    if n: note(f'  page map: /dining/kids/ added on {n} pages')

def sitemap_worker():
    sm = PUB / 'sitemap.xml'; x = sm.read_text(encoding='utf-8')
    if '/dining/kids/' not in x:
        x = x.replace('  <url><loc>https://negrilfooteprints.com/dining/drinks/</loc></url>\n',
                      '  <url><loc>https://negrilfooteprints.com/dining/drinks/</loc></url>\n  <url><loc>https://negrilfooteprints.com/dining/kids/</loc></url>\n', 1)
        sm.write_text(x, encoding='utf-8'); note('  sitemap: /dining/kids/')
    w = PUB / '_worker.js'; x = w.read_text(encoding='utf-8')
    if "'/dining/kids'" not in x:
        x2 = x.replace("'/dining/drinks']", "'/dining/drinks', '/dining/kids']", 1)
        if x2 != x: w.write_text(x2, encoding='utf-8'); note('  _worker.js: /dining/kids in PAGES')
        else: note('  !! _worker.js: PAGES end not found')

# ---------------------------------------------------------------- site-0.js: Doctor Bird knows the page; kids dishes join any meal
JS = [("'menu-drinks': 'dining',\n", "'menu-drinks': 'dining', 'menu-kids': 'dining',\n"),
      ("if (m !== 'Drinks') order = order.filter(function(o){ return o.k === 'drink' || o.m === m; });",
       "if (m !== 'Drinks') order = order.filter(function(o){ return o.k === 'drink' || o.m === 'Kids' || o.m === m; });"),
      ("function meal(){ var f = order.filter(function(o){ return o.k === 'food'; })[0]; return f ? f.m : (order.length ? 'Drinks' : ''); }",
       "function meal(){ var fs = order.filter(function(o){ return o.k === 'food'; }), f = fs.filter(function(o){ return o.m !== 'Kids'; })[0] || fs[0]; "
       "return f ? f.m : (order.length ? 'Drinks' : ''); }   // kids dishes join any meal, like drinks (15 Dec 2026)"),
      ("if (it.k === 'food' && m && m !== 'Drinks' && m !== it.m) {",
       "if (it.k === 'food' && it.m !== 'Kids' && m && m !== 'Drinks' && m !== 'Kids' && m !== it.m) {"),
      ("' dishes will be removed; drinks stay.';",
       "' dishes will be removed; ' + (order.some(function(o){ return o.m === 'Kids'; }) ? 'drinks and kids dishes stay.' : 'drinks stay.');"),
      ("order = order.filter(function(o){ return o.k === 'drink'; }); var it = pending;",
       "order = order.filter(function(o){ return o.k === 'drink' || o.m === 'Kids'; }); var it = pending;")]

def site_js():
    p = PUB / 'assets' / 'site-0.d5387779.js'; s = t = p.read_text(encoding='utf-8')
    for a, b in JS:
        if b in t: continue
        if a not in t: note(f'  !! site-0.js: not found: {a[:60]}'); continue
        t = t.replace(a, b, 1)
    if t != s: p.write_text(t, encoding='utf-8'); note('  site-0.js: menu-kids for Doctor Bird; kids dishes join any order')

def main():
    menu_pages(); kids_page(); hub(); page_map(); sitemap_worker(); site_js()
    print('make_kids:', 'nothing to change' if not log else 'changes'); [print(x) for x in log]

if __name__ == '__main__':
    main()
