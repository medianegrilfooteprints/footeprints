#!/usr/bin/env python3
"""design_soundscape.py — the chosen design of the Soundscape page (choice file 16–17 Dec 2026, item 8).

Soundscape keeps its own identity (dusk brown, cream, peach, Souvenir, its own logo).
Blocks, top to bottom:
  B1 first screen without the round date badge: all text and the date on the left,
     on the right the REAL early-list form (same fields as #ss-form in the sheet; it hands its values
     to #ss-form and lets the site's own handler validate and send, then mirrors the result)
  C2 strip "Hosted together by" Soundscape × Negril FootePrints Hotel
  A2 what it is: the large paragraph + poster card (when / where / tickets)
  B2 one day: four arches on the sun's arc (id ss-exp, the page's own four parts of the experience)
  C3 two tickets: Stay + Access Package and Access Pass (id ss-passes) + how the early list works
  B3 finale: early list
Polish pass (17 Dec): the whole page in the Soundscape palette, cream / dusk / peach alternating:
  the gallery moves up between the sun's arc and the two tickets (peach band, six photos);
  FAQ + Doctor Bird (cream, heading left, questions right), Make more of it (dusk), contacts (cream, map beside the cards);
  the first screen is tighter (the small print under the button opens on tap), so it fits a 900 px-high laptop screen.
  Their content is the page's own (photos, questions, links, contacts are kept as they are); then footer and the sheet.
No urgency phrases ("Limited places", "Places are limited") anywhere on the page.

Run order: ... audit_fixes.py -> fix_*.py -> fix_sitewide.py -> design_soundscape.py -> menu_sync.py
Usage: python3 build/design_soundscape.py      (touches only public/soundscape/index.html; re-runnable)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'soundscape' / 'index.html'
SID = 'design_soundscape'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
SUN = '<svg class="ssd-sun" aria-hidden="true"><use href="#ssd-i-sun"/></svg>'

CSS = r'''<style id="design_soundscape-css">
/* design_soundscape.py — Soundscape page, chosen design (B1 + form, C2, A2, B2, C3, B3) */
#view-soundscape .ssd-w{max-width:1180px; margin:0 auto; padding-inline:28px}
#view-soundscape .ssd-sprite{position:absolute; width:0; height:0; overflow:hidden}
#view-soundscape .ssd-eb{margin:0; font:600 12px/1.4 var(--body); letter-spacing:.3em; text-transform:uppercase; color:var(--clay)}
#view-soundscape .ssd-dark .ssd-eb{color:var(--peach)}
#view-soundscape .ssd-h2{margin:0; font:700 clamp(30px,3.7vw,44px)/1.1 var(--ss-head); letter-spacing:0; color:var(--dusk)}
#view-soundscape .ssd-h2 i{font-weight:400; font-style:italic; color:var(--clay)}
#view-soundscape .ssd-dark .ssd-h2{color:var(--sand)}
#view-soundscape .ssd-dark .ssd-h2 i{color:var(--peach)}
#view-soundscape .ssd-btn{display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:56px; padding:0 30px; border:0; border-radius:18px; background:var(--peach); color:var(--dusk); font:600 16px/1.1 var(--body); text-decoration:none; cursor:pointer; transition:transform .2s ease, background .2s ease}
#view-soundscape .ssd-btn:hover{transform:translateY(-2px); background:#f9d2a9}
#view-soundscape .ssd-btn.dark{background:var(--dusk); color:var(--sand)}
#view-soundscape .ssd-btn.dark:hover{background:var(--dusk-3)}
#view-soundscape .ssd-btn[disabled]{opacity:.7; cursor:default; transform:none}
#view-soundscape .ssd-btn:focus-visible, #view-soundscape .ssd-jump:focus-visible{outline:3px solid var(--clay); outline-offset:3px}
#view-soundscape .ssd-dark .ssd-btn:focus-visible, #view-soundscape .ssd-hero .ssd-jump:focus-visible{outline-color:var(--sand)}
#view-soundscape .ssd-vh{position:absolute; width:1px; height:1px; margin:-1px; padding:0; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; border:0}
#view-soundscape .ssd-sun{display:block; width:56px; height:57px; fill:currentColor; color:var(--peach)}

/* B1 first screen: text and date on the left, the early-list form on the right */
#view-soundscape .ssd-hero{position:relative; overflow:hidden; isolation:isolate; background:var(--dusk); color:var(--sand)}
#view-soundscape .ssd-hero-bg{position:absolute; inset:0; z-index:-2; display:block}
#view-soundscape .ssd-hero-bg img{width:100%; height:100%; object-fit:cover; object-position:50% 62%; display:block}
#view-soundscape .ssd-hero::before{content:""; position:absolute; inset:0; z-index:-1; background:linear-gradient(90deg, rgba(42,16,6,.88) 0%, rgba(56,22,8,.62) 40%, rgba(56,22,8,.16) 72%, rgba(56,22,8,.30) 100%), linear-gradient(180deg, rgba(42,16,6,.5), rgba(42,16,6,0) 24%)}
#view-soundscape .ssd-hero-in{display:grid; grid-template-columns:minmax(0,1fr) minmax(0,500px); gap:64px; align-items:center; padding-block:28px 32px; min-height:min(760px, calc(100svh - 58px))}
#view-soundscape .ssd-hero .ss-kick{color:var(--peach); margin-bottom:20px}
#view-soundscape .ssd-hero h1{margin:0; font-family:var(--ss-head); font-weight:700; font-size:clamp(40px,4.3vw,60px); line-height:1.04; letter-spacing:-.01em; color:var(--sand)}
#view-soundscape .ssd-hero h1 i{display:block; font-weight:400; font-style:italic; font-size:.72em; letter-spacing:0; color:var(--peach); margin-top:.16em; line-height:1.12}
#view-soundscape .ssd-when{display:flex; flex-wrap:wrap; gap:22px 40px; margin-top:34px; padding-top:26px; border-top:1px solid rgba(251,247,225,.42); max-width:620px}
#view-soundscape .ssd-when span{display:block; font:600 11.5px/1.3 var(--body); letter-spacing:.26em; text-transform:uppercase; color:var(--peach)}
#view-soundscape .ssd-when b{display:block; margin-top:8px; font:400 clamp(22px,2.1vw,28px)/1.15 var(--ss-head); color:var(--sand)}
#view-soundscape .ssd-when b i{font-style:italic}
#view-soundscape .ssd-nj{margin:30px 0 0; font:600 12px/1 var(--body); letter-spacing:.32em; text-transform:uppercase; color:rgba(251,247,225,.9)}
#view-soundscape .ssd-jump{display:none}

#view-soundscape .ssd-card{background:var(--sand); color:var(--dusk); border-radius:28px; padding:24px 30px 16px; box-shadow:0 24px 60px rgba(20,6,2,.38); scroll-margin-top:76px}
#view-soundscape .ssd-card h2{margin:0; font:700 clamp(27px,2.5vw,32px)/1.1 var(--ss-head); color:var(--dusk)}
#view-soundscape .ssd-form{display:grid; gap:10px}
#view-soundscape .ssd-form[hidden], #view-soundscape .ssd-done[hidden]{display:none}
#view-soundscape .ssd-note{margin:-2px 0 0; font-size:14.5px; line-height:1.45; color:rgba(56,22,8,.82)}
#view-soundscape .ssd-fs{border:0; margin:0; padding:0; min-width:0}
#view-soundscape .ssd-form legend, #view-soundscape .ssd-form label.ssd-f{display:block; padding:0; font:600 11px/1.3 var(--body); letter-spacing:.12em; text-transform:uppercase; color:var(--clay)}
#view-soundscape .ssd-form label.ssd-f{display:flex; flex-direction:column; justify-content:flex-end}
#view-soundscape .ssd-form legend{margin-bottom:7px; letter-spacing:.18em}
#view-soundscape .ssd-form label.ssd-f i{font-style:normal; letter-spacing:.06em; text-transform:none; font-weight:500; color:rgba(56,22,8,.66)}
#view-soundscape .ssd-form input[type=text], #view-soundscape .ssd-form input[type=email], #view-soundscape .ssd-form input[type=tel], #view-soundscape .ssd-form select{display:block; width:100%; height:46px; margin-top:6px; padding:0 14px; border:1.5px solid rgba(56,22,8,.25); border-radius:14px; background:#fffdf6; color:var(--dusk); font:400 16px/1.2 var(--body); letter-spacing:0; text-transform:none; box-sizing:border-box}
#view-soundscape .ssd-form select{-webkit-appearance:none; appearance:none; padding-right:38px; background:#fffdf6 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 8'%3E%3Cpath d='M1 1.5l5 5 5-5' fill='none' stroke='%23381608' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") right 14px center/12px 8px no-repeat}
#view-soundscape .ssd-form input:focus, #view-soundscape .ssd-form select:focus{outline:none; border-color:var(--dusk); box-shadow:0 0 0 3px rgba(246,195,145,.6)}
#view-soundscape .ssd-form input.bad{border-color:#b3371f}
#view-soundscape .ssd-two{display:grid; grid-template-columns:1fr 1fr; gap:10px 12px}
#view-soundscape .ssd-opt{display:grid; grid-template-columns:1fr 1fr; gap:10px}
#view-soundscape .ssd-opt label{position:relative; display:block; cursor:pointer}
#view-soundscape .ssd-opt input{position:absolute; opacity:0; width:1px; height:1px}
#view-soundscape .ssd-opt span{display:block; height:100%; padding:10px 14px; border:1.5px solid rgba(56,22,8,.25); border-radius:14px; background:#fffdf6; font-size:13.5px; line-height:1.35; color:rgba(56,22,8,.8); box-sizing:border-box}
#view-soundscape .ssd-opt b{display:block; margin-bottom:3px; font:400 17.5px/1.2 var(--ss-head); color:var(--dusk)}
#view-soundscape .ssd-opt i{font-style:normal}
#view-soundscape .ssd-opt label:nth-child(3){grid-column:1 / -1}
#view-soundscape .ssd-opt label:nth-child(3) span{display:flex; flex-wrap:wrap; align-items:baseline; gap:2px 10px; min-height:44px; padding-block:8px}
#view-soundscape .ssd-opt label:nth-child(3) b{margin:0}
#view-soundscape .ssd-opt input:checked + span{border-color:var(--dusk); background:var(--peach); color:var(--dusk)}
#view-soundscape .ssd-opt input:focus-visible + span{box-shadow:0 0 0 3px rgba(154,74,28,.55)}
#view-soundscape .ssd-ck{display:grid; grid-template-columns:22px 1fr; gap:10px; align-items:start; font-size:14px; line-height:1.45; color:rgba(56,22,8,.86); cursor:pointer; min-height:44px}
#view-soundscape .ssd-ck input{width:20px; height:20px; margin:1px 0 0; accent-color:#9a4a1c}
html.ssd-form-in #view-soundscape .bar{transform:translateY(110%)!important}
#view-soundscape .ssd-hp{position:absolute; left:-9999px; width:1px; height:1px; opacity:0}
#view-soundscape .ssd-form .form-err{border-radius:12px}
#view-soundscape .ssd-form .ssd-btn{width:100%}
#view-soundscape .ssd-fine{margin:2px 0 0; font-size:14px; line-height:1.4; font-weight:500; color:rgba(56,22,8,.82); text-align:center}
#view-soundscape .ssd-priv{margin-top:-6px; text-align:center; font-size:13px; line-height:1.5; color:rgba(56,22,8,.78)}
#view-soundscape .ssd-priv summary{display:inline-flex; align-items:center; gap:7px; min-height:32px; padding:0 8px; list-style:none; cursor:pointer; font-weight:600; color:var(--clay); text-decoration:underline; text-decoration-color:rgba(154,74,28,.45); text-underline-offset:3px; border-radius:8px}
#view-soundscape .ssd-priv summary::-webkit-details-marker{display:none}
#view-soundscape .ssd-priv summary::after{content:""; width:6px; height:6px; margin-top:-3px; border-right:1.6px solid currentColor; border-bottom:1.6px solid currentColor; transform:rotate(45deg); transition:transform .2s ease}
#view-soundscape .ssd-priv[open] summary::after{transform:rotate(-135deg); margin-top:3px}
#view-soundscape .ssd-priv summary:focus-visible{outline:3px solid var(--clay); outline-offset:2px}
#view-soundscape .ssd-priv p{margin:2px 0 8px; text-align:center}
#view-soundscape .ssd-done{display:grid; justify-items:center; align-content:center; gap:14px; box-sizing:border-box; text-align:center; padding:44px 6px 40px; outline:none}
#view-soundscape .ssd-done .ssd-sun{width:72px; height:73px; color:var(--clay)}
#view-soundscape .ssd-done p{margin:0; font-size:16.5px; line-height:1.55; color:rgba(56,22,8,.86); max-width:32ch}

/* C2 hosted together by */
#view-soundscape .ssd-host{background:var(--dusk); color:var(--peach); border-top:1px solid rgba(246,195,145,.25)}
#view-soundscape .ssd-host-in{display:flex; flex-wrap:wrap; justify-content:center; align-items:center; gap:16px 30px; padding-block:24px; font:600 11.5px/1.3 var(--body); letter-spacing:.28em; text-transform:uppercase}
#view-soundscape .ssd-co{display:flex; align-items:center; gap:24px; color:var(--sand)}
#view-soundscape .ssd-co svg{display:block; height:30px; width:120px; fill:currentColor}
#view-soundscape .ssd-co i{font:400 22px/1 var(--ss-head); font-style:normal; opacity:.7}
#view-soundscape .ssd-co img{display:block; height:38px; width:auto}

/* A2 what it is */
#view-soundscape .ssd-about{background:var(--sand); color:var(--dusk); padding-block:92px 88px}
#view-soundscape .ssd-about-g{display:grid; grid-template-columns:minmax(0,1fr) minmax(0,460px); gap:76px; align-items:center}
#view-soundscape .ssd-big{margin:0; font:400 clamp(25px,2.7vw,34px)/1.28 var(--ss-head); color:var(--dusk); max-width:22em}
#view-soundscape .ssd-about-t p.ssd-sub{margin:22px 0 0; font-size:18px; line-height:1.6; color:#5a3320; max-width:34em}
#view-soundscape .ssd-about .ssd-btn{margin-top:30px}
#view-soundscape .ssd-poster{position:relative; background:var(--dusk); color:var(--sand); border-radius:28px; padding:42px 40px 30px; text-align:center}
#view-soundscape .ssd-poster::after{content:""; position:absolute; inset:12px; border:1px solid rgba(246,195,145,.45); border-radius:20px; pointer-events:none}
#view-soundscape .ssd-poster .ssd-lp{display:block; width:186px; height:118px; margin:0 auto; fill:currentColor}
#view-soundscape .ssd-poster .ssd-x{margin:12px 0 14px; font:400 italic 21px/1.2 var(--ss-head); color:var(--peach)}
#view-soundscape .ssd-poster img{display:block; height:76px; width:auto; margin:0 auto}
#view-soundscape .ssd-rows{margin:28px 0 0; text-align:left; border-top:1px solid rgba(246,195,145,.35)}
#view-soundscape .ssd-rows div{display:grid; grid-template-columns:92px 1fr; gap:6px; padding:13px 4px; border-bottom:1px solid rgba(246,195,145,.35); align-items:baseline}
#view-soundscape .ssd-rows div:last-child{border-bottom:0}
#view-soundscape .ssd-rows dt{font:600 11px/1.3 var(--body); letter-spacing:.24em; text-transform:uppercase; color:var(--peach)}
#view-soundscape .ssd-rows dd{margin:0; font-size:15.5px; line-height:1.45; color:var(--sand)}

/* B2 one day: four arches on the sun's arc */
#view-soundscape .ssd-day{position:relative; overflow:hidden; background:var(--dusk); color:var(--sand); padding-block:92px 88px}
#view-soundscape .ssd-day-head{text-align:center}
#view-soundscape .ssd-day .ss-pillars{margin:16px 0 0; font-size:clamp(32px,4.2vw,54px)}
#view-soundscape .ssd-day-lede{margin:20px auto 0; max-width:56ch; font-size:17px; line-height:1.6; color:rgba(251,247,225,.86)}
#view-soundscape .ssd-sky{position:relative; display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); column-gap:2.6%; align-items:start; margin-top:54px}
#view-soundscape .ssd-arc{position:absolute; left:0; top:0; width:100%; height:320px; overflow:visible; pointer-events:none}
#view-soundscape .ssd-arc path{fill:none; stroke:rgba(246,195,145,.75); stroke-width:1.6; stroke-dasharray:1 9; stroke-linecap:round; vector-effect:non-scaling-stroke}
#view-soundscape .ssd-hz{position:absolute; left:0; right:0; top:200px; border-top:1px dashed rgba(246,195,145,.38); pointer-events:none}
#view-soundscape .ssd-hz span{position:absolute; right:0; top:-24px; font:600 11px/1 var(--body); letter-spacing:.26em; text-transform:uppercase; color:rgba(246,195,145,.8)}
#view-soundscape .ssd-ph{position:relative; margin-top:var(--y,0px)}
#view-soundscape .ssd-dot{display:block; width:24px; height:24px; margin:8px auto 34px; border-radius:50%; background:var(--peach); box-shadow:0 0 0 9px rgba(246,195,145,.22)}
#view-soundscape .ssd-ph.night .ssd-dot{background:var(--dusk); box-shadow:inset 0 0 0 2px var(--peach)}
#view-soundscape .ssd-arch{border-radius:999px 999px 20px 20px; overflow:hidden; aspect-ratio:250 / 330; background:var(--dusk-3)}
#view-soundscape .ssd-arch img{display:block; width:100%; height:100%; object-fit:cover; filter:sepia(.12) saturate(.97)}
#view-soundscape .ssd-ph .ssd-t{display:block; margin-top:20px; font:600 11.5px/1.3 var(--body); letter-spacing:.26em; text-transform:uppercase; color:var(--peach)}
#view-soundscape .ssd-ph h3{margin:8px 0; font:700 clamp(22px,2vw,26px)/1.12 var(--ss-head); color:var(--sand)}
#view-soundscape .ssd-ph p{margin:0; font-size:16px; line-height:1.5; color:rgba(251,247,225,.84)}

/* C3 two tickets */
#view-soundscape .ssd-ways{background:var(--sand); color:var(--dusk); padding-block:92px 92px}
#view-soundscape .ssd-ways .ssd-h2{margin-bottom:40px}
#view-soundscape .ssd-tk{display:grid; grid-template-columns:1fr 1fr; gap:26px}
#view-soundscape .ssd-tw{filter:drop-shadow(0 14px 26px rgba(56,22,8,.16)); display:grid}
#view-soundscape .ssd-ticket{--stub:150px; display:grid; grid-template-columns:minmax(0,1fr) var(--stub); min-height:320px; background:#fffdf6; border-radius:24px; overflow:hidden;
  -webkit-mask:radial-gradient(circle 14px at calc(100% - var(--stub)) 0, transparent 97%, #000) top/100% 51% no-repeat, radial-gradient(circle 14px at calc(100% - var(--stub)) 100%, transparent 97%, #000) bottom/100% 51% no-repeat;
  mask:radial-gradient(circle 14px at calc(100% - var(--stub)) 0, transparent 97%, #000) top/100% 51% no-repeat, radial-gradient(circle 14px at calc(100% - var(--stub)) 100%, transparent 97%, #000) bottom/100% 51% no-repeat}
#view-soundscape .ssd-t-m{padding:34px 32px 30px}
#view-soundscape .ssd-t-m h3{margin:0; font:700 clamp(25px,2.5vw,30px)/1.1 var(--ss-head); color:var(--dusk)}
#view-soundscape .ssd-for{margin:8px 0 0; font-size:14.5px; font-weight:600; color:var(--clay)}
#view-soundscape .ssd-ticket .checks{margin-top:18px; gap:11px}
#view-soundscape .ssd-ticket .checks li{font-size:16.5px; line-height:1.45; color:var(--dusk)}
#view-soundscape .ssd-ticket .checks li::before{flex-basis:20px; height:20px; margin-top:2px}
#view-soundscape .ssd-t-s{display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px; text-align:center; background:var(--dusk); color:var(--sand); border-left:2px dashed rgba(246,195,145,.6); padding:18px 10px}
#view-soundscape .ssd-t-s .ssd-sun{width:60px; height:61px; margin-bottom:10px}
#view-soundscape .ssd-t-s b{font:400 26px/1.12 var(--ss-head)}
#view-soundscape .ssd-t-s span{font:600 11px/1.2 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--peach)}
#view-soundscape .ssd-pn{margin:26px 0 0; font-size:16px; color:#6b452f}
#view-soundscape .ssd-how{margin-top:52px; padding-top:40px; border-top:1px solid rgba(56,22,8,.18)}
#view-soundscape .ssd-how h3{margin:0 0 24px; font:600 12px/1.4 var(--body); letter-spacing:.3em; text-transform:uppercase; color:var(--clay)}
#view-soundscape .ssd-how ol{list-style:none; margin:0; padding:0; display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:22px 26px; counter-reset:ssd}
#view-soundscape .ssd-how li{counter-increment:ssd; display:grid; grid-template-columns:44px 1fr; gap:16px; align-items:start; font-size:17px; line-height:1.5; color:var(--dusk)}
#view-soundscape .ssd-how li::before{content:counter(ssd); width:44px; height:44px; border-radius:50%; display:grid; place-items:center; background:var(--peach); color:var(--dusk); font:700 20px/1 var(--ss-head)}
#view-soundscape .ssd-how li span{padding-top:8px}

/* B3 finale: early list */
#view-soundscape .ssd-end{position:relative; overflow:hidden; isolation:isolate; background:var(--dusk-2); color:var(--sand); padding-block:76px 80px}
#view-soundscape .ssd-end > .ssd-sun{position:absolute; right:-70px; bottom:-110px; width:340px; height:345px; color:rgba(246,195,145,.09); z-index:-1}
#view-soundscape .ssd-end-g{display:flex; justify-content:space-between; align-items:center; gap:36px 48px}
#view-soundscape .ssd-end h2{margin:0; font:400 clamp(24px,2.5vw,31px)/1.26 var(--ss-head); color:var(--sand); max-width:22em}
#view-soundscape .ssd-end p{margin:12px 0 0; font-size:15.5px; color:rgba(251,247,225,.78)}
#view-soundscape .ssd-end .ssd-btn{flex:none}

/* ---- polish pass: gallery, FAQ, Make more of it, contacts in the Soundscape palette */
#view-soundscape .ssd-gal{background:var(--peach); color:var(--dusk); padding-block:80px 84px; overflow:hidden}
#view-soundscape .ssd-gal .gal-head{display:flex; align-items:flex-end; justify-content:space-between; gap:20px; margin-bottom:34px}
#view-soundscape .ssd-gal .ssd-h2 i{color:var(--dusk-3)}
#view-soundscape .ssd-gal .gal-head .count{font:600 12px/1 var(--body); letter-spacing:.2em; color:var(--dusk); padding-bottom:8px}
#view-soundscape .ssd-gal .gal-row{display:grid; grid-template-columns:repeat(6, minmax(0,1fr)); gap:16px; overflow:visible; margin:0; padding:0; align-items:start}
#view-soundscape .ssd-gal .shot-card{margin:0; border-radius:0; overflow:visible; min-width:0}
#view-soundscape .ssd-gal .shot-card::after{display:none}
#view-soundscape .ssd-gal .shot-card:nth-child(even){margin-top:34px}
#view-soundscape .ssd-gal .shot-card img{display:block; width:100%; height:auto; aspect-ratio:3 / 4; object-fit:cover; border-radius:999px 999px 18px 18px; filter:sepia(.14) saturate(.97)}
#view-soundscape .ssd-gal .shot-card figcaption{position:static; padding:12px 2px 0; font:400 italic 16px/1.3 var(--ss-head); color:var(--dusk)}
#view-soundscape .ssd-faq{background:var(--sand); color:var(--dusk); padding-block:88px 92px}
#view-soundscape .ssd-faq-g{display:grid; grid-template-columns:minmax(0,360px) minmax(0,1fr); gap:72px; align-items:start}
#view-soundscape .ssd-faq-h{position:sticky; top:92px}
#view-soundscape .ssd-faq-h .ssd-h2{margin-top:14px}
#view-soundscape .ssd-faq .faq{display:grid; gap:10px; max-width:none; min-width:0}
#view-soundscape .ssd-faq .qa{background:var(--shore); border:1px solid rgba(56,22,8,.14); border-radius:18px}
#view-soundscape .ssd-faq .qa summary{min-height:62px; box-sizing:border-box; padding:18px 24px; font-size:17.5px; line-height:1.35; color:var(--dusk)}
#view-soundscape .ssd-faq .qa summary:focus-visible{outline:3px solid var(--clay); outline-offset:2px; border-radius:18px}
#view-soundscape .ssd-faq .qa .ans{padding:0 24px 22px}
#view-soundscape .ssd-faq .qa .ans p{font-size:16px; line-height:1.6; max-width:62ch}
#view-soundscape .ssd-faq .bird-door{display:grid; gap:14px; justify-items:start; margin:28px 0 0; padding:22px 22px 24px; border-radius:20px; background:var(--peach)}
#view-soundscape .ssd-faq .bird-door span{font:400 19px/1.35 var(--ss-head); color:var(--dusk)}
#view-soundscape .ssd-faq .bird-door .btn{width:auto; min-height:48px; padding:0 24px; border:0; border-radius:16px; background:var(--dusk); color:var(--sand); font:600 15.5px/1.1 var(--body)}
#view-soundscape .ssd-faq .bird-door .btn:hover{background:var(--dusk-3)}
#view-soundscape .ssd-faq .bird-door .btn:focus-visible{outline:3px solid var(--clay); outline-offset:3px}
#view-soundscape .ssd-more{position:relative; overflow:hidden; isolation:isolate; background:var(--dusk); color:var(--sand); padding-block:84px 88px}
#view-soundscape .ssd-more > .ssd-sun{position:absolute; left:-90px; top:-120px; width:340px; height:345px; color:rgba(246,195,145,.08); z-index:-1}
#view-soundscape .ssd-more .ssd-h2{margin:14px 0 36px}
#view-soundscape .ssd-more .more-img{display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:22px}
#view-soundscape .ssd-more .more-img a{display:grid; grid-template-columns:minmax(0,1fr); grid-template-rows:auto 1fr; background:var(--dusk-3); border-radius:24px; overflow:hidden; color:var(--sand); text-decoration:none; transition:transform .2s ease, background .2s ease}
#view-soundscape .ssd-more .more-img a:hover{transform:translateY(-3px); background:#57291a}
#view-soundscape .ssd-more .more-img a:focus-visible{outline:3px solid var(--sand); outline-offset:3px}
#view-soundscape .ssd-more .more-img img{display:block; width:100%; height:auto; min-height:0; aspect-ratio:4 / 3; object-fit:cover}
#view-soundscape .ssd-more .more-img .mi-t{display:grid; gap:6px; align-content:start; padding:22px 24px 26px}
#view-soundscape .ssd-more .more-img .t{font:400 25px/1.15 var(--ss-head); color:var(--sand)}
#view-soundscape .ssd-more .more-img .t svg{color:var(--peach); margin-left:4px}
#view-soundscape .ssd-more .more-img .m{font-size:15.5px; line-height:1.45; color:rgba(251,247,225,.82)}
#view-soundscape .ssd-ct{background:var(--sand); color:var(--dusk); padding-block:88px 96px}
#view-soundscape .ssd-ct .ssd-h2{margin:14px 0 36px}
#view-soundscape .ssd-ct-g{display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:22px; align-items:stretch}
#view-soundscape .ssd-ct-l{display:grid; gap:16px; align-content:start; min-width:0}
#view-soundscape .ssd-ct .cgrid.dpc{grid-template-columns:1fr 1fr; gap:12px}
#view-soundscape .ssd-ct .cgrid.dpc .cc.wide, #view-soundscape .ssd-ct .cgrid.dpc .cc.addr{grid-column:1 / -1}
#view-soundscape .ssd-ct .cc{gap:6px; padding:18px 20px; border-radius:18px; background:var(--shore); border:1px solid rgba(56,22,8,.14)}
#view-soundscape .ssd-ct .cc .k{font:600 11.5px/1.3 var(--body); letter-spacing:.16em; text-transform:uppercase; color:var(--clay)}
#view-soundscape .ssd-ct .cc .k svg{color:var(--clay)}
#view-soundscape .ssd-ct .cc b{font-size:17.5px; color:var(--dusk)}
#view-soundscape .ssd-ct .cc:focus-visible, #view-soundscape .ssd-ct .cm-row a:focus-visible, #view-soundscape .ssd-ct .c-map-link:focus-visible{outline:3px solid var(--clay); outline-offset:2px}
#view-soundscape .ssd-ct .c-more{gap:10px; margin:6px 0 0}
#view-soundscape .ssd-ct .cm-l{font-size:14px; color:rgba(56,22,8,.78)}
#view-soundscape .ssd-ct .cm-l b{color:var(--dusk)}
#view-soundscape .ssd-ct .cm-row{gap:10px}
#view-soundscape .ssd-ct .cm-row a{min-height:48px; box-sizing:border-box; padding:10px 6px; font-size:14.5px; border-radius:16px; color:var(--dusk)}
#view-soundscape .ssd-ct .cm-row a::before{background:var(--clay)}
#view-soundscape .ssd-ct .c-map{margin:0; min-height:340px; border-radius:22px}
#view-soundscape .ssd-ct .c-map iframe{height:100%; min-height:340px; filter:sepia(.12)}
#view-soundscape .ssd-ct .c-map-link{left:14px; top:14px; padding:12px 16px; font-size:14px; background:var(--sand); color:var(--dusk)}
@media (min-width:1100px){ #view-soundscape .ssd-gal .gal-head .count{display:none} }
@media (min-width:940px) and (max-width:1199px){ #view-soundscape .ssd-ct .cm-row{grid-template-columns:minmax(0,1fr)} }

@media (max-width:1099px){
  #view-soundscape .ssd-gal .gal-row{display:flex; gap:14px; overflow-x:auto; scroll-snap-type:x mandatory; scrollbar-width:none; margin-inline:-28px; padding-inline:28px; scroll-padding-inline:28px}
  #view-soundscape .ssd-gal .gal-row::-webkit-scrollbar{display:none}
  #view-soundscape .ssd-gal .shot-card{flex:0 0 calc((100% - 42px) / 3.4); scroll-snap-align:start}
  #view-soundscape .ssd-gal .shot-card:nth-child(even){margin-top:0}
  #view-soundscape .ssd-faq-g{grid-template-columns:minmax(0,300px) minmax(0,1fr); gap:44px}
  #view-soundscape .ssd-hero-in{grid-template-columns:minmax(0,1fr) minmax(0,460px); gap:40px}
  #view-soundscape .ssd-about-g{grid-template-columns:minmax(0,1fr) minmax(0,400px); gap:48px}
  #view-soundscape .ssd-ticket{--stub:124px}
  #view-soundscape .ssd-t-m{padding:28px 24px 26px}
}
@media (max-width:939px){
  #view-soundscape .ssd-hero-in{grid-template-columns:minmax(0,1fr); gap:36px; align-items:start; min-height:0; padding-block:48px 52px}
  #view-soundscape .ssd-hero-bg{bottom:auto; height:560px}
  #view-soundscape .ssd-hero::before{bottom:auto; height:561px; background:linear-gradient(180deg, rgba(42,16,6,.72) 0%, rgba(56,22,8,.55) 45%, rgba(56,22,8,.86) 82%, #381608 100%)}
  #view-soundscape .ssd-card{max-width:600px; width:100%; justify-self:center; box-sizing:border-box}
  #view-soundscape .ssd-priv summary{min-height:44px}
  #view-soundscape .ssd-priv{margin-top:-8px}
  #view-soundscape .ssd-jump{display:inline-flex; align-items:center; gap:10px; min-height:48px; margin-top:22px; padding:0 22px; border-radius:16px; background:var(--peach); color:var(--dusk); font:600 15.5px/1 var(--body); text-decoration:none}
  #view-soundscape .ssd-jump svg{transform:rotate(90deg)}
  #view-soundscape .ssd-about-g{grid-template-columns:minmax(0,1fr); gap:44px}
  #view-soundscape .ssd-poster{max-width:520px; width:100%; justify-self:center; box-sizing:border-box}
  #view-soundscape .ssd-sky{grid-template-columns:1fr 1fr; gap:44px 28px; max-width:620px; margin-inline:auto}
  #view-soundscape .ssd-arc, #view-soundscape .ssd-hz, #view-soundscape .ssd-dot{display:none}
  #view-soundscape .ssd-ph{margin-top:0}
  #view-soundscape .ssd-tk{grid-template-columns:minmax(0,1fr); max-width:620px}
  #view-soundscape .ssd-ticket{min-height:0}
  #view-soundscape .ssd-how ol{grid-template-columns:minmax(0,1fr); max-width:620px}
  #view-soundscape .ssd-faq-g{grid-template-columns:minmax(0,1fr); gap:28px}
  #view-soundscape .ssd-faq-h{position:static}
  #view-soundscape .ssd-ct-g{grid-template-columns:minmax(0,1fr)}
  #view-soundscape .ssd-more .more-img{gap:14px}
  #view-soundscape .ssd-more .more-img .mi-t{padding:18px 18px 22px}
  #view-soundscape .ssd-more .more-img .t{font-size:21px}
}
@media (max-width:719px){
  #view-soundscape .ssd-w{padding-inline:18px}
  #view-soundscape .ssd-hero-in{padding-block:34px 40px; gap:30px}
  #view-soundscape .ssd-hero-bg{height:470px}
  #view-soundscape .ssd-hero-bg img{object-position:50% 50%}
  #view-soundscape .ssd-hero::before{height:471px}
  #view-soundscape .ssd-hero .ss-kick{margin-bottom:14px}
  #view-soundscape .ssd-hero h1{font-size:clamp(31px,9.4vw,44px)}
  #view-soundscape .ssd-when{gap:18px 30px; margin-top:24px; padding-top:20px}
  #view-soundscape .ssd-when span{font-size:10.5px; letter-spacing:.22em}
  #view-soundscape .ssd-when b{font-size:21px; margin-top:6px}
  #view-soundscape .ssd-nj{display:none}
  #view-soundscape .ssd-card{padding:26px 20px 14px; border-radius:24px}
  #view-soundscape .ssd-host-in{flex-direction:column; gap:14px; padding-block:22px; text-align:center; font-size:10.5px}
  #view-soundscape .ssd-co{gap:16px}
  #view-soundscape .ssd-co svg{height:25px; width:100px}
  #view-soundscape .ssd-co img{height:32px}
  #view-soundscape .ssd-about, #view-soundscape .ssd-day, #view-soundscape .ssd-ways{padding-block:56px 58px}
  #view-soundscape .ssd-about-t p.ssd-sub{font-size:16.5px; margin-top:18px}
  #view-soundscape .ssd-about .ssd-btn{width:100%; box-sizing:border-box}
  #view-soundscape .ssd-poster{padding:36px 26px 24px}
  #view-soundscape .ssd-rows div{grid-template-columns:82px 1fr}
  #view-soundscape .ssd-day-lede{font-size:16px}
  #view-soundscape .ssd-sky{grid-template-columns:minmax(0,1fr); gap:26px; margin-top:38px}
  #view-soundscape .ssd-ph{display:grid; grid-template-columns:118px minmax(0,1fr); column-gap:20px; align-items:center}
  #view-soundscape .ssd-ph .ssd-arch{grid-row:1 / span 3; aspect-ratio:3 / 4; border-radius:999px 999px 14px 14px}
  #view-soundscape .ssd-ph .ssd-t{margin-top:0; align-self:end; font-size:10.5px}
  #view-soundscape .ssd-ph h3{margin:6px 0; font-size:22px}
  #view-soundscape .ssd-ph p{align-self:start; font-size:15px}
  #view-soundscape .ssd-ways .ssd-h2{margin-bottom:28px}
  #view-soundscape .ssd-tk{gap:20px}
  #view-soundscape .ssd-ticket{--stub:86px; grid-template-columns:minmax(0,1fr); grid-template-rows:auto var(--stub);
    -webkit-mask:radial-gradient(circle 12px at 0 calc(100% - var(--stub)), transparent 97%, #000) left/51% 100% no-repeat, radial-gradient(circle 12px at 100% calc(100% - var(--stub)), transparent 97%, #000) right/51% 100% no-repeat;
    mask:radial-gradient(circle 12px at 0 calc(100% - var(--stub)), transparent 97%, #000) left/51% 100% no-repeat, radial-gradient(circle 12px at 100% calc(100% - var(--stub)), transparent 97%, #000) right/51% 100% no-repeat}
  #view-soundscape .ssd-t-m{padding:26px 22px 24px}
  #view-soundscape .ssd-ticket .checks li{font-size:15.5px}
  #view-soundscape .ssd-t-s{flex-direction:row; gap:12px; border-left:0; border-top:2px dashed rgba(246,195,145,.6); padding:10px 16px}
  #view-soundscape .ssd-t-s .ssd-sun{width:40px; height:41px; margin:0 4px 0 0}
  #view-soundscape .ssd-t-s b{font-size:22px}
  #view-soundscape .ssd-t-s b br{display:none}
  #view-soundscape .ssd-pn{font-size:15px; margin-top:22px}
  #view-soundscape .ssd-how{margin-top:36px; padding-top:30px}
  #view-soundscape .ssd-how li{font-size:16px; grid-template-columns:40px 1fr; gap:14px}
  #view-soundscape .ssd-how li::before{width:40px; height:40px; font-size:18px}
  #view-soundscape .ssd-how li span{padding-top:7px}
  #view-soundscape .ssd-end{padding-block:52px 56px}
  #view-soundscape .ssd-end-g{flex-direction:column; align-items:stretch; gap:26px}
  #view-soundscape .ssd-end .ssd-btn{width:100%; box-sizing:border-box}
  #view-soundscape .ssd-gal{padding-block:54px 56px}
  #view-soundscape .ssd-gal .gal-head{margin-bottom:24px}
  #view-soundscape .ssd-gal .gal-row{margin-inline:-18px; padding-inline:18px; scroll-padding-inline:18px; gap:12px}
  #view-soundscape .ssd-gal .shot-card{flex-basis:68%}
  #view-soundscape .ssd-faq, #view-soundscape .ssd-more, #view-soundscape .ssd-ct{padding-block:56px 60px}
  #view-soundscape .ssd-faq .qa summary{padding:16px 18px; font-size:16.5px}
  #view-soundscape .ssd-faq .qa .ans{padding:0 18px 20px}
  #view-soundscape .ssd-faq .bird-door{margin-top:22px}
  #view-soundscape .ssd-faq .bird-door .btn{width:100%}
  #view-soundscape .ssd-more .ssd-h2, #view-soundscape .ssd-ct .ssd-h2{margin-bottom:26px}
  #view-soundscape .ssd-more .more-img{grid-template-columns:minmax(0,1fr); gap:12px}
  #view-soundscape .ssd-more .more-img a{position:relative; grid-template-columns:118px minmax(0,1fr); grid-template-rows:auto; min-height:104px; border-radius:20px}
  #view-soundscape .ssd-more .more-img img{position:absolute; left:0; top:0; width:118px; height:100%; aspect-ratio:auto}
  #view-soundscape .ssd-more .more-img .mi-t{grid-column:2; align-content:center; padding:14px 16px}
  #view-soundscape .ssd-more .more-img .t{font-size:20px}
  #view-soundscape .ssd-more .more-img .m{font-size:14.5px}
  #view-soundscape .ssd-ct .cgrid.dpc{grid-template-columns:minmax(0,1fr)}
  #view-soundscape .ssd-ct .cm-row{grid-template-columns:minmax(0,1fr)}
  #view-soundscape .ssd-ct .c-map, #view-soundscape .ssd-ct .c-map iframe{min-height:280px}
}
@media (max-width:379px){
  #view-soundscape .ssd-two, #view-soundscape .ssd-opt{grid-template-columns:minmax(0,1fr)}
  #view-soundscape .ssd-opt label:nth-child(3){grid-column:auto}
}
@media (min-width:940px) and (max-height:840px){
  #view-soundscape .ssd-hero-in{padding-block:20px 24px}
  #view-soundscape .ssd-card{padding:20px 28px 12px}
  #view-soundscape .ssd-form{gap:8px}
  #view-soundscape .ssd-card h2{font-size:26px}
}
@media (prefers-reduced-motion:reduce){ #view-soundscape .ssd-btn, #view-soundscape .ssd-more .more-img a{transition:none} #view-soundscape .ssd-btn:hover, #view-soundscape .ssd-more .more-img a:hover{transform:none} }
</style>'''

JS = r'''<script id="design_soundscape-js">
/* design_soundscape.py: the early-list form on the first screen hands its values to the page's own
   #ss-form (the sheet), so the site's handler validates and sends exactly as before; the result is mirrored here. */
(function(){
  var f = document.getElementById('ssd-form'), real = document.getElementById('ss-form'); if (!f || !real) return;
  var done = document.getElementById('ssd-done'), err = document.getElementById('ssd-err'), btn = document.getElementById('ssd-send'),
      rErr = document.getElementById('ss-err'), rDone = document.getElementById('ss-done'), rBtn = document.getElementById('ss-send');
  if (!done || !err || !btn || !rErr || !rDone || !rBtn) return;
  var live = false, label = btn.innerHTML;
  function el(form, n){ return form.elements[n]; }
  function sync(){
    if (!live) return;
    if (!rErr.hidden) { err.innerHTML = rErr.innerHTML; err.hidden = false; } else err.hidden = true;
    btn.disabled = !!rBtn.disabled; if (btn.disabled) btn.textContent = 'Sending…'; else btn.innerHTML = label;
    if (!rDone.hidden) {
      live = false;
      setTimeout(function(){
        var h = rDone.querySelector('[data-fsw-h]'), t = document.getElementById('ssd-done-h');
        if (h && t) t.textContent = h.textContent;
        done.style.minHeight = f.offsetHeight + 'px'; f.hidden = true; done.hidden = false;
        try { done.focus({preventScroll: true}); done.scrollIntoView({block: 'nearest'}); } catch(x){}
        f.reset(); real.reset(); real.hidden = false; rDone.hidden = true;
      }, 60);
    }
  }
  f.addEventListener('submit', function(e){
    e.preventDefault();
    ['size', 'name', 'email', 'email2', 'phone'].forEach(function(n){ el(real, n).value = el(f, n).value; });
    var pick = f.querySelector('input[name="interest"]:checked');
    Array.prototype.forEach.call(real.querySelectorAll('input[name="interest"]'), function(r){ r.checked = !!pick && r.value === pick.value; });
    el(real, 'consent').checked = el(f, 'consent').checked; el(real, 'botcheck').checked = el(f, 'botcheck').checked;
    live = true; err.hidden = true;
    real.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
    sync();
  });
  if (window.MutationObserver) {
    var mo = new MutationObserver(sync), o = {attributes: true, childList: true, characterData: true, subtree: true};
    mo.observe(rErr, o); mo.observe(rDone, {attributes: true, attributeFilter: ['hidden']}); mo.observe(rBtn, o);
  }
  var card = document.getElementById('ssd-list');
  if (card && 'IntersectionObserver' in window) new IntersectionObserver(function(es){ es.forEach(function(en){ document.documentElement.classList.toggle('ssd-form-in', en.isIntersecting); }); }, {rootMargin: '0px 0px -80px 0px'}).observe(card);
  document.addEventListener('click', function(e){ if (e.target.closest && e.target.closest('[data-ss-open]')) { live = false; err.hidden = true; } }, true);
})();
</script>'''


# ---------------------------------------------------------------- blocks
def arc_path():
    """A smooth dotted curve through the four suns (x in 1/1000 of the width, y in px)."""
    pts = [(-30.0, 262.0), (115.25, 138.0), (371.75, 20.0), (628.25, 138.0), (884.75, 256.0), (1030.0, 306.0)]
    ext = [pts[0]] + pts + [pts[-1]]
    d = 'M%.1f %.1f' % pts[0]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%.1f %.1f %.1f %.1f %.1f %.1f' % (c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    return d


def sprite(h):
    """The page's own Soundscape logos and sun, as symbols (taken from the top bar and the footer)."""
    out = []
    for sid, pat, what in (('ssd-i-logo', r'<a class="brand" href="/" aria-label="Soundscape"[^>]*>(<svg.*?</svg>)</a>', 'top bar logo'),
                           ('ssd-i-primary', r'<div class="ss-f-logo">(<svg.*?</svg>)</div>', 'footer logo'),
                           ('ssd-i-sun', r'<div class="ss-sun" aria-hidden="true">(<svg.*?</svg>)</div>', 'footer sun')):
        m = re.search(pat, h, flags=re.S)
        if not m:
            log.append(f'    !! NOT FOUND: {what} (for the sprite)'); continue
        svg = m.group(1)
        vb = re.search(r'viewBox="([^"]+)"', svg)
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', svg)
        out.append(f'<symbol id="{sid}" viewBox="{vb.group(1) if vb else "0 0 100 100"}">{inner}</symbol>')
    return '<svg class="ssd-sprite" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">' + ''.join(out) + '</svg>'


