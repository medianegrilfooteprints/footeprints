#!/usr/bin/env python3
"""Site-wide design pass (17 Dec 2026): the chosen footer, the email-list popup and the new facts of 16 Dec.
Re-runnable: a second run changes nothing. Runs LAST in the chain:
  ... audit_fixes -> fix_* -> fix_sitewide -> design_home -> design_stay -> design_dining -> design_daypass -> design_spa
  -> design_plan_transfer -> design_soundscape -> design_celebrations -> design_retreats -> design_work
  -> menu_sync -> design_menus -> design_sitewide
  python3 build/design_sitewide.py
Always re-run it after fix_sitewide.py / home_edits.py (they rewrite Doctor Bird's answers) and after any script
that re-creates a page.

What it does (all 17 pages public/**/index.html, plus 404.html for the footer and the facts)
 1. Footer, variant B ("calm, centred", logo in the middle): logo, "Family-owned…", AAA Three Diamond, links to the
    sections, address, reservations email, "Book a room" (/stay/#rooms), the four social pills, the legal lines.
    Background: the original Impressions Ocean waves (/img/d-daypass-waves-ocean.webp, the whole image).
    The tag stays exactly <footer> (earlier scripts look for it). Soundscape keeps its own festival closing block
    and gets the same structure under it, in its warm palette.
 2. Email-list popup, variant A (photo on the left + form, thank-you state). Not on the five menu pages,
    the privacy policy and Work with us. Test hook: ?list=1 opens it at once.
 3. Privacy policy: the paragraph "Emails from us".
 4. Facts (General Manager, 16 Dec 2026): Day Pass 7 AM – 10 PM (pool and spa stay 9 AM – 5 PM); celebrations
    up to 120 guests. Pages + Doctor Bird (assets/bird.b2d484fe.js, patched in place like fix_sitewide.py does).
"""
import json, pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
BIRD = PUB / 'assets' / 'bird.b2d484fe.js'
SID = 'design_sitewide'
NO_POPUP = {'dining/breakfast', 'dining/lunch', 'dining/dinner', 'dining/drinks', 'dining/kids', 'privacy-policy', 'work-with-us'}
FORM_ID = 'QnrpYdX5T'   # the site's Formspark form (room request / local code); the popup posts form: "email-list"
log = []


def note(s): log.append(s)


def rep(t, old, new, name, required=False):
    assert old not in new, f'{name}: the new text contains the old one'
    if old in t:
        note(f'    {name}: {t.count(old)}')
        return t.replace(old, new)
    if required and new not in t:
        note(f'    !! NOT FOUND: {name}')
    return t


# ---------------------------------------------------------------- 1. footer
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_IG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/>'
        '<path d="M17.2 6.8h.01"/></svg>')
I_TT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4v10.5a3.5 3.5 0 1 1-3.5-3.5M14 4c.4 2.6 2 4.2 4.5 4.5"/></svg>'
I_FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 21v-8h3l.5-3.5H14V7.5c0-1 .5-1.5 1.6-1.5h1.9V3h-2.6C12.5 3 11 4.500 11 7v2.500H8V13h3v8"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5a7 7 0 1 0-14 0C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
I_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg>'
I_AAA = '<svg viewBox="0 0 40 14" aria-hidden="true"><path d="M7 1l5 6-5 6-5-6zM20 1l5 6-5 6-5-6zM33 1l5 6-5 6-5-6z"/></svg>'

NAV = [('Stay', '/stay/', 'stay'), ('Day Pass', '/day-pass/', 'daypass'), ('Dining', '/dining/', 'dining'), ('Spa', '/spa/', 'spa'),
       ('Soundscape', '/soundscape/', 'soundscape'), ('Celebrations', '/celebrations/', 'events'), ('Retreats', '/retreats/', 'retreats'),
       ('Work with us', '/work-with-us/', 'work')]
SOC = [('Instagram · Hotel', 'https://www.instagram.com/negrilfooteprintshotel/', 'ig-hotel', I_IG),
       ('Instagram · Dining', 'https://www.instagram.com/footeprints_dining/', 'ig-dining', I_IG),
       ('TikTok', 'https://www.tiktok.com/@negrilfooteprintshotel', 'tiktok', I_TT),
       ('Facebook', 'https://www.facebook.com/footeprintsnegril', 'facebook', I_FB)]


