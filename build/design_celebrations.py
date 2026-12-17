#!/usr/bin/env python3
"""design_celebrations.py — the chosen design of the Celebrations page (choice file 16–17 Dec 2026, item 9).

Blocks, top to bottom:
  A1 first screen: diptych (a couple on the Skywalk / the set tables) with the page's own title, intro and two buttons
  B3 "What are you celebrating?" — the three chooser cards of the page (container keeps id="doors")
  C2 scale "How many of you?" — the page's own ladder 2 · 10 · 25 · 50 · 120, drawn as growing circles; a tap chooses a size
  C3 + C4 the card of the chosen size and the other ones: ALL three wedding packages with their full lists and prices
  B2 "One evening, four settings" — the four places of the page on a line
  then, in the same visual language: reviews, gallery, parties, private dinners, all questions in one block, contacts.

New fact (General Manager, 16 Dec 2026): capacity is 120 guests. The temporary wording without a number that
audit_fixes.py wrote is replaced here by "up to 120 guests".

Run order: ... audit_fixes.py -> fix_*.py -> fix_sitewide.py -> design_celebrations.py -> menu_sync.py
Usage: python3 build/design_celebrations.py     (touches only public/celebrations/index.html; re-runnable)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'celebrations' / 'index.html'
SID = 'design_celebrations'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
HERO_BTNS = ('<div class="hero-cta"><button class="btn btn-main" type="button" data-cel-open="Wedding" data-umami-event="events-hero-wed">Plan your wedding</button>'
             '<button class="hc-2" type="button" data-cel-open="Birthday" data-umami-event="events-hero-party">Plan a celebration</button></div><!--/hero-cta-->')

FONT = ('<link id="design_celebrations-font" rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap">')

# capacity: 120 guests (GM, 16 Dec 2026) — (old, new, name)
CAP = [
    ('From an elopement for two to a celebration with the whole hotel, with packages',
     'From an elopement for two to a celebration for up to 120 guests, with packages', 'chooser card'),
    ('or a larger celebration with the whole hotel for your guests',
     'or a celebration for up to 120 guests, with the whole hotel for your guests', 'weddings intro'),
    ('<span class="ld-n">50+</span><span class="ld-x"><b>Everyone you love</b><span>A larger custom wedding, designed with you, with all 32 rooms for your guests.</span>',
     '<span class="ld-n">120</span><span class="ld-x"><b>Everyone you love</b><span>A custom wedding for up to 120 guests, designed with you, with all 32 rooms for your guests.</span>', 'weddings scale'),
    ('<span class="ld-n">64+</span><span class="ld-x"><b>A big milestone</b><span>A bigger reception: tell us your number and we’ll tell you what works.</span>',
     '<span class="ld-n">120</span><span class="ld-x"><b>A big milestone</b><span>A reception for up to 120 guests.</span>', 'parties ladder'),
    ('to <strong>a larger reception</strong>: tell us your number and we’ll tell you what works.',
     'to a reception for <strong>up to 120 guests</strong>.', 'FAQ answer'),
    ('<option>101–150</option>', '<option>101–120</option>', 'request form: guests'),
]

# the photo of each size: (file, alt, object-position, width, height)
SIZES = {
    '2': ('d-celebrations-couple.webp', 'A couple on the Skywalk above Seven Mile Beach at sunset', '54% 30%', 1300, 1588),
    '10': ('d-celebrations-table.webp', 'A table for two dressed with roses, orchids and candles', '62% 60%', 1400, 934),
    '25': ('wd-4.webp', 'A dressed table with flowers at a wedding reception', '50% 62%', 800, 1200),
    '50': ('wd-1.webp', 'A long reception table under fairy lights', '50% 60%', 800, 1200),
    '120': ('d-celebrations-hotel.webp', 'Negril FootePrints Hotel seen from the beach at dusk', '50% 40%', 1600, 1251),
}
ORDER = ['2', '10', '25', '50', '120']
PKG_OPT = {'10': 1, '25': 2, '50': 3, '120': 4}          # index in the form's "Which wedding package" list
DEFAULT = '50'

# the four settings: evening photos (old <img ...> start -> new)
PLACES = [
    ('<img src="/img/g04.webp" alt="Seven Mile Beach in front of the hotel"',
     '<img src="/img/g08.webp" alt="A table for two on the sand at sunset, steps from the water"', 'beach photo'),
    ('<img src="/img/beach.webp" alt="Loungers and striped umbrellas by the pool"',
     '<img src="/img/d-soundscape-dusk.webp" alt="The infinity pool at dusk, with the Skywalk behind it"', 'pool photo'),
]


def sel(suffix=''):
    """selector of the chosen step of the scale: by class when the script runs, the default without it"""
    return (f'#view-events #ev-wed:not(.dce-js) .ladder li:nth-child({ORDER.index(DEFAULT) + 1}){suffix}, '
            f'#view-events #ev-wed .ladder li.is-sel{suffix}')


CIRCLES = ''.join(
    f'#view-events #ev-wed .ladder li:nth-child({i + 1})::before{{--s:{s}; background-image:url(/img/{SIZES[n][0]}); background-position:{SIZES[n][2]}; background-size:{z}}}\n'
    for i, (n, s, z) in enumerate([('2', .48, '230%'), ('10', .6, 'cover'), ('25', .74, 'cover'), ('50', .88, 'cover'), ('120', 1, 'cover')]))

CSS = r'''<style id="design_celebrations-css">
/* design_celebrations.py — Celebrations page, chosen design (A1, B3, C2, C3 + C4, B2) and the rest of the page in the same language */
#view-events{background:var(--shell)}
#view-events .dce-u, #view-events #dce-hero h1 .h1b{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px; -webkit-box-decoration-break:clone; box-decoration-break:clone}
#view-events .dce-in, #view-events .band > .wrap{max-width:1216px; margin:0 auto; padding-inline:18px}
@media (min-width:600px){ #view-events .dce-in, #view-events .band > .wrap{padding-inline:28px} }
@media (min-width:1024px){ #view-events .dce-in, #view-events .band > .wrap{padding-inline:40px} }
#view-events .dce-eb{margin:0; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-events .dce-h2, #view-events h2.label, #view-events .ch-head h2{margin:0; font-family:var(--display); font-weight:400; font-size:clamp(28px,3.4vw,40px); line-height:1.14; letter-spacing:-.012em; text-transform:none; color:var(--ink); text-wrap:balance}
#view-events h2.label{display:block}
#view-events h2.label::after{content:none}
#view-events .dce-h3{margin:0; font-family:var(--display); font-weight:400; font-size:clamp(25px,2.8vw,32px); line-height:1.16; letter-spacing:-.01em; color:var(--ink)}
#view-events .band{margin-top:0}
#view-events .band .block{padding-block:48px 52px; gap:18px}
@media (min-width:900px){ #view-events .band .block{padding-block:84px 88px; gap:22px} }
#view-events .label{font-size:12px; letter-spacing:.22em}
#view-events .btn{border-radius:999px; padding-inline:28px}
#view-events .btn-main{color:var(--ocean-deep)}
#view-events .ch-sub{margin:34px 0 14px; font-size:12px; letter-spacing:.2em}
#view-events .fxd-note{margin-top:12px}
#view-events .wk-cta{justify-content:center; margin-top:26px}
#view-events .wk-cta .btn, #view-events .ch-btns .btn{flex:1 1 auto}
@media (min-width:600px){ #view-events .wk-cta .btn, #view-events .ch-btns .btn{flex:0 0 auto; width:auto; min-width:260px} }
#view-events :is(.btn, .door, .dce-plan, .ladder li, .more-q > summary, .qa summary):focus-visible{outline:3px solid var(--ocean); outline-offset:3px}
#view-events .band.dark :is(.btn, .more-q > summary):focus-visible, #ev-places :focus-visible{outline-color:var(--seafoam)}

/* ---- A1 first screen: diptych */
#view-events > #dce-hero{display:block; min-height:0; overflow:visible; background:var(--shell); color:var(--ink)}
.dce-dip{display:grid; grid-template-columns:1fr 1.22fr; gap:4px; height:min(74vw,330px)}
.dce-dip figure{position:relative; margin:0; overflow:hidden; min-width:0}
.dce-dip figure::after{content:""; position:absolute; inset:55% 0 0 0; background:linear-gradient(180deg,rgba(10,44,50,0),rgba(10,44,50,.62)); pointer-events:none}
#view-events #dce-hero .dce-dip img{position:absolute; inset:0; display:block; width:100%; height:100%!important; max-height:none; aspect-ratio:auto; object-fit:cover}
.dce-dip figcaption{position:absolute; z-index:1; bottom:62px; font-family:var(--display); font-style:italic; font-weight:320; font-size:15px; line-height:1.2; color:#fff}
.dce-dip .dce-l figcaption{left:14px}
.dce-dip .dce-r figcaption{right:14px; text-align:right}
#view-events > #dce-hero .cap{position:relative; inset:auto; z-index:2; background:none; padding:0 14px 6px}
#view-events > #dce-hero .cap .wrap{max-width:720px; margin:-48px auto 0; padding:26px 20px 26px; display:grid; gap:14px; justify-items:center; text-align:center; background:var(--shell); border-radius:20px; box-shadow:0 20px 50px rgba(10,44,50,.16)}
#dce-hero .eyebrow{font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-events #dce-hero h1{margin:0; font-size:clamp(29px,7.6vw,46px); line-height:1.12; letter-spacing:-.012em; color:var(--ink); text-wrap:balance}
#view-events #dce-hero h1 .h1b{display:inline}
@media (min-width:1024px){ #view-events #dce-hero h1{font-size:44px} #view-events #dce-hero h1 .h1b::before{content:"\A"; white-space:pre} #view-events > #dce-hero .cap .wrap{max-width:800px} }
#dce-hero .lede{margin:0; max-width:54ch; font-size:16.5px; line-height:1.55; color:var(--ink-soft)}
#dce-hero .hero-cta{display:flex; flex-wrap:wrap; justify-content:center; gap:10px; width:100%; margin:6px 0 0}
#dce-hero .hero-cta .btn, #dce-hero .hero-cta .hc-2{flex:1 1 200px; justify-content:center; min-height:52px; padding:0 26px; border-radius:999px; font:600 16px/1.2 var(--body)}
#dce-hero .hero-cta .hc-2{background:transparent; border:1.5px solid var(--ink); color:var(--ink)}
#dce-hero .hero-cta .hc-2:hover{background:var(--sand)}
#dce-hero .hero-cta .hc-2:focus-visible{outline:3px solid var(--ocean); outline-offset:3px}
@media (min-width:600px){
  .dce-dip{height:440px; gap:6px}
  .dce-dip figcaption{font-size:20px; bottom:84px}
  .dce-dip .dce-l figcaption{left:28px} .dce-dip .dce-r figcaption{right:28px}
  #view-events > #dce-hero .cap .wrap{margin-top:-72px; padding:38px 40px 38px; border-radius:24px}
  #dce-hero .hero-cta .btn, #dce-hero .hero-cta .hc-2{flex:0 0 auto}
}
@media (min-width:1024px){
  .dce-dip{grid-template-columns:43fr 57fr; gap:8px; height:min(640px,calc(100vh - 340px)); min-height:420px}
  .dce-dip figcaption{font-size:24px; bottom:26px}
  .dce-dip .dce-l figcaption{left:40px} .dce-dip .dce-r figcaption{right:40px}
  #view-events > #dce-hero .cap .wrap{margin-top:-150px; padding:46px 50px 44px; gap:18px}
  #dce-hero .lede{font-size:18px}
}
@media (min-width:1024px) and (max-width:1299px){ .dce-dip figcaption{bottom:170px} }

/* ---- B3 What are you celebrating? */
.dce-what{background:var(--sand); padding:52px 0 56px; margin-top:44px}
.dce-what .dce-what-h{display:grid; gap:12px; justify-items:center; text-align:center; margin-bottom:26px}
#view-events .dce-what .doors{margin:0; gap:12px; scroll-margin-top:150px}
#view-events .dce-what .door{background:var(--shell); border-radius:20px; padding:20px 20px; transition:transform .18s ease, box-shadow .18s ease}
#view-events .dce-what .door:hover{background:var(--shell); transform:translateY(-2px); box-shadow:0 14px 34px rgba(10,44,50,.12)}
#view-events .dce-what .door .d-t{font-size:22px; line-height:1.18}
#view-events .dce-what .door .d-m{font-size:15px; line-height:1.5}
#view-events .dce-what .door .d-go{width:44px; height:44px; background:var(--seafoam); color:var(--ocean-deep)}
@media (min-width:900px){
  .dce-what{padding:88px 0 92px; margin-top:64px}
  .dce-what .dce-what-h{margin-bottom:44px}
  #view-events .dce-what .doors{gap:22px}
  #view-events .dce-what .door{grid-template-columns:1fr; grid-template-areas:"t" "m" "go"; grid-template-rows:auto 1fr auto; gap:12px; padding:34px 34px 30px; min-height:250px; align-content:stretch}
  #view-events .dce-what .door .d-t{font-size:28px}
  #view-events .dce-what .door .d-m{font-size:16.5px}
  #view-events .dce-what .door .d-go{margin-top:10px}
}

/* ---- C2 the scale */
#view-events #ev-wed{background:var(--shell); color:var(--ink)}
.dce-scale{padding:52px 0 44px}
#ev-wed .label{justify-content:center; color:var(--seafoam-ink)}
#ev-wed .label::after{content:none}
#view-events #ev-wed .ch-head{display:block; max-width:780px; margin:14px auto 0; background:none; color:var(--ink); border-radius:0; overflow:visible; text-align:center}
#view-events #ev-wed .ch-head .ch-t{padding:0; gap:16px; justify-items:center}
#view-events #ev-wed .ch-head p{font-size:17px; line-height:1.55; color:var(--ink-soft)}
#ev-wed .ch-btns{justify-content:center}
.dce-q{display:grid; gap:8px; justify-items:center; text-align:center; margin:48px 0 0}
.dce-q p{margin:0; font-size:15px; color:var(--ink-soft)}
#view-events #ev-wed .ladder{--k:84px; position:relative; display:grid; grid-template-columns:.8fr .9fr 1fr 1.1fr 1.2fr; gap:0; margin:26px 0 0; padding:0 0 96px}
#view-events #ev-wed .ladder::before{content:""; position:absolute; left:0; right:0; top:calc(var(--k) + 15px); border-top:1.5px solid var(--seafoam)}
#view-events #ev-wed .ladder li{position:static; display:grid; grid-template-columns:1fr; grid-template-rows:var(--k) 32px auto; justify-items:center; align-items:start; gap:0; padding:0; border:0; border-radius:0; background:none; text-align:center; cursor:pointer; -webkit-tap-highlight-color:transparent}
#view-events #ev-wed .ladder li::before{content:""; align-self:end; width:calc(var(--k) * var(--s)); height:calc(var(--k) * var(--s)); border-radius:50%; background-color:var(--sand); background-repeat:no-repeat; border:4px solid var(--shell); box-sizing:border-box; transition:box-shadow .18s ease}
#view-events #ev-wed .ladder .ld-n{position:relative; grid-row:2 / 4; padding-top:40px; font-size:24px; line-height:1; color:var(--ink); text-align:center}
#view-events #ev-wed .ladder .ld-n::before{content:""; position:absolute; left:50%; top:9px; width:12px; height:12px; margin-left:-6px; border-radius:50%; box-sizing:border-box; background:var(--shell); border:2.4px solid var(--seafoam-ink)}
#view-events #ev-wed .ladder .ld-x{display:none}
#view-events #ev-wed .ladder .ld-x b{font-size:16px; font-weight:600; color:var(--ink)}
#view-events #ev-wed .ladder .ld-x span{font-size:14.5px; line-height:1.45; color:var(--ink-soft)}
''' + CIRCLES + sel('::before') + r'''{box-shadow:0 0 0 2.5px var(--seafoam)}
''' + sel(' .ld-n::before') + r'''{background:var(--seafoam-ink); box-shadow:0 0 0 6px rgba(125,211,188,.4)}
''' + sel(' .ld-x') + r'''{display:grid; gap:3px; position:absolute; left:0; right:0; bottom:0; min-height:78px; align-content:start; justify-items:center}
#ev-wed .ladder li:hover::before{box-shadow:0 0 0 2.5px rgba(125,211,188,.7)}
.dce-rooms{margin:22px auto 0; max-width:max-content; padding:10px 20px; border-radius:999px; background:var(--sand); font-size:15px; line-height:1.4; color:var(--ink); text-align:center}
.dce-rooms b{font-weight:600}
@media (min-width:480px){ #view-events #ev-wed .ladder{--k:104px} #view-events #ev-wed .ladder .ld-n{font-size:28px} }
@media (min-width:760px){
  .dce-scale{padding:88px 0 72px}
  .dce-q{margin-top:72px}
  #view-events #ev-wed .ladder{--k:170px; padding-bottom:0; margin-top:34px}
  #view-events #ev-wed .ladder li{grid-template-rows:var(--k) 32px auto auto}
  #view-events #ev-wed .ladder .ld-n{grid-row:2 / 4; font-size:32px; padding-top:46px}
  #view-events #ev-wed .ladder .ld-x, ''' + sel(' .ld-x') + r'''{display:grid; gap:3px; position:static; min-height:0; grid-row:4; margin-top:10px; padding:0 8px; max-width:210px}
  ''' + sel(' .ld-x b') + r'''{color:var(--seafoam-ink)}
  .dce-rooms{margin-top:38px}
}
@media (min-width:1100px){ #view-events #ev-wed .ladder{--k:250px} #view-events #ev-wed .ladder .ld-n{font-size:34px} }

/* ---- C3 + C4 the packages */
.dce-pkz{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat; padding:52px 0 56px}
.dce-pkz-h{display:grid; gap:8px; margin-bottom:22px}
#view-events #ev-wed .pkg-hint{margin:0; font-size:14px; color:var(--ink-soft)}
.dce-cards{display:grid; grid-template-columns:minmax(0,1fr); gap:14px}
.dce-card{display:grid; grid-template-columns:minmax(0,1fr); min-width:0; background:var(--shell); border-radius:20px; overflow:hidden; color:var(--ink)}
.dce-card.is-sel{order:-1}
.dce-card:not(.is-sel)[data-k="cu"]{order:2}
.dce-ph{display:none; position:relative; min-height:220px}
.dce-card.is-sel .dce-ph{display:block}
.dce-ph img{position:absolute; inset:0; display:block; width:100%; height:100%; object-fit:cover}
.dce-cb{display:grid; gap:16px; align-content:start; padding:22px 20px 22px; min-width:0}
#view-events .dce-card .pkg, .dce-cu{display:grid; gap:8px; align-content:start; padding:0; border-radius:0; background:none; color:var(--ink)}
#view-events .dce-card .pkg-g{font-size:12px; letter-spacing:.2em}
#view-events .dce-card .pkg-n{font-size:25px; line-height:1.14; letter-spacing:-.01em}
#view-events .dce-card .pkg-p{margin:0; font-size:15.5px}
#view-events .dce-card .pkg-p b{font-size:24px}
.dce-cu p{margin:0; font-size:16px; line-height:1.5; color:var(--ink-soft)}
#view-events .dce-card .offer{margin-top:6px}
#view-events .dce-card .offer li{border-bottom:0; padding:6px 0 6px 28px; font-size:15.5px; line-height:1.45}
#view-events .dce-card .offer li::before{left:2px; top:calc(6px + .28em); width:13px; height:7px; border-radius:0; background:none; border:solid var(--seafoam-ink); border-width:0 0 1.8px 1.8px; transform:rotate(-45deg)}
#view-events .dce-plan{justify-self:start; width:auto; min-height:50px; gap:10px; font-size:16px; cursor:pointer}
#view-events .dce-card:not(.is-sel) .dce-plan{background:transparent; border:1.5px solid rgba(22,52,58,.45); color:var(--ink)}
#view-events .dce-card:not(.is-sel) .dce-plan:hover{background:var(--sand)}
@media (max-width:899px){
  .fxd-js #ev-wed .dce-card.is-sel .pkg .offer{display:grid}
  .fxd-js #ev-wed .dce-card.is-sel .fxd-pk{display:none}
  .fxd-js #ev-wed .dce-card .fxd-pk{background:var(--shell); margin-top:4px}
  #view-events .dce-plan{justify-self:stretch}
}
@media (min-width:600px) and (max-width:899px){ .dce-ph{min-height:320px} .dce-cb{padding:28px 28px} #view-events .dce-plan{justify-self:start} }
@media (min-width:900px){
  .dce-pkz{padding:88px 0 96px}
  .dce-pkz-h{margin-bottom:34px}
  .dce-cards{grid-template-columns:repeat(12,minmax(0,1fr)); gap:20px}
  .dce-card{grid-column:span 6; border-radius:22px}
  .dce-cards.k-cu .dce-card[data-k="pk"]{grid-column:span 4}
  .dce-cards.k-cu .dce-card[data-k="cu"]:not(.is-sel){grid-column:1 / -1}
  .dce-card.is-sel{grid-column:1 / -1; grid-template-columns:minmax(0,38fr) minmax(0,62fr); border-radius:24px}
  .dce-card.is-sel .dce-ph{min-height:470px}
  .dce-cb{padding:30px 30px 30px; grid-template-rows:1fr auto}
  .dce-card.is-sel .dce-cb{padding:46px 52px 44px; gap:26px; align-content:center; grid-template-rows:none}
  #view-events .dce-card.is-sel .pkg-n{font-size:38px}
  #view-events .dce-card.is-sel .pkg-p b{font-size:28px}
  #view-events .dce-card.is-sel .offer{grid-template-columns:1fr 1fr; column-gap:30px; margin-top:14px}
  #view-events .dce-card.is-sel .offer li{font-size:16px}
  .dce-card.is-sel .dce-cu p{font-size:18px; max-width:46ch}
  .dce-card:not(.is-sel)[data-k="cu"] .dce-cb{grid-template-columns:1fr auto; grid-template-rows:none; align-items:center; gap:24px}
}
@media (min-width:900px) and (max-width:1099px){ .dce-cards.k-cu .dce-card[data-k="pk"] .dce-cb{padding:24px 22px} }
/* fine print, good to know, the button */
.dce-know{padding:30px 0 52px}
#view-events #ev-wed .dce-know .fine{max-width:880px; margin:0 auto; font-size:14px; line-height:1.6; text-align:center}
#view-events #ev-wed .dce-know .ch-sub{margin:40px 0 16px; text-align:center; color:var(--seafoam-ink)}
#view-events #ev-wed .wt{background:var(--sand); border:0; border-radius:20px; padding:20px}
#view-events #ev-wed .wt-i{background:var(--shell); color:var(--seafoam-ink)}
#view-events .wt-x b{font-size:17px}
#view-events .wt-x span{font-size:15px; line-height:1.5}
@media (min-width:900px){ .dce-know{padding:40px 0 92px} #view-events #ev-wed .wt{padding:28px} #view-events #ev-wed .wts{gap:20px} }

/* ---- B2 one evening, four settings */
.dce-eve{background:var(--ocean-deep) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat; color:#fff; padding:56px 0 60px; scroll-margin-top:110px}
#view-events .dce-eve .dce-eb{color:var(--seafoam)}
#view-events .dce-eve .dce-h2{color:#fff; margin-top:14px}
#view-events .dce-eve .vcards{position:relative; grid-template-columns:minmax(0,1fr); gap:34px; margin-top:34px; padding-left:30px}
#view-events .dce-eve .vcards::before{content:""; position:absolute; left:7px; top:8px; bottom:0; border-left:2px solid var(--seafoam)}
#view-events .dce-eve .vcard{position:relative; display:block; min-height:0; overflow:visible; border-radius:0; background:none}
#view-events .dce-eve .vcard::before{content:""; position:absolute; left:-30px; top:0; width:16px; height:16px; border-radius:50%; background:var(--seafoam); box-shadow:0 0 0 7px rgba(125,211,188,.22)}
#view-events .dce-eve .vc-i{height:auto; aspect-ratio:4/3; border-radius:20px; overflow:hidden}
#view-events .dce-eve .vc-x{padding:18px 0 0; gap:6px}
#view-events .dce-eve .vc-x b{font-size:26px; line-height:1.15; color:#fff}
#view-events .dce-eve .vc-x span{font-size:16px; line-height:1.5; color:rgba(255,255,255,.86)}
@media (min-width:600px) and (max-width:899px){
  #view-events .dce-eve .vcards{grid-template-columns:1fr 1fr; gap:34px 24px; padding-left:0}
  #view-events .dce-eve .vcards::before, #view-events .dce-eve .vcard::before{content:none}
}
@media (min-width:900px){
  .dce-eve{padding:100px 0 110px; overflow:hidden}
  #view-events .dce-eve .vcards{grid-template-columns:repeat(4,minmax(0,1fr)); gap:26px; margin-top:104px; padding-left:0; align-items:start}
  #view-events .dce-eve .vcards::before{left:-50vw; right:-50vw; top:-34px; bottom:auto; border-left:0; border-top:2px solid var(--seafoam)}
  #view-events .dce-eve .vcard::before{left:0; top:-41px}
  #view-events .dce-eve .vc-i{aspect-ratio:auto; height:380px; border-radius:22px}
  #view-events .dce-eve .vcard:nth-child(even) .vc-i{height:460px}
  #view-events .dce-eve .vc-x{padding-top:22px}
  #view-events .dce-eve .vc-x b{font-size:28px}
}

/* ---- the rest of the page, same language */
#view-events #ev-reviews{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat}
#view-events #ev-reviews .review{background:var(--shell); border-radius:20px; padding:26px 24px}
#view-events #ev-reviews .review blockquote{font-family:var(--display); font-size:20px; line-height:1.42}
#view-events .review .src, #view-events .c-more a{min-height:44px; display:inline-flex; align-items:center}
#view-events #ev-gallery{background:var(--shell); color:var(--ink)}
#view-events #ev-gallery .gal-head .count{color:var(--ink-soft)}
#view-events #ev-gallery .gal-head h2{flex:1}
#view-events .shot-card{border-radius:20px}
#view-events #ev-party{background:var(--sand)}
#view-events #ev-dinner{background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat}
#view-events :is(#ev-party, #ev-dinner) .ch-head{border-radius:24px; margin-bottom:8px}
#view-events #ev-party .ch-head h2, #view-events #ev-dinner .ch-head h2{color:inherit}
#view-events #ev-party .ch-head h2{color:#fff}
#view-events :is(#ev-party, #ev-dinner) .ch-head p{font-size:16.5px}
@media (min-width:760px){ #view-events :is(#ev-party, #ev-dinner) .ch-head img{height:440px; min-height:0} }
#view-events :is(#ev-party, #ev-dinner) :is(.wt, .ladder li){border-radius:18px; padding:18px}
#view-events #ev-party .pick.show span{background:var(--shell); padding:9px 16px; font-size:15px}
#view-events #ev-party .offer li, #view-events #ev-dinner .stepper li{font-size:16px}
@media (min-width:900px){
  #view-events :is(#ev-party, #ev-dinner) .ch-head .ch-t{padding:48px 48px}
  #view-events #ev-reviews .rev-row > *{flex-basis:calc((100% - 20px) / 3)}
  #view-events #ev-gallery .gal-row > *{flex-basis:calc((100% - 30px) / 4)}
  #view-events #ev-reviews .swipe-hint, #view-events #ev-reviews .gal-head .count{visibility:hidden}
  #view-events #ev-reviews .gal-head{margin-top:-22px; height:0; overflow:hidden}
}
#view-events #ev-faq{background:var(--shell); scroll-margin-top:110px}
.dce-faq-h{display:grid; gap:12px; margin-bottom:8px}
#view-events #ev-faq .more-q{margin-top:0; border-radius:18px; background:var(--sand); border:0}
#view-events #ev-faq .more-q > summary{min-height:64px; padding:16px 22px; font-family:var(--display); font-weight:400; font-size:21px}
#view-events #ev-faq .more-q > .faq{padding:0 12px 12px}
#view-events #ev-faq .more-q .qa{background:var(--shell); border-radius:14px}
#view-events #ev-faq .more-q > summary .mq-n{background:var(--shell)}
@media (min-width:900px){ #view-events #ev-faq .wrap.block{grid-template-columns:minmax(0,4fr) minmax(0,8fr); column-gap:56px; align-items:start} #view-events #ev-faq .dce-faq-h{grid-row:1 / span 3; position:sticky; top:120px} #view-events #ev-faq .more-q{grid-column:2} }
#view-events #ev-contacts{background:var(--sand)}
#view-events #ev-contacts .cc, #view-events #ev-contacts .dp-ask{background:var(--shell); border-radius:18px}
#view-events #ev-contacts .cc{padding:16px 18px}
#view-events #ev-contacts .c-map{border-radius:20px}
@media (max-width:599px){ #view-events #ev-contacts .cgrid.dpc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)} #view-events #ev-contacts .cgrid.dpc a[href^="mailto"]{grid-column:1 / -1} #view-events #ev-contacts .cc{padding:14px 14px} #view-events #ev-contacts .cc b{font-size:15px} #view-events #ev-contacts .cgrid.dpc a:is([href^="tel"],[href^="https://wa.me"]) b{white-space:nowrap; overflow-wrap:normal; font-size:14.5px} }
</style>'''

JS = ('<script id="design_celebrations-js">(function(){'
      'var sec=document.getElementById("ev-wed");if(!sec)return;'
      'var box=sec.querySelector(".dce-cards"),lis=sec.querySelectorAll(".dce-scale .ladder li"),cards=sec.querySelectorAll(".dce-card");'
      'if(!box||!lis.length||lis.length!==cards.length)return;'
      'function pick(i,user){for(var j=0;j<lis.length;j++){lis[j].classList.toggle("is-sel",j===i);lis[j].setAttribute("aria-pressed",j===i?"true":"false");cards[j].classList.toggle("is-sel",j===i);}'
      'box.classList.toggle("k-cu",cards[i].getAttribute("data-k")==="cu");'
      'if(user){if(window.umami&&typeof window.umami.track==="function"){try{window.umami.track("events-scale-"+cards[i].getAttribute("data-n"));}catch(x){}}'
      'var r=cards[i].getBoundingClientRect();if(r.top>window.innerHeight*.8){var y=window.pageYOffset+r.top-window.innerHeight*.45;'
      'try{window.scrollTo({top:y,behavior:"smooth"});}catch(x){window.scrollTo(0,y);}}}}'
      'var start=0;for(var k=0;k<cards.length;k++){if(cards[k].classList.contains("is-sel"))start=k;}'
      'Array.prototype.forEach.call(lis,function(li,i){li.setAttribute("role","button");li.tabIndex=0;'
      'li.addEventListener("click",function(){pick(i,true);});'
      'li.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();pick(i,true);}});});'
      'sec.classList.add("dce-js");pick(start,false);'
      'document.addEventListener("click",function(e){var t=e.target.closest&&e.target.closest("[data-dce-pkg]");if(!t)return;'
      'var f=document.getElementById("cel-form");if(f&&f.pkg)f.pkg.selectedIndex=+t.getAttribute("data-dce-pkg");});'
      '})();</script>')


# ---------------------------------------------------------------- helpers
def one(rx, text, name, flags=re.S):
    m = re.search(rx, text, flags)
    if m:
        return m.group(0)
    log.append(f'    !! NOT FOUND: {name}')
    return None


def section(html, sid):
    m = re.search(rf'<section class="[^"]*" id="{sid}"', html)
    if not m:
        log.append(f'    !! NOT FOUND: section {sid}')
        return None
    e = html.find('</section>', m.start())
    return html[m.start():e + len('</section>')]


def card(n, title, text, pkg):
    img, alt, pos, w, h = SIZES[n]
    if pkg:
        body, kind, how = pkg, 'pk', 'data-cel-open="Wedding" data-dce-pkg="%d"' % PKG_OPT[n]
    else:
        eb = 'For two' if n == '2' else f'Up to {n} guests'
        body = f'<div class="dce-cu"><span class="pkg-g">{eb}</span><span class="pkg-n">{title}</span><p>{text}</p></div>'
        kind = 'cu'
        how = 'data-cel-open="Elopement or vow renewal"' if n == '2' else 'data-cel-open="Wedding" data-dce-pkg="%d"' % PKG_OPT[n]
    on = ' is-sel' if n == DEFAULT else ''
    return (f'<article class="dce-card{on}" data-n="{n}" data-k="{kind}"><div class="dce-ph"><img src="/img/{img}" alt="{alt}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" style="object-position:{pos}"></div><div class="dce-cb">{body}'
            f'<button type="button" class="btn btn-main dce-plan" {how} data-umami-event="events-pkg-{n}">Plan your wedding {ARROW}</button></div></article>')


# ---------------------------------------------------------------- build
def build(h):
    # 0. our own assets out (they go back in at the end)
    h = re.sub(r'<link id="%s-font"[^>]*>' % SID, '', h)
    h = re.sub(r'<style id="%s-css">.*?</style>' % SID, '', h, flags=re.S)
    h = re.sub(r'<script id="%s-js">.*?</script>' % SID, '', h, flags=re.S)

    # 1. capacity: up to 120 guests; evening photos of the four settings
    for old, new, name in CAP + PLACES:
        if old in h:
            h = h.replace(old, new); log.append(f'    120 / photo — {name}: replaced')
        elif new not in h:
            log.append(f'    !! NOT FOUND: {name}')

    a = h.find('<header class="sec-hero"')
    b = h.find('<footer>')
    if a < 0 or b < a:
        log.append('    !! NOT FOUND: first screen / footer — layout not changed'); return assets(h)
    v = h[a:b]

    eyebrow = one(r'<span class="eyebrow">.*?</span>', v, 'eyebrow of the first screen')
    h1 = one(r'<h1>.*?</h1>', v, 'title of the first screen')
    pic = one(r'<picture>.*?</picture>', v, 'photo of the first screen')
    cta = re.search(r'<div class="hero-cta">.*?</div><!--/hero-cta-->', v, flags=re.S)
    cta = cta.group(0) if cta else HERO_BTNS
    nav = one(r'<nav class="navstrip.*?</nav>', v, 'navigation strip')
    lede = one(r'<p class="lede">.*?</p>', v, 'intro paragraph')
    doors = one(r'<div id="doors" class="doors">(?:<a class="door".*?</a>)+</div>', v, 'chooser cards (id="doors")')
    vcards = one(r'<div class="vcards">.*?</div></div></div>', v, 'the four settings')
    wed, rev, gal = section(v, 'ev-wed'), section(v, 'ev-reviews'), section(v, 'ev-gallery')
    party, dinner, contacts = section(v, 'ev-party'), section(v, 'ev-dinner'), section(v, 'ev-contacts')
    faqs = re.findall(r'<details class="more-q">.*?</details></div></details>', v, flags=re.S)
    if len(faqs) != 3:
        log.append(f'    !! NOT FOUND: three groups of questions (found {len(faqs)})')
    if None in (eyebrow, h1, pic, nav, lede, doors, vcards, wed, rev, gal, party, dinner, contacts) or len(faqs) != 3:
        log.append('    !! the page is not as expected — layout not changed'); return assets(h)

    label = one(r'<p class="label" id="ev-wed-h">.*?</p>', wed, 'weddings rubric')
    cht = one(r'<div class="ch-t">.*?</div></div>', wed, 'weddings title and intro')
    ladder = one(r'<ol class="ladder">.*?</ol>', wed, 'weddings scale')
    hint = one(r'<p class="pkg-hint">.*?</p>', wed, 'package hint')
    pkgs = re.findall(r'<div class="pkg">.*?</ul></div>', wed, flags=re.S)
    fine = one(r'<p class="fine">.*?</p>', wed, 'package fine print')
    wts = one(r'<div class="wts">.*?</span></span></div></div>', wed, 'weddings good to know')
    wcta = one(r'<div class="wk-cta">.*?</div>(?:<!--fxd:cel-note-wed-->.*?<!--/fxd:cel-note-wed-->)?', wed, 'weddings button')
    steps = re.findall(r'<li><span class="ld-n">(.*?)</span><span class="ld-x"><b>(.*?)</b><span>(.*?)</span></span></li>', ladder or '', flags=re.S)
    if len(pkgs) != 3:
        log.append(f'    !! NOT FOUND: three wedding packages (found {len(pkgs)})')
    if [s[0] for s in steps] != ORDER:
        log.append(f'    !! NOT FOUND: the scale 2 · 10 · 25 · 50 · 120 (found {[s[0] for s in steps]})')
    if None in (label, cht, ladder, hint, fine, wts, wcta) or len(pkgs) != 3 or [s[0] for s in steps] != ORDER:
        log.append('    !! the weddings block is not as expected — layout not changed'); return assets(h)

    again = 'id="dce-hero"' in v
    short = lede.replace(' What are you celebrating?', '')

    hero = ('<header class="sec-hero" id="dce-hero"><div class="dce-dip">'
            f'<figure class="dce-l"><img src="/img/{SIZES["2"][0]}" alt="{SIZES["2"][1]}" width="1300" height="1588" decoding="async" fetchpriority="high" style="object-position:54% 24%">'
            '<figcaption>from two of you</figcaption></figure>'
            f'<figure class="dce-r">{pic}<figcaption>to the whole hotel</figcaption></figure></div>'
            f'<div class="cap"><div class="wrap">{eyebrow}{h1}{short}{cta}</div></div></header>')

    if 'data-jump="ev-faq"' not in nav:
        link = '<a href="#ev-contacts" data-jump="ev-contacts"'
        if link in nav:
            nav = nav.replace(link, '<a href="#ev-faq" data-jump="ev-faq" data-ev="onpage-events-questions">Questions</a>' + link, 1)
        else:
            log.append('    !! NOT FOUND: on-page links (Questions not added)')

    what = ('<section class="dce-what" aria-labelledby="dce-what-h"><div class="dce-in"><div class="dce-what-h">'
            '<h2 class="dce-h2" id="dce-what-h">What are you <em class="dce-u">celebrating?</em></h2></div>'
            f'{doors}</div></section>')

    pk = dict(zip(['10', '25', '50'], pkgs))
    cards = ''.join(card(n, t, x, pk.get(n)) for n, t, x in steps)
    new_wed = ('<section class="band" id="ev-wed" aria-labelledby="ev-wed-h">'
               f'<div class="dce-scale"><div class="dce-in">{label}<div class="ch-head">{cht}</div>'
               '<div class="dce-q"><h3 class="dce-h3" id="dce-q-h">How many <em class="dce-u">of you?</em></h3><p>Choose a size to see what fits.</p></div>'
               f'{ladder}<p class="dce-rooms"><b>32 rooms</b> for your guests: around 64 can stay in the same place as the party.</p></div></div>'
               '<div class="dce-pkz"><div class="dce-in"><div class="dce-pkz-h"><h3 class="dce-h3">Wedding <em class="dce-u">packages</em></h3>'
               f'{hint}</div><div class="dce-cards">{cards}</div></div></div>'
               f'<div class="dce-know"><div class="dce-in">{fine}<p class="ch-sub">Good to know</p>{wts}{wcta}</div></div></section>')

    eve = ('<section class="dce-eve" id="ev-places" aria-labelledby="dce-eve-h"><div class="dce-in">'
           '<p class="dce-eb">Where it happens</p><h2 class="dce-h2" id="dce-eve-h">One evening, <em class="dce-u">four settings</em></h2>'
           f'{vcards}</div></section>')

    for q in faqs:
        party, dinner = party.replace(q, ''), dinner.replace(q, '')
    faq = ('<section class="band" id="ev-faq" aria-labelledby="dce-faq-h"><div class="wrap block dp-w"><div class="dce-faq-h">'
           '<p class="dce-eb">Questions</p><h2 class="dce-h2" id="dce-faq-h">Before you <em class="dce-u">plan</em></h2></div>'
           + ''.join(faqs) + '</div></section>')

    if not again:
        facts = re.search(r'<div class="spa-facts facts3">.*?</div></div>', v, flags=re.S)
        log.append('    old facts row (From 2 / 32 rooms / 4 settings): merged into the scale and the settings block' if facts
                   else '    !! NOT FOUND: old facts row (nothing to merge)')

    new_v = (hero + nav + '\n' + what + new_wed + eve + rev + gal + party + dinner + faq + contacts)
    log.append('    rebuilt (already in the new design)' if again else
               '    first screen diptych · chooser · scale · packages (5 cards, 3 packages in full) · four settings · reviews · gallery · parties · private dinners · questions · contacts')
    h = h[:a] + new_v + h[b:]
    return assets(h)


def assets(h):
    if '</head>' in h and '</body>' in h:
        h = h.replace('</head>', FONT + CSS + '</head>', 1)
        i = h.rfind('</body>')
        h = h[:i] + JS + h[i:]
    else:
        log.append('    !! NOT FOUND: </head> or </body>')
    return h


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('celebrations')
    new = build(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8'); log.append('    written')
    else:
        log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
