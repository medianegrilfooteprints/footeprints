#!/usr/bin/env python3
"""Home and Stay: fixes from the eight-lens audit (report "A — Главная и Stay.md", 15 Dec 2026).
Re-runnable: a second run changes nothing. It edits ONLY public/index.html and public/stay/index.html.

Run order: make_kids.py -> home_edits.py -> launch_links.py -> audit_fixes.py -> fix_home_stay.py -> menu_sync.py
  python3 build/fix_home_stay.py

home_edits.py rewrites whole blocks of the home page (tiles, What's on, FAQ, contacts, hero pill): this script
runs after it and puts its own changes back into those blocks, so always re-run it after home_edits.py.
After this script has run, home_edits.py prints two harmless warnings on its next run and leaves those blocks as they are:
  "!! home: Good to know rows not placed"  (this script writes Audrey’s Spa with a curly apostrophe and "children must be with an adult")
  "!! stay: local rate note: not found"    (this script turns the local-rate line into a card)
To change those texts later, change them here (or in both scripts).

Facts: 00 Опорные файлы/01 Паспорт отеля.md and the answers in "Состояние.md" (15 Dec 2026). Nothing unconfirmed is added:
no cancellation policy changes, no "when you pay", no family-of-four room list, no new reviews.
"""
import pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
TRIP = 'https://www.tripadvisor.com/Hotel_Review-g147313-d33300846-Reviews-Negril_Footeprints_Hotel-Negril_Westmoreland_Parish_Jamaica.html'
MAPS = 'https://maps.google.com/?cid=14330021778143336711'
IG = 'https://www.instagram.com/negrilfooteprintshotel/'


# ---------------------------------------------------------------- helpers
def rep(t, old, new, name, required=True):
    """Replace old with new everywhere. Already replaced = fine."""
    assert old not in new, f'{name}: the new text contains the old one (a second run would change it again)'
    if old in t:
        log.append(f'    {name}: {t.count(old)}')
        return t.replace(old, new)
    if new not in t and required:
        log.append(f'    !! NOT FOUND: {name}')
    return t


def rex(t, pattern, repl, name, done=None, required=True, flags=re.S):
    """Regex replace. `done` is a string that is in the page when the change is already there."""
    t2, n = re.subn(pattern, repl, t, flags=flags)
    if n and t2 != t:
        log.append(f'    {name}: {n}')
        return t2
    if required and not n and (done is None or done not in t):
        log.append(f'    !! NOT FOUND: {name}')
    return t


def text_nodes(t, fn, name):
    """Apply fn to text between tags only (never inside <script>, <style> or a tag's attributes)."""
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', t, flags=re.S)
    n = 0
    for i in range(0, len(parts), 2):
        new = fn(parts[i])
        if new != parts[i]:
            n += 1; parts[i] = new
    if n:
        log.append(f'    {name}: {n}')
    return ''.join(parts)


def block(t, start, end, new, name):
    """Replace a block this script owns (from `start` to the end marker `end`) with `new`."""
    a = t.find(start)
    if a < 0:
        return t, False
    b = t.find(end, a)
    if b < 0:
        log.append(f'    !! NOT FOUND: {name}: end marker'); return t, True
    b += len(end)
    if t[a:b] != new:
        log.append(f'    {name}: rewritten'); t = t[:a] + new + t[b:]
    return t, True


def arrows(label):
    return ('<span class="fx-arrows"><button type="button" class="fx-arr" data-fx-prev aria-label="Previous ' + label + '">' + ARROW + '</button>'
            '<button type="button" class="fx-arr" data-fx-next aria-label="More ' + label + '">' + ARROW + '</button></span>')


