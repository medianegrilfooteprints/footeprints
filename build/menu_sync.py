"""Menu pages in line with the hotel's verified menu, December 2026 (15 Dec 2026, Karina).
Source of truth for dishes, descriptions and prices: 05 Печать/Меню/_source/build15.py (confirmed by the kitchen).
The Kids menu is not in build15.py: its dishes and prices are left exactly as make_kids.py wrote them.

What this script does on /dining/breakfast|lunch|dinner|drinks|kids/ (and on nothing else):
 1. Rewrites the dishes of Breakfast, Lunch, Dinner and Drinks from the data below (names, descriptions, prices,
    sections, dietary marks, 2-for-1 marks, "in season" notes). Wine: by the glass and by the bottle, each with its own "+".
 2. One menu per address: the other menus' panels are taken out, so every page has one <h1>. The tabs stay as plain links.
    "My order" lives in localStorage ('fp-order') and in the shared sheet, so it carries across the five pages as before.
 3. Section chips: the first one is on at load and the highlight follows the scroll (inline script; the shared JS is untouched).
 4. Headers: the texts Karina asked for (dinner intro and dress code, happy hour on Lunch, drinks intro).
    Dinner: "Book a table" is the Seafoam button in the bottom bar.
 5. The full contact block at the end of each menu becomes one line (front desk email) and a "Book a table" button.

Run after make_kids.py, home_edits.py and launch_links.py:
  python3 build/make_kids.py && python3 build/home_edits.py && python3 build/launch_links.py && python3 build/menu_sync.py
Safe to run twice: every block is found by its marker and written whole. It also survives the three scripts being run
again before it (make_kids.py rebuilds the kids page from the lunch page: the contact block keeps the id it looks for,
and nothing outside the lunch header and dishes says "lunch").
  python3 build/menu_sync.py --check    compares the five pages with build15.py, item by item, and prints the differences
"""
import ast, html, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / 'public'
PAGES = ['breakfast', 'lunch', 'dinner', 'drinks', 'kids']
BUILD15 = ROOT.parents[2] / '05 Печать (меню, карточки, брошюры)' / 'Меню' / '_source' / 'build15.py'
BOOK_FALLBACK = 'https://reserve.negrilfooteprints.com/table/?utm_source=website&utm_medium=site&utm_campaign=gatsbys'
MAIL = 'frontdesk@negrilfooteprints.com'
HH = '2-for-1 · 4–6 PM'
LBL = {'V': 'Vegan', 'Veg': 'Vegetarian', 'G': 'Gluten-free'}

# ---------------------------------------------------------------- the verified menu
# An item: (name, price, description, marks). Marks: 'V' vegan, 'Veg' vegetarian, 'G' gluten-free, 'HH' two for one
# at happy hour, 'SIG' our signature. Site wording: British spelling (chilli), curly apostrophes, "$" before every price.
# A name may carry a small note after "|" (New York Strip Steak|10 oz).

BREAKFAST_INCLUDED = [   # continental breakfast, complimentary with the room
    ('Jamaican Blue Mountain Coffee', ''), ('Cold Brew Coffee', ''), ('Tea', 'Our assortment'),
    ('Fresh Fruit Plate', 'Seasonal Jamaican fruit'),
    ('Cereals & Whole Grains', 'Cornflakes, Frosted Flakes, Raisin Bran or granola'),
    ('Yogurt', 'Assorted flavours'), ('Breakfast Pastries', 'With flavoured jams and butter')]

BREAKFAST = [
    ('Coffee & tea', 'rows', [
        ('Jamaican Blue Mountain Coffee', '5', '', ()),
        ('Cold Brew Coffee', '5', '', ()),
        ('Espresso', '6', '', ()),
        ('Tea', '4', 'Our assortment', ())]),
    ('Smoothies', 'cards', [
        ('Tropical Green', '10', 'Pineapple, kale, green apple, ginger', ()),   # the printed menu has no description: the site's own is kept
        ('Oat Dream', '12', 'A smooth, creamy blend of oats, peanut butter, banana, almond milk and vanilla protein, with a touch of cinnamon spice', ())]),
    ('Keeping it light', 'cards', [
        ('Fresh Fruit Plate', '9', 'Seasonal Jamaican fruit', ('V', 'G')),
        ('Cereals & Whole Grains', '7', 'Cornflakes, Frosted Flakes, Raisin Bran or granola', ()),
        ('Yogurt', '8', 'Flavoured or natural, with fresh local fruits, compote and honey', ()),
        ('Milk', '4', 'Low-fat, whole, almond or soya', ())]),
    ('Belly full', 'cards', [
        ('Caribbean Oatmeal Porridge', '7', 'Coconut milk, cinnamon, brown sugar and raisins', ('V',)),
        ('Pancakes', '10', 'Lemongrass- or cinnamon-infused maple syrup, whipped cream and tropical fruit compote', ()),
        ('Eggs Your Way', '10', 'Scrambled, poached or fried', ('G',)),
        ('Full House Omelette', '14', 'Fresh eggs, ham, onions, bell peppers, mushrooms and tomatoes', ('G',)),
        ('Cheese Omelette', '12', 'Fresh eggs and Cheddar cheese', ()),
        ('Jamaican Breakfast', '15', 'A different Jamaican dish each day. Ask your server what’s cooking today.', ())]),   # Karina, 15 Dec 2026
    ('Sides · $5 each', 'rows', [
        ('Bacon', '5', '', ()), ('Ham', '5', '', ()), ('Sausage', '5', '', ()), ('Fried Dumplings', '5', '', ()),
        ('Fried Breadfruit', '5', 'In season', ()), ('Steamed Callaloo', '5', '', ('V',)), ('Toast', '5', '', ())]),
]

