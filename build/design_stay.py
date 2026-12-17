#!/usr/bin/env python3
"""Stay page: the design chosen by Karina and Ramoy (16-17 Dec 2026), item 2 of the choice file.

  B1  first screen: light magazine collage (a room and the sea, daylight), the existing hero text and two actions
  A2  title + filter chips (All rooms / Garden view / Pool & sea view / Balcony facing the sea) that filter the cards
  A3  the five room cards as an equal grid, "Compare rooms" as the sixth cell (everything in the cards is kept)
  C5  "With every room", as a dark panel under the light grid

Polish pass (17 Dec 2026): the rest of the page in the same visual language, backgrounds alternate, repeats merged.
  Order: first screen (Sand waves) -> rooms (Shell) -> Why book with us + the local rate (Sand) -> All-Inclusive Plan
  (Ocean waves) -> What guests say (Sand waves) -> Good to know (Ocean) -> Getting here (Shell) -> Room questions (Sand)
  -> Make more of it (Ocean) -> Contacts (Shell).
  - the local-rate card moves from the rooms into "Why book with us" (the price, then how to book);
  - Room questions move below Good to know and Getting here (proof -> practical details -> questions);
  - Good to know: the cards "Breakfast & meals" and "Getting here" repeat the All-Inclusive Plan block, "With every
    room" and the Getting here section; they are kept in <template id="ds-merged"> (not shown, not read) so that the
    earlier scripts still find their texts; "Add it when you book online or in your room request" joins Getting here;
  - the small print under the rooms no longer repeats the price note above the cards and the taxes of Good to know.

Only public/stay/index.html is changed. Runs after audit_fixes.py, fix_home_stay.py and fix_sitewide.py and survives
their re-runs: the hero keeps <header class="sec-hero"> ... <div class="hero-cta">, the blocks of fix_home_stay.py keep
their markers, and the CSS sits at the top of <body>, after every <style> those scripts put in <head>.
Safe to run twice: the result is byte-identical.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'public'
PAGE = PUB / 'stay' / 'index.html'
log = []

IMGS = ['d-stay-waves-sand.webp', 'd-stay-waves-ocean.webp', 'd-stay-balcony.webp', 'room-of2.webp']

CSS = '''<style id="design_stay-css">
/* design_stay.py (17 Dec 2026): the chosen design of the Stay page. B1 first screen, A2 title + filters, A3 grid, C5 line */
/* ---- B1: the first screen, a light collage */
#view-stay > .sec-hero{display:block; min-height:0; background:#EFEBE3 url(/img/d-stay-waves-sand.webp) center/cover no-repeat; color:#16343A; overflow:hidden}
#view-stay > .sec-hero .cap{position:relative; inset:auto; background:none}
#view-stay > .sec-hero .cap .wrap{display:grid; grid-template-columns:minmax(0,1fr); gap:0; padding-block:34px 40px}
#view-stay > .sec-hero .eyebrow{order:1; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:#0C4A3F}
#view-stay > .sec-hero h1{order:2; margin:14px 0 0; font-family:var(--display); font-weight:400; font-size:clamp(33px,8.6vw,52px); line-height:1.08; letter-spacing:-.012em; color:#16343A; text-wrap:balance}
#view-stay > .sec-hero h1 .h1b{display:block; font-style:italic; font-weight:300; text-decoration:underline; text-decoration-color:#7DD3BC; text-decoration-thickness:2px; text-underline-offset:.16em}
#view-stay > .sec-hero .st-hero-x{display:contents}
#view-stay > .sec-hero .st-hero-x .lede{order:3; margin:18px 0 0; max-width:52ch; font-size:16.5px; line-height:1.6; color:#4A5F63}
#view-stay > .sec-hero .hero-cta{order:4; margin-top:24px; gap:10px}
#view-stay > .sec-hero .hero-cta .btn{min-height:50px; padding:0 26px; border-radius:999px}
#view-stay > .sec-hero .hero-cta .hc-2{min-height:50px; padding:0 24px; border-radius:999px; border:1.4px solid #16343A; background:transparent; color:#16343A}
#view-stay > .sec-hero .hero-cta .hc-2:hover{background:rgba(22,52,58,.06)}
#view-stay > .sec-hero .hero-cta :focus-visible, #rooms .ds-chip:focus-visible{outline:2px solid #0C4A3F; outline-offset:3px}
#view-stay > .sec-hero .ds-col{order:5; position:relative; margin-top:34px; height:clamp(300px,80vw,520px)}
#view-stay > .sec-hero .ds-col .ds-a, #view-stay > .sec-hero .ds-col .ds-b{position:absolute; overflow:hidden; background:#DDD8CE}
#view-stay > .sec-hero .ds-col .ds-a{right:0; top:0; width:86%; height:66%; border-radius:22px; box-shadow:0 24px 60px rgba(10,44,50,.14)}
#view-stay > .sec-hero .ds-col .ds-b{left:0; bottom:0; width:47%; height:58%; border-radius:20px; border:5px solid #FDFCFA; box-shadow:0 18px 44px rgba(10,44,50,.16)}
#view-stay > .sec-hero .ds-col img{display:block; width:100%; height:100%; max-height:none; aspect-ratio:auto; object-fit:cover}
#view-stay > .sec-hero .ds-col .ds-a img{object-position:55% 50%}
#view-stay > .sec-hero .ds-col .ds-b img{object-position:40% 50%}
#view-stay > .sec-hero .st-hero-x .spa-facts.facts3{order:6; display:block; max-width:none; margin-top:20px; background:none; border:0; border-radius:0}
#view-stay > .sec-hero .st-hero-x .spa-facts.facts3 div, #view-stay > .sec-hero .st-hero-x .spa-facts.facts3 div + div{display:flex; justify-content:space-between; align-items:baseline; gap:14px; padding:12px 0; border:0; border-bottom:1px solid #D6D1C7}
#view-stay > .sec-hero .st-hero-x .spa-facts b, #view-stay > .sec-hero .st-hero-x .spa-facts b span{font-family:var(--display); font-weight:400; font-size:22px; line-height:1.2; color:#16343A; white-space:nowrap}
#view-stay > .sec-hero .st-hero-x .spa-facts > div > span{font-size:14px; color:#4A5F63; text-align:right}
@media (min-width:600px){
  #view-stay > .sec-hero .ds-col{height:500px; max-width:640px}
  #view-stay > .sec-hero .st-hero-x .spa-facts.facts3{max-width:640px}
}
@media (min-width:900px){
  #view-stay > .sec-hero .cap .wrap{max-width:1200px; grid-template-columns:minmax(0,1fr) minmax(0,1.14fr); grid-template-rows:1fr auto auto auto auto 1.2fr; column-gap:56px; padding-block:56px 64px}
  #view-stay > .sec-hero .eyebrow, #view-stay > .sec-hero h1, #view-stay > .sec-hero .st-hero-x .lede, #view-stay > .sec-hero .hero-cta{grid-column:1; order:0}
  #view-stay > .sec-hero .eyebrow{grid-row:2}
  #view-stay > .sec-hero h1{grid-row:3; font-size:clamp(40px,4.1vw,54px)}
  #view-stay > .sec-hero .st-hero-x .lede{grid-row:4; font-size:17.5px}
  #view-stay > .sec-hero .hero-cta{grid-row:5; margin-top:30px}
  #view-stay > .sec-hero .ds-col{order:0; grid-column:2; grid-row:1 / -1; margin:0; height:560px; max-width:none}
  #view-stay > .sec-hero .ds-col .ds-a{width:80%; height:64%; border-radius:24px}
  #view-stay > .sec-hero .ds-col .ds-b{width:43%; height:59%; border-width:6px; border-radius:22px}
  #view-stay > .sec-hero .st-hero-x .spa-facts.facts3{order:0; grid-column:2; grid-row:1 / -1; align-self:end; justify-self:end; width:49%; max-width:none; margin:0; position:relative}
}
@media (min-width:900px) and (max-width:1099px){
  #view-stay > .sec-hero .cap .wrap{column-gap:36px}
  #view-stay > .sec-hero .ds-col .ds-b{width:40%; height:56%}
  #view-stay > .sec-hero .st-hero-x .spa-facts.facts3{width:56%}
  #view-stay > .sec-hero .st-hero-x .spa-facts b, #view-stay > .sec-hero .st-hero-x .spa-facts b span{font-size:19px}
  #view-stay > .sec-hero .st-hero-x .spa-facts > div > span{font-size:13px}
}
/* ---- A2: title and filters */
#view-stay #rooms{background:#FDFCFA; color:#16343A; margin-top:0}
#view-stay #rooms > .wrap{max-width:1200px; padding-block:56px 48px; gap:0}
#view-stay #rooms .ds-h2{margin:0; font:inherit; display:block}
#view-stay #rooms .ds-h2 .ds-eb{display:block; font:600 12px/1.4 var(--body); letter-spacing:.24em; text-transform:uppercase; color:#0C4A3F}
#view-stay #rooms .ds-h2 .ds-t{display:block; margin-top:14px; font-family:var(--display); font-weight:400; font-size:clamp(30px,7.4vw,42px); line-height:1.1; letter-spacing:-.012em; color:#16343A; text-wrap:balance}
#view-stay #rooms .ds-h2 em{font-style:italic; font-weight:300; text-decoration:underline; text-decoration-color:#7DD3BC; text-decoration-thickness:2px; text-underline-offset:.18em}
#view-stay #rooms .fx-rooms-note{margin:14px 0 0; font-size:15.5px; line-height:1.55; color:#4A5F63}
#view-stay #rooms .live-now{margin:16px 0 0; min-height:44px}
#view-stay #rooms .ds-filt{display:flex; flex-wrap:wrap; gap:10px; margin:24px 0 26px}
#view-stay #rooms .ds-chip{min-height:44px; padding:0 18px; border:1.3px solid #C4CCC9; border-radius:999px; background:transparent; font:500 15px/1 var(--body); color:#16343A; cursor:pointer; white-space:nowrap}
#view-stay #rooms .ds-chip:hover{border-color:#0F3D44}
#view-stay #rooms .ds-chip[aria-pressed="true"]{background:#0F3D44; border-color:#0F3D44; color:#fff}
#view-stay #rooms .ds-count{position:absolute; width:1px; height:1px; margin:-1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap}
@media (min-width:900px){
  #view-stay #rooms > .wrap{grid-template-columns:minmax(0,1fr) 380px; column-gap:40px; padding-block:84px 64px}
  #view-stay #rooms > .wrap > *{grid-column:1 / -1}
  #view-stay #rooms > .wrap > .ds-h2{grid-column:1}
  #view-stay #rooms > .wrap > .fx-rooms-note{grid-column:2; align-self:end; margin:0; font-size:16px}
}
/* ---- A3: the room cards, an equal grid (this beats the row layout of audit-css on purpose) */
#view-stay #rooms .rooms{display:grid!important; grid-template-columns:minmax(0,1fr)!important; gap:22px!important}
@media (min-width:720px){ #view-stay #rooms .rooms{grid-template-columns:repeat(2,minmax(0,1fr))!important} }
@media (min-width:1100px){ #view-stay #rooms .rooms{grid-template-columns:repeat(3,minmax(0,1fr))!important; gap:26px!important} }
#view-stay #rooms .rooms > .rcard, #view-stay #rooms .rooms > .rcard:nth-child(even){display:flex!important; flex-direction:column; grid-template-columns:none!important; height:auto!important; min-width:0; background:#fff; border:1px solid #E7E2D9; border-radius:24px; box-shadow:none; overflow:hidden; scroll-margin-top:120px}
#view-stay #rooms .rooms > .rcard[hidden]{display:none!important}
#view-stay #rooms .rooms > .rcard .rc-pic, #view-stay #rooms .rooms > .rcard:nth-child(even) .rc-pic{order:0!important; flex:none; width:100%; height:auto!important; min-height:0!important; aspect-ratio:3/2; overflow:hidden}
#view-stay #rooms .rooms > .rcard .rc-pic img{position:static!important; display:block; width:100%; height:100%!important; aspect-ratio:auto!important; object-fit:cover; transition:transform .5s ease}
#view-stay #rooms .rooms > .rcard .rc-pic:hover img{transform:scale(1.03)}
#view-stay #rooms .rooms > .rcard .rc-pic:focus-visible{outline:3px solid #0C4A3F; outline-offset:-3px}
#view-stay #rooms .rooms > .rcard .room-body{display:flex!important; flex-direction:column; flex:1; align-self:stretch; gap:12px; padding:22px 24px 22px!important}
#view-stay #rooms .rooms > .rcard .rc-top{flex-wrap:wrap; gap:4px 10px}
#view-stay #rooms .rooms > .rcard h3{white-space:nowrap; font-size:25px; line-height:1.15; color:#16343A}
#view-stay #rooms .rooms > .rcard .rc-count{font-weight:500; background:none; padding:0; color:#4A5F63; font-size:14px}
#view-stay #rooms .rooms > .rcard .direct-line{display:block; margin:0; padding:10px 14px; border-radius:14px; background:#E3F4EE; font-size:13px; line-height:1.45}
#view-stay #rooms .rooms > .rcard .direct-line b{display:block; margin:0; font-size:13.5px; letter-spacing:0; color:#0C4A3F}
#view-stay #rooms .rooms > .rcard .direct-line span{display:block; font-size:13px; color:#4A5F63}
#view-stay #rooms .rooms > .rcard .room-text{margin:0; font-size:15.5px; line-height:1.5; color:#4A5F63}
#view-stay #rooms .rooms > .rcard .rc-facts{gap:6px}
#view-stay #rooms .rooms > .rcard .rc-facts li span{white-space:normal}
#view-stay #rooms .rooms > .rcard .rc-more{align-self:flex-start; min-height:44px; margin-block:-6px}
#view-stay #rooms .rooms > .rcard .rc-row{margin-top:auto; padding-top:16px; border-top:1px solid #E7E2D9; align-items:baseline}
#view-stay #rooms .rooms > .rcard .fx-tax{flex:1 1 100%; text-align:left; font-size:12.5px; color:#4A5F63}
#view-stay #rooms .rooms > .rcard .btns .btn{border-radius:999px; min-height:50px}
#view-stay #rooms .rooms > .rcard .rc-alt{margin:-4px auto -8px; min-height:44px}
#view-stay #rooms .rooms > .rcard .rc-note{margin:-2px 0 0}
@media (min-width:720px){ #view-stay #rooms .rooms > .rcard .rc-note{min-height:40px} }
/* the sixth cell: Compare rooms */
#view-stay #rooms .rooms > .cmp-cta.fx-top{display:flex; flex-direction:column; justify-content:flex-end; align-items:flex-start; gap:22px; margin:0; padding:34px 32px; min-height:260px; border:0; border-radius:24px; background:#0A2C32 url(/img/d-stay-waves-ocean.webp) center/cover no-repeat; color:#fff}
#view-stay #rooms .rooms > .cmp-cta.fx-top b{display:block; font-family:var(--display); font-weight:400; font-size:30px; line-height:1.12; color:#fff}
#view-stay #rooms .rooms > .cmp-cta.fx-top span{display:block; margin-top:12px; font-size:16px; line-height:1.5; color:rgba(255,255,255,.88)}
#view-stay #rooms .rooms > .cmp-cta.fx-top .btn{width:auto; min-height:50px; padding:0 28px; border-radius:999px}
@media (max-width:719px){
  #view-stay #rooms .rooms > .cmp-cta.fx-top{order:-1; min-height:0; padding:22px 20px; gap:16px; border-radius:20px}
  #view-stay #rooms .rooms > .cmp-cta.fx-top b{font-size:23px}
  #view-stay #rooms .rooms > .cmp-cta.fx-top span{margin-top:6px; font-size:14.5px}
  #view-stay #rooms .rooms > .rcard, #view-stay #rooms .rooms > .rcard:nth-child(even){border-radius:20px}
  #view-stay #rooms .rooms > .rcard .room-body{padding:20px 18px 20px!important}
}
/* ---- C5: With every room, a dark panel under the light grid */
#view-stay #rooms .every{margin:30px 0 0; padding:26px 22px; border-radius:20px; background:#0F3D44; color:#fff; display:grid; gap:16px}
#view-stay #rooms .every .every-h{margin:0; font:600 12px/1.4 var(--body); letter-spacing:.24em; text-transform:uppercase; color:#7DD3BC; white-space:nowrap}
#view-stay #rooms .every .every-h::after{display:none}
#view-stay #rooms .every .checks{grid-template-columns:1fr; gap:12px}
#view-stay #rooms .every .checks li{font-size:15.5px; line-height:1.45; color:rgba(255,255,255,.92); text-wrap:pretty}
#view-stay #rooms .every .checks li::before{background-color:#7DD3BC}
@media (min-width:900px){
  #view-stay #rooms .every{margin-top:40px; padding:30px 36px; border-radius:24px; grid-template-columns:auto minmax(0,1fr); gap:16px 44px; align-items:center}
  #view-stay #rooms .every .checks{grid-template-columns:repeat(3,minmax(0,1fr)); gap:14px 32px}
}
/* the small print under the rooms */
#view-stay #rooms > .wrap > .fine{margin-top:18px; color:#4A5F63}

/* ================= polish pass (17 Dec 2026): the rest of the page ================= */
#view-stay .band{margin-top:0}
#view-stay .band > .wrap.dp-w, #view-stay .st-why.fx-why > .wrap{max-width:1200px}
#view-stay .band:not(#rooms) > .wrap.block{padding-block:48px 52px; gap:14px}
#view-stay .band .label, #view-stay .st-why .bd-in .bd-h{font:600 12px/1.4 var(--body); letter-spacing:.24em; text-transform:uppercase; color:#0C4A3F}
#view-stay .band .label::after, #view-stay .st-why .bd-in .bd-h::after{opacity:.3}
#view-stay .ds-st{margin:2px 0 12px; font-family:var(--display); font-weight:400; font-size:clamp(30px,7.4vw,42px); line-height:1.1; letter-spacing:-.012em; color:#16343A; text-wrap:balance}
#view-stay .ds-st em{font-style:italic; font-weight:300; text-decoration:underline; text-decoration-color:#7DD3BC; text-decoration-thickness:2px; text-underline-offset:.18em}
#view-stay #rooms > .wrap > .fine a{color:#16343A; font-weight:600; text-decoration:underline; text-decoration-color:#7DD3BC; text-underline-offset:3px}
@media (min-width:600px){ #view-stay .band:not(#rooms) > .wrap.block{padding-block:64px 68px} }
@media (min-width:900px){ #view-stay .band:not(#rooms) > .wrap.block{padding-block:84px 88px} }

/* ---- Why book with us + the local rate, on Sand */
#view-stay .st-why.fx-why{background:#EFEBE3}
#view-stay .st-why.fx-why .dp-top{padding-block:48px 52px; gap:16px; grid-template-columns:minmax(0,1fr)}
#view-stay .st-why .bd.bd-in{margin:0; padding:0; background:none; border-radius:0; gap:14px}
#view-stay .st-why .bd-in .bd-l{gap:12px}
#view-stay .st-why .bd-in .bd-l li{background:#FDFCFA; border-radius:20px; padding:20px 18px}
#view-stay .st-why .local-note.fx-local{margin:0; padding:20px 22px; display:grid; gap:10px; border:0; border-radius:20px; background:#FDFCFA; font-size:14.5px; line-height:1.5; color:#4A5F63}
#view-stay .st-why .local-note.fx-local h3{margin:0; font-family:var(--display); font-weight:400; font-size:22px; line-height:1.2; color:#16343A}
#view-stay .st-why .local-note.fx-local ol{margin:0; padding:0; list-style:none; display:grid; gap:8px; counter-reset:fxl}
#view-stay .st-why .local-note.fx-local li{counter-increment:fxl; display:flex; gap:10px; align-items:baseline; padding-block:3px}
#view-stay .st-why .local-note.fx-local li::before{content:counter(fxl); flex:none; width:22px; height:22px; border-radius:50%; background:#7DD3BC; color:#0A2C32; font-size:12.5px; font-weight:600; display:grid; place-items:center; align-self:start}
#view-stay .st-why .local-note.fx-local p{margin:0; font-size:13.5px}
#view-stay .st-why .local-note.fx-local b{color:#16343A}
#view-stay .st-why .local-note.fx-local a{color:#16343A; font-weight:600; text-decoration:underline; text-decoration-color:#7DD3BC; text-underline-offset:3px}
@media (min-width:600px){ #view-stay .st-why.fx-why .dp-top{padding-block:64px 68px} }
@media (min-width:900px){
  #view-stay .st-why.fx-why .dp-top{padding-block:84px 88px; gap:22px}
  #view-stay .st-why .bd-in .bd-l{gap:18px}
  #view-stay .st-why .bd-in .bd-l li{padding:24px 22px}
  #view-stay .st-why .local-note.fx-local{padding:24px 28px}
  #view-stay .st-why .local-note.fx-local ol{grid-template-columns:1fr 1fr; gap:6px 28px}
}

/* ---- All-Inclusive Plan, on Ocean waves */
#view-stay #st-included{background:#0A2C32 url(/img/d-stay-waves-ocean.webp) center/cover no-repeat; color:#fff}
#view-stay #st-included .label{color:#7DD3BC}
#view-stay #st-included .label::after{opacity:.4}
#view-stay #st-included .plan-intro{display:grid; gap:16px; align-content:start}
#view-stay #st-included .plan-intro h3{margin:2px 0 4px; font-family:var(--display); font-weight:400; font-size:clamp(30px,7.4vw,42px); line-height:1.1; letter-spacing:-.012em; color:#fff}
#view-stay #st-included .plan-intro p{margin:0; font-size:16.5px; line-height:1.6; color:rgba(255,255,255,.88)}
#view-stay #st-included .plan-intro .plan-not{font-size:15px; color:#fff}
#view-stay #st-included .plan-intro .link-btn{justify-self:start; min-height:44px; color:#fff; text-decoration-color:#7DD3BC}
#view-stay #st-included .plan-intro .link-btn:focus-visible{outline:2px solid #fff; outline-offset:3px}
#view-stay #st-included .card-d{background:#FDFCFA; border:0; border-radius:20px; padding:22px 22px; color:#16343A}
#view-stay #st-included .card-d .list li{color:#16343A; border-color:#E7E2D9}
#view-stay #st-included .card-d .list li span:first-child{color:#4A5F63}
#view-stay #st-included .card-d .muted-p{color:#4A5F63; opacity:1}
@media (min-width:900px){ #view-stay #st-included .card-d{padding:28px 30px; border-radius:24px} #view-stay #st-included .plan-grid{column-gap:56px; align-items:start} }

/* ---- What guests say, on Sand waves */
#view-stay #st-reviews{background:#EFEBE3 url(/img/d-stay-waves-sand.webp) center/cover no-repeat; color:#16343A}
#view-stay #st-reviews .ratings{background:none; border:0; border-radius:0; overflow:visible; gap:10px; grid-template-columns:1fr 1fr; color:#16343A}
#view-stay #st-reviews .rt{background:#FDFCFA; border:0; border-radius:16px; padding:16px 16px 14px; text-align:left; gap:4px}
#view-stay #st-reviews .rt b{font-size:30px; color:#0C4A3F}
#view-stay #st-reviews .rt span{font-size:13px; color:#4A5F63}
#view-stay #st-reviews .rt-src{color:#4A5F63}
#view-stay #st-reviews .rt-src a{color:#16343A; font-weight:600; text-decoration:underline; text-decoration-color:#7DD3BC; text-underline-offset:3px}
#view-stay #st-reviews .swipe-hint, #view-stay #st-reviews .gal-head .count{color:#4A5F63!important}
#view-stay #st-reviews .fx-arr{width:44px; height:44px; border-color:rgba(22,52,58,.32); color:#16343A; background:rgba(253,252,250,.6)}
#view-stay #st-reviews .fx-arr:hover{background:#FDFCFA}
#view-stay #st-reviews .fx-arr:disabled{background:transparent}
#view-stay #st-reviews .rev-row > .review{background:#FDFCFA; border-radius:20px}
#view-stay #st-reviews .review .src{color:#0C4A3F}
@media (min-width:600px){ #view-stay #st-reviews .ratings{grid-template-columns:repeat(4,1fr); gap:14px} #view-stay #st-reviews .rt{padding:20px 22px 18px; border-radius:20px} #view-stay #st-reviews .rt b{font-size:36px} #view-stay #st-reviews .rt span{font-size:14px} }
@media (min-width:900px){ #view-stay #st-reviews .rev-row > .review{padding:28px 30px; border-radius:24px} #view-stay #st-reviews .rev-row{gap:18px} #view-stay #st-reviews .rev-row > *{flex-basis:calc((100% - 18px) / 2)} }

/* ---- Good to know, on Ocean: five cards */
#view-stay #st-good .label, #view-stay #st-more .label{color:#7DD3BC}
#view-stay #st-good .label::after, #view-stay #st-more .label::after{opacity:.4}
#view-stay #st-good .ds-st, #view-stay #st-more .ds-st{color:#fff}
#view-stay #st-good .gk{border-radius:20px}
@media (min-width:900px){
  #view-stay #st-good .gk-row{gap:18px}
  #view-stay #st-good .gk-row > .gk{padding:24px 24px 22px}
  #view-stay #st-good .gk-row > .gk:nth-child(n+4){grid-column:span 6; padding:24px 24px 22px}
  #view-stay #st-good .gk-row > .gk:nth-child(n+4) dl div{flex-direction:row; align-items:baseline; gap:12px}
  #view-stay #st-good .gk-row > .gk:nth-child(n+4) dd{text-align:right}
}

/* ---- Getting here, on Shell */
#view-stay #st-getting-s .route, #view-stay #st-getting-s .more > *{border-radius:16px}
#view-stay #st-getting-s .more a:focus-visible{outline:2px solid #0C4A3F; outline-offset:3px}
@media (min-width:900px){
  #view-stay #st-getting-s .routes{gap:18px}
  #view-stay #st-getting-s .route{padding:22px 22px}
  #view-stay #st-getting-s .route b{font-size:34px}
  #view-stay #st-getting-s .route span{font-size:14px}
  #view-stay #st-getting-s .more{gap:18px}
  #view-stay #st-getting-s .more > *{padding:22px}
  #view-stay #st-getting-s .more .t{font-size:22px}
  #view-stay #st-getting-s .more .m{font-size:14.5px; line-height:1.5}
}

/* ---- Room questions, on Sand */
#view-stay #st-faq{background:#EFEBE3}
#view-stay #st-faq .faq{max-width:none}
#view-stay #st-faq .qa{background:#FDFCFA; border-radius:16px}
#view-stay #st-faq .qa summary{min-height:56px}
#view-stay #st-faq .qa summary:focus-visible{outline:2px solid #0C4A3F; outline-offset:2px; border-radius:16px}
@media (min-width:900px){ #view-stay #st-faq .qa summary{padding:18px 22px} #view-stay #st-faq .qa .ans{padding:0 22px 22px} }

/* ---- Make more of it, on Ocean */
#view-stay #st-more .more-img a{border-radius:20px}
#view-stay #st-more .more-img a:focus-visible{outline:2px solid #fff; outline-offset:3px}
@media (min-width:900px){ #view-stay #st-more .more-img{gap:18px} #view-stay #st-more .more-img .mi-t{padding:18px 20px 22px} }

/* ---- Contacts, on Shell */
#view-stay #st-contacts .cc, #view-stay #st-contacts .cm-row a, #view-stay #st-contacts .c-map, #view-stay #st-contacts .dp-ask{border-radius:16px}
#view-stay #st-contacts .cm-row a{min-height:44px}
#view-stay #st-contacts .dp-ask .btn{border-radius:999px}
#view-stay #st-contacts > .wrap.block{padding-bottom:60px}
@media (min-width:900px){ #view-stay #st-contacts > .wrap.block{padding-bottom:96px} }
</style><!--/design_stay-css-->'''

COLLAGE = ('<div class="ds-col">'
           '<div class="ds-a"><img src="/img/room-of2.webp" alt="An Oceanfront Room on the second floor, looking out to the sea" width="1400" height="933" fetchpriority="high" decoding="async"></div>'
           '<div class="ds-b"><img src="/img/d-stay-balcony.webp" alt="Two chairs on a balcony facing the beach and the Caribbean Sea" width="1100" height="868" decoding="async"></div>'
           '</div><!--/ds-col-->')

H2_OLD = '<h2 class="label" id="rooms-h">Our rooms</h2>'
H2_NEW = ('<h2 class="ds-h2" id="rooms-h"><span class="ds-eb">Our rooms</span> '
          '<span class="ds-t">Choose <em>what you wake up to</em></span></h2>')

CHIPS = [('all', 'All rooms'), ('garden', 'Garden view'), ('pool-sea', 'Pool &amp; sea view'), ('balcony-sea', 'Balcony facing the sea')]
FILT = ('<div class="ds-filt" role="group" aria-label="Show rooms by view">'
        + ''.join(f'<button class="ds-chip" type="button" data-ds-f="{k}" aria-pressed="{"true" if k == "all" else "false"}" '
                  f'data-umami-event="stay-filter-{k}">{label}</button>' for k, label in CHIPS)
        + '<p class="ds-count" aria-live="polite"></p></div><!--/ds-filt-->')

# which chip shows which card (from the cards' own texts; the Deluxe card names no view, so it shows under All rooms only)
VIEWS = {'hotel-suite': 'garden', 'ocean-view': 'pool-sea', 'deluxe': '', 'pool-walkout': 'pool-sea', 'oceanfront': 'balcony-sea'}

JS = '''<script id="design_stay-js">
/* design_stay.py: the filter chips above the room cards */
(function(){
  var box=document.querySelector('#rooms .ds-filt'); if(!box) return;
  var chips=box.querySelectorAll('.ds-chip'), cards=document.querySelectorAll('#rooms .rooms > .rcard'), out=box.querySelector('.ds-count');
  function show(f){
    var n=0;
    cards.forEach(function(c){var on=f==='all'||c.getAttribute('data-ds-view')===f; c.hidden=!on; if(on) n++});
    chips.forEach(function(b){b.setAttribute('aria-pressed', b.getAttribute('data-ds-f')===f ? 'true' : 'false')});
    if(out) out.textContent = f==='all' ? 'Showing all '+cards.length+' rooms' : 'Showing '+n+' of '+cards.length+' rooms';
  }
  box.addEventListener('click', function(e){var b=e.target.closest('.ds-chip'); if(b) show(b.getAttribute('data-ds-f'))});
  function hash(){var el=location.hash.length>1 && document.getElementById(location.hash.slice(1)); if(el && el.hidden && el.classList.contains('rcard')){show('all'); el.scrollIntoView()}}
  window.addEventListener('hashchange', hash); hash();
})();
</script><!--/design_stay-js-->'''


TITLES = [  # (block name, the heading it follows, title)
    ('why', '<h3 class="bd-h">Why book with us</h3>', 'Four reasons <em>to book direct</em>'),
    ('rev', '<h2 class="label" id="st-reviews-h">What guests say</h2>', 'In our guests’ <em>own words</em>'),
    ('good', '<h2 class="label" id="st-good-h">Good to know</h2>', 'The practical <em>details</em>'),
    ('get', '<h2 class="label" id="st-getting">Getting here</h2>', 'An hour and a half <em>from Montego Bay airport</em>'),
    ('faq', '<h2 class="label" id="st-faq-h">Room questions</h2>', 'Good questions, <em>plain answers</em>'),
    ('more', '<h2 class="label" id="st-more-h">Make more of it</h2>', 'Beyond <em>your room</em>'),
    ('ct', '<h2 class="label" id="st-contacts-h">Contacts</h2>', 'Talk to <em>the hotel directly</em>'),
]
FINE_OLD = ('<p class="fine">Per room, per night, for two, with continental breakfast. Plus 10% government tax, 15% service charge and US$1 per room per night '
            'Jamaica accommodation tax. Prices change with the season.</p>')
FINE_NEW = ('<p class="fine">Prices change with the season. Taxes and service in full are under '
            '<a href="#st-good" data-jump="st-good" data-ev="stay-fine-good">Good to know</a>.</p>')
TR_ADD = '<!--ds:tr--> <span class="m">Add it when you book online or in your room request.</span><!--/ds:tr-->'
TR_ANCHOR = 'taxes included</span></a><div><span class="t">Parking</span>'


def polish(t):
    """Polish pass: order, merged repeats, section titles. Everything here can run again on its own result."""
    t = re.sub(r'<!--ds:([a-z-]+)-->.*?<!--/ds:\1-->', '', t, flags=re.S)

    # the local-rate card: from the rooms into Why book with us
    a = t.find('<div class="local-note fx-local">'); b = t.find('<!--/fx-local-->', a)
    end = '</ul></div></div></div><!--/fx-why-->'
    card = t[a:b + len('<!--/fx-local-->')] if 0 <= a < b else ''
    rest = t.replace(card, '', 1) if card else t
    if not card or end not in rest:
        log.append('  !! NOT FOUND: local rate card / end of Why book with us')
    else:
        moved = rest.replace(end, '</ul></div>' + card + '</div></div><!--/fx-why-->', 1)
        if moved != t: log.append('  local rate card: into Why book with us')
        t = moved

    # the small print under the rooms: no repeat of the price note and of the taxes in Good to know
    if FINE_OLD in t: t = t.replace(FINE_OLD, FINE_NEW, 1); log.append('  rooms: small print shortened (taxes stay in Good to know)')
    elif FINE_NEW not in t: log.append('  !! NOT FOUND: small print under the rooms')

    # Good to know: two cards repeat other blocks; they wait in a <template> (inert), where the earlier scripts still find them
    m = re.search(r'<template id="ds-merged">(.*?)</template>', t, flags=re.S)
    stash = m.group(1) if m else ''
    if m: t = t[:m.start()] + t[m.end():]
    for h3, why in (('Breakfast &amp; meals', 'All-Inclusive Plan block + With every room'), ('Getting here', 'the Getting here section')):
        m = re.search(r'<div class="gk"><h3>' + h3 + r'</h3>.*?</div>(?=<div class="gk">|</div></div>)', t, flags=re.S)
        if m and '<div class="swipe gk-row"' in t[:m.start()] and t.rfind('<template', 0, m.start()) <= t.rfind('</template>', 0, m.start()):
            stash += m.group(0); t = t[:m.start()] + t[m.end():]; log.append(f'  Good to know: "{h3}" card merged into {why}')
        elif h3 not in stash:
            log.append(f'  !! NOT FOUND: Good to know card {h3}')
    g = t.find('<section class="band dark" id="st-good"'); e = t.find('</section>', g)
    if g < 0 or e < 0: log.append('  !! NOT FOUND: Good to know section')
    elif stash: t = t[:e] + '<template id="ds-merged">' + stash + '</template>' + t[e:]
    t = re.sub(r'(<span class="count dark-count" aria-live="polite">1 / )7(</span></div>\s*<div class="swipe gk-row")', r'\g<1>5\2', t, count=1)
    if TR_ANCHOR not in t: log.append('  !! NOT FOUND: Getting here: airport transfers card')
    else: t = t.replace(TR_ANCHOR, TR_ANCHOR.replace('</span></a>', '</span>' + TR_ADD + '</a>'), 1)

    # Room questions go below Good to know and Getting here
    m = re.search(r'<section class="band" id="st-faq".*?</section>', t, flags=re.S)
    anchor = '<section class="band dark" id="st-more"'
    if not m or anchor not in t: log.append('  !! NOT FOUND: Room questions / Make more of it')
    else:
        rest = t[:m.start()] + t[m.end():]
        moved = rest.replace(anchor, m.group(0) + anchor, 1)
        if moved != t: log.append('  Room questions: moved below Good to know and Getting here')
        t = moved

    # titles
    for name, h, title in TITLES:
        if h not in t: log.append(f'  !! NOT FOUND: heading for the title "{name}"'); continue
        t = t.replace(h, h + f'<!--ds:t-{name}--><p class="ds-st">{title}</p><!--/ds:t-{name}-->', 1)
    for need in ('id="st-included"', 'id="st-reviews"', 'id="st-getting-s"', 'id="st-contacts"', 'data-ai-info'):
        if need not in t: log.append(f'  !! NOT FOUND: {need}')
    return t


def block(t, start, end, new, name):
    """Rewrite a block this script owns. Returns (text, found)."""
    a = t.find(start)
    if a < 0:
        return t, False
    b = t.find(end, a)
    if b < 0:
        log.append(f'  !! NOT FOUND: {name}: end marker'); return t, True
    b += len(end)
    if t[a:b] != new:
        log.append(f'  {name}: rewritten'); t = t[:a] + new + t[b:]
    return t, True


def build(t):
    # ---- CSS: first thing in <body>, after every <style> the other scripts keep in <head>
    t = re.sub(r'<style id="design_stay-css">.*?</style><!--/design_stay-css-->\n?', '', t, flags=re.S)
    m = re.search(r'<body[^>]*>\n?', t)
    if not m: log.append('  !! NOT FOUND: <body>')
    else: t = t[:m.end()] + CSS + '\n' + t[m.end():]

    # ---- B1: the first screen
    h = t.find('<header class="sec-hero"')
    e = t.find('</header>', h)
    if h < 0 or e < 0:
        log.append('  !! NOT FOUND: <header class="sec-hero">')
    else:
        hero = t[h:e]
        # the dark day/night pool photo goes; the collage takes its place
        hero2, n = re.subn(r'<script>\(function\(\)\{var d=\{s:"/img/pool-day\.webp".*?</script><noscript>.*?</noscript>', '', hero, count=1, flags=re.S)
        if n: log.append('  hero: the dark pool photo (day/night) removed')
        elif 'hero-pool' in hero: log.append('  !! NOT FOUND: hero pool script (it is still on the page)')
        hero = hero2
        hero, had = block(hero, '<div class="ds-col">', '<!--/ds-col-->', COLLAGE, 'hero: collage')
        if not had:
            a = '<div class="cap"><div class="wrap">'
            if a not in hero: log.append('  !! NOT FOUND: hero .cap .wrap')
            else: hero = hero.replace(a, a + COLLAGE, 1); log.append('  hero: collage added')
        for need, what in (('<div class="hero-cta">', 'hero actions'), ('data-dates-open="" data-umami-event="stay-hero-dates"', 'Check dates & book'),
                           ('data-jump="rooms" data-ev="stay-hero-rooms"', 'See the rooms'), ('class="st-hero-x"', 'hero lede and facts'), ('<h1>', 'h1')):
            if need not in hero: log.append(f'  !! NOT FOUND: {what}')
        t = t[:h] + hero + t[e:]

    # ---- A2: the rooms section turns light; title; chips
    old = '<section class="band dark lite-band" id="rooms"'
    new = '<section class="band lite-band ds-rooms" id="rooms"'
    if old in t: t = t.replace(old, new, 1); log.append('  rooms: light section')
    elif new not in t: log.append('  !! NOT FOUND: <section … id="rooms">')
    if H2_OLD in t: t = t.replace(H2_OLD, H2_NEW, 1); log.append('  rooms: title')
    elif H2_NEW not in t: log.append('  !! NOT FOUND: rooms h2')

    t = re.sub(r'<div class="ds-filt".*?<!--/ds-filt-->', '', t, flags=re.S)
    if '<div class="rooms">' not in t: log.append('  !! NOT FOUND: <div class="rooms">')
    else: t = t.replace('<div class="rooms">', FILT + '<div class="rooms">', 1)

    for rid, view in VIEWS.items():
        t2, n = re.subn(r'(<article class="room rcard[^"]*" id="room-' + rid + r'")(?: data-ds-view="[^"]*")?', lambda m: m.group(1) + f' data-ds-view="{view}"', t, count=1)
        if not n: log.append(f'  !! NOT FOUND: room card {rid}')
        t = t2

    # ---- A3: Compare rooms becomes the sixth cell of the grid (the block of fix_home_stay.py, moved whole, markers kept)
    a = t.find('<div class="cmp-cta fx-top">'); b = t.find('<!--/fx-cmp-->', a)
    tail = '</article></div><div class="every">'
    if a < 0 or b < 0:
        log.append('  !! NOT FOUND: Compare rooms block')
    else:
        b += len('<!--/fx-cmp-->')
        cmp_html = t[a:b]
        rest = t[:a] + t[b:]
        if tail not in rest: log.append('  !! NOT FOUND: end of the room cards / With every room')
        else:
            moved = rest.replace(tail, '</article>' + cmp_html + '</div><div class="every">', 1)
            if moved != t: log.append('  rooms: Compare rooms is the sixth cell')
            t = moved
    for need, what in (('<h3 class="every-h">With every room</h3>', 'With every room'),
                       ('<div class="st-why fx-why">', 'Why book with us')):
        if need not in t: log.append(f'  !! NOT FOUND: {what}')
    if t.count('<article class="room rcard') != 5: log.append(f'  !! room cards: {t.count(chr(60) + "article class=" + chr(34) + "room rcard")}, expected 5')

    t = polish(t)

    # ---- JS: the filter, right after the rooms section's scripts at the end of <body>
    t = re.sub(r'<script id="design_stay-js">.*?</script><!--/design_stay-js-->\n?', '', t, flags=re.S)
    i = t.rfind('</body>')
    if i < 0: log.append('  !! NOT FOUND: </body>')
    else: t = t[:i] + JS + '\n' + t[i:]
    return t


def main():
    for f in IMGS:
        if not (PUB / 'img' / f).exists(): log.append(f'  !! NOT FOUND: img/{f}')
    src = PAGE.read_text(encoding='utf-8')
    out = build(src)
    print(f'design_stay.py -> {PAGE}')
    print('\n'.join(log) if log else '  nothing to report')
    if out != src:
        PAGE.write_text(out, encoding='utf-8'); print(f'  written ({len(src)} -> {len(out)} bytes)')
    else:
        print('  no change (already built)')


if __name__ == '__main__':
    main()