# ---------------------------------------------------------------- styles and the small script
CSS = r'''<style id="fix-home-stay-css">
/* fix_home_stay.py, 16 Dec 2026 (audit report A) */
/* laptop: arrow buttons for the rows that scroll sideways */
.fx-arrows{display:none; gap:8px; flex:none}
.fx-arr{width:38px; height:38px; border-radius:50%; border:1px solid rgba(255,255,255,.45); background:transparent; color:#fff; display:grid; place-items:center; cursor:pointer; padding:0}
.fx-arr:hover{background:rgba(255,255,255,.12)}
.fx-arr:disabled{opacity:.35; cursor:default; background:transparent}
.fx-arr[data-fx-prev] svg{transform:rotate(180deg)}
@media (min-width:900px){
  .fx-arrows{display:inline-flex}
  #st-reviews .swipe-hint{visibility:hidden}
  .gal-pin .gal-head .fx-arrows{margin-left:auto}
}
/* review links under the reviews */
.fx-rev-links{display:flex; flex-wrap:wrap; gap:12px 28px}
/* home hero: the line under the button links to the pages it names */
.hub-hero .strip-sub a{color:inherit; text-decoration:underline; text-underline-offset:3px; text-decoration-color:rgba(125,211,188,.75)}
/* home, Why book with us: the local rate */
.bd .fx-local{margin:0; font-size:14px; line-height:1.5; color:var(--ink-soft)}
.bd .fx-local b{color:var(--ink); font-weight:600}
.bd .fx-local a{color:var(--ink); font-weight:600; text-decoration:underline; text-underline-offset:3px; text-decoration-color:var(--seafoam)}
/* home, What's on: the Saturday bonfire, a wide card under the four */
.on-sell .on-card.fx-bonfire .on-txt{padding-bottom:16px}
@media (min-width:720px){
  .wo-band .on-row.on-sell .on-card.fx-bonfire{grid-column:1 / -1; grid-template-columns:240px 1fr; grid-template-rows:auto; align-items:center}
  .wo-band .on-row.on-sell .on-card.fx-bonfire img{aspect-ratio:auto; width:100%; height:132px; object-fit:cover; object-position:50% 62%}
  .wo-band .on-row.on-sell .on-card.fx-bonfire .on-txt{padding:14px 22px}
}
/* home, Good to know: the pool line reads as a sentence */
.gk dl div.gk-long dd span.fx-wrap{white-space:normal}
/* Stay: the price note and the compare bar sit above the room cards */
#rooms .fx-rooms-note{margin:0 0 14px; font-size:14px; line-height:1.5; color:var(--on-dark-soft)}
#rooms.band.dark .cmp-cta.fx-top{margin:0 0 18px; padding:14px 16px; gap:10px}
#rooms .cmp-cta.fx-top b{font-size:19px}
#rooms .cmp-cta.fx-top .btn{min-height:44px}
@media (min-width:720px){
  #rooms.band.dark .cmp-cta.fx-top{grid-template-columns:1fr auto; align-items:center; padding:16px 22px}
  #rooms .cmp-cta.fx-top .btn{width:auto; padding-inline:26px}
}
/* Stay: Why book with us now follows the rooms */
#view-stay .st-why.fx-why .dp-top{padding-block:44px 8px}
/* Stay: what the price covers, next to every price */
#rooms .rc-row{align-items:baseline}
#rooms .fx-tax{flex:1 1 150px; font-size:12px; line-height:1.4; color:var(--ink-soft)}
@media (min-width:900px){ #rooms .rcard .rc-facts li span{white-space:nowrap} #rooms .fx-tax{text-align:right} }
/* narrower laptops: the cards stay equal and the extra price line fits */
@media (min-width:900px) and (max-width:1179px){ #rooms .rcard, #rooms .rcard:nth-child(even){height:584px} }
/* Stay: the local rate as a card with two steps */
#rooms.band.dark .local-note.fx-local{margin:22px 0 0; padding:18px 20px; display:grid; gap:8px; font-size:14px; line-height:1.5}
#rooms .local-note.fx-local h3{margin:0; font-family:var(--display); font-weight:400; font-size:21px; line-height:1.2; color:#fff}
#rooms .local-note.fx-local ol{margin:0; padding:0; list-style:none; display:grid; gap:6px; counter-reset:fxl}
#rooms .local-note.fx-local li{counter-increment:fxl; display:flex; gap:10px; align-items:baseline}
#rooms .local-note.fx-local li::before{content:counter(fxl); flex:none; width:22px; height:22px; border-radius:50%; background:var(--seafoam); color:var(--ocean-deep); font-size:12.5px; font-weight:600; display:grid; place-items:center; align-self:start}
#rooms .local-note.fx-local p{margin:0; font-size:13px}
@media (min-width:900px){ #rooms .local-note.fx-local ol{grid-template-columns:1fr 1fr; gap:6px 28px} }
/* Stay, Good to know: every card visible on a laptop, nothing behind "Swipe for more" */
@media (min-width:900px){
  #st-good .gal-head{display:none}
  #st-good .gk-row{display:grid; grid-template-columns:repeat(12,1fr); gap:14px; overflow:visible; margin:0; padding:0; scroll-snap-type:none}
  #st-good .gk-row > .gk{grid-column:span 4; flex:none; min-width:0}
  #st-good .gk-row > .gk:nth-child(n+4){grid-column:span 3}
  #st-good .gk-row > .gk:nth-child(n+4){padding:18px 16px}
  #st-good .gk-row > .gk:nth-child(n+4) dl div{flex-direction:column; align-items:flex-start; gap:2px}
  #st-good .gk-row > .gk:nth-child(n+4) dd{text-align:left}
}
/* Stay, Make more of it: four doors */
@media (min-width:900px){ #st-more .more-img{grid-template-columns:repeat(4,1fr)} }
#st-more .more-img img[src$="home-dining.webp"]{object-position:50% 60%}
/* Stay contacts: full phone numbers; on a phone the three local numbers stack, with room for a finger */
#st-contacts .cm-row a{font-variant-numeric:tabular-nums}
@media (max-width:719px){ #st-contacts .cgrid.dpc{grid-template-columns:1fr 1fr} #st-contacts .cgrid.dpc a[href^="tel"] b, #st-contacts .cgrid.dpc a[href^="https://wa.me"] b{white-space:nowrap; font-size:14.5px} }
@media (max-width:599px){ #st-contacts .cm-row{grid-template-columns:1fr} #st-contacts .cm-row a{padding:12px 10px; font-size:14.5px} }
/* Stay: the review request, after the contacts */
#st-contacts .dp-ask.fx-ask{margin-top:14px; background:var(--sand)}
</style>'''