LUNCH = [
    ('Starters', 'cards', [
        ('FootePrints Mixed Green Salad', '12', 'Mixed lettuce, tomato and cucumber, with a soursop vinaigrette', ('V', 'G')),
        ('Crispy Fried Calamari', '18', 'With a spicy-sweet chilli dip', ()),
        ('FootePrints Corn', '10', 'Herb-crusted, served with a tangy mango aioli', ()),
        ('Jamaican Beef Patty', '4.50', 'Golden pastry filled with spicy beef', ())]),
    ('Negril favourites', 'cards', [
        ('Great Dane Hot Dog', '15', 'Beef sausage, mayonnaise, relish, mustard and caramelised red onions<br>Add melted parmesan $2 · chilli $2', ()),
        ('Blushy’s Wings', '16', 'Fried or BBQ, served with our signature BBQ sauce', ()),
        ('Freshly Made Gourmet Pizza', '16', 'Vegetable or mozzarella cheese<br>Pepperoni or ham +$3 · Hawaiian or jerk chicken +$2', ('Veg',)),
        ('Deep-Fried Fish & Chips', '18', 'Crispy fried fillet with a spicy tartar sauce', ()),
        ('Jerk Wrap', '18', 'Fish, chicken or vegetable, with lettuce, tomato, cucumber, grilled pineapple and mango aioli', ('Veg',)),
        ('Grilled Skewers', '28', 'Beef, shrimp or chicken, with bell peppers and a ginger soy glaze', ()),
        ('Jerk Shrimp Tacos', '18', 'Soft-shell tacos with guacamole, sour cream, tomato salsa and shredded parmesan', ()),
        ('Lobster Roll', '20', 'In season. Caribbean lobster, celery, herbs, lime and creamy mayo on a toasted bun', ()),
        ('FootePrints Signature Burger', '22', 'Seasoned beef patty with our house herbs and spices, and caramelised white onions<br>Add cheese $1 · bacon $5 · onion rings $2', ()),
        ('Blushy’s Fried Chicken', '26', 'Jamaican fried chicken with a hint of allspice, fried to a golden crunch', ()),
        ('Jerk Chicken', '26', 'Authentic jerk-marinated chicken with a natural jerk jus', ('G',)),
        ('Jamaican Jerk Pork', '28', 'Slow-grilled with local herbs, served with a natural jerk jus', ('G',)),
        ('Curry Goat', '34', 'Local goat simmered in aromatic curry, served with white rice', ())]),
    ('Sides', 'rows', [
        ('French Fries', '6', '', ()), ('Side Salad', '6', '', ()), ('Hard Dough Bread', '2', '', ())]),
]

DINNER = [
    ('Starters', 'cards', [
        ('Chef’s Soup of the Day', '9', 'Freshly made each day with seasonal ingredients and the chef’s own touch', ()),
        ('Watermelon & Feta Salad', '18', 'Sweet watermelon, creamy feta and crisp greens, with a ginger-balsamic drizzle', ('Veg', 'G')),
        ('Organic Mixed Green Salad', '15', 'Garden greens, roasted tomato, papaya and almonds in our signature guava vinaigrette', ('V', 'G')),
        ('Vegetarian Spring Rolls', '15', 'Golden, crispy vegetable rolls with a sweet and tangy chilli dipping sauce', ('Veg',)),
        ('Saltfish Fritters', '12', 'A Jamaican favourite with seasoned saltfish, tropical fruit salsa and smoky paprika aioli', ()),
        ('Panko Shrimp', '15', 'Juicy shrimp in a crunchy golden coating, with piña colada and Scotch bonnet sauce', ()),
        ('Crispy Fried Calamari', '18', 'Tender calamari, lightly fried, with a zesty sweet chilli-lime dip', ())]),
    ('Mains', 'cards', [
        ('Gatsby’s Jerk Chicken or Jerk Pork', '28', 'Authentic Jamaican jerk with traditional island spices, slow-grilled for a smoky finish', ('G',)),
        ('Pan-Seared Fish Fillet', '30', 'Golden-seared fillet with lemon and garlic, and a silky citrus-herb beurre blanc', ('G',)),
        ('Cajun Grilled Salmon', '35', 'Grilled salmon with bold Cajun spices, finished with orange butter', ('G',)),
        ('Westmoreland Curry Goat', '34', 'Local goat slow-simmered in rich Jamaican curry and island spices', ('G',)),
        ('Grilled Smoked Pork Chops', '30', 'Smoked pork chops with a mango BBQ glaze and fresh apple-corn salsa', ('G',)),
        ('Traditional Jamaican Oxtail', '32', 'Slow-braised until tender in a rich gravy, with broad beans and spinners', ('G',)),
        ('Grilled or Curried Lobster', '45', 'In season. Caribbean lobster, grilled or curried, with citrus-rum or garlic butter', ('G',)),
        ('New York Strip Steak|10 oz', '45', 'A premium cut, seared and juicy, with red wine-peppercorn demi-glace or garlic butter', ()),
        ('Ribeye Steak|12 oz', '52', 'Richly marbled and tender, with red wine-peppercorn demi-glace or garlic butter', ()),
        ('Uncle Phil’s Ribs', '32', 'Tender, succulent ribs in a sweet honey glaze', ()),
        ('Jerk Fish or Chicken Wrap', '18', 'Grilled jerk fish or chicken, sweet pineapple, crisp vegetables and mango aioli', ()),
        ('FootePrints Signature Burger', '22', 'Seasoned beef with our house herbs and spices<br>Add cheese $1 · bacon $3 · onion rings $2', ()),
        ('Jerked Penne or Spaghetti', '21', 'Pasta in a jerk-seasoned tomato or cream sauce, with vegetables, or add chicken $8 or shrimp $10', ('Veg',))]),
    ('Vegetarian', 'cards', [
        ('Curried Vegetables', '24', 'Vegetables and chickpeas in aromatic Caribbean curry, with blackened tofu, cucumber raita, and lemongrass rice or a spinach tortilla', ('Veg',)),
        ('Sweet Chilli Crispy Tofu', '23', 'Golden, crunchy tofu bites in a sweet chilli glaze, with a gentle kick of spice', ('V',)),
        ('Vegetarian Taco Bowl', '22', 'Coconut black beans, jasmine rice and roasted vegetables, with a creamy avocado-lime dip', ('V', 'G')),
        ('Rasta Pasta', '21', 'Caribbean-style pasta with fresh vegetables, in a rich tomato or creamy sauce', ('Veg',))]),
    ('Sides · $7 each', 'rows', [
        ('Jasmine Rice', '7', '', ('G',)), ('Rice & Peas', '7', '', ('G',)), ('Festivals', '7', '', ()), ('Bammy', '7', '', ('G',)),
        ('Mashed Potato', '7', '', ('G',)), ('French Fries', '7', '', ('G',)), ('Sautéed Vegetables', '7', '', ('G',))]),
]

