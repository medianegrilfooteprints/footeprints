#!/usr/bin/env python3
"""design_daypass.py — the chosen design of the Day Pass page (choice file 16–17 Dec 2026, item 4).

Blocks, top to bottom:
  C1 first screen (text) with the B2 ticket (tear-off stub: prices + "Reserve your day")
  A2 intro  ->  A3 the day by the hours (7 AM to dinner)
  B3 twelve things for one price (the page's own list)  ->  B4 how it works, three steps (no QR code)
Polish pass (17 Dec): the rest of the page in the same language, with alternating backgrounds:
  gallery (Sand) -> reviews (Shell) -> good to know (Ocean, waves; three cards, nothing the ticket already says)
  -> questions (Shell) -> make more of it (Sand, waves) -> contacts (Shell).
New fact (General Manager, 16 Dec): the Day Pass runs 7 AM – 10 PM; the infinity pool stays 9 AM – 5 PM.

Run order: ... audit_fixes.py -> fix_*.py -> fix_sitewide.py -> design_daypass.py -> menu_sync.py
Usage: python3 build/design_daypass.py          (touches only public/day-pass/index.html; re-runnable)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'day-pass' / 'index.html'
SID = 'design_daypass'
log = []

RESERVE = 'https://reserve.negrilfooteprints.com/daypass/?utm_source=website&utm_medium=site&utm_campaign=daypass'
ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def ico(path):
    return ('<svg class="ddp-ico" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{path}</svg>')


FONT = ('<link id="design_daypass-font" rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap">')

CSS = r'''<style id="design_daypass-css">
/* design_daypass.py — Day Pass page, chosen design (C1 + ticket, A2, A3, B3, B4) */
#view-daypass .ddp-u{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px}
#view-daypass .ddp-eb{margin:0; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink); display:flex; align-items:center; gap:16px}
#view-daypass .ddp-eb.line::after{content:""; flex:1; height:1px; background:currentColor; opacity:.28}
#view-daypass .ddp-btn{display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:54px; padding:0 30px; border-radius:999px; background:var(--seafoam); color:var(--ocean-deep); font:600 16.5px/1.2 var(--body); text-decoration:none; white-space:nowrap; transition:background .15s}
#view-daypass .ddp-btn:hover{background:#6ec7af}
#view-daypass .ddp-btn:focus-visible, #view-daypass .ddp-link:focus-visible{outline:3px solid var(--ocean); outline-offset:3px}
#view-daypass .band.dark .ddp-btn:focus-visible, #view-daypass .band.dark a:focus-visible{outline-color:#fff}
#view-daypass .ddp-h2{font-size:clamp(28px,3.5vw,40px); line-height:1.14; letter-spacing:-.012em}
#view-daypass .ddp-w{padding-block:52px 56px}
@media (min-width:900px){ #view-daypass .ddp-w{padding-block:72px 78px} }

/* ---- first screen: text + ticket */
#view-daypass > #ddp-hero{display:block; min-height:0; overflow:visible; color:var(--ink); background:var(--sand) url(/img/d-daypass-waves-sand.webp) center top/cover no-repeat}
#ddp-hero .hero-cta, #ddp-hero .hero-note{display:none}
.ddp-hero-in{max-width:1240px; margin:0 auto; padding:30px 18px 44px; display:grid; gap:30px}
.ddp-h-text{display:grid; gap:16px; align-content:center; min-width:0}
#view-daypass #ddp-hero h1{font-size:clamp(33px,8.6vw,44px); line-height:1.1; letter-spacing:-.012em; color:var(--ink)}
#view-daypass #ddp-hero h1 em{display:inline}
.ddp-lead{margin:0; font-size:17px; line-height:1.55; color:var(--ink-soft); max-width:46ch}
.ddp-h-notes{list-style:none; margin:4px 0 0; padding:14px 0 0; border-top:1px solid var(--line); display:grid; gap:8px; font-size:14.5px; line-height:1.45; color:var(--ink-soft)}
.ddp-h-notes .lim{display:flex; align-items:center; gap:12px; color:var(--ink); font-weight:600}
.ddp-h-notes .dot{flex:none; width:8px; height:8px; border-radius:50%; background:var(--seafoam-ink); box-shadow:0 0 0 4px rgba(12,74,63,.14)}
.ddp-ticket-w{min-width:0}
.ddp-ticket{display:grid; filter:drop-shadow(0 18px 30px rgba(10,44,50,.16)); max-width:520px; margin:0 auto}
.ddp-t-main, .ddp-t-stub{background:var(--shell); color:var(--ink); min-width:0}
.ddp-t-main{border-radius:22px 22px 0 0; overflow:hidden;
  -webkit-mask:radial-gradient(circle 13px at 0 100%,transparent 12.5px,#000 13px) left/51% 100% no-repeat, radial-gradient(circle 13px at 100% 100%,transparent 12.5px,#000 13px) right/51% 100% no-repeat;
  mask:radial-gradient(circle 13px at 0 100%,transparent 12.5px,#000 13px) left/51% 100% no-repeat, radial-gradient(circle 13px at 100% 100%,transparent 12.5px,#000 13px) right/51% 100% no-repeat}
#ddp-hero .ddp-t-ph{display:block; width:100%; height:150px; aspect-ratio:auto; max-height:none; object-fit:cover; object-position:50% 60%}
.ddp-t-mid{padding:22px 22px 24px; display:grid; gap:10px}
.ddp-t-title{margin:0; font-family:var(--display); font-weight:400; font-size:clamp(24px,6.4vw,30px); line-height:1.15; letter-spacing:-.012em}
.ddp-t-title em{display:block; width:fit-content; font-size:.82em; margin-top:2px}
.ddp-rows{margin:8px 0 0; display:grid; grid-template-columns:1fr 1fr; gap:14px 18px}
.ddp-rows div{min-width:0}
.ddp-rows dt{font-size:10.5px; letter-spacing:.18em; text-transform:uppercase; font-weight:600; color:var(--ink-soft); margin-bottom:2px}
.ddp-rows dd{margin:0; font-size:14.5px; font-weight:500; line-height:1.4}
.ddp-t-stub{border-radius:0 0 22px 22px; border-top:2px dashed rgba(22,52,58,.3); padding:16px 22px 22px; display:flex; flex-direction:column;
  -webkit-mask:radial-gradient(circle 13px at 0 0,transparent 12.5px,#000 13px) left/51% 100% no-repeat, radial-gradient(circle 13px at 100% 0,transparent 12.5px,#000 13px) right/51% 100% no-repeat;
  mask:radial-gradient(circle 13px at 0 0,transparent 12.5px,#000 13px) left/51% 100% no-repeat, radial-gradient(circle 13px at 100% 0,transparent 12.5px,#000 13px) right/51% 100% no-repeat}
.ddp-pr{display:flex; justify-content:space-between; align-items:baseline; gap:12px; padding:9px 0; border-bottom:1px solid rgba(22,52,58,.12); font-size:14.5px; color:var(--ink-soft)}
.ddp-pr b{font-family:var(--display); font-weight:400; font-size:26px; line-height:1.1; color:var(--ink); white-space:nowrap; font-variant-numeric:tabular-nums}
.ddp-t-stub .ddp-btn{margin-top:20px; width:100%; padding:0 16px}
.ddp-t-note{margin:11px 0 0; text-align:center; font-size:13px; line-height:1.4; color:var(--ink-soft)}
@media (min-width:600px){
  .ddp-hero-in{padding:44px 28px 56px}
  .ddp-ticket{grid-template-columns:minmax(0,1fr) 236px; max-width:700px; margin:0}
  .ddp-t-main{border-radius:22px 0 0 22px;
    -webkit-mask:radial-gradient(circle 13px at 100% 0,transparent 12.5px,#000 13px) top/100% 51% no-repeat, radial-gradient(circle 13px at 100% 100%,transparent 12.5px,#000 13px) bottom/100% 51% no-repeat;
    mask:radial-gradient(circle 13px at 100% 0,transparent 12.5px,#000 13px) top/100% 51% no-repeat, radial-gradient(circle 13px at 100% 100%,transparent 12.5px,#000 13px) bottom/100% 51% no-repeat}
  .ddp-t-stub{border-radius:0 22px 22px 0; border-top:0; border-left:2px dashed rgba(22,52,58,.3); padding:26px 24px 24px; justify-content:center;
    -webkit-mask:radial-gradient(circle 13px at 0 0,transparent 12.5px,#000 13px) top/100% 51% no-repeat, radial-gradient(circle 13px at 0 100%,transparent 12.5px,#000 13px) bottom/100% 51% no-repeat;
    mask:radial-gradient(circle 13px at 0 0,transparent 12.5px,#000 13px) top/100% 51% no-repeat, radial-gradient(circle 13px at 0 100%,transparent 12.5px,#000 13px) bottom/100% 51% no-repeat}
  #ddp-hero .ddp-t-ph{height:164px}
  .ddp-t-mid{padding:24px 26px 28px}
  .ddp-t-title{font-size:27px}
  .ddp-pr{flex-direction:column; align-items:flex-start; gap:1px; padding:10px 0}
  .ddp-pr b{order:-1; font-size:28px}
}
@media (min-width:600px) and (max-width:959px){ .ddp-ticket{margin:0 auto} }
@media (min-width:960px){
  .ddp-hero-in{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr); gap:44px; align-items:center; padding:56px 40px 72px}
  .ddp-h-text{gap:20px}
  #view-daypass #ddp-hero h1{font-size:clamp(38px,3.7vw,52px)}
  #view-daypass #ddp-hero h1 em{display:block; width:fit-content}
  .ddp-lead{font-size:18.5px}
  .ddp-ticket{margin-left:auto}
}
@media (min-width:960px) and (max-width:1139px){ .ddp-rows{grid-template-columns:1fr} .ddp-ticket{grid-template-columns:minmax(0,1fr) 214px} }
@media (min-width:1140px){ #ddp-hero .ddp-t-ph{height:178px} .ddp-t-title{font-size:30px} }

/* ---- intro + the day by the hours */
.ddp-intro{margin:0 auto; max-width:780px; padding:40px 22px 42px; text-align:center; font-size:clamp(17.5px,1.6vw,20px); line-height:1.55; color:var(--ink); text-wrap:pretty}
.ddp-day{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat; padding:52px 0 58px}
.ddp-day-h{text-align:center; padding:0 20px; display:grid; gap:12px; justify-items:center}
.ddp-tl{list-style:none; margin:30px auto 0; padding:0 18px; max-width:1340px; display:grid}
.ddp-st{display:grid; grid-template-columns:96px minmax(0,1fr); column-gap:16px; align-items:center; padding:16px 0; border-top:1px solid rgba(22,52,58,.14)}
.ddp-st:first-child{border-top:0}
.ddp-st .ddp-rail{display:none}
.ddp-st .ph{grid-column:1; grid-row:1 / span 3; position:relative; aspect-ratio:3/4}
.ddp-st .ph img{position:absolute; inset:0; width:100%; height:100%; object-fit:cover; border-radius:999px 999px 14px 14px}
.ddp-st:nth-child(even) .ph img{border-radius:14px}
.ddp-st .t{grid-column:2; align-self:end; font:600 12px/1.3 var(--body); letter-spacing:.18em; text-transform:uppercase; color:var(--seafoam-ink)}
.ddp-st h3{grid-column:2; font-size:20px; line-height:1.2; margin:4px 0 4px}
.ddp-st p{grid-column:2; align-self:start; margin:0; font-size:14.5px; line-height:1.5; color:var(--ink-soft)}
@media (min-width:720px){
  .ddp-day{padding:68px 0 78px}
  .ddp-intro{padding:56px 24px 56px}
  .ddp-tl{margin-top:46px; padding:0 28px; grid-template-columns:repeat(4,minmax(0,1fr)); gap:40px 18px}
  .ddp-st{display:block; padding:0; border:0}
  .ddp-st .t{font:400 22px/30px var(--display); letter-spacing:-.01em; text-transform:none; color:var(--ink); white-space:nowrap}
  .ddp-st .ddp-rail{display:block; position:relative; height:13px; margin:6px 0 22px}
  .ddp-st .ddp-rail::before{content:""; position:absolute; left:0; right:-18px; top:6px; height:1.6px; background:var(--ocean); opacity:.35}
  .ddp-st:last-child .ddp-rail::before{right:0}
  .ddp-st .ddp-rail::after{content:""; position:absolute; left:0; top:0; width:13px; height:13px; box-sizing:border-box; border-radius:50%; background:var(--seafoam); border:1.6px solid var(--ocean)}
  .ddp-st .ph{aspect-ratio:3/4.3}
  .ddp-st .ph img{border-radius:999px 999px 18px 18px}
  .ddp-st:nth-child(even) .ph img{top:13%; height:87%; border-radius:18px}
  .ddp-st h3{font-size:19px; margin:16px 0 6px}
}
@media (min-width:1180px){ .ddp-tl{grid-template-columns:repeat(7,minmax(0,1fr)); gap:18px} }

/* ---- twelve things for one price */
#view-daypass #dp-inc{background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat}
#dp-inc .ddp-eb{color:rgba(255,255,255,.86)}
#dp-inc .ddp-h2{color:#fff; margin:14px 0 30px}
#dp-inc .inc{gap:10px}
#dp-inc .inc li{padding:15px 14px; border-radius:16px; background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.14); font-weight:500; font-size:14.5px}
#dp-inc .inc small{display:block; font-size:12.5px; font-weight:400; color:rgba(255,255,255,.84); margin-top:1px}
#dp-inc .not-inc{margin-top:22px; padding:22px 0 0; background:none; border:0; border-top:1px solid rgba(255,255,255,.18); border-radius:0; color:#fff; align-items:center}
#dp-inc .not-inc .ni-i{background:rgba(255,255,255,.1)}
#dp-inc .not-inc b{color:#fff}
#dp-inc .not-inc p{color:rgba(255,255,255,.86); margin:4px 0 12px; max-width:62ch}
#dp-inc .not-inc a.act{border:0; display:inline-flex; align-items:center; gap:8px; min-height:44px; color:#fff; font-weight:600; text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:1.5px; text-underline-offset:5px}
@media (min-width:900px){
  #dp-inc .inc{gap:14px}
  #dp-inc .inc li{padding:19px 20px; gap:16px; font-size:16px}
  #dp-inc .not-inc > div{display:grid; grid-template-columns:1fr auto; column-gap:28px; align-items:center}
  #dp-inc .not-inc p{grid-column:1; margin:4px 0 0}
  #dp-inc .not-inc a.act{grid-column:2; grid-row:1 / span 2}
}

/* ---- how it works */
#view-daypass #dp-how{background:var(--shell); color:var(--ink)}
#dp-how .ddp-h2{margin:14px 0 28px}
.ddp-steps{list-style:none; margin:0; padding:0; display:grid; gap:14px}
.ddp-step{position:relative; background:var(--sand); border-radius:20px; padding:24px 24px 26px}
.ddp-step .n{display:block; font-family:var(--display); font-style:italic; font-weight:300; font-size:50px; line-height:1; color:var(--seafoam-ink)}
.ddp-step .ddp-ico{position:absolute; right:24px; top:28px; width:32px; height:32px; color:var(--seafoam-ink)}
.ddp-step h3{font-size:22px; line-height:1.2; margin:12px 0 8px}
.ddp-step p{margin:0; font-size:15.5px; line-height:1.55; color:var(--ink-soft)}
.ddp-go{margin-top:26px; display:grid; gap:12px; justify-items:stretch}
.ddp-go p{margin:0; font-size:14px; color:var(--ink-soft); text-align:center}
@media (min-width:860px){
  .ddp-steps{grid-template-columns:repeat(3,1fr); gap:20px}
  .ddp-step{padding:28px 28px 30px}
  .ddp-go{display:flex; align-items:center; gap:22px}
  .ddp-go p{text-align:left}
}
'''


# ================================================================ POLISH PASS (17 Dec 2026)
# The sections under the chosen blocks (reviews, good to know, FAQ, make more of it, contacts ...) in the language of the
# chosen blocks: same column and left edge, eyebrow + Fraunces title, the same cards and round buttons, and a background
# that always differs from the neighbours'. This block is the same in design_dining.py, design_daypass.py and
# design_spa.py (each script stays on its own); only the PZ settings under it differ.
PZ_BASE = r'''
/* ==== polish pass, 17 Dec 2026: the sections under the chosen blocks, in the same language ==== */
V .wrap.dp-w{max-width:1240px}
@media (min-width:1024px){ V .wrap.dp-w{padding-inline:40px} }
V .btn{border-radius:999px}
V .pz-head{display:grid; gap:12px; margin:0 0 26px; min-width:0}
V .pz-eb{margin:0; display:flex; align-items:center; gap:16px; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink)}
V .pz-eb::after{content:""; flex:1; height:1px; background:currentColor; opacity:.28}
V .pz-h2{margin:0; padding:0; border:0; font-family:var(--display); font-weight:H2W; font-size:clamp(28px,3.5vw,42px); line-height:1.14; letter-spacing:-.012em; color:var(--ink); text-wrap:balance}
V .pz-link{justify-self:start; display:inline-flex; align-items:center; gap:8px; min-height:44px; font:600 15px/1.2 var(--body); color:var(--seafoam-ink); text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:1.5px; text-underline-offset:5px}
V .pz-link:focus-visible{outline:2px solid currentColor; outline-offset:3px; border-radius:4px}
V .pz-dark .pz-eb{color:rgba(255,255,255,.86)}
V .pz-dark .pz-h2{color:#fff}
V .pz-dark .pz-link{color:#fff}
V PZSECS{margin-top:0}
V PZSECS > .block{padding-block:52px 56px; gap:0; grid-template-columns:minmax(0,1fr)}
V PZSECS > .block > *{min-width:0}
@media (min-width:900px){ V .pz-head{margin-bottom:38px} V PZSECS > .block{padding-block:78px 84px} }
'''
PZ_KIND = {
'reviews': r'''
/* reviews */
V #ID .gal-head{margin:-10px 0 14px}
V #ID .rev-row{gap:12px}
V #ID .review.big{padding:26px 24px 22px; border-radius:22px; gap:14px; background:CARD}
V #ID .review.big blockquote{font-family:var(--display); font-weight:360; font-size:19px; line-height:1.5; color:var(--ink)}
V #ID .review figcaption b{font-size:15px}
V #ID .review figcaption span{font-size:13px}
V #ID .review .src{min-height:44px; font-size:14px; border-bottom:0; padding-bottom:0; text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:1.5px; text-underline-offset:5px}
@media (min-width:900px){
  V #ID .gal-head{display:none}
  V #ID .rev-row{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:20px; overflow:visible}
  V #ID .review.big{padding:34px 34px 26px}
  V #ID .review.big blockquote{font-size:21px}
}
''',
'ask': r'''
/* the review request under the reviews / contacts */
V #ID .dp-ask{margin-top:28px; padding:24px 0 0; border-radius:0; background:none; border-top:1px solid rgba(22,52,58,.16); gap:14px}
V #ID .dp-ask .ask-t b{font-size:22px; color:var(--ink)}
V #ID .dp-ask .ask-t span{font-size:15px; color:var(--ink-soft)}
V #ID .dp-ask .btn{min-height:50px; background:transparent}
V #ID .dp-ask .btn:hover{background:rgba(22,52,58,.06)}
''',
'good': r'''
/* good to know */
V #ID .gtk{grid-template-columns:minmax(0,1fr); gap:12px!important}
V #ID .gk{padding:24px 22px 20px!important; border-radius:22px; gap:10px; background:var(--shell); border:0}
V #ID .gk h3{font-size:23px; color:var(--ink)}
V #ID .gk dl div{padding:10px 0; border-bottom-color:rgba(22,52,58,.12)}
V #ID .gk dt{flex:none; font-size:14.5px; color:var(--ink-soft)}
V #ID .gk dd{font-size:15px; color:var(--ink)}
V #ID .gk dd a{color:inherit; border-bottom:1px solid rgba(22,52,58,.35)}
V #ID .gk-note{font-size:13.5px; line-height:1.5; color:var(--ink-soft)}
V #ID .gk-sub{margin:8px 0 -2px; color:var(--seafoam-ink)}
V #ID a.gk-act{justify-self:start; min-height:44px; margin-top:4px; text-decoration:none; color:var(--seafoam-ink); border-bottom-color:rgba(12,74,63,.4)}
@media (min-width:720px){
  V #ID .gtk{grid-template-columns:repeat(2,minmax(0,1fr)); gap:16px!important}
  V #ID .gk:last-child:nth-child(odd){grid-column:1 / -1}
}
@media (min-width:1080px){
  V #ID .gtk{grid-template-columns:repeat(3,minmax(0,1fr)); gap:20px!important}
  V #ID .gk:last-child:nth-child(odd){grid-column:auto}
  V #ID .gk{padding:30px 28px 24px!important}
}
''',
'good-dark': r'''
V #ID .gk{background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.14)}
V #ID .gk h3{color:#fff}
V #ID .gk dl div{border-bottom-color:rgba(255,255,255,.14)}
V #ID .gk dt{color:rgba(255,255,255,.8)}
V #ID .gk dd{color:#fff}
V #ID .gk dd a{border-bottom-color:rgba(255,255,255,.4)}
V #ID .gk-note{color:rgba(255,255,255,.8)}
V #ID .gk-sub{color:var(--seafoam)}
V #ID a.gk-act{color:var(--seafoam); border-bottom-color:rgba(125,211,188,.5)}
''',
'faq': r'''
/* questions */
V #ID .faq{gap:0; max-width:none; border-top:1px solid rgba(22,52,58,.16)}
V #ID .qa{background:none; border-radius:0; border-bottom:1px solid rgba(22,52,58,.16)}
V #ID .qa summary{padding:17px 2px; min-height:60px; font-size:16.5px; color:var(--ink)}
V #ID .qa summary:focus-visible{outline:2px solid var(--ocean); outline-offset:2px; border-radius:6px}
V #ID .qa .pm{flex:0 0 34px; height:34px; border-radius:50%; background:var(--sand); transition:background-color .2s ease}
V #ID .qa .pm::before, V #ID .qa .pm::after{left:11px; right:11px; top:16px}
V #ID .qa[open] .pm, V #ID .qa summary:hover .pm{background:var(--seafoam)}
V #ID .qa .ans{padding:0 2px 24px; max-width:70ch}
V #ID .qa .ans p{font-size:16px}
V #ID .qa .ans .act{min-height:44px}
V #ID .bird-door{margin-top:28px; padding:20px 22px; border-radius:22px; gap:12px}
V #ID .bird-door span{font-family:var(--display); font-weight:400; font-size:20px}
@media (min-width:1000px){
  V #ID > .block{grid-template-columns:minmax(0,320px) minmax(0,1fr); column-gap:72px; align-items:start}
  V #ID .pz-head{grid-column:1; grid-row:1; margin:0}
  V #ID .faq{grid-column:2; grid-row:1 / span 3}
  V #ID .bird-door{grid-column:1; grid-row:2; margin-top:34px; flex-direction:column; align-items:flex-start}
  V #ID .qa summary{font-size:17.5px; padding-block:20px}
}
''',
'more': r'''
/* make more of it */
V #ID .more-img{gap:12px}
V #ID .more-img a{grid-template-columns:118px minmax(0,1fr); border-radius:22px; background:CARD; color:var(--ink); transition:box-shadow .2s ease, transform .2s ease}
V #ID .more-img a:hover{background:CARD; box-shadow:0 14px 34px rgba(10,44,50,.14); transform:translateY(-2px)}
V #ID .more-img a:focus-visible{outline:3px solid var(--ocean); outline-offset:3px}
V #ID .more-img .mi-t{padding:16px 18px; gap:5px}
V #ID .more-img .t{font-size:19px; color:var(--ink)}
V #ID .more-img .m{font-size:14.5px; line-height:1.45; color:var(--ink-soft)}
@media (min-width:900px){
  V #ID .more-img{gap:20px}
  V #ID .more-img a{grid-template-columns:minmax(0,1fr)}
  V #ID .more-img .mi-t{padding:22px 24px 26px}
  V #ID .more-img .t{font-size:24px}
  V #ID .more-img .m{font-size:15px}
}
''',
'contacts': r'''
/* contacts */
V #ID .cgrid{gap:10px}
V #ID .cgrid.dpc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
V #ID .cgrid.dpc .cc.wide{grid-column:1 / -1}
V #ID .cc{padding:16px 18px; border-radius:18px; gap:5px; background:var(--sand)}
V #ID .cc b{font-size:17px}
V #ID .c-more{margin-top:18px; gap:10px}
V #ID .cm-l{font-size:13.5px}
V #ID .cm-row{gap:10px}
V #ID .cm-row a{min-height:46px; border-radius:14px}
V #ID .c-map{margin-top:22px; border-radius:22px}
V #ID .c-map-link{left:14px; top:14px; padding:13px 16px; font-size:13.5px; line-height:18px}
@media (min-width:1000px){
  V #ID > .block{grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:28px; align-items:start}
  V #ID .pz-head{grid-column:1 / -1}
  V #ID .cgrid.dpc{grid-column:1; grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  V #ID .cgrid.dpc .cc.wide{grid-column:1 / -1}
  V #ID .c-more{grid-column:1}
  V #ID .c-map{grid-column:2; grid-row:2 / span 2; align-self:stretch; margin-top:0; min-height:330px}
  V #ID .c-map iframe{height:100%; min-height:330px}
  V #ID .dp-ask{grid-column:1 / -1}
}
@media (min-width:1000px) and (max-width:1219px){
  V #ID .cm-row{grid-template-columns:repeat(2,minmax(0,1fr))}
  V #ID .cm-row a:nth-child(3){grid-column:1 / -1}
}
''',
'gallery': r'''
/* photo row */
V #ID .gal-head{align-items:flex-end; margin-bottom:26px}
V #ID .gal-head .pz-head{flex:1; margin:0}
V #ID .gal-head .count{padding-bottom:8px; color:var(--ink-soft)}
V #ID .gal-row{gap:12px; margin-bottom:0}
V #ID .shot-card{border-radius:22px}
@media (min-width:900px){
  V #ID .gal-head{margin-bottom:38px}
  V #ID .gal-row{gap:20px}
  V #ID .gal-row > *{flex-basis:calc((100% - 40px) / 3)}
}
''',
}


def pz_css(view, secs, sand_w, ocean_w, ocean='var(--ocean)', h2w='400'):
    """secs: [(section id, background, [kinds])]; background = shell | sand | sandw | ocean."""
    out = PZ_BASE.replace('PZSECS', ':is(' + ','.join('#' + s for s, _, _ in secs) + ')').replace('H2W', h2w)
    bg = {'shell': 'background:var(--shell); color:var(--ink)', 'sand': 'background:var(--sand); color:var(--ink)',
          'sandw': f'background:var(--sand) url({sand_w}) center/cover no-repeat; color:var(--ink)',
          'ocean': f'background:{ocean} url({ocean_w}) center/cover no-repeat; color:#fff'}
    out += '/* backgrounds: never the same as the neighbour */\n'
    for sid, b, _ in secs:
        out += f'V #{sid}{{{bg[b]}}}\n'
    for sid, b, kinds in secs:
        card = 'var(--sand)' if b == 'shell' else 'var(--shell)'
        for k in kinds:
            out += PZ_KIND[k].replace('#ID', '#' + sid).replace('CARD', card)
            if k == 'good' and b == 'ocean':
                out += PZ_KIND['good-dark'].replace('#ID', '#' + sid)
    return re.sub(r'\bV (?=[.#:>])', view + ' ', out)


def pz_head(h, hid, eyebrow, title, dark=False, extra=''):
    """The small label of a section becomes eyebrow + Fraunces title (the h2 keeps its id). Re-runnable."""
    new = (f'<div class="pz-head{" pz-dark" if dark else ""}"><p class="pz-eb">{eyebrow}</p>'
           f'<h2 class="pz-h2" id="{hid}">{title}</h2>{extra}</div><!--/pz-h:{hid}-->')
    rx = (r'<div class="pz-head[^"]*"><p class="pz-eb">(?:(?!<!--/pz-h:).)*?<!--/pz-h:%s-->|<h2\b[^>]*\bid="%s"[^>]*>.*?</h2>' % (re.escape(hid), re.escape(hid)))
    h2, n = re.subn(rx, lambda m: new, h, count=1, flags=re.S)
    log.append(f'    polish: heading #{hid}' if n else f'    !! NOT FOUND: polish heading #{hid}')
    return h2


def pz_nav(h, order):
    """On-page links in the order of the sections ([(section id, text, analytics name)])."""
    m = re.search(r'(<div class="op-in">)(.*?)(</div>)', h, flags=re.S)
    if not m:
        log.append('    !! NOT FOUND: polish on-page links'); return h
    links = ''.join(f'<a href="#{i}" data-jump="{i}" data-ev="{ev}">{t}</a>' for i, t, ev in order)
    log.append('    polish: on-page links in the order of the page' + (' (already)' if m.group(2) == links else ''))
    return h[:m.start(2)] + links + h[m.end(2):]
# ================================================================ /POLISH PASS (shared block)

PZ_SECS = [('dp-gallery', 'sand', ['gallery']), ('dp-reviews', 'shell', ['reviews', 'ask']), ('dp-good', 'ocean', ['good']),
           ('dp-faq', 'shell', ['faq']), ('dp-more', 'sandw', ['more']), ('dp-contacts', 'shell', ['contacts'])]
PZ_OWN = r"""
/* ---- polish pass, this page only */
#view-daypass .pz-h2 em{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px}
/* the photo row: arrows on a laptop */
#view-daypass .pz-arrows{display:none}
@media (min-width:900px) and (hover:hover){
  #view-daypass .pz-arrows{display:flex; gap:8px; margin-left:6px}
  #view-daypass .pz-arrows button{width:44px; height:44px; border-radius:50%; border:1px solid rgba(22,52,58,.3); background:transparent; color:var(--ink); display:grid; place-items:center; cursor:pointer; transition:background-color .15s}
  #view-daypass .pz-arrows button:hover{background:var(--shell)}
  #view-daypass .pz-arrows button:focus-visible{outline:3px solid var(--ocean); outline-offset:2px}
  #view-daypass .pz-arrows button:first-child svg{transform:rotate(180deg)}
}
"""
CSS += pz_css('#view-daypass', PZ_SECS, '/img/d-daypass-waves-sand.webp', '/img/d-daypass-waves-ocean.webp') + PZ_OWN + '</style>'

PZ_JS = ('<script id="design_daypass-js">(function(){var s=document.getElementById("dp-gallery");if(!s)return;'
         'var r=s.querySelector(".gal-row"),b=s.querySelectorAll(".pz-arrows button");if(!r||b.length<2)return;'
         'function go(d){var c=r.firstElementChild;r.scrollBy({left:d*((c?c.getBoundingClientRect().width:300)+20),behavior:"smooth"})}'
         'b[0].addEventListener("click",function(){go(-1)});b[1].addEventListener("click",function(){go(1)})})();</script>')

# ---------------------------------------------------------------- blocks
TICKET_ALT = 'The infinity pool with the Skywalk and the sea behind it'


def hero(reserve):
    return (
        '<header class="sec-hero" id="ddp-hero"><div class="ddp-hero-in"><div class="ddp-h-text">'
        '<p class="ddp-eb">Day Pass · daily 7 AM – 10 PM</p>'
        '<h1>A whole day on <span class="nw">Seven Mile Beach.</span> <em class="ddp-u">No room key needed.</em></h1>'
        '<p class="ddp-lead">Come any time from 7 AM and stay until 10 PM, when the restaurant closes. '
        'You’re welcome to stay for dinner at Gatsby’s Restaurant.</p>'
        '<ul class="ddp-h-notes">'
        '<li class="lim"><span class="dot" aria-hidden="true"></span>20 guests a day, up to 10 per booking. Reserve ahead.</li>'
        '<li>Paying in Jamaican dollars? The hotel rate is J$160 = US$1.</li>'
        '</ul></div>'
        '<div class="ddp-ticket-w"><div class="ddp-ticket">'
        '<div class="ddp-t-main">'
        f'<img class="ddp-t-ph" src="/img/d-daypass-ticket.webp" alt="{TICKET_ALT}" width="1400" height="583" decoding="async">'
        '<div class="ddp-t-mid"><p class="ddp-eb">Negril FootePrints Hotel</p>'
        '<p class="ddp-t-title">Day Pass <em class="ddp-u">good for one whole day</em></p>'
        '<dl class="ddp-rows">'
        '<div><dt>When</dt><dd>Daily, 7 AM – 10 PM</dd></div>'
        '<div><dt>Where</dt><dd>Seven Mile Beach, Negril</dd></div>'
        '<div><dt>Infinity pool</dt><dd>9 AM – 5 PM, lifeguard on duty</dd></div>'
        '<div><dt>Paying</dt><dd>By card at the hotel, on the day</dd></div>'
        '</dl></div></div>'
        '<div class="ddp-t-stub">'
        '<div class="ddp-pr"><span>Adults, 13 and over</span><b>US$30</b></div>'
        '<div class="ddp-pr"><span>Ages 4–12</span><b>US$20</b></div>'
        '<div class="ddp-pr"><span>Ages 0–3</span><b>Free</b></div>'
        f'<a class="ddp-btn" href="{reserve}" target="_blank" rel="noopener" data-umami-event="daypass-hero">Reserve your day</a>'
        '<p class="ddp-t-note">No payment online.<br>You pay at the hotel on the day.</p>'
        '</div></div></div></div></header>')


STOPS = [
    ('7 AM', 'g01.webp', 'A welcome drink at the front desk', 800, 1200, 'Arrive any time from seven',
     'Check in at the front desk and pay by card. A welcome drink is waiting.'),
    ('7:30 AM', 'd-daypass-breakfast.webp', 'Breakfast and coffee on a table by the garden', 720, 1032, 'Breakfast by the sea',
     'Blushy’s Bar &amp; Grill serves breakfast from 7:30 to 11 AM. Food and drinks are extra.'),
    ('9 AM', 'd-daypass-pool.webp', 'Loungers under a striped umbrella by the infinity pool, the sea beyond', 720, 1032, 'The infinity pool opens',
     'Open 9 AM – 5 PM, with a lifeguard on duty. Your lounger, umbrella and towels are set.'),
    ('From 11 AM', 'd-daypass-lunch.webp', 'Lunch and a fruit punch carried across the sand on a tray', 720, 1032, 'Lunch comes to you',
     'Order from Blushy’s Bar &amp; Grill until 6 PM and it’s brought to your lounger.'),
    ('Afternoon', 'd-daypass-games.webp', 'A chess board and a drink on a striped towel by the pool', 720, 1032, 'Nothing in particular',
     'Complimentary kayaks, board games, the FootePrints swing, a slow hour on the sand.'),
    ('4 – 6 PM', 'd-daypass-happyhour.webp', 'Two cocktails in front of the setting sun', 720, 1032, 'Happy hour, then the sunset',
     'Happy hour at Blushy’s Bar &amp; Grill is 4 – 6 PM daily. Nobody will rush you off the beach.'),
    ('From 6 PM', 'd-daypass-dinner.webp', 'A dinner plate on a set table at Gatsby’s Restaurant', 720, 1032, 'Stay for dinner',
     'Gatsby’s Restaurant serves dinner 6 – 10 PM, last seating 9 PM. Your Day Pass ends at 10 PM.'),
]


def day():
    lis = ''
    for t, img, alt, w, hh, title, text in STOPS:
        lis += (f'<li class="ddp-st"><div class="t">{t}</div><div class="ddp-rail" aria-hidden="true"></div>'
                f'<div class="ph"><img src="/img/{img}" alt="{alt}" width="{w}" height="{hh}" loading="lazy" decoding="async"></div>'
                f'<h3>{title}</h3><p>{text}</p></li>')
    return (
        '<!--ddp:day-->'
        '<p class="ddp-intro">Your lounger is set, the towels are out, and the infinity pool is a few steps from the sand. '
        'Order lunch from Blushy’s Bar &amp; Grill, stay for the sunset, and stay on for dinner if you like.</p>'
        '<section class="ddp-day" id="dp-day" aria-labelledby="ddp-day-h">'
        '<div class="ddp-day-h"><p class="ddp-eb">Your day, hour by hour</p>'
        '<h2 class="ddp-h2" id="ddp-day-h">Seven to ten, <em class="ddp-u">the slow way</em></h2></div>'
        f'<ol class="ddp-tl">{lis}</ol>'
        '</section><!--/ddp:day-->\n\n')


def included(ul, not_inc):
    return (
        '<section class="band dark" id="dp-inc" aria-labelledby="dpi-h"><div class="wrap dp-w ddp-w">'
        '<p class="ddp-eb line">What’s included</p>'
        '<h2 class="ddp-h2" id="dpi-h">Twelve things, <em class="ddp-u">one price</em></h2>'
        f'{ul}{not_inc}'
        '</div></section>')


def how(reserve):
    steps = [
        ('Reserve online', 'Choose your date and how many adults and children are coming.',
         '<rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M4 10h16M8.5 3v4M15.5 3v4"/>'),
        ('Your confirmation arrives', 'You get a confirmation by email. Nothing is charged online.',
         '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>'),
        ('Arrive from 7 AM', 'Come any time from 7 AM, check in at the front desk and pay by card. Your welcome drink is next.',
         '<path d="M6 4h12l-1.2 6.5a4.9 4.9 0 0 1-9.6 0z"/><path d="M12 15v5M8.5 20h7M14 4l2-2.5"/>'),
    ]
    lis = ''.join(f'<li class="ddp-step">{ico(p)}<span class="n" aria-hidden="true">{i}</span><h3>{t}</h3><p>{x}</p></li>'
                  for i, (t, x, p) in enumerate(steps, 1))
    return (
        '<section class="band" id="dp-how" aria-labelledby="dph-h"><div class="wrap dp-w ddp-w">'
        '<p class="ddp-eb line">How it works</p>'
        '<h2 class="ddp-h2" id="dph-h">Reserve online, <em class="ddp-u">pay at the hotel</em></h2>'
        f'<ol class="ddp-steps">{lis}</ol>'
        f'<div class="ddp-go"><a class="ddp-btn" href="{reserve}" target="_blank" rel="noopener" data-umami-event="daypass-reserve">Reserve your day {ARROW}</a>'
        '<p>No payment online. You pay at the hotel on the day.</p></div>'
        '</div></section>')


# ---------------------------------------------------------------- helpers
def rep(h, old, new, name):
    if old in h:
        log.append(f'    {name}'); return h.replace(old, new)
    if new in h:
        log.append(f'    {name}: already'); return h
    log.append(f'    !! NOT FOUND: {name}'); return h


def polish(h):
    em = lambda a, b: f'{a} <em>{b}</em>'
    h = pz_nav(h, [('dp-day', 'Your day', 'onpage-daypass-day'), ('dp-inc', 'What’s included', 'onpage-daypass-included'),
                   ('dp-how', 'How it works', 'onpage-daypass-how'), ('dp-gallery', 'Gallery', 'onpage-daypass-gallery'),
                   ('dp-reviews', 'Reviews', 'onpage-daypass-reviews'), ('dp-faq', 'FAQ', 'onpage-daypass-faq'),
                   ('dp-contacts', 'Contacts', 'onpage-daypass-contacts')])
    h = pz_head(h, 'dpg-h', 'Gallery', em('Your day,', 'in pictures'))
    h = pz_head(h, 'dpr-h', 'In their own words', em('What Day Pass guests', 'say'))
    h = pz_head(h, 'dpk-h', 'Practical details', em('Good to', 'know'), dark=True)
    h = pz_head(h, 'dpf-h', 'Questions and answers', em('Day Pass', 'questions'))
    h = pz_head(h, 'dpm-h', 'While you’re here', em('Make', 'more of it'))
    h = pz_head(h, 'dpc-h', 'Get in touch', em('Contacts', 'and map'))

    # the photo row: arrows for a laptop, next to the counter
    arrows = ('<span class="pz-arrows"><button type="button" aria-label="Previous photos" data-umami-event="daypass-gallery-prev">' + ARROW +
              '</button><button type="button" aria-label="Next photos" data-umami-event="daypass-gallery-next">' + ARROW + '</button></span>')
    h = re.sub(r'<span class="pz-arrows">.*?</button></span>', '', h, flags=re.S)
    m = re.search(r'<section[^>]*\bid="dp-gallery"[^>]*>.*?<div class="gal-head">.*?<span class="count"[^>]*>.*?</span>', h, flags=re.S)
    if m:
        h = h[:m.end()] + arrows + h[m.end():]; log.append('    polish: arrows for the photo row')
    else:
        log.append('    !! NOT FOUND: polish photo row head')

    # Good to know: the ticket and the first screen already give the hours, the pool hours, 20 guests a day and 10 per booking.
    # The "Your day" card goes; its one own line ("One price, ...") moves to Paying. The two children's prices become one short line.
    m = re.search(r'<section[^>]*\bid="dp-good"[^>]*>.*?</section>', h, flags=re.S)
    if not m:
        log.append('    !! NOT FOUND: polish Good to know'); return h
    g = m.group(0)
    ONE = '<p class="gk-note">One price, whether you come for an hour or the whole day.</p>'
    card = re.search(r'<div class="gk">\s*<h3>Your day</h3>.*?</div>\s*(?=<div class="gk">\s*<h3>Paying</h3>)', g, flags=re.S)
    if card:
        top = h[:m.start()]
        need = ('7 AM – 10 PM', '9 AM – 5 PM', '20 guests a day', 'up to 10 per booking')
        miss = [x for x in need if x not in top]
        if miss:
            log.append('    !! polish: not above Good to know: ' + ', '.join(miss) + ' - the "Your day" card is kept')
        else:
            g = g[:card.start()] + g[card.end():]
            if ONE not in g:
                g, n = re.subn(r'(<h3>Paying</h3>.*?</dl>)', lambda x: x.group(1) + '\n      ' + ONE, g, count=1, flags=re.S)
                if not n: log.append('    !! NOT FOUND: polish Paying card')
            log.append('    polish: Good to know without the "Your day" card (its own line moved to Paying)')
    elif '<h3>Your day</h3>' not in g and ONE in g:
        log.append('    polish: Good to know: already three cards')
    else:
        log.append('    !! NOT FOUND: polish "Your day" card')
    kids_old = '<div><dt>Ages 0–3</dt><dd>Free</dd></div><div><dt>Ages 4–12</dt><dd>$20</dd></div>'
    kids_new = '<div><dt>Day Pass</dt><dd>Ages 0–3 free · ages 4–12 US$20</dd></div>'
    if kids_old in g:
        g = g.replace(kids_old, kids_new); log.append('    polish: children’s prices in one line')
    elif kids_new in g:
        log.append('    polish: children’s prices in one line: already')
    else:
        log.append('    !! NOT FOUND: polish children’s prices')
    return h[:m.start()] + g + h[m.end():]


def build(h):
    # 0. our own assets out (they go back in at the end)
    h = re.sub(r'<link id="%s-font"[^>]*>' % SID, '', h)
    h = re.sub(r'<style id="%s-css">.*?</style>' % SID, '', h, flags=re.S)
    h = re.sub(r'<script id="%s-js">.*?</script>' % SID, '', h, flags=re.S)

    m = re.search(r'<a class="bk" href="(https://reserve\.negrilfooteprints\.com/daypass/[^"]*)"', h)
    reserve = m.group(1) if m else RESERVE
    if not m: log.append('    !! NOT FOUND: reserve link in the header (default used)')

    # 1. meta
    desc = ('Spend the day at Negril FootePrints Hotel on Seven Mile Beach, 7 AM – 10 PM: beach, infinity pool (9 AM – 5 PM), '
            'loungers, towels and a welcome drink. US$30 adults, US$20 ages 4–12.')
    h, n = re.subn(r'(<meta (?:name="description"|property="og:description") content=")[^"]*(")', lambda m: m.group(1) + desc + m.group(2), h)
    log.append(f'    meta descriptions: {n}' if n == 2 else f'    !! NOT FOUND: meta descriptions ({n} of 2)')

    # 2. first screen
    m = re.search(r'<header class="sec-hero"[^>]*>.*?</header>', h, flags=re.S)
    if m:
        h = h[:m.start()] + hero(reserve) + h[m.end():]; log.append('    first screen: text + ticket')
    else:
        log.append('    !! NOT FOUND: first screen (header.sec-hero)')

    # 3. the old strip under the first screen (lede, prices, button): its content now lives in the first screen and the intro
    h, n = re.subn(r'<div class="wrap sec-body dp-top">.*?<p class="cta-note">.*?</p>\s*</div>\s*</div>\s*', '', h, count=1, flags=re.S)
    log.append('    old price strip removed (moved into the ticket)' if n else '    old price strip: already moved')

    # 4. intro + the day by the hours, right after the page navigation
    h = re.sub(r'<!--ddp:day-->.*?<!--/ddp:day-->\s*', '', h, flags=re.S)
    m = re.search(r'<header class="sec-hero" id="ddp-hero">.*?</header>\s*<nav class="navstrip.*?</nav>\s*', h, flags=re.S)
    if m:
        h = h[:m.end()] + day() + h[m.end():]; log.append('    intro + the day by the hours')
    else:
        log.append('    !! NOT FOUND: navigation strip after the first screen')

    # 5. twelve things (the page's own list and its "not included" note, kept word for word)
    m = re.search(r'<section[^>]*\bid="dp-inc"[^>]*>.*?</section>', h, flags=re.S)
    ul = m and re.search(r'<ul class="inc">.*?</ul>', m.group(0), flags=re.S)
    ni = m and re.search(r'<div class="not-inc">.*?</a></div>\s*</div>', m.group(0), flags=re.S)
    if m and ul and ni:
        items = ul.group(0)
        if items.count('<li>') != 12: log.append(f'    !! the included list has {items.count("<li>")} items, not 12')
        if '<span>The infinity pool</span>' in items:
            items = items.replace('<span>The infinity pool</span>', '<span>The infinity pool <small>open 9 AM – 5 PM</small></span>')
        elif 'The infinity pool <small>' not in items:
            log.append('    !! NOT FOUND: the infinity pool item')
        h = h[:m.start()] + included(items, ni.group(0)) + h[m.end():]; log.append('    twelve things for one price')
    else:
        log.append('    !! NOT FOUND: What’s included section')

    # 6. how it works: three steps, no QR code
    m = re.search(r'<section[^>]*\bid="dp-how"[^>]*>.*?</section>', h, flags=re.S)
    if m:
        h = h[:m.start()] + how(reserve) + h[m.end():]; log.append('    how it works: three steps')
    else:
        log.append('    !! NOT FOUND: How it works section')

    # 7. order: day -> included -> how -> (gallery and the rest, unchanged)
    inc = re.search(r'<section[^>]*\bid="dp-inc"[^>]*>.*?</section>\s*', h, flags=re.S)
    hw = re.search(r'<section[^>]*\bid="dp-how"[^>]*>.*?</section>\s*', h, flags=re.S)
    gal = re.search(r'<section[^>]*\bid="dp-gallery"', h)
    if inc and hw and gal:
        a, b = inc.group(0).rstrip() + '\n\n', hw.group(0).rstrip() + '\n\n'
        for mm in sorted((inc, hw), key=lambda x: -x.start()):
            h = h[:mm.start()] + h[mm.end():]
        g = re.search(r'<section[^>]*\bid="dp-gallery"', h).start()
        h = h[:g] + a + b + h[g:]; log.append('    order: included, how it works, then the gallery')
    else:
        log.append('    !! NOT FOUND: sections to order')

    # 8. polish pass: headings, the photo row, Good to know without what the ticket already says
    h = polish(h)
    h = rep(h, 'whether you arrive at 9 AM or 1 PM, and whether you leave at noon or at 5.</p>',
            'whether you arrive at 7 AM or 1 PM, and whether you leave at noon or stay for dinner.</p>', 'FAQ: same price all day')
    view = h[h.find('<body'):h.find('<footer')]
    left = [x for x in ('9 AM – 5 PM daily', 'from 9 AM', 'QR code', 'until five', 'After five', 'ends at 5 PM') if x in view]
    if left: log.append('    !! still on the page: ' + ', '.join(left))

    # 9. assets back
    if '</body>' in h: h = h.replace('</body>', PZ_JS + '</body>', 1)
    else: log.append('    !! NOT FOUND: </body>')
    if '</head>' in h:
        h = h.replace('</head>', FONT + CSS + '</head>', 1)
    else:
        log.append('    !! NOT FOUND: </head>')
    return h


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('day-pass')
    new = build(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8'); log.append('    written')
    else:
        log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
