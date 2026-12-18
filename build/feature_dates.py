#!/usr/bin/env python3
"""Dates first, room second (Karina's decision 2 of 18 Dec 2026). Re-runnable: a second run changes nothing.
Runs at the very END of the chain, after fix_round3.py:
  ... -> design_sitewide -> fix_round2 -> fix_round3 -> feature_dates
  python3 build/feature_dates.py
Always re-run it after any of the scripts above (they re-create the date bar and the room cards it patches).

What it does (public/index.html and public/stay/index.html only; nothing in assets/, nothing in the worker):
  HOME   the date bar: "Check availability" opens OUR Stay page with the stay in the address:
         /stay/?in=YYYY-MM-DD&out=YYYY-MM-DD&adults=N&children=M#rooms
         (dates missing -> /stay/?pick=1&adults=N&children=M#rooms: Stay opens with its date bar focused, guests carried
         over; the "Check dates" window itself is untouched and still opens from the other buttons).
  STAY   a date bar above the rooms (same look as the home one), prefilled from the address. With dates:
         - the line "Your dates: Fri 9 Jan – Mon 12 Jan · 3 nights · 2 adults  [Change]";
         - ONE call to /api/availability (through the site's own window.FP_live, 5 s limit);
         - every room card gets its state: available / not available (dimmed, moved to the end, "Try other dates") /
           on request / too small for the party; the main button of a bookable card opens the booking engine with
           the dates and guests filled in (the same link the "Check dates" window builds);
         - the request form and the "Check dates" window are prefilled with the dates and guests.
         Without dates in the address the page works as before (the bar is simply there, empty).

THE SWITCH: REQUEST_ONLY below. When Deluxe / Pool Walk-out / Oceanfront are sold in the booking engine,
remove them from the list and run the script again. (Also then: ONLINE in assets/site-1.*.js, which feeds
the older "Check dates" and "Compare" windows.)
LIVE = False turns the availability call off (cards then only carry the dates to the engine / the form).
ENGINE_ROOM_PARAM: the booking engine's URL parameter that preselects a room type is NOT known
(direct-book.com is closed to automated reading); leave None until the hotel / SiteMinder confirm one.
"""
import json, pathlib, re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SID = 'feature-dates'
log = []

REQUEST_ONLY = ['deluxe', 'pool-walkout', 'oceanfront']      # room groups requested by form (not in the booking engine yet)
LIVE = False                                                   # ask /api/availability
TIMEOUT_MS = 5000
ENGINE_ROOM_PARAM = None                                      # e.g. {'hotel-suite': '&x=…'} once a real parameter is confirmed
UTM = '&utm_source=website&utm_medium=site&utm_campaign=dates'   # the same tags the "Check dates" window uses