JS = r'''<script id="fix-home-stay-js">
/* fix_home_stay.py: arrow buttons for the rows that scroll sideways (shown on laptops) */
(function(){
  Array.prototype.forEach.call(document.querySelectorAll('.fx-arrows'), function(box){
    var head = box.closest('.gal-head'); if (!head) return;
    var row = head.parentNode.querySelector('.swipe'); if (!row) return;
    var prev = box.querySelector('[data-fx-prev]'), next = box.querySelector('[data-fx-next]');
    function upd(){ var max = row.scrollWidth - row.clientWidth - 2; prev.disabled = row.scrollLeft <= 2; next.disabled = row.scrollLeft >= max; }
    function go(d){ row.scrollBy({left: d * Math.max(240, row.clientWidth * 0.85), behavior: 'smooth'}); }
    prev.addEventListener('click', function(){ go(-1); });
    next.addEventListener('click', function(){ go(1); });
    row.addEventListener('scroll', upd, {passive: true});
    window.addEventListener('resize', upd);
    window.addEventListener('load', upd);
    setTimeout(upd, 120); upd();
  });
})();
</script>'''


# ---------------------------------------------------------------- both pages
def curl(s):
    return re.sub(r"\b(Audrey|Gatsby|Blushy)'s\b", r'\1’s', s)


def phones(s):
    return re.sub(r'\+1 (\d{3}) (\d{3}-\d{4})', r'+1 (\1) \2', s)


def common(t):
    t = re.sub(r'<style id="fix-home-stay-css">.*?</style>', '', t, flags=re.S)
    t = t.replace('</head>', CSS + '</head>', 1)
    t = re.sub(r'<script id="fix-home-stay-js">.*?</script>\n?', '', t, flags=re.S)
    t = t.replace('</body>', JS + '\n</body>', 1)
    # names with curly apostrophes, phone numbers in the full international format (text only, never code or attributes)
    t = text_nodes(t, curl, 'curly apostrophes in names')
    t = text_nodes(t, phones, 'phones +1 (xxx) xxx-xxxx')
    # A8/A27: a shorter title for the home page (also in the page map the scripts read)
    t = rep(t, 'Negril FootePrints Hotel | Boutique Beachfront Hotel on Seven Mile Beach, Jamaica',
            'Negril FootePrints Hotel | Boutique Hotel on Seven Mile Beach', 'home title')
    # Why book with us
    t = rep(t, '<b>Rooms only we sell</b>', '<b>Rooms you’ll only find here</b>', 'why: rooms only here')
    t = rex(t, r'A boutique hotel, not an all-inclusive: add the (<a [^>]*>All-Inclusive Plan</a>) to have everything covered\.',
            r'A boutique hotel, not an all-inclusive resort. Add the \1 if you’d like everything covered.',
            'why: not an all-inclusive resort', done='not an all-inclusive resort. Add the')
    # FAQ: the full name of the hotel in the question
    t = rep(t, '<span>Is FootePrints all-inclusive?</span>', '<span>Is Negril FootePrints Hotel all-inclusive?</span>', 'faq: full hotel name')
    # one map link (the hotel's own card on Google Maps), the Instagram link in the video window is never empty
    t = rex(t, r'<a class="c-map-link" href="https://www\.google\.com/maps/search/[^"]*"', f'<a class="c-map-link" href="{MAPS}"',
            'map link -> the hotel card', done=f'<a class="c-map-link" href="{MAPS}"')
    t = rep(t, '<a class="reel-ig" target="_blank" rel="noopener" href="/">', f'<a class="reel-ig" target="_blank" rel="noopener" href="{IG}">', 'Open on Instagram link')
    t = rep(t, '>TripAdvisor<', '>Tripadvisor<', 'Tripadvisor spelling', required=False)
    # each "Read full review" link says whose review it is (screen readers)
    def who(m):
        if 'aria-label=' in m.group(3): return m.group(0)
        return f'{m.group(1)}{m.group(2)}{m.group(3)} aria-label="Read the full review by {m.group(2)} on Google">'
    t2 = re.sub(r'(<figcaption><b>)([^<]+)(</b><span>Google · [^<]*</span></figcaption><a class="src" [^>]*?)>', who, t)
    if t2 != t: log.append('    review links: names for screen readers'); t = t2
    # room windows (they open from the room cards): the same wording as on the cards
    t = rep(t, '>Request these dates</button>', '>Request this room</button>', 'button: Request this room')
    t = rep(t, 'use <b>Request these dates</b> on the room', 'use <b>Request this room</b> on the room', 'dates window: Request this room')
    t = rep(t, 'Two Deluxe Junior Suites with a king bed, and one Deluxe Hotel Suite, the only room at FootePrints with a bathtub. It also has a large private balcony.',
            'Two Deluxe Junior Suites with a king bed, and one Deluxe Hotel Suite. The Deluxe Hotel Suite is the only room at the hotel with a bathtub, and it has a large balcony.',
            'Deluxe window text')
    t = rep(t, '<span>Large private balcony in the Deluxe Hotel Suite</span>', '<span>Large balcony in the Deluxe Hotel Suite</span>', 'Deluxe window: balcony')
    t = rep(t, 'and the US$1 per night Jamaica accommodation tax', 'and US$1 per room per night Jamaica accommodation tax', 'US$1 per room per night')
    return t


