#!/usr/bin/env python3
"""design_plan_transfer.py — the chosen design of two pages (choice file 16–17 Dec 2026, items 6 and 7).

All-Inclusive Plan (public/all-inclusive/index.html):
  B1 first screen: the signed check "To pay US$0.00" (an illustration, no menu prices) + title, lede, buttons
  A2 + A3 four frames of the day, drinks, minibar, the total line
  C2 the line from check-in (3 PM) to check-out (12 PM)
  B2 what's included / not included  ->  B3 price
  then, in the same visual language (polish pass, 17 Dec): How to add it (Ocean waves), FAQ (Sand waves),
  Make more of it (Shell). Their content is the page's own; the FAQ items and the three links are kept as they are.

Airport transfer (public/airport-transfer/index.html):
  A1 first screen: the route line Montego Bay (MBJ) -> Negril FootePrints Hotel + facts strip + the two buttons
  B2 the path of four steps  ->  B3 finale "See you by the water."
  C3 the distance ruler + "Driving yourself?"
  then Make more of it, restyled (Sand).

Every text is the page's own wording (as fix_daypass_spa_etc.py leaves it) or a fact from the hotel passport.

Run order: ... audit_fixes.py -> fix_*.py -> fix_sitewide.py -> design_plan_transfer.py -> menu_sync.py
Usage: python3 build/design_plan_transfer.py      (touches only the two pages; re-runnable)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public'
SID = 'design_plan_transfer'
log = []

BOOK = 'https://direct-book.com/properties/footeprintshotelnegril?locale=en&currency=USD&utm_source=website&utm_medium=site&utm_campaign='
AI_MAIL = ('mailto:reservations@negrilfooteprints.com?subject=All-Inclusive%20Plan&body=Hello!%20I%E2%80%99d%20like%20to%20add%20the%20'
           'All-Inclusive%20Plan%20to%20my%20stay.%0A%0AName%3A%0ADates%20of%20my%20stay%3A%0AAdults%20(13%20and%20over)%3A%0A'
           'Children%204%20to%2012%3A%0AChildren%203%20and%20under%3A%0A')
TR_MAIL = ('mailto:reservations@negrilfooteprints.com?subject=Airport%20transfer&body=Hello%20FootePrints!%20I%E2%80%99d%20like%20to%20book%20'
           'an%20airport%20transfer.%0A%0AName%3A%0ADates%20of%20my%20stay%3A%0AFlight%20number%20and%20arrival%20time%3A%0A'
           'Number%20of%20people%3A%0AOne%20way%20or%20round%20trip%3A%0A')
ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def ico(path, cls='dpt-ico'):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{path}</svg>')


I_MEALS = '<path d="M7 3v7a2 2 0 0 0 2 2v9M5 3v5M9 3v5M17 3c-1.7 1.5-2.5 3.6-2.5 6.5V13H17v8"/>'
I_GLASS = '<path d="M6 4h12l-1.2 6.5a4.9 4.9 0 0 1-9.6 0L6 4zM12 15v5M8.5 20h7"/>'
I_FRIDGE = '<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M6 10h12M9 6.5V8M9 13v3"/>'
I_CUP = '<path d="M5 8h11v5a5.5 5.5 0 0 1-11 0zM16 9.5h1.5a2.2 2.2 0 0 1 0 4.4H16M4 20.5h13"/>'
I_NO = '<circle cx="12" cy="12" r="8.5"/><path d="M9 9l6 6M15 9l-6 6"/>'
I_TICK = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
I_PLANE = '<path d="M10.5 13.5 3 11l1.5-1.5 7 .5 4.5-5c1-1 2.6-1.2 3.4-.4.8.8.6 2.4-.4 3.4l-5 4.5.5 7L13 21l-2.5-7.5zM7 15l-2.5.5M9 17l-.5 2.5"/>'
I_MAILI = '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>'
I_CAR = ('<path d="M3 13l1.8-5a2 2 0 0 1 1.9-1.4h10.6A2 2 0 0 1 19.2 8L21 13v4.5h-2.5M3 13v4.5h2.5M3 13h18M8 17.5h8"/>'
         '<circle cx="6.8" cy="17.5" r="1.6"/><circle cx="17.2" cy="17.5" r="1.6"/>')
I_SHADE = '<path d="M12 3.5a9 9 0 0 1 9 9H3a9 9 0 0 1 9-9z"/><path d="M12 12.5v6.5a2 2 0 0 0 4 0"/>'

FONT = ('<link id="design_plan_transfer-font" rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap">')

# ---------------------------------------------------------------- CSS shared by the two pages
CSS_COMMON = r'''
/* design_plan_transfer.py — All-Inclusive Plan and Airport transfer, chosen design */
.dpt .dpt-in{max-width:1200px; margin:0 auto; padding-inline:20px}
@media (min-width:900px){ .dpt .dpt-in{padding-inline:32px} }
.dpt .dpt-u, .dpt h1 .h1b{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px}
.dpt h1 .h1b{display:block; width:fit-content}
.dpt .dpt-eb{margin:0; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink); display:flex; align-items:center; gap:16px}
.dpt .dpt-eb.line::after{content:""; flex:1; height:1px; background:currentColor; opacity:.28}
.dpt .dpt-h2{margin:14px 0 0; padding:0; border:0; font-family:var(--display); font-weight:400; font-size:clamp(28px,3.5vw,40px); line-height:1.14; letter-spacing:-.012em; color:inherit; text-wrap:balance}
.dpt .dpt-btn{display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:54px; padding:8px 30px; border-radius:999px; background:var(--seafoam); color:var(--ocean-deep); border:1.5px solid var(--seafoam); font:600 16.5px/1.25 var(--body); text-decoration:none; text-align:center; transition:background .15s, border-color .15s}
.dpt .dpt-btn:hover{background:#6ec7af; border-color:#6ec7af}
.dpt .dpt-btn.ghost{background:transparent; color:var(--ink); border-color:rgba(22,52,58,.45); font-weight:600}
.dpt .dpt-btn.ghost:hover{background:rgba(22,52,58,.06); border-color:var(--ink)}
.dpt .on-dark .dpt-btn.ghost{color:#fff; border-color:rgba(255,255,255,.6)}
.dpt .on-dark .dpt-btn.ghost:hover{background:rgba(255,255,255,.1); border-color:#fff}
.dpt .dpt-btn:focus-visible, .dpt .dpt-a:focus-visible{outline:3px solid var(--ocean); outline-offset:3px}
.dpt .on-dark .dpt-btn:focus-visible, .dpt .on-dark .dpt-a:focus-visible{outline-color:#fff}
.dpt .dpt-a{display:inline-block; padding-block:12px; margin-block:-12px; color:var(--seafoam-ink); font-weight:600; text-decoration:underline; text-underline-offset:3px; overflow-wrap:anywhere}
.dpt .on-dark .dpt-a{color:var(--seafoam)}
.dpt .dpt-ico{width:24px; height:24px; flex:none}
.dpt .dpt-sec{padding-block:54px 58px}
@media (min-width:900px){ .dpt .dpt-sec{padding-block:80px 84px} }
.dpt .dpt-sec[id], .dpt section[id]{scroll-margin-top:70px}
.dpt .dpt-hh{display:grid; gap:14px; margin-bottom:30px}
.dpt .dpt-hh p{margin:0; color:var(--ink-soft); font-size:16.5px; line-height:1.55; max-width:52ch}
@media (min-width:900px){ .dpt .dpt-hh{grid-template-columns:1fr minmax(0,430px); align-items:end; gap:40px; margin-bottom:42px} }
.dpt .dpt-hero .hero-cta, .dpt .dpt-hero .hero-note{display:none}
.dpt .dpt-hero h1{max-width:none; font-size:clamp(34px,8.8vw,46px); line-height:1.1; letter-spacing:-.012em}
@media (min-width:900px){ .dpt .dpt-hero h1{font-size:clamp(42px,3.6vw,50px)} }
.dpt .dpt-hero .eyebrow{font:600 12px/1.4 var(--body); letter-spacing:.24em; text-transform:uppercase}
.dpt .dpt-cta{display:flex; flex-wrap:wrap; gap:12px; margin-top:6px}
@media (max-width:559px){ .dpt .dpt-cta .dpt-btn{flex:1 1 100%} }
/* ---- polish pass: the sections after the chosen blocks, in the same language */
.dpt .dpt-h2.gap{margin-bottom:30px}
@media (min-width:900px){ .dpt .dpt-h2.gap{margin-bottom:42px} }
.dpt .dpt-dark{background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat; color:#fff}
.dpt .dpt-dark .dpt-eb{color:var(--seafoam)}
.dpt .dpt-ways{list-style:none; margin:0 0 30px; padding:0; display:grid; gap:14px}
.dpt .dpt-ways li{background:rgba(10,44,50,.42); border:1px solid rgba(255,255,255,.16); border-radius:22px; padding:24px 22px 26px}
.dpt .dpt-ways .ic{display:grid; place-items:center; width:46px; height:46px; border-radius:50%; background:var(--seafoam); color:var(--ocean-deep)}
.dpt .dpt-ways .ic .dpt-ico{width:22px; height:22px}
.dpt .dpt-ways h3{margin:18px 0 8px; font-family:var(--display); font-weight:400; font-size:24px; line-height:1.2; color:#fff}
.dpt .dpt-ways p{margin:0; font-size:16px; line-height:1.55; color:rgba(255,255,255,.88)}
.dpt .dpt-ways p b{font-weight:600; color:#fff}
.dpt .dpt-ways .dpt-a{font-size:clamp(13.5px,3.9vw,16px)}
@media (min-width:900px){
  .dpt .dpt-ways{grid-template-columns:repeat(3,minmax(0,1fr)); gap:22px; margin-bottom:36px}
  .dpt .dpt-ways li{padding:30px 30px 32px}
}
.dpt .dpt-faq{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat; color:var(--ink)}
.dpt .dpt-faq-g{display:grid; gap:26px}
.dpt .dpt-faq-h .fc-mail{margin:16px 0 0; font-size:15.5px; line-height:1.6; color:var(--ink-soft); max-width:36ch}
.dpt .dpt-faq-h .fc-mail a{display:inline-block; padding-block:12px; margin-block:-12px; overflow-wrap:anywhere}
.dpt .dpt-faq .faq{display:grid; gap:10px; max-width:none; min-width:0}
.dpt .dpt-faq .qa{background:var(--shell); border-radius:18px}
.dpt .dpt-faq .qa summary{padding:18px 20px; min-height:60px; box-sizing:border-box; font-size:16.5px; line-height:1.35; color:var(--ink)}
.dpt .dpt-faq .qa summary:focus-visible{outline:3px solid var(--ocean); outline-offset:2px; border-radius:18px}
.dpt .dpt-faq .qa .ans{padding:0 20px 20px}
.dpt .dpt-faq .qa .ans p{font-size:16px; line-height:1.6; max-width:62ch}
.dpt .dpt-faq .qa .ans a{display:inline-block; padding-block:12px; margin-block:-12px; color:var(--seafoam-ink); font-weight:600; text-decoration:underline; text-underline-offset:3px}
@media (min-width:1000px){
  .dpt .dpt-faq-g{grid-template-columns:minmax(0,340px) minmax(0,1fr); gap:72px; align-items:start}
  .dpt .dpt-faq-h{position:sticky; top:96px}
  .dpt .dpt-faq .qa summary{padding:20px 26px; font-size:17.5px}
  .dpt .dpt-faq .qa .ans{padding:0 26px 24px}
}
.dpt .dpt-more{background:var(--shell); color:var(--ink); --dpt-card:var(--sand); --dpt-card-h:#e6e0d4}
.dpt .dpt-more.sand{background:var(--sand); --dpt-card:var(--shell); --dpt-card-h:#fff}
.dpt .dpt-more .more-img{display:grid; grid-template-columns:minmax(0,1fr); gap:12px}
.dpt .dpt-more .more-img a{position:relative; display:grid; grid-template-columns:118px minmax(0,1fr); grid-template-rows:auto; align-items:stretch; min-height:104px; background:var(--dpt-card); border-radius:20px; overflow:hidden; color:var(--ink); text-decoration:none; transition:background .15s, transform .2s}
.dpt .dpt-more .more-img a:hover{background:var(--dpt-card-h)}
.dpt .dpt-more .more-img a:focus-visible{outline:3px solid var(--ocean); outline-offset:3px}
.dpt .dpt-more .more-img img{display:block; position:absolute; left:0; top:0; width:118px; height:100%; min-height:0; aspect-ratio:auto; object-fit:cover}
.dpt .dpt-more .more-img .mi-t{grid-column:2; display:grid; gap:5px; align-content:center; padding:16px 18px}
.dpt .dpt-more .more-img .t{font-family:var(--display); font-size:19px; line-height:1.2; color:var(--ink)}
.dpt .dpt-more .more-img .t svg{color:var(--seafoam-ink); margin-left:2px; transition:transform .2s}
.dpt .dpt-more .more-img a:hover .t svg{transform:translateX(4px)}
.dpt .dpt-more .more-img .m{font-size:14.5px; line-height:1.45; color:var(--ink-soft)}
@media (min-width:760px){
  .dpt .dpt-more .more-img{grid-template-columns:repeat(3,minmax(0,1fr)); gap:22px}
  .dpt .dpt-more .more-img a{grid-template-columns:minmax(0,1fr); grid-template-rows:auto 1fr; border-radius:22px}
  .dpt .dpt-more .more-img a:hover{transform:translateY(-3px)}
  .dpt .dpt-more .more-img img{position:static; width:100%; height:auto; aspect-ratio:4 / 3}
  .dpt .dpt-more .more-img .mi-t{grid-column:auto; align-content:start; padding:20px 18px 22px}
  .dpt .dpt-more .more-img .t{font-size:18.5px}
  .dpt .dpt-more .more-img .m{font-size:15px}
}
@media (min-width:1100px){
  .dpt .dpt-more .more-img .mi-t{padding:22px 24px 26px}
  .dpt .dpt-more .more-img .t{font-size:24px}
  .dpt .dpt-more .more-img .m{font-size:15.5px}
}
@media (prefers-reduced-motion:reduce){ .dpt .dpt-more .more-img a, .dpt .dpt-more .more-img .t svg{transition:none} .dpt .dpt-more .more-img a:hover{transform:none} }
'''

# ---------------------------------------------------------------- All-Inclusive Plan
CSS_AI = r'''<style id="design_plan_transfer-css">''' + CSS_COMMON + r'''
/* ---- B1 first screen: the check */
#view-allinclusive > #dpt-ai-hero{display:block; min-height:0; overflow:visible; color:var(--ink); background:var(--sand) url(/img/d-daypass-waves-sand.webp) center top/cover no-repeat}
.dai-hero{display:grid; gap:34px; padding-block:34px 50px}
.dai-text{display:grid; gap:16px; align-content:center; min-width:0}
#dpt-ai-hero .eyebrow{color:var(--seafoam-ink)}
#dpt-ai-hero h1{color:var(--ink)}
.dai-lede{margin:0; font-size:17px; line-height:1.6; color:var(--ink-soft); max-width:54ch}
.dai-lede b{font-weight:600; color:var(--ink)}
.dai-note{margin:2px 0 0; font-size:14.5px; line-height:1.55; color:var(--ink-soft); max-width:50ch}
.dai-vis{position:relative; margin:0 auto; width:100%; max-width:430px; padding:44px 0 16px}
.dai-ph{position:absolute; right:0; top:0; width:62%; height:82%; border-radius:999px 999px 20px 20px; background:var(--sand) url(/img/d-allinclusive-lunch.webp) center 62%/cover no-repeat}
.dai-chk{position:relative; width:78%; max-width:330px; background:var(--shell); border-radius:6px; padding:26px 22px 22px; box-shadow:0 26px 60px rgba(10,44,50,.22); transform:rotate(-3deg); font-size:14.5px; line-height:1.4; color:var(--ink)}
.dai-chk::after{content:""; position:absolute; left:0; right:0; bottom:-9px; height:10px; background:linear-gradient(135deg,var(--shell) 50%,transparent 50%) 0 0/14px 10px, linear-gradient(225deg,var(--shell) 50%,transparent 50%) 0 0/14px 10px}
.dai-chk .hd{text-align:center; border-bottom:1.5px dashed rgba(22,52,58,.3); padding-bottom:14px; margin-bottom:10px}
.dai-chk .hd b{font-family:var(--display); font-weight:400; font-size:21px; display:block}
.dai-chk .hd small{font-size:11px; letter-spacing:.2em; text-transform:uppercase; color:var(--ink-soft)}
.dai-chk .r{display:flex; justify-content:space-between; gap:10px; padding:5px 0}
.dai-chk .r span:last-child{color:var(--seafoam-ink); font-style:italic; font-family:var(--display); font-size:15px; white-space:nowrap}
.dai-chk .tot{border-top:1.5px dashed rgba(22,52,58,.3); margin-top:10px; padding-top:12px; display:flex; justify-content:space-between; align-items:baseline; font-weight:600}
.dai-chk .tot b{font-family:var(--display); font-weight:400; font-size:clamp(28px,8vw,34px)}
.dai-chk .sg{margin-top:46px; border-top:1px solid rgba(22,52,58,.5); padding-top:6px; font-size:11px; letter-spacing:.16em; text-transform:uppercase; color:var(--ink-soft); position:relative}
.dai-chk .sg i{position:absolute; left:14px; bottom:20px; font-family:var(--display); font-style:italic; font-weight:300; font-size:25px; color:var(--ocean); letter-spacing:0; text-transform:none}
.dai-chk .il{font-size:12px; line-height:1.45; color:var(--ink-soft); margin:12px 0 0; text-align:center}
@media (min-width:900px){
  .dai-hero{grid-template-columns:minmax(0,1fr) minmax(0,480px); gap:48px; align-items:center; padding-block:56px 84px}
  .dai-lede{font-size:18px}
  .dai-vis{max-width:none; height:600px; padding:0; margin:0}
  .dai-ph{width:360px; height:520px; max-width:72%}
  .dai-chk{position:absolute; left:0; bottom:0; width:330px; padding:30px 28px 26px}
}
/* ---- A2 + A3 one day on the plan */
#dpt-ai-day{background:var(--shell)}
.dai-fr4{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:12px; list-style:none; margin:0; padding:0}
.dai-f{position:relative; min-height:300px; border-radius:20px; overflow:hidden; background:var(--ocean) center/cover no-repeat; color:#fff; display:flex; flex-direction:column; justify-content:space-between; padding:16px 16px 18px; isolation:isolate}
.dai-f::after{content:""; position:absolute; inset:0; z-index:-1; background:linear-gradient(180deg,rgba(10,44,50,.62) 0,rgba(10,44,50,0) 26%,rgba(10,44,50,0) 40%,rgba(10,44,50,.74) 68%,rgba(10,44,50,.96) 100%)}
.dai-f .t{font:600 12px/1.3 var(--body); letter-spacing:.18em; text-transform:uppercase}
.dai-f h3{font-family:var(--display); font-weight:400; font-size:23px; line-height:1.2; margin:0 0 5px; color:#fff}
.dai-f p{margin:0; font-size:13.5px; line-height:1.45; color:rgba(255,255,255,.92)}
.dai-all{margin:40px 0 0; text-align:center; font-family:var(--display); font-size:clamp(26px,3vw,34px); line-height:1.2; color:var(--ink)}
@media (min-width:760px){
  .dai-fr4{grid-template-columns:repeat(4,minmax(0,1fr)); gap:18px}
  .dai-f{min-height:clamp(380px,38vw,470px); border-radius:22px; padding:20px 22px 22px}
  .dai-f:nth-child(even){margin-top:36px}
  .dai-f:nth-child(odd){margin-bottom:36px}
  .dai-f h3{font-size:25px}
  .dai-f p{font-size:14.5px}
  .dai-all{margin-top:56px}
}
/* ---- C2 from check-in to check-out */
#ai-how{background:var(--sand)}
.dai-days{display:none}
.dai-line{list-style:none; margin:0; padding:0; display:grid}
.dai-line li{position:relative; padding:0 0 26px 34px}
.dai-line li:last-child{padding-bottom:0}
.dai-line li::before{content:""; position:absolute; left:4px; top:6px; bottom:-6px; width:8px; background:var(--seafoam)}
.dai-line li:first-child::before{border-radius:999px 999px 0 0}
.dai-line li.mid::before{background:repeating-linear-gradient(180deg,var(--seafoam) 0 8px,rgba(125,211,188,.4) 8px 16px)}
.dai-line li.off::before{background:none; border:1.6px dashed rgba(22,52,58,.45); border-top:0; border-radius:0 0 999px 999px; bottom:0}
.dai-line li::after{content:""; position:absolute; left:-2px; top:5px; width:20px; height:2px; background:var(--ocean)}
.dai-line li.mid::after{display:none}
.dai-line small{display:block; font:600 12px/1.4 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam-ink)}
.dai-line .day{display:block; font:600 11.5px/1.4 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--ink-soft); margin-bottom:6px}
.dai-line b{display:block; font-family:var(--display); font-weight:400; font-size:22px; line-height:1.2; margin:5px 0 5px; color:var(--ink)}
.dai-line p{margin:0; font-size:15px; line-height:1.5; color:var(--ink-soft); max-width:46ch}
.dai-line p strong{font-weight:600; color:var(--ink)}
@media (min-width:1000px){
  .dai-days{display:grid; grid-template-columns:4.1fr 2.1fr; margin:0 0 16px; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--ink-soft)}
  .dai-line{grid-template-columns:1.1fr 1fr 1fr 1fr 1.1fr 1fr}
  .dai-line li{padding:44px 22px 0 0}
  .dai-line li:last-child{padding-right:0}
  .dai-line li::before{left:0; right:0; top:0; bottom:auto; width:auto; height:20px}
  .dai-line li:first-child::before{border-radius:999px 0 0 999px}
  .dai-line li.mid::before{background:repeating-linear-gradient(90deg,var(--seafoam) 0 10px,rgba(125,211,188,.4) 10px 20px)}
  .dai-line li.off::before{border:1.6px dashed rgba(22,52,58,.45); border-left:0; border-radius:0 999px 999px 0; bottom:auto}
  .dai-line li::after{left:-1px; top:-9px; width:1.6px; height:38px}
  .dai-line .day{display:none}
  .dai-line p{font-size:14.5px}
}
/* ---- B2 included / not included */
#ai-inc{background:var(--shell)}
.dai-two{display:grid; gap:16px; margin-top:28px}
.dai-c{border-radius:22px; padding:28px 22px}
.dai-c.y{background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat; color:#fff}
.dai-c.n{background:var(--sand); color:var(--ink)}
.dai-c h3{font-family:var(--display); font-weight:400; font-size:26px; line-height:1.2; margin:0 0 18px; color:inherit}
.dai-c ul{list-style:none; margin:0; padding:0}
.dai-c.y li{display:flex; gap:16px; padding:15px 0; border-top:1px solid rgba(255,255,255,.2); font-size:16px; line-height:1.5; align-items:flex-start; color:rgba(255,255,255,.9)}
.dai-c.y li b{font-weight:600; color:#fff}
.dai-c.y .dpt-ico{color:var(--seafoam); margin-top:1px; width:26px; height:26px}
.dai-c.n p{margin:0 0 14px; color:var(--ink-soft); font-size:16px}
.dai-c.n li{display:flex; gap:14px; align-items:center; padding:11px 0; border-top:1px solid rgba(22,52,58,.12); font-size:16px; line-height:1.4}
.dai-c.n .dpt-ico{color:var(--ink-soft); width:22px; height:22px}
@media (min-width:900px){
  .dai-two{grid-template-columns:1.5fr 1fr; gap:22px; margin-top:36px}
  .dai-c{padding:36px 38px}
  .dai-c h3{font-size:28px; margin-bottom:22px}
}
/* ---- B3 price */
#dpt-ai-price{background:var(--shell); padding-block:0 60px}
@media (min-width:900px){ #dpt-ai-price{padding-block:0 90px} }
.dai-pb{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat; border-radius:22px; padding:26px 22px 28px; display:grid; gap:22px}
.dai-pb h2{position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; border:0; padding:0; margin:-1px}
.dai-prices{list-style:none; margin:0; padding:0; display:grid}
.dai-prices li{display:grid; grid-template-columns:118px 1fr; gap:14px; align-items:center; padding:13px 0; border-bottom:1px solid rgba(22,52,58,.14)}
.dai-prices b{font-family:var(--display); font-weight:400; font-size:32px; line-height:1.1; color:var(--ink); white-space:nowrap}
.dai-prices span{font-size:14.5px; line-height:1.4; color:var(--ink-soft)}
.dai-ex{font-size:16px; line-height:1.55; color:var(--ink)}
.dai-ex p{margin:0 0 18px}
.dai-ex strong{font-weight:600}
@media (max-width:559px){ .dai-ex .dpt-btn{width:100%} }
@media (min-width:760px){
  .dai-pb{padding:36px 40px; gap:26px}
  .dai-prices{grid-template-columns:repeat(3,minmax(0,1fr)); gap:0 32px}
  .dai-prices li{display:block; padding:0; border:0; max-width:230px}
  .dai-prices b{display:block; font-size:42px}
  .dai-prices span{display:block; margin-top:5px}
  .dai-ex{border-top:1px solid rgba(22,52,58,.2); padding-top:24px}
  .dai-ex p{max-width:60ch}
}
@media (min-width:1200px){
  .dai-pb{grid-template-columns:auto minmax(0,1fr); gap:0 44px; padding:40px 44px; align-items:center}
  .dai-prices{grid-template-columns:repeat(3,auto); gap:0 40px}
  .dai-prices li{max-width:210px}
  .dai-ex{border-top:0; padding-top:0; border-left:1px solid rgba(22,52,58,.2); padding-left:44px}
}
</style>'''

AI_EXPECT = [
    'Negril FootePrints Hotel is a boutique hotel, <b>not an all-inclusive resort</b>. Every room rate already includes continental breakfast.',
    '<b>For two adults that is US$330 per night, on top of your room rate.</b> These are final prices: no tax or service charge is added.',
    'children 3 and under, sharing the room with two adults on the plan',
    'The plan starts when you check in at <b>3 PM</b>. Lunch is served until 6 PM, so your first day includes lunch and dinner, and breakfast the next morning. It ends at check-out at <b>12 PM</b>.',
    'A late check-out extends your room, not the plan, so lunch on your departure day is charged separately.',
    'Meals and drinks covered by the plan are not charged to you.',
    '<span>Experiences marked as extra</span>',
    'Email us to add the plan</a>',
]


def ai_hero(book):
    rows = ''.join(f'<div class="r"><span>{a}</span><span>{b}</span></div>' for a, b in (
        ('Lunch for two', 'on the plan'), ('Two cocktails', 'on the plan'), ('Fresh juice', 'on the plan'),
        ('Coffee', 'on the plan'), ('Tax and service', 'nothing added')))
    return (
        '<header class="sec-hero dpt-hero" id="dpt-ai-hero"><div class="dpt-in dai-hero"><div class="dai-text">'
        '<span class="eyebrow">All-Inclusive Plan</span>'
        '<h1>Meals and drinks covered, <span class="h1b">for your whole stay.</span></h1>'
        '<p class="dai-lede">Negril FootePrints Hotel is a boutique hotel, <b>not an all-inclusive resort</b>. Every room rate already includes '
        'continental breakfast. If you’d rather not think about the bill at all, add the <b>All-Inclusive Plan</b> to your stay.</p>'
        '<div class="dpt-cta">'
        f'<a class="dpt-btn" href="{book}" target="_blank" rel="noopener" data-umami-event="ai-hero-book">Book your room</a>'
        '<a class="dpt-btn ghost" href="#ai-add" data-jump="ai-add" data-ev="ai-hero-how">How to add the plan</a></div>'
        '<p class="dai-note">Booking online? Add the All-Inclusive Plan as an extra when you book. Already booked? '
        f'<a class="dpt-a" href="{AI_MAIL}" data-umami-event="ai-email">Email us to add the plan</a>.</p>'
        '</div>'
        '<figure class="dai-vis" aria-label="Illustration: a guest check on the All-Inclusive Plan, with nothing to pay">'
        '<div class="dai-ph" role="img" aria-label="Lunch at Blushy’s Bar &amp; Grill, by the loungers"></div>'
        '<div class="dai-chk"><div class="hd"><b>Blushy’s Bar &amp; Grill</b><small>Lunch · guest check</small></div>'
        f'{rows}'
        '<div class="tot"><span>To pay</span><b>US$0.00</b></div>'
        '<div class="sg"><i>Sign as usual</i>Guest signature</div>'
        '<p class="il">Illustration only.</p>'
        '</div></figure>'
        '</div></header>')


def ai_body(book):
    frames = [
        ('7:30 – 11 AM', 'Breakfast', 'At Blushy’s Bar &amp; Grill, with Jamaican Blue Mountain coffee.', 'd-daypass-breakfast.webp', '50% 50%'),
        ('11 AM – 6 PM', 'Lunch', 'At Blushy’s Bar &amp; Grill.', 'd-dining-lunch-loungers.webp', '50% 60%'),
        ('By the glass', 'Drinks', 'Cocktails, beer, wine and spirits, by the glass.', 'd-daypass-happyhour.webp', '50% 50%'),
        ('6 – 10 PM', 'Dinner', 'At Gatsby’s Restaurant. Last seating is at 9 PM.', 'd-daypass-dinner.webp', '50% 50%'),
    ]
    fr = ''.join(f'<li class="dai-f" style="background-image:url(/img/{img});background-position:{pos}"><span class="t">{t}</span>'
                 f'<div><h3>{h}</h3><p>{p}</p></div></li>' for t, h, p, img, pos in frames)
    day = (
        '<section class="dpt-sec" id="dpt-ai-day" aria-labelledby="dpt-ai-day-h"><div class="dpt-in">'
        '<p class="dpt-eb line">One day on the plan</p>'
        '<div class="dpt-hh"><h2 class="dpt-h2" id="dpt-ai-day-h">From the first coffee <em class="dpt-u">to the last glass</em></h2>'
        '<p>Sign your check as usual at Blushy’s Bar &amp; Grill and Gatsby’s Restaurant. Meals and drinks covered by the plan are not charged to you.</p></div>'
        f'<ul class="dai-fr4">{fr}</ul>'
        '<p class="dai-all">All of it <em class="dpt-u">on the plan.</em></p>'
        '</div></section>\n')

    steps = [
        ('', 'Arrival day', '3 PM', 'Check-in', 'The plan starts when you check in at <strong>3 PM</strong>.'),
        ('', '', 'Until 6 PM', 'Lunch', 'Lunch is served until 6 PM, so your first day includes lunch and dinner.'),
        ('', '', '6 – 10 PM', 'Dinner', 'At Gatsby’s Restaurant, on the plan from your first evening.'),
        ('mid', '', 'In between', 'Your whole stay', 'All meals, drinks and your minibar, for everyone staying in your room.'),
        ('', 'Departure day', '7:30 – 11 AM', 'Breakfast', 'Breakfast the next morning, and on the morning you leave.'),
        ('off', '', '12 PM', 'Check-out', 'The plan ends at check-out at <strong>12 PM</strong>. A late check-out extends your room, not the plan, '
                                           'so lunch on your departure day is charged separately.'),
    ]
    lis = ''.join(f'<li{(" class=" + chr(34) + c + chr(34)) if c else ""}>' + (f'<span class="day">{d}</span>' if d else '')
                  + f'<small>{t}</small><b>{h}</b><p>{p}</p></li>' for c, d, t, h, p in steps)
    how = (
        '<section class="dpt-sec" id="ai-how" aria-labelledby="ai-how-h"><div class="dpt-in">'
        '<p class="dpt-eb line">How it works</p>'
        '<div class="dpt-hh"><h2 class="dpt-h2" id="ai-how-h">From check-in <em class="dpt-u">to check-out</em></h2>'
        '<p>The plan is for your <b>whole stay</b> and for <b>everyone staying in your room</b>.</p></div>'
        '<div class="dai-days" aria-hidden="true"><span>Arrival day</span><span>Departure day</span></div>'
        f'<ol class="dai-line">{lis}</ol>'
        '</div></section>\n')

    yes = ''.join(f'<li>{ico(p)}<span>{t}</span></li>' for p, t in (
        (I_MEALS, '<b>Breakfast, lunch and dinner</b>'),
        (I_GLASS, '<b>Drinks:</b> water, soft drinks, juices, coffee and tea, beer, wine by the glass, cocktails and all spirits by the glass'),
        (I_FRIDGE, '<b>Your minibar</b>, restocked once a day')))
    no = ''.join(f'<li>{ico(I_NO)}<span>{t}</span></li>' for t in (
        'Bottles of alcohol', 'Treatments at Audrey’s Spa', 'Airport transfers', 'Excursions', 'Experiences marked as extra'))
    inc = (
        '<section class="dpt-sec" id="ai-inc" aria-labelledby="ai-inc-h"><div class="dpt-in">'
        '<p class="dpt-eb line">What the plan covers</p>'
        '<h2 class="dpt-h2" id="ai-inc-h">Three things in, <em class="dpt-u">and a short list out</em></h2>'
        '<div class="dai-two">'
        f'<div class="dai-c y"><h3>What’s included</h3><ul>{yes}</ul></div>'
        f'<div class="dai-c n"><h3>Not included</h3><p>Anything not listed as included, for example:</p><ul>{no}</ul></div>'
        '</div></div></section>\n')

    price = (
        '<section id="dpt-ai-price" aria-labelledby="dpt-ai-price-h"><div class="dpt-in"><div class="dai-pb">'
        '<h2 id="dpt-ai-price-h">Price of the All-Inclusive Plan</h2>'
        '<ul class="dai-prices">'
        '<li><b>US$165</b><span>per adult (13 and over), per night</span></li>'
        '<li><b>US$100</b><span>per child 4 to 12, per night</span></li>'
        '<li><b>Free</b><span>children 3 and under, sharing the room with two adults on the plan</span></li></ul>'
        '<div class="dai-ex"><p><strong>For two adults that is US$330 per night, on top of your room rate.</strong> '
        'These are final prices: no tax or service charge is added.</p>'
        f'<a class="dpt-btn" href="{book}" target="_blank" rel="noopener" data-umami-event="ai-book">Book your room</a></div>'
        '</div></div></section>\n')
    return '<!--dpt:ai-->' + day + how + inc + price + '<!--/dpt:ai-->'


# ---------------------------------------------------------------- Airport transfer
COAST = ('M665.0,94.1 C660.3,93.6 652.2,94.0 637.0,91.1 C621.8,88.3 597.3,81.3 574.0,77.2 C550.7,73.0 520.3,69.2 497.0,66.1 C473.7,63.1 450.9,59.0 434.0,58.8 '
         'C417.1,58.6 405.4,61.0 395.5,64.7 C385.6,68.4 376.8,75.1 374.5,80.9 C372.2,86.6 384.4,94.9 381.5,99.2 C378.6,103.5 369.3,105.4 357.0,106.6 '
         'C344.8,107.8 324.3,105.4 308.0,106.6 C291.7,107.8 275.3,113.9 259.0,113.9 C242.7,113.9 223.4,107.2 210.0,106.6 C196.6,106.0 189.0,106.0 178.5,110.3 '
         'C168.0,114.5 156.9,124.3 147.0,132.3 C137.1,140.3 127.7,150.7 119.0,158.0 C110.3,165.4 100.0,170.3 94.5,176.4 C89.0,182.5 86.5,188.0 86.1,194.8 '
         'C85.8,201.5 92.8,210.1 92.4,216.8 C92.1,223.6 89.5,230.3 84.0,235.2 C78.5,240.1 65.3,242.6 59.5,246.2 C53.7,249.9 46.7,252.4 49.0,257.3 '
         'C51.3,262.2 61.8,270.7 73.5,275.6 C85.2,280.5 104.4,284.2 119.0,286.7 C133.6,289.1 147.0,290.9 161.0,290.3 C175.0,289.7 190.2,283.6 203.0,283.0 '
         'C215.8,282.4 225.2,284.8 238.0,286.7 C250.8,288.5 268.3,288.5 280.0,294.0 C291.7,299.5 298.7,308.7 308.0,319.7 C317.3,330.8 326.7,348.5 336.0,360.2 '
         'C345.3,371.8 353.5,381.0 364.0,389.6 C374.5,398.1 387.3,405.5 399.0,411.6 C410.7,417.7 422.3,416.5 434.0,426.3 C445.7,436.1 458.5,453.9 469.0,470.4 '
         'C479.5,486.9 485.3,513.9 497.0,525.5 C508.7,537.2 520.3,536.6 539.0,540.2 C557.7,543.9 588.0,547.0 609.0,547.6 C630.0,548.2 655.7,544.5 665.0,543.9 Z')
ISLAND = ('M2.3,23.8 C2.7,22.5 2.5,18.9 4.7,16.4 C6.9,13.9 10.1,10.1 15.6,8.6 C21.1,7.1 33.5,8.1 37.4,7.4 C41.3,6.6 35.5,4.4 39.0,4.1 C42.5,3.8 52.0,5.2 58.5,5.7 '
          'C65.0,6.3 70.8,6.3 78.0,7.4 C85.2,8.5 94.9,11.5 101.4,12.3 C107.9,13.1 111.8,10.4 117.0,12.3 C122.2,14.2 126.8,20.9 132.6,23.8 C138.5,26.6 146.4,28.0 152.1,29.5 '
          'C157.8,31.0 163.4,29.1 166.9,32.8 C170.4,36.5 174.3,47.6 173.2,51.7 C172.0,55.8 165.4,56.6 159.9,57.4 C154.4,58.2 145.6,57.8 140.4,56.6 C135.2,55.3 132.0,50.8 128.7,50.0 '
          'C125.5,49.2 123.5,50.0 120.9,51.7 C118.3,53.3 116.7,59.0 113.1,59.9 C109.5,60.7 101.8,54.9 99.1,56.6 C96.3,58.2 100.2,69.4 96.7,69.7 C93.2,70.0 83.2,60.3 78.0,58.2 '
          'C72.8,56.2 69.8,57.5 65.5,57.4 C61.2,57.3 56.0,59.6 52.3,57.4 C48.5,55.2 46.8,48.5 42.9,44.3 C39.0,40.0 32.5,34.6 28.9,32.0 C25.2,29.4 24.6,29.2 21.1,28.7 '
          'C17.6,28.2 10.9,29.5 7.8,28.7 C4.7,27.9 3.3,24.6 2.3,23.8')
ROUTE = ('M389.9,71.3 C389.3,74.4 391.3,82.8 386.4,89.7 C381.5,96.5 373.6,107.8 360.5,112.5 C347.4,117.1 324.9,115.5 308.0,117.6 C291.1,119.7 275.3,124.7 259.0,125.0 '
         'C242.7,125.2 224.0,119.1 210.0,119.1 C196.0,119.1 185.7,120.5 175.0,125.0 C164.3,129.4 154.7,138.2 145.6,145.5 C136.5,152.9 127.4,162.1 120.4,169.1 '
         'C113.4,176.0 107.3,180.1 103.6,187.4 C99.9,194.8 98.9,208.9 98.0,213.2')
MAP_ALT = ('Map of the west of Jamaica: the route along the coast from Sangster International Airport (MBJ) in Montego Bay '
           'to Negril FootePrints Hotel on Seven Mile Beach, about 1 hour 30 minutes by car.')


def tmap(kind):
    """The route map. kind 'd' = laptop (wide, as the mock-up), 'm' = phone (cropped to the route, larger type)."""
    if kind == 'd':
        vb = (-30, -10, 695, 570); fade = '.66'
        mbj = ('<g transform="translate(389.9,71.3)"><text x="0" y="-40" class="lab" text-anchor="middle">Montego Bay</text>'
               '<text x="0" y="-20" class="sub" text-anchor="middle">Sangster International Airport (MBJ)</text></g>')
        hotel = ('<g transform="translate(124,221.2)"><text x="0" y="0" class="lab">Negril FootePrints Hotel</text>'
                 '<text x="0" y="21" class="sub">Seven Mile Beach, Negril</text></g>')
        pill = '<g transform="translate(193,147)"><rect width="132" height="36" rx="18" fill="#7DD3BC"/><text x="66" y="23.5" text-anchor="middle" class="time">about 1 h 30</text></g>'
        sea = '<text x="21" y="73.5" class="sea">Caribbean Sea</text>'
        inset = (427, 198.5)
    else:
        vb = (12, -8, 496, 416); fade = '.8'
        mbj = ('<g transform="translate(389.9,71.3)"><text x="112" y="-42" class="lab" text-anchor="end">Montego Bay</text>'
               '<text x="112" y="-19" class="sub" text-anchor="end">Sangster International Airport (MBJ)</text></g>')
        hotel = ('<g transform="translate(124,224)"><text x="0" y="0" class="lab">Negril FootePrints Hotel</text>'
                 '<text x="0" y="26" class="sub">Seven Mile Beach, Negril</text></g>')
        pill = '<g transform="translate(172,140)"><rect width="176" height="46" rx="23" fill="#7DD3BC"/><text x="88" y="30" text-anchor="middle" class="time">about 1 h 30</text></g>'
        sea = '<text x="24" y="92" class="sea">Caribbean Sea</text>'
        inset = (34, 316)
    x, y, w, h = vb
    return (
        f'<svg class="dtr-map dtr-map-{kind}" viewBox="{x} {y} {w} {h}" fill="none" role="img" aria-label="{MAP_ALT}">'
        f'<defs><linearGradient id="dtr-fade-{kind}" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="{fade}" stop-color="#fff"/>'
        f'<stop offset="1" stop-color="#000"/></linearGradient><mask id="dtr-m-{kind}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#dtr-fade-{kind})"/></mask></defs>'
        f'<g mask="url(#dtr-m-{kind})"><path d="{COAST}" fill="rgba(255,255,255,.07)" stroke="rgba(255,255,255,.6)" stroke-width="1.4" stroke-linejoin="round"/></g>'
        f'{sea}'
        f'<g transform="translate({inset[0]},{inset[1]})"><path d="{ISLAND}" stroke="rgba(255,255,255,.5)" stroke-width="1.2" fill="rgba(255,255,255,.05)"/>'
        '<rect x="-4" y="-2" width="62" height="58" rx="6" stroke="#7DD3BC" stroke-width="1.4"/>'
        '<text x="88" y="86" class="land" text-anchor="middle">Jamaica</text></g>'
        f'<path d="{ROUTE}" stroke="#7DD3BC" stroke-width="2.4" stroke-linecap="round"/>'
        '<circle cx="389.9" cy="71.3" r="6" fill="#0A2C32" stroke="#7DD3BC" stroke-width="2.4"/>'
        '<circle cx="98" cy="213.2" r="15" fill="rgba(125,211,188,.18)"/><circle cx="98" cy="213.2" r="7" fill="#7DD3BC"/>'
        f'{mbj}{hotel}{pill}</svg>')


CSS_TR = r'''<style id="design_plan_transfer-css">''' + CSS_COMMON + r'''
/* ---- A1 first screen: the route line */
#view-transfer > #dpt-tr-hero{display:block; min-height:0; overflow:hidden; color:#fff; background:var(--ocean-deep) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat}
.dtr-hero{display:grid; gap:18px; padding-block:34px 0}
.dtr-text{display:grid; gap:16px; align-content:center; min-width:0}
#dpt-tr-hero .eyebrow{color:var(--seafoam)}
#dpt-tr-hero h1{color:#fff}
.dtr-lede{margin:0; font-size:17px; line-height:1.6; color:rgba(255,255,255,.88); max-width:50ch}
.dtr-lede b{font-weight:600; color:#fff}
#dpt-tr-hero .dpt-cta{flex-direction:column; align-items:flex-start; margin-top:10px}
#dpt-tr-hero .dpt-cta .dpt-btn{flex:0 0 auto}
@media (max-width:559px){ #dpt-tr-hero .dpt-cta{align-items:stretch} }
.dtr-map{display:block; width:100%; height:auto; max-width:460px; margin:0 auto}
.dtr-map-d{display:none}
.dtr-map text{font-family:var(--body)}
.dtr-map .lab{font-family:var(--display); font-size:27px; fill:#fff; font-weight:400}
.dtr-map .sub{font-size:18.5px; fill:rgba(255,255,255,.84)}
.dtr-map .sea{font-family:var(--display); font-style:italic; font-weight:300; font-size:21px; fill:rgba(255,255,255,.42)}
.dtr-map .land{font-size:11px; letter-spacing:.3em; text-transform:uppercase; fill:rgba(255,255,255,.45)}
.dtr-map .time{font-size:20px; font-weight:600; fill:#0A2C32}
.dtr-facts{list-style:none; margin:26px 0 0; padding:0; display:grid; grid-template-columns:1fr 1fr; border-top:1px solid rgba(255,255,255,.22)}
.dtr-facts li{padding:18px 14px 18px 0; border-bottom:1px solid rgba(255,255,255,.22)}
.dtr-facts li:nth-child(even){padding-left:16px; border-left:1px solid rgba(255,255,255,.22)}
.dtr-facts b{display:block; font-family:var(--display); font-weight:400; font-size:clamp(24px,6.6vw,30px); line-height:1.2; white-space:nowrap}
.dtr-facts span{font-size:14.5px; color:rgba(255,255,255,.84)}
.dtr-fine{margin:0; padding-block:16px 34px; font-size:14.5px; line-height:1.55; color:rgba(255,255,255,.84); max-width:70ch}
@media (min-width:900px){
  .dtr-hero{grid-template-columns:minmax(0,480px) minmax(0,1fr); gap:10px; align-items:center; padding-top:40px}
  .dtr-lede{font-size:18.5px}
  .dtr-map-m{margin:0 0 0 auto}
  .dtr-facts{grid-template-columns:repeat(4,1fr); margin-top:30px}
  .dtr-facts li, .dtr-facts li:nth-child(even){padding:26px 24px 22px; border-bottom:0; border-left:1px solid rgba(255,255,255,.22)}
  .dtr-facts li:first-child{padding-left:0; border-left:0}
  .dtr-fine{padding-block:4px 44px}
}
@media (min-width:1180px){
  .dtr-map-m{display:none}
  .dtr-map-d{display:block; max-width:695px; margin:0 0 0 auto}
  .dtr-map .lab{font-size:21px}
  .dtr-map .sub{font-size:13.5px}
  .dtr-map .sea{font-size:17px}
  .dtr-map .land{font-size:10px}
  .dtr-map .time{font-size:15px}
}
/* ---- B2 the path of four steps + B3 finale */
#tr-how{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat; color:var(--ink)}
.dtr-head{text-align:center; margin-bottom:36px}
.dtr-head .dpt-eb{justify-content:center}
.dtr-trail{position:relative; list-style:none; margin:0; padding:0; display:grid; gap:34px}
.dtr-trail > svg{display:none}
.dtr-st{position:relative; display:grid; gap:16px; padding-left:56px}
.dtr-st::before{content:""; position:absolute; left:21px; top:44px; bottom:-34px; border-left:2.4px dotted var(--seafoam)}
.dtr-st:last-of-type::before{display:none}
.dtr-dot{position:absolute; left:0; top:0; width:44px; height:44px; border-radius:50%; background:var(--ocean); color:var(--seafoam); display:grid; place-items:center}
.dtr-dot .dpt-ico{width:21px; height:21px}
.dtr-t .n{display:block; font-family:var(--display); font-style:italic; font-weight:300; font-size:21px; line-height:1.2; color:var(--seafoam-ink)}
.dtr-t h3{font-family:var(--display); font-weight:400; font-size:25px; line-height:1.2; margin:4px 0 8px; color:var(--ink)}
.dtr-t p{margin:0; font-size:16px; line-height:1.55; color:var(--ink-soft); max-width:44ch}
.dtr-t p b{font-weight:600; color:var(--ink)}
.dtr-m{min-width:0}
.dtr-m img{display:block; width:100%; height:auto; aspect-ratio:19/12; object-fit:cover; border-radius:20px; background:var(--sand)}
.dtr-memo{background:var(--shell); border-radius:20px; padding:20px 18px 22px; font-size:15.5px; line-height:1.5; color:var(--ink-soft)}
.dtr-memo b.h{display:block; font-family:var(--display); font-weight:400; font-size:21px; line-height:1.2; color:var(--ink); margin-bottom:8px}
.dtr-memo p{margin:0}
.dtr-memo p + p{margin-top:8px}
.dtr-memo ul{list-style:none; margin:10px 0 0; padding:0; display:grid; gap:6px}
.dtr-memo li{display:flex; gap:10px; align-items:flex-start}
.dtr-memo .dpt-ico{width:17px; height:17px; margin-top:3px; color:var(--seafoam-ink)}
.dtr-memo strong{font-weight:600; color:var(--ink)}
.dtr-memo .dpt-a{font-size:clamp(12.5px,3.6vw,15.5px); white-space:nowrap; overflow-wrap:normal}
.dtr-bye{text-align:center; margin-top:50px}
.dtr-bye .fr{margin:0 0 26px; font-family:var(--display); font-size:clamp(32px,4.2vw,44px); line-height:1.15; color:var(--ink)}
.dtr-bye .or{margin:16px 0 0; font-size:15px; color:var(--ink-soft)}
@media (max-width:559px){ .dtr-bye .dpt-btn{width:100%} }
@media (min-width:1000px){
  .dtr-head{margin-bottom:56px}
  .dtr-trail{max-width:1040px; margin:0 auto; gap:0; grid-auto-rows:1fr}
  .dtr-trail > svg{display:block; position:absolute; left:50%; top:0; width:120px; height:100%; margin-left:-60px; overflow:visible}
  .dtr-st{padding:26px 0; grid-template-columns:380px 1fr 380px; gap:0; align-items:center; min-height:290px}
  .dtr-st::before{display:none}
  .dtr-st .dtr-t{grid-column:3; grid-row:1}
  .dtr-st .dtr-m{grid-column:1; grid-row:1}
  .dtr-st.r .dtr-t{grid-column:1; text-align:right}
  .dtr-st.r .dtr-t p{margin-left:auto}
  .dtr-st.r .dtr-m{grid-column:3}
  .dtr-dot{left:calc(50% - 35px); top:50%; margin:-22px 0 0 -22px; box-shadow:0 0 0 7px var(--sand)}
  .dtr-st.r .dtr-dot{left:calc(50% + 35px)}
  .dtr-m img{height:240px; aspect-ratio:auto; border-radius:22px}
  .dtr-memo{padding:28px 32px; border-radius:22px}
  .dtr-bye{margin-top:40px}
}
/* ---- C3 the distance ruler + Driving yourself? */
#tr-drive{background:var(--shell); color:var(--ink)}
.dtr-drive{display:grid; gap:30px}
.dtr-drive .tx h2{margin:0 0 16px}
.dtr-drive .tx p{margin:0 0 12px; font-size:16px; line-height:1.6; color:var(--ink-soft); max-width:52ch}
.dtr-ruler{list-style:none; margin:0; padding:0; display:grid}
.dtr-ruler li{position:relative; padding:0 0 24px 34px}
.dtr-ruler li:last-child{padding-bottom:0}
.dtr-ruler li::before{content:""; position:absolute; left:8px; top:12px; bottom:-8px; border-left:2px dotted var(--seafoam-ink); opacity:.55}
.dtr-ruler li:last-child::before{display:none}
.dtr-ruler i{position:absolute; left:1px; top:5px; width:16px; height:16px; border-radius:50%; border:2.4px solid var(--ocean); background:var(--shell)}
.dtr-ruler li.h i{background:var(--seafoam-ink); border-color:var(--seafoam-ink); box-shadow:0 0 0 5px rgba(125,211,188,.4)}
.dtr-ruler b{display:block; font-family:var(--display); font-weight:400; font-size:22px; line-height:1.2; color:var(--ink)}
.dtr-ruler span{display:block; margin-top:3px; font-size:15px; color:var(--ink-soft)}
.dtr-acts{display:flex; flex-wrap:wrap; gap:12px; margin-top:30px}
@media (max-width:559px){ .dtr-acts .dpt-btn{flex:1 1 100%} }
.dtr-mail{margin:18px 0 0; font-size:15.5px; line-height:1.6; color:var(--ink)}
@media (min-width:900px){
  .dtr-drive{grid-template-columns:minmax(0,360px) minmax(0,1fr); gap:70px; align-items:start}
  .dtr-ruler{position:relative; height:118px; margin-top:8px}
  .dtr-ruler::before{content:""; position:absolute; left:0; right:0; top:53px; border-top:2px dotted var(--seafoam-ink); opacity:.55}
  .dtr-ruler li{position:absolute; left:var(--x); top:0; padding:0; transform:translateX(-50%); text-align:center; white-space:nowrap; display:grid; justify-items:center; gap:0}
  .dtr-ruler li::before{display:none}
  .dtr-ruler li.h{transform:none; text-align:left; justify-items:start}
  .dtr-ruler li.k{transform:translateX(-100%); text-align:right; justify-items:end}
  .dtr-ruler i{position:static; margin:18px 0 12px}
  .dtr-ruler b{order:-1}
  .dtr-ruler span{margin:0}
}
</style>'''

TR_EXPECT = [
    'We can arrange a <b>private car</b> from <b>Sangster International Airport (MBJ)</b> in Montego Bay to Negril FootePrints Hotel on Seven Mile Beach. The drive takes about <b>1 hour 30 minutes</b> without traffic.',
    '<b>Taxes are included.</b> Each extra person: US$25. For more than 4 people, email us so we can arrange the right vehicle.',
    'Add <b>Airport transfer</b>, one way or round trip, as an extra when you book.',
    'with your name, the dates of your stay, your flight number and arrival time, how many people are travelling, and whether you need one way or round trip.',
    'We reply within 24–48 hours to confirm your car.',
    'Your driver takes you from Montego Bay (MBJ) to the hotel in about 1 hour 30 minutes.',
    'We’re on Norman Manley Boulevard, right in the middle of Seven Mile Beach, Negril. From Ocho Rios it’s about 3 hours, and from Kingston about 4 hours.',
    'Parking on site is free for hotel guests and visitors. There’s one car park, shared by everyone.',
    'Open in Google Maps</a>',
]


def tr_hero(book):
    return (
        '<header class="sec-hero dpt-hero on-dark" id="dpt-tr-hero"><div class="dpt-in"><div class="dtr-hero"><div class="dtr-text">'
        '<span class="eyebrow">Airport transfer</span>'
        '<h1>From the airport <span class="h1b">to Seven Mile Beach.</span></h1>'
        '<p class="dtr-lede">We can arrange a <b>private car</b> from <b>Sangster International Airport (MBJ)</b> in Montego Bay to '
        'Negril FootePrints Hotel on Seven Mile Beach. The drive takes about <b>1 hour 30 minutes</b> without traffic.</p>'
        '<div class="dpt-cta">'
        f'<a class="dpt-btn" href="{TR_MAIL}" data-umami-event="tr-hero-email">Already booked? Email us</a>'
        f'<a class="dpt-btn ghost" href="{book}" target="_blank" rel="noopener" data-umami-event="tr-hero-book">Booking a room? Add it when you book</a>'
        '</div></div>'
        f'{tmap("d")}{tmap("m")}'
        '</div>'
        '<ul class="dtr-facts">'
        '<li><b>US$125</b><span>one way</span></li><li><b>US$250</b><span>round trip</span></li>'
        '<li><b>1–4 people</b><span>in a private car</span></li><li><b>Taxes</b><span>included</span></li></ul>'
        '<p class="dtr-fine">Each extra person: US$25. For more than 4 people, email us so we can arrange the right vehicle.</p>'
        '</div></header>')


def tr_body(book):
    tick = ico(I_TICK)
    memo = (
        '<div class="dtr-memo"><b class="h">Already booked?</b>'
        f'<p>Email <a class="dpt-a" href="{TR_MAIL}" data-umami-event="tr-email">reservations@negrilfooteprints.com</a> with:</p>'
        f'<ul><li>{tick}<span>your name</span></li><li>{tick}<span>the dates of your stay</span></li>'
        f'<li>{tick}<span>your flight number and arrival time</span></li><li>{tick}<span>how many people are travelling</span></li>'
        f'<li>{tick}<span>whether you need one way or round trip</span></li></ul></div>')
    car = (
        '<div class="dtr-memo"><b class="h">Your car</b>'
        f'<ul><li>{tick}<span>a private car, for 1 to 4 people</span></li>'
        f'<li>{tick}<span>from Sangster International Airport (MBJ) to the hotel</span></li>'
        f'<li>{tick}<span>one way or round trip</span></li></ul></div>')
    steps = [
        ('', 'one', I_PLANE, 'Add your transfer',
         'Booking your room online? Add <b>Airport transfer</b>, one way or round trip, as an extra when you book.', memo),
        ('r', 'two', I_MAILI, 'We confirm your car', 'We reply by email within 24–48 hours to confirm your car.', car),
        ('', 'three', I_CAR, 'About 1 hour 30 minutes on the road',
         'Your driver takes you from Montego Bay (MBJ) to the hotel in about 1 hour 30 minutes.',
         '<img src="/img/d-transfer-arrival.webp" alt="A car at the entrance of Negril FootePrints Hotel" width="1000" height="667" loading="lazy" decoding="async">'),
        ('r', 'four', I_SHADE, 'And then, the beach',
         'Negril FootePrints Hotel is right on Seven Mile Beach.',
         '<img src="/img/g04.webp" alt="A guest on a lounger on the beach at Negril FootePrints Hotel" width="800" height="1200" loading="lazy" decoding="async" style="object-position:50% 70%">'),
    ]
    lis = ''.join(
        f'<li class="dtr-st{" r" if c else ""}"><span class="dtr-dot" aria-hidden="true">{ico(i)}</span>'
        f'<div class="dtr-t"><span class="n">{n}</span><h3>{h}</h3><p>{p}</p></div><div class="dtr-m">{m}</div></li>'
        for c, n, i, h, p, m in steps)
    line = ('<svg viewBox="0 0 120 1160" preserveAspectRatio="none" fill="none" aria-hidden="true">'
            '<path d="M60,0 C60,60 25,85 25,145 C25,245 95,335 95,435 C95,535 25,625 25,725 C25,825 95,915 95,1015 C95,1075 60,1100 60,1160" '
            'stroke="#7DD3BC" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="1 9" vector-effect="non-scaling-stroke"/></svg>')
    how = (
        '<section class="dpt-sec" id="tr-how" aria-labelledby="tr-how-h"><div class="dpt-in">'
        '<div class="dtr-head"><p class="dpt-eb">How to book</p>'
        '<h2 class="dpt-h2" id="tr-how-h">From the plane <em class="dpt-u">to your lounger.</em></h2></div>'
        f'<ol class="dtr-trail">{line}{lis}</ol>'
        '<div class="dtr-bye"><p class="fr"><em class="dpt-u">See you by the water.</em></p>'
        f'<a class="dpt-btn" href="{book}" target="_blank" rel="noopener" data-umami-event="tr-book">Add a transfer when you book {ARROW}</a>'
        f'<p class="or">Already booked? <a class="dpt-a" href="{TR_MAIL}" data-umami-event="tr-email-end">Email us</a></p></div>'
        '</div></section>\n')
    pts = [('h', '0', 'The hotel', 'Seven Mile Beach, Negril'), ('', '37.5%', 'Montego Bay', 'about 1 h 30'),
           ('', '75%', 'Ocho Rios', 'about 3 hours'), ('k', '100%', 'Kingston', 'about 4 hours')]
    ruler = ''.join(f'<li{(" class=" + chr(34) + c + chr(34)) if c else ""} style="--x:{x}"><b>{t}</b><i aria-hidden="true"></i><span>{s}</span></li>'
                    for c, x, t, s in pts)
    drive = (
        '<section class="dpt-sec" id="tr-drive" aria-labelledby="tr-drive-h"><div class="dpt-in">'
        '<div class="dtr-drive"><div class="tx"><h2 class="dpt-h2" id="tr-drive-h">Driving yourself?</h2>'
        '<p>We’re on Norman Manley Boulevard, right in the middle of Seven Mile Beach, Negril. From Ocho Rios it’s about 3 hours, and from Kingston about 4 hours.</p>'
        '<p>Parking on site is free for hotel guests and visitors. There’s one car park, shared by everyone.</p></div>'
        f'<ol class="dtr-ruler" aria-label="Driving times to Negril FootePrints Hotel">{ruler}</ol></div>'
        '<div class="dtr-acts"><a class="dpt-btn ghost" href="https://maps.google.com/?cid=14330021778143336711" target="_blank" rel="noopener" data-umami-event="tr-maps">Open in Google Maps</a>'
        f'<a class="dpt-btn" href="{book}" target="_blank" rel="noopener" data-umami-event="tr-book-2">Book your room</a></div>'
        '<p class="dtr-mail">Questions about your transfer? Email <a class="dpt-a" href="mailto:reservations@negrilfooteprints.com?subject=Airport%20transfer" '
        'data-umami-event="tr-email-foot">reservations@negrilfooteprints.com</a>. We reply within 24–48 hours.</p>'
        '</div></section>\n')
    return '<!--dpt:tr-->' + how + drive + '<!--/dpt:tr-->'


# ---------------------------------------------------------------- polish pass: the sections after the chosen blocks
I_SCREEN = '<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M8.5 20h7M12 16.5V20"/>'
I_FORM = '<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M9 8.5h6M9 12.5h6M9 16.5h3.5"/>'


def section(h, sid):
    """The whole <section id=sid> … </section> (these sections hold no nested sections)."""
    return re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % sid, h, flags=re.S)


def swap(h, sid, make, name):
    m = section(h, sid)
    if not m:
        log.append(f'    !! NOT FOUND: section #{sid}'); return h
    new = make(m.group(0))
    if new is None:
        return h
    log.append(f'    {name}')
    return h[:m.start()] + new + h[m.end():]


def more(sid, eyebrow, cls=''):
    """Make more of it: the page's own three links, kept as they are, in the new card look."""
    def make(old):
        cards = re.search(r'<div class="more-img">.*</a></div>', old, flags=re.S)
        if not cards:
            log.append(f'    !! NOT FOUND: the links of #{sid}'); return None
        return (f'<section class="dpt-sec dpt-more{cls}" id="{sid}" aria-labelledby="{sid}-h"><div class="dpt-in">'
                f'<p class="dpt-eb line">{eyebrow}</p>'
                f'<h2 class="dpt-h2 gap" id="{sid}-h">Make more <em class="dpt-u">of it</em></h2>'
                f'{cards.group(0)}</div></section>')
    return make