def footer_inner(ss_pill='', logo_event='footer-home'):
    nav = ''.join(f'<a href="{h}" data-umami-event="footer-{e}">{n}</a>' for n, h, e in NAV)
    soc = ss_pill + ''.join(f'<a class="dsw-f-pill" href="{h}" target="_blank" rel="noopener" data-umami-event="{e}">{i}<span>{n}</span></a>'
                            for n, h, e, i in SOC)
    return (
        f'<div class="dsw-f{" dsw-f-ss" if ss_pill else ""}">'
        f'<a class="dsw-f-logo" href="/" data-umami-event="{logo_event}"><img src="/img/logo-white.png" alt="Negril FootePrints Hotel — home" '
        'width="210" height="109" loading="lazy" decoding="async"></a>'
        '<p class="dsw-f-fam">Family-owned on Seven Mile Beach since 1985</p>'
        f'<p class="dsw-f-aaa">{I_AAA}<span>AAA Three Diamond</span></p>'
        f'<nav class="dsw-f-nav" aria-label="Sections of the site">{nav}</nav>'
        '<div class="dsw-f-contact">'
        f'<p class="dsw-f-ic">{I_PIN}<span>Norman Manley Boulevard, Negril, Jamaica</span></p>'
        f'<a class="dsw-f-ic" href="mailto:reservations@negrilfooteprints.com" data-umami-event="footer-email">{I_MAIL}'
        '<span>reservations@negrilfooteprints.com</span></a>'
        f'<a class="dsw-f-btn" href="/stay/#rooms" data-umami-event="footer-book">Book a room {ARROW}</a>'
        '</div>'
        f'<div class="dsw-f-soc">{soc}</div>'
        '<div class="dsw-f-legal">'
        '<p><span>Owned and operated by <span class="dsw-nw">Foote Prints on the Sands Hotel Limited</span></span>'
        '<i aria-hidden="true"> · </i><span>All prices in US dollars (USD)</span></p>'
        '<p><span>© 2026 Negril FootePrints Hotel. All rights reserved.</span> '
        '<span><a href="/privacy-policy/" data-umami-event="footer-privacy">Privacy policy</a></span>'
        '<i aria-hidden="true"> · </i><span>Website design &amp; development by '
        '<a href="https://www.instagram.com/kari_gall_ja/" target="_blank" rel="noopener" data-umami-event="credit-karina">Karina Galliamova</a></span></p>'
        '</div></div>')


def footer(t, rel):
    a = t.find('<footer'); b = t.find('</footer>', a)
    if a < 0 or b < 0 or t.count('<footer') != 1:
        note('    !! NOT FOUND: one <footer> … </footer>'); return t
    old = t[a:b + 9]
    if rel == 'soundscape':
        m = re.match(r'<footer class="ss-footer">(.*?<div class="ss-f-by">.*?</div>)', old, flags=re.S)
        p = re.search(r'<a class="(?:pill pill-ss|dsw-f-pill dsw-f-pill-ss)"[^>]*>(<svg.*?</svg>)<span>Soundscape</span></a>', old, flags=re.S)
        if not m or not p or 'ss-f-logo' not in m.group(1) or 'ss-sun' not in m.group(1):
            note('    !! NOT FOUND: Soundscape footer pieces — footer left as it is'); return t
        pill = ('<a class="dsw-f-pill dsw-f-pill-ss" href="https://www.instagram.com/soundscape.ja/" target="_blank" rel="noopener" '
                f'data-umami-event="ig-soundscape">{p.group(1)}<span>Soundscape</span></a>')
        new = '<footer class="ss-footer">' + m.group(1) + footer_inner(pill, 'ss-footer-hotel') + '</footer>'
    else:
        new = '<footer>' + footer_inner() + '</footer>'
    if new != old: note('    footer: variant B')
    return t[:a] + new + t[b + 9:]