# ---------------------------------------------------------------- home
BONFIRE = ('<div class="on-card fx-bonfire"><img src="/img/on-bonfire.webp" alt="A bonfire on Seven Mile Beach at night" loading="lazy" decoding="async">'
           '<span class="on-txt"><span class="when">Every Saturday · 7 PM</span><span class="what">Saturday bonfire on the beach</span>'
           '<span class="who">A fire on the sand every Saturday evening, for hotel guests and visitors.</span>'
           '<span class="on-x">Free for everyone</span></span></div><!--/fx-bonfire-->\n  ')
HOME_LOCAL = ('<p class="fx-local"><b>Live in Jamaica?</b> 10% off the room with our local rate. '
              f'<a href="#local-code" data-local-open data-umami-event="bd-local-code">Send me the local code</a></p><!--/fx-local-->')


def home(t):
    # duplicate canonical link
    c = '<link rel="canonical" href="https://negrilfooteprints.com/">'
    if t.count(c) > 1:
        a = t.find(c) + len(c)
        t = t[:a] + t[a:].replace(c + '\n', '').replace(c, ''); log.append('    second canonical link removed')
    # A6: the line under the hero button links to the pages it names (the Day Pass price stays: Karina's phone hero, 16 Dec)
    t = rep(t, '<p class="strip-sub">Day Pass <b>$30</b> per adult<span class="sep" aria-hidden="true"> · </span><span class="ss-b">Restaurants &amp; spa open to everyone</span></p>',
            '<p class="strip-sub"><a href="/day-pass/" data-umami-event="hero-daypass">Day Pass</a> <b>$30</b> per adult<span class="sep" aria-hidden="true"> · </span>'
            '<span class="ss-b"><a href="/dining/" data-umami-event="hero-dining">Restaurants</a> &amp; <a href="/spa/" data-umami-event="hero-spa">spa</a> open to everyone</span></p>',
            'hero line: links')
    # A7: how much the taxes are (home_edits.py rewrites this line; put back here)
    t = rep(t, '<span>Continental breakfast included · plus taxes</span>', '<span>Continental breakfast included · plus 25% taxes and service</span>', 'hero pill: plus 25% taxes and service')
    # A9: the local rate in Why book with us
    t, had = block(t, '<p class="fx-local">', '<!--/fx-local-->', HOME_LOCAL, 'why: local rate')
    if not had:
        t = rex(t, r'(</ul>)(<a class="btn btn-main" href="/stay/#rooms" data-umami-event="bd-rooms">)', lambda m: m.group(1) + HOME_LOCAL + m.group(2), 'why: local rate')
    # A14: Tripadvisor rank from the passport instead of the number of reviews
    t = rep(t, '<span>TripAdvisor · 50 reviews</span>', '<span>Tripadvisor · #2 of 52 B&amp;Bs and inns in Negril</span>', 'ratings: Tripadvisor #2 of 52')
    # A13 / A12: arrows for the reviews and the gallery on a laptop
    t = rex(t, r'(<span class="count dark-count" aria-live="polite">[^<]*</span>)(</div>\s*<div class="swipe rev-row")', lambda m: m.group(1) + arrows('reviews') + m.group(2),
            'reviews: arrows', done='aria-label="Previous reviews"')
    t = rex(t, r'(<h2 class="label" id="gal-h">A look around</h2><span class="count" aria-live="polite">[^<]*</span>)(</div>)', lambda m: m.group(1) + arrows('photos') + m.group(2),
            'gallery: arrows', done='aria-label="Previous photos"')
    # A4: Tripadvisor first, Google stays
    if '<div class="fx-rev-links">' not in t:
        t = rex(t, r'<a class="act on-dark-act" href="https://maps\.google\.com/\?cid=14330021778143336711"[^>]*data-umami-event="google-all">.*?</a>',
                lambda m: ('<div class="fx-rev-links"><a class="act on-dark-act" href="' + TRIP + '" target="_blank" rel="noopener" data-umami-event="tripadvisor-all">'
                           'Read reviews on Tripadvisor ' + ARROW + '</a>' + m.group(0) + '</div>'), 'reviews: Tripadvisor link before Google')
    # A10: the Saturday bonfire in What's on (home_edits.py rewrites the cards; put back here)
    t, had = block(t, '<div class="on-card fx-bonfire">', '<!--/fx-bonfire-->\n  ', BONFIRE, 'what’s on: Saturday bonfire')
    if not had:
        t = rex(t, r'(data-umami-event="whatson-soundscape">Join the early list</a></div>\n  )(</div>\n</section>)', lambda m: m.group(1) + BONFIRE + m.group(2), 'what’s on: Saturday bonfire')
    # A26: the pool rule in plain words
    t = rep(t, '<span>children supervised</span>', '<span class="fx-wrap">children must be with an adult</span>', 'pool: children must be with an adult')
    # A16: who Doctor Bird is
    t = rep(t, '<button type="button" class="btn btn-line" data-bird-open>Ask Doctor Bird</button>',
            '<button type="button" class="btn btn-line" data-bird-open>Ask Doctor Bird, our website assistant</button>', 'Doctor Bird: our website assistant')
    # A15: contacts: email first, then phones, WhatsApp last (home_edits.py rewrites the block; put back here)
    a = t.find('<div class="ct">'); b = t.find('<div class="c-map">', a)
    if a < 0 or b < 0:
        log.append('    !! NOT FOUND: contacts block')
    else:
        ct = old = t[a:b]
        p = ct.find('  <div class="ct-g"><h3 class="ct-h">Phone and WhatsApp</h3>'); e = ct.find('  <div class="ct-g"><h3 class="ct-h">Email</h3>'); d = ct.find('  <div class="ct-g"><h3 class="ct-h">Address</h3>')
        if min(p, e, d) < 0:
            log.append('    !! NOT FOUND: contacts groups')
        else:
            if p < e < d:
                ct = ct[:p] + ct[e:d] + ct[p:e] + ct[d:]
            lines = ct.split('\n')
            w = [i for i, l in enumerate(lines) if 'data-umami-event="whatsapp-contacts"' in l]
            j = [i for i, l in enumerate(lines) if 'data-umami-event="phone-jm"' in l]
            if len(w) == 1 and len(j) == 1 and w[0] < j[0]:
                lines.insert(j[0], lines.pop(w[0]))
            ct = '\n'.join(lines)
            ct = ct.replace('WhatsApp</span>', 'WhatsApp · for quick questions</span>') if 'WhatsApp · for quick questions</span>' not in ct else ct
            ct = re.sub(r'(data-umami-event="phone-[23]">)(876 \d{3}-\d{4})', lambda m: m.group(1) + '+1 (' + m.group(2)[:3] + ')' + m.group(2)[3:], ct)
            if ct != old:
                t = t[:a] + ct + t[b:]; log.append('    contacts: email first, WhatsApp last, full numbers')
    return t