AI_ADD_EXPECT = [
    '<p>Choose your room and add the <b>All-Inclusive Plan</b> as an extra when you book.</p>',
    '<p>Deluxe Suites, Pool Walk-out Rooms and Oceanfront Rooms are booked with a request form. Tick the <b>All-Inclusive Plan</b> in the form.</p>',
    'with your name and the dates of your stay, and we add the plan to your reservation.</p>',
    'href="/stay/#rooms" data-umami-event="ai-rooms">See the rooms</a>',
]
AI_FAQ_OLD = ('<p><strong>Yes.</strong> The plan is for everyone staying in the room: US$165 per night for adults 13 and over, US$100 for children 4 to 12, '
              'and free for children 3 and under sharing with two adults on the plan.</p>')
AI_FAQ_NEW = ('<p><strong>Yes.</strong> The plan is for everyone staying in the room, at the adult or the child price per night. '
              'Children 3 and under are free when they share the room with two adults on the plan. '
              '<a href="#dpt-ai-price" data-jump="dpt-ai-price" data-umami-event="ai-faq-prices">See the prices</a></p>')


def ai_tail(h, book):
    def add(old):
        if 'class="band' in old:
            for x in AI_ADD_EXPECT:
                if x not in old: log.append(f'    !! source wording changed, check "How to add it": {x[:70]}…')
        ways = ''.join(f'<li><span class="ic" aria-hidden="true">{ico(i)}</span><h3>{t}</h3><p>{p}</p></li>' for i, t, p in (
            (I_SCREEN, 'Booking online', 'Choose your room and add the <b>All-Inclusive Plan</b> as an extra when you book.'),
            (I_FORM, 'Rooms we confirm by request', 'Deluxe Suites, Pool Walk-out Rooms and Oceanfront Rooms are booked with a request form. '
                                                    'Tick the <b>All-Inclusive Plan</b> in the form.'),
            (I_MAILI, 'Already booked', f'Email <a class="dpt-a" href="{AI_MAIL}" data-umami-event="ai-email-add">reservations@negrilfooteprints.com</a> '
                                        'with your name and the dates of your stay, and we add the plan to your reservation.')))
        return ('<section class="dpt-sec dpt-dark on-dark" id="ai-add" aria-labelledby="ai-add-h"><div class="dpt-in">'
                '<p class="dpt-eb line">How to add it</p>'
                '<h2 class="dpt-h2 gap" id="ai-add-h">Three ways <em class="dpt-u">to add the plan</em></h2>'
                f'<ul class="dpt-ways">{ways}</ul>'
                f'<div class="dpt-cta"><a class="dpt-btn" href="{book}" target="_blank" rel="noopener" data-umami-event="ai-book-2">Book your room</a>'
                '<a class="dpt-btn ghost" href="/stay/#rooms" data-umami-event="ai-rooms">See the rooms</a></div>'
                '</div></section>')

    def faq(old):
        items = re.search(r'<div class="faq">.*</details></div>', old, flags=re.S)
        mail = re.search(r'<p class="fc-mail">.*?</p>', old, flags=re.S)
        if not items or not mail:
            log.append('    !! NOT FOUND: the questions or the email line of #ai-faq'); return None
        qa = items.group(0)
        if AI_FAQ_OLD in qa:
            qa = qa.replace(AI_FAQ_OLD, AI_FAQ_NEW); log.append('    FAQ "Does everyone in the room need it?": short echo of the price + link to the price block')
        elif AI_FAQ_NEW not in qa:
            log.append('    !! NOT FOUND: FAQ answer "Does everyone in the room need it?"')
        return ('<section class="dpt-sec dpt-faq" id="ai-faq" aria-labelledby="ai-faq-h"><div class="dpt-in dpt-faq-g">'
                '<div class="dpt-faq-h"><p class="dpt-eb line">Questions</p>'
                '<h2 class="dpt-h2" id="ai-faq-h">All-Inclusive Plan <em class="dpt-u">questions</em></h2>'
                f'{mail.group(0)}</div>{qa}</div></section>')

    h = swap(h, 'ai-add', add, 'How to add it: Ocean waves, three cards')
    h = swap(h, 'ai-faq', faq, 'FAQ: Sand waves, heading left, questions right')
    h = swap(h, 'ai-more', more('ai-more', 'Negril FootePrints Hotel'), 'Make more of it: Shell, new cards')
    return h