FORM = f'''<div class="ssd-card" id="ssd-list">
<form class="ssd-form" id="ssd-form" novalidate aria-labelledby="ssd-form-h">
<h2 id="ssd-form-h">Join the early list</h2>
<p class="ssd-note"><b>Tickets aren’t on sale yet.</b> Leave your details and we’ll tell you first when they open. It’s free, with no commitment.</p>
<fieldset class="ssd-fs"><legend>What are you interested in?</legend><div class="ssd-opt">
<label><input type="radio" name="interest" value="Stay + Access Package" checked><span><b>Stay + Access Package</b><i>Three nights at FootePrints for two, with full access</i></span></label>
<label><input type="radio" name="interest" value="Access Pass"><span><b>Access Pass</b><i>Four days of Soundscape, staying anywhere in Negril</i></span></label>
<label><input type="radio" name="interest" value="Not sure yet"><span><b>Not sure yet</b><i>Tell me about both</i></span></label>
</div></fieldset>
<label class="ssd-f">Your name<input type="text" name="name" autocomplete="name" required></label>
<div class="ssd-two">
<label class="ssd-f">Email<input type="email" name="email" autocomplete="email" required></label>
<label class="ssd-f">Confirm email<input type="email" name="email2" autocomplete="off" required></label>
<label class="ssd-f">How many people are coming?<select name="size"><option>Just me</option><option>2</option><option>3–4</option><option>5–10</option><option>11–20</option></select></label>
<label class="ssd-f"><span>WhatsApp <i>(optional)</i></span><input type="tel" name="phone" autocomplete="tel"></label>
</div>
<label class="ssd-ck"><input type="checkbox" name="consent" required><span>Yes, email me when Soundscape tickets open, and about other beach club events at FootePrints.</span></label>
<input type="checkbox" name="botcheck" class="ssd-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="form-err" id="ssd-err" role="alert" hidden></p>
<button type="submit" class="ssd-btn dark" id="ssd-send" data-umami-event="soundscape-notify-send-hero">Join the early list {ARROW}</button>
<p class="ssd-fine">One minute. No payment, no commitment.</p>
<details class="ssd-priv"><summary data-umami-event="soundscape-form-details">How we use your details</summary><p>You’ll only hear from us about Soundscape and our beach club events. Want to stop? Reply to any of our emails and we’ll take you off the list.</p></details>
</form>
<div class="ssd-done" id="ssd-done" tabindex="-1" role="status" hidden>{SUN}<h2 id="ssd-done-h">You’re on the list!</h2><p><b>We’ll email you as soon as tickets open.</b> Keep an eye on your inbox.</p></div>
</div>'''