WINES = [   # (section, [(name, origin, bottle, glass or '')])
    ('Champagne', [('Moët & Chandon Brut', 'France', '148', '')]),
    ('Sparkling', [('Torresella Prosecco', 'Italy', '60', '13'), ('Cavicchioli Prosecco', 'Italy', '48', '10')]),
    ('White', [('Santa Margherita Pinot Grigio', 'Italy', '60', ''), ('Torresella Pinot Grigio', 'Italy', '50', '11'),
               ('Matua Sauvignon Blanc', 'New Zealand', '60', '13'), ('Dr. Loosen Riesling', 'Germany', '48', ''),
               ('Ruffino Moscato d’Asti', 'Italy', '50', '11')]),
    ('Rosé', [('Château d’Esclans Whispering Angel', 'Provence', '61', '13')]),
    ('Red', [('Robert Mondavi Napa Cabernet Sauvignon', 'California', '134', ''), ('Meiomi Pinot Noir', 'California', '62', '16'),
             ('Catena Malbec', 'Argentina', '60', '13'), ('The Prisoner Red Blend', 'Zinfandel blend, California', '141', ''),
             ('Conundrum Red Blend', 'California', '60', '13')]),
]

DRINKS = [
    ('House cocktails', 'cards', [
        ('Footesie', '13', 'Blue curaçao, Wray & Nephew, Kingston 62, orange juice, simple syrup', ('HH', 'SIG')),
        ('Blushy’s Special', '10', 'Shaken or blended. Rum, pineapple juice, blue curaçao, Sprite', ('HH',)),
        ('Smile Jamaica', '10', 'Banana, pineapple juice, rum, strawberry syrup', ('HH',)),
        ('FootePrints Delight', '11', 'Shaken. Rum, blue curaçao, pineapple juice, cream of coconut', ()),
        ('Negril Nice', '14', 'Blended. Strawberry daiquiri and piña colada, a splash of blue curaçao', ()),
        ('Electric Lemonade', '10', 'Vodka, blue curaçao, lime juice, Ting', ()),
        ('JJ', '14', 'White, dark and overproof rum, lime juice, pineapple juice, grenadine', ()),
        ('Westmorelite', '12', 'Blended. Banana, milk, coffee liqueur, rum, ground cinnamon', ()),
        ('Yes I', '12', 'Appleton Reserve, brown sugar, Angostura bitters', ()),
        ('Negrilita', '13', 'Blended. Vodka, coffee liqueur, rum cream, heavy cream', ()),
        ('Purple Rain', '12', 'Vodka, blue curaçao, fresh lime juice, grenadine, lemonade or soda water', ('HH',)),
        ('Cool Breeze', '12', 'Orange curaçao, lime juice, amaretto, white and dark rum', ()),
        ('Burnt Savannah', '12', 'Rum cream, Tia Maria, milk, strawberry syrup, banana', ()),
        ('7 Mile', '12', 'Blended. Rum, strawberries, lime juice, simple syrup, cream of coconut, pineapple juice', ()),
        ('Savlamar', '10', 'Vodka, peach schnapps, orange juice, cranberry juice', ()),
        ('Vodski G', '10', 'Vodka, peach schnapps, cranberry juice, lime wedge', ())]),
    ('Classics', 'cards', [   # the printed menu lists the classics without descriptions: the site's own are kept (see SITE_ONLY_DESC)
        ('Negroni', '12', 'Sweet vermouth, gin, Campari, orange', ()),
        ('Piña Colada', '10', 'Rum, coconut cream, pineapple juice', ()),
        ('Tequila Sunset', '12', 'Tequila, orange juice, fruit syrup', ()),
        ('Rum Punch', '10', '', ('HH',)),
        ('Daiquiri', '10', 'Strawberry or mango', ('HH',)),
        ('Sea Breeze', '9', 'Vodka, cranberry and grapefruit juice', ()),
        ('Bartender’s Special', '8', '', ('HH',))]),
    ('Martinis', 'cards', [
        ('Espresso Martini', '12', 'Espresso, coffee liqueur, vodka, simple syrup', ('HH',)),
        ('Cosmopolitan', '11', 'Vodka, triple sec, cranberry juice, a splash of lime', ()),
        ('Dirty Martini', '12', 'Gin or vodka, dry vermouth, olive brine', ())]),
    ('Mocktails', 'cards', [
        ('Mango Mule', '8', 'Mango purée, lime juice, ginger beer, simple syrup', ()),
        ('Virgin Cosmopolitan', '10', 'Cranberry juice, lime juice, sparkling water', ()),
        ('Virgin Daiquiri', '8', 'Strawberry or mango', ()),
        ('Cranberry Ginger Sparkler', '6', 'Cranberry juice, ginger beer', ()),
        ('Shirley Temple', '5', 'Sprite or ginger ale, grenadine', ('HH',))]),
    ('Wine', 'wine', WINES),
    ('Beer', 'rows', [
        ('Red Stripe', '6', '', ('HH',)), ('Red Stripe Light', '6', '', ()), ('Heineken', '6', '', ()), ('Guinness', '6', '', ()),
        ('High Noon', '6', '', ()), ('Club House', '7', '', ()), ('Corona', '7', '', ())]),
    ('Spirits', 'rows', [
        ('Wray & Nephew', '5', '', ()), ('Kingston 62 Gold', '5', '', ()), ('Coco Mania Coconut Rum', '5', '', ()),
        ('Sangster’s Rum Cream', '5', '', ()), ('Appleton Signature', '7', '', ()), ('Appleton Reserve', '8', '', ()),
        ('Tia Maria', '7', '', ()), ('Fireball', '9', '', ()), ('Skyy Vodka', '6', '', ()), ('Tito’s', '8', '', ()),
        ('Absolut Vodka', '9', '', ()), ('Grey Goose', '15', '', ()), ('Beefeater Gin', '10', '', ()), ('Tanqueray Gin', '12', '', ()),
        ('Martini Dry', '7', '', ()), ('Montezuma Tequila', '6', '', ()), ('Patrón Silver', '20', '', ()), ('Beehive', '7', '', ()),
        ('Johnnie Walker Black', '10', '', ()), ('Dewar’s', '12', '', ()), ('Jack Daniel’s', '15', '', ()),
        ('Hennessy VS', '15', '', ()), ('Rémy Martin VSOP', '17', '', ()),
        ('Bredda flask', '17', 'Appleton Signature', ()), ('Pardy flask', '15', 'Absolut Vodka', ())]),
    ('Soft drinks', 'rows', [
        ('Blended Fruit Punch', '10', '', ()), ('Fruit Punch', '5', '', ()), ('Coconut Water', '5', '', ()), ('Cranberry Juice', '5', '', ()),
        ('Orange Juice', '4', '', ()), ('Pineapple Juice', '4', '', ()), ('Still Water', '7', '', ()), ('Sparkling Water', '6', '', ()),
        ('Pepsi', '3', '', ()), ('Coke', '3', '', ()), ('Ginger Beer', '3', '', ()), ('Tonic Water', '3', '', ()),
        ('Soda Water', '3', '', ()), ('Club Soda', '3', '', ())]),
]
SUBS = {('drinks', 'House cocktails'): 'Drinks marked 2-for-1 are two for one at happy hour at Blushy’s Bar &amp; Grill, every day from 4 to 6 PM.',
        ('drinks', 'Wine'): 'By the glass and by the bottle.',
        ('drinks', 'Spirits'): 'Prices per shot, unless it says flask.'}