def tr_tail(h, book):
    return swap(h, 'tr-more', more('tr-more', 'Negril FootePrints Hotel', ' sand'), 'Make more of it: Sand, new cards')


# ---------------------------------------------------------------- build
def build(h, view_id, campaign, hero_fn, body_fn, css, until_id, expect, tail_fn):
    # 0. our own assets out (they go back in at the end)
    h = re.sub(r'<link id="%s-font"[^>]*>' % SID, '', h)
    h = re.sub(r'<style id="%s-css">.*?</style>' % SID, '', h, flags=re.S)
    h = re.sub(r'<script id="%s-js">.*?</script>' % SID, '', h, flags=re.S)

    # the booking link exactly as the page has it today
    m = re.search(r'href="(https://direct-book\.com/[^"]*utm_campaign=%s)"' % campaign, h)
    book = m.group(1) if m else BOOK + campaign
    if not m: log.append('    !! NOT FOUND: booking link on the page (default used)')

    # 1. the view gets the class our CSS hangs on
    m = re.search(r'<section class="view dp( dpt)?" id="%s"' % view_id, h)
    if m:
        if not m.group(1):
            h = h[:m.start()] + f'<section class="view dp dpt" id="{view_id}"' + h[m.end():]
        log.append('    view marked')
    else:
        log.append(f'    !! NOT FOUND: view #{view_id}')

    # 2. first screen
    m = re.search(r'<header class="sec-hero[^>]*>.*?</header>', h, flags=re.S)
    if m:
        h = h[:m.start()] + hero_fn(book) + h[m.end():]; log.append('    first screen')
    else:
        log.append('    !! NOT FOUND: first screen (header.sec-hero)')

    # 3. everything between the page navigation and the first section we keep as it is
    m = re.search(r'(<header class="sec-hero dpt-hero.*?</header>\s*<nav class="navstrip.*?</nav>)(.*?)(<section class="[^"]*" id="%s")' % until_id, h, flags=re.S)
    if m:
        old = m.group(2)
        if '<!--dpt:' not in old:
            missing = [x for x in expect if x not in old]
            for x in missing: log.append(f'    !! source wording changed, check the new blocks: {x[:70]}…')
            if not missing: log.append('    source wording as expected')
        h = h[:m.end(1)] + body_fn(book) + h[m.start(3):]; log.append('    new blocks in place')
    else:
        log.append(f'    !! NOT FOUND: body between the navigation and #{until_id}')

    # 4. the sections after the chosen blocks, in the same visual language
    h = tail_fn(h, book)

    # 5. assets back
    if '</head>' in h:
        h = h.replace('</head>', FONT + css + '</head>', 1)
    else:
        log.append('    !! NOT FOUND: </head>')
    return h


PAGES = [
    ('all-inclusive', 'view-allinclusive', 'allinclusive', ai_hero, ai_body, CSS_AI, 'ai-add', AI_EXPECT, ai_tail),
    ('airport-transfer', 'view-transfer', 'transfer', tr_hero, tr_body, CSS_TR, 'tr-more', TR_EXPECT, tr_tail),
]


def main():
    for name, *args in PAGES:
        page = ROOT / name / 'index.html'
        log.append(name)
        if not page.exists():
            log.append('    !! NOT FOUND: ' + str(page)); continue
        old = page.read_text(encoding='utf-8')
        new = build(old, *args)
        if new != old:
            page.write_text(new, encoding='utf-8'); log.append('    written')
        else:
            log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