def hero(h):
    return f'''<!--ssd:hero--><header class="ssd-hero" id="ssd-hero">{sprite(h)}
<picture class="ssd-hero-bg"><source media="(max-width:719px)" srcset="/img/d-soundscape-hero-m.webp"><img src="/img/d-soundscape-hero.webp" alt="The infinity pool and the Skywalk at Negril FootePrints Hotel at golden hour, the sea beyond" width="1800" height="1200" fetchpriority="high" decoding="async"></picture>
<div class="ssd-w ssd-hero-in">
<div class="ssd-hero-t"><span class="ss-kick">Soundscape presents</span>
<h1>Music, movement <i>&amp; connection by the sea</i></h1>
<div class="ssd-when"><div><span>Friday – Monday</span><b>May 28 – 31, 2027</b></div><div><span>At Negril FootePrints Hotel</span><b><i>Beach club, wellness &amp; sunsets</i></b></div></div>
<p class="ssd-nj">Negril / Jamaica</p>
<a class="ssd-jump" href="#ssd-list" data-umami-event="ss-hero-join">Join the early list {ARROW}</a></div>
{FORM}
</div></header><!--/ssd:hero-->'''


DAY = [
    ('118px', '', 'hw-sun.webp', 'A guest sitting in a calm pose on the Skywalk above the beach', 800, 1200, '50% 62%',
     'Morning', 'Wellness', 'Morning movement and calm sessions on the sand to start each day.'),
    ('0px', '', 'd-daypass-lunch.webp', 'Lunch and a fruit punch carried across the sand on a tray', 720, 1032, '50% 50%',
     'All day', 'Food and drink', 'Jamaican food, fresh juices and cocktails, all day long.'),
    ('118px', '', 'on-soundscape.webp', 'A drink in hand at sunset on Seven Mile Beach', 800, 1000, '60% 50%',
     'By the water', 'DJs by the sea', 'DJ sets and live music on the beach and by the pool, with a beach club feel.'),
    ('236px', ' night', 'd-soundscape-dusk.webp', 'The infinity pool and the Skywalk at dusk', 800, 1056, '50% 50%',
     'Into the night', 'Beach club evenings', 'Sunset sessions that carry on into the night. Relaxed, not a nightclub.'),
]


