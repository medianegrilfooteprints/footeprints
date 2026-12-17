#!/usr/bin/env python3
"""design_work.py — the chosen design of the Work with us page (choice file 16–17 Dec 2026, item 11).

Blocks, top to bottom:
  A1 header + title: light, the page's own eyebrow, <h1> and intro (the photo of the old first screen is gone)
  A2 three photo doors (id="doors"): Creators and models -> the Tally form; Brands and press -> media@…;
     Careers -> the careers form (data-job-open). Each door also has a small link down to its section.
  A3 creators: dark, on the Ocean waves; three reel-format frames (the hotel's own shoots, said so in the caption)
     + everything the page already had: tabs creator / model, what we look for, have ready, the shoot,
     what happens next, the ten questions
  A4 press: the owner's quote (passport §2) and the page's own "at a glance" numbers as a column,
     then the page's own "Partner with us", what to include, travel agents, questions
  B2 the people you'll work with: only the four people of passport §16 with their exact roles
  B3 careers: the photo of Sherwin Brown with the team + the page's own careers content
  then, unchanged: gallery, Get to know us, contacts.

Every text is READ from the page (so later wording fixes survive); only the quote, the names / roles of
passport §16, the door titles and the captions are typed here.

Run order: ... audit_fixes.py -> fix_*.py -> fix_sitewide.py -> design_work.py -> menu_sync.py
Usage: python3 build/design_work.py          (touches only public/work-with-us/index.html; re-runnable)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public'
PAGE = ROOT / 'work-with-us' / 'index.html'
SID = 'design_work'
log = []

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
DOWN = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M7 2v10M3 8l4 4 4-4" '
        'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
MAIL = ('<svg class="dw-mi" width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true" stroke="currentColor" stroke-width="1.6" '
        'stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg>')

TALLY = 'https://tally.so/r/kdpAAd'
MEDIA = 'mailto:media@negrilfooteprints.com?subject=Partnership%20%2F%20press%20enquiry'

FONT = ('<link id="design_work-font" rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,300..400&display=swap">')

CSS = r'''<style id="design_work-css">
/* design_work.py — Work with us, chosen design (A1, A2, A3, A4, B2, B3) */
#view-work .dw-in{max-width:1244px; margin:0 auto; padding-inline:18px}
#view-work .dw-u{font-style:italic; font-weight:320; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px; -webkit-box-decoration-break:clone; box-decoration-break:clone}
#view-work .dw-h2{margin:14px 0 16px; font-family:var(--display); font-weight:350; font-size:clamp(31px,3.7vw,44px); line-height:1.1; letter-spacing:-.01em; text-wrap:balance}
#view-work .dw-sec{margin-top:0; padding-block:52px 56px}
#view-work .dw-sec .label{font-size:12px; letter-spacing:.22em; gap:16px; color:var(--seafoam-ink)}
#view-work .dw-sec.dark .label{color:var(--seafoam)}
#view-work .dw-sec .btn, #view-work .dw-btn{border-radius:999px}
#view-work .dw-sec .btn{padding-inline:28px}
#view-work .dw-sec .btn:focus-visible, #view-work .dw-btn:focus-visible, #view-work .dw-more:focus-visible{outline:2px solid currentColor; outline-offset:3px}
#view-work .dw-cta{display:flex; margin-top:24px}
#view-work .dw-cta .btn{width:auto; gap:8px; flex:0 1 auto}
#view-work .dw-sec .ch-sub{margin:34px 0 12px}
#view-work .dw-sec .more-q{margin-top:30px}

/* A1 header + title */
#view-work.view > header.sec-hero{display:block; min-height:0; background:var(--shell); color:var(--ink); overflow:visible}
#view-work.view > header.sec-hero .cap{position:static; background:none}
#view-work.view > header.sec-hero .cap .wrap{max-width:1244px; padding:30px 18px 24px; display:grid; gap:14px}
#view-work.view > header.sec-hero .eyebrow{font:600 12px/1.4 var(--body); letter-spacing:.22em; color:var(--seafoam-ink)}
#view-work.view > header.sec-hero h1{margin:0; font-family:var(--display); font-weight:350; font-size:clamp(34px,4.6vw,52px); line-height:1.1; letter-spacing:-.01em; color:var(--ink)}
#view-work.view > header.sec-hero h1 .h1b{display:block; font-style:italic; font-weight:320; width:fit-content; background:linear-gradient(var(--seafoam),var(--seafoam)) 0 96%/100% 2px no-repeat; padding-bottom:2px}
#view-work.view > header.sec-hero .lede{margin:4px 0 0; max-width:56ch; font-size:16.5px; line-height:1.6; color:var(--ink-soft)}
#view-work.view > header.sec-hero .hero-cta{display:none}   /* the same two actions are the doors right below */

/* A2 three photo doors */
#view-work .dw-doors-w{background:var(--shell); padding:26px 0 52px}
#view-work .dw-doors{display:grid; gap:14px}
#view-work .dw-door{position:relative; isolation:isolate; display:flex; align-items:flex-end; min-height:430px; border-radius:22px; overflow:hidden; background:var(--ocean-deep); color:#fff}
#view-work .dw-door > img{position:absolute; inset:0; z-index:-2; width:100%; height:100%; object-fit:cover}
#view-work .dw-door::after{content:""; position:absolute; inset:0; z-index:-1; background:linear-gradient(180deg,rgba(10,44,50,0) 38%,rgba(10,44,50,.82) 66%,rgba(10,44,50,.96) 100%)}
#view-work .dw-door .t{width:100%; padding:22px 20px 14px}
#view-work .dw-door h2{margin:0 0 8px; font-family:var(--display); font-weight:350; font-size:29px; line-height:1.1; letter-spacing:-.01em; color:#fff}
#view-work .dw-door p{margin:0 0 16px; font-size:15.5px; line-height:1.5; color:rgba(255,255,255,.9)}
#view-work .dw-btn{display:flex; align-items:center; justify-content:center; gap:10px; width:100%; min-height:52px; padding:8px 18px; border:0; background:var(--seafoam); color:var(--ocean-deep); font:600 16px/1.2 var(--body); cursor:pointer; text-align:center; transition:background-color .2s ease}
#view-work .dw-btn:hover{background:#6ec7af}
#view-work .dw-btn.mail{font-size:15px; gap:8px; overflow-wrap:anywhere}
#view-work .dw-btn .dw-mi{flex:none}
#view-work .dw-door .dw-btn:focus-visible{outline-color:#fff}
#view-work .dw-more{display:flex; align-items:center; justify-content:center; gap:7px; min-height:44px; margin-top:4px; font-size:14.5px; font-weight:600; color:#fff}
#view-work .dw-more span{border-bottom:1px solid rgba(255,255,255,.5); padding-bottom:1px}
#view-work .dw-more:hover span{border-bottom-color:var(--seafoam)}

/* A3 creators */
#view-work .dw-cr{background:linear-gradient(rgba(10,44,50,.5),rgba(10,44,50,.5)), url(/img/d-daypass-waves-ocean.webp) center/cover, var(--ocean-deep)}
#view-work .dw-cr-top{display:grid; gap:34px; margin-bottom:40px}
#view-work .dw-cr-t > p:not(.label){margin:0; max-width:52ch; font-size:16.5px; line-height:1.6; color:rgba(255,255,255,.88)}
#view-work .dw-reels{margin:0; display:grid; grid-template-columns:repeat(3,1fr); gap:10px; align-items:center}
#view-work .dw-reels div{aspect-ratio:9/16; border-radius:16px; overflow:hidden; background:rgba(255,255,255,.06)}
#view-work .dw-reels div:nth-child(2){transform:translateY(-14px)}
#view-work .dw-reels img{display:block; width:100%; height:100%; object-fit:cover}
#view-work .dw-reels figcaption{grid-column:1 / -1; margin-top:2px; font-size:13.5px; color:rgba(255,255,255,.72); text-align:center}
#view-work .dw-cr .wk-cta{margin-top:26px}

/* A4 press */
#view-work .dw-pr{background:var(--shell)}
#view-work .dw-pr-g{display:grid; grid-template-columns:minmax(0,1fr)}
#view-work .dw-pr .label{padding:14px 0; border-top:1.5px solid var(--ink); border-bottom:1px solid rgba(22,52,58,.25); color:var(--ink)}
#view-work .dw-pr .label::after{display:none}
#view-work .dw-quote{margin:34px 0 0}
#view-work .dw-quote blockquote{margin:0; font-family:var(--display); font-style:italic; font-weight:300; font-size:clamp(25px,3.1vw,38px); line-height:1.25; letter-spacing:-.005em; color:var(--ocean); text-wrap:pretty}
#view-work .dw-quote figcaption{margin-top:18px; font-size:15px; font-weight:500; color:var(--ink-soft)}
#view-work .dw-pr-part{margin-top:40px}
#view-work .dw-pr-part .dw-h2{margin-top:0; font-size:clamp(27px,2.8vw,34px); color:var(--ink)}
#view-work .dw-pr-part > p{margin:0 0 20px; max-width:56ch; font-size:16px; line-height:1.6; color:var(--ink-soft)}
#view-work .dw-pr .ch-btns .btn{width:auto}
#view-work .dw-pr .ch-addr{color:var(--ink); display:inline-flex; align-items:center; min-height:44px; border-bottom:0; text-decoration:underline; text-decoration-color:var(--seafoam); text-decoration-thickness:1.5px; text-underline-offset:5px}
#view-work .dw-pr .dw-glance{margin:40px 0 0; padding:14px 0; border-top:1.5px solid var(--ink); border-bottom:1px solid rgba(22,52,58,.25); font-size:12px; letter-spacing:.22em; color:var(--ink)}
#view-work .dw-pr .facts4{grid-template-columns:1fr 1fr; gap:0 24px}
#view-work .dw-pr .facts4 div{padding:16px 0; border:0; border-bottom:1px solid rgba(22,52,58,.12); border-radius:0; background:none; align-content:start; gap:4px}
#view-work .dw-pr .facts4 b{font-weight:350; font-size:28px; line-height:1.1; color:var(--ocean)}
#view-work .dw-pr .facts4 span{font-size:14.5px; line-height:1.4}
#view-work .dw-pr .facts4 + .pane-note{margin-top:16px}
#view-work .dw-pr .ready{grid-template-columns:1fr}
#view-work .dw-pr .ready, #view-work .dw-pr .more-q{background:#fff}

/* B2 the people you'll work with */
#view-work .dw-people{background:var(--sand) url(/img/d-daypass-waves-sand.webp) center/cover; color:var(--ink)}
#view-work .dw-people .dw-h2{margin-bottom:30px}
#view-work .dw-pg{list-style:none; margin:0; padding:0; display:grid; grid-template-columns:1fr 1fr; gap:12px}
#view-work .dw-pc{display:flex; flex-direction:column; border-radius:20px; overflow:hidden; background:var(--shell)}
#view-work .dw-pc > img, #view-work .dw-pc .dw-yr{display:block; flex:none; width:100%; height:auto; aspect-ratio:1/1; object-fit:cover}
#view-work .dw-pc .dw-yr{display:grid; place-content:center; justify-items:center; gap:6px; background:var(--ocean); color:#fff; text-align:center; padding:10px}
#view-work .dw-pc .dw-yr small{font:600 10.5px/1.3 var(--body); letter-spacing:.2em; text-transform:uppercase; color:var(--seafoam)}
#view-work .dw-pc .dw-yr b{font-family:var(--display); font-style:italic; font-weight:300; font-size:clamp(40px,7vw,64px); line-height:1}
#view-work .dw-pc .in{padding:16px 14px 18px}
#view-work .dw-pc h3{margin:0; font-family:var(--display); font-weight:350; font-size:20px; line-height:1.15; letter-spacing:-.01em}
#view-work .dw-pc .role{display:block; margin:8px 0 0; font:600 11px/1.35 var(--body); letter-spacing:.16em; text-transform:uppercase; color:var(--seafoam-ink)}
#view-work .dw-pc p{margin:10px 0 0; font-size:14.5px; line-height:1.5; color:var(--ink-soft)}
#view-work .dw-pc p.q{font-family:var(--display); font-style:italic; font-weight:320; font-size:16.5px; line-height:1.35; color:var(--ocean)}

/* B3 careers */
#view-work .dw-car{background:var(--ocean)}
#view-work .dw-car-box{display:grid; gap:30px}
#view-work .dw-car-ph{margin:0}
#view-work .dw-car-ph img{display:block; width:100%; height:auto; max-width:540px; aspect-ratio:540/465; object-fit:cover; border-radius:20px}
#view-work .dw-car-ph figcaption{margin-top:10px; font-size:13.5px; line-height:1.45; color:rgba(255,255,255,.76)}
#view-work .dw-car-t > p:not(.label):not(.ch-sub){margin:0; max-width:56ch; font-size:16.5px; line-height:1.6; color:rgba(255,255,255,.88)}
#view-work .dw-car .dw-car-t .ch-sub{margin-top:26px}
#view-work #wk-careers .wts{grid-template-columns:1fr; gap:0}
#view-work #wk-careers .wt{display:block; padding:13px 0; border:0; border-top:1px solid rgba(255,255,255,.18); border-radius:0; background:none}
#view-work #wk-careers .wt-i{display:none}
#view-work #wk-careers .wt-x b{font-family:var(--display); font-weight:350; font-size:20px; line-height:1.2}
#view-work #wk-careers .wt-x span{font-size:14.5px; color:rgba(255,255,255,.78)}
#view-work .dw-car .wk-cta{margin-top:22px}

/* the sections below the chosen blocks: the same spacing and titles */
#view-work #wk-gallery, #view-work #wk-more, #view-work #wk-contacts{margin-top:0}
#view-work #wk-gallery{background:var(--sand)}
#view-work #wk-gallery .block, #view-work #wk-more .block, #view-work #wk-contacts .block{padding-block:48px 52px}
#view-work #wk-gallery .wrap.dp-w, #view-work #wk-more .wrap.dp-w, #view-work #wk-contacts .wrap.dp-w{max-width:1244px}
#view-work #wk-gallery .label, #view-work #wk-more .label, #view-work #wk-contacts .label{font-size:12px; letter-spacing:.22em; gap:16px}
#view-work #wk-gallery .label, #view-work #wk-contacts .label{color:var(--seafoam-ink)}
#view-work #wk-more .label{color:var(--seafoam)}

@media (min-width:600px){
  #view-work .dw-in{padding-inline:32px}
  #view-work.view > header.sec-hero .cap .wrap{padding-inline:32px}
  #view-work .dw-cta .btn, #view-work .dw-cr .wk-cta .btn, #view-work .dw-car .wk-cta .btn{flex:0 0 auto; width:auto}
  #view-work #wk-gallery .wrap.dp-w, #view-work #wk-more .wrap.dp-w, #view-work #wk-contacts .wrap.dp-w{padding-inline:32px}
  #view-work .dw-reels{gap:16px; max-width:560px}
  #view-work .dw-reels div{border-radius:20px}
  #view-work .dw-pr .ready{grid-template-columns:1fr 1fr}
  #view-work .dw-pg{gap:18px}
  #view-work .dw-pc .in{padding:20px 22px 24px}
  #view-work .dw-pc h3{font-size:24px}
  #view-work #wk-careers .wts{grid-template-columns:1fr 1fr; column-gap:36px}
}
@media (min-width:760px){
  #view-work .dw-sec{padding-block:72px 76px}
  #view-work .dw-car-box{grid-template-columns:minmax(0,5fr) minmax(0,6fr); gap:44px; align-items:center}
}
@media (min-width:900px){
  #view-work .dw-doors{grid-template-columns:repeat(3,1fr)}
  #view-work .dw-door{min-height:440px}
  #view-work .dw-door .t{padding:22px 18px 12px}
  #view-work .dw-door h2{font-size:26px}
  #view-work .dw-door p{min-height:70px; font-size:15px}
  #view-work .dw-btn.mail{font-size:13px; padding-inline:8px}
  #view-work .dw-btn.mail .dw-mi{display:none}
}
@media (min-width:1000px){
  #view-work.view > header.sec-hero .cap .wrap{grid-template-columns:minmax(0,1fr) minmax(0,470px); column-gap:60px; row-gap:16px; padding-block:46px 30px; align-items:end}
  #view-work.view > header.sec-hero .eyebrow, #view-work.view > header.sec-hero h1{grid-column:1}
  #view-work.view > header.sec-hero .lede{grid-column:2; grid-row:1 / span 2; margin:0; font-size:17px}
  #view-work .dw-doors-w{padding:30px 0 84px}
  #view-work .dw-doors{gap:20px}
  #view-work .dw-door{min-height:540px; border-radius:24px}
  #view-work .dw-door .t{padding:30px 30px 18px}
  #view-work .dw-door h2{font-size:32px}
  #view-work .dw-door p{min-height:48px; font-size:15.5px}
  #view-work .dw-btn.mail{font-size:14.5px; padding-inline:14px}
  #view-work .dw-sec{padding-block:84px 88px}
  #view-work .dw-cr-top{grid-template-columns:minmax(0,400px) minmax(0,1fr); gap:70px; align-items:center; margin-bottom:56px}
  #view-work .dw-reels{max-width:none; gap:18px}
  #view-work .dw-reels div{border-radius:22px}
  #view-work .dw-reels div:nth-child(2){transform:translateY(-22px)}
  #view-work .dw-pr-g{grid-template-columns:minmax(0,1fr) 360px; column-gap:70px}
  #view-work .dw-pr-g > *{grid-column:1 / -1}
  #view-work .dw-pr-g > .label{grid-column:1; grid-row:1}
  #view-work .dw-pr-g > .dw-glance{grid-column:2; grid-row:1; margin:0}
  #view-work .dw-pr-g > .dw-quote{grid-column:1; grid-row:2; margin-top:44px}
  #view-work .dw-pr-g > .dw-pr-part{grid-column:1; grid-row:3 / span 2}
  #view-work .dw-pr-g > .facts4{grid-column:2; grid-row:2 / span 2; align-self:start; margin-top:44px; display:block; border-left:1px solid rgba(22,52,58,.2); padding-left:40px}
  #view-work .dw-pr-g > .facts4 + .pane-note{grid-column:2; grid-row:4; padding-left:41px}
  #view-work .dw-pr .facts4 div{padding:14px 0}
  #view-work .dw-pr .facts4 div:first-child{padding-top:0}
  #view-work .dw-pr .facts4 div:last-child{border-bottom:0}
  #view-work .dw-pr .facts4 b{font-size:30px}
  #view-work .dw-pr-g > .pane-note + .ch-sub{margin-top:52px}
  #view-work .dw-pg{grid-template-columns:repeat(4,1fr); gap:22px}
  #view-work .dw-people .dw-h2{margin-bottom:40px}
  #view-work .dw-pc{border-radius:24px}
  #view-work .dw-car-box{grid-template-columns:minmax(0,480px) minmax(0,1fr); gap:70px}
  #view-work .dw-car .stepper{margin-top:0}
  #view-work #wk-gallery .block, #view-work #wk-more .block, #view-work #wk-contacts .block{padding-block:72px 76px}
}
@media (min-width:1200px){
  #view-work .dw-btn.mail{font-size:15px}
  #view-work .dw-btn.mail .dw-mi{display:block}
}
</style>'''


# ---------------------------------------------------------------- helpers
def sec(v, sid):
    m = re.search(r'<section\b[^>]*\bid="%s".*?</section>' % sid, v, flags=re.S)
    return m.group(0) if m else None


class Miss(Exception):
    pass


def part(src, rx, name):
    m = re.search(rx, src or '', flags=re.S)
    if not m:
        log.append(f'    !! NOT FOUND: {name}')
        raise Miss(name)
    return m.group(0)


def title(src, name, accent):
    """The section's own <h2>, with the last words in the italic accent."""
    m = re.search(r'<h2\b[^>]*>(.*?)</h2>', src, flags=re.S)
    if not m:
        log.append(f'    !! NOT FOUND: title of {name}')
        raise Miss(name)
    t = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    if accent and t.endswith(accent) and t != accent:
        t = t[:-len(accent)] + f'<em class="dw-u">{accent}</em>'
    return f'<h2 class="dw-h2">{t}</h2>'


