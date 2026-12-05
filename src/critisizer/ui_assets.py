"""Styles and scripts for the site-wide header and the Home, Compare and Rate
pages. Inlined by render.py: the site loads no third-party or external script.

Colours come from the theme tokens in render.CSS (--bg, --surface, --line, --fg,
--muted, --accent, --clear), so Light mode keeps working on every page.
"""

SITE_CSS = """
.hdr { position: sticky; top: 0; z-index: 20; border-bottom: 1px solid var(--line);
  background: color-mix(in srgb, var(--bg) 82%, transparent);
  backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); }
.hdr-in { max-width: 1320px; margin: 0 auto; padding: 8px 40px; display: flex;
  flex-wrap: wrap; gap: 12px 40px; align-items: center; justify-content: space-between; }
.brand2 { display: inline-flex; align-items: center; gap: 10px; min-height: 44px;
  font-family: var(--head); font-weight: 700; font-size: 20px; color: var(--fg);
  text-decoration: none; }
.brand2 svg { fill: none; stroke: var(--accent); stroke-width: 2; }
.tagline { margin-left: 6px; padding-left: 14px; border-left: 1px solid var(--line);
  font-family: var(--body); font-size: 13px; font-weight: 500; font-style: italic;
  color: var(--muted); }
.nav2 { display: flex; flex-wrap: wrap; gap: 4px 32px; align-items: center; }
.lab { font-size: 12px; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; }
.lnk { position: relative; display: inline-flex; align-items: center; gap: 8px;
  min-height: 44px; padding: 0; border: 0; background: none; color: var(--muted);
  text-decoration: none; cursor: pointer; transition: color .2s; }
.lnk:hover, .lnk.on { color: var(--fg); }
.lnk::after { content: ''; position: absolute; left: 0; right: 0; bottom: 8px; height: 1px;
  background: var(--accent); transform: scaleX(0); transform-origin: left;
  transition: transform .35s ease; }
.lnk:hover::after, .lnk.on::after { transform: scaleX(1); }
.nav2 #theme { border: 0; background: none; padding: 0; min-height: 44px; color: var(--muted); }
.srch { max-width: 1320px; margin: 0 auto; padding: 8px 40px 28px; animation: drop .3s ease-out; }
.srch input, .uline { width: 100%; box-sizing: border-box; padding: 0; border: 0;
  border-bottom: 1px solid var(--line); background: transparent; color: var(--fg);
  font-family: var(--head); }
.srch input { height: 64px; font-size: 32px; }
.srch ol { list-style: none; margin: 8px 0 0; padding: 0; display: grid;
  grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); column-gap: 40px; }
.srch a { min-height: 52px; display: flex; align-items: center; gap: 16px;
  border-bottom: 1px solid var(--line); color: var(--fg); text-decoration: none; }
.srch a span:first-child { font-family: var(--head); font-size: 13px; color: var(--muted); }
.srch a span:nth-child(2) { flex: 1 1 auto; }
.srch a b { font-family: var(--head); color: var(--accent); }
.srch a b.no { color: var(--muted); font-weight: 500; }
.srch a:hover span:nth-child(2) { color: var(--accent); }
.page { overflow-x: clip; }
.sec { max-width: 1320px; margin: 0 auto; padding: 96px 40px; }
.gridbg { background-image: linear-gradient(color-mix(in srgb, var(--fg) 4%, transparent) 1px, transparent 1px),
  linear-gradient(90deg, color-mix(in srgb, var(--fg) 4%, transparent) 1px, transparent 1px);
  background-size: 88px 88px; border-bottom: 1px solid var(--line); position: relative; }
.kick { margin: 0; color: var(--accent); }
.kick.blue { color: var(--clear); }
.big { margin: 24px 0 0; font-family: var(--head); font-weight: 700; font-size: clamp(44px, 6.4vw, 84px);
  line-height: 0.98; letter-spacing: -0.03em; }
.big span, .h2 span { color: var(--muted); }
.lede { margin: 28px 0 0; max-width: 540px; font-size: 18px; color: var(--muted); }
.h2 { margin: 16px 0 0; font-family: var(--head); font-weight: 700; font-size: clamp(34px, 4vw, 52px);
  line-height: 1.02; letter-spacing: -0.02em; }
.ctas { margin-top: 40px; display: flex; flex-wrap: wrap; gap: 16px 40px; align-items: center; }
.btn { display: inline-flex; align-items: center; gap: 14px; min-height: 52px; padding: 0 28px;
  border: 0; border-radius: 999px; background: var(--accent); color: var(--bg);
  text-decoration: none; cursor: pointer; }
.btn.blue { background: var(--clear); }
.btn.plain { background: var(--fg); }
.btn[disabled] { opacity: .5; cursor: not-allowed; }
.arr { transition: transform .35s ease; fill: none; stroke: currentColor; stroke-width: 1.6;
  stroke-linecap: round; stroke-linejoin: round; flex: none; }
.btn:hover .arr, .lnk:hover .arr, .prow:hover .arr { transform: translateX(6px); }
.glow { position: absolute; border-radius: 50%; pointer-events: none;
  background: radial-gradient(circle, color-mix(in srgb, var(--accent) 16%, transparent),
  color-mix(in srgb, var(--accent) 4%, transparent) 40%, transparent 70%); }
.hero { position: relative; max-width: 1320px; margin: 0 auto; padding: 96px 40px 88px;
  display: flex; flex-wrap: wrap; gap: 48px; align-items: center; }
.hero > div:first-child { flex: 999 1 520px; min-width: 0; }
.herohex { flex: 1 1 440px; min-width: 0; display: flex; flex-direction: column; align-items: center; }
.herohex svg, .bighex svg { width: 100%; max-width: 480px; height: auto; overflow: visible; }
.heromet { margin-top: 8px; display: flex; align-items: baseline; gap: 16px; }
.heromet b { font-family: var(--head); font-size: 44px; line-height: 1; color: var(--accent); }
.heromet span { font-family: var(--head); font-size: 18px; }
.dots { margin-top: 10px; display: flex; gap: 2px; }
.dots button { width: 44px; height: 44px; border: 0; background: none; cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center; }
.dots i { display: block; height: 3px; width: 12px; border-radius: 2px; background: var(--line);
  transition: width .4s ease, background .4s ease; }
.dots button[aria-pressed='true'] i { width: 28px; background: var(--accent); }
.marq { overflow: hidden; border-bottom: 1px solid var(--line); padding: 22px 0; }
.marq > div { display: flex; width: max-content; animation: mq 48s linear infinite; }
.marq span { padding: 0 36px; font-family: var(--head); font-size: 26px; white-space: nowrap;
  color: var(--muted); }
.marq b { color: var(--accent); margin-left: 12px; }
.marq i { font-style: normal; color: var(--line); padding-left: 36px; }
.listhead { display: flex; flex-wrap: wrap; gap: 24px 48px; justify-content: space-between;
  align-items: flex-end; }
.filter { flex: 0 1 380px; }
.filter input { height: 52px; font-size: 22px; }
.plist2 { list-style: none; margin: 56px 0 0; padding: 0; border-bottom: 1px solid var(--line); }
.prow { display: flex; flex-wrap: wrap; gap: 20px 32px; align-items: center; padding: 28px 12px;
  border-top: 1px solid var(--line); color: var(--fg); text-decoration: none; transition: background .3s; }
.prow:hover { background: color-mix(in srgb, var(--fg) 3%, transparent); }
.prow .num { flex: 0 0 32px; font-family: var(--head); font-size: 14px; color: var(--muted); }
.prow svg.hex.mini { width: 88px; height: 88px; flex: none; }
.prow .body { flex: 1 1 360px; min-width: 0; display: flex; flex-direction: column; gap: 6px; }
.prow .tags { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; font-size: 13px; color: var(--muted); }
.tag { font-size: 11px; font-weight: 600; letter-spacing: .16em; text-transform: uppercase;
  padding: 3px 10px; border: 1px solid var(--line); border-radius: 999px; color: var(--accent); }
.tag.dim { color: var(--muted); }
.prow h3 { margin: 0; font-family: var(--head); font-size: 28px; font-weight: 500; line-height: 1.15;
  transition: color .25s; }
.prow:hover h3 { color: var(--accent); }
.prow p { margin: 0; max-width: 72ch; font-size: 14px; color: var(--muted); }
.prow .pscore { flex: 0 0 150px; text-align: right; font-size: 44px; line-height: 1; }
.prow .pscore small { font-size: 13px; line-height: 1.5; }
.prow > .arr { color: var(--muted); }
.prow:hover > .arr { color: var(--accent); }
.ways { margin-top: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 48px; }
.ways > div { border-top: 1px solid var(--line); padding-top: 28px; }
.ways span { font-family: var(--head); font-size: 14px; color: var(--accent); }
.ways h3 { margin: 14px 0 0; font-family: var(--head); font-size: 30px; line-height: 1.1; }
.ways p { margin: 16px 0 0; color: var(--muted); }
.ways .lnk { margin-top: 16px; color: var(--fg); }
.foot2 { border-top: 1px solid var(--line); }
.foot2 > div { max-width: 1320px; margin: 0 auto; padding: 40px 40px 0; display: flex; flex-wrap: wrap;
  gap: 16px 48px; justify-content: space-between; color: var(--muted); font-size: 13px; }
.foot2 nav { display: flex; gap: 28px; }
.foot2 nav a { text-decoration: none; }
.wordmark { max-width: 1320px; margin: 0 auto; padding: 24px 40px 0; font-family: var(--head);
  font-weight: 700; font-size: clamp(80px, 13vw, 168px); line-height: .8; letter-spacing: -.04em;
  color: var(--surface); overflow: hidden; white-space: nowrap; }
.pick { margin-top: 48px; display: flex; flex-wrap: wrap; align-items: flex-end; gap: 24px 32px; }
.pick > div { flex: 1 1 320px; }
.pick label { display: flex; align-items: center; gap: 10px; }
.pick select, .rsel { height: 56px; font-size: 20px; }
.pick select option, .rsel option { background: var(--surface); color: var(--fg); }
.dotA, .dotB { width: 8px; height: 8px; border-radius: 50%; background: var(--accent); }
.dotB { background: var(--clear); }
.cA { color: var(--accent); } .cB { color: var(--clear); }
.swap { width: 52px; height: 52px; display: inline-flex; align-items: center; justify-content: center;
  border: 1px solid var(--line); border-radius: 50%; background: none; color: var(--fg); cursor: pointer; }
.split { max-width: 1320px; margin: 0 auto; padding: 72px 40px 112px; display: flex; flex-wrap: wrap;
  gap: 64px; align-items: flex-start; }
.bighex { flex: 1 1 460px; min-width: 0; position: sticky; top: 96px; display: flex;
  flex-direction: column; align-items: center; }
.bighex .glow { left: 50%; top: 220px; width: 560px; height: 560px; transform: translate(-50%, -50%); }
.legend { position: relative; margin-top: 12px; display: flex; gap: 16px; }
.legend > * { min-width: 170px; padding: 12px 18px; border: 0; border-top: 2px solid var(--accent);
  background: none; text-align: left; color: var(--fg); transition: opacity .2s; }
.legend > .B { border-top-color: var(--clear); }
.legend button { cursor: pointer; }
.legend button[aria-pressed='false'] { opacity: .4; }
.legend b { display: block; font-family: var(--head); font-size: 36px; line-height: 1.1; }
.legend small { font-size: 12px; color: var(--muted); }
.hint { position: relative; margin: 14px 0 0; max-width: 400px; text-align: center; font-size: 12.5px; color: var(--muted); }
.rows { flex: 999 1 520px; min-width: 0; }
.rowshead { display: flex; justify-content: space-between; gap: 16px; padding: 0 12px 16px;
  color: var(--muted); font-size: 13px; }
.rowlist { border-bottom: 1px solid var(--line); }
.arow { display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px; width: 100%;
  min-height: 88px; padding: 20px 12px; border: 0; border-top: 1px solid var(--line);
  background: transparent; color: var(--fg); text-align: left; font: inherit; cursor: pointer;
  transition: background .2s; }
.arow:hover, .arow.hv { background: color-mix(in srgb, var(--fg) 4%, transparent); }
.arow[aria-pressed='true'] { background: color-mix(in srgb, var(--accent) 10%, transparent); }
.arow .n { flex: 0 0 28px; font-family: var(--head); font-size: 14px; color: var(--muted); }
.arow .t { flex: 1 1 180px; display: flex; flex-direction: column; }
.arow .t b { font-family: var(--head); font-size: 22px; font-weight: 500; line-height: 1.2; }
.arow .t small { font-size: 13px; color: var(--muted); }
.arow .bars { flex: 1 1 240px; display: flex; flex-direction: column; gap: 12px; }
.bar { display: flex; align-items: center; gap: 14px; }
.track { position: relative; flex: 1 1 auto; height: 6px; border-radius: 3px; background: var(--line); }
.track.na { background: none; border: 1px dashed var(--line); }
.fill { position: absolute; inset: 0 auto 0 0; border-radius: 3px;
  transition: width .6s cubic-bezier(.2,.7,.2,1); }
.bar span:last-child { flex: 0 0 104px; font-size: 13px; font-weight: 600; }
.verdict { margin-top: 48px; }
.verdict h2 { margin: 14px 0 0; font-family: var(--head); font-size: 30px; line-height: 1.15; }
.verdict > p { margin: 10px 0 0; color: var(--muted); }
.finds { margin-top: 36px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 40px; }
.finds > div { border-top: 2px solid var(--accent); padding-top: 16px; }
.finds > div.B { border-top-color: var(--clear); }
.finds ol { list-style: none; margin: 8px 0 0; padding: 0; }
.finds li, .finds .empty { display: flex; justify-content: space-between; align-items: baseline; gap: 16px;
  padding: 12px 0; border-bottom: 1px solid var(--line); }
.finds li b { flex: none; font-family: var(--head); font-size: 20px; }
.finds .empty { color: var(--muted); }
.finds small { display: block; margin-top: 8px; font-size: 12.5px; color: var(--muted); }
.steps { list-style: none; margin: 48px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 24px; }
.steps li { flex: 1 1 200px; display: flex; flex-direction: column; gap: 10px; padding-top: 16px;
  border-top: 2px solid var(--line); color: var(--muted); font-size: 14px; transition: color .3s, border-color .4s; }
.steps li.done { border-top-color: var(--clear); color: var(--fg); }
.steps li span { font-family: var(--head); font-size: 13px; }
.steps li.done span { color: var(--clear); }
.srow { padding: 22px 12px 14px; border-top: 1px solid var(--line); transition: background .2s; }
.srow:hover, .srow.hv { background: color-mix(in srgb, var(--fg) 4%, transparent); }
.srow .top { display: flex; align-items: baseline; gap: 20px; }
.srow .top label { font-family: var(--head); font-size: 22px; font-weight: 500; line-height: 1.2; }
.srow .top small { display: block; font-size: 13px; color: var(--muted); }
.srow .top output { margin-left: auto; font-family: var(--head); font-weight: 700; font-size: 32px;
  line-height: 1; color: var(--clear); font-variant-numeric: tabular-nums; }
.srow .slide { margin: 12px 0 0 48px; }
.srow input[type=range] { width: 100%; height: 24px; margin: 0; accent-color: var(--clear); }
.srow input[type=range]:disabled { opacity: .6; }
.tickline { position: relative; height: 20px; margin: 2px 8px 0; font-size: 12px; color: var(--muted); }
.tickline i { position: absolute; top: 0; width: 2px; height: 8px; border-radius: 1px; background: var(--accent);
  transition: left .5s cubic-bezier(.2,.7,.2,1); }
.tickline span { position: absolute; top: 4px; font-size: 11.5px; color: var(--accent); white-space: nowrap;
  transition: left .5s cubic-bezier(.2,.7,.2,1); }
.panel { margin-top: 48px; }
.panel h2 { margin: 14px 0 0; font-family: var(--head); font-size: 30px; line-height: 1.15; }
.panel > p { margin: 10px 0 0; color: var(--muted); }
.field { margin-top: 24px; }
.field label { display: block; color: var(--muted); }
.field textarea { width: 100%; box-sizing: border-box; min-height: 96px; margin-top: 8px; padding: 12px 0;
  border: 0; border-bottom: 1px solid var(--line); background: transparent; color: var(--fg);
  font: inherit; font-size: 16px; resize: vertical; }
.field input { height: 48px; font-family: var(--body); font-size: 16px; margin-top: 4px; }
.field small { display: block; margin-top: 6px; font-size: 12.5px; color: var(--muted); }
.msg { margin: 16px 0 0; font-size: 14px; color: var(--muted); }
.msg.err { color: #e5867a; }
.auth { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px 24px; }
.rise { animation: rise .8s cubic-bezier(.2,.7,.2,1) both; }
.spin { animation: spin 90s linear infinite; transform-origin: 50% 50%; transform-box: fill-box; }
.pulse { animation: pulse 5s ease-in-out infinite; }
@keyframes rise { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: none; } }
@keyframes drop { from { opacity: 0; transform: translateY(-8px); } to { opacity: 1; transform: none; } }
@keyframes mq { to { transform: translateX(-50%); } }
@keyframes spin { to { transform: rotate(360deg); } }
@keyframes pulse { 0%, 100% { opacity: .25; } 50% { opacity: .75; } }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
@media (max-width: 720px) {
  .hdr-in, .srch, .sec, .hero, .split, .foot2 > div, .wordmark { padding-left: 20px; padding-right: 20px; }
  .tagline { display: none; }
  .prow .pscore { flex-basis: auto; text-align: left; }
  .bighex { position: static; }
}
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; } }
"""

