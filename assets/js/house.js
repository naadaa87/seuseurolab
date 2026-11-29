/* 스스로하우스 · 첫 화면 필터·공간 지도·내 집 조건 / 가이드 단계 체크·구매 버튼·계산기·인쇄 */
(function () {
  'use strict';
  var S = window.SSR = window.SSR || {};
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function store(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || 'null'); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function track(a, b) { if (S.track) try { S.track(a, b); } catch (e) {} }

  /* ───────── 준비물: 쿠팡 대표 상품 사진·구매 버튼·구매 목록 담기 */
  $$('.hm-item[data-q]').forEach(function (li) {
    var q = li.getAttribute('data-q'), name = li.getAttribute('data-name'), note = li.getAttribute('data-note');
    var pic = $('.hm-pic', li), buy = $('.hm-buy', li);
    if (S.pickImg && pic) { var im = S.pickImg(q); if (im) pic.innerHTML = im; }
    if (S.buyLinks && buy) buy.innerHTML = S.buyLinks(q) + (S.addBtn ? S.addBtn(q, name, note) : '');
  });
  if (S.affUpgrade) S.affUpgrade();

  /* ───────── 인쇄 */
  $$('[data-print]').forEach(function (b) { b.addEventListener('click', function () { track('house_print', location.pathname); window.print(); }); });

  /* ───────── 가이드: 단계 체크 */
  var main = $('main[data-guide]');
  if (main) {
    var key = 'ssr_house_' + main.getAttribute('data-guide');
    var boxes = $$('.hz-step input[data-step]');
    var saved = store(key) || [];
    function paint() {
      var n = 0;
      boxes.forEach(function (b) { var on = b.checked; b.closest('.hz-step').classList.toggle('is-done', on); if (on) n++; });
      var bar = $('[data-progress]'), t = $('[data-progress-text]');
      if (bar) bar.style.width = (boxes.length ? n / boxes.length * 100 : 0) + '%';
      if (t) t.textContent = n + ' / ' + boxes.length + (n === boxes.length && n ? ' 완료' : '');
    }
    boxes.forEach(function (b) {
      b.checked = saved.indexOf(+b.getAttribute('data-step')) > -1;
      b.addEventListener('change', function () {
        var l = boxes.filter(function (x) { return x.checked; }).map(function (x) { return +x.getAttribute('data-step'); });
        store(key, l); paint();
        if (b.checked) {
          if (l.length === boxes.length) track('house_done', main.getAttribute('data-guide'));
          var next = b.closest('.hz-step').nextElementSibling;
          if (next && !$('input', next).checked && next.getBoundingClientRect().top > window.innerHeight * .6) next.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      });
    });
    var rs = $('[data-reset]');
    if (rs) rs.addEventListener('click', function () { boxes.forEach(function (b) { b.checked = false; }); store(key, []); paint(); });
    paint();
    /* 이동 경로의 공간 링크 → 첫 화면에서 그 공간 필터 */
    $$('[data-goto-space]').forEach(function (a) { a.addEventListener('click', function () { store('ssr_house_space', a.getAttribute('data-goto-space')); }); });
  }

  /* ───────── 페인트 계산기 */
  var pc = $('[data-pc-out]');
  if (pc) {
    var f = function (k) { var v = parseFloat(($('[data-pc="' + k + '"]') || {}).value); return isNaN(v) ? 0 : v; };
    var calc = function () {
      var area = Math.max(0, 2 * (f('w') + f('d')) * f('h') - f('o'));
      var L = f('c') > 0 ? area * Math.max(1, f('n')) / f('c') : 0;
      pc.innerHTML = '벽 면적 약 <em>' + area.toFixed(1) + '㎡</em> · ' + Math.max(1, f('n')) + '회 칠 필요량 약 <em>' + L.toFixed(1) + 'L</em>' +
        (L > 0 ? ' <small style="font-weight:500;color:#6B7480">(4L 통 ' + Math.ceil(L / 4) + '개 또는 1L 통 ' + Math.ceil(L) + '개)</small>' : '');
    };
    $$('[data-pc]').forEach(function (i) { i.addEventListener('input', calc); });
    calc();
  }

  /* ───────── 첫 화면 */
  var grid = $('[data-hz-cards]');
  if (!grid) return;
  var cards = $$('.hz-card', grid), tabs = $$('.hz-tab'), zones = $$('.hm-zone');
  var st = { space: 'all', level: 0, rent: false, q: '' };
  var qIn = $('[data-hz-q]'), lvIn = $('[data-hz-level]'), rentIn = $('[data-hz-rent]'), empty = $('[data-hz-empty]');

  function apply() {
    var n = 0, q = st.q.trim().toLowerCase();
    cards.forEach(function (c) {
      var ok = (st.space === 'all' || c.getAttribute('data-space').split(' ').indexOf(st.space) > -1) &&
        (!st.level || +c.getAttribute('data-level') <= st.level) &&
        (!st.rent || c.getAttribute('data-rent') === 'ok') &&
        (!q || c.getAttribute('data-text').toLowerCase().indexOf(q) > -1);
      c.hidden = !ok; if (ok) n++;
    });
    tabs.forEach(function (t) { var on = t.getAttribute('data-space') === st.space; t.classList.toggle('is-on', on); t.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    zones.forEach(function (z) { z.classList.toggle('is-on', z.getAttribute('data-space') === st.space); });
    if (empty) empty.hidden = n > 0;
  }
  function setSpace(s, scroll) {
    st.space = s; apply();
    if (scroll) { var l = $('#list'); if (l) l.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  }
  tabs.forEach(function (t) { t.addEventListener('click', function () { setSpace(t.getAttribute('data-space')); }); });
  zones.forEach(function (z) {
    z.addEventListener('click', function (e) { e.preventDefault(); var s = z.getAttribute('data-space'); setSpace(st.space === s ? 'all' : s, true); track('house_map', s); });
  });
  if (qIn) qIn.addEventListener('input', function () { st.q = qIn.value; apply(); });
  if (lvIn) lvIn.addEventListener('change', function () { st.level = +lvIn.value; apply(); });
  if (rentIn) rentIn.addEventListener('change', function () { st.rent = rentIn.checked; apply(); });

  var pre = store('ssr_house_space');
  if (pre) { store('ssr_house_space', null); setSpace(pre, location.hash === '#list'); } else apply();

  /* 내 집 조건 */
  var cond = store('ssr_house_cond') || {};
  function paintCond() {
    $$('.hz-seg').forEach(function (g) {
      var k = g.getAttribute('data-cond');
      $$('button', g).forEach(function (b) { var on = cond[k] === b.getAttribute('data-v'); b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    });
    $$('.hz-cond-notes [data-note]').forEach(function (p) {
      var ks = p.getAttribute('data-note').split(' ');
      p.classList.toggle('is-on', ks.indexOf(cond.type) > -1 || ks.indexOf(cond.own) > -1);
    });
    if (rentIn && cond.own === 'rent' && !rentIn.dataset.touched) { /* 세입자는 기본으로 모든 가이드를 보되 표시만 강조 */ }
  }
  $$('.hz-seg button').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.parentNode.getAttribute('data-cond'), v = b.getAttribute('data-v');
      cond[k] = cond[k] === v ? '' : v; store('ssr_house_cond', cond); paintCond(); track('house_cond', k + ':' + v);
    });
  });
  paintCond();

  /* 증상 더 보기 */
  var sm = $('[data-sym-more]'), sg = $('[data-sym]');
  if (sm && sg) sm.addEventListener('click', function () { sg.classList.add('is-all'); sm.parentNode.hidden = true; });

  /* 문자 복사 */
  var cp = $('[data-copy-msg]'), msg = $('[data-msg]');
  if (cp && msg) cp.addEventListener('click', function () {
    var t = msg.textContent;
    var done = function () { cp.textContent = '복사했습니다'; setTimeout(function () { cp.textContent = '문장 복사'; }, 1800); };
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(done, function () {}); else { var r = document.createRange(); r.selectNodeContents(msg); var s = getSelection(); s.removeAllRanges(); s.addRange(r); document.execCommand('copy'); done(); }
  });
})();
