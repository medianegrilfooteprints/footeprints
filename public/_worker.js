// Negril FootePrints Hotel website (negrilfooteprints.com): the site's files, plus a few small services.
// - /api/availability: free rooms for the dates a guest picks
// - short tracked links (/ig, /dm, /bfig ...), on any of the site's addresses
// - old addresses: WordPress pages -> new pages; booking and payment pages -> book.negrilfooteprints.com;
//   visit.negrilfooteprints.com and www -> negrilfooteprints.com
// GET /api/availability?in=YYYY-MM-DD&out=YYYY-MM-DD
//   -> how many rooms of each type the hotel's booking engine has free for those dates.
// The booking engine (negrilfooteprints.com/search-results) is read as a normal visitor would,
// answers are cached for 5 minutes, and nothing about the guest is sent or stored.

const ENGINE_DEFAULT = 'https://negrilfooteprints.com/search-results/';
const MAIN = 'https://negrilfooteprints.com';
const BOOK = 'https://direct-book.com/properties/footeprintshotelnegril';   // was book.negrilfooteprints.com (never set up)
// Old WordPress pages that Google still shows -> the matching new page (301 keeps their ranking)
const OLD = {
  '/hotel/': '/', '/suites/': '/stay/', '/accommodations/': '/stay/', '/accommodation/': '/stay/', '/oceanview-suite/': '/stay/',
  '/services/': '/stay/', '/product/reservation/': '/stay/', '/skywalk/': '/dining/', '/area/': '/#faq', '/contact-us/': '/#contacts',
  '/celebration/': '/celebrations/', '/soundscape-old/': '/soundscape/', '/shop/': '/soundscape/', '/product/access-pass/': '/soundscape/',
  '/product/stay-access-package/': '/soundscape/', '/landing/': '/', '/test/': '/', '/hello-world/': '/', '/my-account-old/': '/',
};
const OLD_PREFIX = [['/accommodation/', '/stay/#rooms'], ['/services/', '/stay/']];
// The booking engine and card payment now live at book.negrilfooteprints.com (moved by the hotel's web host).
// 307/308 keep the method and body, so a payment in progress at the switch still completes.
const TO_BOOK = ['/search-results/', '/search-availability/', '/booking-confirmation/', '/booking-cancellation/', '/cart/', '/checkout/', '/my-account/',
                 '/fac-3ds-redirect/', '/fac-confirm-transaction/', '/wp-admin/', '/wp-login.php', '/wp-json/', '/wp-content/', '/wp-includes/'];
const PAGES = ['/stay', '/all-inclusive', '/airport-transfer', '/day-pass', '/dining', '/spa', '/soundscape', '/celebrations', '/retreats', '/work-with-us', '/privacy-policy',
               '/dining/breakfast', '/dining/lunch', '/dining/dinner', '/dining/drinks', '/dining/kids'];
const CODES = {
  'hotel suite king': 'HSK', 'hotel suite double': 'HSD',
  'ocean view queen': 'OVQ', 'ocean view king': 'OVK', 'ocean view double': 'OVD',
  'deluxe junior suite': 'DJS', 'deluxe hotel suite': 'DHS',
  'pool walkout king': 'PWK', 'pool walk-out king': 'PWK', 'pool walkout double': 'PWD', 'pool walk-out double': 'PWD',
  'ocean front queen': 'OFQ', 'oceanfront queen': 'OFQ', 'ocean front king': 'OFK', 'oceanfront king': 'OFK',
};
const DAY = /^\d{4}-\d{2}-\d{2}$/;