# Shared by every page: the Search panel in the header.
SITE_JS = r"""
(function () {
  var btn = document.getElementById('srch-btn'), panel = document.getElementById('srch');
  var dataEl = document.getElementById('cz-search');
  if (!btn || !panel || !dataEl) return;
  var all = JSON.parse(dataEl.textContent), input = panel.querySelector('input'),
      list = panel.querySelector('ol'), none = panel.querySelector('.msg');
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
    return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; }); }
  function run() {
    var q = input.value.trim().toLowerCase(), html = '', n = 0;
    all.forEach(function (p, i) {
      if (q && (p.name + ' ' + p.year).toLowerCase().indexOf(q) === -1) return;
      n++;
      html += '<li><a href="/policies/' + encodeURIComponent(p.slug) + '"><span>' +
        String(i + 1).padStart(2, '0') + '</span><span>' + esc(p.name) + '</span>' +
        (p.overall == null ? '<b class="no">not yet rated</b>' : '<b>' + p.overall.toFixed(1) + '</b>') +
        '</a></li>';
    });
    list.innerHTML = html;
    none.hidden = n !== 0;
  }
  function set(open) {
    panel.hidden = !open;
    btn.setAttribute('aria-expanded', String(open));
    btn.classList.toggle('on', open);
    if (open) { run(); input.focus(); }
  }
  btn.addEventListener('click', function () { set(panel.hidden); });
  input.addEventListener('input', run);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !panel.hidden) { set(false); btn.focus(); }
  });
})();
"""