FAQ_RX = r'<details class="more-q">.*?</details>(?=(?:</div>)+</section>)'


def img(name, alt, w, h, pos=None):
    st = f' style="object-position:{pos}"' if pos else ''
    return f'<img src="/img/{name}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"{st}>'


# ---------------------------------------------------------------- blocks
def doors():
    def door(pic, h, p, btn, more_to, more_t, ev):
        return (f'<div class="dw-door">{pic}<div class="t"><h2>{h}</h2><p>{p}</p>{btn}'
                f'<a class="dw-more" href="#{more_to}" data-jump="{more_to}" data-ev="{ev}"><span>{more_t}</span>{DOWN}</a></div></div>')
    return (
        '<div class="dw-doors-w"><div class="dw-in"><div id="doors" class="dw-doors">'
        + door(img('poolfruit-hd.webp', 'Two guests by the pool under striped umbrellas', 2000, 1500, '47% 50%'),
               'Creators and models', 'Collaborations and shoots at the hotel: what we look for and how to apply.',
               f'<a class="dw-btn" href="{TALLY}" target="_blank" rel="noopener" data-umami-event="work-door-apply">Apply {ARROW}</a>',
               'wk-creators', 'What we look for', 'work-door-creators')
        + door(img('on-goldenhour.webp', 'Sunset over the sea from the Skywalk', 800, 1000, '50% 40%'),
               'Brands and press', 'Partnerships, features and media requests.',
               f'<a class="dw-btn mail" href="{MEDIA}" data-umami-event="work-door-media">{MAIL}media@negrilfooteprints.com</a>',
               'wk-press', 'What to include', 'work-door-press')
        + door(img('d-work-door-careers.webp', 'A member of our team on the beach with a tray of lunch and a drink', 1000, 1500, '50% 12%'),
               'Careers', 'Jobs at FootePrints: how we hire and how to apply.',
               f'<button type="button" class="dw-btn" data-job-open data-umami-event="work-door-job">Apply for a job {ARROW}</button>',
               'wk-careers', 'How we hire', 'work-door-careers')
        + '</div></div></div>')