// Short tracked links: visit.negrilfooteprints.com/<code> -> the page with UTM tags.
// 302 on purpose, so a link can be changed later without browsers remembering the old target.
// Tag one message with a word after the code: /dm/wedding -> utm_content=wedding. Extra query is passed on too.
const SHORT = {
  ig:    '?utm_source=instagram&utm_medium=bio&utm_campaign=hotel',
  igd:   '?utm_source=instagram&utm_medium=bio&utm_campaign=dining#dining',
  dm:    '?utm_source=instagram&utm_medium=dm&utm_campaign=hotel',
  mc:    '?utm_source=instagram&utm_medium=manychat&utm_campaign=hotel',
  story: '?utm_source=instagram&utm_medium=story&utm_campaign=hotel',
  tt:    '?utm_source=tiktok&utm_medium=bio&utm_campaign=hotel',
  ttdm:  '?utm_source=tiktok&utm_medium=dm&utm_campaign=hotel',
  yt:    '?utm_source=youtube&utm_medium=channel&utm_campaign=hotel',
  ytv:   '?utm_source=youtube&utm_medium=video&utm_campaign=hotel',
  fb:    '?utm_source=facebook&utm_medium=bio&utm_campaign=hotel',
  g:     '?utm_source=google&utm_medium=gbp&utm_campaign=hotel',
  gb:    '?utm_source=google&utm_medium=gbp&utm_campaign=blushys#dining',
  gg:    '?utm_source=google&utm_medium=gbp&utm_campaign=gatsbys#dining',
  wa:    '?utm_source=whatsapp&utm_medium=chat&utm_campaign=hotel',
  mail:  '?utm_source=email&utm_medium=signature&utm_campaign=hotel',
  qr:    '?utm_source=qr&utm_medium=print&utm_campaign=hotel',
  promo: '?utm_source=instagram&utm_medium=manychat&utm_campaign=promo#rooms',
  ofk:   '?utm_source=instagram&utm_medium=social&utm_campaign=oceanfront_king#request-OFK',
  tgig:  '?utm_source=instagram&utm_medium=social&utm_campaign=thanksgiving#thanksgiving',   // Thanksgiving 26 Nov 2026
  tgtt:  '?utm_source=tiktok&utm_medium=social&utm_campaign=thanksgiving#thanksgiving',
  tgfb:  '?utm_source=facebook&utm_medium=social&utm_campaign=thanksgiving#thanksgiving',
  tggb:  '?utm_source=google&utm_medium=gbp_post&utm_campaign=thanksgiving#thanksgiving',   // Google Business Profile updates
  bfig:  '?utm_source=instagram&utm_medium=social&utm_campaign=blackfriday#blackfriday',   // Black Friday / Cyber Monday 27 Nov - 1 Dec 2026
  bftt:  '?utm_source=tiktok&utm_medium=social&utm_campaign=blackfriday#blackfriday',
  bffb:  '?utm_source=facebook&utm_medium=social&utm_campaign=blackfriday#blackfriday',
  bfth:  '?utm_source=threads&utm_medium=social&utm_campaign=blackfriday#blackfriday',
  bfgb:  '?utm_source=google&utm_medium=gbp_post&utm_campaign=blackfriday#blackfriday',
  bfem:  '?utm_source=email&utm_medium=newsletter&utm_campaign=blackfriday#blackfriday',
  team:  '?notrack',
  // printed menus (QR) and table cards: the hotel's own booking since 15 Dec 2026 (before: Eat App and Ticket Tailor via /go/)
  table:   'https://reserve.negrilfooteprints.com/table/?utm_source=qr&utm_medium=print&utm_campaign=gatsbys&utm_content=menu',
  daypass: 'https://reserve.negrilfooteprints.com/daypass/?utm_source=qr&utm_medium=print&utm_campaign=daypass&utm_content=menu',
};