# ---------------------------------------------------------------- stay
ROOMS_NOTE = '<p class="fx-rooms-note">Prices are per room, per night, for two adults, with continental breakfast included. Book online, or request any room.</p><!--/fx-rooms-note-->'
CMP = ('<div class="cmp-cta fx-top"><div><b>Not sure which room?</b><span>See every room side by side for your dates, taxes included.</span></div>'
       '<button class="btn btn-main" data-cmp="" data-umami-event="room-compare-open" type="button">Compare rooms</button></div><!--/fx-cmp-->')
TAX = '<span class="fx-tax">for two, continental breakfast included · plus 25% taxes and service</span>'
LOCAL = ('<div class="local-note fx-local"><h3>Live in Jamaica? 10% off the room</h3><ol>'
         '<li><span><b>Booking online:</b> <a href="#local-code" data-local-open data-umami-event="st-local-code">get your local code by email</a>.</span></li>'
         '<li><span><b>Requesting a room:</b> tick “I live in Jamaica” in the request.</span></li></ol>'
         '<p>Bring a Jamaican ID or proof of residence to check-in. Not valid 24 December – 2 January or on Jamaican public holidays.</p></div><!--/fx-local-->')
DINNER_TILE = ('<a class="fx-candle" href="/celebrations/#ev-dinner" data-umami-event="stay-to-candlelight"><img src="/img/g08.webp" alt="" loading="lazy" decoding="async">'
               '<span class="mi-t"><span class="t">Candlelight dinner on the beach ' + ARROW + '</span><span class="m">A private table on the sand or on the Skywalk</span></span></a><!--/fx-candle-->')