MENUS = {'breakfast': ('Breakfast', 'food', BREAKFAST), 'lunch': ('Lunch', 'food', LUNCH),
         'dinner': ('Dinner', 'food', DINNER), 'drinks': ('Drinks', 'drink', DRINKS)}

HINT = '<p class="mh-hint">Tap <b>+</b> to add a dish to your order, then show it to your server. One order per meal.</p>'
HEADS = {
    'breakfast': ('<header class="mhead"><h1>Breakfast</h1><p class="mh-where">Blushy’s Bar &amp; Grill</p><p class="mh-when">Daily, 7:30 – 11 AM</p>'
                  '<p class="mh-intro">Staying with us? The continental breakfast is included with your room. Everything else is à la carte and open to everyone.</p>'
                  + HINT + '</header>'),
    'lunch': ('<header class="mhead"><h1>Lunch</h1><p class="mh-where">Blushy’s Bar &amp; Grill</p><p class="mh-when">Daily, 11 AM – 6 PM · served to your lounger</p>'
              '<p class="mh-intro">Happy hour 4 – 6 PM: 2-for-1 on selected drinks. <a href="/dining/drinks/" data-umami-event="menu-happy-hour-drinks">See the drinks menu</a></p>'
              + HINT + '</header>'),
    'dinner': ('<header class="mhead"><h1>Dinner</h1><p class="mh-where">Gatsby’s Restaurant</p><p class="mh-when">Daily, 6 – 10 PM · last guests seated at 9 PM</p>'
               '<p class="mh-intro">Jamaican and Caribbean cooking with a few international dishes, indoors in the cool, with a few tables outside. '
               'Dress is resort casual: no swimwear, cover-ups or bare feet.</p>' + HINT + '</header>'),
    'drinks': ('<header class="mhead"><h1>Drinks</h1><p class="mh-where">The bar menu</p><p class="mh-when">Happy hour daily at Blushy’s, 4 – 6 PM · 2-for-1 on selected drinks</p>'
               '<p class="mh-intro">One drinks menu for Blushy’s Bar &amp; Grill and Gatsby’s Restaurant.</p>'
               '<p class="mh-hint">Tap <b>+</b> to add a drink to your order.</p></header>'),
}
FINE = '<p class="fine">Prices are subject to 10% government tax and 15% service charge. Please tell your server about any allergies.</p>'

# ---------------------------------------------------------------- markup (the site's own cards, rows and data attributes)
def e(t): return html.escape(t, quote=True)

def desc_html(d):
    return '<br>'.join(e(x) for x in d.split('<br>'))

def split_name(n):
    a, _, b = n.partition('|')
    return a, b

def qty(add, p, meal, kind):
    n = e(add)
    return (f'<span class="qty" data-add="{n}" data-p="{p}" data-m="{meal}" data-k="{kind}">'
            f'<button type="button" class="q-btn q-plus" data-d="1" aria-label="Add {n}">+</button></span>')