# Hexagon drawing, tweening and the three interactive pages. Each page part
# runs only when its root element is present.
PAGES_JS = r"""
(function () {
  'use strict';
  var dataEl = document.getElementById('cz-data');
  if (!dataEl) return;
  var D = JSON.parse(dataEl.textContent), P = D.policies;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ACC = 'var(--accent)', CLR = 'var(--clear)';

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
    return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; }); }
  function f(n) { return n.toFixed(1); }
  function num(i) { return String(i + 1).padStart(2, '0'); }
  function mix(c, pct) { return 'color-mix(in srgb, ' + c + ' ' + pct + '%, transparent)'; }
  function kit(cx, cy, r) {
    function pos(i, v) { var t = (-90 + 60 * i) * Math.PI / 180;
      return [cx + r * v / 100 * Math.cos(t), cy + r * v / 100 * Math.sin(t)]; }
    function poly(vs) { return vs.map(function (v, i) { return pos(i, v).map(f).join(','); }).join(' '); }
    return {pos: pos, poly: poly, cx: cx, cy: cy};
  }
  function firm(x) { return x.s === 'scored' || x.s === 'none'; }
  function val(x) { return x.v != null ? x.v : 50; }
  function rnd(v) { return Math.round(v); }
  function full(x) {
    if (x.s === 'scored') return String(rnd(x.v));
    if (x.s === 'projected') return rnd(x.v) + ' · projected';
    if (x.s === 'none') return '0 · no negative evidence';
    return (x.s === 'early' ? 'too early' : 'not assessed') + (x.n ? ' · look again ' + x.n : '');
  }
  function short(x) {
    if (x.s === 'scored') return String(rnd(x.v));
    if (x.s === 'projected') return rnd(x.v) + '* projected';
    if (x.s === 'none') return '0 · clear';
    return x.s === 'early' ? 'too early' : 'not assessed';
  }
  function ov(p) { return p.overall == null ? 'not yet rated' : p.overall.toFixed(1); }

  function rings(K, extra) {
    var s = '';
    [25, 50, 75, 100].forEach(function (l, i) {
      s += '<polygon class="' + (extra || '') + '" style="fill:none;stroke:var(--line);stroke-width:1;animation-delay:' +
        (i * 0.6) + 's" points="' + K.poly([l, l, l, l, l, l]) + '"/>';
    });
    return s;
  }
  function spokes(K, sel, hov) {
    var s = '';
    for (var i = 0; i < 6; i++) {
      var e = K.pos(i, 100), on = i === sel, hv = i === hov;
      if (on || hv) s += '<line x1="' + K.cx + '" y1="' + K.cy + '" x2="' + f(e[0]) + '" y2="' + f(e[1]) +
        '" style="stroke:' + mix('var(--fg)', on ? 10 : 5) + ';stroke-width:22;stroke-linecap:round"/>';
      s += '<line x1="' + K.cx + '" y1="' + K.cy + '" x2="' + f(e[0]) + '" y2="' + f(e[1]) +
        '" style="stroke:' + (on ? 'var(--fg)' : 'var(--line)') + ';stroke-width:' + (on ? 1.5 : 1) + '"/>';
    }
    return s;
  }
  function labels(K, sel, hov) {
    var s = '';
    D.labels.forEach(function (t, i) {
      var p = K.pos(i, 126), on = i === sel || i === hov;
      s += '<text x="' + f(p[0]) + '" y="' + f(p[1]) + '" style="fill:' + (on ? 'var(--fg)' : 'var(--muted)') +
        ';font-size:11px;letter-spacing:.12em;font-weight:' + (on ? 700 : 600) +
        ';font-family:var(--body);text-anchor:middle;dominant-baseline:middle">' + esc(t.toUpperCase()) + '</text>';
    });
    return s;
  }
  // One policy's shape, drawn like the scorecard: dashed shape through every
  // corner (placeholders at 50), solid edges between counted values.
  function layer(K, ax, vals, c, pct, sel) {
    var pts = vals.map(function (v, i) { return K.pos(i, v); }), s = '';
    s += '<polygon points="' + K.poly(vals) + '" style="fill:' + mix(c, pct) + ';stroke:' + c +
      ';stroke-width:1.6;stroke-dasharray:5 4;stroke-linejoin:round;filter:drop-shadow(0 0 16px ' + mix(c, 35) + ')"/>';
    for (var i = 0; i < 6; i++) {
      var j = (i + 1) % 6;
      if (firm(ax[i]) && firm(ax[j])) s += '<line x1="' + f(pts[i][0]) + '" y1="' + f(pts[i][1]) + '" x2="' +
        f(pts[j][0]) + '" y2="' + f(pts[j][1]) + '" style="stroke:' + c + ';stroke-width:2.4;stroke-linecap:round"/>';
    }
    ax.forEach(function (x, i) {
      var p = pts[i], on = i === sel, st;
      if (x.s === 'scored') st = 'fill:' + c + (on ? ';stroke:var(--bg);stroke-width:2' : '');
      else if (x.s === 'projected') st = 'fill:none;stroke:' + c + ';stroke-width:2;stroke-dasharray:3 3';
      else if (x.s === 'none') st = 'fill:var(--bg);stroke:' + c + ';stroke-width:2.2';
      else st = 'fill:var(--bg);stroke:var(--muted);stroke-width:1.6;stroke-dasharray:3 3';
      s += '<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="' + (on ? 7 : 5) + '" style="' + st + '"><title>' +
        esc(D.names[i] + ': ' + full(x)) + '</title></circle>';
      if (x.s === 'projected') s += '<text x="' + f(p[0]) + '" y="' + f(p[1] - 12) + '" style="fill:' + c +
        ';font-size:20px;font-weight:700;text-anchor:middle">*</text>';
    });
    return s;
  }

  function Tween(draw) { this.cur = null; this.tgt = null; this.raf = 0; this.draw = draw; }
  Tween.prototype.to = function (t) {
    if (!this.cur || this.cur.length !== t.length) this.cur = t.map(function () { return 0; });
    this.tgt = t.slice();
    if (reduce) { this.cur = this.tgt.slice(); this.draw(this.cur); return; }
    if (!this.raf) this.step();
  };
  Tween.prototype.step = function () {
    var self = this, done = true;
    this.cur = this.cur.map(function (c, i) {
      var d = self.tgt[i] - c;
      if (Math.abs(d) > 0.25) { done = false; return c + d * 0.14; }
      return self.tgt[i];
    });
    this.draw(this.cur);
    this.raf = done ? 0 : requestAnimationFrame(function () { self.step(); });
  };
  Tween.prototype.redraw = function () { if (this.cur) this.draw(this.cur); };

  function param(name) { return new URLSearchParams(location.search).get(name); }
  function indexOf(slug, fallback) {
    for (var i = 0; i < P.length; i++) if (P[i].slug === slug) return i;
    return fallback;
  }

  // ------------------------------------------------------------ home hero
  var hero = document.getElementById('hero-hex');
  if (hero) (function () {
    var R = P.filter(function (p) { return p.overall != null; });
    if (!R.length) return;
    var K = kit(240, 230, 150), at = 0, paused = false;
    var outer = K.poly([116, 116, 116, 116, 116, 116]);
    var score = document.getElementById('hero-score'), name = document.getElementById('hero-name'),
        dots = document.getElementById('hero-dots');
    var tw = new Tween(function (cur) {
      var p = R[at];
      hero.innerHTML = '<polygon class="spin" points="' + outer + '" style="fill:none;stroke:' + mix(ACC, 35) +
        ';stroke-width:1;stroke-dasharray:2 10"/>' + rings(K, 'pulse') + spokes(K, null, null) +
        layer(K, p.ax, cur, ACC, 30, null) + labels(K, null, null);
    });
    function show(i) {
      at = i;
      var p = R[at];
      score.textContent = p.overall.toFixed(1);
      name.innerHTML = esc(p.name) + ' <span>(' + p.year + ')</span>';
      hero.setAttribute('aria-label', p.name + ', overall ' + p.overall.toFixed(1));
      [].forEach.call(dots.children, function (b, k) { b.setAttribute('aria-pressed', String(k === at)); });
      tw.to(p.ax.map(val));
    }
    dots.innerHTML = R.slice(0, 8).map(function (p) {
      return '<button type="button" aria-pressed="false" aria-label="Show ' + esc(p.name) + '"><i></i></button>';
    }).join('');
    [].forEach.call(dots.children, function (b, k) {
      b.addEventListener('click', function () { paused = true; show(k); });
    });
    show(0);
    if (!reduce) setInterval(function () {
      if (!paused && !document.hidden) show((at + 1) % Math.min(R.length, 8));
    }, 3600);
  })();

  // -------------------------------------------------------------- compare
  var cmp = document.getElementById('compare');
  if (cmp && P.length > 1) (function () {
    var K = kit(230, 220, 150);
    var st = {a: indexOf(param('a'), 0), b: indexOf(param('b'), 1), sel: null, hov: null, showA: true, showB: true};
    if (st.a === st.b) st.b = st.a === 0 ? 1 : 0;
    var selA = document.getElementById('pa'), selB = document.getElementById('pb'),
        svg = document.getElementById('cmp-hex'), rows = document.getElementById('cmp-rows'),
        legend = document.getElementById('cmp-legend'), verdict = document.getElementById('cmp-verdict'),
        nameA = document.getElementById('nameA'), nameB = document.getElementById('nameB');
    var tw = new Tween(function (cur) {
      var A = P[st.a], B = P[st.b], s = spokes(K, st.sel, st.hov) + rings(K);
      if (st.showB) s += layer(K, B.ax, cur.slice(6), CLR, 18, st.sel);
      if (st.showA) s += layer(K, A.ax, cur.slice(0, 6), ACC, 26, st.sel);
      svg.innerHTML = s + labels(K, st.sel, st.hov);
    });
    function bar(x, c) {
      return '<span class="track' + (x.v == null ? ' na' : '') + '"><span class="fill" style="width:' + (x.v || 0) +
        '%;background:' + c + ';opacity:' + (x.s === 'projected' ? .45 : 1) + '"></span></span>';
    }
    function pointer(p, x, i, cls) {
      var list = x.find || [], h = '<div class="' + cls + '"><p class="lab ' + (cls === 'B' ? 'cB' : 'cA') + '">' +
        esc(p.name) + '</p>';
      if (list.length) {
        h += '<ol>' + list.map(function (fd) {
          return '<li><span>' + esc(fd[0]) + '</span><b class="' + (cls === 'B' ? 'cB' : 'cA') + '">' + fd[1] +
            (fd[2] ? '*' : '') + '</b></li>';
        }).join('') + '</ol>';
        if (list.some(function (fd) { return fd[2]; })) h += '<small>* Projected, not in the rating.</small>';
      } else {
        h += '<p class="empty">' + (x.s === 'none' ? 'Checked: no negative evidence found in the collected sources.' :
          (x.s === 'early' ? 'Too early to assess' : 'Not assessed yet') + (x.n ? '. Look again: ' + esc(x.n) + '.' : '.')) + '</p>';
      }
      return h + '</div>';
    }
    function render() {
      var A = P[st.a], B = P[st.b];
      selA.value = String(st.a); selB.value = String(st.b);
      nameA.textContent = A.name; nameB.textContent = B.name;
      document.title = A.name + ' vs ' + B.name + ' · critiSizer';
      try { history.replaceState(null, '', '?a=' + encodeURIComponent(A.slug) + '&b=' + encodeURIComponent(B.slug)); } catch (e) {}
      legend.innerHTML = [[A, 'showA', ''], [B, 'showB', 'B']].map(function (r) {
        return '<button type="button" class="' + r[2] + '" data-flip="' + r[1] + '" aria-pressed="' + st[r[1]] + '"><b class="' +
          (r[2] ? 'cB' : 'cA') + '">' + ov(r[0]) + '</b><small>' + (st[r[1]] ? 'tap to hide' : 'hidden · tap to show') +
          '</small></button>';
      }).join('');
      rows.innerHTML = D.names.map(function (n, i) {
        var a = A.ax[i], b = B.ax[i];
        return '<button type="button" class="arow' + (st.hov === i ? ' hv' : '') + '" data-i="' + i + '" aria-pressed="' +
          (st.sel === i) + '"><span class="n">' + num(i) + '</span><span class="t"><b>' + esc(n) + '</b><small>' +
          esc(D.questions[i]) + '</small></span><span class="bars"><span class="bar">' + bar(a, ACC) +
          '<span class="cA">' + esc(short(a)) + '</span></span><span class="bar">' + bar(b, CLR) + '<span class="cB">' +
          esc(short(b)) + '</span></span></span></button>';
      }).join('');
      var v, line, sel = st.sel;
      if (sel == null) { v = 'Tap an aspect to see who drew more criticism.'; line = 'Overall: ' + A.name + ' ' + ov(A) + ', ' + B.name + ' ' + ov(B) + '.'; }
      else {
        var a = A.ax[sel], b = B.ax[sel], N = D.names[sel];
        if (!firm(a) && !firm(b)) { v = 'Neither has a firm score on ' + N + '.'; line = A.name + ': ' + full(a) + '. ' + B.name + ': ' + full(b) + '.'; }
        else if (!firm(a) || !firm(b)) {
          var fp = firm(a) ? A : B, o = firm(a) ? b : a, op = firm(a) ? B : A;
          v = 'Only ' + fp.name + ' has a firm score on ' + N + '.';
          line = op.name + ' is ' + full(o) + (o.s === 'projected' ? ', which is kept out of its overall' : '') + ', so this is not a like-for-like comparison.';
        } else if (rnd(a.v) === rnd(b.v)) { v = 'Level on ' + N + ' at ' + rnd(a.v) + '.'; line = 'Both drew the same documented criticism here.'; }
        else { v = (a.v > b.v ? A.name : B.name) + ' drew more criticism on ' + N + '.'; line = 'A gap of ' + rnd(Math.abs(a.v - b.v)) + ' points on a 0–100 scale.'; }
      }
      verdict.innerHTML = '<p class="lab kick">Verdict</p><h2>' + esc(v) + '</h2><p>' + esc(line) + '</p>' +
        (sel == null ? '' : '<div class="finds">' + pointer(A, A.ax[sel], sel, '') + pointer(B, B.ax[sel], sel, 'B') + '</div>');
      tw.to(A.ax.map(val).concat(B.ax.map(val)));
    }
    function setPair(a, b) {
      if (a === b) { var t = st.a; a = st.b === b ? st.b : a; b = t; }
      st.a = a; st.b = b; render();
    }
    selA.addEventListener('change', function () {
      var v = +selA.value; if (v === st.b) { st.b = st.a; } st.a = v; render();
    });
    selB.addEventListener('change', function () {
      var v = +selB.value; if (v === st.a) { st.a = st.b; } st.b = v; render();
    });
    document.getElementById('swap').addEventListener('click', function () { setPair(st.b, st.a); });
    rows.addEventListener('click', function (e) {
      var r = e.target.closest('.arow'); if (!r) return;
      var i = +r.dataset.i; st.sel = st.sel === i ? null : i; render();
      var again = rows.querySelector('[data-i="' + i + '"]'); if (again) again.focus();
    });
    function hover(i) { if (st.hov === i) return; st.hov = i;
      [].forEach.call(rows.children, function (r, k) { r.classList.toggle('hv', k === i); }); tw.redraw(); }
    rows.addEventListener('mouseover', function (e) { var r = e.target.closest('.arow'); if (r) hover(+r.dataset.i); });
    rows.addEventListener('mouseleave', function () { hover(null); });
    rows.addEventListener('focusin', function (e) { var r = e.target.closest('.arow'); if (r) hover(+r.dataset.i); });
    rows.addEventListener('focusout', function () { hover(null); });
    legend.addEventListener('click', function (e) {
      var b = e.target.closest('[data-flip]'); if (!b) return; st[b.dataset.flip] = !st[b.dataset.flip]; render();
    });
    render();
  })();

  // ----------------------------------------------------------------- rate
  var rate = document.getElementById('rate');
  if (rate && P.length) (function () {
    var K = kit(230, 220, 150), TOKEN = 'critisizer_token';
    var st = {p: indexOf(param('policy'), 0), you: [50, 50, 50, 50, 50, 50], touched: false, mine: null, hov: null};
    var sel = document.getElementById('rp'), svg = document.getElementById('rate-hex'),
        rows = document.getElementById('rate-rows'), edOv = document.getElementById('ed-ov'),
        youOv = document.getElementById('you-ov'), steps = document.getElementById('steps'),
        gap = document.getElementById('gap'), auth = document.getElementById('auth'),
        form = document.getElementById('send'), locked = document.getElementById('locked'),
        msg = document.getElementById('rate-msg');
    function token() { try { return localStorage.getItem(TOKEN); } catch (e) { return null; } }
    function setToken(t) { try { if (t) localStorage.setItem(TOKEN, t); else localStorage.removeItem(TOKEN); } catch (e) {} }
    function say(el, text, err) { el.textContent = text || ''; el.classList.toggle('err', !!err); el.hidden = !text; }
    var tw = new Tween(function (cur) {
      var p = P[st.p], ev = cur.slice(0, 6), yv = cur.slice(6), s = rings(K) + spokes(K, null, st.hov);
      s += layer(K, p.ax, ev, ACC, 26, null);
      s += '<polygon points="' + K.poly(yv) + '" style="fill:' + mix(CLR, 12) + ';stroke:' + CLR +
        ';stroke-width:2.4;stroke-linejoin:round;filter:drop-shadow(0 0 16px ' + mix(CLR, 35) + ')"/>';
      yv.forEach(function (v, i) { var q = K.pos(i, v);
        s += '<circle cx="' + f(q[0]) + '" cy="' + f(q[1]) + '" r="' + (i === st.hov ? 7 : 5) + '" style="fill:' + CLR + ';stroke:var(--bg);stroke-width:2"/>'; });
      svg.innerHTML = s + labels(K, null, st.hov);
    });
    function edTxt(x) {
      if (x.s === 'scored') return String(rnd(x.v));
      if (x.s === 'projected') return rnd(x.v) + '* (projected)';
      if (x.s === 'none') return '0 (no negative evidence)';
      return x.s === 'early' ? 'too early to assess' : 'not assessed yet';
    }
    function buildRows() {
      var p = P[st.p], dis = st.mine ? ' disabled' : '';
      rows.innerHTML = D.names.map(function (n, i) {
        var x = p.ax[i], v = x.v || 0, shift = v > 80 ? '-100%' : v < 20 ? '0' : '-50%';
        var tick = x.v == null ? 'Editors: ' + esc(edTxt(x)) :
          '<i style="left:' + v + '%"></i><span style="left:' + v + '%;transform:translateX(' + shift + ')">Editors ' + esc(edTxt(x)) + '</span>';
        return '<div class="srow" data-i="' + i + '"><div class="top"><span class="n" style="flex:0 0 28px;font-family:var(--head);font-size:14px;color:var(--muted)">' +
          num(i) + '</span><div><label for="ax' + i + '">' + esc(n) + '</label><small>' + esc(D.questions[i]) +
          '</small></div><output id="out' + i + '" for="ax' + i + '">' + st.you[i] + '</output></div><div class="slide">' +
          '<input id="ax' + i + '" type="range" min="0" max="100" step="1" value="' + st.you[i] + '" data-i="' + i + '"' + dis +
          '><div class="tickline">' + tick + '</div></div></div>';
      }).join('');
    }
    function update() {
      var p = P[st.p], best = -1, gd = 0;
      p.ax.forEach(function (x, i) { if (firm(x) && Math.abs(st.you[i] - x.v) > gd) { gd = Math.abs(st.you[i] - x.v); best = i; } });
      var avg = Math.round(st.you.reduce(function (s, v) { return s + v; }, 0) / 6 * 10) / 10;
      edOv.textContent = ov(p); youOv.textContent = avg;
      svg.setAttribute('aria-label', 'Editors ' + ov(p) + ', you ' + avg);
      var done = [true, st.touched || !!st.mine, !!st.mine];
      [].forEach.call(steps.children, function (li, k) {
        li.classList.toggle('done', done[k]);
        li.firstChild.textContent = (done[k] ? 'Done · ' : '') + num(k);
      });
      var t, l, extra = '';
      if (st.mine) { t = 'Your rating is locked.'; l = 'You rated this policy on ' + new Date(st.mine.created_at).toLocaleDateString() + '.'; }
      else if (!st.touched) { t = 'Move a slider to start.'; l = 'The teal tick under each slider marks the editors’ score.'; }
      else if (best < 0 || gd < 5) { t = 'You broadly agree with the editors.'; l = 'Every axis the editors scored is within 5 points of yours.'; }
      else {
        t = 'Biggest gap: ' + D.names[best] + ', ' + rnd(gd) + ' points.';
        l = 'You rate it ' + (st.you[best] < p.ax[best].v ? 'softer' : 'harsher') + ' than the editors (you ' + st.you[best] + ', editors ' + rnd(p.ax[best].v) + ').';
        var fd = (p.ax[best].find || [])[0];
        if (fd) extra = '<p class="fact">Editors’ strongest finding here: <strong>' + esc(fd[0]) + '</strong> <b class="cA">' + fd[1] + '</b></p>';
      }
      gap.innerHTML = '<p class="lab kick blue">Where you stand</p><h2>' + esc(t) + '</h2><p>' + esc(l) + '</p>' + extra;
      tw.to(p.ax.map(val).concat(st.you));
    }
    function showState() {
      var signed = !!token();
      auth.hidden = signed || !!st.mine;
      form.hidden = !signed || !!st.mine;
      locked.hidden = !st.mine;
      if (st.mine) {
        locked.querySelector('h2').textContent = 'Your rating for ' + P[st.p].name + ' is in.';
        locked.querySelector('.status').textContent = st.mine.status === 'accepted' ? 'Verified and counted in the people’s averages.' :
          st.mine.status === 'rejected' ? 'Not counted: it did not pass verification.' :
          'Pending: our team and model verify every rating before it counts. Ratings are locked once sent.';
      }
    }
    function loadMine() {
      st.mine = null; showState();
      var t = token(); if (!t) return;
      fetch('/api/policies/' + encodeURIComponent(P[st.p].slug) + '/ratings/mine', {headers: {Authorization: 'Bearer ' + t}})
        .then(function (r) {
          if (r.status === 401) { setToken(null); showState(); return null; }
          return r.ok ? r.json() : null;
        })
        .then(function (m) {
          if (!m) return;
          st.mine = m;
          if (m.aspects) st.you = D.codes.map(function (c) { return m.aspects[c] != null ? m.aspects[c] : m.value; });
          else st.you = D.codes.map(function () { return m.value; });
          buildRows(); update(); showState();
        }).catch(function () {});
    }
    function choose(i) {
      st.p = i; st.you = [50, 50, 50, 50, 50, 50]; st.touched = false; st.mine = null;
      sel.value = String(i);
      try { history.replaceState(null, '', '?policy=' + encodeURIComponent(P[i].slug)); } catch (e) {}
      buildRows(); update(); loadMine(); say(msg, '');
    }
    sel.addEventListener('change', function () { choose(+sel.value); });
    rows.addEventListener('input', function (e) {
      if (e.target.type !== 'range') return;
      var i = +e.target.dataset.i; st.you[i] = +e.target.value; st.touched = true;
      document.getElementById('out' + i).textContent = st.you[i]; update();
    });
    function hover(i) { if (st.hov === i) return; st.hov = i;
      [].forEach.call(rows.children, function (r, k) { r.classList.toggle('hv', k === i); }); tw.redraw(); }
    rows.addEventListener('mouseover', function (e) { var r = e.target.closest('.srow'); if (r) hover(+r.dataset.i); });
    rows.addEventListener('mouseleave', function () { hover(null); });
    rows.addEventListener('focusin', function (e) { var r = e.target.closest('.srow'); if (r) hover(+r.dataset.i); });
    document.getElementById('from-editors').addEventListener('click', function () {
      if (st.mine) return;
      st.you = P[st.p].ax.map(val); st.touched = true; buildRows(); update();
    });

    var authMsg = document.getElementById('auth-msg');
    function signIn(create) {
      var email = document.getElementById('em').value.trim(), pw = document.getElementById('pw').value;
      if (!email || !pw) { say(authMsg, 'Enter your email and password.', true); return; }
      var body = JSON.stringify({email: email, password: pw}), h = {'Content-Type': 'application/json'};
      var first = create ? fetch('/api/signup', {method: 'POST', headers: h, body: body}) : Promise.resolve({ok: true});
      first.then(function (r) {
        if (!r.ok) return r.json().then(function (j) { throw new Error(j.detail && j.detail.length ? (j.detail[0].msg || j.detail) : (j.detail || 'Could not create the account.')); });
        return fetch('/api/login', {method: 'POST', headers: h, body: body});
      }).then(function (r) {
        if (!r.ok) throw new Error('Wrong email or password.');
        return r.json();
      }).then(function (j) { setToken(j.token); say(authMsg, ''); loadMine(); showState(); })
        .catch(function (e) { say(authMsg, String(e.message || e), true); });
    }
    document.getElementById('signin').addEventListener('click', function () { signIn(false); });
    document.getElementById('signup').addEventListener('click', function () { signIn(true); });
    document.getElementById('signout').addEventListener('click', function () { setToken(null); st.mine = null; showState(); });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!st.touched) { say(msg, 'Move at least one slider first.', true); return; }
      var aspects = {}; D.codes.forEach(function (c, i) { aspects[c] = st.you[i]; });
      var comment = document.getElementById('cm').value.trim(), src = document.getElementById('src').value.trim();
      var payload = {aspects: aspects, comment: comment || null, source_url: src || null};
      var btn = form.querySelector('button[type=submit]'); btn.disabled = true; say(msg, 'Sending…');
      fetch('/api/policies/' + encodeURIComponent(P[st.p].slug) + '/ratings', {
        method: 'POST', headers: {'Content-Type': 'application/json', Authorization: 'Bearer ' + token()},
        body: JSON.stringify(payload)
      }).then(function (r) {
        if (r.status === 201 || r.status === 409) { say(msg, ''); loadMine(); return; }
        if (r.status === 401) { setToken(null); showState(); say(msg, ''); return; }
        if (r.status === 429) { say(msg, 'Too many attempts. Wait a minute and try again.', true); return; }
        return r.json().then(function (j) {
          var d = j.detail; say(msg, typeof d === 'string' ? d : (d && d[0] && d[0].msg) || 'Could not send the rating.', true);
        });
      }).catch(function () { say(msg, 'Network problem. Try again.', true); })
        .then(function () { btn.disabled = false; });
    });

    choose(st.p);
  })();
})();
"""