def creators(s):
    label = part(s, r'<p class="label" id="wk-creators-h">.*?</p>', 'creators rubric')
    h2 = title(s, 'creators', 'with us')
    intro = part(s, r'<p>We collaborate with creators.*?</p>', 'creators intro')
    btn = part(s, r'<a class="btn btn-main" href="https://tally\.so/r/kdpAAd"[^>]*data-umami-event="work-creators-apply">.*?</a>', 'creators apply button')
    panes = part(s, r'<div class="wk-tabs".*?(?=<p class="ch-sub">What happens next</p>)', 'creator / model tabs and panes')
    nxt = part(s, r'<p class="ch-sub">What happens next</p><ol class="stepper".*?</ol>', 'what happens next')
    faq = part(s, FAQ_RX, 'questions about collaborating')
    reels = (
        '<figure class="dw-reels">'
        '<div>' + img('wk-2.webp', 'A drink on Seven Mile Beach', 800, 1200) + '</div>'
        '<div>' + img('g06.webp', 'A guest floating in the pool, with the beach and the hotel behind her', 800, 1200) + '</div>'
        '<div>' + img('d-work-reel-book.webp', 'Reading a book by the pool', 800, 1200) + '</div>'
        '<figcaption>From our own shoots at the hotel.</figcaption></figure>')
    return (
        '<section class="band dark dw-sec dw-cr" id="wk-creators" aria-labelledby="wk-creators-h"><div class="dw-in">'
        f'<div class="dw-cr-top"><div class="dw-cr-t">{label}{h2}{intro}<div class="dw-cta">{btn}</div></div>{reels}</div>'
        f'{panes}{nxt}<div class="wk-cta">{btn}</div>{faq}'
        '</div></section>')


