"""Home page edits (15 December 2026, Karina's notes before launch). The built site in public/ is the source: this script edits it in place.
Safe to run twice: every block is found by a marker and rewritten whole, so a second run changes nothing (and an edited text here
replaces the old one on the next run). Run after make_allinclusive.py and make_kids.py, then launch_links.py:
  python3 build/make_kids.py && python3 build/home_edits.py && python3 build/launch_links.py

What it does
 1. Home: "Stay with us" and "Dining" become two compact cards side by side (new photos), the four tiles stay below.
 2. Home: "The people who look after you" removed (team reels).
 3. Home: "What's on" sells: Golden Hour at the Skywalk instead of the bonfire, every card has a benefit line and one booking button.
 4. New page /airport-transfer/ (built from the privacy page, like make_allinclusive.py); Getting here points to it, no WhatsApp.
 5. Home FAQ checked against the passport; breakfast and airport transfer questions added.
 6. Doctor Bird greets with the questions of the page it is on (pages map in the bird data, greet() in site-0).
 7. Home: "More on Instagram" after the gallery removed.
 8. Home contacts: phones, then emails (celebration request form instead of the events address), then the address.
 9. Kids menu (15 Dec 2026, page made by make_kids.py): Home FAQ and Doctor Bird mention it; Golden Hour says free entry.
Facts: 00 Опорные файлы/01 Паспорт отеля.md; Golden Hour from the GM's email of 14 Dec 2026.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / 'public'
PHOTOS = ROOT.parents[2] / '01 Фото' / 'Готовые' / '2026-09 Фотосессия отеля (highlights)'

UTM = 'utm_source=website&utm_medium=site'
SM = f'https://direct-book.com/properties/footeprintshotelnegril?locale=en&currency=USD&{UTM}'
TABLE = f'https://reserve.negrilfooteprints.com/table/?{UTM}&utm_campaign=gatsbys'
DAYPASS = f'https://reserve.negrilfooteprints.com/daypass/?{UTM}&utm_campaign=daypass'
MAPS = 'https://maps.google.com/?cid=14330021778143336711'
ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
TRANSFER_MAIL = ('mailto:reservations@negrilfooteprints.com?subject=Airport%20transfer&body=Hello%20FootePrints!%20I%E2%80%99d%20like%20to%20book%20an%20airport%20transfer.'
                 '%0A%0AName%3A%0ADates%20of%20my%20stay%3A%0AFlight%20number%20and%20arrival%20time%3A%0ANumber%20of%20people%3A%0AOne%20way%20or%20round%20trip%3A%0A')

log = []
def note(msg): log.append(msg)

def region(t, starts, end, new, label):
    """Replace the text from the first of `starts` found up to (not including) `end` with `new`."""
    a = -1
    for s in starts:
        a = t.find(s)
        if a >= 0: break
    if a < 0:
        note(f'  !! {label}: start not found'); return t
    b = t.find(end, a)
    if b < 0:
        note(f'  !! {label}: end not found'); return t
    if t[a:b] == new: return t
    note(f'  {label}')
    return t[:a] + new + t[b:]

def swap(t, old, new, label):
    if new and new in t: return t
    if old not in t:
        note(f'  !! {label}: not found'); return t
    note(f'  {label}')
    return t.replace(old, new)

# ---------------------------------------------------------------- images (made once from the photo shoot)
def images():
    try:
        from PIL import Image, ImageOps
    except ImportError:
        note('  (PIL not available: images not checked; run with ~/video-tools/venv/bin/python if one is missing)'); return
    jobs = [('home-stay.webp', 'rooms/Oceanfront King second floor.jpeg', (1200, 900), .42, .5),
            ('home-dining.webp', "gatsby's/IMG_2023-Edit2copy-Edit.jpeg", (1200, 900), .5, .55),
            ('on-goldenhour.webp', 'skywalk/IMG_1709-Edit-Edit.jpeg', (800, 1000), .56, .5)]
    for name, src, (tw, th), cx, cy in jobs:
        out = PUB / 'img' / name
        if out.exists(): continue
        im = ImageOps.exif_transpose(Image.open(PHOTOS / src)).convert('RGB'); W, H = im.size; r = tw / th
        cw, ch = (int(H * r), H) if W / H > r else (W, int(W / r))
        x = min(max(int(W * cx - cw / 2), 0), W - cw); y = min(max(int(H * cy - ch / 2), 0), H - ch)
        im.crop((x, y, x + cw, y + ch)).resize((tw, th), Image.LANCZOS).save(out, 'WEBP', quality=80, method=6)
        note(f'  img/{name} made from {src}')

# ---------------------------------------------------------------- home page blocks
CSS = '''<style id="home-edits-css">
/* home edits, 15 Dec 2026: Stay and Dining are ordinary tiles, wide and low, side by side on a laptop */
.tiles .tile.hm-half{grid-column:1 / -1; aspect-ratio:4/3}
.tiles .tile.hm-half .t{font-size:30px}
.tiles .tile.hm-half .m{font-size:13.5px}
@media (min-width:720px){ .tiles .tile.hm-half{grid-column:span 2; aspect-ratio:3/2} .tiles .tile.hm-half .txt{padding:22px 24px 20px; gap:5px} .tiles .tile.hm-half .t{font-size:36px} .tiles .tile.hm-half .m{font-size:14.5px} }
.tile.hm-half[href="/stay/"] img{object-position:50% 45%}
.tile.hm-half[href="/dining/"] img{object-position:50% 55%}
/* hero: drone video (15 Dec 2026). The photo stays until the video really plays; phones get a light vertical cut */
.hub-hero > video.bg-v{position:absolute; inset:0; width:100%; height:100%; object-fit:cover; opacity:0; transition:opacity .8s ease}
.hub-hero.has-v > video.bg-v{opacity:1}
/* What's on: every card says why and has one button */
.on-row.on-sell .on-card{grid-template-rows:auto 1fr auto}
.on-sell .on-txt{align-content:start}
.on-sell .on-x{display:block; margin-top:6px; font-size:12.5px; font-weight:600; color:var(--seafoam-ink)}
.on-sell .on-x .ox-a{display:block} .on-sell .on-x .ox-a + i{display:none}
.on-sell .on-btn{margin:2px 16px 16px; min-height:44px; height:auto; padding:11px 14px; font-size:15px; justify-content:center; text-align:center; text-decoration:none}
@media (max-width:719px){
  /* phones: one card per row, photo on the left, so the benefit line is read in full */
  .on-row.on-sell{display:grid!important; grid-template-columns:1fr!important; overflow:visible; gap:10px}
  .on-row.on-sell .on-card{grid-template-columns:36% 1fr; grid-template-rows:auto 1fr; min-width:0}
  .on-sell .on-card img{grid-column:1; grid-row:1 / span 2; width:100%; height:100%; aspect-ratio:auto; object-fit:cover}
  .on-sell .on-txt{grid-column:2; padding:13px 14px 4px}
  .on-row.on-sell .on-card .who{white-space:normal; overflow:visible; text-overflow:clip; font-size:13px; line-height:1.45}
  .on-sell .on-x{margin-top:4px; font-size:12px}
  .on-sell .on-btn{grid-column:2; justify-self:start; align-self:start; margin:6px 14px 14px; min-height:40px; padding:9px 14px; font-size:14px}
}
/* Contacts: phones, then emails, then the address */
#contacts .ct-g + .ct-g{margin-top:16px}
#contacts .ct-h{margin:0 0 8px; font-family:inherit; font-size:11px; font-weight:600; letter-spacing:.16em; text-transform:uppercase; color:var(--ink-soft)}
#contacts .ct-row{display:grid; grid-template-columns:1fr; gap:8px}
#contacts .ct-main{color:var(--ink); text-decoration:none}
#contacts .ct-also{font-size:12.5px; color:var(--ink-soft)}
#contacts .ct-also a{color:var(--ink-soft); font-weight:600; text-decoration:none; white-space:nowrap}
#contacts .ct-row.ct-one{grid-template-columns:1fr}
#contacts button.cc b{color:var(--seafoam-ink)}
#contacts .ct-g .cc b{overflow-wrap:normal; word-break:normal}
@media (min-width:720px){ #contacts .ct-row{grid-template-columns:repeat(3,1fr); gap:10px} }
@media (max-width:380px){ #contacts .ct-g .cc b{overflow-wrap:anywhere} }
/* phone hero (16 Dec 2026, Karina): keep every line, just smaller and tighter; smaller logo */
@media (max-width:719px){
  .hub-hero .top .logo{width:120px}
  .hub-hero .inner{padding-top:calc(22px + 120px * 0.52 + 22px); gap:10px; padding-bottom:26px}
  .hub-hero .tag{font-size:10px; letter-spacing:.2em}
  .hub-hero h1{font-size:clamp(28px,7.8vw,36px)}
  .hub-hero .inner > h1 + p{font-size:14px; line-height:1.45}
  .hub-hero .strip-sub{font-size:12.5px; line-height:1.5}
  .rooms-pill .l2 .l2-a, .rooms-pill .l2 .l2-a + i{display:none}
}
@media (min-width:720px){ .hub-hero .rooms-pill{max-width:470px} }
/* Good to know: longer answers sit under their label */
.gk dl div.gk-long{display:grid; gap:3px}
.gk dl div.gk-long dd{text-align:left; font-weight:500; font-size:14.5px; line-height:1.45}
.gk dl div.gk-long dd span{white-space:nowrap}
/* reviews: three cards side by side on a laptop, so no "Swipe for more" there */
@media (min-width:720px){ #reviews .swipe-hint{visibility:hidden} }
</style>
'''

PAIR = '''<nav class="tiles" aria-label="Options">
      <a class="tile hm-half" href="/stay/" data-umami-event="tile-stay"><img src="/img/home-stay.webp" alt="" decoding="async"><span class="go"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="txt"><span class="t">Stay with us</span><span class="m">Rooms from <span class="rate">$259</span> per night for two · Continental breakfast included</span></span></a>
      <a class="tile hm-half" href="/dining/" data-umami-event="tile-dining"><img src="/img/home-dining.webp" alt="" decoding="async"><span class="go"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="txt"><span class="t">Dining</span><span class="m">Blushy’s on the sand · dinner at Gatsby’s · Open to everyone</span></span></a>
      '''

WHATSON = f'''<div class="swipe on-row on-sell">
    <div class="on-card"><img src="/img/on-goldenhour.webp" alt="Sofas and drinks on the Skywalk at sunset over Seven Mile Beach" loading="lazy" decoding="async"><span class="on-txt"><span class="when">From Friday 18 Dec · 5 PM</span><span class="what">Golden Hour at the Skywalk</span><span class="who">Live steel band, a complimentary mini rum punch and Jamaican bites, cocktails and our signature song at sunset. Open to everyone.</span><span class="on-x"><span class="ox-a">Free entry</span><i aria-hidden="true"> · </i><span>18, 24, 25, 26 &amp; 31 Dec · 1 &amp; 2 Jan</span></span></span><a class="btn btn-main on-btn" href="{TABLE}&amp;utm_content=goldenhour" target="_blank" rel="noopener" data-umami-event="whatson-goldenhour">Reserve dinner after</a></div>
    <div class="on-card"><img src="/img/dish.webp" alt="A table set for dinner at Gatsby’s" loading="lazy" decoding="async"><span class="on-txt"><span class="when">Every evening · 6 – 10 PM</span><span class="what">Dinner at Gatsby’s</span><span class="who">Jamaican and Caribbean flavours with international dishes, indoors and air-conditioned.</span><span class="on-x">Last seating at 9 PM</span></span><a class="btn btn-main on-btn" href="{TABLE}&amp;utm_content=whatson" target="_blank" rel="noopener" data-umami-event="whatson-dinner">Book a table</a></div>
    <div class="on-card"><img src="/img/on-daypass.webp" alt="Loungers and striped umbrellas by the pool, seen through palm leaves" loading="lazy" decoding="async"><span class="on-txt"><span class="when">Every day · 9 AM – 5 PM</span><span class="what">Day Pass on Seven Mile Beach</span><span class="who">The beach, the infinity pool, loungers, towels and a welcome drink, $30 per adult. Stay on for the sunset.</span><span class="on-x">Closed 24 Dec – 1 Jan</span></span><a class="btn btn-main on-btn" href="{DAYPASS}&amp;utm_content=whatson" target="_blank" rel="noopener" data-umami-event="whatson-daypass">Reserve a Day Pass</a></div>
    <div class="on-card"><img src="/img/on-soundscape.webp" alt="A drink in hand at sunset on Seven Mile Beach" loading="lazy" decoding="async"><span class="on-txt"><span class="when">28 – 31 May 2027</span><span class="what">Soundscape</span><span class="who">Four days of music, wellness and food by the sea. Tickets aren’t on sale yet.</span><span class="on-x">Hear first when they open</span></span><a class="btn btn-main on-btn" href="/soundscape/#ss-join" data-umami-event="whatson-soundscape">Join the early list</a></div>
  '''

def qa(n, q, body, links=''):
    return (f'<details class="qa" data-umami-event="faq-{n}"><summary><span>{q}</span><span aria-hidden="true" class="pm"></span></summary>'
            f'<div class="ans">{body}' + (f'<div class="qa-links">{links}</div>' if links else '') + '</div></details>')

def act(href, text, ev, ext=False):
    x = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="act" href="{href}"{x} data-umami-event="{ev}">{text} {ARROW}</a>'

# Local rate (round 2): the tick box only exists in the room request form, so online bookers get a local code by email
LOCAL_H = ('<p><strong>Yes: 10% off the room</strong> for Jamaican residents. Leave your email and we’ll send you your <strong>local code</strong> to use when you book online. '
           'If you request a room by email instead, tick <strong>I live in Jamaica</strong> in the request.</p>'
           '<p>Please have a <strong>valid Jamaican ID or proof of residency</strong> ready: our reservations team may ask for it before payment, and the front desk checks it again at check-in. Without it, the standard rate applies.</p>'
           '<p>The local rate isn’t available from 24 December to 2 January or on Jamaican public holidays.</p>')

FAQ = '<div class="faq">' + ''.join([
    qa(0, 'Is FootePrints all-inclusive?',
       '<p>We’re a boutique hotel rather than an all-inclusive resort, and <strong>continental breakfast is included</strong> with every room.</p>'
       '<p>If you’d like everything covered, add our optional <strong>All-Inclusive Plan</strong>: <strong>$165 per adult</strong> and <strong>$100 per child aged 4–12</strong>, per night, for the whole stay. No tax or service charge is added.</p>',
       act('/all-inclusive/', 'The All-Inclusive Plan', 'faq-link-0-0')),
    qa(1, 'How do room prices work, and can children stay?',
       '<p>Our rates are <strong>per room for two adults</strong>, with continental breakfast included, plus taxes and fees. Each room on our Stay page shows its price per night.</p>'
       '<p><strong>Children 0–12 stay at no extra charge.</strong> Most rooms take <strong>2 adults and 1 child</strong>. Rooms with <strong>two double beds</strong> (Hotel Suite Double, Ocean View Double and Pool Walk-out Double) take <strong>2 adults and 2 children</strong>. A third adult (13 and over) is <strong>$25 per night</strong>, taxes included. We have cribs, but no extra beds.</p>'
       '<p>Little ones 12 and under have their own <strong>Little Explorers kids menu</strong>.</p>',
       act('/stay/#rooms', 'See the rooms', 'faq-link-1-0') + act('/dining/kids/', 'Kids menu', 'faq-link-1-1')),
    qa(8, 'Is breakfast included?',
       '<p><strong>Yes.</strong> A <strong>continental breakfast</strong> is included with every room, every morning from <strong>7:30 to 11 AM</strong> at Blushy’s Bar &amp; Grill: Jamaican Blue Mountain coffee, cold brew and teas, seasonal fresh fruit, cereals and granola, yogurt, and breakfast pastries with jams and butter.</p>'
       '<p>Hot dishes are <strong>à la carte</strong> from the breakfast menu. Children 12 and under have breakfast at no charge.</p>',
       act('/dining/breakfast/', 'Breakfast menu', 'faq-link-8-0')),
    qa(2, 'What should I know before I arrive?',
       '<p>Check-in is <strong>from 3 PM</strong> and check-out is <strong>by 12 PM</strong>. Please bring a <strong>photo ID</strong>: a passport, ID card or driver’s licence.</p>'
       '<p>Late check-out is <strong>$60 until 3 PM</strong> or <strong>$120 until 6 PM</strong>, taxes included, when the hotel isn’t fully booked and your room isn’t needed for arriving guests. Ask for it before you arrive or at the front desk. It extends your room, not the All-Inclusive Plan, so lunch on your departure day is charged separately.</p>'
       '<p>We’re a <strong>cashless property</strong>: cards, Apple Pay and Google Pay. Paying in Jamaican dollars by card works at <strong>J$160 = US$1</strong>. Hotel guests have a <strong>$200 card pre-authorisation</strong> at check-in, released within 24 hours of check-out.</p>'),
    qa(9, 'Can you pick us up from the airport?',
       '<p><strong>Yes.</strong> A <strong>private car from Montego Bay airport (MBJ)</strong>, about 1 hour 30 minutes away: <strong>$125 one way</strong> or <strong>$250 round trip</strong> for 1–4 people, taxes included.</p>'
       '<p>Add it when you book your room online, or email us your flight details.</p>',
       act('/airport-transfer/', 'Airport transfer', 'faq-link-9-0')),
    qa(3, 'Is there a local rate for Jamaican residents?', LOCAL_H,
       f'<a class="act" href="#local-code" data-local-open data-umami-event="faq-link-3-0">Send me the local code {ARROW}</a>'
       + act('/stay/#rooms', 'See the rooms', 'faq-link-3-1')),
    qa(4, 'Can I visit for the day or just for a meal?',
       '<p>Yes, you don’t need to stay with us. Walk in for lunch at Blushy’s or dinner at Gatsby’s (<strong>we recommend booking dinner</strong>).</p>'
       '<p>Or spend the day with a Day Pass: <strong>$30 per adult</strong>, <strong>$20 for ages 4–12</strong>, <strong>free for ages 0–3</strong>. The pass includes the beach, the infinity pool, loungers, umbrellas, towels and a welcome drink.</p>'
       '<p><strong>Food and drinks are not included:</strong> you can order lunch and drinks from Blushy’s <strong>at an extra cost</strong>, and they’re brought to your lounger.</p>'
       '<p>Please <strong>reserve the Day Pass ahead</strong>: spaces are limited. The Day Pass is closed <strong>from 24 December to 1 January</strong>, on Jamaican public holidays and on private event days.</p>',
       act(DAYPASS + '&amp;utm_content=faq', 'Reserve a Day Pass', 'faq-link-4-0', True) + act(TABLE + '&amp;utm_content=faq', 'Book a table at Gatsby’s', 'faq-link-4-1', True)),
    qa(5, 'Can we celebrate or get married with you?',
       '<p>We’d love that. Birthdays, anniversaries, baby showers and private dinners are all welcome.</p>'
       '<p>For weddings, we host everything from an intimate vow renewal on the beach to a celebration with <strong>all 32 rooms</strong> for your party. Wedding packages start at <strong>US$1,999</strong>, plus 10% GCT.</p>',
       act('/celebrations/', 'Weddings and celebrations', 'faq-link-5-0')),
    qa(6, 'Can we bring a group, a retreat or our company?',
       '<p>Yes. Wellness retreats, workshops, team trips and family reunions are all welcome, and <strong>the whole hotel can be yours</strong>.</p>'
       '<p>For meetings and conferences, your team has a <strong>professional event space</strong>: <strong>3,300 sq ft</strong>, air-conditioned, with flexible layouts, <strong>two 75-inch screens</strong>, a projector, Wi-Fi, hybrid set-up and on-site tech support.</p>',
       act('/retreats/', 'Retreats and groups', 'faq-link-6-0')),
    qa(7, 'Is this the old Foote Prints on the Sands?',
       '<p>Yes. It is <strong>the same beachfront property</strong> on Seven Mile Beach, fully renovated and renamed <strong>Negril FootePrints Hotel</strong>.</p>'),
]) + '</div>'

WA_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>')
PHONE_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M5 3h3.5l1.7 4.3-2.2 1.4a11 11 0 0 0 5.3 5.3l1.4-2.2L19 13.5V17a2 2 0 0 1-2 2A15 15 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>')
MAIL_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/></svg>')
RING_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M12 20.5s-7.5-4.6-7.5-10.1A4.2 4.2 0 0 1 12 8a4.2 4.2 0 0 1 7.5 2.4c0 5.5-7.5 10.1-7.5 10.1z"/></svg>')
PIN_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M12 21s-6.5-6.2-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.8 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></svg>')

CONTACTS = f'''<div class="ct">
  <div class="ct-g"><h3 class="ct-h">Phone and WhatsApp</h3><div class="ct-row">
    <a class="cc" href="https://wa.me/18558223591" target="_blank" rel="noopener" data-umami-event="whatsapp-contacts"><span class="k">{WA_ICON}WhatsApp</span><b>+1 855 822-3591</b></a>
    <a class="cc" href="tel:+17187850558" data-umami-event="phone"><span class="k">{PHONE_ICON}Call from the US</span><b>+1 718 785-0558</b></a>
    <div class="cc"><span class="k">{PHONE_ICON}Local calls in Jamaica · phone calls only</span><a class="ct-main" href="tel:+18766010028" data-umami-event="phone-jm"><b>+1 876 601-0028</b></a><span class="ct-also">Also <a href="tel:+18769406707" data-umami-event="phone-2">876 940-6707</a> · <a href="tel:+18769406487" data-umami-event="phone-3">876 940-6487</a></span></div>
  </div></div>
  <div class="ct-g"><h3 class="ct-h">Email</h3><div class="ct-row">
    <a class="cc" href="mailto:reservations@negrilfooteprints.com" data-umami-event="email"><span class="k">{MAIL_ICON}Rooms and reservations</span><b>reservations@negrilfooteprints.com</b></a>
    <a class="cc" href="mailto:frontdesk@negrilfooteprints.com" data-umami-event="email-frontdesk"><span class="k">{MAIL_ICON}Dining, spa, Day Pass and questions</span><b>frontdesk@negrilfooteprints.com</b></a>
    <button type="button" class="cc" data-cel-open data-umami-event="contacts-celebration"><span class="k">{RING_ICON}Weddings and celebrations</span><b>Send a celebration request →</b></button>
  </div></div>
  <div class="ct-g"><h3 class="ct-h">Address</h3><div class="ct-row ct-one">
    <a class="cc addr" href="{MAPS}" target="_blank" rel="noopener" data-umami-event="address"><span class="k">{PIN_ICON}Negril FootePrints Hotel</span><b>Norman Manley Blvd, Seven Mile Beach, Negril, Jamaica</b></a>
  </div></div>
</div>
'''

def home():
    p = PUB / 'index.html'; s = t = p.read_text(encoding='utf-8')
    # styles
    if 'id="home-edits-css"' in t:
        t2 = re.sub(r'<style id="home-edits-css">.*?</style>\n', lambda m: CSS, t, count=1, flags=re.S)
        if t2 != t: note('  home: styles updated'); t = t2
    else:
        t = t.replace('</head>', CSS + '</head>', 1); note('  home: styles added')
    # 1. Stay and Dining as compact cards
    t = region(t, ['<div class="hm-pair">', '<nav class="tiles" aria-label="Options">'], '<a class="tile" href="/day-pass/"', PAIR, 'home: Stay and Dining cards')
    # 0. hero: drone video on laptops, photo stays on phones
    VID = ('<video class="bg-v" muted loop playsinline preload="none" aria-hidden="true" data-wide="/img/hero-drone.mp4" data-phone="/img/hero-drone-phone.mp4"></video>'
           '<script>(function(){var v=document.querySelector(".hub-hero > video.bg-v");if(!v)return;'
           'if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;'
           'var c=navigator.connection;if(c&&(c.saveData||/2g/.test(c.effectiveType||"")))return;'
           'v.src=matchMedia("(min-width:720px)").matches?v.dataset.wide:v.dataset.phone;'
           'v.addEventListener("playing",function(){v.parentNode.classList.add("has-v");},{once:true});'
           'var p=v.play();if(p&&p.catch)p.catch(function(){});})();</script>')
    t = re.sub(r'\n  <video class="bg-v".*?</script>', '', t, count=1, flags=re.S)
    if 'class="bg-v"' not in t:
        i = t.find('<img class="bg" src="/img/daypass-hero.webp"')
        j = t.find('>', i) + 1 if i >= 0 else -1
        if j > 0:
            t = t[:j] + '\n  ' + VID + t[j:]; note('  home: drone video added to hero (laptops)')
        else: note('  !! home: hero image not found for video')
    # 2. team reels out
    t2 = re.sub(r'\n  <div class="team">.*?</div></div>(?=\n</div></section>)', '', t, count=1, flags=re.S)
    if t2 == t: t2 = re.sub(r'<div class="team">.*?</div></div>(?=\n</div></section>)', '', t, count=1, flags=re.S)
    if t2 != t: note('  home: team section removed'); t = t2
    # 3. What's on
    t = region(t, ['<div class="swipe on-row'], '</div>\n</section>', WHATSON, 'home: What’s on cards')
    # 4. Getting here: transfer goes to its own page
    t = re.sub(r'<a href="https://wa\.me/18558223591\?text=Hello%20FootePrints%21%20I%20would%20like%20to%20ask%20about%20an%20airport%20transfer[^"]*" target="_blank" rel="noopener" data-umami-event="transfer">',
               lambda m: (note('  home: transfer link -> /airport-transfer/') or '<a href="/airport-transfer/" data-umami-event="transfer">'), t)
    t = t.replace('<span class="m">From Montego Bay: private car for up to 4 people, $125 one way or $250 round trip</span>',
                  '<span class="m">From Montego Bay airport: private car for 1–4 people, $125 one way or $250 round trip, taxes included</span>')
    # 5. FAQ
    t = region(t, ['<div class="faq">'], '<div class="bird-door">', FAQ, 'home: FAQ')
    # 7. Instagram link after the gallery
    t2 = re.sub(r'<a class="act on-dark-act" href="https://www\.instagram\.com/negrilfooteprintshotel/"[^>]*>More on Instagram <svg.*?</svg></a>\n?', '', t, count=1, flags=re.S)
    if t2 != t: note('  home: More on Instagram removed'); t = t2
    # 8. Contacts
    t = region(t, ['<div class="ct">', '<div class="cgrid full">'], '<div class="c-map">', CONTACTS, 'home: contacts')
    # round 2. hero pill: taxes next to the price; phones drop "Per room for two adults" (the line above already says "for two")
    t = region(t, ['<span class="l2">'], '<span class="l3 few"', PILL_L2, 'home: hero pill second line')
    # round 2. Good to know: what is in every room, stairs, the pool
    #    (the added rows are taken out first and put back, so an edited text here replaces the old one)
    g = re.sub(r'\n        <div class="gk-long">.*?</div>(?=\n)', '', t)
    g = g.replace('<div><dt>Parking</dt><dd>On site</dd></div>\n      </dl>', GTK_STAY, 1)
    g = g.replace('<div><dt>Audrey\'s Spa</dt><dd>9 AM – 5 PM daily</dd></div>\n      </dl>', GTK_DAY, 1)
    if GTK_STAY not in g or GTK_DAY not in g: note('  !! home: Good to know rows not placed')
    elif g != t: note('  home: Good to know, every room, getting around, the pool'); t = g
    t = swap(t, '<span>Lifeguard on the beach</span>', '<span>Lifeguard on duty</span>', 'home: Good to know, lifeguard tag')
    if t != s: p.write_text(t, encoding='utf-8')

PILL_L2 = ('<span class="l2"><span class="l2-a">Per room for two adults</span><i aria-hidden="true"> · </i>'
           '<span>Continental breakfast included · plus taxes</span></span>')
GTK_STAY = ('<div><dt>Parking</dt><dd>On site</dd></div>\n'
            '        <div class="gk-long"><dt>In every room</dt><dd>Wi-Fi, air conditioning, smart TV, safe and minibar</dd></div>\n'
            '        <div class="gk-long"><dt>Getting around</dt><dd>Two-storey buildings, no lifts. Pool Walk-out rooms are on the ground floor with no stairs.</dd></div>\n'
            '      </dl>')
GTK_DAY = ('<div><dt>Audrey\'s Spa</dt><dd>9 AM – 5 PM daily</dd></div>\n'
           '        <div class="gk-long"><dt>Infinity pool</dt><dd><span>9 AM – 5 PM</span> · <span>up to 4.5 ft deep</span> · <span>children supervised</span></dd></div>\n'
           '      </dl>')

# ---------------------------------------------------------------- Stay page: the local rate in two ways
STAY_NOTE_OLD = ('<span>10% off the room with our local rate. Tick “I live in Jamaica” when you request your room, and bring a Jamaican ID or proof of residence to check-in. '
                 'Not valid 24 December – 2 January or on public holidays.</span>')
STAY_NOTE = ('<span>10% off the room with our local rate. Booking online? <a href="#local-code" data-local-open data-umami-event="st-local-code">Get your local code by email</a>. '
             'Requesting a room? Tick “I live in Jamaica” in the request. Bring a Jamaican ID or proof of residence to check-in. '
             'Not valid 24 December – 2 January or on public holidays.</span>')

def stay():
    p = PUB / 'stay' / 'index.html'; s = t = p.read_text(encoding='utf-8')
    t = swap(t, STAY_NOTE_OLD, STAY_NOTE, 'stay: local rate note')
    if 'id="st-local-css"' not in t:
        t = t.replace('</head>', '<style id="st-local-css">#rooms .local-note a{color:inherit; font-weight:600; text-decoration:underline; text-decoration-color:var(--seafoam); text-underline-offset:3px}</style>\n</head>', 1)
        note('  stay: local note link style')
    i = t.find('<summary><span>Is there a local rate for Jamaican residents?</span>')
    if i < 0: note('  !! stay: local rate question not found')
    else:
        a = t.index('<div class="ans">', i) + len('<div class="ans">'); b = t.index('</div></details>', a)
        new = LOCAL_H + ('<div class="qa-links"><a class="act" href="#local-code" data-local-open data-umami-event="st-faq-local-code">Send me the local code '
                         + ARROW + '</a></div>')
        if t[a:b] != new: t = t[:a] + new + t[b:]; note('  stay: local rate answer')
    if t != s: p.write_text(t, encoding='utf-8')

# ---------------------------------------------------------------- page map (every page) and the new transfer page
MAP = [('"allinclusive": "/all-inclusive/"}, "key"', '"allinclusive": "/all-inclusive/", "transfer": "/airport-transfer/"}, "key"'),
       ('"/all-inclusive/": "allinclusive"}, "title"', '"/all-inclusive/": "allinclusive", "/airport-transfer/": "transfer"}, "title"'),
       ('"allinclusive": "All-Inclusive Plan | Negril FootePrints Hotel"}}', '"allinclusive": "All-Inclusive Plan | Negril FootePrints Hotel", "transfer": "Airport Transfer from Montego Bay | Negril FootePrints Hotel"}}')]

def page_map():
    n = 0
    for p in sorted(PUB.rglob('*.html')):
        s = t = p.read_text(encoding='utf-8')
        if 'window.FP=' not in t: continue
        for a, b in MAP:
            if b not in t: t = t.replace(a, b)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    if n: note(f'  page map: /airport-transfer/ added on {n} pages')

T_TITLE = 'Airport Transfer from Montego Bay | Negril FootePrints Hotel'
T_DESC = ('A private car from Sangster International Airport (MBJ), Montego Bay, to Negril FootePrints Hotel on Seven Mile Beach: '
          'US$125 one way or US$250 round trip for 1–4 people, taxes included.')
T_BODY = f'''<div class="wrap sec-body dp-top legal">
<style>.legal a.btn{{text-decoration:none;display:inline-flex;width:auto;margin:6px 8px 6px 0}}</style>
<p class="lede">We can arrange a <b>private car</b> from <b>Sangster International Airport (MBJ)</b> in Montego Bay to Negril FootePrints Hotel on Seven Mile Beach. The drive takes about <b>1 hour 30 minutes</b> without traffic.</p>
<p><a class="btn btn-main" href="{SM}&utm_campaign=transfer" target="_blank" rel="noopener" data-umami-event="tr-book">Book your room</a> <a class="btn btn-line" href="{TRANSFER_MAIL}" data-umami-event="tr-email">Email us</a></p>

<h2>Price</h2>
<ul>
<li><b>1 to 4 people:</b> US$125 one way, or US$250 round trip</li>
<li><b>Each extra person:</b> US$25</li>
</ul>
<p>Taxes are included. For more than 4 people, please email us so we can arrange it for your group.</p>

<h2>How to book</h2>
<ul>
<li><b>Booking your room online?</b> Add <b>Airport transfer</b>, one way or round trip, as an extra when you book.</li>
<li><b>Already booked?</b> Email <a href="{TRANSFER_MAIL}">reservations@negrilfooteprints.com</a> with your name, the dates of your stay, your flight number and arrival time, and how many people are travelling. We reply within 24–48 hours.</li>
</ul>

<h2>Driving yourself?</h2>
<p>We’re on Norman Manley Boulevard, right in the middle of Seven Mile Beach, Negril. There’s one car park on site, shared by hotel guests and visitors. From Ocho Rios it’s about 3 hours, and from Kingston about 4 hours.</p>
<p><a class="btn btn-main" href="{SM}&utm_campaign=transfer" target="_blank" rel="noopener" data-umami-event="tr-book-2">Book your room</a> <a class="btn btn-line" href="{MAPS}" target="_blank" rel="noopener" data-umami-event="tr-maps">Open in Google Maps</a></p>
</div>
'''

def transfer_page():
    s = (PUB / 'privacy-policy' / 'index.html').read_text(encoding='utf-8')
    a = s.index('<section class="view dp" id="view-privacy"')
    b = s.index('<div class="wrap sec-body dp-top legal">', a)
    c = s.index('<footer>', b)
    hero_old = s[s.index('<header class="sec-hero">', a):s.index('</header>', a) + 9]
    hero = ('<header class="sec-hero"><picture><source media="(min-width:720px)" srcset="/img/place-wide.webp">'
            '<img src="/img/place-wide.webp" alt="Negril FootePrints Hotel from above: the rooftops, the pool and Seven Mile Beach" decoding="async"></picture>'
            '<div class="cap"><div class="wrap"><span class="eyebrow">Airport transfer</span>'
            '<h1>From the airport <span class="h1b">to Seven Mile Beach.</span></h1></div></div></header>')
    head = s[:a]
    view = s[a:b].replace(hero_old, hero).replace('id="view-privacy" data-title="Privacy policy"', 'id="view-transfer" data-title="Airport transfer"')
    t = head + view + T_BODY + s[c:]
    t = re.sub(r'<title>[^<]*</title>', f'<title>{T_TITLE}</title>', t, 1)
    t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{T_DESC}">', t, 1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Airport transfer to Negril FootePrints Hotel">', t, 1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{T_DESC}">', t, 1)
    t = t.replace('https://negrilfooteprints.com/privacy-policy/"', 'https://negrilfooteprints.com/airport-transfer/"')
    out = PUB / 'airport-transfer'; out.mkdir(exist_ok=True); f = out / 'index.html'
    if not f.exists() or f.read_text(encoding='utf-8') != t:
        f.write_text(t, encoding='utf-8'); note('  airport-transfer/index.html written')
    sm = PUB / 'sitemap.xml'; x = sm.read_text(encoding='utf-8')
    if '/airport-transfer/' not in x:
        x = x.replace('  <url><loc>https://negrilfooteprints.com/privacy-policy/</loc></url>',
                      '  <url><loc>https://negrilfooteprints.com/airport-transfer/</loc></url>\n  <url><loc>https://negrilfooteprints.com/privacy-policy/</loc></url>')
        sm.write_text(x, encoding='utf-8'); note('  sitemap: /airport-transfer/ added')
    w = PUB / '_worker.js'; x = w.read_text(encoding='utf-8')
    if "'/airport-transfer'" not in x:
        x2 = x.replace("'/all-inclusive', ", "'/all-inclusive', '/airport-transfer', ", 1)
        if x2 != x: w.write_text(x2, encoding='utf-8'); note('  _worker.js: /airport-transfer in PAGES')
        else: note('  !! _worker.js: PAGES not found')
    # Soundscape: /soundscape/#ss-join (from What's on) opens the early list form
    p = PUB / 'soundscape' / 'index.html'; x = p.read_text(encoding='utf-8')
    if 'id="ss-join-open"' not in x:
        js = ('<script id="ss-join-open">addEventListener("load",function(){if(location.hash==="#ss-join"){var b=document.querySelector("button[data-ss-open]");'
              'if(b)setTimeout(function(){b.click();},300);}});</script>\n')
        x = x.replace('</body>', js + '</body>', 1); p.write_text(x, encoding='utf-8'); note('  soundscape: #ss-join opens the early list')

# ---------------------------------------------------------------- Doctor Bird: per-page questions and fresher answers
GH = ('<strong>Golden Hour at the Skywalk</strong> starts on <strong>Friday 18 December at 5 PM</strong>, then on 24, 25, 26 and 31 December and 1 and 2 January. '
      'A signature drum at 5 PM, a complimentary mini rum punch and Jamaican bites, live steel band music, cocktails and our signature song at sunset, then dinner at Gatsby’s. '
      'Free entry, open to everyone, not only hotel guests.')
TRANSFER_H = ('<p><strong>Yes.</strong> A private car from <strong>Sangster International Airport (MBJ)</strong> in Montego Bay, about 1 hour 30 minutes away: '
              '<strong>$125 one way</strong> or <strong>$250 round trip</strong> for 1–4 people, taxes included, and <strong>$25</strong> for each extra person.</p>'
              '<p>Add it when you book your room online, or email <strong>reservations@negrilfooteprints.com</strong> with your flight details. For more than 4 people, please email us.</p>')
PAGES = {
    'stay': {'t': 'stay', 'n': 'your stay', 'hi': 'Ask me anything about <strong>your stay</strong>: room prices, children, breakfast, the All-Inclusive Plan, check-in and more.',
             'first': ['How do room prices work, and can children stay?', 'Is breakfast included?', 'Is FootePrints all-inclusive?', 'What should I know before I arrive?', 'Can you arrange an airport transfer?', 'What comes with every room?']},
    'allinclusive': {'t': 'stay', 'n': 'the All-Inclusive Plan', 'hi': 'Ask me anything about the <strong>All-Inclusive Plan</strong> and your stay.',
             'first': ['Is FootePrints all-inclusive?', 'Is breakfast included?', 'What comes with every room?', 'How do room prices work, and can children stay?', 'What should I know before I arrive?']},
    'transfer': {'t': 'here', 'n': 'getting here', 'hi': 'Ask me anything about <strong>getting here</strong>: the airport transfer, the drive and parking.',
             'first': ['Can you arrange an airport transfer?', 'How long is the drive from the airport?', 'Is there parking?', 'Where is FootePrints?', 'What should I know before I arrive?']},
    'daypass': {'t': 'daypass', 'n': 'the Day Pass', 'hi': 'Ask me anything about the <strong>Day Pass</strong>: what’s included, prices, booking and the days we’re closed.',
             'first': ['What does the Day Pass include?', 'When is the beach closed to day visitors?', 'Do children need a ticket?', 'Can I book a Day Pass for today?', 'Can we bring our own food and drinks?', 'What happens if it rains?']},
    'dining': {'t': 'dining', 'n': 'dining', 'hi': 'Ask me anything about <strong>dining</strong> at Gatsby’s and Blushy’s: booking a table, the menus, the dress code and more.',
             'first': ['Do I need a reservation for dinner?', 'Do I need to stay at the hotel to eat here?', 'Is there a dress code?', 'Is there a happy hour?', 'Do you have vegetarian, vegan and gluten-free dishes?', 'Can you seat a group of 6 or more?']},
    'spa': {'t': 'spa', 'n': 'Audrey’s Spa', 'hi': 'Ask me anything about <strong>Audrey’s Spa</strong>: treatments, booking and prices.', 'first': []},
    'events': {'t': 'events', 'n': 'celebrations', 'hi': 'Ask me anything about <strong>weddings, celebrations and private dinners</strong>.',
             'first': ['How much does a wedding cost?', 'What do we need to marry in Jamaica?', 'Can we see the hotel first?', 'How much does a party cost?', 'Where can we have a private dinner?', 'Can you help with a proposal?']},
    'retreats': {'t': 'retreats', 'n': 'retreats and groups', 'hi': 'Ask me anything about <strong>retreats and groups</strong>, for your company or with a partner.', 'first': []},
    'soundscape': {'t': 'soundscape', 'n': 'Soundscape', 'hi': 'Ask me anything about <strong>Soundscape</strong>: the dates, tickets, the early list and the two ways to come.', 'first': [], 'max': 7},
    'work': {'t': 'work', 'n': 'working with us', 'hi': 'Ask me anything about <strong>working with us</strong>: creators, models, press and careers.', 'first': []},
}
for k in ('menu-breakfast', 'menu-lunch', 'menu-dinner', 'menu-drinks'):
    PAGES[k] = PAGES['dining']
PAGES['menu-kids'] = {'t': 'dining', 'n': 'the kids menu', 'hi': 'Ask me anything about <strong>dining with little ones</strong>: the kids menu, high chairs, booking a table and more.',
                      'first': ['Do you have a children’s menu?', 'Do I need a reservation for dinner?', 'Do I need to stay at the hotel to eat here?', 'What if I have a food allergy?', 'How does “My order” work?', 'Are tax and service included in the prices?']}
KIDS_H = ('<p><strong>Yes.</strong> Children are very welcome: little ones 12 and under have their own <strong>Little Explorers kids menu</strong>, '
          'with chicken tenders, a mini cheeseburger, mac &amp; cheese and sweet treats. <strong>High chairs</strong> are available too.</p>')
KIDS_LINE = '<p>Little ones 12 and under have their own <strong>Little Explorers kids menu</strong>.</p>'
HOME_START = ['Is FootePrints all-inclusive?', 'How do room prices work, and can children stay?', 'Is breakfast included?',
              'Can I visit for the day or just for a meal?', 'Do I need a reservation for dinner?', 'Can you arrange an airport transfer?', 'What’s on at the hotel?']

def strip(h): return re.sub(r'<[^>]+>', ' ', h)

def bird():
    p = PUB / 'assets' / 'bird.b2d484fe.js'; s = p.read_text(encoding='utf-8')
    pre = 'window.FP_BIRD='; i = s.index(pre) + len(pre)
    D, end = json.JSONDecoder().raw_decode(s[i:]); tail = s[i + end:]
    Q = {it['q']: it for it in D['items']}
    # the airport transfer: passport facts, the new page, no WhatsApp
    it = Q['Can you arrange an airport transfer?']
    it['h'] = TRANSFER_H; it['a'] = strip(TRANSFER_H); it['n'] = []
    it['k'] = 'airport transfer transfers pickup pick up taxi shuttle car driver mbj montego bay sangster'
    it['l'] = [['Airport transfer', '#transfer'], ['Email reservations', 'mailto:reservations@negrilfooteprints.com?subject=Airport%20transfer']]
    it = Q['How long is the drive from the airport?']
    it['a'] = it['a'].replace('We can arrange an airport transfer: ask our reservations team.',
                              'We can arrange a private car from Montego Bay airport: <strong>$125 one way</strong> or <strong>$250 round trip</strong> for 1–4 people, taxes included.')
    it['l'] = [['Airport transfer', '#transfer'], ['Email reservations', 'mailto:reservations@negrilfooteprints.com?subject=Airport%20transfer']]
    # what's on: Golden Hour first
    it = Q['What’s on at the hotel?']
    parts = it['a'].split('\n\n')
    if parts[0].startswith('<strong>Golden Hour'): parts[0] = GH   # an edited GH here replaces the old one
    else: parts.insert(0, GH)
    it['a'] = '\n\n'.join(parts)
    it['k'] = 'whats on events golden hour skywalk steel band rum punch sunset bonfire happy hour tonight evening'
    it['l'] = [['Book a table at Gatsby’s', 'https://reserve.negrilfooteprints.com/table/?utm_source=website&utm_medium=site&utm_campaign=gatsbys'], ['Soundscape', '#soundscape'], ['Drinks menu', '#menu-drinks']]
    # contacts: celebration requests go through the form
    it = Q['How do I contact the hotel?']
    it['a'] = it['a'].replace('<strong>weddingandevents@negrilfooteprints.com</strong> for weddings and events; ', '')
    if 'celebration request' not in it['a']:
        it['a'] = it['a'].replace('for brands, press and creators.', 'for brands, press and creators.\n\nFor weddings and celebrations, send a celebration request on our Celebrations page.')
    if not any(l[1] == '#events' for l in it['l']): it['l'].append(['Weddings and celebrations', '#events'])
    # room prices: "above" only made sense on the Stay page
    it = Q['How do room prices work, and can children stay?']
    for k in ('a', 'h'):
        it[k] = it[k].replace('Each room above shows its price per night.', 'Each room on our Stay page shows its price per night.')
    # local rate: the dates it doesn't apply
    # round 2: online booking needs a local code by email; the tick box is only in the room request
    it = Q['Is there a local rate for Jamaican residents?']
    it['h'] = LOCAL_H; it['a'] = strip(LOCAL_H)
    it['l'] = [['Send me the local code', '#local-code'], ['WhatsApp reservations', 'https://wa.me/18558223591']]
    # kids menu (15 Dec 2026, make_kids.py): the children's menu is here, and the answers about children and menus say so
    it = Q['Do you have a children’s menu?']
    it['h'] = KIDS_H; it['a'] = strip(KIDS_H)
    it['k'] = 'children childrens child kids kid menu little explorers family families toddler toddlers high chair chairs'
    it['l'] = [['Kids menu', '#menu-kids']]
    it = Q['How do room prices work, and can children stay?']
    if 'Little Explorers' not in it['h']:
        it['h'] += KIDS_LINE; it['a'] = strip(it['h'])
    if not any(l[1] == '#menu-kids' for l in it['l']): it['l'].append(['Kids menu', '#menu-kids'])
    it = Q['Do I need to stay at the hotel to eat here?']
    if not any(l[1] == '#menu-kids' for l in it['l']): it['l'].append(['Kids menu', '#menu-kids'])
    it = Q['How does “My order” work?']
    it['a'] = it['a'].replace('and drinks can go with any of them.', 'and drinks and kids dishes can go with any of them.')
    # home chips and per-page greetings
    idx = {it['q']: n for n, it in enumerate(D['items'])}
    D['start'] = [idx[q] for q in HOME_START if q in idx]
    missing = [q for pg in PAGES.values() for q in pg['first'] if q not in idx] + [q for q in HOME_START if q not in idx]
    if missing: note('  !! bird: questions not found: ' + '; '.join(missing))
    D['pages'] = PAGES
    t = s[:i] + json.dumps(D, ensure_ascii=False) + tail
    if t != s: p.write_text(t, encoding='utf-8'); note('  bird data: transfer, what’s on, contacts, local rate, home chips, page greetings')

GREET_OLD_START = "    function greet(){\n      if (document.getElementById('view-soundscape')) {"
GREET_NEW = '''    function greet(){
      var P = (D.pages || {})[fpKey()];   // 15 Dec 2026: every page greets with its own questions (bird data: pages)
      if (P && TOP[P.t]) {
        var ids = [];
        (P.first || []).forEach(function(q){ D.items.forEach(function(it, i){ if (it.q === q && ids.indexOf(i) < 0) ids.push(i); }); });
        D.items.forEach(function(it, i){ if (it.t === P.t && ids.indexOf(i) < 0) ids.push(i); });
        var bid = document.querySelector('.bird-id span'); if (bid) bid.textContent = 'Ask me anything about ' + P.n;
        bird('<p>Hi, I’m <strong>Doctor Bird</strong>. ' + P.hi + '</p><p>Type your question below, or tap one of these:</p>'
          + chips(ids.slice(0, P.max || 6).map(function(i){ return {i: i, n: D.items[i].q}; }).concat([{all: 1, n: 'Questions about the hotel'}])), true);
        lastTopic = P.t;
        return;
      }
'''

def site_js():
    p = PUB / 'assets' / 'site-0.d5387779.js'; s = t = p.read_text(encoding='utf-8')
    if 'D.pages' not in t:
        a = t.find(GREET_OLD_START)
        if a < 0: note('  !! site-0: greet() not found')
        else:
            # the old Soundscape-only block ends with "return;\n      }\n"; the general greeting after it stays
            b = t.index("        return;\n      }\n", a) + len("        return;\n      }\n")
            t = t[:a] + GREET_NEW + t[b:]
    old = "spa: 'spa', events: 'events', retreats: 'retreats', soundscape: 'soundscape', work: 'work'};"
    new = "spa: 'spa', events: 'events', retreats: 'retreats', soundscape: 'soundscape', work: 'work', allinclusive: 'stay', transfer: 'here'};"
    if new not in t: t = t.replace(old, new)
    # round 2: the local code sheet (any page): a link with data-local-open or the hash #local-code opens it
    if LOCAL_JS_START in t:
        a = t.index(LOCAL_JS_START); b = t.index(LOCAL_JS_END, a) + len(LOCAL_JS_END)
        t = t[:a] + LOCAL_JS + t[b:]
    else:
        t = t.rstrip('\n') + '\n' + LOCAL_JS + '\n'
    if t != s: p.write_text(t, encoding='utf-8'); note('  site-0.js: Doctor Bird greets per page; local code sheet')

LOCAL_JS_START = '/* local-code sheet (round 2, 15 Dec 2026) */'
LOCAL_JS_END = '/* end local-code sheet */'
LOCAL_SHEET = ('<form class="sheet-in" id="local-form" data-key="local" data-fs="QnrpYdX5T" data-mail="reservations@negrilfooteprints.com" novalidate>'
               '<div class="sheet-top"><h2 id="local-h">Your local code</h2><button type="button" class="x" data-close aria-label="Close">×</button></div>'
               '<p class="sheet-note"><b>10% off the room for Jamaican residents.</b> Leave your email and our reservations team will send you your local code to use when you book online.</p>'
               '<label>Your name<input type="text" name="name" autocomplete="name" required></label>'
               '<label>Email<input type="email" name="email" autocomplete="email" required></label>'
               '<label class="ck local-ck"><input type="checkbox" name="local" required><span><b>I live in Jamaica</b>Please bring a valid Jamaican ID or proof of residency to check-in. Without it, the standard rate applies.</span></label>'
               '<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
               '<p class="form-err" hidden></p>'
               '<button type="submit" class="btn btn-main" data-umami-event="local-code-send">Send me the local code</button>'
               '<p class="fine">The local rate isn’t available from 24 December to 2 January or on Jamaican public holidays. Your details go only to the FootePrints team.</p></form>'
               '<div class="sheet-in sheet-done" hidden><div class="sheet-top"><h2>Thank you.</h2><button type="button" class="x" data-close aria-label="Close">×</button></div>'
               '<p>Our reservations team will email you your local code.</p><button type="button" class="btn btn-line" data-close>Close</button></div>')
LOCAL_JS = LOCAL_JS_START + '''
(function(){
  var dlg = null, html = document.documentElement;
  function track(n){ if (window.umami && typeof window.umami.track === 'function') { try { window.umami.track(n); } catch(x){} } }
  function build(){
    dlg = document.createElement('dialog'); dlg.className = 'sheet spa-sheet'; dlg.id = 'local-sheet'; dlg.setAttribute('aria-labelledby', 'local-h');
    dlg.innerHTML = ''' + json.dumps(LOCAL_SHEET, ensure_ascii=False) + ''';
    document.body.appendChild(dlg);
    var f = dlg.querySelector('form'), done = dlg.querySelector('.sheet-done'), err = f.querySelector('.form-err');
    dlg.addEventListener('close', function(){ html.classList.remove('sheet-open'); });
    dlg.addEventListener('click', function(e){ if (e.target === dlg || (e.target.closest && e.target.closest('[data-close]'))) close(); });
    f.addEventListener('submit', function(e){
      e.preventDefault();
      if (f.botcheck.checked) return;
      var name = f.name.value.trim(), email = f.email.value.trim(), miss = [];
      if (!name) miss.push('your name');
      if (!/^\\S+@\\S+\\.\\S+$/.test(email)) miss.push('your email');
      if (miss.length) { err.textContent = 'Please add ' + miss.join(' and ') + '.'; err.hidden = false; return; }
      if (!f.local.checked) { err.textContent = 'Please tick “I live in Jamaica”: the local code is for Jamaican residents.'; err.hidden = false; return; }
      err.hidden = true;
      var subj = 'Local rate code: ' + name;
      var data = {'Request': 'Local rate code for booking online (10% off the room)', 'Lives in Jamaica': 'Yes', 'Name': name, 'email': email,
                  '_email': {subject: subj, from: 'FootePrints website'}};
      var text = 'Request: ' + data['Request'] + '\\nLives in Jamaica: Yes\\nName: ' + name + '\\nemail: ' + email;
      var mail = 'mailto:' + f.getAttribute('data-mail') + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(text);
      var sent = function(){ f.hidden = true; done.hidden = false; dlg.scrollTop = 0; track('local-code-done');
        if (typeof window.fbq === 'function') { try { window.fbq('track', 'Lead', {content_category: 'local rate code'}); } catch(x){} } };
      var fs = (f.getAttribute('data-fs') || '').trim();
      if (!fs || !window.fpPost) { window.location.href = mail; sent(); return; }
      var btn = f.querySelector('button[type="submit"]'), label = btn.textContent; btn.disabled = true; btn.textContent = 'Sending…';
      window.fpPost(fs, data)
        .then(function(r){ btn.disabled = false; btn.textContent = label; if (!r.ok) throw new Error('HTTP ' + r.status); try { sent(); } catch(x){} })
        .catch(function(e){ btn.disabled = false; btn.textContent = label; if (window.fpFail) window.fpFail('local', e);
          err.innerHTML = 'Sorry, that didn’t go through' + (window.fpCode ? window.fpCode(e) : '') + '. <a href="' + mail + '">Send it from your email app instead</a>.'; err.hidden = false; });
    });
  }
  function open(){
    if (!dlg) build();
    var f = dlg.querySelector('form'); f.hidden = false; dlg.querySelector('.sheet-done').hidden = true; f.querySelector('.form-err').hidden = true;
    html.classList.add('sheet-open'); dlg.scrollTop = 0;
    if (dlg.showModal) { try { dlg.showModal(); } catch(x){ dlg.setAttribute('open', ''); } } else dlg.setAttribute('open', '');
    track('local-code-open');
  }
  function close(){ html.classList.remove('sheet-open'); if (dlg.close) dlg.close(); else dlg.removeAttribute('open'); }
  function fromHash(){ if (location.hash !== '#local-code') return;
    history.replaceState(null, '', location.pathname + location.search); setTimeout(open, 30); }
  document.addEventListener('click', function(e){ var t = e.target.closest && e.target.closest('[data-local-open]'); if (!t) return; e.preventDefault(); open(); }, true);
  window.addEventListener('hashchange', fromHash);
  if (document.readyState === 'complete') fromHash(); else window.addEventListener('load', fromHash);
})();
''' + LOCAL_JS_END

def main():
    images(); home(); stay(); page_map(); transfer_page(); bird(); site_js()
    print('home_edits:', 'nothing to change' if not log else 'changes'); [print(x) for x in log]

if __name__ == '__main__':
    main()