def body():
    day = ''.join(
        f'<div class="ssd-ph{cls}" style="--y:{y}"><span class="ssd-dot" aria-hidden="true"></span>'
        f'<div class="ssd-arch"><img src="/img/{img}" alt="{alt}" width="{w}" height="{ht}" loading="lazy" decoding="async" style="object-position:{pos}"></div>'
        f'<span class="ssd-t">{t}</span><h3>{name}</h3><p>{txt}</p></div>\n'
        for (y, cls, img, alt, w, ht, pos, t, name, txt) in DAY)
    stub = f'<div class="ssd-t-s">{SUN}<b>May <br>28 – 31</b><span>2027</span></div>'
    return f'''<!--ssd:body--><div class="ssd-host"><div class="ssd-w ssd-host-in"><span>Hosted together by</span><span class="ssd-co"><svg role="img" aria-label="Soundscape"><use href="#ssd-i-logo"/></svg><i aria-hidden="true">×</i><span class="ssd-vh">and</span><img src="/img/logo-horiz-white.png" alt="Negril FootePrints Hotel" width="480" height="107" loading="lazy" decoding="async"></span></div></div>

<section class="ssd-about" id="ss-about" aria-labelledby="ss-about-h"><div class="ssd-w ssd-about-g">
<div class="ssd-about-t"><h2 class="ssd-vh" id="ss-about-h">About Soundscape</h2>
<p class="ssd-big">Soundscape is a four-day beach club weekend at Negril FootePrints Hotel, on Seven Mile Beach in Negril, Jamaica.</p>
<p class="ssd-sub">DJ sets by the water, wellness in the mornings, good food all day, and relaxed beach club evenings into the night. Hosted together by Soundscape and Negril FootePrints Hotel.</p>
<button type="button" class="ssd-btn dark" data-ss-open data-umami-event="soundscape-notify">Join the early list {ARROW}</button></div>
<div class="ssd-poster"><svg class="ssd-lp" role="img" aria-label="Soundscape"><use href="#ssd-i-primary"/></svg><p class="ssd-x">together with</p><img src="/img/logo-white.png" alt="Negril FootePrints Hotel" width="700" height="364" loading="lazy" decoding="async">
<dl class="ssd-rows"><div><dt>When</dt><dd>Friday – Monday, May 28 – 31, 2027. Four days.</dd></div><div><dt>Where</dt><dd>Negril FootePrints Hotel, Seven Mile Beach, Negril</dd></div><div><dt>Tickets</dt><dd>Not on sale yet. The early list hears first.</dd></div></dl></div>
</div></section>

<section class="ssd-day ssd-dark" id="ss-exp" aria-labelledby="ss-exp-h"><div class="ssd-w">
<div class="ssd-day-head"><p class="ssd-eb">The experience</p>
<h2 class="ss-pillars" id="ss-exp-h"><span>Music</span> <span><i>·</i> Movement</span> <span><i>·</i> Connection</span></h2>
<p class="ssd-day-lede">Four days that feel like a beach club right in the middle of Seven Mile Beach: music you’ll want to stay for, time to move and slow down, and long evenings by the sea.</p></div>
<div class="ssd-sky"><svg class="ssd-arc" viewBox="0 0 1000 320" preserveAspectRatio="none" aria-hidden="true"><path d="{arc_path()}"/></svg><div class="ssd-hz" aria-hidden="true"><span>Sunset</span></div>
{day}</div>
</div></section>

<!--ssd:gal--><!--/ssd:gal-->
<section class="ssd-ways" id="ss-passes" aria-labelledby="ss-passes-h"><div class="ssd-w">
<h2 class="ssd-h2" id="ss-passes-h">Two ways <i>to come</i></h2>
<div class="ssd-tk">
<div class="ssd-tw"><div class="ssd-ticket"><div class="ssd-t-m"><h3>Stay + Access Package</h3><p class="ssd-for">For two people, staying with us</p><ul class="checks"><li><span>Three nights at Negril FootePrints Hotel for two</span></li><li><span>Continental breakfast included</span></li><li><span>Full Soundscape access for four days</span></li><li><span>Your room on the beach, steps from everything</span></li></ul></div>{stub}</div></div>
<div class="ssd-tw"><div class="ssd-ticket"><div class="ssd-t-m"><h3>Access Pass</h3><p class="ssd-for">For guests staying anywhere in Negril</p><ul class="checks"><li><span>Four days of Soundscape</span></li><li><span>Music, wellness and beach club evenings</span></li><li><span>Food and drink by the sea</span></li></ul></div>{stub}</div></div>
</div>
<p class="ssd-pn">Prices will be announced when tickets go on sale.</p>
<div class="ssd-how"><h3>How the early list works</h3><ol><li><span>Leave your name and email, and choose the stay package or a pass.</span></li><li><span>We tell you first as soon as tickets open.</span></li><li><span>Choose your package or pass when tickets open.</span></li></ol></div>
</div></section>

<section class="ssd-end ssd-dark" id="ss-join-end" aria-labelledby="ss-end-h">{SUN}<div class="ssd-w ssd-end-g">
<div><h2 id="ss-end-h">Tickets aren’t on sale yet. Join the early list and we’ll tell you first when they open.</h2><p>One minute. No payment, no commitment.</p></div>
<button type="button" class="ssd-btn" data-ss-open data-umami-event="soundscape-notify-passes">Join the early list {ARROW}</button>
</div></section><!--/ssd:body-->'''