# Policy page motion. The page body itself is unchanged (render.policy_html);
# this only animates it. Above the fold animates on load with CSS alone; the
# aspect cards further down reveal as they scroll into view.
POLICY_CSS = """
.wrap > .note:first-child, .wrap > .head, .wrap > .nutshell, .wrap > .top {
  animation: rise .7s cubic-bezier(.2,.7,.2,1) both; }
.wrap > .head { animation-delay: .05s; }
.wrap > .nutshell { animation-delay: .15s; }
.wrap > .top { animation-delay: .25s; }
.head .minibox svg { animation: hexpop .9s .2s cubic-bezier(.2,.7,.2,1) both; }
.facts > div { animation: rise .5s cubic-bezier(.2,.7,.2,1) both; }
.facts > div:nth-child(1) { animation-delay: .3s; } .facts > div:nth-child(2) { animation-delay: .38s; }
.facts > div:nth-child(3) { animation-delay: .46s; } .facts > div:nth-child(4) { animation-delay: .54s; }
.meter i { transform-origin: left center; animation: meter 1.3s .45s cubic-bezier(.2,.7,.2,1) both; }
svg.hex:not(.mini) .proj-shape { transform-box: view-box; transform-origin: 210px 190px;
  animation: hexgrow 1.1s .45s cubic-bezier(.2,.7,.2,1) both; }
svg.hex:not(.mini) .seg { stroke-dasharray: 320; stroke-dashoffset: 320;
  animation: draw 1s 1s ease-out forwards; }
svg.hex:not(.mini) circle { transform-box: fill-box; transform-origin: center;
  animation: pop .45s 1.25s cubic-bezier(.3,1.6,.5,1) both; }
svg.hex:not(.mini) text.star { animation: rise .5s 1.5s ease-out both; }
svg.hex:not(.mini) .ring { animation: fadein .8s .3s ease-out both; }
svg.hex circle { transition: r .2s ease; }
svg.hex circle:hover { r: 8; }
.critique p { animation: rise .6s cubic-bezier(.2,.7,.2,1) both; }
.critique p:nth-of-type(1) { animation-delay: .55s; } .critique p:nth-of-type(2) { animation-delay: .65s; }
.critique p:nth-of-type(3) { animation-delay: .75s; } .critique p:nth-of-type(4) { animation-delay: .85s; }
.critique p:nth-of-type(5) { animation-delay: .95s; } .critique p:nth-of-type(n+6) { animation-delay: 1.05s; }
.mv .aspect, .mv .desc > .sect-h, .mv .starnote, .mv .wrap > .card, .mv .foot {
  opacity: 0; transform: translateY(22px);
  transition: opacity .7s cubic-bezier(.2,.7,.2,1), transform .7s cubic-bezier(.2,.7,.2,1); }
.mv .aspect.in, .mv .desc > .sect-h.in, .mv .starnote.in, .mv .wrap > .card.in, .mv .foot.in {
  opacity: 1; transform: none; }
.aspect > summary { transition: background .25s ease; border-radius: 10px; }
.aspect > summary:hover { background: color-mix(in srgb, var(--fg) 4%, transparent); }
.aspect[open] > :not(summary) { animation: rise .45s cubic-bezier(.2,.7,.2,1) both; }
.aspect .ind { transition: transform .25s ease; }
.aspect .ind:hover { transform: translateX(4px); }
.aspect.in .ind { animation: rise .55s cubic-bezier(.2,.7,.2,1) both; }
.aspect.in .ind:nth-of-type(2) { animation-delay: .08s; } .aspect.in .ind:nth-of-type(3) { animation-delay: .16s; }
.aspect.in .ind:nth-of-type(n+4) { animation-delay: .24s; }
.badge { transition: color .3s ease; }
.aspect > summary:hover .badge { color: var(--accent); }
@keyframes meter { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@keyframes hexgrow { from { opacity: 0; transform: scale(.15) rotate(-30deg); } to { opacity: 1; transform: none; } }
@keyframes hexpop { from { opacity: 0; transform: scale(.6) rotate(-20deg); } to { opacity: 1; transform: none; } }
@keyframes draw { to { stroke-dashoffset: 0; } }
@keyframes pop { from { opacity: 0; transform: scale(0); } to { opacity: 1; transform: scale(1); } }
@keyframes fadein { from { opacity: 0; } to { opacity: 1; } }
"""