CSS_FOOT = r'''
/* design_sitewide.py (17 Dec 2026): footer B (calm, centred) + the email-list popup */
body footer:not(.ss-footer){margin-top:0; padding:0; text-align:center; color:#fff;
  background:linear-gradient(rgba(10,44,50,.42),rgba(10,44,50,.42)), #0A2C32 url(/img/d-daypass-waves-ocean.webp) center/cover no-repeat}
.dsw-f{box-sizing:border-box; width:100%; max-width:1228px; margin:0 auto; padding:52px 22px 30px; text-align:center; font-family:var(--body,'Figtree',sans-serif); -webkit-font-smoothing:antialiased}
.dsw-f *{box-sizing:border-box}
.dsw-f a{color:inherit; text-decoration:none}
.dsw-f a:focus-visible{outline:2px solid #7DD3BC; outline-offset:3px; border-radius:6px}
.dsw-f svg{fill:none; stroke:currentColor; stroke-width:1.6; stroke-linecap:round; stroke-linejoin:round; flex:none}
.dsw-f .dsw-f-logo{display:block; width:180px; margin:0 auto 24px}
.dsw-f .dsw-f-logo img{display:block; width:100%; height:auto; margin:0}
.dsw-f p{margin:0}
.dsw-f .dsw-f-fam{max-width:290px; margin:0 auto 16px; font-family:var(--display,'Fraunces',serif); font-weight:350; font-size:23px; line-height:1.3; letter-spacing:-.01em; color:#fff}
.dsw-f .dsw-f-aaa{display:inline-flex; align-items:center; gap:10px; font-weight:600; font-size:12px; line-height:1; letter-spacing:.2em; text-transform:uppercase; white-space:nowrap; color:#7DD3BC}
.dsw-f .dsw-f-aaa svg{width:40px; height:14px}
.dsw-f-nav{display:grid; grid-template-columns:1fr 1fr; margin:36px 0 30px; border-top:1px solid rgba(255,255,255,.16)}
.dsw-f-nav a{display:flex; align-items:center; justify-content:center; min-height:54px; padding:6px 4px; border-bottom:1px solid rgba(255,255,255,.16); font-size:16.5px; line-height:1.3; color:#fff}
.dsw-f-nav a:hover{color:#7DD3BC}
.dsw-f-contact{display:flex; flex-direction:column; align-items:center; gap:4px}
.dsw-f .dsw-f-ic{display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:44px; font-size:15.5px; line-height:1.45; color:rgba(255,255,255,.9); overflow-wrap:anywhere}
.dsw-f .dsw-f-ic svg{width:19px; height:19px; color:#7DD3BC}
.dsw-f a.dsw-f-ic:hover span{text-decoration:underline; text-underline-offset:4px}
.dsw-f .dsw-f-btn{order:-1; display:flex; align-items:center; justify-content:center; gap:10px; width:100%; max-width:420px; height:52px; margin:0 0 18px; padding:0 28px; border-radius:999px; background:#7DD3BC; color:#0A2C32; font-weight:600; font-size:16px; line-height:1; white-space:nowrap}
.dsw-f .dsw-f-btn:hover{background:#93dcc8}
.dsw-f .dsw-f-btn svg{width:18px; height:18px}
.dsw-f-soc{display:flex; flex-wrap:wrap; justify-content:center; gap:10px; margin:22px 0 40px}
.dsw-f .dsw-f-pill{display:inline-flex; align-items:center; gap:8px; min-height:44px; padding:0 16px; border:1px solid rgba(255,255,255,.3); border-radius:999px; font-weight:500; font-size:14px; line-height:1; color:#fff}
.dsw-f .dsw-f-pill:hover{background:rgba(255,255,255,.1)}
.dsw-f .dsw-f-pill svg{width:17px; height:17px}
.dsw-f-legal{border-top:1px solid rgba(255,255,255,.16); padding-top:24px}
.dsw-f .dsw-f-legal p{font-size:12.5px; line-height:1.6; color:rgba(255,255,255,.72)}
.dsw-f .dsw-f-legal p > span{display:block; margin-top:6px}
.dsw-f .dsw-f-legal i{display:none; font-style:normal}
.dsw-f .dsw-f-legal a{display:inline-block; padding:4px 0; color:rgba(255,255,255,.9); text-decoration:underline; text-underline-offset:3px; text-decoration-color:rgba(125,211,188,.7)}
.dsw-f .dsw-f-legal a:hover{color:#7DD3BC}
.dsw-nw{white-space:nowrap}
/* room for the sticky bottom bar and the floating buttons: nothing covers the last lines */
body footer:not(.ss-footer){padding-bottom:calc(64px + env(safe-area-inset-bottom,0px))}
body .view.has-bar footer:not(.ss-footer), body .menu-view.has-bar footer:not(.ss-footer){padding-bottom:calc(88px + env(safe-area-inset-bottom,0px))}
@media (min-width:760px){
  .dsw-f{padding:76px 24px 30px}
  .dsw-f .dsw-f-logo{width:210px; margin-bottom:30px}
  .dsw-f .dsw-f-fam{max-width:none; font-size:30px; line-height:1.25}
  .dsw-f-nav{display:flex; flex-wrap:wrap; justify-content:center; gap:0 34px; margin:44px 0 40px; padding:13px 0; border-bottom:1px solid rgba(255,255,255,.16)}
  .dsw-f-nav a{min-height:46px; padding:0; border:0}
  .dsw-f-contact{flex-direction:row; flex-wrap:wrap; justify-content:center; gap:12px 40px; margin-bottom:30px}
  .dsw-f .dsw-f-btn{order:0; width:auto; margin:0}
  .dsw-f-soc{margin:0 0 56px}
  .dsw-f .dsw-f-legal p > span{display:inline; margin:0}
  .dsw-f .dsw-f-legal i{display:inline}
  .dsw-f .dsw-f-legal p + p{margin-top:4px}
}
/* Soundscape: the same structure in the festival's warm palette */
.ss-footer .dsw-f{padding:26px 0 0}
.ss-footer .dsw-f .dsw-f-fam{font-family:var(--ss-head,Georgia,serif); font-weight:400; color:var(--sand,#fbf7e1)}
.ss-footer .dsw-f .dsw-f-aaa, .ss-footer .dsw-f .dsw-f-ic svg{color:var(--peach,#f6c391)}
.ss-footer .dsw-f-nav, .ss-footer .dsw-f-nav a, .ss-footer .dsw-f-legal{border-color:rgba(251,247,225,.2)}
.ss-footer .dsw-f-nav a{color:var(--sand,#fbf7e1)}
.ss-footer .dsw-f-nav a:hover, .ss-footer .dsw-f .dsw-f-legal a:hover{color:var(--peach,#f6c391)}
.ss-footer .dsw-f .dsw-f-ic{color:rgba(251,247,225,.9)}
.ss-footer .dsw-f .dsw-f-btn{background:transparent; border:1.4px solid rgba(251,247,225,.7); color:var(--sand,#fbf7e1)}
.ss-footer .dsw-f .dsw-f-btn:hover{background:rgba(251,247,225,.1)}
.ss-footer .dsw-f .dsw-f-pill{border-color:rgba(251,247,225,.3); color:var(--sand,#fbf7e1)}
.ss-footer .dsw-f .dsw-f-pill-ss{background:var(--peach,#f6c391); border-color:var(--peach,#f6c391); color:var(--dusk,#381608); font-weight:600}
.ss-footer .dsw-f .dsw-f-pill-ss svg{fill:revert-layer; stroke:revert-layer}
.ss-footer .dsw-f .dsw-f-legal p{color:rgba(251,247,225,.7)}
.ss-footer .dsw-f .dsw-f-legal a{color:var(--sand,#fbf7e1); text-decoration-color:rgba(246,195,145,.7)}
.ss-footer .dsw-f a:focus-visible{outline-color:var(--peach,#f6c391)}
'''