def rep(h, old, new, name):
    if old in h:
        log.append(f'    {name}'); return h.replace(old, new)
    if new not in h:
        log.append(f'    !! NOT FOUND: {name}')
    return h


def section(h, sid):
    """The whole <section id=sid> … </section> (these sections hold no nested sections)."""
    return re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % sid, h, flags=re.S)


def part(old, pat, what):
    m = re.search(pat, old, flags=re.S)
    if not m:
        log.append(f'    !! NOT FOUND: {what}'); return None
    return m.group(0)


def gallery(old):
    row = part(old, r'<div class="swipe gal-row" data-count>.*</figure></div>', 'the photos of the gallery')
    if row is None: return None
    n = row.count('<figure')
    return ('<section class="ssd-gal gallery" id="ss-gallery" aria-labelledby="ss-gallery-h"><div class="ssd-w"><div class="ssd-gal-in">'
            '<div class="gal-head"><h2 class="ssd-h2" id="ss-gallery-h">The <i>feeling</i></h2>'
            f'<span class="count" aria-live="polite">1 / {n}</span></div>{row}</div></div></section>')


def faq(old):
    qa = part(old, r'<div class="faq">.*</details></div>', 'the questions')
    bird = part(old, r'<div class="bird-door">.*?</button></div>', 'the Doctor Bird block')
    if qa is None or bird is None: return None
    return ('<section class="ssd-faq" id="ss-faq" aria-labelledby="ss-faq-h"><div class="ssd-w ssd-faq-g">'
            '<div class="ssd-faq-h"><p class="ssd-eb">Questions</p><h2 class="ssd-h2" id="ss-faq-h">Soundscape <i>questions</i></h2>'
            f'{bird}</div>{qa}</div></section>')