def press(s):
    label = part(s, r'<p class="label" id="wk-press-h">.*?</p>', 'press rubric')
    h2 = title(s, 'press', 'with us')
    intro = part(s, r'<p>Planning a partnership.*?</p>', 'press intro')
    btns = part(s, r'<div class="ch-btns"><a class="btn btn-main" href="mailto:.*?</a></div>', 'press buttons')
    facts = part(s, r'<div class="facts4">(?:<div>.*?</div>)+</div>', 'at a glance')
    # kept exactly as fix_events_work_privacy.py leaves it (its marked line sits right before "What to include")
    line = part(s, r'(?:<!--fxd:wk-press-line-->)?<p class="pane-note">In the press:.*?</p>(?:<!--/fxd:wk-press-line-->)?', 'in the press')
    ul = part(s, r'(?<=What to include in your email</p>)<ul class="ready">.*?</ul>', 'what to include')
    travel = part(s, r'<p class="pane-note">Travel agents.*?</p>', 'travel agents note')
    faq = part(s, FAQ_RX, 'questions from brands and press')
    quote = ('<figure class="dw-quote"><blockquote>“FootePrints is more than a hotel — it’s a piece of our family’s story, '
             'shared with every guest who walks through our doors.”</blockquote>'
             '<figcaption>Dr. Andre Foote, owner</figcaption></figure>')
    return (
        '<section class="band dw-sec dw-pr" id="wk-press" aria-labelledby="wk-press-h"><div class="dw-in dw-pr-g">'
        f'{label}{quote}<div class="dw-pr-part">{h2}{intro}{btns}</div>'
        f'<p class="ch-sub dw-glance">FootePrints at a glance</p>{facts}{line}'
        f'<p class="ch-sub">What to include in your email</p>{ul}{travel}{faq}'
        '</div></section>')