POLICY_JS = r"""
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Count a number up from 0, keeping its decimals and anything after it.
  function countUp(el, ms, delay) {
    var node = el.firstChild;
    if (!node || node.nodeType !== 3) return;
    var m = node.nodeValue.match(/^(\s*)(\d+(?:\.\d+)?)/);
    if (!m) return;
    var end = parseFloat(m[2]), dp = (m[2].split('.')[1] || '').length, rest = node.nodeValue.slice(m[0].length);
    node.nodeValue = m[1] + (0).toFixed(dp) + rest;
    setTimeout(function () {
      var t0 = null;
      function step(t) {
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - k, 3);
        node.nodeValue = m[1] + (end * e).toFixed(dp) + rest;
        if (k < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    }, delay);
  }
  if (reduce) return;
  [].forEach.call(document.querySelectorAll('.score .num:not(.none), .miniscore:not(.none)'), function (el) {
    countUp(el, 1300, 450);
  });
  if (!('IntersectionObserver' in window)) return;
  var targets = document.querySelectorAll('.aspect, .desc > .sect-h, .starnote, .wrap > .card, .foot');
  if (!targets.length) return;
  document.documentElement.classList.add('mv');
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target;
      el.classList.add('in');
      io.unobserve(el);
      var badge = el.querySelector && el.querySelector(':scope > summary .badge');
      if (badge) countUp(badge, 900, 150);
    });
  }, {rootMargin: '0px 0px -8% 0px', threshold: 0.08});
  [].forEach.call(targets, function (el, i) {
    // Already on screen at load: reveal with a short stagger instead of waiting.
    var r = el.getBoundingClientRect();
    if (r.top < innerHeight) { el.style.transitionDelay = Math.min(i, 6) * 60 + 'ms'; }
    io.observe(el);
  });
})();
"""
