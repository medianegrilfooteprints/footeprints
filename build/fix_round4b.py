#!/usr/bin/env python3
"""Round 4b of the owner's list of 17 Dec 2026 (evening): day-pass, celebrations, retreats, work-with-us.
Re-runnable: a second run changes nothing. Runs at the very END of the chain:
  ... -> rhythm_a -> rhythm_b -> rhythm_c -> polish_sitewide -> fix_round4a -> fix_round4b
  python3 build/fix_round4b.py
Always re-run it after any earlier script (rhythm_a.py rebuilds the Day Pass masonry, fix_round3.py and
fix_events_work_privacy.py put the coordinator's name back, design_work.py puts the second careers button back).
Nothing in public/assets is touched.

What it does
  4.1   Day Pass "Your day, in pictures": the masonry becomes the compact gallery of the home page
        ("A look around"): two staggered rows, the whole block inside one laptop screen; on a phone a strip that
        scrolls sideways, as on the home page. All 9 photos and captions kept (captions: on hover and in the viewer).
  10.8 / 11.3 / 12.6  Celebrations "Celebrations here", Retreats "Groups at FootePrints", Work with us
        "A look around FootePrints": the same compact gallery (CSS only, the markup of the earlier scripts stays,
        so the photo viewer of polish_sitewide.py keeps working). Each page keeps its own background.
  10.6  Celebrations: the line "Packages are for the wedding itself, plus 10% GCT ..." sits right under the
        wedding packages; "Good to know" is a block of its own.
  10.7  Celebrations: the event coordinator is not named ("our event coordinator" / "Weddings and events").
  12.5  Work with us, "Create with us" (where "Questions about collaborating" lives): the wave image is no longer
        stretched over the whole tall section; it sits at the top at its own proportions and fades into Deep Ocean.
  12.7  Work with us, Careers: one "Apply for a job" button (the one under "What we look for" stays).
"""
import pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'fix_round4b'
log = []


def note(s): log.append(s)


def section(h, sid):
    m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>.*?</section>' % re.escape(sid), h, flags=re.S)
    return (m.start(), m.end()) if m else None


# ------------------------------------------------------------------ the compact gallery (the look of the home page)
# layout: for every photo (in page order) its column and its place: t = top short, T = top tall, b = bottom short,
# B = bottom tall, F = the whole column. A column is 26 rows: short 11, tall 15.
ROWS = {'t': '1 / span 11', 'T': '1 / span 15', 'b': '16 / span 11', 'B': '12 / span 15', 'F': '1 / -1'}
GAL = {
    # page: (css prefix, [(column, place)], {photo number: object-position})
    'day-pass': ('#view-daypass #dp-gallery',
                 [(1, 't'), (1, 'B'), (2, 'T'), (2, 'b'), (3, 'F'), (4, 't'), (4, 'B'), (5, 'T'), (5, 'b')],
                 {5: '50% 46%', 7: '50% 62%', 8: '50% 40%', 9: '50% 34%'}),
    'celebrations': ('#view-events #ev-gallery',
                     [(1, 't'), (1, 'B'), (2, 'F'), (3, 'T'), (3, 'b'), (4, 'F')], {}),
    'retreats': ('#view-retreats #rt-gallery',
                 [(1, 't'), (1, 'B'), (2, 'F'), (3, 't'), (3, 'B'), (4, 'F')], {}),
    'work-with-us': ('#view-work #wk-gallery',
                     [(1, 't'), (1, 'B'), (2, 'F'), (3, 'T'), (3, 'b'), (4, 'F'), (5, 't'), (5, 'B')], {}),
}