def people():
    def card(pic, name, role, line='', q=False):
        p = f'<p class="q">{line}</p>' if q and line else (f'<p>{line}</p>' if line else '')
        return f'<li class="dw-pc">{pic}<div class="in"><h3>{name}</h3><span class="role">{role}</span>{p}</div></li>'
    return (
        '<section class="dw-sec dw-people" id="wk-people" aria-labelledby="wk-people-h"><div class="dw-in">'
        '<p class="label">A family-owned hotel since 1985</p>'
        '<h2 class="dw-h2" id="wk-people-h">The people <em class="dw-u">you’ll work with</em></h2>'
        '<ul class="dw-pg">'
        + card(img('d-work-owner.webp', 'Dr. Andre Foote, owner of Negril FootePrints Hotel', 900, 1125, '50% 12%'),
               'Dr. Andre Foote', 'Owner', '“The core of this business is the family.”', q=True)
        + card(img('d-work-ramoy.webp', 'Ramoy F. McFarlane, General Manager, by the pool', 440, 440),
               'Ramoy F. McFarlane', 'General Manager')
        + card('<div class="dw-yr"><small>With us since</small><b>1996</b></div>',
               'Sherwin Brown', 'Operations Manager', 'Joined in 1996 and worked up from groundsman. Pictured with the team below.')
        + card(img('d-work-roberto.webp', 'Roberto Eupena Jr., Food &amp; Beverage Manager, in Gatsby’s Restaurant', 440, 440),
               'Roberto Eupena Jr.', 'Food &amp; Beverage Manager', 'In charge of the kitchen and the restaurants.')
        + '</ul></div></section>')


