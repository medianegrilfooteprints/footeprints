#!/usr/bin/env python3
"""design_retreats.py — the chosen design of the Retreats & groups page (choice file 16–17 Dec 2026, item 10).

Blocks, top to bottom (everything between the first screen and the footer is rebuilt from the page's own pieces):
  B1  first screen: the hotel from the drone with location dots + a dark card (title, intro, the two request
      buttons, the "Group stays" link, the three numbers); under the navigation, the three doors (id="doors")
  B2  four tiles "Why teams choose FootePrints" (the page's own tiles)
  C2+C3 two halves: light "Corporate retreats" (what we can arrange, the event space, how it works, button) /
      dark "Host a retreat with us" (partner events as posters, what we bring, what to send us, the dates note)
  A2  "A sample three days": only confirmed hours and places
  then "Group stays", reviews, gallery (same content, the page's new look)
  A4  for organisers: who we work with, "Propose a retreat"
  B4  the planners' and organisers' questions as an open FAQ
  then "Make more of it" and contacts.

The pieces are taken from the page by pattern and kept word for word (with the marks of fix_events_work_privacy.py),
so audit_fixes.py / fix_*.py can be re-run before this script and change nothing.

Run order: ... audit_fixes.py -> fix_*.py -> fix_sitewide.py -> design_retreats.py -> menu_sync.py
Usage: python3 build/design_retreats.py        (touches only public/retreats/index.html; re-runnable)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'retreats' / 'index.html'
SID = 'design_retreats'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
HERO_CTA = ('<div class="hero-cta"><button class="btn btn-main" type="button" data-corp-open data-umami-event="retreats-hero-corp">'
            'Plan a corporate retreat</button><button class="hc-2" type="button" data-host-open '
            'data-umami-event="retreats-hero-host">Host a retreat</button></div><!--/hero-cta-->')
IMAGES = ['place-wide.webp', 'pool-day.webp', 'rt-1.webp', 'soundscape-hero.webp', 'd-daypass-waves-ocean.webp',
          'd-daypass-waves-sand.webp', 'd-retreats-yoga.webp', 'd-retreats-boardroom.webp', 'd-retreats-event-space.webp',
          'd-retreats-pool-skywalk.webp', 'd-retreats-sunset-pool.webp', 'd-retreats-skywalk.webp']

FONT = ('<link id="design_retreats-font" rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap">')

CSS = r'''<style id="design_retreats-css">
/* design_retreats.py — Retreats & groups, chosen design (B1, B2, C2 + C3, A2, A4/B4) and the same look for the rest of the page */
#view-retreats .drt-u, #view-retreats #drt-hero h1 .h1b{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px; -webkit-box-decoration-break:clone; box-decoration-break:clone}
#view-retreats .drt-eb{margin:0; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-retreats .drt-h2{margin:12px 0 0; font-family:var(--display); font-weight:400; font-size:clamp(30px,3.6vw,44px); line-height:1.12; letter-spacing:-.012em; color:var(--ink); text-wrap:balance}
#view-retreats .drt-sub{margin:44px 0 16px; font:600 12px/1.4 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-retreats .drt-in{max-width:1240px; margin:0 auto; padding-inline:18px}
#view-retreats .drt-lead{margin:0; max-width:46ch; font-size:16.5px; line-height:1.6; color:var(--ink-soft)}
#view-retreats .drt-head{display:grid; gap:16px; margin-bottom:30px}
#view-retreats .btn, #view-retreats .hc-2{border-radius:999px}
#view-retreats .btn:focus-visible, #view-retreats .hc-2:focus-visible, #view-retreats .door:focus-visible, #view-retreats .drt-g:focus-visible, #view-retreats .two-ex a:focus-visible{outline:3px solid var(--seafoam); outline-offset:3px}
#view-retreats .drt-l .btn:focus-visible, #view-retreats .drt-days .btn:focus-visible, #view-retreats #rt-groups .btn:focus-visible, #view-retreats .door:focus-visible{outline-color:var(--ocean)}
#view-retreats section[id], #view-retreats #doors{scroll-margin-top:70px}
@media (min-width:600px){ #view-retreats .drt-in{padding-inline:28px} }
@media (min-width:1024px){ #view-retreats .drt-in{padding-inline:40px} #view-retreats .drt-head{grid-template-columns:minmax(0,1fr) minmax(0,440px); gap:60px; align-items:end; margin-bottom:44px} }

/* ---- B1 first screen: the hotel from above, dots, dark card */
#view-retreats > #drt-hero{position:relative; display:block; min-height:0; overflow:hidden; color:#fff; background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center bottom/cover no-repeat}
#drt-hero .drt-map{position:relative; overflow:hidden; aspect-ratio:4/3; background:var(--ocean-deep)}
#drt-hero .drt-layer{position:absolute; left:-6.25%; top:0; width:112.5%; aspect-ratio:1600/1067}
#view-retreats > #drt-hero .drt-layer img{display:block; width:100%; height:100%; aspect-ratio:auto; max-height:none; object-fit:cover; object-position:50% 50%}
.drt-pin{position:absolute; z-index:1; display:flex; align-items:center; gap:7px; transform:translate(-8px,-50%); pointer-events:none}
.drt-pin i{flex:none; width:16px; height:16px; border-radius:50%; background:var(--seafoam); border:3px solid #fff; box-shadow:0 0 0 5px rgba(125,211,188,.32), 0 4px 14px rgba(10,44,50,.5)}
.drt-pin b{padding:6px 11px; border-radius:999px; background:var(--ocean-deep); color:#fff; font:500 12.5px/1.2 var(--body); white-space:nowrap; box-shadow:0 6px 18px rgba(10,44,50,.35)}
.drt-pin.l{flex-direction:row-reverse; transform:translate(calc(-100% + 8px),-50%)}
#drt-hero .drt-card{position:relative; z-index:2; margin-top:-30px; padding:0 14px 30px}
#drt-hero .drt-card-in{display:flex; flex-direction:column; gap:16px; max-width:640px; margin:0 auto; padding:28px 22px 26px; border-radius:24px; background:var(--ocean-deep); box-shadow:0 24px 60px rgba(10,44,50,.45)}
#drt-hero .eyebrow{order:1; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--seafoam)}
#view-retreats #drt-hero h1{order:2; margin:0; font-size:clamp(32px,8.6vw,46px); line-height:1.1; letter-spacing:-.012em; color:#fff; text-wrap:balance}
#view-retreats #drt-hero h1 .h1b{display:inline}
#view-retreats #drt-hero h1 .h1b::before{content:"\A"; white-space:pre}
#drt-hero .lede{order:3; margin:0; max-width:none; font-size:16.5px; line-height:1.55; color:rgba(255,255,255,.88)}
#view-retreats #drt-hero .hero-cta{order:4; display:flex; flex-direction:column; flex-wrap:nowrap; gap:10px; margin:6px 0 0}
#view-retreats #drt-hero .hero-cta .btn, #view-retreats #drt-hero .hero-cta .hc-2{flex:1 1 auto; display:inline-flex; align-items:center; justify-content:center; width:auto; min-height:52px; padding:0 22px; border-radius:999px; font:600 16px/1.2 var(--body); white-space:nowrap; cursor:pointer}
#view-retreats #drt-hero .hero-cta .btn{border:0; background:var(--seafoam); color:var(--ocean-deep)}
#view-retreats #drt-hero .hero-cta .btn:hover{background:#6ec7af}
#view-retreats #drt-hero .hero-cta .hc-2{border:1.4px solid rgba(255,255,255,.75); background:transparent; color:#fff}
#view-retreats #drt-hero .hero-cta .hc-2:hover{background:rgba(255,255,255,.1)}
#drt-hero .drt-g{order:5; align-self:flex-start; display:inline-flex; align-items:center; flex-wrap:wrap; gap:4px 8px; min-height:44px; font-size:15px; line-height:1.4; color:rgba(255,255,255,.86); text-decoration:none; border-radius:8px}
#drt-hero .drt-g b{font-weight:600; color:#fff; text-decoration:underline; text-decoration-color:var(--seafoam); text-underline-offset:4px}
#drt-hero .drt-g svg{color:var(--seafoam); transform:rotate(90deg)}
#view-retreats #drt-hero .spa-facts{order:6; margin:0; padding-top:18px; background:none; border-radius:0; overflow:visible; border-top:1px solid rgba(255,255,255,.18); color:#fff}
#view-retreats #drt-hero .spa-facts > div{padding:0 10px 0 0; gap:4px; align-content:start}
#view-retreats #drt-hero .spa-facts > div + div{padding-left:12px; border-left:1px solid rgba(255,255,255,.18)}
#view-retreats #drt-hero .spa-facts b{font-size:clamp(18px,4.8vw,24px); line-height:1.15; color:#fff; white-space:nowrap}
#view-retreats #drt-hero .spa-facts span{font-size:13px; line-height:1.35; color:rgba(255,255,255,.78)}
@media (min-width:600px){
  #drt-hero .drt-map{aspect-ratio:16/9}
  #drt-hero .drt-layer{left:0; top:-8%; width:100%}
  .drt-pin b{font-size:14px; padding:8px 14px}
  .drt-pin i{width:18px; height:18px}
  #drt-hero .drt-card{margin-top:-34px; padding:0 28px 40px}
  #drt-hero .drt-card-in{padding:36px 36px 32px; gap:18px}
  #view-retreats #drt-hero .hero-cta{flex-direction:row}
}
@media (min-width:960px){
  #view-retreats > #drt-hero{height:clamp(600px,47vw,720px); background:var(--ocean-deep)}
  #drt-hero .drt-map{position:absolute; inset:0; aspect-ratio:auto}
  #drt-hero .drt-layer{top:50%; transform:translateY(-55%)}
  .drt-pin.dl{flex-direction:row-reverse; transform:translate(calc(-100% + 9px),-50%)}
  #drt-hero .drt-card{position:absolute; top:50%; right:max(28px, calc((100vw - 1240px) / 2 + 40px)); width:min(480px,43vw); margin:0; padding:0; transform:translateY(-50%)}
  #drt-hero .drt-card-in{max-width:none; padding:38px 40px 34px}
  #view-retreats #drt-hero h1{font-size:clamp(36px,3.3vw,46px)}
  #view-retreats #drt-hero .hero-cta .btn, #view-retreats #drt-hero .hero-cta .hc-2{padding:0 18px; font-size:15.5px}
  #view-retreats #drt-hero .spa-facts b{font-size:clamp(19px,1.7vw,24px)}
}
@media (min-width:960px) and (max-width:1139px){ #drt-hero .drt-card-in{padding:30px 30px 28px; gap:14px} #drt-hero .lede{font-size:15.5px} }

/* ---- the three doors, under the navigation */
#view-retreats .drt-doors{background:var(--shell); padding:26px 0 30px}
#view-retreats .drt-doors .doors{margin:0; gap:12px}
#view-retreats .drt-doors .door{padding:20px 20px 20px 22px; border-radius:20px; background:var(--sand); color:var(--ink); min-height:44px; text-decoration:none}
#view-retreats .drt-doors .door:hover{background:#e6e0d4}
#view-retreats .drt-doors .door .d-t{font-size:22px; font-weight:400; letter-spacing:-.01em}
#view-retreats .drt-doors .door .d-m{font-size:15px; line-height:1.5}
#view-retreats .drt-doors .door .d-go{width:40px; height:40px; background:var(--seafoam); color:var(--ocean-deep)}
@media (min-width:1024px){ #view-retreats .drt-doors{padding:34px 0 40px} #view-retreats .drt-doors .doors{gap:20px} #view-retreats .drt-doors .door{padding:24px 24px 26px 28px} }

/* ---- B2 four tiles: why teams choose FootePrints */
#view-retreats .drt-why{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat; padding:54px 0 58px}
#view-retreats .drt-why .wts{display:grid; grid-template-columns:1fr; gap:14px}
#view-retreats .drt-why .wt{display:flex; flex-direction:column; gap:18px; padding:26px 24px 28px; border:0; border-radius:22px; background:var(--shell)}
#view-retreats .drt-why .wt-i{width:48px; height:48px; background:rgba(125,211,188,.3); color:var(--seafoam-ink)}
#view-retreats .drt-why .wt-i svg{width:24px; height:24px}
#view-retreats .drt-why .wt-x{gap:8px}
#view-retreats .drt-why .wt-x b{font-family:var(--display); font-weight:400; font-size:23px; line-height:1.18; letter-spacing:-.01em; color:var(--ink)}
#view-retreats .drt-why .wt-x span{font-size:15.5px; line-height:1.55; color:var(--ink-soft)}
@media (min-width:600px){ #view-retreats .drt-why .wts{grid-template-columns:1fr 1fr; gap:18px} }
@media (min-width:1024px){ #view-retreats .drt-why{padding:88px 0 92px} #view-retreats .drt-why .wts{grid-template-columns:repeat(4,minmax(0,1fr)); gap:20px} #view-retreats .drt-why .wt{padding:30px 26px 32px} }

/* ---- C2 + C3 two halves: light corporate / dark organisers */
#view-retreats .drt-split{display:grid}
#view-retreats .drt-side{position:relative; min-width:0; padding:54px 0 58px}
#view-retreats .drt-l{background:var(--shell); color:var(--ink)}
#view-retreats .drt-d{background:var(--ocean-deep) url(/img/d-daypass-waves-ocean.webp) center top/cover no-repeat; color:#fff}
#view-retreats .drt-side-in{display:flex; flex-direction:column; max-width:640px; margin:0 auto; padding-inline:18px}
#view-retreats .drt-side .label{margin:0; display:flex; align-items:center; gap:14px; font:600 12px/1.4 var(--body); letter-spacing:.22em; text-transform:uppercase}
#view-retreats .drt-l .label{color:var(--seafoam-ink)}
#view-retreats .drt-d .label, #view-retreats .drt-d .drt-sub{color:var(--seafoam)}
#view-retreats .drt-side .ch-head{display:flex; flex-direction:column; gap:0; margin:0; border-radius:0; overflow:visible; background:none; color:inherit}
#view-retreats .drt-side .ch-t{display:contents}
#view-retreats .drt-side .ch-head h2{order:1; margin:16px 0 12px; font-family:var(--display); font-weight:400; font-size:clamp(30px,3.2vw,40px); line-height:1.12; letter-spacing:-.012em; color:inherit}
#view-retreats .drt-side .ch-head p{order:2; margin:0; font-size:16.5px; line-height:1.6}
#view-retreats .drt-l .ch-head p{color:var(--ink-soft)}
#view-retreats .drt-d .ch-head p{color:rgba(255,255,255,.88)}
#view-retreats .drt-side .ch-head img{order:3; display:block; width:100%; height:auto; min-height:0; aspect-ratio:16/9; object-fit:cover; border-radius:22px; margin:22px 0 18px}
#view-retreats .drt-d .ch-head img{object-position:50% 62%}
#view-retreats .drt-side .ch-btns{order:4; display:block}
#view-retreats .drt-side .btn{width:100%; min-height:54px; gap:10px; border:0; font:600 16px/1.2 var(--body)}
#view-retreats .drt-l .btn{background:var(--ocean); color:#fff}
#view-retreats .drt-l .btn:hover{background:var(--ocean-deep)}
#view-retreats .drt-d .btn{background:var(--seafoam); color:var(--ocean-deep)}
#view-retreats .drt-d .btn:hover{background:#6ec7af}
#view-retreats #rt-corp .offer{grid-template-columns:1fr; column-gap:28px}
#view-retreats #rt-corp .offer li{padding:13px 0 13px 24px; border-bottom:0; border-top:1px solid rgba(22,52,58,.12); font-size:16px; line-height:1.45; color:var(--ink)}
#view-retreats #rt-corp .offer li::before{left:2px; top:calc(13px + .5em); width:9px; height:9px; background:var(--seafoam)}
#view-retreats #rt-corp .fxd-fine{margin:6px 0 0; padding-top:14px; border-top:1px solid rgba(22,52,58,.12); font-size:14px; line-height:1.55; color:var(--ink-soft)}
#view-retreats .drt-fig{margin:30px 0 0; position:relative; border-radius:22px; overflow:hidden}
#view-retreats .drt-fig img{display:block; width:100%; height:auto; aspect-ratio:16/9; object-fit:cover; object-position:50% 62%}
#view-retreats .drt-fig figcaption{position:absolute; left:14px; bottom:14px; padding:8px 14px; border-radius:999px; background:var(--ocean-deep); color:#fff; font:500 14px/1.3 var(--body)}
#view-retreats #rt-corp .stepper{display:block; grid-template-columns:none}
#view-retreats #rt-corp .stepper li{display:flex; gap:16px; align-items:flex-start; padding:14px 0; border-top:1px solid rgba(22,52,58,.12); font-size:16px; line-height:1.5; color:var(--ink)}
#view-retreats #rt-corp .stepper li::before{flex:none; width:30px; height:30px; background:var(--seafoam); color:var(--ocean-deep); font-weight:600; font-size:14px}
#view-retreats #rt-corp .stepper li span{padding-top:3px}
#view-retreats .drt-side .wk-cta{margin-top:22px}
#view-retreats .two-ex{display:grid; grid-template-columns:1fr; gap:14px}
#view-retreats .two-ex > *{position:relative; display:flex; flex-direction:column; justify-content:flex-end; gap:8px; min-height:300px; padding:22px; border:0; border-radius:22px; overflow:hidden; color:#fff; text-decoration:none; background-color:var(--ocean-deep); background-size:cover; background-repeat:no-repeat}
#view-retreats .two-ex > div{background-image:linear-gradient(180deg,rgba(10,44,50,.05) 20%,rgba(10,44,50,.95) 78%), url(/img/rt-1.webp); background-position:center, 50% 40%}
#view-retreats .two-ex > a{background-image:linear-gradient(180deg,rgba(10,44,50,.05) 20%,rgba(10,44,50,.95) 78%), url(/img/soundscape-hero.webp); background-position:center, 72% 50%}
#view-retreats .two-ex b{font-family:var(--display); font-weight:400; font-size:23px; line-height:1.18; letter-spacing:-.01em; color:#fff}
#view-retreats .two-ex span{font-size:14.5px; line-height:1.5; color:rgba(255,255,255,.9)}
#view-retreats .two-ex > a:hover b{text-decoration:underline; text-decoration-color:var(--seafoam); text-underline-offset:4px}
#view-retreats .drt-d .ready{grid-template-columns:1fr; padding:0; gap:0; border:0; border-radius:0; background:none}
#view-retreats .drt-d .ready li{padding:13px 0 13px 26px; border-top:1px solid rgba(255,255,255,.16); font-size:16px; line-height:1.45; color:rgba(255,255,255,.92)}
#view-retreats .drt-d .ready li::before{left:2px; top:calc(13px + .5em); width:9px; height:9px; border:0; border-radius:50%; background:var(--seafoam)}
#view-retreats .drt-d .ready li::after{display:none}
#view-retreats .drt-d .pane-note{margin:6px 0 0; padding-top:16px; border-top:1px solid rgba(255,255,255,.16); font-size:15px; line-height:1.55; color:rgba(255,255,255,.86)}
@media (min-width:480px){ #view-retreats .two-ex{grid-template-columns:1fr 1fr} #view-retreats .two-ex > *{min-height:360px} }
@media (min-width:600px){ #view-retreats .drt-side-in{padding-inline:28px} #view-retreats #rt-corp .offer{grid-template-columns:1fr 1fr} }
@media (min-width:1024px){
  #view-retreats .drt-split{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  #view-retreats .drt-side{padding:84px 0 92px}
  #view-retreats .drt-side-in{max-width:620px}
  #view-retreats .drt-l .drt-side-in{margin:0 0 0 auto; padding:0 50px 0 40px}
  #view-retreats .drt-d .drt-side-in{margin:0 auto 0 0; padding:0 40px 0 50px}
  #view-retreats .drt-side .ch-head p{min-height:4.8em}
  #view-retreats .two-ex > *{min-height:420px}
}

/* ---- A2 a sample three days */
#view-retreats .drt-days{background:var(--sand); padding:54px 0 58px}
#view-retreats .drt-dgrid{display:grid; gap:18px}
#view-retreats .drt-day{display:flex; flex-direction:column; width:100%; max-width:560px; margin:0 auto; border-radius:24px; overflow:hidden; background:var(--shell)}
#view-retreats .drt-day .ph{position:relative; height:210px}
#view-retreats .drt-day .ph img{display:block; width:100%; height:100%; object-fit:cover}
#view-retreats .drt-day .ph span{position:absolute; left:18px; top:18px; padding:8px 16px; border-radius:999px; background:var(--ocean-deep); color:#fff; font:600 12px/1 var(--body); letter-spacing:.2em; text-transform:uppercase}
#view-retreats .drt-day .in{padding:26px 24px 30px}
#view-retreats .drt-day h3{margin:0 0 20px; font-family:var(--display); font-weight:400; font-size:27px; line-height:1.15; letter-spacing:-.01em; color:var(--ink)}
#view-retreats .drt-day ul{position:relative; list-style:none; margin:0; padding:0}
#view-retreats .drt-day ul::before{content:""; position:absolute; left:5px; top:10px; bottom:14px; width:1.4px; background:rgba(12,74,63,.28)}
#view-retreats .drt-day li{position:relative; padding:0 0 18px 30px}
#view-retreats .drt-day li:last-child{padding-bottom:0}
#view-retreats .drt-day li::before{content:""; position:absolute; left:0; top:5px; width:11px; height:11px; border-radius:50%; background:var(--seafoam); box-shadow:0 0 0 4px var(--shell)}
#view-retreats .drt-day li b{display:block; margin-bottom:3px; font:600 12px/1.4 var(--body); letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-retreats .drt-day li span{display:block; font-size:16px; line-height:1.45; color:var(--ink)}
#view-retreats .drt-send{display:grid; gap:18px; margin-top:26px; padding:24px 22px; border:1px solid rgba(22,52,58,.16); border-radius:22px}
#view-retreats .drt-send p{margin:0; font-family:var(--display); font-weight:400; font-size:21px; line-height:1.35; color:var(--ink)}
#view-retreats .drt-days .btn{min-height:54px; padding:0 28px; gap:10px; border:0; background:var(--ocean); color:#fff; font:600 16px/1.2 var(--body); white-space:nowrap}
#view-retreats .drt-days .btn:hover{background:var(--ocean-deep)}
@media (min-width:960px){
  #view-retreats .drt-days{padding:88px 0 92px}
  #view-retreats .drt-dgrid{grid-template-columns:repeat(3,minmax(0,1fr)); gap:24px}
  #view-retreats .drt-day{max-width:none}
  #view-retreats .drt-day .ph{height:230px}
  #view-retreats .drt-day .in{padding:28px 28px 32px}
  #view-retreats .drt-send{grid-template-columns:minmax(0,1fr) auto; align-items:center; gap:40px; margin-top:32px; padding:26px 34px}
  #view-retreats .drt-send p{font-size:24px}
  #view-retreats .drt-days .btn{width:auto}
}

/* ---- the sections kept from the page, in the same look */
#view-retreats .band{margin-top:0}
#view-retreats .band > .wrap{max-width:1240px!important; padding:54px 18px 58px; gap:22px}
#view-retreats .band h2.label{display:block; margin:0; font-family:var(--display); font-weight:400; font-size:clamp(30px,3.6vw,44px); line-height:1.12; letter-spacing:-.012em; text-transform:none; color:var(--ink)}
#view-retreats .band h2.label::after{display:none}
#view-retreats .band.dark h2.label{color:#fff}
#view-retreats #rt-groups{background:var(--shell)}
#view-retreats #rt-groups .dp-ask{margin:0; gap:20px; padding:28px 24px; border-radius:24px; background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover no-repeat}
#view-retreats #rt-groups .ask-t{gap:10px}
#view-retreats #rt-groups .ask-t b{font-size:clamp(24px,2.6vw,30px); line-height:1.18; letter-spacing:-.01em; color:var(--ink)}
#view-retreats #rt-groups .ask-t span{max-width:62ch; font-size:16.5px; line-height:1.6; color:var(--ink-soft)}
#view-retreats #rt-groups .btn{min-height:54px; padding:0 28px; border:0; background:var(--ocean); color:#fff; font:600 16px/1.2 var(--body); white-space:nowrap}
#view-retreats #rt-groups .btn:hover{background:var(--ocean-deep)}
#view-retreats #rt-groups .fxd-note{margin:0; text-align:left; font-size:14.5px; color:var(--ink-soft)}
#view-retreats #rt-reviews{background:var(--ocean) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat}
#view-retreats #rt-reviews .review{border-radius:22px; padding:26px 24px}
#view-retreats #rt-reviews .gal-head{margin-top:-14px}
#view-retreats #rt-reviews .review.big blockquote{font-family:var(--display); font-size:clamp(21px,2.2vw,26px); line-height:1.35; letter-spacing:-.005em}
#view-retreats #rt-reviews .dp-ask{margin-top:6px; padding:22px 24px; border-radius:22px; background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.14)}
#view-retreats #rt-reviews .dp-ask .ask-t b{font-size:22px; color:#fff}
#view-retreats #rt-reviews .dp-ask .ask-t span{font-size:15px; color:rgba(255,255,255,.84)}
#view-retreats #rt-reviews .dp-ask .btn{min-height:52px; padding:0 26px; border:1.4px solid rgba(255,255,255,.75); background:transparent; color:#fff; white-space:nowrap}
#view-retreats #rt-reviews .dp-ask .btn:hover{background:rgba(255,255,255,.1)}
#view-retreats #rt-gallery{background:var(--sand)}
#view-retreats #rt-gallery .shot-card{border-radius:22px}
#view-retreats #rt-more{background:var(--ocean)}
#view-retreats #rt-more .more-img a{border-radius:22px}
#view-retreats #rt-contacts{background:var(--shell)}
#view-retreats #rt-contacts .cc{border-radius:18px; padding:16px 18px}
#view-retreats #rt-contacts .c-map{border-radius:22px}
#view-retreats #rt-reviews .review .src{min-height:44px}
#view-retreats #rt-contacts .c-map-link{display:inline-flex; align-items:center; min-height:44px; padding:0 16px}
#view-retreats #rt-contacts .cm-row a{min-height:44px}
@media (min-width:600px){ #view-retreats .band > .wrap{padding-inline:28px} #view-retreats #rt-groups .dp-ask{padding:34px 36px} }
@media (min-width:1024px){
  #view-retreats .band > .wrap{padding:88px 40px 92px; gap:30px}
  #view-retreats #rt-groups .dp-ask{padding:44px 48px; gap:40px}
  #view-retreats #rt-reviews .review{padding:34px 34px 30px}
  #view-retreats #rt-gallery .gal-row > *{flex-basis:calc((100% - 30px) / 4)}
}

/* ---- A4 for organisers */
#view-retreats .drt-org{background:var(--ocean-deep) url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat; color:#fff; padding:54px 0 58px}
#view-retreats .drt-org-in{display:flex; flex-direction:column}
#view-retreats .drt-org-in > div{display:contents}
#view-retreats .drt-org .drt-eb{order:1} #view-retreats .drt-org .drt-h2{order:2} #view-retreats .drt-org .wts{order:3; margin-top:26px} #view-retreats .drt-org .wk-cta{order:4} #view-retreats .drt-org .fxd-note{order:5}
#view-retreats .drt-org .drt-eb, #view-retreats .drt-org .drt-sub{color:var(--seafoam)}
#view-retreats .drt-org .drt-h2{color:#fff}
#view-retreats .drt-org .drt-sub{margin-top:0}
#view-retreats .drt-org .wts{display:grid; gap:12px}
#view-retreats .drt-org .wt{grid-template-columns:48px 1fr; gap:16px; align-items:center; padding:18px 20px; border-radius:20px; background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.14)}
#view-retreats .drt-org .wt-i{width:48px; height:48px; background:rgba(125,211,188,.18); color:var(--seafoam)}
#view-retreats .drt-org .wt-x{gap:3px}
#view-retreats .drt-org .wt-x b{font-family:var(--display); font-weight:400; font-size:21px; line-height:1.2; color:#fff}
#view-retreats .drt-org .wt-x span{font-size:15px; line-height:1.5; color:rgba(255,255,255,.84)}
#view-retreats #rt-host .offer{grid-template-columns:1fr}
#view-retreats #rt-host .offer li{padding:14px 0 14px 26px; border-bottom:0; border-top:1px solid rgba(255,255,255,.16); font-size:16.5px; line-height:1.45; color:rgba(255,255,255,.94)}
#view-retreats #rt-host .offer li::before{left:2px; top:calc(14px + .5em); width:9px; height:9px; background:var(--seafoam)}
#view-retreats .drt-org .wk-cta{margin-top:28px}
#view-retreats .drt-org .btn{width:100%; min-height:54px; gap:10px; border:0; background:var(--seafoam); color:var(--ocean-deep); font:600 16px/1.2 var(--body)}
#view-retreats .drt-org .btn:hover{background:#6ec7af}
#view-retreats .drt-org .fxd-note{margin:12px 0 0; text-align:left; font-size:14.5px; color:rgba(255,255,255,.82)}
@media (min-width:600px){ #view-retreats .drt-org .btn{width:auto; padding:0 30px} }
@media (min-width:960px){ #view-retreats .drt-org{padding:88px 0 92px} #view-retreats .drt-org-in{display:grid; grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr); gap:72px; align-items:center} #view-retreats .drt-org-in > div{display:block} #view-retreats .drt-org .wts{margin-top:0} }

/* ---- B4 questions */
#view-retreats .drt-faq{background:var(--shell); padding:54px 0 58px}
#view-retreats .drt-fgrid{display:grid; gap:36px}
#view-retreats .drt-faq h3{margin:0 0 14px; font-family:var(--display); font-weight:400; font-size:24px; line-height:1.2; letter-spacing:-.01em; color:var(--ink)}
#view-retreats .drt-faq .faq{display:grid; gap:10px}
#view-retreats .drt-faq .qa{border-radius:18px; background:var(--sand)}
#view-retreats .drt-faq .qa summary{min-height:56px; padding:16px 20px; font-size:16.5px; font-weight:600; line-height:1.35; color:var(--ink); border-radius:18px}
#view-retreats .drt-faq .qa summary:focus-visible{outline:3px solid var(--ocean); outline-offset:2px}
#view-retreats .drt-faq .qa .ans{padding:0 20px 20px}
#view-retreats .drt-faq .qa .ans p{font-size:16px; line-height:1.6}
@media (min-width:960px){ #view-retreats .drt-faq{padding:88px 0 92px} #view-retreats .drt-fgrid{grid-template-columns:1fr 1fr; gap:48px; align-items:start} }
</style>'''

# ---------------------------------------------------------------- new blocks
# dots only where the place is certain in the aerial photo: x %, y %, label, class ("dl" = label on the left on wide screens)
PINS = [(30, 38.5, 'Seven Mile Beach', ''), (46.5, 48.5, 'The Skywalk', 'dl'),
        (49, 64, 'The infinity pool', 'dl'), (33, 79, '32 rooms', '')]
GLINK = ('<a class="drt-g" href="#rt-groups" data-jump="rt-groups" data-ev="retreats-hero-groups">'
         '<span>Coming with family or friends?</span> <b>Group stays</b>' + ARROW + '</a>')


def hero(p):
    pins = ''.join(f'<span class="drt-pin{" " + c if c else ""}" style="left:{x}%;top:{y}%"><i aria-hidden="true"></i><b>{t}</b></span>'
                   for x, y, t, c in PINS)
    return ('<header class="sec-hero" id="drt-hero"><div class="drt-map"><div class="drt-layer">'
            '<img src="/img/place-wide.webp" alt="Negril FootePrints Hotel from above: Seven Mile Beach, the Skywalk, the pool and the rooms" '
            'width="1600" height="1067" decoding="async" fetchpriority="high">' + pins + '</div></div>'
            '<div class="drt-card"><div class="drt-card-in">' + p['eyebrow'] + p['h1'] + p['lede'] + GLINK + p['facts'] + p['cta']
            + '</div></div></header>')


def why(p):
    return ('<section class="drt-why" id="rt-why" aria-labelledby="drt-why-h"><div class="drt-in"><div class="drt-head"><div>'
            '<p class="drt-eb">Why teams choose FootePrints</p>'
            '<h2 class="drt-h2" id="drt-why-h">The whole hotel <em class="drt-u">can be yours</em></h2></div></div>'
            + p['wts_corp'] + '</div></section>')


def split(p):
    corp = ('<section class="drt-side drt-l" id="rt-corp" aria-labelledby="rt-corp-h"><div class="drt-side-in">'
            + p['label_corp'] + p['head_corp']
            + '<h3 class="drt-sub">What we can arrange</h3>' + p['offer_corp'] + p['ai_note']
            + '<figure class="drt-fig"><img src="/img/d-retreats-event-space.webp" alt="The event space, empty: a long bright room with a tiled floor" '
              'width="1600" height="1066" loading="lazy" decoding="async"><figcaption>The event space: 3,300 sq ft</figcaption></figure>'
            + '<h3 class="drt-sub">How it works</h3>' + p['stepper'] + p['cta_corp'] + '</div></section>')
    host = ('<section class="drt-side drt-d" id="rt-host" aria-labelledby="rt-host-h"><div class="drt-side-in">'
            + p['label_host'] + p['head_host']
            + '<h3 class="drt-sub">Partner events at FootePrints</h3>' + p['two_ex']
            + '<h3 class="drt-sub">What we bring</h3>' + p['offer_host']
            + '<h3 class="drt-sub">What to send us</h3>' + p['ready'] + p['partner_dates'] + '</div></section>')
    return '<div class="drt-split">' + corp + host + '</div>'


# A sample three days: only confirmed hours and places (passport: check-in 3 PM, check-out by 12 PM, breakfast 7:30–11 AM and
# lunch at Blushy’s Bar & Grill, dinner 6–10 PM at Gatsby’s Restaurant, Audrey’s Spa 9 AM–5 PM, Saturday bonfire 7 PM)
DAYS = [
    ('Day 1', 'Arrive and settle in', 'd-retreats-pool-skywalk.webp', 'The pool between the suites, with the Skywalk and the sea beyond', '50% 55%',
     [('From 3 PM', 'Check-in'),
      ('Afternoon', 'The beach, right in front of the hotel'),
      ('6 – 10 PM', 'Dinner at Gatsby’s Restaurant')]),
    ('Day 2', 'Work, then switch off', 'd-retreats-boardroom.webp', 'The event space set up for a meeting, with a screen on the wall', '50% 62%',
     [('7:30 – 11 AM', 'Breakfast at Blushy’s Bar &amp; Grill'),
      ('Morning', 'Your session in the event space'),
      ('Midday', 'Lunch at Blushy’s Bar &amp; Grill'),
      ('Afternoon', 'Free time: the beach, or a treatment at Audrey’s Spa, open 9 AM – 5 PM'),
      ('Saturday, 7 PM', 'The bonfire on the beach')]),
    ('Day 3', 'Close and head home', 'd-retreats-sunset-pool.webp', 'The pool and the Skywalk in low sun, with the sea behind', '50% 60%',
     [('7:30 – 11 AM', 'Breakfast at Blushy’s Bar &amp; Grill'),
      ('Morning', 'A closing session in the event space or on the beach'),
      ('By 12 PM', 'Check-out'),
      ('Afterwards', 'Airport transfers to Montego Bay')]),
]


def days():
    cards = ''
    for tag, title, img, alt, pos, rows in DAYS:
        lis = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in rows)
        cards += (f'<article class="drt-day"><div class="ph"><img src="/img/{img}" alt="{alt}" width="1600" height="1067" loading="lazy" '
                  f'decoding="async" style="object-position:{pos}"><span>{tag}</span></div>'
                  f'<div class="in"><h3>{title}</h3><ul>{lis}</ul></div></article>')
    return ('<section class="drt-days" id="rt-days" aria-labelledby="drt-days-h"><div class="drt-in"><div class="drt-head"><div>'
            '<p class="drt-eb">A sample programme</p>'
            '<h2 class="drt-h2" id="drt-days-h">A sample <em class="drt-u">three days</em></h2></div>'
            '<p class="drt-lead">An example of how a team retreat can run, with the hotel’s own hours. Yours is planned with you.</p></div>'
            '<div class="drt-dgrid">' + cards + '</div>'
            '<div class="drt-send"><p>Send us your dates, group size and what the days look like.</p>'
            '<button type="button" class="btn btn-main" data-corp-open data-umami-event="retreats-days-corp">Plan a corporate retreat '
            + ARROW + '</button></div></div></section>')


def organisers(p):
    return ('<section class="drt-org" id="rt-partners" aria-labelledby="drt-org-h"><div class="drt-in drt-org-in"><div>'
            '<p class="drt-eb">For organisers</p>'
            '<h2 class="drt-h2" id="drt-org-h">Who we <em class="drt-u">work with</em></h2>' + p['cta_host'] + p['note_host'] + '</div>'
            '<div class="drt-org-r">' + p['wts_host'] + '</div></div></section>')


def faq(p):
    return ('<section class="drt-faq" id="rt-faq" aria-labelledby="drt-faq-h"><div class="drt-in"><div class="drt-head"><div>'
            '<p class="drt-eb">Good to know</p>'
            '<h2 class="drt-h2" id="drt-faq-h">Questions from planners <em class="drt-u">and organisers</em></h2></div></div>'
            '<div class="drt-fgrid"><div><h3>Questions from planners</h3><div class="faq">' + ''.join(p['faq_corp']) + '</div></div>'
            '<div><h3>Questions from organisers</h3><div class="faq">' + ''.join(p['faq_host']) + '</div></div></div></div></section>')


NAV_IN = ('<a href="#rt-corp" data-jump="rt-corp" data-ev="onpage-retreats-corporate">Corporate</a>'
          '<a href="#rt-host" data-jump="rt-host" data-ev="onpage-retreats-host with us">Host with us</a>'
          '{groups}'
          '<a href="#rt-reviews" data-jump="rt-reviews" data-ev="onpage-retreats-reviews">Reviews</a>'
          '<a href="#rt-gallery" data-jump="rt-gallery" data-ev="onpage-retreats-gallery">Gallery</a>'
          '<a href="#rt-faq" data-jump="rt-faq" data-ev="onpage-retreats-questions">Questions</a>'
          '<a href="#rt-contacts" data-jump="rt-contacts" data-ev="onpage-retreats-contacts">Contacts</a>')

GAL_SWAPS = [
    ('<img src="/img/rt-3.webp" alt="Yoga on Seven Mile Beach"', '<img src="/img/d-retreats-yoga.webp" alt="Yoga on Seven Mile Beach"',
     'gallery: the yoga photo without the drink barrels'),
    ('<img src="/img/place-wide.webp" alt="The hotel from above" loading="lazy" decoding="async"><figcaption>The hotel from above</figcaption>',
     '<img src="/img/d-retreats-skywalk.webp" alt="Guests on the Skywalk lounge, looking out over the sea" loading="lazy" decoding="async"><figcaption>The Skywalk, above the sea</figcaption>',
     'gallery: the aerial photo (now the first screen) gives its place to the Skywalk'),
]


def text_of(h):
    h = re.sub(r'<(script|style)\b.*?</\1>', ' ', h, flags=re.S)
    return [t for t in (re.sub(r'\s+', ' ', x).strip() for x in re.split(r'<[^>]+>', h)) if t]


# ---------------------------------------------------------------- build
def build(h):
    h = re.sub(r'<link id="%s-font"[^>]*>' % SID, '', h)
    h = re.sub(r'<style id="%s-css">.*?</style>' % SID, '', h, flags=re.S)

    a = h.find('<header class="sec-hero"')
    b = h.find('<footer', a)
    if a < 0 or b < a:
        log.append('    !! NOT FOUND: first screen / footer — nothing changed'); return h
    R = h[a:b]
    miss = []

    def one(rx, name, default=None):
        m = re.search(rx, R, flags=re.S)
        if m: return m.group(0)
        if default is None: miss.append(name)
        else: log.append(f'    !! NOT FOUND: {name} (default used)')
        return default

    def pick(rx, must, name):
        for m in re.finditer(rx, R, flags=re.S):
            if must in m.group(0): return m.group(0)
        miss.append(name); return None

    def fxd(name):
        return one(r'<!--fxd:%s-->.*?<!--/fxd:%s-->' % (name, name), 'block ' + name)

    p = {
        'eyebrow': one(r'<span class="eyebrow">.*?</span>', 'eyebrow of the first screen'),
        'h1': one(r'<h1>.*?</h1>', 'title of the first screen'),
        'cta': one(r'<div class="hero-cta">.*?</div><!--/hero-cta-->', 'buttons of the first screen', HERO_CTA),
        'nav': one(r'<nav class="navstrip.*?</nav>', 'navigation strip'),
        'lede': one(r'<p class="lede">.*?</p>', 'intro paragraph'),
        'doors': one(r'<div id="doors" class="doors">.*?</div>', 'three doors'),
        'facts': one(r'<div class="spa-facts facts3">(?:<div>.*?</div>)+</div>', 'three numbers'),
        'label_corp': one(r'<p class="label" id="rt-corp-h">.*?</p>', 'rubric Corporate retreats'),
        'label_host': one(r'<p class="label" id="rt-host-h">.*?</p>', 'rubric Host a retreat with us'),
        'stepper': one(r'<ol class="stepper"[^>]*>.*?</ol>', 'how it works (steps)'),
        'two_ex': one(r'<div class="facts4 two-ex">.*?</a></div>', 'partner events'),
        'ready': one(r'<ul class="ready">.*?</ul>', 'what to send us'),
        'cta_corp': one(r'<div class="wk-cta"><button[^>]*data-corp-open[^>]*>.*?</button></div>', 'button Plan a corporate retreat'),
        'cta_host': one(r'<div class="wk-cta"><button[^>]*data-host-open[^>]*>.*?</button></div>', 'button Propose a retreat'),
        'ai_note': fxd('rt-ai-note'), 'partner_dates': fxd('rt-partner-dates'), 'note_host': fxd('rt-note-host'),
        'groups': fxd('rt-groups'), 'nav_groups': fxd('rt-nav-groups'),
        'reviews': one(r'<section class="band dark" id="rt-reviews".*?</section>', 'reviews'),
        'gallery': one(r'<section class="band gallery light-gal" id="rt-gallery".*?</section>', 'gallery'),
        'more': one(r'<section class="band dark" id="rt-more".*?</section>', 'Make more of it'),
        'contacts': one(r'<section class="band" id="rt-contacts".*?</section>', 'contacts'),
    }
    HEAD = r'<div class="ch-head"><img[^>]*><div class="ch-t"><h2>.*?</h2><p>.*?</p><div class="ch-btns">.*?</div></div></div>'
    WTS = r'<div class="wts">(?:<div class="wt">.*?</span></span></div>)+</div>'
    p['head_corp'] = pick(HEAD, 'data-corp-open', 'corporate card')
    p['head_host'] = pick(HEAD, 'data-host-open', 'organisers’ card')
    p['wts_corp'] = pick(WTS, '<b>The whole hotel</b>', 'four tiles (why teams choose FootePrints)')
    p['wts_host'] = pick(WTS, '<b>Wellness and yoga leaders</b>', 'three tiles (who we work with)')
    p['offer_corp'] = pick(r'<ul class="offer">.*?</ul>', 'Rooms together', 'what we can arrange')
    p['offer_host'] = pick(r'<ul class="offer">.*?</ul>', 'A beachfront home base', 'what we bring')
    p['faq_corp'] = re.findall(r'<details class="qa" data-umami-event="rt-corp-faq-\d+">.*?</details>', R, flags=re.S)
    p['faq_host'] = re.findall(r'<details class="qa" data-umami-event="rt-host-faq-\d+">.*?</details>', R, flags=re.S)
    if len(p['faq_corp']) != 6: miss.append(f"planners' questions (found {len(p['faq_corp'])}, expected 6)")
    if len(p['faq_host']) != 4: miss.append(f"organisers' questions (found {len(p['faq_host'])}, expected 4)")
    if miss:
        for x in miss: log.append(f'    !! NOT FOUND: {x}')
        log.append('    !! the page is not as expected — nothing changed'); return h

    # the organisers' photo: the same session, cut so that the drink barrels and bins are out of the frame
    old_img, new_img = '<img src="/img/rt-3.webp" alt="A yoga session on Seven Mile Beach"', '<img src="/img/d-retreats-yoga.webp" alt="A yoga session on Seven Mile Beach"'
    if old_img in p['head_host']:
        p['head_host'] = p['head_host'].replace(old_img, new_img); log.append('    organisers’ photo: cut without the barrels')
    elif new_img not in p['head_host']:
        log.append('    !! NOT FOUND: organisers’ photo')
    for old, new, name in GAL_SWAPS:
        if old in p['gallery']:
            p['gallery'] = p['gallery'].replace(old, new); log.append('    ' + name)
        elif new not in p['gallery']:
            log.append(f'    !! NOT FOUND: {name}')
    # navigation on the page: the same links + Questions
    nav = re.sub(r'(<div class="op-in">).*?(</div>)', lambda m: m.group(1) + NAV_IN.replace('{groups}', p['nav_groups']) + m.group(2),
                 p['nav'], count=1, flags=re.S)
    if nav == p['nav'] and 'data-jump="rt-faq"' not in nav:
        log.append('    !! NOT FOUND: links of the page in the navigation strip')

    new = (hero(p) + nav + '\n'
           + '<div class="drt-doors"><div class="drt-in">' + p['doors'] + '</div></div>\n'
           + why(p) + '\n' + split(p) + '\n' + days() + '\n'
           + p['groups'] + p['reviews'] + p['gallery'] + '\n'
           + organisers(p) + '\n' + faq(p) + '\n' + p['more'] + p['contacts'])

    # nothing may be lost: every piece of text of the old part must be in the new part
    gone_ok = {'A group session on mats on the beach', 'The hotel from above', '6', '4'}
    have = ' '.join(text_of(new))
    for t in text_of(R):
        if t not in have and t not in gone_ok:
            log.append(f'    !! TEXT NOT CARRIED OVER: {t[:90]}')
    for attr in sorted(set(re.findall(r'data-umami-event="[^"]*"|data-ev="[^"]*"|href="[^"#][^"]*"', R))):
        if attr not in new:
            log.append(f'    !! LINK OR EVENT NOT CARRIED OVER: {attr}')

    log.append('    first screen: the hotel from above with dots and the dark card' if 'id="drt-hero"' not in R else '    first screen: already (rebuilt)')
    log.append('    blocks: doors, why (4 tiles), two halves, a sample three days, group stays, reviews, gallery, organisers, questions, more, contacts')
    h = h[:a] + new + h[b:]

    # the picture for link previews: the hotel from above instead of the old first-screen photo
    og_old, og_new = 'content="https://negrilfooteprints.com/img/tile-retreats-hd.webp"', 'content="https://negrilfooteprints.com/img/place-wide.webp"'
    if og_old in h:
        h = h.replace(og_old, og_new); log.append('    og:image: the hotel from above')
    elif og_new not in h:
        log.append('    !! NOT FOUND: og:image')

    for f in IMAGES:
        if not (ROOT / 'img' / f).exists():
            log.append(f'    !! NOT FOUND: image public/img/{f}')
    if '</head>' in h:
        h = h.replace('</head>', FONT + CSS + '</head>', 1)
    else:
        log.append('    !! NOT FOUND: </head>')
    return h


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('retreats')
    new = build(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8'); log.append('    written')
    else:
        log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
