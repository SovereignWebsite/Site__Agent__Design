// Mock-up only: the drawer piece (becomes crm-drawer, .js/.html/.css) plus the page's density and Push/Over choosers.
(function () {
  var b = document.body, root = document.documentElement, drawer = document.getElementById('drawer');
  var tabs = { ask: document.getElementById('t-ask'), fb: document.getElementById('t-fb') };
  var bars = { ask: document.getElementById('b-ask'), fb: document.getElementById('b-fb') };
  var heads = { ask: document.getElementById('h-ask'), fb: document.getElementById('h-fb') };
  var open = null, opener = null;
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function press(sel, attr, val) { document.querySelectorAll(sel).forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset[attr] === val)); }); }
  function setDens(d) { b.classList.toggle('compact', d === 'compact'); press('[data-dens]', 'dens', d); store('crm.admin.density', d); }
  function setMode(m) { b.classList.toggle('push', m === 'push'); b.classList.toggle('over', m === 'over'); press('[data-mode]', 'mode', m); }
  document.querySelectorAll('[data-dens]').forEach(function (x) { x.addEventListener('click', function () { setDens(x.dataset.dens); }); });
  document.querySelectorAll('[data-mode]').forEach(function (x) { x.addEventListener('click', function () { setMode(x.dataset.mode); }); });
  setDens(store('crm.admin.density') || 'compact');
  function show(which, from) {
    if (open === which && from !== 'head') return close();
    if (from !== 'head') opener = (from && from.nodeType) ? from : tabs[which];
    drawer.setAttribute('aria-label', which === 'ask' ? 'Ask' : 'Feedback');
    open = which; drawer.hidden = false; b.classList.add('drawer-open');
    document.getElementById('d-status').textContent = which === 'ask' ? 'on this device, nothing sent' : 'sealed to the keeper';
    document.getElementById('d-new').hidden = which !== 'ask';
    drawer.querySelectorAll('.panel').forEach(function (p) { p.hidden = p.dataset.p !== which; });
    Object.keys(tabs).forEach(function (k) { tabs[k].setAttribute('aria-expanded', String(k === which)); bars[k].setAttribute('aria-expanded', String(k === which)); heads[k].setAttribute('aria-selected', String(k === which)); heads[k].tabIndex = k === which ? 0 : -1; });
    if (from !== 'head') { var f = drawer.querySelector(which === 'ask' ? '#ask-q' : '#fb-t'); if (f) f.focus(); }
  }
  function close() {
    drawer.hidden = true; b.classList.remove('drawer-open'); open = null;
    Object.keys(tabs).forEach(function (k) { tabs[k].setAttribute('aria-expanded', 'false'); bars[k].setAttribute('aria-expanded', 'false'); });
    if (opener) opener.focus();
  }
  tabs.ask.addEventListener('click', function () { show('ask'); });
  tabs.fb.addEventListener('click', function () { show('fb'); });
  bars.ask.addEventListener('click', function () { show('ask', bars.ask); });
  bars.fb.addEventListener('click', function () { show('fb', bars.fb); });
  heads.ask.addEventListener('click', function () { show('ask', 'head'); });
  heads.fb.addEventListener('click', function () { show('fb', 'head'); });
  document.getElementById('d-switch').addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { var n = open === 'ask' ? 'fb' : 'ask'; show(n, 'head'); heads[n].focus(); } });
  document.getElementById('d-close').addEventListener('click', close);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && open) close(); });
  var fbt = document.getElementById('fb-t'), dot = document.getElementById('fb-dot');
  fbt.addEventListener('input', function () { dot.hidden = !fbt.value; });
  document.getElementById('fb-clear').addEventListener('click', function () { fbt.value = ''; dot.hidden = true; fbt.focus(); });
  var h = document.getElementById('handle');
  function max() { return Math.max(320, Math.min(Math.round(innerWidth * 0.6), innerWidth >= 1100 ? innerWidth - 680 : innerWidth)); }
  function setW(w) { w = Math.max(320, Math.min(max(), Math.round(w))); root.style.setProperty('--w', w + 'px'); h.setAttribute('aria-valuenow', String(w)); h.setAttribute('aria-valuemax', String(max())); store('crm.drawer.width', String(w)); }
  var saved = parseInt(store('crm.drawer.width'), 10); if (saved && innerWidth > 640) setW(saved);
  h.addEventListener('pointerdown', function (e) { h.setPointerCapture(e.pointerId); function mv(ev) { setW(innerWidth - ev.clientX); } function up() { h.removeEventListener('pointermove', mv); h.removeEventListener('pointerup', up); } h.addEventListener('pointermove', mv); h.addEventListener('pointerup', up); });
  h.addEventListener('keydown', function (e) { var w = drawer.getBoundingClientRect().width; var k = { ArrowLeft: w + 20, ArrowRight: w - 20, Home: 320, End: max() }[e.key]; if (k) { e.preventDefault(); setW(k); } });
  document.querySelectorAll('[aria-pressed]:not([data-dens]):not([data-mode])').forEach(function (x) { x.addEventListener('click', function () { x.setAttribute('aria-pressed', String(x.getAttribute('aria-pressed') !== 'true')); }); });
})();