def careers(s):
    label = part(s, r'<p class="label" id="wk-careers-h">.*?</p>', 'careers rubric')
    h2 = title(s, 'careers', 'FootePrints')
    intro = part(s, r'<p>A family-owned hotel on Seven Mile Beach.*?</p>', 'careers intro')
    top = part(s, r'<button type="button" class="btn btn-main" data-job-open data-umami-event="work-careers-apply-top">.*?</button>', 'careers button (top)')
    look = part(s, r'<p class="ch-sub">What we look for</p><div class="wts">.*?</span></div></div>', 'careers: what we look for')
    hire = part(s, r'<p class="ch-sub">How we hire</p><ol class="stepper".*?</ol>', 'how we hire')
    notes = part(s, r'(?:<!--fxd:wk-roles-->.*?<!--/fxd:wk-roles-->)?<p class="wk-note">We contact applicants only.*?</p>', 'careers notes')
    btn = part(s, r'<button type="button" class="btn btn-main" data-job-open data-umami-event="work-careers-apply">.*?</button>', 'careers button')
    faq = part(s, FAQ_RX, 'questions about jobs')
    if 'wk-roles' not in notes:
        log.append('    !! NOT FOUND: the line about roles across the hotel (run fix_events_work_privacy.py first)')
    photo = ('<figure class="dw-car-ph">'
             + img('d-work-team.webp', 'Sherwin Brown, Operations Manager, seated, with six members of the hotel team above the beach', 540, 465)
             + '<figcaption>Sherwin Brown, Operations Manager (seated), with members of our team.</figcaption></figure>')
    return (
        '<section class="band dark dw-sec dw-car" id="wk-careers" aria-labelledby="wk-careers-h"><div class="dw-in">'
        f'<div class="dw-car-box">{photo}<div class="dw-car-t">{label}{h2}{intro}{look}<div class="dw-cta">{top}</div></div></div>'
        f'{hire}{notes}<div class="wk-cta">{btn}</div>{faq}'
        '</div></section>')


