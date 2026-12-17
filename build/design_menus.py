#!/usr/bin/env python3
"""The five restaurant menu pages (/dining/breakfast|lunch|dinner|drinks|kids/): the design chosen by Karina and Ramoy
on 16-17 Dec 2026 (choice file, items 12-14, and the notes.md of the menu mock-ups for Lunch and Drinks).

  Dinner    variant A whole, "Evening at Gatsby's": the only dark menu (Deep Ocean), the family line, three facts,
            a "Jamaican classics" block; on a laptop "My order" is a panel on the right (as in variant C).
  Breakfast A1 first screen (the table) + "Staying with us? / Not staying with us?" (B) + "Included with your room"
            with tick marks (C) + photos between the sections (B).
  Kids      B1 colouring-page first screen, B2 "A little bonus" with crayons, A3 the explorer's map, B3 ticket cards,
            B4 sides, B5 sweet treats and healthy choice, B6 kids' drinks, B7 the "My order" bar.
  Lunch     the day version of Breakfast: Sand waves, a strip of three photos.
  Drinks    light, with a warm "Happy hour, 4 - 6 PM" card (the drinks that carry the 2-for-1 mark on the page)
            and the Footesie picked out as the signature cocktail.

RUN ORDER: ... -> menu_sync.py -> design_menus.py   (this script is the last one on the menu pages).
It never touches a dish: names, descriptions, prices, dietary marks and the data-add / data-p / data-m / data-k
attributes are menu_sync.py's (make_kids.py's on the kids page). Dishes shown a second time ("Jamaican classics")
are copied from the page itself at build time, so they cannot drift from the menu.

How it stays re-runnable: everything this script adds sits between <!--dm--> and <!--/dm--> and is taken out first;
the two things it moves or changes in place (the kids "A little bonus" block, the kids <h1>) are put back first.
So: menu_sync -> design_menus -> menu_sync -> design_menus gives the same bytes, and so does design_menus twice.
make_kids.py builds the kids page from the lunch page: everything added to the lunch view outside its header and
its dishes avoids the word it checks for.
Usage: python3 build/design_menus.py
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public'
PAGES = ['breakfast', 'lunch', 'dinner', 'drinks', 'kids']
VIEW = '<section class="view has-bar menu-view" id="view-menu-'
SHEET = '<dialog class="sheet spa-sheet" id="ord-sheet"'
O, C = '<!--dm-->', '<!--/dm-->'
log = []


def note(m): log.append(m)
def miss(page, what): log.append(f'  !! NOT FOUND ({page}): {what}')
def mk(x): return O + x + C


FONT = ('<link id="design_menus-font" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap" rel="stylesheet">\n')


def ic(d, s=24, vb=24, sw='1.6'):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 {vb} {vb}" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>')


ARROW = ic('<path d="M5 12h14M13 6l6 6-6 6"/>', 16)
DOWN = ic('<path d="M12 5v14M6 13l6 6 6-6"/>', 16)
# line drawings, brand style (stroke 1.6, Seafoam Ink); no drawn people
D_TURTLE = ('<ellipse cx="12" cy="12.5" rx="5.6" ry="6.6"/><circle cx="12" cy="3.9" r="1.9"/><path d="M7.4 8.6C5.5 6.2 3.6 5.6 2.6 6.4c.6 1.8 2 3 4.2 3.6'
            'M16.6 8.6c1.9-2.4 3.8-3 4.8-2.2-.6 1.8-2 3-4.2 3.600M7.8 16.800c-1.700.6-2.800 1.800-2.800 3 1.300.3 2.800-.3 3.900-1.600M16.200 16.800c1.700.6 2.800 1.800 2.800 3'
            '-1.300.3-2.800-.3-3.900-1.600M12 19.100v2"/><path d="M12 9l2.800 1.700v3.400L12 15.800l-2.800-1.700v-3.400z"/>')
D_KAYAK = ('<path d="M2 14.5c4.500-2.700 15.500-2.700 20 0-4.500 2.700-15.500 2.700-20 0z"/><ellipse cx="12" cy="14.5" rx="2.6" ry="1.1"/><path d="M8.500 4.500l7 16"/>'
           '<path d="M8.500 4.500c-1.300-.6-2.400.2-2 1.600.3 1.100 1.600 1.800 2.900 1.500M15.500 20.500c1.300.6 2.400-.2 2-1.600-.3-1.100-1.600-1.800-2.900-1.500"/>')
D_SHELL = ('<path d="M12 3.500C6.500 3.500 3 8 3 12.500c0 2 1 3.600 3 4.500l3 1.200v2.300h6v-2.300l3-1.200c2-.9 3-2.500 3-4.500 0-4.500-3.500-9-9-9z"/>'
           '<path d="M12 3.500v14.700M7.600 5l2.600 13M16.400 5l-2.600 13M4 9.800l5 8.200M20 9.800l-5 8.200"/>')
D_BIRD = ('<path d="M30.500 13.500l9.500-4"/><circle cx="27" cy="15" r="4"/><path d="M23.300 16.500C19 19 16.500 24 16 30"/><path d="M30.500 17.500C31 24 26 30 16 30"/>'
          '<path d="M22.500 19.500C18 13 12 9.500 4 9c3 5.500 8 10.500 15.500 13.500"/><path d="M16 30C14 36 10.500 41 5 44M16 30c-.5 6.500.5 11 3 15"/><path d="M26.300 14.400h.1"/>')
D_CRAYON = '<path d="M4 20l1-4.500L16 4.500l3.500 3.500L8.500 19z"/><path d="M13.500 7l3.500 3.500M5 15.500L8.500 19"/>'
D_CUP = '<path d="M7 4h10l-1.200 16H8.200z"/><path d="M6 8h12M14 4l2-2.500"/>'
D_SWING = '<path d="M4 4h16M8 4v11M16 4v11M6 15h12"/>'
D_POOL = ('<path d="M8 13V6a2 2 0 0 1 2-2M14 13V6a2 2 0 0 1 2-2M8 7.500h6M8 10.500h6"/>'
          '<path d="M3 16.500c1.500-1.200 3-1.200 4.500 0s3 1.200 4.500 0 3-1.200 4.500 0 3 1.200 4.500 0M3 20c1.500-1.200 3-1.200 4.500 0s3 1.200 4.500 0 3-1.200 4.500 0 3 1.200 4.500 0"/>')
D_BEACH = ('<circle cx="12" cy="8" r="3.200"/><path d="M12 1.800v1.200M5.800 8H4.600M19.400 8h-1.200M7.600 3.600l.8.8M16.400 3.600l-.8.8"/>'
           '<path d="M3 16.500c1.500-1.200 3-1.200 4.500 0s3 1.200 4.500 0 3-1.200 4.500 0 3 1.200 4.500 0M3 20c1.500-1.200 3-1.200 4.500 0s3 1.200 4.500 0 3-1.200 4.500 0 3 1.200 4.500 0"/>')
D_DICE = '<rect x="4" y="4" width="16" height="16" rx="3.500"/><path d="M8.500 8.500h.01M15.500 8.500h.01M12 12h.01M8.500 15.500h.01M15.500 15.500h.01" stroke-width="2.400"/>'
D_FORK = '<path d="M7 3v7a2 2 0 0 0 2 2v9M5 3v5M9 3v5M11 3v5a2 2 0 0 1-2 2M17 21v-8M17 13c-2 0-3-2-3-5s1.500-5 3-5z"/>'
D_SNOW = '<path d="M12 3v18M4.200 7.500l15.600 9M19.800 7.500l-15.600 9M9.500 4.500L12 7l2.500-2.500M9.500 19.500L12 17l2.500 2.500"/>'
D_SHIRT = '<path d="M8.500 4L4 6.500l1.800 3.700L8 9.200V20h8V9.200l2.200 1L20 6.500 15.500 4c-.6 1.400-1.900 2.200-3.500 2.200S9.100 5.400 8.500 4z"/>'
WAVE = ('<svg class="dm-wv" viewBox="0 0 400 18" preserveAspectRatio="none" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M0 9c10-8 20-8 30 0s20 8 30 0 20-8 30 0 20 8 30 0 20-8 30 0 20 8 30 0 20-8 30 0 20 8 30 0 20-8 30 0 20 8 30 0 20-8 30 0 20 8 30 0 20-8 30 0 10 4 10 4" '
        'vector-effect="non-scaling-stroke"/></svg>')
TICK = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230a2c32' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.500 4.500L19 7.500'/%3E%3C/svg%3E\")"


def img(src, alt, w, h, cls='', eager=False):
    return (f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="/img/{src}" alt="{alt}" width="{w}" height="{h}" '
            + ('fetchpriority="high" decoding="async">' if eager else 'loading="lazy" decoding="async">'))


# ---------------------------------------------------------------- CSS
CSS_COMMON = '''
/* menu pages: the chosen design (design_menus.py, 17 Dec 2026). Everything is scoped to .menu-view */
.menu-view h1 em, .menu-view .dm-h em, .menu-view .dm-h2 em{font-style:italic; font-weight:300}
.menu-view .dm-eb{margin:0; font:600 11.5px/1.3 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam-ink)}
.menu-view .dm-h{margin:0; font-family:var(--display); font-weight:360; font-size:26px; line-height:1.15; letter-spacing:-.012em; color:var(--ink)}
.menu-view a:focus-visible, .menu-view button:focus-visible{outline:3px solid var(--seafoam); outline-offset:2px}
/* the five tabs: words with a Seafoam underline */
.menu-view .mtop{gap:14px; padding-top:6px}
.menu-view .mseg{display:flex; justify-content:center; gap:2px; padding:0; background:none; border-radius:0}
.menu-view .mseg-a{min-height:44px; padding:0 9px; border-radius:0; border-bottom:2px solid transparent; background:none; box-shadow:none; font-weight:500; font-size:14.5px; color:var(--ink-soft)}
.menu-view .mseg-a.is-on{background:none; box-shadow:none; color:var(--ink); font-weight:600; border-bottom-color:var(--seafoam)}
@media (max-width:359px){ .menu-view .mseg-a{padding:0 6px; font-size:13.5px} }
@media (min-width:900px){ .menu-view .mseg{gap:14px} .menu-view .mseg-a{font-size:16px; padding:0 14px} }
/* first screen */
.menu-view .mhead{gap:0; padding-top:8px}
.menu-view .mhead .mh-where{order:-1; margin:0 0 10px; font-size:11.5px; letter-spacing:.2em}
.menu-view .mhead h1{font-weight:360; letter-spacing:-.012em; font-size:clamp(38px,10.6vw,54px); line-height:1.06}
.menu-view .mhead h1::after{content:""; display:block; width:44px; height:2px; margin-top:16px; background:var(--seafoam)}
.menu-view .mhead .mh-when{margin-top:14px; font-size:16px; line-height:1.4}
.menu-view .mhead .mh-intro{margin-top:8px; font-size:15.5px}
.menu-view .mhead .mh-hint{margin-top:22px; padding:0; background:none; border-radius:0; font-size:14px; line-height:1.5; color:var(--ink-soft)}
.menu-view .mhead .mh-hint b{color:var(--ink)}
/* section chips */
.menu-view .chips .scroller{padding:10px 18px}
.menu-view .chips .chip{display:inline-flex; align-items:center; min-height:44px; padding:0 16px; font-size:14px; font-weight:500; background:#fff; border-color:rgba(22,52,58,.18); color:var(--ink); text-decoration:none}
.menu-view .chips .chip.is-on{background:var(--ocean-deep); border-color:var(--ocean-deep); color:#fff}
/* sections and dishes: one calm list, the name in Fraunces, the price and the + on the right */
.menu-view .menu-body{gap:44px; padding-top:30px}
.menu-view .menu-group h2, .menu-view .dm-h2{display:flex; align-items:center; gap:14px; margin:0; padding-bottom:0; border-bottom:0; font-family:var(--display); font-weight:360; font-size:30px; line-height:1.1; letter-spacing:-.012em; color:var(--ink)}
.menu-view .menu-group h2::after, .menu-view .dm-h2::after{content:""; flex:1; height:1px; background:var(--line)}
.menu-view .menu-sub{font-size:14px; line-height:1.5}
.menu-view .mts{grid-template-columns:minmax(0,1fr); gap:0; margin-top:6px}
.menu-view .mt{border:0; border-bottom:1px solid var(--line); border-radius:0; background:none; overflow:visible}
.menu-view .mt .mt-x{display:grid; grid-template-columns:minmax(0,1fr) auto; column-gap:14px; row-gap:4px; align-items:start; align-content:start; padding:16px 0}
.menu-view .mt .d-name{grid-column:1; font-family:var(--display); font-weight:400; font-size:19px; line-height:1.25; letter-spacing:-.005em}
.menu-view .mt .d-desc{grid-column:1; font-size:14.5px; line-height:1.45}
.menu-view .mt .d-lbls{grid-column:1; margin-top:4px}
.menu-view .mt .lb{font-size:11.5px}
.menu-view .mt .mt-b{grid-column:2; grid-row:1 / span 3; align-self:start; display:flex; flex-wrap:wrap; align-items:center; justify-content:flex-end; gap:6px 12px; max-width:116px; margin:0; padding:0}
.menu-view .d-price{font-size:16px}
.menu-view .mt .qty, .menu-view .dish .qty{min-width:44px; height:44px}
.menu-view .mt .q-btn.q-plus, .menu-view .dish .q-btn.q-plus{width:44px; height:44px; font-size:22px; font-weight:400; background:transparent; border-color:var(--seafoam-ink); color:var(--seafoam-ink)}
.menu-view .mt .qty.in, .menu-view .dish .qty.in{min-width:112px; padding:0 4px}
.menu-view .mt .qty.in .q-btn, .menu-view .dish .qty.in .q-btn{width:38px; height:38px; font-size:21px}
/* wine: the glass and the bottle side by side under the name */
.menu-view .mt .mt-x:has(.wv){grid-template-columns:1fr 1fr}
.menu-view .mt .mt-x:has(.wv) .d-name, .menu-view .mt .mt-x:has(.wv) .d-desc{grid-column:1 / -1}
.menu-view .mt .mt-x:has(.wv) .mt-b{grid-column:auto; grid-row:auto; max-width:none; flex-wrap:nowrap; justify-content:flex-start; gap:10px; margin-top:6px; padding:0}
.menu-view .ms-h3{margin-top:22px}
.menu-view .dishes .dish{padding:12px 0}
.menu-view .dishes .dish:last-child{border-bottom:1px solid var(--line)}
.menu-view .dish .d-name{font-family:var(--display); font-weight:400; font-size:18px; letter-spacing:-.005em}
@media (min-width:760px){
  .menu-view .mts{grid-template-columns:repeat(2,minmax(0,1fr)); column-gap:44px}
  .menu-view .dishes{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); column-gap:44px}
  .menu-view .mt .d-name{font-size:20px}
}
/* photos between the sections */
.menu-view .dm-band{display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:0}
.menu-view .dm-band img, .menu-view .dm-wide img{display:block; width:100%; height:100%; object-fit:cover; border-radius:20px; background:var(--sand)}
.menu-view .dm-band img{aspect-ratio:4/5}
.menu-view .dm-wide{margin:0}
.menu-view .dm-wide img{aspect-ratio:16/10}
@media (min-width:760px){ .menu-view .dm-band img{aspect-ratio:5/4} .menu-view .dm-wide img{aspect-ratio:21/9} }
/* the end of the menu */
.menu-view .menu-body > .fine{font-size:13px}
.menu-view .block[data-menu-sync="contact"]{gap:14px; padding:26px 22px; border:0; border-radius:22px; background:var(--sand) url(/img/d-dining-waves-sand.webp) center / cover no-repeat}
.menu-view .block[data-menu-sync="contact"] .ms-q{font-size:15.5px; color:var(--ink)}
.menu-view .block[data-menu-sync="contact"] .ms-book{width:auto; border-radius:999px; display:inline-flex; align-items:center; justify-content:center}
.menu-view .block[data-menu-sync="contact"] .btn-line{background:#fff}
/* "My order" as a panel on the right: laptops only; on phones it stays the bar at the bottom of the screen */
.menu-view .dm-side{display:none}
@media (min-width:1100px){
  .menu-view .mtop, .menu-view .chips .scroller, .menu-view .menu-body{max-width:1120px}
  .menu-view .menu-body{grid-template-columns:minmax(0,1fr) 340px; column-gap:56px; row-gap:0; align-items:start}
  .menu-view .menu-body > *{grid-column:1; min-width:0}
  .menu-view .menu-body > * + *{margin-top:48px}
  .menu-view .menu-body > .dm-side{display:grid; gap:16px; grid-column:2; grid-row:1 / span 30; margin-top:0; position:sticky; top:142px}
  .menu-view .bar.ord-bar{display:none}
  html:has(.view.menu-view:not([hidden])) .bird-fab{display:inline-flex; bottom:calc(16px + env(safe-area-inset-bottom,0px))}
  .menu-view.has-bar footer{padding-bottom:34px}
  body:has(.view.menu-view) .cookie{bottom:16px}
}
.menu-view .dm-ord, .menu-view .dm-tonight{display:grid; gap:12px; padding:22px 22px 24px; border-radius:22px}
.menu-view .dm-ord{background:#fff; border:1px solid var(--line); box-shadow:0 10px 30px rgba(10,44,50,.07)}
.menu-view .dm-ord-h{display:flex; align-items:baseline; justify-content:space-between; gap:10px; padding-bottom:10px; border-bottom:1px solid var(--line)}
.menu-view .dm-ord-n{font-size:13px; color:var(--ink-soft)}
.menu-view .dm-ord-e{margin:0; font-size:14.5px; line-height:1.5; color:var(--ink-soft)}
.menu-view .dm-ord-l ul{list-style:none; margin:0; padding:0}
.menu-view .dm-ord-l li{display:grid; grid-template-columns:auto minmax(0,1fr) auto; gap:8px; padding:8px 0; border-bottom:1px solid var(--line); font-size:14.5px; line-height:1.4}
.menu-view .dm-ord-l li i{font-style:normal; color:var(--ink-soft); font-variant-numeric:tabular-nums}
.menu-view .dm-ord-l li b{font-weight:600; font-variant-numeric:tabular-nums}
.menu-view .dm-ord-s{display:flex; justify-content:space-between; gap:10px; margin:10px 0 0; font-size:14.5px}
.menu-view .dm-ord-s.dm-ord-t{margin-top:4px; font-size:13px; color:var(--ink-soft)}
.menu-view .dm-ord-s.dm-ord-t b{font-weight:600; color:var(--ink)}
.menu-view .dm-ord .btn, .menu-view .dm-tonight .btn{width:100%; border-radius:999px; display:inline-flex; align-items:center; justify-content:center; gap:8px; text-decoration:none}
.menu-view .dm-ord-go{background:var(--ocean-deep); color:#fff; border:0}
.menu-view .dm-ord-go:disabled{opacity:.4; cursor:default}
.menu-view .dm-ord .fine{font-size:12.5px}
.menu-view .dm-tonight{background:var(--sand)}
.menu-view .dm-tonight p{margin:0}
.menu-view .dm-tonight p:not([class]){font-size:14px; line-height:1.5; color:var(--ink-soft)}
.menu-view .dm-grp{padding:0; border:0; background:none; font:inherit; color:inherit; text-decoration:underline; text-underline-offset:2px; cursor:pointer}
/* text links inside a line: a taller tap area without moving the line */
.menu-view .dm-grp, .menu-view .ms-q a, .menu-view .mhead .mh-intro a{display:inline-block; padding:12px 0; margin:-12px 0}
'''

CSS_DINNER = '''
/* Dinner: evening at Gatsby's, the only dark menu */
#view-menu-dinner{background:#0a2c32}
#view-menu-dinner .topbar, #view-menu-dinner .mtop, #view-menu-dinner .chips, #view-menu-dinner .menu-body{--shell:#0a2c32; --ink:#fff; --ink-soft:rgba(255,255,255,.78); --line:rgba(255,255,255,.17); --sand:rgba(255,255,255,.07); color:#fff}
#view-menu-dinner .topbar{background:rgba(10,44,50,.95); border-bottom-color:rgba(255,255,255,.1)}
#view-menu-dinner .topbar .brand img{filter:brightness(0) invert(1)}
#view-menu-dinner .topbar .back, #view-menu-dinner .topbar .mb{color:#fff}
#view-menu-dinner .topbar .ham b{background:#fff}
#view-menu-dinner .mseg-a{color:rgba(255,255,255,.74)}
#view-menu-dinner .mseg-a.is-on{color:#fff}
#view-menu-dinner .mhead .mh-where, #view-menu-dinner .dm-eb{color:var(--seafoam)}
#view-menu-dinner .mhead .mh-intro{display:none}   /* the same three facts stand in the list under the family line */
#view-menu-dinner .dm-cta{display:grid; gap:12px; justify-items:start; margin-top:20px}
#view-menu-dinner .dm-cta .btn{width:auto; min-height:50px; padding:0 26px; border-radius:999px; display:inline-flex; align-items:center; text-decoration:none}
#view-menu-dinner .dm-cta-n{margin:0; max-width:300px; font-size:13px; line-height:1.5; color:rgba(255,255,255,.78)}
#view-menu-dinner .dm-hero-ph{margin:18px -18px 0}
#view-menu-dinner .dm-hero-ph img{display:block; width:100%; height:auto; aspect-ratio:5/4; object-fit:cover;
  -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 22%,#000 76%,transparent 100%); mask-image:linear-gradient(180deg,transparent 0,#000 22%,#000 76%,transparent 100%)}
#view-menu-dinner .dm-story{display:grid; gap:20px; margin-top:6px}
#view-menu-dinner .dm-quote{margin:0; font-family:var(--display); font-style:italic; font-weight:300; font-size:23px; line-height:1.35; color:#fff}
#view-menu-dinner .dm-facts{list-style:none; margin:0; padding:0; display:grid; gap:12px}
#view-menu-dinner .dm-facts li{display:grid; grid-template-columns:24px 1fr; gap:12px; font-size:15.5px; line-height:1.45; color:rgba(255,255,255,.9)}
#view-menu-dinner .dm-facts svg{color:var(--seafoam); margin-top:1px}
#view-menu-dinner .chips .chip{background:transparent; border-color:rgba(255,255,255,.32); color:#fff}
#view-menu-dinner .chips .chip:hover{background:rgba(255,255,255,.08)}
#view-menu-dinner .chips .chip.is-on{background:var(--seafoam); border-color:var(--seafoam); color:#0a2c32}
#view-menu-dinner .lb{background:transparent; border:1px solid rgba(125,211,188,.6); color:var(--seafoam)}
#view-menu-dinner .mt .q-btn.q-plus, #view-menu-dinner .dish .q-btn.q-plus{border-color:var(--seafoam); color:var(--seafoam)}
#view-menu-dinner .mt .qty.in, #view-menu-dinner .dish .qty.in{background:var(--seafoam)}
#view-menu-dinner .mt .qty.in .q-btn, #view-menu-dinner .mt .qty.in b, #view-menu-dinner .dish .qty.in .q-btn, #view-menu-dinner .dish .qty.in b{color:#0a2c32}
/* Jamaican classics */
#view-menu-dinner .dm-classics{display:grid; gap:18px; scroll-margin-top:112px}
#view-menu-dinner .dm-cl{display:grid; gap:14px}
#view-menu-dinner .dm-cl-ph{margin:0}
#view-menu-dinner .dm-cl-ph img{display:block; width:100%; height:100%; aspect-ratio:1/1; object-fit:cover; border-radius:22px}
#view-menu-dinner .dm-cl-list{margin:0; padding:2px 18px; border:1px solid rgba(255,255,255,.17); border-radius:22px; background:rgba(255,255,255,.04)}
#view-menu-dinner .dm-cl-list .mt:last-child{border-bottom:0}
#view-menu-dinner .dm-cl-lob{margin:0; order:3}
#view-menu-dinner .dm-cl-lob .mt{border-bottom:0}
#view-menu-dinner .dm-ph-card{position:relative; isolation:isolate; min-height:420px; border:0; border-radius:22px; overflow:hidden; justify-content:flex-end; background:#0a2c32}
#view-menu-dinner .dm-ph-card .dm-ph-bg{position:absolute; inset:0; z-index:-2; width:100%; height:100%; object-fit:cover}
#view-menu-dinner .dm-ph-card::before{content:""; position:absolute; inset:0; z-index:-1; background:linear-gradient(180deg,rgba(10,44,50,0) 38%,rgba(10,44,50,.9) 82%)}
#view-menu-dinner .dm-ph-card .mt-x{flex:0 0 auto; padding:18px}
#view-menu-dinner .dm-ph-card .d-name{font-size:22px}
#view-menu-dinner .dm-ph-card .d-desc{color:rgba(255,255,255,.9)}
#view-menu-dinner .dm-ph-card .lb{background:rgba(10,44,50,.45)}
#view-menu-dinner .block[data-menu-sync="contact"]{background:#0f3d44 url(/img/d-dining-waves-ocean.webp) center / cover no-repeat}
#view-menu-dinner .dm-ord{background:rgba(255,255,255,.05); box-shadow:none}
#view-menu-dinner .dm-ord-go{background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.4); color:#fff}
#view-menu-dinner .dm-tonight{background:#0f3d44 url(/img/d-dining-waves-ocean.webp) center / cover no-repeat}
#view-menu-dinner .dm-tonight p:not([class]){color:rgba(255,255,255,.84)}
@media (min-width:760px){
  #view-menu-dinner .dm-cl{grid-template-columns:1.15fr 1fr}
  #view-menu-dinner .dm-cl-ph img{aspect-ratio:auto; min-height:420px}
  #view-menu-dinner .dm-cl-list{grid-column:1 / -1; padding:2px 22px}
  #view-menu-dinner .dm-cl-lob{grid-template-columns:minmax(0,1fr); order:0}
  #view-menu-dinner .dm-cl-list{order:3}
}
@media (min-width:900px){
  #view-menu-dinner .mhead{grid-template-columns:minmax(0,1fr) minmax(0,1.15fr); column-gap:48px; align-items:start; padding-top:26px}
  #view-menu-dinner .mhead > *{grid-column:1}
  #view-menu-dinner .dm-hero-ph{grid-column:2; grid-row:1 / span 6; margin:0}
  #view-menu-dinner .dm-hero-ph img{aspect-ratio:5/4; border-radius:22px; -webkit-mask-image:none; mask-image:none}
  #view-menu-dinner .dm-story{grid-column:1 / -1; grid-template-columns:minmax(0,1fr) minmax(0,1.15fr); column-gap:48px; align-items:start; margin-top:26px}
  #view-menu-dinner .dm-quote{font-size:27px}
  #view-menu-dinner .mhead .mh-hint{grid-column:1 / -1}
}
'''

CSS_BREAKFAST = '''
/* Breakfast: the table, then who it is for, then the card of what the room includes */
#view-menu-breakfast .mhead .mh-intro{display:none}   /* the same two sentences stand in the two cards below */
#view-menu-breakfast .dm-hero-ph{margin:20px 0 0}
#view-menu-breakfast .dm-hero-ph img{display:block; width:100%; height:auto; aspect-ratio:8/5; object-fit:cover; border-radius:22px; background:var(--sand)}
#view-menu-breakfast .dm-two{display:grid; gap:12px; margin-top:16px}
#view-menu-breakfast .dm-card{display:grid; gap:10px; align-content:start; padding:24px 22px; border-radius:22px}
#view-menu-breakfast .dm-card p{margin:0}
#view-menu-breakfast .dm-card p:not([class]){font-size:15.5px; line-height:1.5}
#view-menu-breakfast .dm-stay{background:var(--sand)}
#view-menu-breakfast .dm-stay .dm-more{display:inline-flex; align-items:center; gap:8px; min-height:44px; font-weight:600; font-size:15px; color:var(--seafoam-ink); text-decoration:underline; text-underline-offset:3px; justify-self:start}
#view-menu-breakfast .dm-open{background:#0f3d44 url(/img/d-dining-waves-ocean.webp) center / cover no-repeat; color:#fff}
#view-menu-breakfast .dm-open .dm-eb{color:var(--seafoam)}
#view-menu-breakfast .dm-open .dm-h{color:#fff}
#view-menu-breakfast .dm-open p:not([class]){color:rgba(255,255,255,.9)}
#view-menu-breakfast .dm-open .dm-name{margin-top:6px; padding-top:16px; border-top:1px solid rgba(255,255,255,.25); font-family:var(--display); font-style:italic; font-weight:300; font-size:19px; line-height:1.4; color:#fff}
#view-menu-breakfast .incl{gap:6px; padding:24px 20px 12px; border-radius:22px; background:#fff; border:1px solid var(--line); box-shadow:0 0 0 7px var(--sand)}
#view-menu-breakfast .incl h2{font-size:26px}
#view-menu-breakfast .incl h2::after{display:none}
#view-menu-breakfast .incl .menu-sub{margin-top:2px; font-size:14.5px}
#view-menu-breakfast .incl-l{gap:0; margin-top:12px}
#view-menu-breakfast .incl-l li{grid-template-columns:minmax(0,1fr) auto; column-gap:12px; align-items:center; align-content:center; min-height:56px; padding:12px 0 12px 42px; border-top:1px dotted rgba(22,52,58,.28)}
#view-menu-breakfast .incl-l li::before{left:0; top:50%; width:28px; height:28px; margin-top:-14px; border-radius:8px; background:var(--seafoam) ''' + TICK + ''' center / 17px no-repeat}
#view-menu-breakfast .incl-l li::after{content:"Included"; grid-column:2; grid-row:1 / span 2; font:600 10.5px/1 var(--body); letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-menu-breakfast .incl-l li b{grid-column:1; font-family:var(--display); font-weight:400; font-size:19px; line-height:1.25; letter-spacing:-.005em}
#view-menu-breakfast .incl-l li span{grid-column:1; font-size:14px}
#view-menu-breakfast .dm-tri{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:6px; border-radius:22px; overflow:hidden}
#view-menu-breakfast .dm-tri a{position:relative; isolation:isolate; display:flex; flex-direction:column; justify-content:flex-end; gap:4px; min-height:300px; padding:12px 10px 14px; color:#fff; text-decoration:none}
#view-menu-breakfast .dm-tri img{position:absolute; inset:0; z-index:-2; width:100%; height:100%; object-fit:cover}
#view-menu-breakfast .dm-tri a::before{content:""; position:absolute; inset:0; z-index:-1; background:linear-gradient(180deg,rgba(10,44,50,0) 45%,rgba(10,44,50,.88) 100%)}
#view-menu-breakfast .dm-tri small{font:600 10px/1.3 var(--body); letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam)}
#view-menu-breakfast .dm-tri b{font-family:var(--display); font-weight:360; font-size:16.5px; line-height:1.15; overflow-wrap:anywhere}
@media (min-width:760px){
  #view-menu-breakfast .dm-two{grid-template-columns:1fr 1fr; gap:16px}
  #view-menu-breakfast .dm-card{padding:30px 30px}
  #view-menu-breakfast .dm-tri{gap:10px} #view-menu-breakfast .dm-tri a{min-height:380px; padding:18px} #view-menu-breakfast .dm-tri b{font-size:24px}
  #view-menu-breakfast .incl{padding:28px 30px 14px}
  #view-menu-breakfast .incl-l{grid-template-columns:1fr 1fr; column-gap:44px}
}
@media (min-width:900px){
  #view-menu-breakfast .mhead{grid-template-columns:minmax(0,1fr) minmax(0,1.2fr); column-gap:48px; align-items:center; padding-top:22px}
  #view-menu-breakfast .mhead > *{grid-column:1}
  #view-menu-breakfast .dm-hero-ph{grid-column:2; grid-row:1 / span 4; margin:0}
  #view-menu-breakfast .dm-two, #view-menu-breakfast .mhead .mh-hint{grid-column:1 / -1}
  #view-menu-breakfast .dm-two{margin-top:30px}
}
'''

CSS_LUNCH = '''
/* Lunch: the day version, Sand waves and a strip of three photos */
#view-menu-lunch{background:linear-gradient(180deg,rgba(253,252,250,0) 240px,#fdfcfa 520px), #efebe3 url(/img/d-dining-waves-sand.webp) top center / max(100%,960px) auto no-repeat; background-color:#fdfcfa}
#view-menu-lunch .dm-strip{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px; align-items:start; margin-top:22px}
#view-menu-lunch .dm-strip figure{margin:0}
#view-menu-lunch .dm-strip figure:nth-child(2){margin-top:22px}
#view-menu-lunch .dm-strip figure:nth-child(3){margin-top:8px}
#view-menu-lunch .dm-strip figure:nth-child(3) img{object-position:38% 50%}
#view-menu-lunch .dm-strip img{display:block; width:100%; height:auto; aspect-ratio:3/4; object-fit:cover; border-radius:18px; background:var(--sand)}
@media (min-width:760px){ #view-menu-lunch .dm-strip{gap:14px} #view-menu-lunch .dm-strip img{border-radius:22px} }
@media (min-width:900px){
  #view-menu-lunch .mhead{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr); column-gap:48px; align-items:center; padding-top:22px}
  #view-menu-lunch .mhead > *{grid-column:1}
  #view-menu-lunch .dm-strip{grid-column:2; grid-row:1 / span 5; margin-top:0}
  #view-menu-lunch .mhead .mh-hint{grid-column:1 / -1}
}
'''

CSS_DRINKS = '''
/* Drinks: light, a warm happy-hour card, the Footesie picked out as the signature */
#view-menu-drinks .mhead .mh-when, #view-menu-drinks .menu-group:first-of-type > .menu-sub{display:none}   /* the happy-hour card says the same, in full, once */
#view-menu-drinks .dm-hh{display:grid; margin-top:22px; border-radius:22px; overflow:hidden; background:#f6ead8}
#view-menu-drinks .dm-hh > img{display:block; width:100%; height:190px; object-fit:cover; object-position:50% 58%}
#view-menu-drinks .dm-hh-x{display:grid; gap:10px; padding:22px 20px 24px}
#view-menu-drinks .dm-hh .dm-eb{color:#8a5414}
#view-menu-drinks .dm-hh .dm-h{font-size:30px}
#view-menu-drinks .dm-hh p{margin:0}
#view-menu-drinks .dm-hh p:not([class]){font-size:15.5px; line-height:1.5; color:var(--ink)}
#view-menu-drinks .dm-hh-l{list-style:none; margin:4px 0 0; padding:0; display:flex; flex-wrap:wrap; gap:8px}
#view-menu-drinks .dm-hh-l li{padding:7px 13px; border-radius:999px; background:#fff; border:1px solid rgba(138,84,20,.28); font-size:14px; font-weight:500; color:var(--ink)}
#view-menu-drinks .mt:has(.d-lbls > .lb:not([class*=" "])){grid-column:1 / -1; margin:8px 0 6px; border:1.5px solid var(--seafoam); border-radius:20px; background:rgba(125,211,188,.14)}
#view-menu-drinks .mt:has(.d-lbls > .lb:not([class*=" "])) .mt-x{padding:18px 18px}
#view-menu-drinks .mt:has(.d-lbls > .lb:not([class*=" "])) .d-name{font-size:24px}
#view-menu-drinks .d-lbls > .lb:not([class*=" "]){background:var(--seafoam); color:#0a2c32}
@media (min-width:760px){
  #view-menu-drinks .dm-hh{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr)}
  #view-menu-drinks .dm-hh > img{height:100%; min-height:260px}
  #view-menu-drinks .dm-hh-x{padding:30px 32px; align-content:center}
}
'''

CSS_KIDS = '''
/* Kids: a colouring page */
#view-menu-kids .mhead{text-align:center; justify-items:center}
#view-menu-kids .mhead h1::after{display:none}
#view-menu-kids .mhead h1 em{text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:2px; text-underline-offset:7px}
#view-menu-kids .mhead .mh-when{margin-top:18px; font-weight:500}
#view-menu-kids .mhead .mh-intro{margin-top:4px; font-size:14.5px}
#view-menu-kids .dm-draw{display:flex; justify-content:space-around; align-items:flex-end; width:100%; max-width:520px; margin-top:22px; color:var(--seafoam-ink)}
#view-menu-kids .dm-dr{position:relative; display:inline-grid; place-items:center; color:var(--seafoam-ink)}
#view-menu-kids .dm-dr::before{content:""; position:absolute; left:8%; top:22%; width:62%; height:62%; border-radius:50%; background:var(--seafoam); opacity:.45}
#view-menu-kids .dm-dr svg{position:relative}
#view-menu-kids .dm-dr svg *{vector-effect:non-scaling-stroke}
#view-menu-kids .dm-wv{display:block; width:100%; height:18px; margin-top:10px; color:rgba(12,74,63,.4)}
#view-menu-kids .mhead #menu-kids-bonus{position:relative; width:100%; margin-top:18px; padding:16px 18px 16px 86px; gap:2px; text-align:left; border:1.6px dashed var(--seafoam-ink); border-radius:22px; background:#fff}
#view-menu-kids #menu-kids-bonus h2{font-size:21px; font-weight:360}
#view-menu-kids #menu-kids-bonus h2::after{display:none}
#view-menu-kids #menu-kids-bonus .menu-sub{margin-top:2px; font-size:14.5px; line-height:1.45; color:var(--ink-soft)}
#view-menu-kids .dm-cr{position:absolute; left:20px; top:50%; display:flex; transform:translateY(-50%); color:var(--seafoam-ink)}
#view-menu-kids .dm-cr svg + svg{margin-left:-12px; transform:rotate(18deg); color:var(--ocean)}
#view-menu-kids .mhead .mh-hint{text-align:left; justify-self:stretch}
/* the explorer's map */
#view-menu-kids .dm-map{display:grid; gap:8px; padding:24px 20px 22px; border-radius:22px; background:var(--sand)}
#view-menu-kids .dm-stops{list-style:none; margin:12px 0 0; padding:0; display:grid; gap:14px; position:relative}
#view-menu-kids .dm-stops::before{content:""; position:absolute; left:27px; top:10px; bottom:10px; border-left:2px dashed rgba(12,74,63,.4)}
#view-menu-kids .dm-stops li{position:relative; display:grid; grid-template-columns:56px minmax(0,1fr); gap:16px; align-items:center}
#view-menu-kids .dm-stops li:nth-child(even){margin-left:26px}
#view-menu-kids .dm-stops li:nth-child(even)::before{content:""; position:absolute; left:-26px; top:50%; width:26px; border-top:2px dashed rgba(12,74,63,.4)}
#view-menu-kids .dm-st-i{width:56px; height:56px; border-radius:50%; display:grid; place-items:center; background:#fff; border:1.6px solid var(--seafoam-ink); color:var(--seafoam-ink)}
#view-menu-kids .dm-st-x{font-family:var(--display); font-weight:360; font-size:19px; line-height:1.25; color:var(--ink)}
#view-menu-kids .dm-st-x small{display:block; margin-bottom:3px; font:600 11px/1.2 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam-ink)}
/* the sections: a drawing by each title, dishes as cut-out tickets */
#view-menu-kids .menu-body .menu-group{grid-template-columns:auto minmax(0,1fr); column-gap:14px; row-gap:6px; align-items:center}
#view-menu-kids .menu-body .menu-group > *{grid-column:1 / -1}
#view-menu-kids .menu-body .menu-group > .dm-dr{grid-column:1; grid-row:1}
#view-menu-kids .menu-body .menu-group > h2{grid-column:2; grid-row:1}
#view-menu-kids .menu-body .menu-group > h2::after{display:none}
#view-menu-kids .mts{gap:22px 14px; margin-top:22px}
#view-menu-kids .mt{position:relative; border:1.6px dashed rgba(12,74,63,.55); border-radius:22px; background:#fff}
#view-menu-kids .mt .mt-x{grid-template-columns:minmax(0,1fr); row-gap:6px; padding:20px 18px 16px}
#view-menu-kids .mt .d-name{padding-right:52px; font-size:21px}
#view-menu-kids .mt .mt-b{grid-column:1; grid-row:auto; max-width:none; justify-content:space-between; flex-wrap:nowrap; min-height:44px; margin-top:8px}
#view-menu-kids .mt .d-price{position:absolute; top:-15px; right:14px; width:54px; height:54px; border-radius:50%; display:grid; place-items:center; background:var(--seafoam); color:#0a2c32; font-size:16px}
#view-menu-kids .mt .mt-b::before{content:""; font-size:13.5px; font-weight:500; color:var(--seafoam-ink)}
#view-menu-kids #menu-kids-0 .mt .mt-b::before{content:"with one side"}
#view-menu-kids #menu-kids-0 .menu-sub{order:5; margin-top:14px; padding:14px 16px; border-radius:16px; background:var(--sand); font-size:14.5px; line-height:1.55; color:var(--ink)}
#view-menu-kids .dishes{margin-top:14px; padding:2px 18px; border:1.6px dashed rgba(12,74,63,.55); border-radius:22px; background:#fff}
#view-menu-kids .dishes .dish:last-child{border-bottom:0}
@media (min-width:760px){
  #view-menu-kids .mts{grid-template-columns:repeat(3,minmax(0,1fr))}
  #view-menu-kids #menu-kids-1 .mts{grid-template-columns:minmax(0,1fr)}
  #view-menu-kids .dishes{column-gap:44px}
  #view-menu-kids .dishes .dish:nth-last-child(2):nth-child(odd){border-bottom:0}
  #view-menu-kids .dm-stops{grid-template-columns:repeat(5,minmax(0,1fr)); gap:10px}
  #view-menu-kids .dm-stops::before{left:8%; right:8%; top:28px; bottom:auto; border-left:0; border-top:2px dashed rgba(12,74,63,.4)}
  #view-menu-kids .dm-stops li, #view-menu-kids .dm-stops li:nth-child(even){grid-template-columns:minmax(0,1fr); justify-items:center; gap:10px; margin-left:0; text-align:center}
  #view-menu-kids .dm-stops li:nth-child(even){margin-top:22px}
  #view-menu-kids .dm-stops li:nth-child(even)::before{display:none}
  #view-menu-kids .dm-st-x{font-size:17px}
  #view-menu-kids .mhead #menu-kids-bonus{max-width:560px}
  #view-menu-kids .mhead .mh-hint{text-align:center}
}
'''
CSS = {'dinner': CSS_DINNER, 'breakfast': CSS_BREAKFAST, 'lunch': CSS_LUNCH, 'drinks': CSS_DRINKS, 'kids': CSS_KIDS}

JS = '''<script id="design_menus-js">
(function(){  // menu pages (design_menus.py): "My order" as a panel on the right on laptops; it only reads the order the shared script keeps
  var side = document.querySelector('.menu-view .dm-side'); if (!side) return;
  var L = side.querySelector('.dm-ord-l'), N = side.querySelector('.dm-ord-n'), go = side.querySelector('.dm-ord-go'), empty = L.innerHTML;
  function esc(t){ return String(t).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function cents(p){ return Math.round(parseFloat(p) * 100) || 0; }
  function usd(c){ return '$' + (c / 100).toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2}); }
  var last = null;
  function draw(){
    var raw = null, o = [];
    try { raw = localStorage.getItem('fp-order'); o = JSON.parse(raw || '[]') || []; } catch(x){ o = []; }
    if (raw === last) return; last = raw;
    if (!Array.isArray(o)) o = [];
    o = o.filter(function(i){ return i && i.name && i.q > 0; });
    var sub = 0, n = 0; o.forEach(function(i){ sub += cents(i.p) * i.q; n += i.q; });
    go.disabled = !n;
    if (!n) { L.innerHTML = empty; N.textContent = 'Nothing added yet'; return; }
    N.textContent = n + (n === 1 ? ' item' : ' items');
    L.innerHTML = '<ul>' + o.map(function(i){ return '<li><i>' + i.q + ' ×</i><span>' + esc(i.name) + '</span><b>' + usd(cents(i.p) * i.q) + '</b></li>'; }).join('') + '</ul>'
      + '<p class="dm-ord-s"><span>Subtotal</span><b>' + usd(sub) + '</b></p>'
      + '<p class="dm-ord-s dm-ord-t"><span>With 10% tax and 15% service</span><b>' + usd(sub + Math.round(sub * 0.10) + Math.round(sub * 0.15)) + '</b></p>';
  }
  go.addEventListener('click', function(){ var b = document.querySelector('.menu-view .bar .ord-open'); if (b) b.click(); });
  document.addEventListener('click', function(){ setTimeout(draw, 0); setTimeout(draw, 250); });
  window.addEventListener('storage', draw); window.addEventListener('pageshow', draw);
  draw(); setTimeout(draw, 400);
})();
</script>
'''

# ---------------------------------------------------------------- pieces shared by the pages
GRP_NOTE = ('Up to 5 guests online · 6 or more: <button type="button" class="dm-grp" data-grp-open data-umami-event="{ev}">request a group table</button> '
            '(US$100 non-refundable deposit)')


def side(page, book):
    tonight = ''
    if page == 'dinner':
        tonight = ('<div class="dm-tonight"><p class="dm-h">Dining with us tonight?</p><p>' + GRP_NOTE.format(ev='menu-dinner-group-panel') + '</p>'
                   f'<a class="btn btn-main" href="{book}" target="_blank" rel="noopener" data-umami-event="menu-dinner-book-panel">Book a table</a></div>')
    return mk('<aside class="dm-side" aria-label="My order"><div class="dm-ord"><div class="dm-ord-h"><p class="dm-h">My order</p><span class="dm-ord-n">Nothing added yet</span></div>'
              '<div class="dm-ord-l"><p class="dm-ord-e">Tap <b>+</b> next to a dish and it appears here.</p></div>'
              f'<button type="button" class="btn dm-ord-go" data-umami-event="menu-order-panel" disabled>Show to your server {ARROW}</button>'
              '<p class="fine">This is your list, not an order yet: show it to your server. Prices are subject to 10% government tax and 15% service charge.</p></div>'
              + tonight + '</aside>')


def before(v, anchor, block, page, what):
    i = v.find(anchor)
    if i < 0: miss(page, what); return v
    return v[:i] + block + v[i:]


def after(v, anchor, block, page, what):
    i = v.find(anchor)
    if i < 0: miss(page, what); return v
    i += len(anchor)
    return v[:i] + block + v[i:]


def h1_em(v, word, extra, page):
    return after(v, f'<h1>{word}', mk(f' <em>{extra}</em>'), page, f'<h1>{word}')


def group_id(v, title):
    """The id of a menu section, read from the section chips (menu_sync.py numbers them)."""
    m = re.search(r'data-jump="([^"]+)">' + re.escape(html.escape(title, quote=True)) + '</a>', v)
    return m.group(1) if m else None


def dish_li(v, name):
    """One dish, as the page has it (the whole <li>), found by its name."""
    key = '<li class="mt"><span class="mt-x"><span class="d-name">' + html.escape(name, quote=True) + '</span>'
    i = v.find(key)
    if i < 0: return None
    return v[i:v.index('</li>', i) + 5]


# ---------------------------------------------------------------- taking our own work out again (so a second run starts from menu_sync's page)
KIDS_H1 = ('<h1>Little Explorers</h1>', '<h1>Little <em>Explorers</em></h1>')
BONUS_RX = r'<section class="menu-group incl" id="menu-kids-bonus">.*?</section>'


def normalise(v, page):
    v = re.sub(re.escape(O) + r'.*?' + re.escape(C), '', v, flags=re.S)
    if page == 'kids':
        v = v.replace(KIDS_H1[1], KIDS_H1[0])
        m = re.search(BONUS_RX, v, flags=re.S)
        if m and '<p class="fine">' in v:
            bonus = m.group(0); v = v[:m.start()] + v[m.end():]
            i = v.index('<p class="fine">'); v = v[:i] + bonus + v[i:]
    return v


# ---------------------------------------------------------------- the pages
DINNER_INTRO = ('<p class="mh-intro">Jamaican and Caribbean cooking with a few international dishes, indoors in the cool, with a few tables outside. '
                'Dress is resort casual: no swimwear, cover-ups or bare feet.</p>')
CLASSICS = ['Gatsby’s Jerk Chicken or Jerk Pork', 'Westmoreland Curry Goat', 'Traditional Jamaican Oxtail', 'Saltfish Fritters']
LOBSTER = 'Grilled or Curried Lobster'


def dinner(v, book):
    p = 'dinner'
    v = h1_em(v, 'Dinner', 'at Gatsby’s', p)
    hero = ('<div class="dm-cta">' f'<a class="btn btn-main" href="{book}" target="_blank" rel="noopener" data-umami-event="menu-dinner-book-hero">Book a table</a>'
            '<p class="dm-cta-n">' + GRP_NOTE.format(ev='menu-dinner-group-hero') + '</p></div>'
            '<figure class="dm-hero-ph">' + img('d-menu-dinner-hero.webp', 'A dinner plate with rice and peas on a wooden table at Gatsby’s Restaurant, wine glasses behind', 1400, 1120, eager=True) + '</figure>')
    facts = ''
    if DINNER_INTRO in v:
        facts = ('<ul class="dm-facts">'
                 f'<li>{ic(D_FORK)}<span>Jamaican and Caribbean cooking with a few international dishes.</span></li>'
                 f'<li>{ic(D_SNOW)}<span>Indoors in the cool, with a few tables outside.</span></li>'
                 f'<li>{ic(D_SHIRT)}<span>Dress is resort casual: no swimwear, cover-ups or bare feet.</span></li></ul>')
    else: miss(p, 'the dinner intro as menu_sync.py writes it (the three facts are left out; check the intro is not hidden by mistake)')
    story = ('<div class="dm-story"><p class="dm-quote">Named after Ingrid “Gatsby” Foote, who ran the hotel with her mother for many years.</p>' + facts + '</div>')
    v = before(v, '<p class="mh-intro">', mk(hero), p, 'header intro')
    v = before(v, '<p class="mh-hint">', mk(story), p, 'header hint')
    # Jamaican classics: dishes copied from the page; a dish is named on a photo only where the photo is certain (the lobster)
    lis = [dish_li(v, n) for n in CLASSICS]
    for n, li in zip(CLASSICS, lis):
        if not li: miss(p, f'dish "{n}" for Jamaican classics')
    lob = dish_li(v, LOBSTER)
    if not lob: miss(p, f'dish "{LOBSTER}" for Jamaican classics')
    first = group_id(v, 'Starters')
    if first and any(lis):
        lob_card = ''
        if lob:
            lob_card = ('<ul class="mts dm-cl-lob">' + lob.replace('<li class="mt">', '<li class="mt dm-ph-card">' + img(
                'dn-lobster.webp', 'Grilled Caribbean lobster with vegetables, served on the beach', 800, 1200, 'dm-ph-bg'), 1) + '</ul>')
        block = ('<section class="dm-classics" id="menu-dinner-classics" aria-labelledby="dm-cl-h"><h2 class="dm-h2" id="dm-cl-h"><span>Jamaican <em>classics</em></span></h2>'
                 '<div class="dm-cl"><figure class="dm-cl-ph">' + img('d-menu-dinner-plate.webp', 'A dinner plate at Gatsby’s Restaurant, seen from above: a stew, rice and peas and vegetables', 900, 900) + '</figure>'
                 + lob_card + '<ul class="mts dm-cl-list">' + ''.join(x for x in lis if x) + '</ul></div></section>')
        v = before(v, f'<section class="menu-group" id="{first}">', mk(block), p, 'Starters section')
        v = after(v, '<nav class="chips" aria-label="Menu sections"><div class="scroller">',
                  mk('<a class="chip" href="#menu-dinner-classics" data-jump="menu-dinner-classics">Jamaican classics</a>'), p, 'section chips')
    mains = group_id(v, 'Mains')
    band = ('<figure class="dm-band">' + img('d-menu-dinner-steak.webp', 'A grilled steak with mashed potato at Gatsby’s Restaurant', 1000, 666)
            + img('d-menu-dinner-salmon.webp', 'A salmon fillet with lemon at Gatsby’s Restaurant', 800, 1001) + '</figure>')
    if mains: v = before(v, f'<section class="menu-group" id="{mains}">', mk(band), p, 'Mains section')
    else: miss(p, 'Mains section')
    return v


BREAKFAST_INTRO = '<p class="mh-intro">Staying with us? The continental breakfast is included with your room. Everything else is à la carte and open to everyone.</p>'


def breakfast(v, book):
    p = 'breakfast'
    v = h1_em(v, 'Breakfast', 'at Blushy’s', p)
    hero = '<figure class="dm-hero-ph">' + img('d-menu-breakfast-table.webp', 'Breakfast for two on a garden table at Blushy’s Bar &amp; Grill: plates, coffee and water', 1400, 933, eager=True) + '</figure>'
    v = before(v, '<p class="mh-intro">', mk(hero), p, 'header intro')
    if BREAKFAST_INTRO not in v: miss(p, 'the breakfast intro as menu_sync.py writes it (check it is not hidden by mistake)')
    inc = group_id(v, 'Included with your room')
    two = ('<div class="dm-two"><div class="dm-card dm-stay"><p class="dm-eb">Staying with us?</p>'
           '<h2 class="dm-h">The continental breakfast is <em>included with your room</em></h2>'
           '<p>Children 12 and under have breakfast at no charge.</p>'
           + (f'<a class="dm-more" href="#{inc}" data-umami-event="menu-breakfast-included">See what’s included {DOWN}</a>' if inc else '') + '</div>'
           '<div class="dm-card dm-open"><p class="dm-eb">Not staying with us?</p><h2 class="dm-h">Open to <em>everyone</em></h2>'
           '<p>Everything else is à la carte and open to everyone. Daily, 7:30 – 11 AM.</p>'
           '<p class="dm-name">Named after Dane “Blushy” Foote, who opened the hotel in 1985 with his wife, Audrey.</p></div></div>')
    v = before(v, '<p class="mh-hint">', mk(two), p, 'header hint')
    coffee, light, belly = group_id(v, 'Coffee & tea'), group_id(v, 'Keeping it light'), group_id(v, 'Belly full')
    if inc and coffee and light and belly:
        def pane(i, gid, small, big, alt):
            return (f'<a href="#{gid}" data-umami-event="menu-breakfast-photo-{i}">' + img(f'd-menu-breakfast-pool-{i}.webp', alt, 640, 960)
                    + f'<small>{small}</small><b>{big}</b></a>')
        tri = ('<nav class="dm-tri" aria-label="Breakfast in three photos">'
               + pane(1, inc, 'With your room', 'Continental breakfast', 'A plate of breakfast pastries held over the pool')
               + pane(2, light, 'À la carte', 'Keeping it light', 'A plate of fresh fruit held over the pool')
               + pane(3, belly, 'À la carte', 'Belly full', 'A hot breakfast plate held over the pool') + '</nav>')
        v = before(v, f'<section class="menu-group" id="{coffee}">', mk(tri), p, 'Coffee & tea section')
        wide = '<figure class="dm-wide">' + img('d-menu-breakfast-plate.webp', 'A cooked Jamaican breakfast plate at Blushy’s Bar &amp; Grill', 1200, 800) + '</figure>'
        v = before(v, f'<section class="menu-group" id="{belly}">', mk(wide), p, 'Belly full section')
    else: miss(p, 'breakfast sections (Included / Coffee & tea / Keeping it light / Belly full)')
    return v


def lunch(v, book):
    p = 'lunch'
    v = h1_em(v, 'Lunch', 'at Blushy’s', p)
    strip = ('<div class="dm-strip">'
             '<figure>' + img('d-allinclusive-lunch.webp', 'A burger and fries on a beach table by the loungers', 800, 1000, eager=True) + '</figure>'
             '<figure>' + img('lunch.webp', 'A server carries lunch and a fruit drink across the sand', 800, 1200) + '</figure>'
             '<figure>' + img('d-dining-blushys.webp', 'A table set for lunch on the terrace of Blushy’s Bar &amp; Grill, the pool and the sea behind', 1440, 960) + '</figure></div>')
    v = before(v, '<p class="mh-hint">', mk(strip), p, 'header hint')
    fav = group_id(v, 'Negril favourites')
    wide = '<figure class="dm-wide">' + img('d-menu-day-plate.webp', 'A burger with fries and ketchup, seen from above on a wooden table', 1200, 800) + '</figure>'
    if fav: v = before(v, f'<section class="menu-group" id="{fav}">', mk(wide), p, 'Negril favourites section')
    else: miss(p, 'Negril favourites section')
    return v


def drinks(v, book):
    p = 'drinks'
    v = h1_em(v, 'Drinks', '&amp; happy hour', p)
    # the drinks that carry the 2-for-1 mark on the page, in the page's order
    a = v.index('<div class="wrap sec-body menu-body">')
    names = []
    for li in re.findall(r'<li class="(?:mt|dish)">.*?</li>', v[a:], flags=re.S):
        if '<span class="lb h">' in li:
            names.append(re.search(r'<span class="d-name">(.*?)</span>', li, flags=re.S).group(1))
    if not names: miss(p, 'drinks with the 2-for-1 mark'); return v
    word = {8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}.get(len(names), str(len(names)))
    hh = ('<section class="dm-hh" aria-labelledby="dm-hh-h">' + img('d-daypass-happyhour.webp', 'Two cocktails on the bar as the sun goes down over the sea', 720, 1032, eager=True)
          + '<div class="dm-hh-x"><p class="dm-eb">Every day at Blushy’s Bar &amp; Grill</p><h2 class="dm-h" id="dm-hh-h">Happy hour, <em>4 – 6 PM</em></h2>'
          f'<p>Two for one on the {word} drinks marked 2-for-1 on this menu:</p>'
          '<ul class="dm-hh-l">' + ''.join(f'<li>{n}</li>' for n in names) + '</ul></div></section>')
    v = before(v, '<p class="mh-hint">', mk(hh), p, 'header hint')
    return v


STOPS = [(D_SWING, 'Find the FootePrints swing'), (D_KAYAK, 'Spot a kayak on the water'), (D_POOL, 'Find the infinity pool and its lifeguard'),
         (D_BEACH, 'Find the beach and spot the sea'), (D_DICE, 'Find the board games')]
KIDS_ICONS = {'Mains': (D_TURTLE, 24), 'Healthy choice': (D_BIRD, 48), 'Sweet treats': (D_SHELL, 24), 'Kids drinks': (D_CUP, 24)}


def kids(v, book):
    p = 'kids'
    if KIDS_H1[0] in v: v = v.replace(KIDS_H1[0], KIDS_H1[1], 1)
    else: miss(p, '<h1>Little Explorers</h1>')
    draw = ('<div class="dm-draw" aria-hidden="true">'
            f'<span class="dm-dr" style="transform:rotate(-12deg)">{ic(D_TURTLE, 74)}</span><span class="dm-dr">{ic(D_KAYAK, 70)}</span>'
            f'<span class="dm-dr" style="transform:rotate(8deg)">{ic(D_SHELL, 56)}</span><span class="dm-dr">{ic(D_BIRD, 84, 48)}</span></div>' + WAVE)
    v = before(v, '<p class="mh-hint">', mk(draw), p, 'header hint')
    # "A little bonus" moves up, under the drawings (normalise() puts it back before the fine print)
    m = re.search(BONUS_RX, v, flags=re.S)
    if m:
        bonus = m.group(0).replace('<h2>', mk(f'<span class="dm-cr" aria-hidden="true">{ic(D_CRAYON, 34)}{ic(D_CRAYON, 34)}</span>') + '<h2>', 1)
        v = v[:m.start()] + v[m.end():]
        v = before(v, '<p class="mh-hint">', bonus, p, 'header hint')
    else: miss(p, 'the "A little bonus" block')
    # the explorer's map: only things the hotel has (swing, kayaks, infinity pool with a lifeguard, the beach, board games)
    stops = ''.join(f'<li><span class="dm-st-i">{ic(d, 28)}</span><span class="dm-st-x"><small>Stop {i}</small>{t}</span></li>' for i, (d, t) in enumerate(STOPS, 1))
    mp = ('<section class="dm-map" aria-labelledby="dm-map-h"><p class="dm-eb">While your food is on its way</p>'
          '<h2 class="dm-h" id="dm-map-h">The explorer’s <em>map</em></h2>' f'<ol class="dm-stops">{stops}</ol></section>')
    first = group_id(v, 'Mains')
    if first: v = before(v, f'<section class="menu-group" id="{first}">', mk(mp), p, 'Mains section')
    else: miss(p, 'Mains section')
    for title, (d, vb) in KIDS_ICONS.items():
        gid = group_id(v, title)
        if not gid: miss(p, f'section {title}'); continue
        v = after(v, f'<section class="menu-group" id="{gid}">', mk(f'<span class="dm-dr" aria-hidden="true">{ic(d, 52, vb)}</span>'), p, f'section {title}')
    return v


BUILD = {'dinner': dinner, 'breakfast': breakfast, 'lunch': lunch, 'drinks': drinks, 'kids': kids}


def put(t, rx, block, before_tag):
    t = re.sub(rx, '', t, flags=re.S)
    i = t.rindex(before_tag)
    return t[:i] + block + t[i:]


def page(name):
    f = ROOT / 'dining' / name / 'index.html'
    s = t = f.read_text(encoding='utf-8')
    a = t.find(VIEW + name + '"'); b = t.find(SHEET)
    if a < 0 or b < 0 or t.count(VIEW) != 1:
        miss(name, 'the page\'s own menu view, once (run menu_sync.py first)'); return
    v = normalise(t[a:b], name)
    m = re.search(r'<a class="btn[^"]*" href="([^"]+)"[^>]*data-umami-event="menu-contact-book"', v)
    if not m: miss(name, 'the "Book a table" link of the contact block'); return
    book = m.group(1)
    v = BUILD[name](v, book)
    # "My order" panel: after the contact block, inside the menu body
    i = v.find(f'<section class="block" id="contacts-menu-{name}"')
    if i < 0: miss(name, 'contact block')
    else:
        j = v.index('</section>', i) + len('</section>')
        v = v[:j] + side(name, book) + v[j:]
    t = t[:a] + v + t[b:]
    css = '<style id="design_menus-css">' + CSS_COMMON + CSS[name] + '</style>\n'
    t = re.sub(r'<link id="design_menus-font"[^>]*>\n', '', t)
    t = put(t, r'<style id="design_menus-css">.*?</style>\n', FONT + css, '</head>')
    t = put(t, r'<script id="design_menus-js">.*?</script>\n', JS, '</body>')
    n = len(re.findall(r'<h1[\s>]', t))
    if n != 1: miss(name, f'exactly one <h1> (there are {n})')
    if t != s:
        f.write_text(t, encoding='utf-8'); note(f'  dining/{name}/index.html written ({len(t) - len(s):+d} bytes)')
    else: note(f'  dining/{name}/index.html: nothing to change')


def main():
    for name in PAGES: page(name)
    print('design_menus:'); [print(x) for x in log]


if __name__ == '__main__':
    main()