def labels(marks):
    out = [f'<span class="lb {m[0].lower()}">{LBL[m]}</span>' for m in marks if m in LBL]
    if 'SIG' in marks: out.append('<span class="lb">Our signature</span>')
    if 'HH' in marks: out.append(f'<span class="lb h">{HH}</span>')
    return ''.join(out)

def name_html(n):
    a, b = split_name(n)
    return e(a) + (f' <span class="ms-oz">{e(b)}</span>' if b else '')

def order_name(n):
    a, b = split_name(n)
    return a + (' ' + b if b else '')

def cards(items, meal, kind):
    out = []
    for n, p, d, marks in items:
        lb = labels(marks)
        out.append('<li class="mt"><span class="mt-x">' + f'<span class="d-name">{name_html(n)}</span>'
                   + (f'<span class="d-desc">{desc_html(d)}</span>' if d else '')
                   + (f'<span class="d-lbls">{lb}</span>' if lb else '')
                   + f'<span class="mt-b"><b class="d-price">${p}</b>{qty(order_name(n), p, meal, kind)}</span></span></li>')
    return '<ul class="mts">' + ''.join(out) + '</ul>'

def rows(items, meal, kind):
    out = []
    for n, p, d, marks in items:
        out.append('<li class="dish"><span class="d-txt">' + f'<span class="d-name">{name_html(n)}</span>'
                   + (f'<span class="d-desc">{desc_html(d)}</span>' if d else '')
                   + f'<span class="d-meta"><b class="d-price">${p}</b>{labels(marks)}</span></span>'
                   + qty(order_name(n), p, meal, kind) + '</li>')
    return '<ul class="dishes">' + ''.join(out) + '</ul>'

def wine(sections, meal, kind):
    """Each wine is one card: a line for the glass (where it is poured by the glass) and a line for the bottle, each with its own +."""
    out = []
    for sec, ws in sections:
        lis = []
        for n, origin, bottle, glass in ws:
            line = lambda cls, word, p: (f'<span class="mt-b{cls}"><b class="d-price"><span class="wv">{word}</span> ${p}</b>'
                                         f'{qty(f"{n} ({word.lower()})", p, meal, kind)}</span>')
            lis.append(f'<li class="mt"><span class="mt-x"><span class="d-name">{e(n)}</span><span class="d-desc">{e(origin)}</span>'
                       + (line('', 'Glass', glass) + line(' mt-b2', 'Bottle', bottle) if glass else line('', 'Bottle', bottle))
                       + '</span></li>')
        out.append(f'<h3 class="ms-h3">{e(sec)}</h3><ul class="mts">' + ''.join(lis) + '</ul>')
    return ''.join(out)

def body(page):
    meal, kind, groups = MENUS[page]
    out, chips, i = [], [], 0
    if page == 'breakfast':
        lis = ''.join(f'<li><b>{e(n)}</b>' + (f'<span>{e(d)}</span>' if d else '') + '</li>' for n, d in BREAKFAST_INCLUDED)
        out.append('<section class="menu-group incl" id="menu-breakfast-0"><h2>Included with your room</h2>'
                   '<p class="menu-sub">Continental breakfast, complimentary for hotel guests</p>' + f'<ul class="incl-l">{lis}</ul></section>')
        chips.append(('menu-breakfast-0', 'Included with your room')); i = 1
    for title, shape, items in groups:
        gid = f'menu-{page}-{i}'; i += 1
        sub = SUBS.get((page, title))
        inner = {'cards': cards, 'rows': rows, 'wine': wine}[shape](items, meal, kind)
        out.append(f'<section class="menu-group" id="{gid}"><h2>{e(title)}</h2>' + (f'<p class="menu-sub">{sub}</p>' if sub else '') + inner + '</section>')
        chips.append((gid, title))
    nav = ('<nav class="chips" aria-label="Menu sections"><div class="scroller">'
           + ''.join(f'<a class="chip{" is-on" if k == 0 else ""}" href="#{g}" data-jump="{g}">{e(t)}</a>' for k, (g, t) in enumerate(chips))
           + '</div></nav>')
    return nav, ''.join(out) + FINE

def contact(page, book):
    main = ' btn-main' if page == 'dinner' else ' btn-line'
    return (f'<section class="block" id="contacts-menu-{page}" data-menu-sync="contact">'
            f'<p class="ms-q">Questions about dining? <a href="mailto:{MAIL}" data-umami-event="menu-contact-email">{MAIL}</a></p>'
            f'<a class="btn{main} ms-book" href="{book}" target="_blank" rel="noopener" data-umami-event="menu-contact-book">Book a table</a></section>')

CSS = '''<style id="menu-sync-css">
/* menu pages (menu_sync.py, 15 Dec 2026) */
.mt .mt-x{padding-top:13px}
.mhead .mh-intro a{color:var(--ink); font-weight:600; text-decoration:underline; text-underline-offset:2px; white-space:nowrap}
.d-name .ms-oz{font-weight:500; font-size:.87em; color:var(--ink-soft); white-space:nowrap}
.menu-view .ms-h3{margin:18px 0 0; font-family:var(--body); font-size:12px; font-weight:600; letter-spacing:.14em; text-transform:uppercase; color:var(--seafoam-ink)}
.menu-view .ms-h3 + .mts{margin-top:8px}
.menu-view .menu-sub + .ms-h3{margin-top:14px}
.mt .mt-b.mt-b2{margin-top:0; padding-top:6px}
.mt .d-price .wv{font-weight:500; color:var(--ink-soft); margin-right:2px}
.dish .d-meta .lb{white-space:nowrap}
/* the end of a menu: one line and one button instead of the full contact block */
.menu-view .block[data-menu-sync="contact"]{display:grid; gap:12px; justify-items:start; padding-top:20px; border-top:1px solid var(--line)}
.menu-view .ms-q{margin:0; font-size:15px; line-height:1.5; color:var(--ink-soft)}
.menu-view .ms-q a{color:var(--ink); font-weight:600; text-decoration:underline; text-underline-offset:2px; overflow-wrap:anywhere}
.menu-view .ms-book{min-height:48px; padding:10px 28px; text-decoration:none}
/* Dinner: "Book a table" is the main (Seafoam) button of the bottom bar; "My order" steps back */
#view-menu-dinner .bar.ord-bar .a2{background:var(--seafoam)!important; color:var(--seafoam-ink)!important; white-space:nowrap; padding:0 14px}
#view-menu-dinner .bar.ord-bar .a1{background:var(--ocean-deep); color:#fff}
#view-menu-dinner .bar.ord-bar .a1 .ord-n{background:var(--seafoam); color:var(--seafoam-ink)}
</style>
'''