def gal_css(page):
    P, lay, pos = GAL[page]
    cols = max(c for c, _ in lay)
    out = f'''
/* {SID}: the compact gallery (the look of "A look around" on the home page) */
{P} .gal-head .count{{display:none}}
{P} .gal-row{{--r4h:360px; --r4c:150px; display:grid!important; grid-auto-flow:column; grid-template-columns:none; grid-template-rows:repeat(26,minmax(0,1fr)); grid-auto-columns:var(--r4c); gap:0 8px!important; height:var(--r4h); margin-bottom:0!important; overflow-x:auto!important; overflow-y:hidden; scroll-snap-type:none; align-items:stretch}}
{P} .gal-row > .shot-card{{position:relative; flex:none!important; width:auto!important; height:auto!important; min-width:0; min-height:0; margin:0!important; aspect-ratio:auto!important; border-radius:10px!important; overflow:hidden; cursor:zoom-in; scroll-snap-align:none; background:rgba(22,52,58,.1)}}
{P} .gal-row > .shot-card img{{display:block; width:100%!important; height:100%!important; aspect-ratio:auto!important; object-fit:cover; border-radius:0!important; transition:transform .5s ease}}
{P} .gal-row > .shot-card:hover img{{transform:scale(1.03)}}
{P} .gal-row > .shot-card::after{{content:none}}
{P} .gal-row > .shot-card figcaption{{position:absolute; left:0; right:0; bottom:0; top:auto; z-index:1; margin:0; padding:34px 12px 11px; background:linear-gradient(180deg,rgba(10,44,50,0),rgba(10,44,50,.82)); font:400 14.5px/1.25 var(--display,"Fraunces",Georgia,serif); color:#fff; text-align:left; text-wrap:balance; opacity:0; pointer-events:none; transition:opacity .25s ease}}
@media (hover:hover){{ {P} .gal-row > .shot-card:hover figcaption, {P} .gal-row > .shot-card:focus-visible figcaption{{opacity:1}} }}
'''
    for i, (c, k) in enumerate(lay, 1):
        mb = '; margin-bottom:8px!important' if k in 'tT' else ''
        out += f'{P} .gal-row > .shot-card:nth-child({i}){{grid-column:{c}; grid-row:{ROWS[k]}{mb}}}\n'
    for i, v in pos.items():
        out += f'{P} .gal-row > .shot-card:nth-child({i}) img{{object-position:{v}}}\n'
    out += f'''@media (min-width:720px){{ {P} .gal-row{{--r4h:420px; --r4c:190px; gap:0 10px!important}} {P} .gal-row > .shot-card{{border-radius:12px!important}} }}
@media (min-width:900px){{
  /* laptop: every photo in view, the whole block inside one screen */
  {P} > .block{{padding-block:52px 56px!important}}
  {P} .gal-head, {P} .pz-head{{margin-bottom:24px!important}}
  {P} .gal-row{{--r4h:clamp(340px,calc(100vh - 360px),480px); grid-template-columns:repeat({cols},minmax(0,1fr)); grid-auto-columns:auto; gap:0 12px!important; overflow:visible!important}}
  {P} .gal-row > .shot-card:nth-child(n){{margin-bottom:0!important}}
'''
    for i, (c, k) in enumerate(lay, 1):
        if k in 'tT': out += f'  {P} .gal-row > .shot-card:nth-child({i}){{margin-bottom:12px!important}}\n'
    out += f'''}}
@media (prefers-reduced-motion:reduce){{ {P} .gal-row > .shot-card img, {P} .gal-row > .shot-card figcaption{{transition:none}} {P} .gal-row > .shot-card:hover img{{transform:none}} }}
'''
    return out


def photos_of(sec):
    return re.findall(r'<img src="([^"]+)" alt="([^"]*)"[^>]*>\s*<figcaption>(.*?)</figcaption>', sec, flags=re.S)


def check_gallery(h, page, sid):
    """CSS-only galleries: the markup of the earlier scripts must be what the CSS expects."""
    s = section(h, sid)
    if not s:
        note(f'    !! NOT FOUND: section #{sid}'); return
    sec = h[s[0]:s[1]]
    n, want = len(re.findall(r'<figure class="shot-card">', sec)), len(GAL[page][1])
    if 'class="swipe gal-row"' not in sec or n != want:
        note(f'    !! gallery #{sid}: {n} photos in a gal-row found, {want} expected (the layout needs a look)')
    else:
        note(f'    gallery #{sid}: compact, {n} photos (CSS)')