function shortLink(url, home) {
  const parts = url.pathname.replace(/^\/+|\/+$/g, '').split('/');
  const code = (parts.shift() || '').toLowerCase();
  if (!code || !Object.prototype.hasOwnProperty.call(SHORT, code)) return null;
  let tag = parts.join('-'); try { tag = decodeURIComponent(tag); } catch (e) {}
  tag = tag.toLowerCase().replace(/\s+/g, '-').replace(/[^a-z0-9_-]/g, '');   // /dm/wedding -> utm_content=wedding
  let target = SHORT[code], hash = '', base = home + '/';
  const h = target.indexOf('#');
  if (h >= 0) { hash = target.slice(h); target = target.slice(0, h); }
  if (tag === 'allinclusive') base = home + '/all-inclusive/';   // /ttdm/allinclusive, /dm/allinclusive ... open the plan's page
  const at = target.indexOf('?');   // a value may start with a page or another address: '/go/x/?utm_…', 'https://…/?utm_…'
  if (at > 0) { base = target.startsWith('http') ? target.slice(0, at) : home + target.slice(0, at); target = target.slice(at); }
  const q = new URLSearchParams(target.slice(1));
  if (tag && code !== 'team') q.set('utm_content', tag);
  url.searchParams.forEach((v, k) => q.set(k, v));
  const qs = q.toString().replace(/=(&|$)/g, '$1');
  return new Response(null, { status: 302, headers: { location: base + (qs ? '?' + qs : '') + hash, 'cache-control': 'no-store' } });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const host = url.hostname, p = url.pathname;
    if (p === '/api/availability') return availability(url, env, ctx);
    const official = host === 'negrilfooteprints.com' || host === 'www.negrilfooteprints.com' || host === 'visit.negrilfooteprints.com';
    const home = official ? MAIN : url.origin;           // previews keep their own address
    const sl = shortLink(url, home); if (sl) return sl;
    // booking engine and payment pages -> the booking site, same path and query
    if (TO_BOOK.some(x => p === x || p.startsWith(x) || p + '/' === x)) {
      return new Response(null, { status: request.method === 'GET' || request.method === 'HEAD' ? 302 : 307, headers: { location: BOOK + '?locale=en&currency=USD&utm_source=website&utm_medium=old-link', 'cache-control': 'no-store' } });
    }
    // old pages -> new pages
    const old = OLD[p] || OLD[p + '/'] || (OLD_PREFIX.find(([a]) => p.startsWith(a)) || [])[1];
    if (old) return Response.redirect(home + old, 301);
    // the same pages without the closing slash
    if (PAGES.includes(p)) return Response.redirect(home + p + '/' + url.search, 301);
    // www and the old link-in-bio address -> the main address (email images stay served on visit)
    if ((host === 'www.negrilfooteprints.com' || host === 'visit.negrilfooteprints.com') && !p.startsWith('/img/')) {
      return Response.redirect(MAIN + p + url.search, 301);
    }
    return env.ASSETS.fetch(request);
  },
};

function reply(body, status = 200, maxAge = 300) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': `public, max-age=${maxAge}` },
  });
}

async function availability(url, env, ctx) {
  return reply({ ok: false, why: 'engine moved to SiteMinder' }, 503, 60);   // 15 Dec 2026
  const a = url.searchParams.get('in') || '', b = url.searchParams.get('out') || '';
  if (!DAY.test(a) || !DAY.test(b) || b <= a) return reply({ ok: false, error: 'dates' }, 400, 0);
  const nights = Math.round((Date.parse(b) - Date.parse(a)) / 864e5);
  if (nights > 30) return reply({ ok: false, error: 'too long' }, 400, 0);
  const today = new Date(Date.now() - 5 * 3600e3).toISOString().slice(0, 10);   // Jamaica date
  if (a < today) return reply({ ok: false, error: 'past' }, 400, 0);

  const cache = caches.default;
  const key = new Request(`https://cache.footeprints.internal/availability/${a}/${b}`);
  const hit = await cache.match(key);
  if (hit) return hit;

  const engine = (env.ENGINE || ENGINE_DEFAULT);
  // 1 adult, no children: every room type is listed, whatever its size
  const src = `${engine}?mphb_check_in_date=${a}&mphb_check_out_date=${b}&mphb_adults=1&mphb_children=0`;
  let res;
  try {
    res = await fetch(src, { headers: { 'user-agent': 'Mozilla/5.0 (compatible; FootePrints-availability/1.0)', accept: 'text/html' } });
  } catch (e) {
    return reply({ ok: false, error: 'engine unreachable' }, 502, 0);
  }
  if (!res.ok) return reply({ ok: false, error: 'engine ' + res.status }, 502, 0);

  const found = []; let cur = null, info = '';
  const rw = new HTMLRewriter()
    .on('.mphb_sc_search_results-info', { text(t) { info += t.text; } })
    .on('.mphb-reserve-room-section', {
      element(el) { cur = { title: (el.getAttribute('data-room-type-title') || '').trim(), n: 1, t: '' }; found.push(cur); },
    })
    .on('.mphb-available-rooms-count', {
      text(t) { if (!cur) return; cur.t += t.text; const m = cur.t.match(/of\s+(\d+)/i); if (m) cur.n = parseInt(m[1], 10); },
    });
  await rw.transform(res).arrayBuffer();
  if (!info.trim()) return reply({ ok: false, error: 'unexpected page' }, 502, 0);

  const out = { ok: true, in: a, out: b, nights, checked: new Date().toISOString(), total: 0, types: {} };
  for (const f of found) {
    if (!f.title) continue;
    const code = CODES[f.title.toLowerCase()] || f.title;
    out.types[code] = (out.types[code] || 0) + f.n;
    out.total += f.n;
  }
  const r = reply(out, 200, 300);
  ctx.waitUntil(cache.put(key, r.clone()));
  return r;
}