# ---------------------------------------------------------------- build
def build(h):
    # 0. our own assets out (they go back in at the end)
    h = re.sub(r'<link id="%s-font"[^>]*>' % SID, '', h)
    h = re.sub(r'<style id="%s-css">.*?</style>' % SID, '', h, flags=re.S)

    a = h.find('<header class="sec-hero"')
    b = h.find('<section class="band" id="wk-contacts"')
    if a < 0 or b < a:
        log.append('    !! NOT FOUND: first screen / contacts — nothing changed')
        return h
    v = h[a:b]
    built = 'class="dw-doors"' in v
    try:
        head = part(v, r'<header class="sec-hero".*?</header>', 'first screen')
        eyebrow = part(head, r'<span class="eyebrow">.*?</span>', 'eyebrow')
        h1 = part(head, r'<h1>.*?</h1>', 'title')
        lede = part(v, r'<p class="lede">.*?</p>', 'intro paragraph')
        m = re.search(r'<div class="hero-cta">.*?</div><!--/hero-cta-->', head, flags=re.S)
        cta = m.group(0) if m else ''
        nav = part(v, r'<nav class="navstrip.*?</nav>', 'navigation strip')
        s_cr, s_pr, s_ca = sec(v, 'wk-creators'), sec(v, 'wk-press'), sec(v, 'wk-careers')
        gallery, more = sec(v, 'wk-gallery'), sec(v, 'wk-more')
        if None in (s_cr, s_pr, s_ca, gallery, more):
            log.append('    !! NOT FOUND: one of the sections creators / press / careers / gallery / more')
            raise Miss('sections')
        b_cr, b_pr, b_ca = creators(s_cr), press(s_pr), careers(s_ca)
    except Miss:
        log.append('    !! the page is not as expected — nothing changed')
        return h

    # on-page navigation: the team gets its own link
    TEAM = '<a href="#wk-people" data-jump="wk-people" data-ev="onpage-work-team">The team</a>'
    if TEAM not in nav:
        m = re.search(r'<a href="#wk-careers"[^>]*>', nav)
        if m:
            nav = nav[:m.start()] + TEAM + nav[m.start():]
        else:
            log.append('    !! NOT FOUND: on-page navigation (the link to the team is left out)')

    # Get to know us: the Day Pass hours as decided on 16 Dec (7 AM – 10 PM)
    if 'Day Pass from $30, 9 AM – 5 PM' in more:
        more = more.replace('Day Pass from $30, 9 AM – 5 PM', 'Day Pass from $30, 7 AM – 10 PM')
        log.append('    Get to know us: Day Pass hours 9 AM – 5 PM -> 7 AM – 10 PM')

    header = f'<header class="sec-hero"><div class="cap"><div class="wrap">{eyebrow}{h1}{lede}{cta}</div></div></header>'
    new = (header + nav + doors() + b_cr + b_pr + people() + b_ca + gallery + more)
    log.append('    A1 header + title, A2 three doors, A3 creators, A4 press, B2 people, B3 careers: '
               + ('rebuilt' if built else 'built') + '; gallery and Get to know us kept')
    h = h[:a] + new + h[b:]

    if '</head>' in h:
        h = h.replace('</head>', FONT + CSS + '</head>', 1)
    else:
        log.append('    !! NOT FOUND: </head>')
    return h


def main():
    old = PAGE.read_text(encoding='utf-8')
    log.append('work-with-us')
    new = build(old)
    if new != old:
        PAGE.write_text(new, encoding='utf-8')
        log.append('    written')
    else:
        log.append('    no change')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