def more(old):
    cards = part(old, r'<div class="more-img">.*</a></div>', 'the links of Make more of it')
    if cards is None: return None
    return (f'<section class="ssd-more ssd-dark" id="ss-more" aria-labelledby="ss-more-h">{SUN}<div class="ssd-w">'
            '<p class="ssd-eb">At Negril FootePrints Hotel</p><h2 class="ssd-h2" id="ss-more-h">Make more <i>of it</i></h2>'
            f'{cards}</div></section>')


def contacts(old):
    cards = part(old, r'<div class="cgrid dpc">.*?</div>', 'the contact cards')
    local = part(old, r'<div class="c-more">.*?</div></div>', 'the local numbers')
    cmap = part(old, r'<div class="c-map">.*?</div>', 'the map')
    if cards is None or local is None or cmap is None: return None
    return ('<section class="ssd-ct" id="ss-contacts" aria-labelledby="ss-contacts-h"><div class="ssd-w">'
            '<p class="ssd-eb">Negril / Jamaica</p><h2 class="ssd-h2" id="ss-contacts-h">Contacts</h2>'
            f'<div class="ssd-ct-g"><div class="ssd-ct-l">{cards}{local}</div>{cmap}</div></div></section>')


def swap(h, sid, make, name):
    m = section(h, sid)
    if not m:
        log.append(f'    !! NOT FOUND: section #{sid}'); return h
    new = make(m.group(0))
    if new is None: return h
    log.append(f'    {name}')
    return h[:m.start()] + new + h[m.end():]