# ---------------------------------------------------------------- 2. the email-list popup
POP = (
    '<dialog class="dsw-pop" id="dsw-pop" role="dialog" aria-modal="true" aria-labelledby="dsw-pop-h" aria-describedby="dsw-pop-t">'
    '<button type="button" class="dsw-pop-x" data-dsw-close aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>'
    '<div class="dsw-pop-ph"><img src="/img/d-soundscape-skywalk.webp" alt="Sunset over the sea, seen from the Skywalk at Negril FootePrints Hotel" '
    'width="960" height="1200" loading="lazy" decoding="async"></div>'
    '<div class="dsw-pop-in">'
    '<form id="dsw-pop-form" novalidate>'
    '<p class="dsw-pop-eb">Before you go</p>'
    '<div class="dsw-pop-h" id="dsw-pop-h" role="heading" aria-level="2">Be the first to see <em>our offers</em></div>'
    '<p class="dsw-pop-tx" id="dsw-pop-t">Join our email list and you’ll hear about every offer from Negril FootePrints Hotel before anyone else.</p>'
    '<div class="dsw-pop-ff">'
    '<label for="dsw-pop-name">First name</label>'
    '<input id="dsw-pop-name" name="name" type="text" autocomplete="given-name" maxlength="60" placeholder="Your first name" required aria-describedby="dsw-pop-name-e">'
    '<p class="dsw-pop-fe" id="dsw-pop-name-e" hidden>Please add your first name.</p>'
    '<label for="dsw-pop-email">Email</label>'
    '<input id="dsw-pop-email" name="email" type="email" inputmode="email" autocomplete="email" maxlength="120" placeholder="you@example.com" required aria-describedby="dsw-pop-email-e">'
    '<p class="dsw-pop-fe" id="dsw-pop-email-e" hidden>Please check your email address.</p>'
    '<div class="dsw-pop-hp" aria-hidden="true"><label for="dsw-pop-hp">Leave this field empty</label>'
    '<input id="dsw-pop-hp" name="_honeypot" type="text" tabindex="-1" autocomplete="off"></div>'
    '</div>'
    '<p class="dsw-pop-cons">By joining, you agree to receive emails from Negril FootePrints Hotel about its offers. You can unsubscribe at any time. '
    '<a href="/privacy-policy/">Privacy policy</a></p>'
    '<p class="dsw-pop-err" id="dsw-pop-err" role="alert" hidden></p>'
    '<button type="submit" class="dsw-pop-btn" id="dsw-pop-send" data-umami-event="list-join">Add me to the list</button>'
    '<button type="button" class="dsw-pop-no" data-dsw-close data-umami-event="list-no">No, thanks</button>'
    '</form>'
    '<div class="dsw-pop-done" id="dsw-pop-done" hidden>'
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8 12.5 3 3 5-6"/></svg>'
    '<div class="dsw-pop-h" id="dsw-pop-done-h" role="heading" aria-level="2" tabindex="-1">Thank you. You’re on the list.</div>'
    '<p class="dsw-pop-tx">You’ll hear about every offer from Negril FootePrints Hotel before anyone else.</p>'
    '<button type="button" class="dsw-pop-back" data-dsw-close>Back to the site</button>'
    '</div>'
    '</div></dialog>')