# ------------------------------------------------------------------ pages
def daypass(h):
    sid = 'dp-gallery'
    s = section(h, sid)
    if not s:
        note(f'    !! NOT FOUND: section #{sid}'); return h
    old = h[s[0]:s[1]]
    ph = photos_of(old)
    if len(ph) != 9:
        note(f'    !! gallery #{sid}: {len(ph)} photos found, 9 expected (all {len(ph)} kept; the layout needs a look)')
    if not ph: return h
    # the closing <!--/pz-h:dpg-h--> stays right after the pz-head: design_daypass.py searches from a pz-head to that comment
    new = (re.match(r'<section\b[^>]*>', old).group(0) +
           '<div class="wrap block dp-w"><div class="pz-head"><p class="pz-eb">Gallery</p><h2 class="pz-h2" id="dpg-h">Your day, <em>in pictures</em></h2></div><!--/pz-h:dpg-h-->'
           '<div class="swipe gal-row" aria-label="Photos: a day with the Day Pass">' +
           ''.join(f'<figure class="shot-card"><img src="{a}" alt="{b}" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure>' for a, b, c in ph) +
           '</div><!--/r4b:gal--></div></section>')
    note(f'    gallery #{sid}: compact, {len(ph)} photos' + (' (already done)' if new == old else ''))
    return h[:s[0]] + new + h[s[1]:]


NAME = [  # (old, new)
    ('<li><span>Jodi-Ann, our events coordinator, plans your wedding with you.</span></li>',
     '<li><span>Our event coordinator plans your wedding with you.</span></li>'),
    ('<p class="fxd-note">Jodi-Ann, our events coordinator, plans every event with you. ',
     '<p class="fxd-note">Our event coordinator plans every event with you. '),
    ('<p><strong>Jodi-Ann</strong>, our events coordinator, and a dedicated coordinator on the day.</p>',
     '<p><strong>Our event coordinator</strong>, and a dedicated coordinator on the day.</p>'),
    ('</svg>Jodi-Ann, weddings and events</span>', '</svg>Weddings and events</span>'),
]
FINE = re.compile(r'<p class="fine">(Packages are for the wedding itself.*?)</p>', re.S)
# the paragraph keeps its plain class: design_celebrations.py looks for <p class="fine"> when it is re-run
FINE_OWN = re.compile(r'<!--r4b:fine--><p class="fine">(.*?)</p><!--/r4b:fine-->', re.S)
FINE_AT = '</article></div></div></div><div class="dce-know">'


def celebrations(h):
    # 10.6 the packages line goes under the packages
    was = h
    own = FINE_OWN.search(h)
    t = FINE_OWN.sub('', h)
    m = FINE.search(t)
    t = FINE.sub('', t)
    text = m.group(1) if m else (own.group(1) if own else None)
    if text is None:
        note('    !! NOT FOUND: the line "Packages are for the wedding itself"')
    else:
        if t.count(FINE_AT) != 1:
            note('    !! NOT FOUND: the end of the wedding packages (the line stays where it was)')
        else:
            h = t.replace(FINE_AT, f'</article></div><!--r4b:fine--><p class="fine">{text}</p><!--/r4b:fine--></div></div><div class="dce-know">', 1)
            note('    10.6 packages line: under the wedding packages' + (' (already done)' if h == was else ''))
    # 10.7 the coordinator is not named
    k = 0
    for a, b in NAME:
        k += h.count(a); h = h.replace(a, b)
    note(f'    10.7 coordinator: {k} mention(s) rewritten' + (' (already done)' if not k else ''))
    check_gallery(h, 'celebrations', 'ev-gallery')
    return h


def retreats(h):
    check_gallery(h, 'retreats', 'rt-gallery')
    return h