ARROW = ('<svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" '
         'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CAL = '<svg class="fd-ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'
PPL = ('<svg class="fd-ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/>'
       '<path d="M2.5 20c.6-3.6 3.2-5.5 6.5-5.5s5.9 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18.5 14.9c1.7.9 2.7 2.6 3 5.1"/></svg>')
GUESTS = ('<option value="2-0" selected>2 adults</option><option value="1-0">1 adult</option><option value="2-1">2 adults, 1 child</option>'
          '<option value="2-2">2 adults, 2 children</option><option value="1-1">1 adult, 1 child</option><option value="1-2">1 adult, 2 children</option>')


def note(s): log.append(s)


def wrap(key, block): return f'<!--fd:{key}-->{block}<!--/fd:{key}-->'


def strip_own(t):
    t = re.sub(r'<style id="%s-css">.*?</style>\n?' % SID, '', t, flags=re.S)
    t = re.sub(r'<script id="%s-js">.*?</script>\n?' % SID, '', t, flags=re.S)
    t = re.sub(r'<!--fd:([a-z0-9-]+)-->.*?<!--/fd:\1-->', '', t, flags=re.S)
    t = t.replace('data-umami-event="home-dates-check"', 'data-umami-event="home-bar-check"')
    return t


def put(t, block, before):
    i = t.rfind(before)
    if i < 0: note(f'    !! NOT FOUND: {before}'); return t
    return t[:i] + block + t[i:]


# ---------------------------------------------------------------- HOME
CSS_HOME = r'''
/* feature_dates.py: the message under the date bar */
.dh-bar .fd-err{margin:10px 6px 0; font:500 14.5px/1.45 var(--body); color:#8A2B1D}
.dh-bar .fd-err[hidden]{display:none}
'''

JS_HOME = r'''
/* feature_dates.py: "Check availability" opens our Stay page with the stay in the address; the guest chooses a room there */
(function(){
  var bar = document.getElementById('dh-dates'); if (!bar) return;
  var ci = bar.elements.dhin, co = bar.elements.dhout, g = bar.elements.dhg, err = document.getElementById('fd-home-err');
  var DAY = /^\d{4}-\d{2}-\d{2}$/;
  function today(){ return new Date(Date.now() - 5 * 3600e3).toISOString().slice(0, 10); }   // the date in Jamaica
  function say(m){ if (!err) return; err.textContent = m || ''; err.hidden = !m; }
  [ci, co].forEach(function(i){ i.addEventListener('input', function(){ say(''); }); });
  document.addEventListener('submit', function(e){
    if (e.target !== bar) return;
    e.preventDefault(); e.stopImmediatePropagation();
    var a = ci.value, b = co.value, p = (g.value || '2-0').split('-');
    if (!a || !b) {   // no dates yet: one path all the same. Stay opens on its date bar, guests (and a lone check-in) carried over
      location.href = '/stay/?pick=1' + (DAY.test(a) && a >= today() ? '&in=' + a : '') + '&adults=' + (parseInt(p[0], 10) || 2) + '&children=' + (parseInt(p[1], 10) || 0) + '#rooms';
      return;
    }
    if (!DAY.test(a) || !DAY.test(b)) { say('Please check your dates.'); return; }
    if (a < today()) { say('Please choose a check-in date from today.'); ci.focus(); return; }
    if (b <= a) { say('Please choose a check-out date after your check-in.'); co.focus(); return; }
    say('');
    location.href = '/stay/?in=' + a + '&out=' + b + '&adults=' + (parseInt(p[0], 10) || 2) + '&children=' + (parseInt(p[1], 10) || 0) + '#rooms';
  }, true);
})();
'''


def home(t):
    old = 'data-umami-event="home-bar-check"'
    if old in t:
        t = t.replace(old, 'data-umami-event="home-dates-check"'); note('    date bar button: home-dates-check')
    else:
        note('    !! NOT FOUND: the date bar button (home-bar-check)')
    a = '<button type="button" id="dh-sheet"'
    i = t.find(a)
    if i < 0: note('    !! NOT FOUND: the date bar (dh-sheet)')
    else:
        t = t[:i] + wrap('home-err', '<p class="fd-err" id="fd-home-err" role="alert" hidden></p>') + t[i:]
        note('    message line under the date bar')
    if 'requested directly with us' not in t: note('    !! NOT FOUND: the line "…rooms are requested directly with us" (fix_round2)')
    t = put(t, f'<style id="{SID}-css">{CSS_HOME}</style>\n', '</head>')
    t = put(t, f'<script id="{SID}-js">{JS_HOME}</script>\n', '</body>')
    return t


# ---------------------------------------------------------------- STAY
EARLY = ('<script>/* feature_dates.py: dates in the address -> reserve the space before the page is drawn */'
         '(function(){try{var q=new URLSearchParams(location.search),a=q.get("in")||"",b=q.get("out")||"",r=/^\\d{4}-\\d{2}-\\d{2}$/,'
         't=new Date(Date.now()-5*3600e3).toISOString().slice(0,10);'
         'if(r.test(a)&&r.test(b)&&b>a&&a>=t)document.documentElement.classList.add("fd-on")}catch(e){}})();</script>')

BAR = ('<div class="fd-top" id="fd-top">' + EARLY +
       '<div class="fd-sum" id="fd-sum"><p class="fd-sum-t"><span class="fd-sum-l">Your dates</span> <b id="fd-sum-d"></b> <span id="fd-sum-x"></span></p>'
       '<p class="fd-sum-b"><button type="button" class="fd-link" id="fd-change" aria-expanded="false" aria-controls="fd-dates" data-umami-event="stay-dates-change">Change</button>'
       '<button type="button" class="fd-link fd-quiet" id="fd-clear" data-umami-event="stay-dates-clear">Clear dates</button></p></div>'
       '<form class="fd-dates" id="fd-dates" novalidate aria-label="Check availability for your dates">'
       f'<label class="fd-f is-empty">{CAL}<span class="fd-fl">Check-in</span><span class="fd-fv"><input type="date" name="fdin" aria-label="Check-in date"><i aria-hidden="true">Add date</i></span></label>'
       f'<label class="fd-f is-empty">{CAL}<span class="fd-fl">Check-out</span><span class="fd-fv"><input type="date" name="fdout" aria-label="Check-out date"><i aria-hidden="true">Add date</i></span></label>'
       f'<label class="fd-f fd-fg">{PPL}<span class="fd-fl">Guests</span><span class="fd-fv"><select name="fdg" aria-label="Guests">{GUESTS}</select></span></label>'
       f'<button type="submit" class="fd-go" data-umami-event="stay-dates-check">Check availability {ARROW}</button></form>'
       '<p class="fd-err" id="fd-err" role="alert" hidden></p>'
       '<p class="fd-live" id="fd-live" role="status" aria-live="polite"></p>'
       '</div>')


def slot(fam):
    kind = 'request' if fam in REQUEST_ONLY else 'book'
    return wrap('slot', f'<div class="fd-slot" data-fd-slot="{fam}" data-fd-kind="{kind}"></div>')


CSS_STAY = r'''
/* feature_dates.py — the date bar above the rooms, "Your dates", and the state of each room for those dates */
#rooms .fd-top{grid-column:1 / -1; margin:22px 0 0; min-width:0}
#rooms .fd-dates{display:grid; grid-template-columns:1fr 1fr; background:#fff; border:1px solid var(--line,rgba(22,52,58,.14)); border-radius:18px; box-shadow:0 10px 30px rgba(10,44,50,.08); padding:6px; color:var(--ink,#16343A)}
#rooms .fd-f{position:relative; display:grid; grid-template-columns:auto minmax(0,1fr); column-gap:12px; align-items:center; margin:0; padding:10px 12px; min-height:60px; cursor:pointer; border-bottom:1px solid var(--line,rgba(22,52,58,.14)); min-width:0}
#rooms .fd-f:first-child{border-right:1px solid var(--line,rgba(22,52,58,.14))}
#rooms .fd-fg{grid-column:1 / -1}
#rooms .fd-ic{grid-row:1 / span 2; width:22px; height:22px; stroke:var(--seafoam-ink,#0C4A3F); stroke-width:1.6; fill:none; stroke-linecap:round; stroke-linejoin:round}
#rooms .fd-fl{font-size:10.5px; font-weight:600; letter-spacing:.18em; text-transform:uppercase; color:var(--ink-soft,#4A5F63); line-height:1.3}
#rooms .fd-fv{position:relative; display:block; min-width:0}
#rooms .fd-f input, #rooms .fd-f select{-webkit-appearance:none; appearance:none; display:block; width:100%; min-width:0; max-width:100%; height:26px; margin:0; padding:0; border:0; border-radius:0; background:transparent; box-shadow:none; font:500 16px/26px var(--body); color:var(--ink,#16343A); text-align:left; cursor:pointer}
#rooms .fd-f input::-webkit-date-and-time-value{text-align:left}
#rooms .fd-f input::-webkit-calendar-picker-indicator{position:absolute; inset:0; width:100%; height:100%; margin:0; padding:0; opacity:0; cursor:pointer}
#rooms .fd-f input:focus, #rooms .fd-f select:focus{outline:none}
#rooms .fd-f:focus-within{outline:2px solid var(--seafoam-ink,#0C4A3F); outline-offset:-2px; border-radius:12px}
#rooms .fd-fv i{position:absolute; left:0; top:0; font:500 16px/26px var(--body); font-style:normal; color:var(--ink,#16343A); pointer-events:none; display:none}
#rooms .fd-f.is-empty:not(:focus-within) input{color:transparent}
#rooms .fd-f.is-empty:not(:focus-within) .fd-fv i{display:block}
#rooms .fd-go{grid-column:1 / -1; display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:52px; margin:6px 0 0; padding:0 26px; border:0; border-radius:999px; background:var(--seafoam,#7DD3BC); color:var(--ocean-deep,#0A2C32); font:600 16px var(--body); white-space:nowrap; cursor:pointer; transition:background-color .2s ease}
#rooms .fd-go:hover{background:#6cc7af}
#rooms .fd-go:focus-visible, #rooms .fd-link:focus-visible, #rooms .fd-book:focus-visible, #rooms .fd-other:focus-visible{outline:2px solid var(--ocean-deep,#0A2C32); outline-offset:2px}
#rooms .fd-err{margin:10px 6px 0; font:500 14.5px/1.45 var(--body); color:#8A2B1D}
#rooms .fd-err[hidden]{display:none}
@media (min-width:600px){
  #rooms .fd-dates{grid-template-columns:1fr 1fr 1fr auto; align-items:center; border-radius:22px; padding:10px 10px 10px 6px}
  #rooms .fd-f{border-bottom:0; border-right:1px solid var(--line,rgba(22,52,58,.14)); padding:8px 18px}
  #rooms .fd-fg{grid-column:auto; border-right:0}
  #rooms .fd-go{grid-column:auto; margin:0 0 0 6px; min-height:56px}
}
@media (min-width:900px){
  #rooms .fd-f{padding:8px 24px; column-gap:14px}
  #rooms .fd-f input, #rooms .fd-f select, #rooms .fd-fv i{font-size:17px}
  #rooms .fd-fl{font-size:11px; letter-spacing:.2em}
}
/* "Your dates" (only with dates) */
#rooms .fd-sum{display:none; align-items:center; justify-content:space-between; gap:6px 18px; flex-wrap:wrap; min-height:64px; padding:10px 14px 10px 18px; border-radius:18px; background:var(--sand,#EFEBE3); color:var(--ink,#16343A)}
#rooms .fd-sum-t{margin:0; font:400 16px/1.45 var(--body); color:var(--ink-soft,#4A5F63); min-width:0}
#rooms .fd-sum-l{display:block; font-size:10.5px; font-weight:600; letter-spacing:.18em; text-transform:uppercase; color:var(--seafoam-ink,#0C4A3F)}
#rooms .fd-sum-t b{font-weight:600; color:var(--ink,#16343A)}
#rooms .fd-sum-b{display:flex; gap:4px; margin:0 0 0 -12px}
#rooms .fd-link{min-height:44px; padding:0 12px; border:0; background:none; font:600 15px/1 var(--body); color:var(--seafoam-ink,#0C4A3F); text-decoration:underline; text-underline-offset:3px; text-decoration-color:var(--seafoam,#7DD3BC); cursor:pointer; border-radius:8px}
#rooms .fd-link.fd-quiet{font-weight:500; color:var(--ink-soft,#4A5F63); text-decoration-color:rgba(22,52,58,.3)}
#rooms .fd-live{display:none; margin:12px 4px 0; min-height:46px; font:400 15px/1.5 var(--body); color:var(--ink-soft,#4A5F63); text-wrap:pretty}
#rooms .fd-live b{font-weight:600; color:var(--ink,#16343A)}
html.fd-on #rooms .fd-sum{display:flex}
html.fd-on #rooms .fd-live{display:block}
html.fd-on #rooms .fd-top:not(.is-edit) .fd-dates{display:none}
html.fd-on #rooms .fd-top.is-edit .fd-dates{margin-top:12px}
html.fd-on #rooms #rooms-live{display:none!important}
@media (min-width:720px){ #rooms .fd-live{min-height:24px} #rooms .fd-sum-b{margin-left:0} }
/* the cards */
#rooms .fd-slot{display:none}
html.fd-on #rooms .fd-slot{display:flex; flex-direction:column; gap:10px}
html.fd-on #rooms .fd-slot[data-fd-kind="request"]{min-height:26px}
html.fd-on #rooms .fd-slot[data-fd-kind="book"]{min-height:138px}
html.fd-on #rooms .fd-slot[data-fd-kind="book"] + .btns{display:none!important}
#rooms .fd-st{display:flex; align-items:flex-start; gap:9px; margin:0; min-height:26px; font:600 14.5px/1.45 var(--body); color:var(--ink,#16343A)}
#rooms .fd-st::before{content:""; flex:none; width:9px; height:9px; margin-top:6px; border-radius:50%; background:#B9C2C0}
#rooms .fd-st.is-ok{color:var(--seafoam-ink,#0C4A3F)} #rooms .fd-st.is-ok::before{background:#2E9E7F}
#rooms .fd-st.is-req::before{background:var(--seafoam,#7DD3BC); box-shadow:inset 0 0 0 1.5px var(--seafoam-ink,#0C4A3F)}
#rooms .fd-st.is-none{color:#6B4A1E} #rooms .fd-st.is-none::before{background:#C9A15B}
#rooms .fd-st.is-wait, #rooms .fd-st.is-soft{font-weight:500; color:var(--ink-soft,#4A5F63)}
#rooms .fd-st small{display:block; font:400 13px/1.45 var(--body); color:var(--ink-soft,#4A5F63)}
#rooms .fd-book, #rooms .fd-other{display:flex; align-items:center; justify-content:center; gap:10px; width:100%; min-height:50px; padding:0 20px; border-radius:999px; font:600 16px/1.2 var(--body); text-align:center; text-decoration:none; cursor:pointer}
#rooms .fd-book{border:0; background:var(--seafoam,#7DD3BC); color:var(--ocean-deep,#0A2C32)}
#rooms .fd-book:hover{background:#6cc7af}
#rooms .fd-other{border:1.3px solid var(--ocean,#0F3D44); background:transparent; color:var(--ocean,#0F3D44)}
#rooms .fd-fine{margin:0; min-height:38px; text-align:center; font:400 12.5px/1.5 var(--body); color:var(--ink-soft,#4A5F63)}
#rooms .fd-vh{position:absolute; width:1px; height:1px; margin:-1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap}
#rooms .rcard.fd-none .rc-pic img{filter:grayscale(.55); opacity:.6}
#rooms .rcard.fd-none .room-body > :not(.fd-slot):not(.rc-alt):not(.btns){opacity:.6}
#rooms .rcard.fd-none{background:#FBFAF7!important}
@media (prefers-reduced-motion:no-preference){ #rooms .rcard .rc-pic img{transition:transform .5s ease, opacity .25s ease, filter .25s ease} }
'''

JS_STAY = r'''
/* feature_dates.py: dates first, room second. Dates come from the address (?in=&out=&adults=&children=) or from the bar above the rooms. */
(function(){
  var CFG = __CFG__;
  var D = window.FP_ROOMS, top = document.getElementById('fd-top'), bar = document.getElementById('fd-dates');
  if (!D || !top || !bar) return;
  var html = document.documentElement, list = document.querySelector('#rooms .rooms');
  var ci = bar.elements.fdin, co = bar.elements.fdout, g = bar.elements.fdg;
  var sumD = document.getElementById('fd-sum-d'), sumX = document.getElementById('fd-sum-x'), live = document.getElementById('fd-live'),
      err = document.getElementById('fd-err'), change = document.getElementById('fd-change'), clear = document.getElementById('fd-clear');
  var DAY = /^\d{4}-\d{2}-\d{2}$/, BOOK = window.FP_BOOK || 'https://direct-book.com/properties/footeprintshotelnegril';
  var cards = Array.prototype.slice.call(document.querySelectorAll('#rooms .rooms > .rcard')), seq = 0, cur = null;
  function fam(card){ return card.id.replace(/^room-/, ''); }
  function today(){ return new Date(Date.now() - 5 * 3600e3).toISOString().slice(0, 10); }   // the date in Jamaica
  function add(sd, n){ var t = new Date(sd + 'T12:00:00Z'); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); }
  function nights(a, b){ return Math.round((Date.parse(b + 'T12:00:00Z') - Date.parse(a + 'T12:00:00Z')) / 864e5); }
  function nice(v, year){ var d = new Date(v + 'T12:00:00Z'), o = {weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC'};
    var p = {}; new Intl.DateTimeFormat('en-GB', o).formatToParts(d).forEach(function(x){ p[x.type] = x.value; });
    return p.weekday + ' ' + p.day + ' ' + p.month + (year ? ' ' + v.slice(0, 4) : ''); }
  function party(s){ return s.ad + (s.ad === 1 ? ' adult' : ' adults') + (s.ch ? ' + ' + s.ch + (s.ch === 1 ? ' child' : ' children') : ''); }
  function track(n, p){ if (window.umami && typeof window.umami.track === 'function') { try { window.umami.track(n, p); } catch(x){} } }
  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function title(card){ var h = card.querySelector('h3'); return h ? h.textContent.trim() : ''; }
  function the(n){ return /s$/.test(n) ? 'a room in ' + n : 'the ' + n; }
  function join(a){ return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }

  // who fits where (hotel rate sheet): rooms with two double beds take 2 adults + 2 children, the others 2 adults + 1 child
  function kids(code){ return /two double/i.test((D.types[code] || {}).b || '') ? 2 : 1; }
  function fits(f, s){ return (D.fam[f] || []).filter(function(c){ return kids(c) >= s.ch; }); }

  // the booking engine with the stay filled in: the same link the "Check dates" window builds
  function engine(s, f){
    var ad = s.ad, ch = s.ch; if (ch > 1) { ad += ch; ch = 0; }   // the engine lists the two-double rooms as 4 guests, no children
    return BOOK + '?locale=en&currency=USD&checkInDate=' + s.a + '&checkOutDate=' + s.b + '&items[0][adults]=' + ad + '&items[0][children]=' + ch +
      '&items[0][infants]=0' + ((CFG.roomParam && CFG.roomParam[f]) || '') + CFG.utm + '&utm_content=stay-' + f;
  }

  function read(){   // the stay from the address, or null
    var q; try { q = new URLSearchParams(location.search); } catch(x){ return null; }
    var a = q.get('in') || '', b = q.get('out') || '';
    if (!DAY.test(a) || !DAY.test(b) || b <= a || a < today()) return null;
    var ad = parseInt(q.get('adults'), 10), ch = parseInt(q.get('children'), 10);
    return {a: a, b: b, ad: ad === 1 ? 1 : 2, ch: ch === 1 || ch === 2 ? ch : 0};
  }
  function write(s){
    if (!window.history || !history.replaceState) return;
    var q = new URLSearchParams(location.search); ['in', 'out', 'adults', 'children', 'pick'].forEach(function(k){ q.delete(k); });
    if (s) { q.set('in', s.a); q.set('out', s.b); q.set('adults', s.ad); q.set('children', s.ch); }
    var qs = q.toString(); try { history.replaceState(null, '', location.pathname + (qs ? '?' + qs : '') + (s ? '#rooms' : location.hash)); } catch(x){}
  }

  // the bar
  function sync(){
    var t = today(); ci.min = t; ci.max = D.last; co.max = add(D.last, 1);
    if (ci.value && (!co.value || co.value <= ci.value)) co.value = add(ci.value, 1);
    co.min = ci.value ? add(ci.value, 1) : add(t, 1);
    ci.closest('.fd-f').classList.toggle('is-empty', !ci.value); co.closest('.fd-f').classList.toggle('is-empty', !co.value);
  }
  function say(m){ err.textContent = m || ''; err.hidden = !m; }
  [ci, co].forEach(function(i){
    i.addEventListener('change', function(){ sync(); say(''); }); i.addEventListener('input', function(){ sync(); say(''); });
    i.closest('.fd-f').addEventListener('click', function(){ if (i.showPicker) { try { i.showPicker(); } catch(x){} } });
  });
  function edit(on, focus){ top.classList.toggle('is-edit', !!on); change.setAttribute('aria-expanded', on ? 'true' : 'false'); if (on && focus) ci.focus(); }
  bar.addEventListener('submit', function(e){
    e.preventDefault();
    var a = ci.value, b = co.value, p = (g.value || '2-0').split('-');
    if (!a || !b) { say('Please choose your check-in and check-out dates.'); (a ? co : ci).focus(); return; }
    if (a < today()) { say('Please choose a check-in date from today.'); ci.focus(); return; }
    if (b <= a) { say('Please choose a check-out date after your check-in.'); co.focus(); return; }
    say(''); apply({a: a, b: b, ad: parseInt(p[0], 10) || 2, ch: parseInt(p[1], 10) || 0}, true);
  });
  change.addEventListener('click', function(){ edit(!top.classList.contains('is-edit'), true); });
  clear.addEventListener('click', function(){ apply(null, true); ci.focus(); });
  // "See which rooms are free for your dates" (the chip above the rooms) now leads to the bar
  window.addEventListener('click', function(e){
    var t = e.target.closest && e.target.closest('#rooms-live, [data-fd-other]'); if (!t) return;
    e.preventDefault(); e.stopPropagation();
    if (t.id === 'rooms-live') track('rooms-live');
    if (cur) edit(true); top.scrollIntoView({block: 'center', behavior: window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
    ci.focus({preventScroll: true});
  }, true);

  // the site's own forms get the stay too: the request form and the "Check dates" window
  function fill(s){
    var rf = document.getElementById('room-form'), df = document.getElementById('dates-form'), ev = function(el){ el.dispatchEvent(new Event('change', {bubbles: true})); };
    if (rf && rf.checkin) { rf.checkin.value = s.a; rf.checkout.value = s.b; rf.adults.value = String(s.ad);
      rf.child.value = s.ch === 2 ? '4-12+4-12' : s.ch === 1 ? '4-12' : 'none'; if (rf.room.value) ev(rf.checkin); }   // (no room chosen yet: the form prices itself when it opens)
    if (df && df.checkin) { df.checkin.value = s.a; df.checkout.value = s.b; df.adults.value = String(s.ad); df.children.value = String(s.ch); ev(df.checkin); }
  }

  function reqBtns(card){ return card.querySelectorAll('[data-room-req]'); }
  function reset(card){
    card.classList.remove('fd-none', 'fd-has');
    var s = card.querySelector('.fd-slot'); if (s) s.innerHTML = '';
    Array.prototype.forEach.call(reqBtns(card), function(b){
      b.removeAttribute('data-room-type');
      if (b.hasAttribute('data-fd-ev')) { b.setAttribute('data-umami-event', b.getAttribute('data-fd-ev')); b.removeAttribute('data-fd-ev'); }
      if (b.hasAttribute('data-fd-label')) { b.textContent = b.getAttribute('data-fd-label'); b.removeAttribute('data-fd-label'); }
    });
  }
  function order(){   // rooms that are not available go to the end (before "Compare rooms"); the others keep their order
    var end = list.querySelector(':scope > .cmp-cta');
    cards.filter(function(c){ return !c.classList.contains('fd-none'); }).concat(cards.filter(function(c){ return c.classList.contains('fd-none'); }))
      .forEach(function(c){ list.insertBefore(c, end); });
  }
  // state: 'wait' | 'ok' | 'none' | 'fail' for bookable rooms; request rooms are always 'on request'
  function draw(card, s, j, phase){
    var f = fam(card), slot = card.querySelector('.fd-slot'), isReq = CFG.request.indexOf(f) > -1, name = title(card), ok = fits(f, s);
    reset(card); if (!slot) return null;
    card.classList.add('fd-has');
    var sleeps = 'Sleeps 2 adults + 1 child', small = !ok.length, st, h = '', pick = ok[0] || null;
    if (isReq) {
      st = small ? 'small' : 'request';
      h = small ? '<p class="fd-st is-none"><span>' + sleeps + '<small>For two children, choose a room with two double beds.</small></span></p>'
                : '<p class="fd-st is-req"><span>On request for these dates</span></p>';
    } else {
      var n = null, all = null;
      if (phase === 'done' && j) {
        n = ok.reduce(function(t, c){ return t + (j.types[c] || 0); }, 0);
        all = (D.fam[f] || []).reduce(function(t, c){ return t + (j.types[c] || 0); }, 0);
        pick = ok.filter(function(c){ return j.types[c] > 0; })[0] || pick;
      }
      var go = function(label){ return '<a class="fd-book" href="' + esc(engine(s, f)) + '" target="_blank" rel="noopener" data-fd-book data-umami-event="stay-book-' + f + '">' +
          label + '<span class="fd-vh"> (opens our booking page in a new tab)</span></a>' +
          '<p class="fd-fine">Our booking page opens with your dates and guests filled in. Choose ' + esc(the(name)) + ' there.</p>'; };
      var other = '<button type="button" class="fd-other" data-fd-other data-umami-event="stay-dates-other">Try other dates</button><p class="fd-fine"></p>';
      if (small) { st = 'small'; h = '<p class="fd-st is-none"><span>' + sleeps + '</span></p>' + other; }
      else if (phase === 'wait') { st = 'wait'; h = '<p class="fd-st is-wait"><span>Checking your dates…</span></p>' + go('Continue to booking'); }
      else if (n === null) { st = 'fail'; h = '<p class="fd-st is-soft"><span>See live availability on our booking page</span></p>' + go('Continue to booking'); }
      else if (n > 0) { st = 'ok'; h = '<p class="fd-st is-ok"><span>Available for your dates' + (n === 1 ? ' · last room' : n <= 3 ? ' · ' + n + ' rooms left' : '') + '</span></p>' + go('Book for these dates'); }
      else { st = 'none';
        h = '<p class="fd-st is-none"><span>Not available for these dates' + (all > 0 && s.ch > 1 ? '<small>The rooms still free here sleep 2 adults + 1 child.</small>' : '') + '</span></p>' + other; }
    }
    slot.innerHTML = h;
    if (st === 'none') card.classList.add('fd-none');
    Array.prototype.forEach.call(reqBtns(card), function(b){
      if (pick && s.ch > 1) b.setAttribute('data-room-type', pick);   // two children: the request opens on the room with two double beds
      b.setAttribute('data-fd-ev', b.getAttribute('data-umami-event') || ''); b.setAttribute('data-umami-event', 'stay-request-' + f);
      if (isReq && !small && b.classList.contains('btn')) { b.setAttribute('data-fd-label', b.textContent); b.textContent = 'Request this room for these dates'; }
    });
    return {f: f, name: name, st: st, req: isReq};
  }
  function summary(res, phase){
    if (phase === 'wait') { live.textContent = 'Checking your dates…'; return; }
    var names = function(k){ return res.filter(function(r){ return r.st === k; }).map(function(r){ return r.name; }); };
    var ok = names('ok'), rq = names('request'), fail = names('fail').length, none = names('none').length, t;
    var tail = rq.length ? ' ' + join(rq) + (rq.length > 1 || /s$/.test(rq[0]) ? ' are' : ' is') + ' on request: send a request and we reply within 24–48 hours.' : '';
    if (fail || phase === 'off') t = phase === 'off' ? 'Choose a room: our booking page shows live availability and prices for your dates.' + tail
        : 'We couldn’t check live availability. You can still continue to booking or request a room.';
    else if (ok.length) t = '<b>Available to book online for your dates:</b> ' + esc(join(ok)) + '.' + esc(tail);
    else if (none) t = '<b>No rooms are free to book online for these dates.</b>' + esc(tail) + ' Or try other dates.';
    else t = esc(tail.trim());
    live.innerHTML = fail || phase === 'off' ? esc(t) : t;
  }

  function check(s){
    if (!CFG.live) return Promise.resolve(false);
    var ask = typeof window.FP_live === 'function' ? window.FP_live(s.a, s.b) :
      fetch('/api/availability?in=' + s.a + '&out=' + s.b).then(function(r){ return r.ok ? r.json() : null; }).then(function(j){ return j && j.ok ? j : null; });
    return Promise.race([ask, new Promise(function(done){ setTimeout(function(){ done(null); }, CFG.timeout); })]).catch(function(){ return null; });
  }

  function apply(s, user){
    var my = ++seq; cur = s; say('');
    if (!s) {
      html.classList.remove('fd-on'); edit(false); cards.forEach(reset); order(); live.textContent = ''; sumD.textContent = ''; sumX.textContent = '';
      if (user) write(null); return;
    }
    html.classList.add('fd-on'); edit(false);
    ci.value = s.a; co.value = s.b; g.value = s.ad + '-' + s.ch; sync();
    var n = nights(s.a, s.b), yr = s.b.slice(0, 4) !== today().slice(0, 4);
    sumD.textContent = nice(s.a) + ' – ' + nice(s.b, yr); sumX.textContent = '· ' + n + (n === 1 ? ' night' : ' nights') + ' · ' + party(s);
    if (user) write(s);
    fill(s);
    cards.forEach(function(c){ draw(c, s, null, 'wait'); }); order(); summary([], 'wait');
    check(s).then(function(j){
      if (my !== seq) return;
      var phase = j === false ? 'off' : 'done';
      var res = cards.map(function(c){ return draw(c, s, j || null, phase === 'off' ? 'fail' : 'done'); }).filter(Boolean);
      order(); summary(res, phase);
      track('stay-dates-result', {result: phase === 'off' ? 'off' : !j ? 'fail' : res.some(function(r){ return r.st === 'ok'; }) ? 'ok' : 'none', nights: n});
    });
  }

  // the Meta pixel hears about the step to the booking engine, as it does from the "Check dates" window
  document.addEventListener('click', function(e){
    if (e.target.closest && e.target.closest('[data-fd-book]') && typeof window.fbq === 'function') { try { window.fbq('track', 'InitiateCheckout', {content_category: 'room'}); } catch(x){} }
  });

  sync();
  var first = read();
  if (first) apply(first, false);
  else {
    html.classList.remove('fd-on');
    var q0; try { q0 = new URLSearchParams(location.search); } catch(x){ q0 = null; }
    if (q0 && q0.get('pick')) {   // from the home date bar without dates: the bar is ready, guests carried over
      var ad0 = parseInt(q0.get('adults'), 10) === 1 ? 1 : 2, ch0 = parseInt(q0.get('children'), 10), in0 = q0.get('in') || '';
      g.value = ad0 + '-' + (ch0 === 1 || ch0 === 2 ? ch0 : 0);
      if (DAY.test(in0) && in0 >= today()) { ci.value = in0; co.value = ''; sync(); co.value = ''; co.closest('.fd-f').classList.add('is-empty'); }
      var foc = function(){ (ci.value ? co : ci).focus({preventScroll: true}); };
      foc(); window.addEventListener('load', function(){ setTimeout(foc, 60); });
    }
  }
})();
'''


def stay(t):
    a = t.find('id="rooms"'); z = t.find('</section>', a)
    if a < 0 or z < 0: note('    !! NOT FOUND: the rooms section'); return t
    sec = t[a:z]
    # the bar: above the filter chips
    i = sec.find('<div class="ds-filt"')
    if i < 0: note('    !! NOT FOUND: the filter chips (ds-filt) — the date bar is not placed')
    else: sec = sec[:i] + wrap('bar', BAR) + sec[i:]; note('    date bar + "Your dates" above the filter chips')
    # a slot for the state in every room card, right above its buttons
    n = 0; out = []; pos = 0
    for m in re.finditer(r'<article class="room rcard[^"]*" id="room-([a-z0-9-]+)"', sec):
        end = sec.find('</article>', m.end()); b = sec.find('<div class="btns', m.end())
        if b < 0 or b > end: note(f'    !! NOT FOUND: the buttons of the card {m.group(1)}'); continue
        out.append(sec[pos:b] + slot(m.group(1))); pos = b; n += 1
    sec = ''.join(out) + sec[pos:]
    note(f'    room cards with a state slot: {n}' + ('' if n == 5 else '   !! expected 5'))
    known = set(re.findall(r'id="room-([a-z0-9-]+)"', sec))
    for f in REQUEST_ONLY:
        if f not in known: note(f'    !! NOT FOUND: the room group "{f}" from REQUEST_ONLY')
    t = t[:a] + sec + t[z:]
    for need in ('id="room-form"', 'id="dates-form"', 'window.FP_ROOMS', 'id="rooms-live"'):
        if need not in t: note(f'    !! NOT FOUND: {need}')
    cfg = json.dumps({'request': REQUEST_ONLY, 'live': LIVE, 'timeout': TIMEOUT_MS, 'utm': UTM, 'roomParam': ENGINE_ROOM_PARAM}, separators=(',', ':'))
    t = put(t, f'<style id="{SID}-css">{CSS_STAY}</style>\n', '</head>')
    t = put(t, f'<script id="{SID}-js">{JS_STAY.replace("__CFG__", cfg)}</script>\n', '</body>')
    return t


def page(path, fn, name):
    t0 = path.read_text(encoding='utf-8'); n0 = len(log)
    t = fn(strip_own(t0))
    changed = t != t0
    if changed: path.write_text(t, encoding='utf-8')
    log.insert(n0, f'{name}: {"written" if changed else "no change"}')


def main():
    page(PUB / 'index.html', home, 'home')
    page(PUB / 'stay' / 'index.html', stay, 'stay')
    print('\n'.join(log))
    bad = [l for l in log if '!!' in l]
    print(f'\nfeature_dates: 2 pages, {len(bad)} warnings')


if __name__ == '__main__':
    main()