CSS_POP = r'''
dialog.dsw-pop{box-sizing:border-box; position:fixed; inset:0; margin:auto 14px calc(14px + env(safe-area-inset-bottom,0px)); width:auto; max-width:none; height:fit-content; max-height:calc(100vh - 28px); max-height:calc(100dvh - 28px);
  padding:0; border:0; border-radius:24px; overflow:auto; overscroll-behavior:contain; background:#FDFCFA; color:#16343A; box-shadow:0 30px 80px rgba(10,44,50,.45); font-family:var(--body,'Figtree',sans-serif); font-size:16px; line-height:1.55; text-align:left; -webkit-font-smoothing:antialiased}
dialog.dsw-pop:not([open]){display:none}
dialog.dsw-pop::backdrop{background:rgba(10,44,50,.62)}
.dsw-pop *{box-sizing:border-box}
.dsw-pop-x{position:absolute; right:12px; top:12px; z-index:3; display:grid; place-items:center; width:44px; height:44px; padding:0; border:0; border-radius:50%; background:rgba(253,252,250,.92); color:#16343A; cursor:pointer}
.dsw-pop-x svg{width:18px; height:18px; fill:none; stroke:currentColor; stroke-width:1.8; stroke-linecap:round}
.dsw-pop-ph{position:relative; height:130px; background:#EFEBE3}
.dsw-pop-ph img{position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:50% 46%; display:block}
.dsw-pop-in{padding:22px 22px 18px}
.dsw-pop p{margin:0}
.dsw-pop .dsw-pop-eb{font-weight:600; font-size:12px; line-height:1.2; letter-spacing:.24em; text-transform:uppercase; color:#0C4A3F}
.dsw-pop .dsw-pop-h{margin:10px 0 8px; font-family:var(--display,'Fraunces',serif); font-weight:350; font-size:27px; line-height:1.12; letter-spacing:-.01em; color:#16343A; text-wrap:balance; outline:0}
.dsw-pop .dsw-pop-h em{font-style:italic; font-weight:300; white-space:nowrap; background:linear-gradient(#7DD3BC,#7DD3BC) no-repeat 0 96%/100% 2px; padding-bottom:2px}
.dsw-pop .dsw-pop-tx{font-size:15px; color:#4A5F63}
.dsw-pop-ff{display:grid; margin:16px 0 12px}
.dsw-pop-ff label{display:block; margin:0 0 7px; font-weight:600; font-size:12.5px; line-height:1.2; color:#16343A}
.dsw-pop-ff input{display:block; width:100%; height:48px; margin:0 0 10px; padding:0 16px; border:1.3px solid rgba(22,52,58,.32); border-radius:14px; background:#fff; color:#16343A; font:inherit; font-size:16px}
.dsw-pop-ff input::placeholder{color:#7b8b8d}
.dsw-pop-ff input:focus-visible{outline:2px solid #0C4A3F; outline-offset:1px}
.dsw-pop-ff input[aria-invalid="true"]{border-color:#a3341f}
.dsw-pop .dsw-pop-fe{margin:-4px 0 10px; font-size:13px; line-height:1.4; color:#a3341f}
.dsw-pop-hp{position:absolute; left:-9999px; width:1px; height:1px; overflow:hidden}
.dsw-pop .dsw-pop-cons{margin:0 0 12px; font-size:12.5px; line-height:1.5; color:#4A5F63}
.dsw-pop .dsw-pop-cons a{color:#0C4A3F; text-decoration:underline; text-underline-offset:3px; white-space:nowrap}
.dsw-pop .dsw-pop-err{margin:0 0 12px; padding:10px 14px; border-radius:12px; background:#f7e9e5; font-size:14px; line-height:1.45; color:#7c2514}
.dsw-pop .dsw-pop-err a{color:inherit; text-decoration:underline}
.dsw-pop-btn{display:flex; align-items:center; justify-content:center; width:100%; height:52px; padding:0 28px; border:0; border-radius:999px; background:#7DD3BC; color:#0A2C32; font:inherit; font-weight:600; font-size:16px; line-height:1; cursor:pointer}
.dsw-pop-btn:hover{background:#93dcc8}
.dsw-pop-btn[disabled]{opacity:.65; cursor:default}
.dsw-pop-no, .dsw-pop-back{display:block; min-height:44px; margin:4px auto 0; padding:8px 14px; border:0; background:none; color:#4A5F63; font:inherit; font-size:14.5px; text-decoration:underline; text-underline-offset:4px; cursor:pointer}
.dsw-pop-back{margin:14px 0 0; padding-left:0; font-weight:600; font-size:15px; color:#0C4A3F}
.dsw-pop button:focus-visible, .dsw-pop a:focus-visible{outline:2px solid #0C4A3F; outline-offset:2px}
.dsw-pop-done{padding:8px 0 6px}
.dsw-pop-done > svg{display:block; width:34px; height:34px; margin-bottom:14px; fill:none; stroke:#0C4A3F; stroke-width:1.6; stroke-linecap:round; stroke-linejoin:round}
.dsw-pop [hidden]{display:none!important}
@media (min-width:760px){
  dialog.dsw-pop{margin:auto; width:min(900px,calc(100vw - 48px))}
  dialog.dsw-pop[open]{display:grid; grid-template-columns:380px minmax(0,1fr)}
  .dsw-pop-ph{height:auto; min-height:520px}
  .dsw-pop-ph img{object-position:50% 50%}
  .dsw-pop-in{display:flex; flex-direction:column; justify-content:center; padding:46px 46px 30px}
  .dsw-pop .dsw-pop-h{margin:14px 0 12px; font-size:34px}
  .dsw-pop .dsw-pop-tx{font-size:16.5px}
  .dsw-pop-ff{margin:22px 0 14px}
  .dsw-pop-ff input{height:50px; margin-bottom:12px}
  .dsw-pop .dsw-pop-cons{margin-bottom:16px}
  .dsw-pop-x{right:14px; top:14px; background:rgba(22,52,58,.07)}
}
@media (prefers-reduced-motion:no-preference){
  dialog.dsw-pop[open]{animation:dsw-pop-in .28s ease-out}
  @keyframes dsw-pop-in{from{opacity:0; transform:translateY(14px)} to{opacity:1; transform:none}}
}
'''