# design_work.py needs the markup of BOTH buttons when it is re-run (without it, it drops its own CSS), so the second
# button is not deleted: it is kept inside an HTML comment, out of the page.
BTN2 = re.compile(r'<div class="wk-cta">(<button type="button" class="btn btn-main" data-job-open data-umami-event="work-careers-apply">(?:(?!-->).)*?</button>)</div>', re.S)


def work(h):
    check_gallery(h, 'work-with-us', 'wk-gallery')
    # 12.7 one "Apply for a job" button in Careers: the one under "What we look for" stays
    s = section(h, 'wk-careers')
    if not s:
        note('    !! NOT FOUND: section #wk-careers'); return h
    sec = h[s[0]:s[1]]
    if 'data-umami-event="work-careers-apply-top"' not in sec:
        note('    !! NOT FOUND: the first "Apply for a job" button of Careers (nothing removed)'); return h
    new, k = BTN2.subn(lambda m: '<!--r4b:btn2 ' + m.group(1) + ' /r4b:btn2-->', sec)
    if not k and '<!--r4b:btn2 ' not in sec:
        note('    !! NOT FOUND: the second "Apply for a job" button of Careers'); return h
    note('    12.7 Careers: ' + ('the second "Apply for a job" button taken out' if k else 'one "Apply for a job" button (already done)'))
    return h[:s[0]] + new + h[s[1]:]


EXTRA_CSS = {
'celebrations': '''
/* 10.6 the packages line sits with the packages; Good to know is its own block */
#view-events #ev-wed .dce-pkz .fine{max-width:880px; margin:24px auto 0; font-size:14px; line-height:1.6; text-align:center; color:var(--ink-soft,#4A5F63); text-wrap:pretty}
#view-events #ev-wed .dce-know > .dce-in > .ch-sub:first-child{margin-top:6px}
@media (min-width:900px){ #view-events #ev-wed .dce-pkz .fine{margin-top:30px} }
''',
'work-with-us': '''
/* 12.5 Create with us: the waves are never stretched. They sit at the top at their own proportions and fade into Deep Ocean */
#view-work .dw-cr{position:relative; isolation:isolate; background:var(--ocean-deep,#0A2C32)}
#view-work .dw-cr::before{content:""; position:absolute; z-index:-1; top:0; left:0; width:100%; height:max(112.5vw,1012px); max-height:100%; background:url(/img/d-daypass-waves-ocean.webp) center top / max(100%,900px) auto no-repeat; opacity:.5; -webkit-mask-image:linear-gradient(180deg,#000 0,#000 45%,transparent 100%); mask-image:linear-gradient(180deg,#000 0,#000 45%,transparent 100%); pointer-events:none}
''',
}


def assets(h, page):
    h = re.sub(r'<style id="%s-css">.*?</style>\n?' % SID, '', h, flags=re.S)
    if '</head>' not in h:
        note('    !! NOT FOUND: </head>'); return h
    css = gal_css(page) + EXTRA_CSS.get(page, '')
    return h.replace('</head>', f'<style id="{SID}-css">{css}</style>\n</head>', 1)


PAGES = [('day-pass', daypass), ('celebrations', celebrations), ('retreats', retreats), ('work-with-us', work)]


def main():
    for page, fn in PAGES:
        f = PUB / page / 'index.html'
        note(f'{page}/index.html')
        if not f.exists():
            note('    !! NOT FOUND: the page'); continue
        old = f.read_text(encoding='utf-8')
        new = assets(fn(old), page)
        if re.search(r'(?i)jodi', new): note('    !! the coordinator\'s name is still on the page')
        if new != old:
            f.write_text(new, encoding='utf-8'); note('    written')
        else:
            note('    no change')
    print('\n'.join(log))
    print(f'\n{SID}: {len(PAGES)} pages, {len([l for l in log if "!!" in l])} warnings')


if __name__ == '__main__':
    main()