JS = '''<script id="menu-sync-js">
(function(){  // menu pages (menu_sync.py): the first section chip is on at load, then the highlight follows the scroll
  var v = document.querySelector('.menu-view:not([hidden])') || document.querySelector('.menu-view'); if (!v) return;
  var nav = v.querySelector('.chips'), old = nav && nav.querySelector('.scroller'); if (!old) return;
  var sc = old.cloneNode(true); nav.replaceChild(sc, old);   // the shared script keeps its hold on the old chips only
  var chips = Array.prototype.slice.call(sc.querySelectorAll('.chip'));
  var groups = chips.map(function(c){ return document.getElementById(c.getAttribute('data-jump')); });
  var cur = -1, manual = -1, restY = null, timer = 0;
  function set(i, quiet){
    if (i === cur) return; cur = i;
    chips.forEach(function(c, k){ c.classList.toggle('is-on', k === i); if (k === i) c.setAttribute('aria-current', 'true'); else c.removeAttribute('aria-current'); });
    if (!quiet && chips[i]) sc.scrollTo({left: chips[i].offsetLeft - 18, behavior: 'smooth'});
  }
  function pick(){
    var line = nav.getBoundingClientRect().bottom + 64, k = 0, i;   // a section is 'on' once its heading is just under the chips
    for (i = 0; i < groups.length; i++) { if (groups[i] && groups[i].getBoundingClientRect().top <= line) k = i; }
    return k;
  }
  function onScroll(){
    if (manual >= 0) {   // a chip was tapped: it stays on until the guest scrolls again (wheel, touch, keys, or away from where the page came to rest)
      clearTimeout(timer); timer = setTimeout(function(){ restY = window.scrollY; }, 160);
      if (restY === null || Math.abs(window.scrollY - restY) < 48) return;
      manual = -1; restY = null;
    }
    set(pick());
  }
  sc.addEventListener('click', function(e){
    var c = e.target.closest && e.target.closest('.chip'); if (!c) return;
    manual = chips.indexOf(c); restY = null; set(manual);
    clearTimeout(timer); timer = setTimeout(function(){ restY = window.scrollY; }, 900);
  });
  ['wheel', 'touchmove', 'keydown'].forEach(function(ev){ window.addEventListener(ev, function(){ manual = -1; restY = null; }, {passive: true}); });
  window.addEventListener('scroll', onScroll, {passive: true});
  window.addEventListener('resize', onScroll);
  set(pick(), true);
})();
</script>
'''

# ---------------------------------------------------------------- the pages
VIEW = '<section class="view has-bar menu-view" id="view-menu-'
SHEET = '<dialog class="sheet spa-sheet" id="ord-sheet"'
log = []

def book_href():
    t = (PUB / 'dining' / 'dinner' / 'index.html').read_text(encoding='utf-8')
    m = re.search(r'<a class="a2" href="([^"]+)"[^>]*data-umami-event="menu-dinner-reserve-bar"', t)
    return m.group(1) if m else BOOK_FALLBACK

def one_view(t, page):
    """Only this page's own menu stays in the page."""
    starts = [m.start() for m in re.finditer(re.escape(VIEW), t)]
    end = t.index(SHEET)
    own = [s for s in starts if t.startswith(VIEW + page + '"', s)]
    if len(own) != 1: raise SystemExit(f'{page}: its own menu view was not found exactly once')
    cuts = starts + [end]
    a = own[0]; b = cuts[cuts.index(a) + 1]
    v = t[a:b].rstrip()   # no line break before the order sheet: make_kids.py finds the end of a lone lunch view by "</section><"
    if not v.endswith('</section>'): raise SystemExit(f'{page}: unexpected end of the menu view')
    v = re.sub(r'^(<section class="view has-bar menu-view" id="view-menu-\w+" data-title="[^"]*") hidden>', r'\1 data-shown>', v, count=1)
    return t[:starts[0]] + v + t[end:]

def put(t, marker_rx, block, before):
    if re.search(marker_rx, t, flags=re.S):
        return re.sub(marker_rx, lambda m: block, t, count=1, flags=re.S)
    if before not in t: raise SystemExit(f'{before} not found')
    i = t.rindex(before)
    return t[:i] + block + t[i:]