JS_POP = r'''
(function(){  // design_sitewide.py: the email-list popup. Once per visitor per 30 days, never after joining. Test: ?list=1
  var dlg = document.getElementById('dsw-pop'); if (!dlg || !dlg.showModal) return;
  var form = document.getElementById('dsw-pop-form'), done = document.getElementById('dsw-pop-done'), err = document.getElementById('dsw-pop-err'),
      btn = document.getElementById('dsw-pop-send'), html = document.documentElement;
  var SEEN = 'fp-list-seen', DONE = 'fp-list-done', DAYS = 30, t0 = Date.now(), shown = false, prev = null, test = false;
  function get(k){ try { return localStorage.getItem(k); } catch(e){ return null; } }
  function set(k, v){ try { localStorage.setItem(k, v); } catch(e){} }
  function track(n, d){ if (window.umami && typeof window.umami.track === 'function') { try { window.umami.track(n, d); } catch(e){} } }
  function busy(){
    if (document.querySelector('dialog[open]') || html.classList.contains('sheet-open')) return true;       // a sheet, Doctor Bird, a photo
    var m = document.getElementById('fp-menu'); if (m && !m.hidden) return true;                                // the menu drawer
    var c = document.getElementById('cookie'); if (c && !c.hidden) return true;                                 // cookie bar not answered yet
    var a = document.activeElement; if (a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)) return true;          // typing in a form
    return document.hidden;
  }
  function allowed(){
    if (shown || get(DONE)) return false;
    var s = parseInt(get(SEEN) || '0', 10);
    return !(s && Date.now() - s < DAYS * 864e5);
  }
  function open(why){
    if (dlg.open) return;
    shown = true; prev = document.activeElement;
    form.hidden = false; done.hidden = true; err.hidden = true;
    try { dlg.showModal(); } catch(e){ return; }
    html.classList.add('sheet-open'); dlg.scrollTop = 0;
    if (!test) set(SEEN, String(Date.now()));
    track('list-popup-open', {why: why});
  }
  function close(){ if (dlg.open) dlg.close(); }
  dlg.addEventListener('close', function(){
    if (!document.querySelector('dialog[open]')) html.classList.remove('sheet-open');
    if (prev && prev.focus && document.contains(prev)) { try { prev.focus(); } catch(e){} }
  });
  dlg.addEventListener('click', function(e){
    if (e.target === dlg || (e.target.closest && e.target.closest('[data-dsw-close]'))) close();   // the backdrop, ×, "No, thanks"
  });
  dlg.addEventListener('keydown', function(e){   // keep Tab inside (older browsers), Esc is the dialog's own
    if (e.key !== 'Tab') return;
    var f = Array.prototype.filter.call(dlg.querySelectorAll('a[href],button,input'), function(x){ return x.tabIndex >= 0 && !x.disabled && x.offsetParent !== null; });
    if (!f.length) return;
    var a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
    else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  });

  function bad(input, on){
    var m = document.getElementById(input.id + '-e');
    if (on) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid');
    if (m) m.hidden = !on;
    return on;
  }
  Array.prototype.forEach.call(form.querySelectorAll('input[required]'), function(i){ i.addEventListener('input', function(){ bad(i, false); }); });
  form.addEventListener('submit', function(e){
    e.preventDefault(); err.hidden = true;
    var n = form.elements['name'], m = form.elements['email'], name = n.value.replace(/\s+/g, ' ').trim(), mail = m.value.trim();
    var b1 = bad(n, !name), b2 = bad(m, !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail));
    if (b1) { n.focus(); return; }
    if (b2) { m.focus(); return; }
    function ok(){
      set(DONE, String(Date.now()));
      document.getElementById('dsw-pop-done-h').textContent = 'Thank you, ' + name + '. You’re on the list.';
      form.hidden = true; done.hidden = false; dlg.scrollTop = 0; document.getElementById('dsw-pop-done-h').focus();
      track('list-join-done');
    }
    if (form.elements['_honeypot'].value) { ok(); return; }   // a robot: nothing is sent
    var data = {'form': 'email-list', 'First name': name, 'email': mail, 'Page': location.origin + location.pathname,
      '_email': {subject: 'Email list: ' + name + ' joined', from: 'FootePrints website'}};
    var opt = {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'}, body: JSON.stringify(data)};
    var send = typeof window.fpPost === 'function' ? window.fpPost('__FORM__', data) : fetch('https://submit-form.com/__FORM__', opt);
    btn.disabled = true; btn.textContent = 'Sending…';
    send.then(function(r){ if (!r.ok) throw new Error('HTTP ' + r.status); btn.disabled = false; btn.textContent = 'Add me to the list'; ok(); })
      .catch(function(x){
        btn.disabled = false; btn.textContent = 'Add me to the list';
        err.innerHTML = 'Something went wrong. Please try again or email <a href="mailto:reservations@negrilfooteprints.com">reservations@negrilfooteprints.com</a>.';
        err.hidden = false; track('list-join-fail', {why: String(x && x.message || x).slice(0, 60)});
      });
  });

  if (/[?&]list=1(&|$)/.test(location.search)) { test = true; setTimeout(function(){ open('test'); }, 300); return; }
  if (!allowed()) return;
  var fine = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (fine) {   // laptop: the pointer leaves through the top of the window, after 10 seconds on the page
    document.addEventListener('mouseout', function(e){
      if (e.relatedTarget || e.clientY > 0) return;
      if (Date.now() - t0 < 10000 || !allowed() || busy()) return;
      open('exit');
    });
  } else {      // phone: 45 seconds on the page and more than half of it scrolled
    var deep = false, timer = null;
    function depth(){ var d = document.documentElement, max = d.scrollHeight - window.innerHeight; return max > 0 ? (window.pageYOffset || d.scrollTop) / max : 0; }
    function check(){
      if (depth() > 0.5) deep = true;
      if (!deep || Date.now() - t0 < 45000 || !allowed()) return;
      if (busy()) return;
      if (timer) { clearInterval(timer); timer = null; }
      window.removeEventListener('scroll', check);
      open('time-scroll');
    }
    window.addEventListener('scroll', check, {passive: true});
    timer = setInterval(check, 3000);
  }
})();
'''.replace('__FORM__', FORM_ID)