def build(h):
    # 0. our own assets out (re-run)
    h = re.sub(r'<style id="design_soundscape-css">.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<script id="design_soundscape-js">.*?</script>', '', h, flags=re.S)
    # 0b. re-run: the gallery sits inside our blocks; put it back after them, so the blocks can be rebuilt
    m = re.search(r'<!--ssd:gal-->(.*?)<!--/ssd:gal-->', h, flags=re.S)
    if m and m.group(1).strip() and '<!--/ssd:body-->' in h:
        h = h[:m.start()] + '<!--ssd:gal--><!--/ssd:gal-->' + h[m.end():]
        h = h.replace('<!--/ssd:body-->', '<!--/ssd:body-->' + m.group(1), 1)

    # 1. first screen
    new_hero = hero(h)
    if '<!--ssd:hero-->' in h:
        h = re.sub(r'<!--ssd:hero-->.*?<!--/ssd:hero-->', lambda m: new_hero, h, count=1, flags=re.S); log.append('    first screen: rebuilt')
    else:
        m = re.search(r'<header class="ss-hero">.*?</header>', h, flags=re.S)
        if m:
            h = h[:m.start()] + new_hero + h[m.end():]; log.append('    first screen: text left, the early-list form right')
        else:
            log.append('    !! NOT FOUND: <header class="ss-hero">')

    # 2. hosts strip, what it is, one day, two tickets, finale
    new_body = body()
    if '<!--ssd:body-->' in h:
        h = re.sub(r'<!--ssd:body-->.*?<!--/ssd:body-->', lambda m: new_body, h, count=1, flags=re.S); log.append('    blocks C2, A2, B2, C3, B3: rebuilt')
    else:
        intro = re.search(r'<div class="ss-intro">.*?(?=<section[^>]*\bid="ss-gallery")', h, flags=re.S)
        if intro and 'id="ss-exp"' in intro.group(0):
            h = h[:intro.start()] + h[intro.end():]
        else:
            intro = None; log.append('    !! NOT FOUND: intro + "The experience" (before the gallery)')
        passes = re.search(r'<section[^>]*\bid="ss-passes".*?(?=<section[^>]*\bid="ss-faq")', h, flags=re.S)
        if passes:
            h = h[:passes.start()] + h[passes.end():]
        else:
            log.append('    !! NOT FOUND: "Two ways to come" section')
        gal = re.search(r'<section[^>]*\bid="ss-gallery"', h)
        if gal and intro and passes:
            h = h[:gal.start()] + new_body + h[gal.start():]
            log.append('    blocks C2, A2, B2, C3, B3 placed; the gallery, FAQ, Make more of it and contacts follow')
        else:
            log.append('    !! NOT FOUND: place for the new blocks (gallery)')

    # 2b. the gallery moves up, between the sun's arc and the two tickets; the rest of the page in the same palette
    m = section(h, 'ss-gallery')
    new_gal = gallery(m.group(0)) if m else None
    if m and new_gal and '<!--ssd:gal--><!--/ssd:gal-->' in h:
        h = h[:m.start()] + h[m.end():]
        h = h.replace('<!--ssd:gal--><!--/ssd:gal-->', '<!--ssd:gal-->' + new_gal + '<!--/ssd:gal-->', 1)
        log.append('    gallery: peach band, moved between the sun’s arc and the two tickets')
    else:
        log.append('    !! NOT FOUND: the gallery or its place')
    h = swap(h, 'ss-faq', faq, 'FAQ + Doctor Bird: heading left, questions right')
    h = swap(h, 'ss-more', more, 'Make more of it: dusk, new cards')
    h = swap(h, 'ss-contacts', contacts, 'contacts: cards left, map right')

    # 3. calm, real photo instead of the raised-hands silhouettes in the gallery
    h = rep(h, '<img src="/img/ss-g1.webp" alt="Sunset sessions" loading="lazy" decoding="async">',
            '<img src="/img/d-soundscape-skywalk.webp" alt="Sunset over the sea from the Skywalk lounge" loading="lazy" decoding="async">', 'gallery: sunset from the Skywalk')
    # 4. no urgency in the thank-you panel
    h = rep(h, '<p><b>We’ll email you as soon as tickets open.</b> Places are limited, so keep an eye on your inbox.</p>',
            '<p><b>We’ll email you as soon as tickets open.</b> Keep an eye on your inbox.</p>', 'thank-you panel: no urgency')
    # 5. Day Pass hours (General Manager, 16 Dec 2026)
    h = rep(h, '<span class="m">Day Pass from $30, 9 AM – 5 PM</span>', '<span class="m">Day Pass from $30, 7 AM – 10 PM</span>', 'Make more of it: Day Pass 7 AM – 10 PM')

    a = h.find('<body')
    view = h[a:] if a >= 0 else h
    left = [x for x in ('Limited places', 'Places are limited', 'places run out', '>Limited<', 'Day Pass from $30, 9 AM – 5 PM', 'ss-hero.webp', 'ss-g1.webp') if x in view]
    if left: log.append('    !! still on the page: ' + ', '.join(left))

    # 6. assets back
    if '</head>' in h:
        h = h.replace('</head>', CSS + '</head>', 1)
    else:
        log.append('    !! NOT FOUND: </head>')
    if '</body>' in h:
        h = h.replace('</body>', JS + '</body>', 1)
    else:
        log.append('    !! NOT FOUND: </body>')
    return h


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('soundscape')
    new = build(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8'); log.append('    written')
    else:
        log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