def sync(page, book):
    p = PUB / 'dining' / page / 'index.html'
    s = t = p.read_text(encoding='utf-8')
    t = one_view(t, page)
    a = t.index(VIEW + page + '"'); b = t.index(SHEET)
    v = t[a:b]
    if page in MENUS:
        nav, dishes = body(page)
        v, n1 = re.subn(r'<header class="mhead">.*?</header>', lambda m: HEADS[page], v, count=1, flags=re.S)
        v, n2 = re.subn(r'<nav class="chips" aria-label="Menu sections">.*?</nav>', lambda m: nav, v, count=1, flags=re.S)
        if n1 != 1 or n2 != 1: raise SystemExit(f'{page}: header or section chips not found')
        open_ = '<div class="wrap sec-body menu-body">'
        i = v.index(open_) + len(open_); j = v.index(f'<section class="block" id="contacts-menu-{page}"')
        v = v[:i] + dishes + v[j:]
    else:   # kids: dishes and prices stay as make_kids.py wrote them; only the first chip is switched on
        def first_on(m):
            nav = m.group(0).replace('class="chip is-on"', 'class="chip"')
            return nav.replace('class="chip"', 'class="chip is-on"', 1)
        v, n2 = re.subn(r'<nav class="chips" aria-label="Menu sections">.*?</nav>', first_on, v, count=1, flags=re.S)
        if n2 != 1: raise SystemExit('kids: section chips not found')
    # the contact block: from its opening tag to its own </section> (it holds no other section)
    i = v.index(f'<section class="block" id="contacts-menu-{page}"'); j = v.index('</section>', i) + len('</section>')
    if '<section' in v[i + 10:j]: raise SystemExit(f'{page}: the contact block holds another section')
    v = v[:i] + contact(page, book) + v[j:]
    t = t[:a] + v + t[b:]
    t = put(t, r'<style id="menu-sync-css">.*?</style>\n', CSS, '</head>')
    t = put(t, r'<script id="menu-sync-js">.*?</script>\n', JS, '</body>')
    n = len(re.findall(r'<h1[\s>]', t))
    if n != 1: raise SystemExit(f'{page}: {n} <h1> on the page')
    if t != s:
        p.write_text(t, encoding='utf-8'); log.append(f'  dining/{page}/index.html')

# ---------------------------------------------------------------- --check: the pages against build15.py, item by item
SECTION = {'Appetizers': 'Starters', 'Entrées': 'Mains'}          # the site's own section words
SITE_ONLY_DESC = {'Tropical Green', 'Negroni', 'Piña Colada', 'Tequila Sunset', 'Sea Breeze'}   # no description in print: the site's is kept
ASKED_DESC = {'Jamaican Breakfast': 'A different Jamaican dish each day. Ask your server what’s cooking today.'}   # Karina, 15 Dec 2026
SPLIT = {'Tea, our assortment': ('Tea', 'Our assortment'), 'Daiquiri, strawberry or mango': ('Daiquiri', 'Strawberry or mango'),
         'Fried Breadfruit, in season': ('Fried Breadfruit', 'In season'),
         'Bredda Appleton Signature': ('Bredda flask', 'Appleton Signature'), 'Pardy Absolut Vodka': ('Pardy flask', 'Absolut Vodka')}

def plain(x):
    x = re.sub(r'<br\s*/?>', ' / ', x)
    x = re.sub(r'<span class="oz">', ' ', x)
    x = re.sub(r'<[^>]+>', '', x)
    x = html.unescape(x).replace('$', '')
    x = re.sub(r'\b([Cc])hili\b', r'\1hilli', x)
    return re.sub(r'\s+', ' ', x).strip()

def verified():
    """The data lists of build15.py, read without running it. Returns {menu: set of records}."""
    src = BUILD15.read_text(encoding='utf-8')
    want = {'appetizers', 'veg', 'entrees', 'sides', 'house', 'classics', 'martinis', 'mocktails', 'spirits', 'flasks', 'beer', 'soft',
            'coffee', 'smoothies', 'light', 'belly', 'bsides', 'lunch_apps', 'favourites', 'lsides', 'wines'}
    ns = {'hh_mark': lambda small=False: '⟦HH⟧'}
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], 'id', '') in want:
            exec(compile(ast.Module([node], []), 'build15', 'exec'), ns)
    missing = want - set(ns)
    if missing: raise SystemExit(f'build15.py: lists not found: {sorted(missing)}')
    each = lambda label: re.search(re.escape(label) + r' · (\d+) each', src).group(1)
    side7, side5 = each('On the side'), re.search(r"inline_strip\('On the side · (\d+) each', bsides", src).group(1)
    soda = re.search(r"row\('Sodas &amp; mixers, each', price\('(\d+)'", src).group(1)
    sodas = plain(re.search(r'<div class="ds"[^>]*>(Pepsi[^<]*)</div>', src).group(1)).split(', ')
    cont = re.findall(r"c_item\('([^']*)'(?:, '([^']*)')?\)", src)

    def rec(sec, name, price, desc='', tags=(), extra=''):
        hh = '⟦HH⟧' in name or '⟦HH⟧' in extra
        sig = 'our signature' in extra
        name = plain(name.replace('⟦HH⟧', '')); desc = plain(desc)
        if name in SPLIT: name, desc = SPLIT[name]
        marks = tuple(sorted(tags)) + (('HH',) if hh else ()) + (('SIG',) if sig else ())
        return (SECTION.get(sec, sec), name, price, desc, marks)

    out = {}
    out['dinner'] = ({rec('Appetizers', *x) for x in ns['appetizers']} | {rec('Vegetarian', *x) for x in ns['veg']}
                     | {rec('Entrées', *x) for x in ns['entrees']} | {rec('Sides', n, side7, '', t) for n, t in ns['sides']})
    out['breakfast'] = ({rec('Coffee & tea', n, p) for n, p in ns['coffee']} | {rec('Smoothies', *x) for x in ns['smoothies']}
                        | {rec('Keeping it light', *x) for x in ns['light']} | {rec('Belly full', *x) for x in ns['belly']}
                        | {rec('Sides', n, side5, '', t) for n, t in ns['bsides']}
                        | {('Included with your room', plain(n), '', plain(d), ()) for n, d in cont})
    out['lunch'] = ({rec('Starters', *x) for x in ns['lunch_apps']} | {rec('Negril favourites', *x) for x in ns['favourites']}
                    | {rec('Sides', n, p) for n, p in ns['lsides']})
    d = ({rec('House cocktails', n, p, ds, (), x) for n, p, ds, x in ns['house']} | {rec('Classics', n, p) for n, p in ns['classics']}
         | {rec('Martinis', n, p, ds, (), x) for n, p, ds, x in ns['martinis']} | {rec('Mocktails', n, p, ds, (), x) for n, p, ds, x in ns['mocktails']}
         | {rec('Spirits', n, p) for n, p in ns['spirits']} | {rec('Spirits', n, p) for n, p in ns['flasks']}
         | {rec('Beer', n, p) for n, p in ns['beer']} | {rec('Soft drinks', n, p) for n, p in ns['soft']}
         | {('Soft drinks', n[0].upper() + n[1:].replace(' b', ' B').replace(' w', ' W').replace(' s', ' S'), soda, '', ()) for n in sodas})
    for sec, ws in ns['wines']:
        for n, origin, bottle, glass in ws:
            d.add((f'Wine: {sec}', plain(n) + ' (bottle)', bottle, plain(origin), ()))
            if glass: d.add((f'Wine: {sec}', plain(n) + ' (glass)', glass, plain(origin), ()))
    out['drinks'] = d
    return out