def strip_own(t):
    t = re.sub(r'<style id="%s-css">.*?</style>\n?' % SID, '', t, flags=re.S)
    t = re.sub(r'<!--dsw:pop-->.*?<!--/dsw:pop-->\n?', '', t, flags=re.S)
    t = re.sub(r'<script id="%s-js">.*?</script>\n?' % SID, '', t, flags=re.S)
    return t


def put(t, block, before):
    i = t.rfind(before)
    if i < 0: note(f'    !! NOT FOUND: {before}'); return t
    return t[:i] + block + t[i:]


# ---------------------------------------------------------------- 3. privacy policy
PP = ('<!--dsw:pp-emails--><h3>Emails from us</h3>\n'
      '<p>If you join our email list through the form on this website, we keep your first name and email address and email you about offers '
      'from Negril FootePrints Hotel. Every email says how to unsubscribe, and you can ask us to take you off the list at any time: write to '
      '<a href="mailto:reservations@negrilfooteprints.com">reservations@negrilfooteprints.com</a>.</p>\n<!--/dsw:pp-emails-->')
PP_ANCHOR = '<h3>Bookings on other services</h3>'


def privacy(t):
    t = re.sub(r'<!--dsw:pp-emails-->.*?<!--/dsw:pp-emails-->', '', t, flags=re.S)
    if PP_ANCHOR not in t: note('    !! NOT FOUND: privacy: "Bookings on other services"'); return t
    t = t.replace(PP_ANCHOR, PP + PP_ANCHOR, 1); note('    privacy: "Emails from us"')
    t2 = re.sub(r'(<p class="upd">Last updated: )[^<]*(</p>)', r'\g<1>17 December 2026\2', t)
    if t2 == t and 'Last updated: 17 December 2026' not in t: note('    !! NOT FOUND: privacy: "Last updated"')
    return t2


# ---------------------------------------------------------------- 4. facts on the pages
def facts(t, rel):
    t = rep(t, '<span class="d">Beach, infinity pool and loungers, 9 AM – 5 PM</span>',
            '<span class="d">Beach, infinity pool and loungers · 7 AM – 10 PM</span>', 'menu drawer: Day Pass 7 AM – 10 PM', required=True)
    t = rep(t, 'Day Pass from $30, 9 AM – 5 PM', 'Day Pass from $30, 7 AM – 10 PM', 'Make more of it: Day Pass 7 AM – 10 PM')
    t = rep(t, '<div><dt>Day Pass</dt><dd>Beach and pool, 9 AM – 5 PM</dd></div>',
            '<div><dt>Day Pass</dt><dd>Beach 7 AM – 10 PM, pool 9 AM – 5 PM</dd></div>', 'Good to know: Day Pass hours', required=(rel == 'stay'))
    t = rep(t, '<option>101–150</option>', '<option>101–120</option>', 'celebration request: 101–120 guests', required=True)
    body = re.sub(r'<script\b.*?</script>', '', t, flags=re.S)
    for w in ('101–150', '150 guests', 'guests, to the whole hotel', 'Day Pass from $30, 9 AM', 'loungers, 9 AM – 5 PM', 'QR code'):
        if w in body: note(f'    !! still on the page: {w}')
    return t


# ---------------------------------------------------------------- 4b. Doctor Bird
def strip(h): return re.sub(r'<[^>]+>', ' ', h)   # the way home_edits.py / fix_sitewide.py fill "a" from "h"


