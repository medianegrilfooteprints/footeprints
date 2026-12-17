#!/usr/bin/env python3
"""design_spa.py — the chosen design of the Audrey’s Spa page (choice file 16–17 Dec 2026, item 5).

Blocks, top to bottom:
  C1 first screen: dark, on the Ocean waves, three arches; the page's own title, intro, facts and "Request a treatment"
  A2 the story of Audrey’s name (only Audrey), drawn as the family card with a monogram from mock-up C
  A3 three doors by time (Thirty minutes / An hour / For two) — names, times and prices are READ from the page's
     own treatment menu, never typed here; each door scrolls to the full menu
  A4 a short tax line and "Request a treatment" (the full tax sentence stays once, under the full menu)
Polish pass (17 Dec): the rest of the page in the same language, with alternating backgrounds:
  all treatments (Ocean, waves) -> how booking works (Shell; the two photos of the old gallery that are not in the
  first screen sit here) -> reviews (Sand, waves) -> good to know (Ocean, waves) -> questions (Shell)
  -> make more of it (Sand) -> contacts (Shell).

Run order: ... audit_fixes.py -> fix_*.py -> fix_sitewide.py -> design_spa.py -> menu_sync.py
Usage: python3 build/design_spa.py          (touches only public/spa/index.html; re-runnable)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'spa' / 'index.html'
SID = 'design_spa'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
HERO_BTN = ('<div class="hero-cta"><button class="btn btn-main" type="button" data-spa-book '
            'data-umami-event="spa-hero-book">Request a treatment</button></div><!--/hero-cta-->')


def ico(path):
    return ('<svg class="dsp-ico" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{path}</svg>')


FONT = ('<link id="design_spa-font" rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap">')

CSS = r'''<style id="design_spa-css">
/* design_spa.py — Audrey’s Spa page, chosen design (C1, A2 as the family card, A3, A4) */
#view-spa .dsp-u{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px; -webkit-box-decoration-break:clone; box-decoration-break:clone}
#view-spa .dsp-eb{margin:0; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink); display:flex; align-items:center; gap:16px}
#view-spa .dsp-eb.line::after{content:""; flex:1; height:1px; background:currentColor; opacity:.28}
#view-spa .dsp-h2{margin:0; font-family:var(--display); font-weight:400; font-size:clamp(28px,3.5vw,42px); line-height:1.16; letter-spacing:-.012em; color:var(--ink); text-wrap:balance}
#view-spa .dsp-btn{display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:54px; padding:0 30px; border:0; border-radius:999px; background:var(--seafoam); color:var(--ocean-deep); font:600 16.5px/1.2 var(--body); cursor:pointer; white-space:nowrap; transition:background .15s}
#view-spa .dsp-btn:hover{background:#6ec7af}
#view-spa .dsp-btn:focus-visible, #view-spa .dsp-more:focus-visible{outline:3px solid var(--ocean); outline-offset:3px}
#view-spa .dsp-in{max-width:1240px; margin:0 auto; padding-inline:18px}
@media (min-width:600px){ #view-spa .dsp-in{padding-inline:28px} }
@media (min-width:1024px){ #view-spa .dsp-in{padding-inline:40px} }

/* ---- first screen: dark, three arches */
#view-spa > #dsp-hero{display:block; min-height:0; overflow:hidden; color:#fff; background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center top/cover no-repeat}
.dsp-hero-in{max-width:1240px; margin:0 auto; padding:30px 18px 40px; display:grid; gap:30px}
.dsp-h-text{order:-1; display:flex; flex-direction:column; gap:16px; min-width:0}
#dsp-hero .eyebrow{order:1; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:rgba(255,255,255,.9)}
#view-spa #dsp-hero h1{order:2; margin:0; font-size:clamp(32px,8.4vw,44px); line-height:1.12; letter-spacing:-.012em; color:#fff}
#view-spa #dsp-hero h1 .h1b{display:inline; font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px; -webkit-box-decoration-break:clone; box-decoration-break:clone}
#view-spa #dsp-hero h1 .h1b::before{content:"\A"; white-space:pre}
#dsp-hero .lede{order:3; margin:0; max-width:50ch; font-size:17px; line-height:1.55; color:rgba(255,255,255,.88)}
#dsp-hero .hero-cta{order:4; display:flex; margin:6px 0 0}
#dsp-hero .hero-cta .btn{flex:1 1 auto; width:auto; min-height:54px; padding:0 30px; border:0; border-radius:999px; background:var(--seafoam); color:var(--ocean-deep); font:600 16.5px/1.2 var(--body); justify-content:center}
#dsp-hero .hero-cta .btn:hover{background:#6ec7af}
#dsp-hero .hero-cta .btn:focus-visible{outline:3px solid #fff; outline-offset:3px}
#dsp-hero .cta-note{order:5; margin:-4px 0 0; text-align:left; font-size:14px; line-height:1.45; color:rgba(255,255,255,.82)}
#dsp-hero .spa-facts{order:6; margin-top:10px; padding-top:16px; background:none; border-radius:0; overflow:visible; border-top:1px solid rgba(255,255,255,.22); color:#fff}
#dsp-hero .spa-facts > div{padding:0 10px 0 0}
#dsp-hero .spa-facts > div + div{padding-left:12px; border-left:1px solid rgba(255,255,255,.22)}
#dsp-hero .spa-facts b{color:#fff; font-size:clamp(18px,4.8vw,24px)}
#dsp-hero .spa-facts span{color:rgba(255,255,255,.84)}
.dsp-arches{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; height:250px; min-width:0}
.dsp-arches figure{margin:0; min-height:0; border-radius:999px 999px 14px 14px; overflow:hidden; background:var(--ocean-deep)}
.dsp-arches figure:nth-child(1){margin-top:26px}
.dsp-arches figure:nth-child(2){margin-bottom:26px}
.dsp-arches figure:nth-child(3){margin:13px 0}
#view-spa #dsp-hero .dsp-arches img{display:block; width:100%; height:100%!important; aspect-ratio:auto!important; max-height:none!important; object-fit:cover}
@media (min-width:600px){
  .dsp-hero-in{padding:44px 28px 52px; gap:36px}
  #dsp-hero .hero-cta .btn{flex:0 0 auto}
  .dsp-arches{height:360px; gap:16px; width:100%; max-width:640px; margin:0 auto}
  .dsp-arches figure:nth-child(1){margin-top:40px}
  .dsp-arches figure:nth-child(2){margin-bottom:40px}
  .dsp-arches figure:nth-child(3){margin:20px 0}
  #dsp-hero .spa-facts{max-width:560px}
}
@media (min-width:960px){
  .dsp-hero-in{grid-template-columns:minmax(0,1.02fr) minmax(0,1fr); gap:50px; align-items:center; padding:52px 40px 84px}
  .dsp-h-text{gap:20px}
  #view-spa #dsp-hero h1{font-size:clamp(38px,3.7vw,52px)}
  #dsp-hero .lede{font-size:18.5px}
  .dsp-arches{height:clamp(440px,39vw,560px); gap:18px; max-width:none}
  .dsp-arches figure{border-radius:999px 999px 20px 20px}
  .dsp-arches figure:nth-child(1){margin-top:60px}
  .dsp-arches figure:nth-child(2){margin-bottom:60px}
  .dsp-arches figure:nth-child(3){margin:30px 0}
}

/* ---- the name on the door: Audrey */
.dsp-name{background:var(--shell); padding:52px 0 56px}
.dsp-name-in{display:grid; gap:34px}
.dsp-name-t{display:grid; gap:16px; align-content:center; min-width:0}
.dsp-name-t p.x{margin:0; max-width:52ch; font-size:17px; line-height:1.6; color:var(--ink-soft)}
.dsp-card{position:relative; margin:56px auto 0; width:100%; max-width:440px; padding:0 26px 30px; border-radius:22px; text-align:center; color:#fff; background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat}
.dsp-mono{display:flex; align-items:center; justify-content:center; width:112px; height:112px; margin:-56px auto 14px; border-radius:50%; background:var(--seafoam); color:var(--ocean-deep); font-family:var(--display); font-style:italic; font-weight:300; font-size:54px; line-height:1; box-shadow:0 0 0 8px var(--shell)}
.dsp-card small{display:block; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam)}
.dsp-card h3{margin:8px 0 10px; font-family:var(--display); font-weight:400; font-size:30px; line-height:1.2; letter-spacing:-.012em; color:#fff}
.dsp-card p{margin:0 auto; max-width:32ch; font-size:16px; line-height:1.55; color:rgba(255,255,255,.9)}
.dsp-card .pl{margin-top:20px; padding-top:16px; border-top:1px solid rgba(255,255,255,.22); max-width:none; font-weight:600; font-size:15px; color:#fff}
@media (min-width:900px){
  .dsp-name{padding:84px 0 92px}
  .dsp-name-in{grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr); gap:72px; align-items:center}
  .dsp-name-t{gap:20px}
  .dsp-name-t p.x{font-size:18px}
  .dsp-card{margin:56px 0 0 auto; padding:0 34px 36px}
  .dsp-card h3{font-size:32px}
  .dsp-card p{font-size:16.5px}
}

/* ---- three doors by time + the tax line */
.dsp-doors{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat; padding:52px 0 56px}
.dsp-doors-h{display:grid; gap:14px}
.dsp-grid{display:grid; gap:16px; margin-top:28px}
.dsp-door{display:flex; flex-direction:column; min-width:0; width:100%; max-width:560px; margin:0 auto; padding:22px 22px 14px; border-radius:22px; background:var(--shell); color:var(--ink)}
.dsp-door .ph{display:block; width:100%; height:150px; object-fit:cover; border-radius:80px 80px 14px 14px; margin-bottom:22px}
.dsp-door .dsp-ico{width:30px; height:30px; color:var(--seafoam-ink)}
.dsp-door h3{margin:14px 0 4px; font-family:var(--display); font-weight:400; font-size:28px; line-height:1.2; letter-spacing:-.012em; color:var(--ink)}
.dsp-door .s{margin:0 0 16px; font-size:15px; line-height:1.45; color:var(--ink-soft)}
.dsp-rows{list-style:none; margin:0; padding:0}
.dsp-rows li{display:flex; justify-content:space-between; align-items:baseline; gap:14px; padding:12px 0; border-top:1px solid rgba(22,52,58,.12); font-size:16px; line-height:1.35; font-weight:500}
.dsp-rows .d{flex:none; white-space:nowrap; font-weight:400; color:var(--ink-soft)}
.dsp-rows .d b{margin-left:8px; font-weight:600; color:var(--ink); font-variant-numeric:tabular-nums}
.dsp-door .n24{margin:0; padding:12px 0 0; border-top:1px solid rgba(22,52,58,.12); font-size:15px; line-height:1.5; color:var(--ink-soft)}
.dsp-door .n24 + .n24{border-top:0; padding-top:8px}
.dsp-more{margin-top:auto; padding-top:8px; align-self:flex-start; display:inline-flex; align-items:center; gap:8px; min-height:48px; font:600 15.5px/1.2 var(--body); color:var(--seafoam-ink); text-decoration:none; border-radius:8px}
.dsp-more:hover{text-decoration:underline; text-underline-offset:3px}
.dsp-tax{margin-top:26px; display:grid; gap:18px}
.dsp-tax p{margin:0; max-width:64ch; font-size:14.5px; line-height:1.55; color:var(--ink-soft)}
#spa-menu{scroll-margin-top:64px}
@media (min-width:600px){ .dsp-door .ph{height:170px} .dsp-tax .dsp-btn{justify-self:start} }
@media (min-width:900px){
  .dsp-doors{padding:78px 0 84px}
  .dsp-grid{grid-template-columns:repeat(3,minmax(0,1fr)); gap:22px; margin-top:40px}
  .dsp-door{max-width:none; padding:26px 26px 18px}
  .dsp-tax{grid-template-columns:minmax(0,1fr) auto; align-items:center; gap:40px; margin-top:30px}
}
@media (min-width:900px) and (max-width:1139px){ .dsp-rows li{font-size:15px} .dsp-door{padding-inline:20px} }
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

PZ_SECS = [('spa-menu', 'ocean', []), ('spa-how', 'shell', []), ('spa-reviews', 'sandw', ['reviews', 'ask']), ('spa-good', 'ocean', ['good']),
           ('spa-faq', 'shell', ['faq']), ('spa-more', 'sand', ['more']), ('spa-contacts', 'shell', ['contacts'])]
PZ_OWN = r"""
/* ---- polish pass, this page only */
#view-spa .pz-h2 em{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px}
/* all treatments: the foot of the menu (the tax sentence in full, once) */
#view-spa #spa-menu .fine{margin:30px 0 0; padding-top:22px; border-top:1px solid rgba(255,255,255,.22); max-width:none; font-size:14.5px; line-height:1.55; color:rgba(255,255,255,.86)}
#view-spa #spa-menu > .block > .btn{margin-top:20px; min-height:54px; padding:0 30px; font-size:16.5px; color:var(--ocean-deep)}
#view-spa #spa-menu > .block > .btn:focus-visible{outline:3px solid #fff; outline-offset:3px}
@media (min-width:600px){ #view-spa #spa-menu > .block > .btn{justify-self:start} }
@media (min-width:900px){
  #view-spa #spa-menu > .block{grid-template-columns:minmax(0,1fr) auto; column-gap:40px}
  #view-spa #spa-menu > .block > *{grid-column:1 / -1}
  #view-spa #spa-menu > .block > .fine{grid-column:1; margin-top:36px; padding-top:26px; align-self:center}
  #view-spa #spa-menu > .block > .btn{grid-column:2; margin-top:36px; align-self:end}
}
/* the small Request links of the menu: a finger-sized touch area */
#view-spa #spa-menu .tr-req{position:relative}
#view-spa #spa-menu .tr-req::after{content:""; position:absolute; inset:-13px -10px}
/* how booking works: three steps and two photos */
#view-spa .pz-how{display:grid; gap:36px}
#view-spa #spa-how .steps{border-top:1px solid rgba(22,52,58,.14)}
#view-spa #spa-how .steps li{grid-template-columns:50px minmax(0,1fr); gap:14px; align-items:center; padding:18px 0; border-bottom:1px solid rgba(22,52,58,.14); font-size:16.5px; line-height:1.5; color:var(--ink)}
#view-spa #spa-how .steps li::before{font-family:var(--display); font-style:italic; font-weight:300; font-size:44px; line-height:1; color:var(--seafoam-ink)}
#view-spa .pz-how-ph{display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:14px; align-items:start; max-width:520px}
#view-spa .pz-how-ph figure{margin:0; min-width:0}
#view-spa .pz-how-ph img{display:block; width:100%; aspect-ratio:3/4; object-fit:cover; border-radius:999px 999px 18px 18px}
#view-spa .pz-how-ph figure + figure{margin-top:36px}
#view-spa .pz-how-ph figure + figure img{border-radius:18px}
#view-spa .pz-how-ph figcaption{padding:12px 2px 0; font-size:14.5px; line-height:1.4; color:var(--ink-soft)}
@media (min-width:900px){
  #view-spa .pz-how{grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr); gap:72px; align-items:center}
  #view-spa #spa-how .steps li{grid-template-columns:64px minmax(0,1fr); padding:24px 0; font-size:18px}
  #view-spa #spa-how .steps li::before{font-size:54px}
  #view-spa .pz-how-ph{gap:20px; max-width:none}
  #view-spa .pz-how-ph figure + figure{margin-top:56px}
}
"""
CSS += pz_css('#view-spa', PZ_SECS, '/img/d-daypass-waves-sand.webp', '/img/d-daypass-waves-ocean.webp') + PZ_OWN + '</style>'

# ---------------------------------------------------------------- blocks
def hero(eyebrow, h1, lede, facts, note, cta):
    def arch(src, alt, pos):
        return (f'<figure><img src="/img/{src}" alt="{alt}" width="800" height="1200" decoding="async" '
                f'style="object-position:{pos}"></figure>')
    return (
        '<header class="sec-hero" id="dsp-hero"><div class="dsp-hero-in">'
        '<div class="dsp-arches">'
        + arch('spa.webp', 'A therapist’s hands at work during a massage at Audrey’s Spa', '50% 62%')
        + arch('g09.webp', 'The treatment table by the garden window, with a folded towel and a red flower', '50% 58%')
        + arch('d-spa-stones.webp', 'Warm stones along the back during a hot stone massage', '50% 50%')
        + '</div>'
        f'<div class="dsp-h-text">{eyebrow}{h1}{lede}{facts}{note}{cta}</div></div></header>')


def name_block():
    return (
        '<section class="dsp-name" id="spa-name" aria-labelledby="dsp-name-h"><div class="dsp-in dsp-name-in">'
        '<div class="dsp-name-t"><p class="dsp-eb line">The name on the door</p>'
        '<h2 class="dsp-h2" id="dsp-name-h">Named after Audrey Foote, <em class="dsp-u">the matriarch of the hotel</em></h2>'
        '<p class="x">Audrey opened the hotel in 1985 with her husband, Dane “Blushy” Foote, '
        'and ran it for many years together with her daughter.</p></div>'
        '<div class="dsp-card"><div class="dsp-mono" aria-hidden="true">A</div><small>The matriarch</small>'
        '<h3>Audrey Foote</h3><p>The mainstay of Negril FootePrints Hotel. Serene, like the spa that carries her name.</p>'
        '<p class="pl">Audrey’s Spa</p></div>'
        '</div></section>')


# door -> (key, title, line, photo, alt, position, icon, [(treatment name as in the menu, minutes)], notes)
DOORS = [
    ('30', 'Thirty minutes', 'When time is short.', 'd-spa-towel.webp',
     'A spa towel with the hotel’s wave mark, a folded towel and a red flower on top', '50% 78%',
     '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
     [('Express Back Massage', 30), ('Revitalizing Mini Facial', 30), ('Coffee, Sugar or Salt Scrub', 30)], []),
    ('60', 'An hour', 'A full treatment, unhurried.', 'd-spa-hands.webp',
     'A therapist’s hands on a guest’s back during a massage', '50% 40%',
     '<path d="M5 19C5 10 10 5 19 5c0 9-5 14-14 14z"/><path d="M5 19l8-8"/>',
     [('Balancing Massage', 60), ('Deep Tissue Massage', 60), ('Radiant Glow Facial', 60), ('Aloe Mint', 60)], []),
    ('two', 'For two', 'Side by side, in the same room.', 'd-spa-swan.webp',
     'A towel folded like a shell with a red flower, ready on the treatment table', '50% 55%',
     '<circle cx="8.5" cy="8" r="3"/><circle cx="16" cy="9" r="2.5"/><path d="M3 19c.4-3.4 2.6-5 5.5-5s5.1 1.6 5.5 5M15 14.2c3 0 5 1.3 5.6 4.3"/>',
     [('Couples Massage', 60)],
     ['Please give us 24 hours’ notice, so we can arrange two therapists and the room.',
      'You can also ask for any treatment for two people: choose <b>For 2 people</b> in the request form.']),
]


def price(menu, name, minutes):
    """The price of a treatment for a given time, read from the page's own menu."""
    m = re.search(r'<span class="name">%s</span><span class="opts">(.*?)</span></span>' % re.escape(name.replace('&', '&amp;')), menu, flags=re.S)
    if not m: return None
    p = re.search(r'<em>%d min[^<]*</em>\s*(\$\d+)' % minutes, m.group(1))
    return p.group(1) if p else None


TAX_SHORT = 'Prices in US dollars, plus 10% tax and 15% service.'


def doors(menu):
    cards = ''
    for key, title, line, img, alt, pos, icon, rows, notes in DOORS:
        lis = ''
        for name, minutes in rows:
            p = price(menu, name, minutes)
            if not p:
                log.append(f'    !! NOT FOUND: {name}, {minutes} min in the treatment menu (row left out)'); continue
            lis += f'<li><span class="n">{name}</span><span class="d">{minutes} min<b>{p}</b></span></li>'
        if not lis:
            log.append(f'    !! door "{title}" has no rows (left out)'); continue
        extra = ''.join(f'<p class="n24">{n}</p>' for n in notes)
        cards += (
            f'<article class="dsp-door"><img class="ph" src="/img/{img}" alt="{alt}" width="900" height="1350" loading="lazy" decoding="async" '
            f'style="object-position:{pos}">{ico(icon)}<h3>{title}</h3><p class="s">{line}</p>'
            f'<ul class="dsp-rows">{lis}</ul>{extra}'
            f'<a class="dsp-more" href="#spa-menu" data-jump="spa-menu" data-ev="spa-door-{key}">See all treatments {ARROW}</a></article>')
    return (
        '<section class="dsp-doors" id="spa-doors" aria-labelledby="dsp-doors-h"><div class="dsp-in">'
        '<div class="dsp-doors-h"><p class="dsp-eb line">Choose by time</p>'
        '<h2 class="dsp-h2" id="dsp-doors-h">Start with the time you have, <em class="dsp-u">we’ll do the rest</em></h2></div>'
        f'<div class="dsp-grid">{cards}</div>'
        f'<div class="dsp-tax"><p>{TAX_SHORT}</p>'
        '<button type="button" class="dsp-btn" data-spa-book data-umami-event="spa-book-doors">Request a treatment</button></div>'
        '</div></section>')


HOW_PHOTOS = [('spa-room.webp', 'Side by side, in our treatment room', 'Side by side, in our treatment room'),
              ('poolfruit.webp', 'Hotel and Day Pass guests relaxing by the pool', 'Afterwards, the pool for hotel and Day Pass guests')]


def polish(h):
    em = lambda a, b: f'{a} <em>{b}</em>'
    h = pz_nav(h, [('spa-doors', 'By time', 'onpage-spa-doors'), ('spa-menu', 'Menu', 'onpage-spa-menu'), ('spa-how', 'Booking', 'onpage-spa-how'),
                   ('spa-reviews', 'Reviews', 'onpage-spa-reviews'), ('spa-faq', 'FAQ', 'onpage-spa-faq'), ('spa-contacts', 'Contacts', 'onpage-spa-contacts')])
    h = pz_head(h, 'spm-h', 'The full menu', em('All', 'treatments'), dark=True)
    h = pz_head(h, 'spr-h', 'Google · Tripadvisor', em('What spa guests', 'say'))
    h = pz_head(h, 'spk-h', 'Practical details', em('Good to', 'know'), dark=True)
    h = pz_head(h, 'spf-h', 'Questions and answers', em('Spa', 'questions'))
    h = pz_head(h, 'spmo-h', 'While you’re here', em('Make', 'more of it'))
    h = pz_head(h, 'spc-h', 'Get in touch', em('Contacts', 'and map'))

    # the old photo row: two of its four photos are the arches of the first screen; the other two move into "How booking works"
    g = re.search(r'<section[^>]*\bid="spa-gallery"[^>]*>.*?</section>\s*', h, flags=re.S)
    if g:
        miss = [f for f, _, _ in HOW_PHOTOS if f'/img/{f}"' not in g.group(0)]
        other = [x for x in re.findall(r'<img src="/img/([^"]+)"', g.group(0)) if x not in [f for f, _, _ in HOW_PHOTOS] and f'/img/{x}"' not in h[:g.start()]]
        if miss or other:
            log.append('    !! polish: the photo row is not as expected (' + ', '.join(miss + other) + ') - kept as it is')
        else:
            h = h[:g.start()] + h[g.end():]; log.append('    polish: photo row folded into "How booking works" (two photos; the other two are in the first screen)')
    else:
        log.append('    polish: photo row: already folded')

    # how booking works: its three steps word for word, with the two photos; right after the full menu
    m = re.search(r'(<section[^>]*\bid="spa-how"[^>]*>)(.*?)</section>\s*', h, flags=re.S)
    ol = m and re.search(r'<ol class="steps">.*?</ol>', m.group(2), flags=re.S)
    menu = re.search(r'<section class="band dark" id="spa-menu".*?</div></section>\s*', h, flags=re.S)
    if not (m and ol and menu):
        log.append('    !! NOT FOUND: polish How booking works / treatment menu'); return h
    figs = ''.join(f'<figure><img src="/img/{f}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>' for f, alt, cap in HOW_PHOTOS)
    head = pz_head('<h2 id="sph-h"></h2>', 'sph-h', 'Booking', em('How booking', 'works'))
    how = (m.group(1) + '<div class="wrap block dp-w">\n  ' + head + '\n  <div class="pz-how">' + ol.group(0)
           + f'<div class="pz-how-ph">{figs}</div></div>\n</div></section>\n\n')
    h = h[:m.start()] + h[m.end():]
    menu = re.search(r'<section class="band dark" id="spa-menu".*?</div></section>\s*', h, flags=re.S)
    h = h[:menu.start()] + menu.group(0).rstrip() + '\n\n' + how + h[menu.end():]
    log.append('    polish: How booking works after the full menu, with two photos')
    return h


# ---------------------------------------------------------------- build
def build(h):
    # 0. our own assets out (they go back in at the end)
    h = re.sub(r'<link id="%s-font"[^>]*>' % SID, '', h)
    h = re.sub(r'<style id="%s-css">.*?</style>' % SID, '', h, flags=re.S)

    a = h.find('<header class="sec-hero"')
    b = h.find('<section class="band dark" id="spa-menu"')
    if a < 0 or b < a:
        log.append('    !! NOT FOUND: first screen / treatment menu — nothing changed'); return h
    top = h[a:b]

    def part(rx, name, default=None):
        m = re.search(rx, top, flags=re.S)
        if m: return m.group(0)
        log.append(f'    !! NOT FOUND: {name}' + (' (default used)' if default else '')); return default

    eyebrow = part(r'<span class="eyebrow">.*?</span>', 'eyebrow of the first screen')
    h1 = part(r'<h1>.*?</h1>', 'title of the first screen')
    lede = part(r'<p class="lede">.*?</p>', 'intro paragraph')
    facts = part(r'<div class="spa-facts">(?:\s*<div>.*?</div>)+\s*</div>', 'three facts')
    note = part(r'<p class="cta-note">.*?</p>', 'note under the button')
    cta = part(r'<div class="hero-cta">.*?</div><!--/hero-cta-->', 'button of the first screen', HERO_BTN)
    nav = part(r'<nav class="navstrip.*?</nav>', 'navigation strip')
    if None in (eyebrow, h1, lede, facts, note, nav):
        log.append('    !! first part of the page is not as expected — nothing changed'); return h

    menu = re.search(r'<section class="band dark" id="spa-menu".*?</div></section>', h, flags=re.S)
    fine = menu and re.search(r'<p class="fine">(.*?)</p>', menu.group(0), flags=re.S)
    if not fine:
        log.append('    !! NOT FOUND: treatment menu or its tax line — nothing changed'); return h

    # 1–4. first screen, navigation, Audrey’s name, three doors + tax line; the old strip (intro, facts, button) now lives in the first screen
    new_top = (hero(eyebrow, h1, lede, facts, note, cta) + nav + '\n'
               + '<!--dsp:blocks-->' + name_block() + '\n' + doors(menu.group(0)) + '<!--/dsp:blocks-->\n\n')
    log.append('    first screen: three arches' if 'id="dsp-hero"' not in top else '    first screen: already (rebuilt)')
    log.append('    old strip under the first screen: moved into the first screen' if 'dp-top' in top else '    old strip: already moved')
    log.append('    the name on the door (Audrey) + three doors by time + short tax line')
    h = h[:a] + new_top + h[b:]
    h = polish(h)

    # 5. assets back
    if '</head>' in h:
        h = h.replace('</head>', FONT + CSS + '</head>', 1)
    else:
        log.append('    !! NOT FOUND: </head>')
    return h


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('spa')
    new = build(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8'); log.append('    written')
    else:
        log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