def qa(n, q, body, links=''):
    return (f'<details class="qa" data-umami-event="st-faq-{n}"><summary><span>{q}</span><span aria-hidden="true" class="pm"></span></summary>'
            f'<div class="ans">{body}' + (f'<div class="qa-links">{links}</div>' if links else '') + '</div></details>')


NEW_QA = ('<!--fx-qa-->'
          + qa(9, 'Is there a hair dryer or an iron in the room?',
               '<p>Not in the rooms yet. A <strong>hair dryer</strong> and a <strong>steamer</strong> are available from the front desk: just ask.</p>'
               '<p>Every room has Wi-Fi, air conditioning, a smart TV, a safe and a minibar.</p>') + '\n'
          + qa(10, 'Can we book several rooms, or the whole hotel?',
               '<p>Yes. For a group we can set up a <strong>group block</strong>, where each guest books and pays for their own room with a group code, '
               'or your group can take <strong>all 32 rooms</strong>.</p>',
               f'<a class="act" href="/retreats/" data-umami-event="st-faq-link-10-0">Retreats and groups {ARROW}</a>') + '\n'
          + '<!--/fx-qa-->')
ASK = ('<div class="dp-ask fx-ask"><div class="ask-t"><b>Stayed with us?</b><span>A few words on Google help the next guest find us. Thank you.</span></div>'
       '<a class="btn btn-line" href="https://search.google.com/local/writereview?placeid=ChIJZ5RYDQAN2Y4RB1nYLeJ23sY" target="_blank" rel="noopener" '
       'data-umami-event="st-reviews-review-ask">Leave us a review on Google</a></div><!--/fx-ask-->')