def on_site(page):
    """Every dish of one page, read back from its HTML: (section, name, price, description, marks) and the data attributes."""
    t = (PUB / 'dining' / page / 'index.html').read_text(encoding='utf-8')
    t = t[t.index(VIEW):t.index(SHEET)]   # the menu only (the spa sheet further down has its own price lists)
    out, bad = set(), []
    for g in re.finditer(r'<section class="menu-group[^>]*>(.*?)</section>', t, flags=re.S):
        gb = g.group(1)
        sec = plain(re.search(r'<h2>(.*?)</h2>', gb, flags=re.S).group(1))
        sec = re.sub(r' · \d+ each$', '', sec)
        sub = sec
        for part in re.split(r'(<h3 class="ms-h3">.*?</h3>)', gb):
            if part.startswith('<h3'): sub = f'{sec}: {plain(part)}'; continue
            for li in re.findall(r'<li[^>]*>.*?</li>', part, flags=re.S):
                if '<li class' not in li:      # the "included" list
                    m = re.search(r'<b>(.*?)</b>(?:<span>(.*?)</span>)?', li, flags=re.S)
                    out.add((sec, plain(m.group(1)), '', plain(m.group(2) or ''), ())); continue
                name = plain(re.search(r'<span class="d-name">(.*?)</span>(?=<span class="(?:d-desc|d-lbls|mt-b|d-meta)|</span>)', li, flags=re.S).group(1))
                dm = re.search(r'<span class="d-desc">(.*?)</span>(?=<span class="(?:d-lbls|mt-b|d-meta)|</span>)', li, flags=re.S)
                desc = plain(dm.group(1)) if dm else ''
                lbs = re.findall(r'<span class="lb[^"]*">(.*?)</span>', li)
                marks = tuple(sorted(k for k, v in LBL.items() if v in lbs)) + (('HH',) if HH in lbs else ()) + (('SIG',) if 'Our signature' in lbs else ())
                qs = re.findall(r'<b class="d-price">(.*?)</b>.*?<span class="qty" data-add="([^"]*)" data-p="([^"]*)" data-m="([^"]*)" data-k="([^"]*)">', li, flags=re.S)
                if not qs: bad.append(f'{page}: no order button: {name}')
                for shown, add, p, m, k in qs:
                    add = html.unescape(add); price = plain(shown).split()[-1]
                    if price != p: bad.append(f'{page}: {name}: shows {shown} but adds {p}')
                    if len(qs) > 1 or sub != sec: out.add((sub, add, p, desc, marks))
                    else:
                        if add not in (name, name + ' (kids)'): bad.append(f'{page}: {name}: adds as "{add}"')
                        out.add((sec, name, p, desc, marks))
    return out, bad

def check():
    want = verified(); problems = 0
    for page in ['breakfast', 'lunch', 'dinner', 'drinks']:
        have, bad = on_site(page)
        w = set()
        for sec, n, p, d, marks in want[page]:
            if n in ASKED_DESC: d = ASKED_DESC[n]
            w.add((sec, n, p, d, marks))
        h = set()
        for sec, n, p, d, marks in have:
            if n in SITE_ONLY_DESC: d = ''
            h.add((sec, n, p, d, marks))
        only_w, only_h = sorted(w - h), sorted(h - w)
        print(f'{page}: {len(have)} items on the page, {len(want[page])} in build15.py; differences: {len(only_w) + len(only_h) + len(bad)}')
        for x in only_w: print('   build15 only:', x)
        for x in only_h: print('   site only:   ', x)
        for x in bad: print('   !!', x)
        problems += len(only_w) + len(only_h) + len(bad)
    have, bad = on_site('kids')
    print(f'kids: {len(have)} items on the page (not in build15.py, left as they are)' + ''.join('\n   !! ' + x for x in bad))
    for page in PAGES:
        t = (PUB / 'dining' / page / 'index.html').read_text(encoding='utf-8')
        n = len(re.findall(r'<h1[\s>]', t)); v = t.count(VIEW)
        print(f'{page}: h1 × {n}, menu panels × {v}'); problems += (n != 1) + (v != 1)
    print('check:', 'all clear' if not problems else f'{problems} problem(s)')
    return problems

def main():
    if '--check' in sys.argv:
        sys.exit(1 if check() else 0)
    book = book_href()
    for page in PAGES: sync(page, book)
    print('menu_sync:', 'nothing to change' if not log else 'changes'); [print(x) for x in log]

if __name__ == '__main__':
    main()
