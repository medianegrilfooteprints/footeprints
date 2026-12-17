#!/usr/bin/env python3
"""Dining hub (/dining/): the design chosen by Karina and Ramoy on 16-17 Dec 2026 (choice file, item 3).
Order on the page: B1 centred title -> B2 + B3 two sides (Blushy's by day / Gatsby's by night, with the family names)
-> A3 day ruler "One day, three tables" (with the live open-now line) -> A4 "From our kitchen" -> C2 the menu card
(the five menus) -> C4 "Build your order" in three steps.
Polish pass (17 Dec): the rest of the page in the same language, with alternating backgrounds:
reviews (Shell) -> good to know (Sand, waves; three cards, the hours live in the ruler) -> questions (Shell)
-> "Join us for dinner" (Ocean, waves) -> make more of it (Sand) -> contacts (Shell).

Re-runnable: the output is the same on every run. Touches only public/dining/index.html.
Run order: make_kids -> home_edits -> launch_links -> audit_fixes -> fix_dining -> fix_sitewide -> design_dining -> menu_sync.
The earlier scripts can be run again on the page this script leaves: their anchors are kept on purpose
(header.sec-hero + .hero-cta, the facts3 line, section#dn-where, the five a.mcard links, p.fd-order).
Usage: python3 build/design_dining.py
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'dining' / 'index.html'
log = []
TB = 'https://reserve.negrilfooteprints.com/table/?utm_source=website&utm_medium=site&utm_campaign=gatsbys'
ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

FONT = ('<link id="design_dining-font" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap" rel="stylesheet">')

CSS = r'''<style id="design_dining-css">
/* Dining hub: the chosen design (16-17 Dec 2026). Everything is scoped to #view-dining. */
#view-dining .dd-eye{display:block; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-dining .dd-sr{position:absolute!important; width:1px; height:1px; margin:-1px; padding:0; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; border:0}
#view-dining em.dd-u, #view-dining .sec-hero h1 .h1b{font-style:italic; font-weight:300; text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:2px; text-underline-offset:.16em}
#view-dining .dd-duo a:focus-visible, #view-dining .dd-duo button:focus-visible, #view-dining #dn-menus a:focus-visible{outline:2px solid currentColor; outline-offset:3px}

/* ---- B1: the first screen is a centred title on a light page */
#view-dining > .sec-hero{display:block!important; min-height:0!important; background:var(--shell); color:var(--ink); text-align:center; overflow:visible}
#view-dining > .sec-hero .cap{position:static!important; background:none}
#view-dining > .sec-hero .cap .wrap{max-width:900px; padding-block:40px 30px; gap:14px; justify-items:center}
#view-dining > .sec-hero .eyebrow{font-size:12px; font-weight:600; letter-spacing:.24em; color:var(--seafoam-ink)}
#view-dining > .sec-hero h1{margin:0; font-size:clamp(32px,8.6vw,56px); font-weight:360; line-height:1.1; letter-spacing:-.012em; color:var(--ink); text-wrap:balance}
#view-dining > .sec-hero .lede{margin:2px auto 0; max-width:620px; font-size:17px; line-height:1.55; color:var(--ink-soft); text-wrap:pretty}
#view-dining > .sec-hero .hero-cta{justify-content:center; gap:12px; margin-top:12px; width:100%}
#view-dining > .sec-hero .hero-cta .btn, #view-dining > .sec-hero .hero-cta .hc-2{min-height:52px; border-radius:999px; padding:0 26px; font-size:15.5px}
#view-dining > .sec-hero .hero-cta .btn-main{color:var(--ocean-deep)}
#view-dining > .sec-hero .hero-cta .hc-2{background:none; color:var(--seafoam-ink); border:1.4px solid currentColor}
#view-dining > .sec-hero .hero-cta .hc-2:hover{background:rgba(125,211,188,.18)}
@media (max-width:479px){ #view-dining > .sec-hero .hero-cta .btn, #view-dining > .sec-hero .hero-cta .hc-2{flex:1 1 100%} }
@media (min-width:900px){ #view-dining > .sec-hero .cap .wrap{padding-block:64px 44px; gap:18px} #view-dining > .sec-hero .lede{font-size:18px} }
/* under the navigation: who can come + the festive banner; the three hours now live in the two sides and the ruler */
#view-dining .dp-top{padding-block:22px 30px; gap:18px}
#view-dining .dp-top .spa-facts.facts3{display:none}
#view-dining .dp-top .fd-trust{text-align:center; justify-items:center}

/* ---- B2 + B3: two sides, one family */
#view-dining #dn-where{background:none; color:inherit; margin-top:0}
#view-dining .dd-duo{display:grid; grid-template-columns:minmax(0,1fr)}
#view-dining .dd-half{position:relative; min-width:0}
#view-dining .dd-L{background:var(--sand) url(/img/d-dining-waves-sand.webp) center/cover; color:var(--ink)}
#view-dining .dd-R{background:var(--ocean-deep) url(/img/d-dining-waves-ocean.webp) center/cover; color:#fff}
#view-dining .dd-ph{height:clamp(230px,62vw,430px); overflow:hidden}
#view-dining .dd-ph img{display:block; width:100%; height:100%; object-fit:cover}
#view-dining .dd-b{padding:34px 22px 44px; max-width:680px; margin-inline:auto}
#view-dining .dd-R .dd-eye{color:var(--seafoam)}
#view-dining .dd-nick{margin:14px 0 0; font-family:var(--display); font-style:italic; font-weight:300; font-size:clamp(58px,15vw,84px); line-height:1; letter-spacing:-.02em; color:var(--seafoam-ink)}
#view-dining .dd-R .dd-nick{color:var(--seafoam)}
#view-dining .dd-half h3{margin:18px 0 12px; font-family:var(--display); font-weight:360; font-size:clamp(28px,7vw,34px); line-height:1.1; letter-spacing:-.012em; color:inherit}
#view-dining .dd-story{margin:0; font-size:17.5px; line-height:1.5; text-wrap:pretty}
#view-dining .dd-desc{margin:12px 0 0; font-size:16px; line-height:1.55; color:var(--ink-soft); text-wrap:pretty}
#view-dining .dd-R .dd-desc{color:rgba(255,255,255,.84)}
#view-dining .dd-hours{display:flex; flex-wrap:wrap; gap:14px 30px; margin:24px 0; padding:16px 0; border-top:1px solid #D3CDC2; border-bottom:1px solid #D3CDC2}
#view-dining .dd-R .dd-hours{border-color:rgba(255,255,255,.22)}
#view-dining .dd-hours div{display:grid; gap:2px}
#view-dining .dd-hours dt{font:600 11.5px/1.4 var(--body); letter-spacing:.18em; text-transform:uppercase; color:var(--ink-soft)}
#view-dining .dd-R .dd-hours dt{color:rgba(255,255,255,.78)}
#view-dining .dd-hours dd{margin:0; font-family:var(--display); font-weight:360; font-size:21px; line-height:1.2; white-space:nowrap}
#view-dining .dd-links{display:flex; flex-wrap:wrap; gap:10px}
#view-dining .dd-links .btn{min-height:46px; padding:0 18px; gap:8px; border-radius:999px; font-size:15px; font-weight:500; white-space:nowrap}
#view-dining .dd-L .dd-links .btn-line{background:rgba(253,252,250,.7); border-color:#B9C4C1; color:var(--ink)}
#view-dining .dd-L .dd-links .btn-line:hover{background:var(--shell)}
#view-dining .dd-R .dd-links .btn-line{background:transparent; border-color:rgba(255,255,255,.45); color:#fff}
#view-dining .dd-R .dd-links .btn-line:hover{background:rgba(255,255,255,.1)}
#view-dining .dd-R .book2{margin-top:22px; padding-top:18px; border-top:1px solid rgba(255,255,255,.22); gap:8px}
#view-dining .dd-R .book2 .b2-k{color:rgba(255,255,255,.8)}
#view-dining .dd-R .book2 .btn{border-radius:999px; min-height:52px}
#view-dining .dd-R .book2 .btn-main{color:var(--ocean-deep)}
#view-dining .dd-R .book2 .btn-line{background:transparent; color:#fff; border-color:rgba(255,255,255,.55); cursor:pointer; font:inherit; font-weight:600}
#view-dining .dd-R .book2 .btn-line:hover{background:rgba(255,255,255,.1)}
#view-dining .dd-seal{position:absolute; z-index:3; left:50%; top:0; transform:translate(-50%,-50%); width:112px; height:112px; border-radius:50%; background:var(--shell); color:var(--ink);
  display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; box-shadow:0 14px 40px rgba(10,44,50,.25)}
#view-dining .dd-seal span{font:600 8.5px/1.3 var(--body); letter-spacing:.18em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-dining .dd-seal b{font-family:var(--display); font-weight:340; font-size:29px; line-height:1.1}
@media (min-width:560px){ #view-dining .dd-R .book2{grid-template-columns:1fr 1fr; grid-template-rows:auto auto; grid-auto-flow:column; column-gap:14px; align-items:end} }
@media (min-width:900px){
  #view-dining .dd-duo{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  #view-dining .dd-ph{height:430px}
  #view-dining .dd-b{max-width:none; margin:0; padding:54px clamp(28px,5.5vw,90px) 68px}
  #view-dining .dd-L .dd-b{padding-left:clamp(28px,7.5vw,120px)}
  #view-dining .dd-seal{left:0; top:430px; width:148px; height:148px}
  #view-dining .dd-seal span{font-size:10.5px; letter-spacing:.2em}
  #view-dining .dd-seal b{font-size:38px}
  #view-dining .dd-hours{gap:14px 34px}
  #view-dining .dd-hours dd{font-size:22px}
}

/* ---- A3: the day ruler */
#view-dining #dn-day .block{padding-block:54px 18px; gap:30px}
#view-dining .dd-head{display:grid; gap:16px; justify-items:start}
#view-dining .dd-head h2{margin:12px 0 0; font-family:var(--display); font-weight:360; font-size:clamp(30px,7.4vw,42px); line-height:1.1; letter-spacing:-.012em; color:var(--ink)}
#view-dining .dd-head .open-now{margin:0}
#view-dining .dd-bar{display:none}
#view-dining .dd-rows{list-style:none; margin:0; padding:0; display:grid; gap:10px}
#view-dining .dd-rows li{display:grid; grid-template-columns:1fr auto; gap:2px 12px; align-items:baseline; padding:14px 16px 14px 18px; border-radius:16px; background:var(--sand); border-left:6px solid #D8D2C6}
#view-dining .dd-rows li.r-l, #view-dining .dd-rows li.r-h{border-left-color:var(--seafoam)}
#view-dining .dd-rows li.r-h{margin-left:22px}
#view-dining .dd-rows li.r-d{border-left-color:var(--ocean)}
#view-dining .dd-rows b{font-family:var(--display); font-weight:400; font-size:21px; line-height:1.2; color:var(--ink)}
#view-dining .dd-rows .h{font-weight:600; font-size:15px; color:var(--seafoam-ink); white-space:nowrap}
#view-dining .dd-rows .w{grid-column:1 / -1; font-size:14.5px; line-height:1.45; color:var(--ink-soft)}
#view-dining .dd-rows li.is-now{background:#e3f4ef; box-shadow:inset 0 0 0 1.5px rgba(12,74,63,.35)}
@media (min-width:900px){
  #view-dining #dn-day .block{padding-block:84px 30px; gap:54px}
  #view-dining .dd-head{grid-template-columns:1fr auto; align-items:end}
  #view-dining .dd-rows{position:absolute; width:1px; height:1px; margin:-1px; overflow:hidden; clip:rect(0 0 0 0)}
  #view-dining .dd-bar{display:block; position:relative; height:160px}
  #view-dining .dd-seg{position:absolute; top:46px; height:46px; border-radius:999px; display:flex; align-items:center; padding:0 22px; font:600 15px var(--body); white-space:nowrap; box-shadow:inset 0 0 0 2px var(--shell)}
  #view-dining .dd-seg.s-b{left:0; width:24.14%; background:var(--sand); color:var(--ink)}
  #view-dining .dd-seg.s-l{left:24.14%; width:48.27%; background:var(--seafoam); color:var(--ocean-deep)}
  #view-dining .dd-seg.s-d{left:72.41%; width:27.59%; background:var(--ocean); color:#fff}
  #view-dining .dd-hh{position:absolute; left:58.62%; width:13.79%; top:0; font:600 12px/1.4 var(--body); letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam-ink); text-align:center; white-space:nowrap}
  #view-dining .dd-hh::after{content:""; display:block; margin:8px 2px 0; height:8px; border:1.6px solid var(--seafoam-ink); border-bottom:0; border-radius:6px 6px 0 0}
  #view-dining .dd-ls{position:absolute; right:6.9%; top:0; padding-right:10px; font:600 12px/1.4 var(--body); letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam-ink); white-space:nowrap}
  #view-dining .dd-ls::after{content:""; position:absolute; right:0; top:4px; width:1.6px; height:34px; background:var(--seafoam-ink)}
  #view-dining .dd-tick{position:absolute; top:106px; transform:translateX(-50%); font-size:14px; line-height:1.4; color:var(--ink-soft); white-space:nowrap; text-align:center}
  #view-dining .dd-tick::before{content:""; display:block; width:1.6px; height:9px; background:#9FB0AE; margin:0 auto 6px}
  #view-dining .dd-tick b{font-weight:600; color:var(--seafoam-ink)}
  #view-dining .dd-tick.t-first{transform:none; text-align:left}
  #view-dining .dd-tick.t-first::before{margin-left:0}
  #view-dining .dd-tick.t-last{transform:translateX(-100%); text-align:right}
  #view-dining .dd-tick.t-last::before{margin-right:0}
  #view-dining .dd-now{position:absolute; top:36px; width:0; height:66px; border-left:2px solid var(--ink); z-index:2}
  #view-dining .dd-now::before{content:""; position:absolute; left:-6px; top:-6px; width:10px; height:10px; border-radius:50%; background:var(--ink)}
  #view-dining .dd-now[hidden]{display:none}
}

/* ---- A4: From our kitchen, a light strip with the captions under the photos */
#view-dining #dn-gallery{background:none; color:var(--ink)}
#view-dining #dn-gallery .block{padding-block:36px 56px; gap:22px}
#view-dining #dn-gallery .label{color:var(--seafoam-ink); font-size:12px; letter-spacing:.22em}
#view-dining #dn-gallery .gal-head .count{color:var(--ink-soft)}
#view-dining #dn-gallery .gal-row{gap:14px}
#view-dining #dn-gallery .gal-row > *{flex:0 0 62%}
#view-dining #dn-gallery .shot-card{border-radius:0; overflow:visible}
#view-dining #dn-gallery .shot-card::after{display:none}
#view-dining #dn-gallery .shot-card img{aspect-ratio:4/5; border-radius:20px}
#view-dining #dn-gallery .shot-card figcaption{position:static; padding:12px 2px 0; font-family:var(--body); font-size:15px; line-height:1.4; color:var(--ink-soft)}
@media (min-width:600px){ #view-dining #dn-gallery .gal-row > *{flex-basis:calc((100% - 28px) / 3)} }
@media (min-width:900px){
  #view-dining #dn-gallery .block{padding-block:44px 96px}
  #view-dining #dn-gallery .gal-head .count{display:none}
  #view-dining #dn-gallery .gal-row{display:grid; grid-template-columns:repeat(7,minmax(0,1fr)); gap:16px; overflow:visible; margin:0; padding:0}
  #view-dining #dn-gallery .shot-card img{aspect-ratio:3/5}
  #view-dining #dn-gallery .shot-card:nth-child(even){margin-top:34px}
  #view-dining #dn-gallery .shot-card figcaption{font-size:14.5px}
}

/* ---- C2: the menu card (the five menus) + C4: Build your order */
#view-dining #dn-menus{background:var(--ocean-deep) url(/img/d-dining-waves-ocean.webp) center/cover; color:#fff}
#view-dining #dn-menus .block{padding-block:48px 52px; gap:34px}
#view-dining .dd-stage{display:grid; grid-template-columns:1fr 1fr; gap:12px; align-items:center}
#view-dining .dd-tall{margin:0; height:clamp(170px,46vw,300px); border-radius:20px; overflow:hidden; box-shadow:0 20px 50px rgba(0,0,0,.28)}
#view-dining .dd-tall img{display:block; width:100%; height:100%; object-fit:cover}
#view-dining .dd-card{grid-column:1 / -1; order:3; background:var(--shell); color:var(--ink); border-radius:22px; padding:10px; box-shadow:0 24px 60px rgba(0,0,0,.3)}
#view-dining .dd-in{border:1px solid #C9D3D1; border-radius:14px; padding:26px 16px 12px}
#view-dining .dd-in h2{margin:0 0 10px; text-align:center; font-family:var(--display); font-weight:360; font-size:clamp(30px,7.4vw,40px); line-height:1.1; letter-spacing:-.012em; color:var(--ink)}
#view-dining .dd-in .dd-eye{text-align:center; margin-bottom:10px}
#view-dining #dn-menus .mcards{display:block}
#view-dining #dn-menus .mcard{display:grid; grid-template-columns:58px minmax(0,1fr) 34px; align-items:center; gap:14px; min-height:0; padding:13px 0; border-radius:0; overflow:visible; background:none; color:var(--ink); border-top:1px solid #EAE5DC}
#view-dining #dn-menus .mcard:first-child{border-top:0}
#view-dining #dn-menus .mcard::after{display:none}
#view-dining #dn-menus .mcard img{position:static; width:58px; height:58px; border-radius:14px; opacity:1; object-fit:cover}
#view-dining #dn-menus .mcard .mc-x{position:static; display:grid; gap:3px; padding:0; align-self:center; min-width:0}
#view-dining #dn-menus .mcard .mc-x .t{font-family:var(--display); font-weight:360; font-size:24px; line-height:1.15; color:var(--ink)}
#view-dining #dn-menus .mcard .mc-x .m{min-height:0; opacity:1; font-size:14.5px; font-weight:600; line-height:1.35; color:var(--seafoam-ink)}
#view-dining #dn-menus .mcard .mc-go{position:static; width:34px; height:34px; background:var(--sand); color:var(--ink); transition:background-color .2s ease, transform .2s ease}
#view-dining #dn-menus .mcard:hover .mc-go{background:var(--seafoam); transform:translateX(3px)}
#view-dining #dn-menus .mcard:hover .t{text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:2px; text-underline-offset:.18em}
#view-dining .dd-order{display:grid; gap:20px; padding:26px 22px; border-radius:22px; background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.14)}
#view-dining .dd-order .dd-eye{color:var(--seafoam)}
#view-dining .dd-order h3{margin:8px 0 0; font-family:var(--display); font-weight:360; font-size:28px; line-height:1.15; color:#fff}
#view-dining .dd-order ol{list-style:none; margin:0; padding:0; display:grid; gap:16px; counter-reset:dd}
#view-dining .dd-order li{counter-increment:dd; display:grid; grid-template-columns:34px 1fr; gap:14px; align-items:start; font-size:15.5px; line-height:1.5; color:rgba(255,255,255,.9)}
#view-dining .dd-order li::before{content:counter(dd); width:34px; height:34px; border-radius:50%; background:var(--seafoam); color:var(--ocean-deep); font:600 15px/34px var(--body); text-align:center}
#view-dining .dd-order li b{color:#fff}
#view-dining .dd-order .fd-order{margin:0; color:rgba(255,255,255,.84)}
#view-dining .dd-order .fd-order a{display:inline-flex; align-items:center; gap:8px; min-height:44px; color:var(--seafoam); border-bottom:0; text-decoration:underline; text-decoration-color:rgba(125,211,188,.5); text-underline-offset:4px}
@media (min-width:560px){
  #view-dining .dd-in{padding:30px 30px 14px}
  #view-dining #dn-menus .mcard{grid-template-columns:64px minmax(0,1fr) 34px; gap:16px}
  #view-dining #dn-menus .mcard img{width:64px; height:64px}
}
@media (min-width:640px){
  #view-dining #dn-menus .mcard .mc-x{display:flex; flex-direction:row; align-items:baseline; gap:12px}
  #view-dining #dn-menus .mcard .mc-x .t{order:1; font-size:25px}
  #view-dining #dn-menus .mcard .mc-x::after{content:""; order:2; flex:1 1 24px; min-width:24px; border-bottom:1.6px dotted #9FB0AE; transform:translateY(-5px)}
  #view-dining #dn-menus .mcard .mc-x .m{order:3; font-size:15.5px; text-align:right}
}
@media (min-width:760px){
  #view-dining .dd-stage{gap:18px}
  #view-dining .dd-tall{height:320px}
  #view-dining .dd-in{padding:36px 38px 18px}
  #view-dining .dd-order{grid-template-columns:230px 1fr; gap:36px; padding:38px 44px; align-items:start}
  #view-dining .dd-order .fd-order{grid-column:2}
}
@media (min-width:1280px){
  #view-dining #dn-menus .wrap{max-width:1240px}
  #view-dining #dn-menus .block{padding-block:84px 88px; gap:44px}
  #view-dining .dd-stage{grid-template-columns:minmax(0,240px) minmax(0,1fr) minmax(0,240px); gap:32px}
  #view-dining .dd-tall{height:440px; border-radius:24px}
  #view-dining .dd-tall.t-l{margin-bottom:50px}
  #view-dining .dd-tall.t-r{margin-top:50px; order:3}
  #view-dining .dd-card{grid-column:auto; order:2; padding:14px}
  #view-dining .dd-order ol{grid-template-columns:repeat(3,1fr); gap:32px}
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

PZ_SECS = [('dn-reviews', 'shell', ['reviews']), ('dn-good', 'sandw', ['good']), ('dn-faq', 'shell', ['faq']),
           ('dn-join', 'ocean', []), ('dn-more', 'sand', ['more']), ('dn-contacts', 'shell', ['contacts', 'ask'])]
PZ_OWN = r"""
/* ---- polish pass, this page only */
#view-dining .pz-h2 em{font-style:italic; font-weight:300; text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:2px; text-underline-offset:.16em}
#view-dining #dn-menus .wrap{padding-inline:18px}
@media (min-width:600px){ #view-dining #dn-menus .wrap{padding-inline:28px} }
@media (min-width:1024px){ #view-dining #dn-menus .wrap{padding-inline:40px} }
@media (min-width:1180px){ #view-dining .wrap.sec-body.dp-top{max-width:1240px; padding-inline:40px} }
/* the seal does not sit on the Drinks button on a phone */
@media (max-width:899px){ #view-dining .dd-L .dd-b{padding-bottom:88px} }
/* the ruler on Shell, From our kitchen on Sand with the waves */
#view-dining #dn-day .block{padding-block:54px 56px}
#view-dining #dn-gallery{background:var(--sand) url(/img/d-dining-waves-sand.webp) center/cover no-repeat}
#view-dining #dn-gallery .block{padding-block:48px 56px}
@media (min-width:900px){ #view-dining #dn-day .block{padding-block:84px 78px} #view-dining #dn-gallery .block{padding-block:72px 88px} }
/* good to know: the link to the hours */
@media (min-width:720px){ #view-dining #dn-good .pz-head{grid-template-columns:minmax(0,1fr) auto; align-items:end} #view-dining #dn-good .pz-eb{grid-column:1 / -1} }
/* join us for dinner: the closing invitation, on the Ocean waves */
#view-dining #dn-join .fd-join{gap:22px}
#view-dining #dn-join .fd-join .pz-eb{margin:0 0 12px; font-size:12px; line-height:1.4; color:var(--seafoam)}
#view-dining #dn-join .fd-join h2{font-weight:360; font-size:clamp(30px,7.4vw,42px); line-height:1.1; letter-spacing:-.012em; color:#fff}
#view-dining #dn-join .fd-join h2 + p{margin-top:12px; font-size:17px; color:rgba(255,255,255,.86)}
#view-dining #dn-join .fd-join-b{gap:10px}
#view-dining #dn-join .fd-join-b .btn{min-height:54px}
#view-dining #dn-join .fd-join-b .btn-main{color:var(--ocean-deep)}
#view-dining #dn-join .fd-join-b .btn-line{background:transparent; color:#fff; border-color:rgba(255,255,255,.55); cursor:pointer; font:inherit; font-weight:600}
#view-dining #dn-join .fd-join-b .btn-line:hover{background:rgba(255,255,255,.1)}
#view-dining #dn-join .fd-join-b .btn:focus-visible{outline:2px solid #fff; outline-offset:3px}
#view-dining #dn-join .fd-join-b .fd-join-n{margin-top:6px; font-size:12px; color:rgba(255,255,255,.8)}
@media (min-width:900px){ #view-dining #dn-join .fd-join{gap:48px} #view-dining #dn-join .fd-join-b .btn{padding-inline:32px} }
"""
CSS += pz_css('#view-dining', PZ_SECS, '/img/d-dining-waves-sand.webp', '/img/d-dining-waves-ocean.webp', 'var(--ocean-deep)', '360') + PZ_OWN + '</style>'

JS = ('<script id="design_dining-js">(function(){var s=document.getElementById("dn-day");if(!s)return;'
      'var now=s.querySelector(".dd-now"),rows=s.querySelectorAll(".dd-rows li");'
      'function upd(){var d=new Date(Date.now()-5*3600e3),m=d.getUTCHours()*60+d.getUTCMinutes();'   # Jamaica time, UTC-5 all year
      'for(var i=0;i<rows.length;i++){var a=+rows[i].getAttribute("data-a"),b=+rows[i].getAttribute("data-b");rows[i].classList.toggle("is-now",m>=a&&m<b)}'
      'if(now){if(m>=450&&m<1320){now.style.left=((m-450)/870*100).toFixed(2)+"%";now.hidden=false}else now.hidden=true}}'
      'upd();setInterval(upd,60000)})();</script>')

# ---------------------------------------------------------------- the blocks
def btn(href, ev, text):
    return f'<a class="btn btn-line" href="{href}" data-umami-event="{ev}">{text} {ARROW}</a>'

WHERE = (
    '<div class="dd-duo"><h2 class="label dd-sr" id="dn-where-h">Where to eat</h2>'
    # ---- the day: Blushy's
    '<article class="dd-half dd-L"><div class="dd-ph"><img src="/img/d-dining-blushys.webp" alt="A table under the roof at Blushy’s Bar &amp; Grill, with the pool and the sea behind it" width="1440" height="960" decoding="async"></div>'
    '<div class="dd-b"><span class="dd-eye">By day · on the sand</span><p class="dd-nick" aria-hidden="true">“Blushy”</p>'
    '<h3>Blushy’s Bar &amp; Grill</h3>'
    '<p class="dd-story">Named after Dane “Blushy” Foote, who opened the hotel in 1985 with his wife, Audrey.</p>'
    '<p class="dd-desc">The casual one, on the sand, with the sea in front of you. Order from your lounger and food comes to you, poolside or by the water. '
    'No booking needed. Happy hour every day from 4 to 6 PM, with 2-for-1 on selected drinks.</p>'
    '<dl class="dd-hours"><div><dt>Breakfast</dt><dd>7:30 – 11 AM</dd></div><div><dt>Lunch</dt><dd>11 AM – 6 PM</dd></div><div><dt>Happy hour</dt><dd>4 – 6 PM</dd></div></dl>'
    '<div class="dd-links">' + btn('/dining/breakfast/', 'dining-v-breakfast', 'Breakfast menu') + btn('/dining/lunch/', 'dining-v-lunch', 'Lunch menu')
    + btn('/dining/drinks/', 'dining-v-drinks', 'Drinks menu') + '</div></div></article>'
    # ---- the evening: Gatsby's
    '<article class="dd-half dd-R"><div class="dd-seal"><span>One family</span><b>1985</b><span>two tables</span></div>'
    '<div class="dd-ph"><img src="/img/d-dining-gatsbys.webp" alt="Tables set outside for dinner at Gatsby’s Restaurant, under string lights at dusk" width="1440" height="960" loading="lazy" decoding="async"></div>'
    '<div class="dd-b"><span class="dd-eye">By night · indoors, with a few tables outside</span><p class="dd-nick" aria-hidden="true">“Gatsby”</p>'
    '<h3>Gatsby’s Restaurant</h3>'
    '<p class="dd-story">Named after his daughter, Ingrid “Gatsby” Foote, who ran the hotel with her mother for many years.</p>'
    '<p class="dd-desc">Our dinner restaurant: indoors and air-conditioned, with a few tables outside. Jamaican and Caribbean cooking with a few international dishes. Dress is resort casual.</p>'
    '<dl class="dd-hours"><div><dt>Dinner</dt><dd>6 – 10 PM</dd></div><div><dt>Last seating</dt><dd>9 PM</dd></div></dl>'
    '<div class="dd-links">' + btn('/dining/dinner/', 'dining-v-dinner', 'Dinner menu') + '</div>'
    '<div class="book2"><p class="b2-k">Up to 5 guests</p>'
    f'<a class="btn btn-main" href="{TB}" target="_blank" rel="noopener" data-umami-event="dinner-reserve">Reserve a table</a>'
    '<p class="b2-k">6 guests or more · US$100 non-refundable deposit</p>'
    '<button type="button" class="btn btn-line" data-grp-open data-umami-event="dinner-group">Request a group table</button></div>'
    '</div></article></div>')

def row(cls, a, b, name, hours, where):
    return f'<li class="{cls}" data-a="{a}" data-b="{b}"><b>{name}</b><span class="h">{hours}</span><span class="w">{where}</span></li>'

DAY = (
    '<!--dd:day--><section class="band" id="dn-day" aria-labelledby="dn-day-h"><div class="wrap block dp-w">'
    '<div class="dd-head"><div><span class="dd-eye">Opening hours</span><h2 id="dn-day-h">One day, <em class="dd-u">three tables</em></h2></div>'
    '<div class="open-now" id="dn-open" aria-live="polite"><span class="on-dot"></span><span class="on-t">Open daily, 7:30 AM – 10 PM</span></div></div>'
    '<div class="dd-bar" aria-hidden="true">'
    '<div class="dd-seg s-b">Breakfast</div><div class="dd-seg s-l">Lunch</div><div class="dd-seg s-d">Dinner at Gatsby’s</div>'
    '<div class="dd-hh">Happy hour</div><div class="dd-ls">Last seating 9 PM</div>'
    '<div class="dd-tick t-first" style="left:0"><b>7:30 AM</b></div><div class="dd-tick" style="left:24.14%"><b>11 AM</b></div>'
    '<div class="dd-tick" style="left:58.62%">4 PM<br>2-for-1 on selected drinks</div><div class="dd-tick" style="left:72.41%"><b>6 PM</b></div>'
    '<div class="dd-tick t-last" style="left:100%"><b>10 PM</b></div><div class="dd-now" hidden></div></div>'
    '<ol class="dd-rows">'
    + row('r-b', 450, 660, 'Breakfast', '7:30 – 11 AM', 'Blushy’s Bar &amp; Grill, on the sand')
    + row('r-l', 660, 1080, 'Lunch', '11 AM – 6 PM', 'Blushy’s Bar &amp; Grill, served to your lounger')
    + row('r-h', 960, 1080, 'Happy hour', '4 – 6 PM', '2-for-1 on selected drinks, every day')
    + row('r-d', 1080, 1320, 'Dinner', '6 – 10 PM', 'Gatsby’s Restaurant, last seating at 9 PM')
    + '</ol></div>' + JS + '</section><!--/dd:day-->')

ORDER = (
    '<div class="dd-order"><div><span class="dd-eye">At the table</span><h3>Build your order</h3></div>'
    '<ol><li><div>Open a menu and tap <b>+</b> next to what you’d like; tap <b>−</b> to take it out.</div></li>'
    '<li><div>You see your order and the total, with tax and service.</div></li>'
    '<li><div>Show it to your server. Nothing is sent to the kitchen until you order.</div></li></ol>'
    f'<p class="fd-order"><a href="#dn-faq" data-jump="dn-faq" data-ev="dining-order-how">How “My order” works {ARROW}</a></p></div>')

HERO_PHOTO = ('<figure class="dd-tall t-r"><img src="/img/dining-hero.webp" alt="A table of Jamaican dishes and drinks at FootePrints" loading="lazy" decoding="async"></figure>')
LOUNGER_PHOTO = ('<figure class="dd-tall t-l"><img src="/img/d-dining-lunch-loungers.webp" alt="Lunch on a table beside the sun loungers" width="700" height="1090" loading="lazy" decoding="async"></figure>')


def section(html, sid):
    """(start, end) of <section ... id="sid"> ... </section>; the sections of this page are not nested."""
    m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>' % re.escape(sid), html)
    if not m:
        return None
    return m.start(), html.index('</section>', m.end()) + len('</section>'), m.end()


def page(html):
    # ---- styles, the italic of the headline font, the small script (taken out and put back, so the order is always the same)
    html = re.sub(r'<style id="design_dining-css">.*?</style>', '', html, flags=re.S)
    html = re.sub(r'<link id="design_dining-font"[^>]*>', '', html)
    if '</head>' not in html:
        log.append('  !! NOT FOUND: </head>'); return html
    html = html.replace('</head>', FONT + CSS + '</head>', 1)

    # ---- B1: centred title. The hero photo leaves the first screen (it goes to the menu card below); the intro line moves under the title
    h = re.search(r'<header class="sec-hero">.*?</header>', html, flags=re.S)
    if not h:
        log.append('  !! NOT FOUND: B1 header.sec-hero')
    else:
        head = h.group(0)
        new, n = re.subn(r'<picture>.*?</picture>', '', head, count=1, flags=re.S)
        log.append('  B1 hero photo out of the first screen: ' + ('1' if n else 'already done'))
        lede = re.search(r'<p class="lede">.*?</p>', html, flags=re.S)
        if not lede:
            log.append('  !! NOT FOUND: B1 intro line (p.lede)')
        elif h.start() < lede.start() < h.end():
            log.append('  B1 intro line under the title: already done')
        else:
            html = html[:lede.start()] + html[lede.end():]            # lede is after the header: the header position does not change
            new, k = re.subn(r'</h1>', lambda m: '</h1>' + lede.group(0), new, count=1)
            log.append('  B1 intro line under the title: 1' if k else '  !! NOT FOUND: B1 </h1>')
        html = html[:h.start()] + new + html[h.end():]
        if 'class="hero-cta"' not in new:
            log.append('  !! NOT FOUND: B1 hero buttons (.hero-cta) - run audit_fixes.py first')

    # ---- the live open-now line moves into the day ruler (the ruler is rebuilt below with the line in it)
    html = re.sub(r'<!--dd:day-->.*?<!--/dd:day-->', '', html, flags=re.S)
    html, n = re.subn(r'<div class="open-now" id="dn-open"[^>]*>.*?</div>', '', html, flags=re.S)
    log.append(f'  open-now line taken from the top: {n}' if n else '  open-now line: already in the ruler')

    # ---- B2 + B3: the two sides take the place of the "Where to eat" cards (same section, same id, all the buttons)
    w = section(html, 'dn-where')
    if not w:
        log.append('  !! NOT FOUND: B2+B3 section#dn-where'); return html
    for need in ('data-umami-event="dining-v-breakfast"', 'data-umami-event="dining-v-lunch"', 'data-umami-event="dining-v-drinks"',
                 'data-umami-event="dining-v-dinner"', 'data-umami-event="dinner-reserve"', 'data-grp-open'):
        if need not in html[w[0]:w[1]]:
            log.append(f'  !! NOT FOUND: B2+B3 {need} in the old cards')
    old = html[w[2]:w[1] - len('</section>')]
    html = html[:w[2]] + WHERE + html[w[1] - len('</section>'):]
    log.append('  B2+B3 two sides: ' + ('already done' if old == WHERE else '1'))

    # ---- the order after the two sides: A3 day ruler -> A4 From our kitchen -> C2/C4 the menus
    w = section(html, 'dn-where'); r = section(html, 'dn-reviews')
    if not r or r[0] < w[1]:
        log.append('  !! NOT FOUND: section#dn-reviews after #dn-where'); return html
    mid = html[w[1]:r[0]]
    g = section(mid, 'dn-gallery')
    gal = mid[g[0]:g[1]] if g else ''
    if g: mid = mid[:g[0]] + mid[g[1]:]
    else: log.append('  !! NOT FOUND: A4 section#dn-gallery')
    m = section(mid, 'dn-menus')
    men = mid[m[0]:m[1]] if m else ''
    if m: mid = mid[:m[0]] + mid[m[1]:]
    else: log.append('  !! NOT FOUND: C2 section#dn-menus')
    if mid.strip():
        log.append(f'  !! something else sits between #dn-where and #dn-reviews ({len(mid)} characters): kept after the menus')

    # ---- C2: the five menu links become the lines of a menu card; C4: Build your order in three steps
    if men:
        cards = re.search(r'<div class="mcards">.*?</a></div>', men, flags=re.S)
        if not cards:
            log.append('  !! NOT FOUND: C2 the menu links (.mcards)')
        else:
            mc = cards.group(0)
            for k in ('breakfast', 'lunch', 'dinner', 'drinks', 'kids'):
                if f'href="/dining/{k}/"' not in mc:
                    log.append(f'  !! NOT FOUND: C2 link to /dining/{k}/')
            # small photos of the lines: a breakfast plate and a dinner plate (Lunch, Drinks and Kids keep theirs)
            mc = re.sub(r'(data-umami-event="open-menu-breakfast"><img src=")[^"]*', r'\1/img/d-dining-m-breakfast.webp', mc)
            mc = re.sub(r'(data-umami-event="open-menu-dinner"><img src=")[^"]*', r'\1/img/d-dining-m-dinner.webp', mc)
            new = ('<section class="band" id="dn-menus" aria-labelledby="dn-menus-h"><div class="wrap block dp-w">'
                   '<div class="dd-stage">' + LOUNGER_PHOTO + HERO_PHOTO +
                   '<div class="dd-card"><div class="dd-in"><span class="dd-eye">Blushy’s · Gatsby’s</span><h2 id="dn-menus-h">The menus</h2>' + mc + '</div></div></div>'
                   + ORDER + '</div></section>')
            log.append('  C2 menu card + C4 Build your order: ' + ('already done' if new == men else '1'))
            men = new
    html = html[:w[1]] + DAY + gal + men + mid + html[r[0]:]
    log.append('  A3 day ruler, then A4 From our kitchen, then the menus: in place')
    return polish(html)


def polish(html):
    """Polish pass: headings, no repeated hours, the on-page links in the order of the page."""
    em = lambda a, b: f'{a} <em>{b}</em>'
    html = pz_nav(html, [('dn-where', 'Where to eat', 'onpage-dining-where'), ('dn-day', 'Hours', 'onpage-dining-hours'),
                         ('dn-gallery', 'Gallery', 'onpage-dining-gallery'), ('dn-menus', 'Menus', 'onpage-dining-menus'),
                         ('dn-reviews', 'Reviews', 'onpage-dining-reviews'), ('dn-faq', 'FAQ', 'onpage-dining-faq'),
                         ('dn-contacts', 'Contacts', 'onpage-dining-contacts')])
    html = pz_head(html, 'dn-reviews-h', 'Google · Tripadvisor', em('What guests', 'say'))
    html = pz_head(html, 'dn-good-h', 'Practical details', em('Good to', 'know'),
                   extra=f'<a class="pz-link" href="#dn-day" data-jump="dn-day" data-ev="dining-good-hours">Opening hours {ARROW}</a>')
    html = pz_head(html, 'dn-faq-h', 'Questions and answers', em('Dining', 'questions'))
    html = pz_head(html, 'dn-more-h', 'While you’re here', em('Make', 'more of it'))
    html = pz_head(html, 'dn-contacts-h', 'Get in touch', em('Contacts', 'and map'))
    # the hours are in the two sides and in the day ruler: the "Opening hours" card of Good to know goes (every line of it is there)
    g = section(html, 'dn-good')
    if not g:
        log.append('  !! NOT FOUND: polish section#dn-good')
    else:
        good = html[g[0]:g[1]]
        new, n = re.subn(r'<div class="gk"><h3>Opening hours</h3>.*?</div>(?=<div class="gk"><h3>At the table</h3>)', '', good, count=1, flags=re.S)
        if n:
            for fact in ('7:30 – 11 AM', '11 AM – 6 PM', '6 – 10 PM', 'ast seating at 9 PM'):
                if fact not in html[:g[0]]:
                    log.append(f'  !! polish: "{fact}" is not above Good to know - the Opening hours card is kept'); new = good; break
        html = html[:g[0]] + new + html[g[1]:]
        log.append('    polish: Good to know without the repeated Opening hours card: ' + ('1' if n and new != good else 'already done' if '<h3>Opening hours</h3>' not in new else 'kept'))
    # join us for dinner: eyebrow + the accent in the title
    j = section(html, 'dn-join')
    if not j:
        log.append('  !! NOT FOUND: polish section#dn-join')
    else:
        join = html[j[0]:j[1]]
        join = re.sub(r'<p class="pz-eb">.*?</p>', '', join, flags=re.S)
        join, n = re.subn(r'<h2 id="dn-join-h">.*?</h2>', '<p class="pz-eb">Gatsby’s Restaurant</p><h2 id="dn-join-h">Join us <em class="dd-u">for dinner</em></h2>', join, count=1, flags=re.S)
        html = html[:j[0]] + join + html[j[1]:]
        log.append('    polish: Join us for dinner' if n else '  !! NOT FOUND: polish h2#dn-join-h')
    return html


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('dining (design_dining)')
    for f in ('d-dining-blushys.webp', 'd-dining-gatsbys.webp', 'd-dining-lunch-loungers.webp', 'd-dining-m-breakfast.webp',
              'd-dining-m-dinner.webp', 'd-dining-waves-sand.webp', 'd-dining-waves-ocean.webp', 'dining-hero.webp'):
        if not (ROOT / 'img' / f).exists():
            log.append(f'  !! NOT FOUND: img/{f}')
    new = page(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8'); log.append('  written')
    else:
        log.append('  no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