def stay(t):
    # S28: description without "32 suites" and with the full hotel name (no price here: the rate changes with the season)
    new_d = 'Rooms and suites on Seven Mile Beach, Negril, with continental breakfast included. Oceanfront, Pool Walk-out and Deluxe rooms are bookable only with Negril FootePrints Hotel.'
    t = rep(t, '32 suites on Seven Mile Beach in Negril, with continental breakfast included: ocean views, pool walk-out and oceanfront rooms. Book direct with FootePrints.', new_d, 'description')
    # S26: the sea is close to every room, but not every room hears it
    t = rep(t, 'close enough that the sea is the first thing you hear.', 'close enough that the sea is never more than a few steps away.', 'hero: a few steps away')

    # S2: the rooms come right after the first screen; Why book with us follows them; the second "See the rooms" button goes (the hero has one)
    if '<div class="st-why">' in t:
        m = re.search(r'<div class="st-why">(<div class="wrap sec-body dp-top">)(<div class="bd bd-in">.*?</ul></div>)<div class="cta">.*?</div></div></div>(?=<style>#rooms\.band\.dark)', t, flags=re.S)
        if not m:
            log.append('    !! NOT FOUND: Why book with us block')
        else:
            why = '<div class="st-why fx-why">' + m.group(1) + m.group(2) + '</div></div><!--/fx-why-->'
            t = t[:m.start()] + t[m.end():]
            anchor = '<section class="band" id="st-included"'
            if anchor not in t: log.append('    !! NOT FOUND: All-Inclusive Plan section (for Why book with us)')
            else: t = t.replace(anchor, why + anchor, 1); log.append('    Why book with us: moved after the rooms')
    elif '<div class="st-why fx-why">' not in t:
        log.append('    !! NOT FOUND: Why book with us block')
    # S25: what the prices are, above the cards
    t, had = block(t, '<p class="fx-rooms-note">', '<!--/fx-rooms-note-->', ROOMS_NOTE, 'rooms: price note')
    if not had:
        t = rex(t, r'(<h2 class="label" id="rooms-h">Our rooms</h2>)', lambda m: m.group(1) + ROOMS_NOTE, 'rooms: price note')
    # S12: Compare rooms above the cards
    t, had = block(t, '<div class="cmp-cta fx-top">', '<!--/fx-cmp-->', CMP, 'rooms: compare bar')
    if not had:
        t2, n = re.subn(r'<div class="cmp-cta"><div><b>Not sure which room\?</b>.*?</button></div>', '', t, count=1, flags=re.S)
        if not n or '<div class="rooms">' not in t2: log.append('    !! NOT FOUND: Compare rooms bar')
        else: t = t2.replace('<div class="rooms">', CMP + '<div class="rooms">', 1); log.append('    rooms: compare bar moved above the cards')
    # S8: what the price covers and the taxes, next to every price
    n0 = t.count(TAX)
    t = t.replace(TAX, '')
    t = re.sub(r'(<div class="rc-row"><p class="rc-price">(?:(?!</p>).)*</p>)(</div>)', lambda m: m.group(1) + TAX + m.group(2), t, flags=re.S)
    if t.count(TAX) != 5: log.append(f'    !! tax line: {t.count(TAX)} cards, expected 5')
    elif n0 != 5: log.append('    room cards: taxes next to the price: 5')
    # S10: the Deluxe card, only what the passport says
    t = rep(t, 'Two Deluxe Junior Suites and one Deluxe Hotel Suite, the only room at FootePrints with a bathtub. It also has a large private balcony.',
            'Two Deluxe Junior Suites, and one Deluxe Hotel Suite: the only room at the hotel with a bathtub and a large balcony.', 'Deluxe card text')
    t = rep(t, '<span>One with a bathtub</span>', '<span>Bathtub in the Deluxe Hotel Suite</span>', 'Deluxe chip')
    t = rep(t, 'has a large private one. For other rooms', 'has a large one. For other rooms', 'faq: balcony')
    # S13: the local rate as a card (home_edits.py only warns once this is in place)
    t, had = block(t, '<div class="local-note fx-local">', '<!--/fx-local-->', LOCAL, 'rooms: local rate card')
    if not had:
        t = rex(t, r'<p class="local-note">.*?</p>', lambda m: LOCAL, 'rooms: local rate card')
    # S17: the plan, as the passport has it, and how to add it
    t = rep(t, '<li><span>Children 3 and under</span><span>Free</span></li>', '<li><span>Children 3 and under</span><span>Free with two adults on the plan</span></li>', 'plan: children 3 and under')
    t = rep(t, 'Add the plan in your room request to see the total for your stay.',
            'Booking online? Add the plan as an extra when you book. Requesting a room? Tick it in the request to see the total for your stay.', 'plan: how to add it')
    t = rep(t, '<p class="gk-note">The plan is optional. Under 4 free.</p>', '<p class="gk-note">The plan is optional. Children 3 and under are free with two adults on the plan.</p>', 'good to know: plan note')
    # S7: reviews: arrows on a laptop
    t = rex(t, r'(<span class="count dark-count" aria-live="polite">[^<]*</span>)(</div><div class="swipe rev-row")', lambda m: m.group(1) + arrows('reviews') + m.group(2),
            'reviews: arrows', done='aria-label="Previous reviews"')
    # S18: the review request moves from the reviews to the end of the page
    t, had = block(t, '<div class="dp-ask fx-ask">', '<!--/fx-ask-->', ASK, 'review request')
    if not had:
        t2, n = re.subn(r'<div class="dp-ask"><div class="ask-t"><b>Stayed with us\?</b>.*?</a></div>', '', t, count=1, flags=re.S)
        m = re.search(r'(<section class="band" id="st-contacts".*?<div class="c-map">.*?</a></div>)', t2, flags=re.S)
        if not n or not m: log.append('    !! NOT FOUND: review request / contacts map')
        else: t = t2[:m.end()] + ASK + t2[m.end():]; log.append('    review request: moved after the contacts')
    # FAQ
    t = rep(t, 'Each room above shows its price per night.</p><p><strong>Children 0–12 stay at no extra charge.</strong> Most rooms take <strong>2 adults and 1 child</strong>. Rooms with <strong>two double beds</strong> (Hotel Suite Double, Ocean View Double and Pool Walk-out Double) take <strong>2 adults and 2 children</strong>. A third adult (13 and over) is <strong>$25 per night</strong>, taxes included.</p>',
            'Each room above shows its price per night.</p><p><strong>Children 0–12 stay at no extra charge.</strong> Most rooms take <strong>2 adults and 1 child</strong>. Rooms with <strong>two double beds</strong> (Hotel Suite Double, Ocean View Double and Pool Walk-out Double) take <strong>2 adults and 2 children</strong>. A third adult (13 and over) is <strong>$25 per night</strong>, taxes included. We have cribs, but no extra beds.</p>',
            'faq: cribs, no extra beds')
    t = rep(t, '<strong>$120 until 6 PM</strong>, available when the hotel isn’t fully booked', '<strong>$120 until 6 PM</strong>, taxes included, when the hotel isn’t fully booked', 'faq: late check-out, taxes included')
    t = rep(t, '<p>We’re a <strong>cashless property</strong>, so please bring a card, and hotel guests have a <strong>$200 card pre-authorisation</strong> at check-in.</p>',
            '<p>We’re a <strong>cashless property</strong>: cards, Apple Pay and Google Pay. Paying in Jamaican dollars by card works at <strong>J$160 = US$1</strong>. '
            'Hotel guests have a <strong>$200 card pre-authorisation</strong> at check-in, released within 24 hours of check-out.</p>', 'faq: paying, J$160 = US$1')
    t = rep(t, 'Tap <strong>Request these dates</strong> on the room', 'Tap <strong>Request this room</strong> on the room', 'faq: Request this room')
    t = rex(t, r'<p>Yes, a private car from <strong>Montego Bay airport</strong>, taxes included: <strong>\$125 one way</strong> or <strong>\$250 round trip</strong>, for up to four people\. Add it to your room request, or email us for a bigger group or a transfer from Kingston\.</p><div class="qa-links"><a class="act" data-umami-event="st-faq-link-6-0" href="mailto:reservations@negrilfooteprints\.com">Email reservations (<svg.*?</svg>)</a></div>',
            lambda m: ('<p><strong>Yes.</strong> A <strong>private car from Montego Bay airport (MBJ)</strong>, about 1 hour 30 minutes away: <strong>$125 one way</strong> or <strong>$250 round trip</strong> for 1–4 people, taxes included.</p>'
                       '<p>Add it when you book your room online or in your room request. For more than 4 people, please email us.</p>'
                       '<div class="qa-links"><a class="act" data-umami-event="st-faq-link-6-0" href="/airport-transfer/">Airport transfer ' + m.group(1) + '</a></div>'),
            'faq: airport transfer', done='data-umami-event="st-faq-link-6-0" href="/airport-transfer/"')
    # S19: two new questions, from the passport (cancellation and payment timing are not confirmed: not added)
    t, had = block(t, '<!--fx-qa-->', '<!--/fx-qa-->', NEW_QA, 'faq: hair dryer, several rooms')
    if not had:
        t = rex(t, r'(<details class="qa" data-umami-event="st-faq-8">)', lambda m: NEW_QA + m.group(1), 'faq: hair dryer, several rooms')
    # Good to know
    t = rep(t, '<p class="gk-note">Late check-out only if a room is free that day.</p>', '<p class="gk-note">Late check-out depends on availability that day.</p>', 'good to know: late check-out')
    t = rep(t, '<dd>10% tax, 15% service</dd>', '<dd>10% government tax, 15% service charge</dd>', 'good to know: taxes')
    t = rep(t, '<p class="gk-note">Plus the Jamaica accommodation tax, US$1 per night. All prices in US dollars (USD).</p>',
            '<p class="gk-note">Plus the Jamaica accommodation tax, US$1 per room per night. All prices in US dollars (USD). Paying in Jamaican dollars by card works at J$160 = US$1.</p>', 'good to know: paying')
    t = rep(t, '<p class="gk-note">Taxes included. Add it to your room request. Norman Manley Boulevard, Seven Mile Beach, Negril.</p>',
            '<p class="gk-note">Taxes included. Add it when you book online or in your room request. Norman Manley Boulevard, Seven Mile Beach, Negril.</p>', 'good to know: transfer')
    t = rep(t, '<div><dt>Restaurants</dt><dd>No room needed</dd></div>', '<div><dt>Restaurants</dt><dd>Hotel guests and walk-in visitors</dd></div>', 'good to know: restaurants')
    # S16: Gatsby's is indoors: its own photo; the dinner on the sand is a candlelight dinner
    t = rep(t, '<a href="/dining/" data-umami-event="stay-to-dining"><img src="/img/g08.webp" alt=""', '<a href="/dining/" data-umami-event="stay-to-dining"><img src="/img/home-dining.webp" alt=""', 'make more of it: Gatsby’s photo')
    t, had = block(t, '<a class="fx-candle"', '<!--/fx-candle-->', DINNER_TILE, 'make more of it: candlelight dinner')
    if not had:
        t = rex(t, r'(<div class="more-img"><a href="/dining/" data-umami-event="stay-to-dining">.*?</a>)', lambda m: m.group(1) + DINNER_TILE, 'make more of it: candlelight dinner')
    # S27: local numbers in full
    t = rex(t, r'<span class="cm-p">\+1 </span>(876) (\d{3}-\d{4})', r'+1 (\1) \2', 'contacts: local numbers in full', done='>+1 (876) 601-0028</a>')
    return t


def main():
    for rel, fn in (('index.html', home), ('stay/index.html', stay)):
        p = PUB / rel
        old = p.read_text(encoding='utf-8')
        log.append(rel)
        new = fn(common(old))
        if new != old:
            p.write_text(new, encoding='utf-8'); log.append('    written')
        else:
            log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