B_REP = [  # (old, new, what) — in every answer
    ('daily <strong>9 AM – 5 PM</strong>:</p>',
     'daily <strong>7 AM – 10 PM</strong>. The infinity pool is open 9 AM – 5 PM, with a lifeguard on duty.</p>', 'Day Pass hours'),
    ('reserve online, get your QR code by email (nothing is charged online), arrive any time from 9 AM, show your QR code at the front desk and pay by card.',
     'reserve online (nothing is charged online), arrive any time from 7 AM and pay at the hotel by card.', 'Day Pass: how it works, no QR code'),
    ('The Day Pass ends at 5 PM, but nobody will rush you: stay for the sunset and dinner at Gatsby’s from 6 PM.',
     'You can stay until 10 PM, and you’re welcome to have dinner at Gatsby’s Restaurant, from 6 PM.', 'Day Pass: stay until 10 PM'),
    ('whether you arrive at 9 AM or 1 PM, and whether you leave at noon or at 5.',
     'whether you arrive at 7 AM or 1 PM, and whether you leave at noon or stay for dinner.', 'Day Pass: same price all day'),
    ('<strong>Day Pass</strong> and <strong>Audrey’s Spa</strong>: daily, 9 AM – 5 PM.',
     '<strong>Day Pass</strong>: daily, 7 AM – 10 PM. <strong>Audrey’s Spa</strong> and the <strong>infinity pool</strong>: daily, 9 AM – 5 PM.', 'opening hours'),
    ('daily from 9 AM to 5 PM.', 'daily from 7 AM to 10 PM.', 'Day Pass booking route'),
    ('to <strong>a larger celebration with the whole hotel</strong>, with <strong>all 32 rooms</strong> for your guests: tell us your number and we’ll tell you what works.',
     'to <strong>a celebration for up to 120 guests</strong>, with <strong>all 32 rooms</strong> for your guests.', 'weddings: up to 120 guests'),
    ('to <strong>a larger celebration with the whole hotel</strong>: tell us your number and we’ll tell you what works.',
     'to a reception for <strong>up to 120 guests</strong>.', 'how many guests: up to 120'),
    ('<strong>bigger weddings</strong> are designed with you', '<strong>bigger weddings</strong> (up to 120 guests) are designed with you', 'bigger weddings: up to 120 guests'),
]


def bird():
    s = BIRD.read_text(encoding='utf-8')
    pre = 'window.FP_BIRD='; i = s.index(pre) + len(pre)
    D, end = json.JSONDecoder().raw_decode(s[i:]); tail = s[i + end:]
    ch = []; hit = set()
    for it in D['items'] + D['routes']:
        q = it.get('q', 'route')
        for f in ('h', 'a'):
            v = it.get(f)
            if not isinstance(v, str): continue
            if f == 'a' and isinstance(it.get('h'), str): continue     # "a" follows "h" below
            new = v
            for old, rp, why in B_REP:
                if old in new: new = new.replace(old, rp); hit.add(why); ch.append(f'    [{q}] {why}')
                elif rp in new: hit.add(why)
            if new != v:
                it[f] = new
                if f == 'h' and 'a' in it: it['a'] = strip(new)
    for old, rp, why in B_REP:
        if why not in hit: ch.append(f'    !! NOT FOUND: bird: {why}')
    blob = json.dumps([it for it in D['items'] + D['routes']], ensure_ascii=False)
    for w in ('QR code', 'ends at 5 PM', 'from 9 AM to 5 PM', '150 guests', 'larger celebration', 'tell us your number', 'leave at noon or at 5'):
        if w in blob: ch.append(f'    !! still in Doctor Bird: {w}')
    t = s[:i] + json.dumps(D, ensure_ascii=False) + tail
    note('Doctor Bird (assets/bird.b2d484fe.js): ' + ('nothing to change' if t == s else f'{len(ch)} changes'))
    log.extend(ch)
    if t != s: BIRD.write_text(t, encoding='utf-8')


# ---------------------------------------------------------------- run
def main():
    if not (PUB / 'img' / 'd-daypass-waves-ocean.webp').exists(): note('!! NOT FOUND: img/d-daypass-waves-ocean.webp (footer background)')
    if not (PUB / 'img' / 'd-soundscape-skywalk.webp').exists(): note('!! NOT FOUND: img/d-soundscape-skywalk.webp (popup photo)')
    bird()
    pages = sorted(PUB.glob('**/index.html')) + [PUB / '404.html']
    for p in pages:
        rel = p.parent.relative_to(PUB).as_posix()
        rel = '404' if p.name == '404.html' else ('home' if rel == '.' else rel)
        old = p.read_text(encoding='utf-8')
        k = len(log); note(rel)
        t = strip_own(old)
        t = footer(t, rel)
        t = facts(t, rel)
        if rel == 'privacy-policy': t = privacy(t)
        css = CSS_FOOT
        if rel not in NO_POPUP and rel != '404':
            css += CSS_POP
            t = put(t, '<!--dsw:pop-->' + POP + '<!--/dsw:pop-->\n' + f'<script id="{SID}-js">{JS_POP}</script>\n', '</body>')
        t = put(t, f'<style id="{SID}-css">{css}</style>\n', '</head>')
        if t != old: p.write_text(t, encoding='utf-8'); note('    written')
        if len(log) == k + 1: log.pop()
    print('design_sitewide:', f'{len(pages)} pages')
    for x in log: print(x)


if __name__ == '__main__':
    main()
