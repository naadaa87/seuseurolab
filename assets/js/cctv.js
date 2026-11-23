/* CCTV 설치 가이드 — 방식 고르기, 저장 용량 계산기, 설치 순서 탭, 키트·상품 목록 */
(function () {
  'use strict';
  var S = window.SSR || {};
  var M = S.mall || { products: [], kits: [] };
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var byId = {}; M.products.forEach(function (p) { byId[p.id] = p; });
  var kitBy = {}; M.kits.forEach(function (k) { kitBy[k.slug] = k; });
  function pick(p) { return S.pick ? S.pick(p.q) : null; }

  /* ---------- 방식 고르기 ---------- */
  var METHOD = {
    wifi: { name: '와이파이 카메라', kit: 'cctv-wifi', tab: 'wifi', sum: '배선 공사 없이 카메라를 콘센트 가까이에 두고 와이파이로 연결합니다. 영상은 카메라 안 SD 카드에 저장됩니다.' },
    poe: { name: 'PoE 유선(NVR)', kit: 'cctv-poe', tab: 'poe', sum: '랜선 한 가닥으로 카메라에 전원과 영상을 보내고, 녹화기 한 대에 모아 저장합니다.' },
    replace: { name: '기존 CCTV 교체(AHD)', kit: 'cctv-replace', tab: 'replace', sum: '벽 속 동축선은 그대로 두고 녹화기와 카메라만 새것으로 바꿉니다.' }
  };
  function decide(a) {
    var m, why = [], also = [];
    if (a.n === 'l') {
      m = 'poe';
      why.push('9대가 넘으면 와이파이로는 버거워 녹화기 한 대에 유선으로 모으는 편이 관리가 쉽습니다.');
      also.push('16채널 녹화기와 배선 설계가 필요한 규모라, 직접 하기 전에 업체 견적과 한 번 비교해 보세요.');
    } else if (a.old === 'yes') {
      m = 'replace';
      why.push('이미 깔린 동축선을 다시 쓰면 배선 공사가 없어 가장 빠르고 비용도 적게 듭니다.');
      also.push('선이 끊겼거나 카메라 자리를 많이 옮겨야 한다면 PoE 유선으로 새로 까는 편이 나을 수 있습니다.');
    } else if (a.wire === 'ok' && (a.n === 'm' || a.wifi === 'weak')) {
      m = 'poe';
      why.push(a.n === 'm' ? '카메라가 4대를 넘으면 유선이 끊김 없이 안정적입니다.' : '와이파이가 약한 자리는 유선이 확실합니다.');
      why.push('콘센트는 녹화기 한 곳이면 됩니다.');
    } else if (a.wifi === 'good') {
      m = 'wifi';
      why.push('선 공사가 없어 임대 매장에서도 원상복구 부담이 적습니다.');
      why.push('설치와 설정이 휴대폰 앱 하나로 끝납니다.');
      if (a.n === 'm') also.push('카메라가 5대를 넘으면 공유기에 따라 끊길 수 있습니다. 메시 와이파이를 함께 두거나, 선을 깔 수 있다면 PoE 유선을 고려하세요.');
    } else {
      m = 'wifi';
      why.push('선 작업을 피하려면 와이파이 방식이 맞습니다.');
      also.push('먼저 메시 와이파이로 카메라 자리의 신호를 보강하세요. 그래도 약하면 그 자리만 랜선으로 잇는 방법을 검토합니다.');
    }
    if (a.power === 'no') {
      if (m === 'poe') why.push('카메라 자리에 콘센트가 없어도 됩니다. 전원이 랜선으로 갑니다.');
      else if (m === 'wifi') also.push('콘센트가 없는 자리는 배터리형 카메라로 채웁니다. 움직임이 있을 때만 녹화하는 방식입니다.');
      else also.push('기존 카메라 전원이 어디서 오는지(개별 어댑터인지 분배 전원장치인지) 먼저 확인하세요.');
    }
    return { m: m, why: why, also: also };
  }
  function kitThumbs(k, n) {
    var out = [];
    for (var i = 0; i < k.items.length && out.length < n; i++) { var p = byId[k.items[i]], x = p && pick(p); if (x && x.img) out.push('<img src="' + esc(x.img) + '" alt="" width="230" height="230" loading="lazy" decoding="async" referrerpolicy="no-referrer">'); }
    while (out.length < n) out.push('<span class="ph"></span>');
    return out;
  }
  var form = $('#pickForm'), result = $('#pickResult');
  function renderPick() {
    if (!form || !result) return;
    var a = {}; ['n', 'old', 'wire', 'wifi', 'power'].forEach(function (k) { var el = form.querySelector('input[name="' + k + '"]:checked'); a[k] = el ? el.value : ''; });
    var d = decide(a), M0 = METHOD[d.m], k = kitBy[M0.kit];
    result.innerHTML =
      '<div class="cc-res-head"><span class="cc-res-lb">추천 방식</span><h3>' + esc(M0.name) + '</h3><p>' + esc(M0.sum) + '</p></div>' +
      '<ul class="cc-res-why">' + d.why.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>' +
      (d.also.length ? '<div class="cc-res-also">' + d.also.map(function (t) { return '<p>' + esc(t) + '</p>'; }).join('') + '</div>' : '') +
      (k ? '<a class="cc-res-kit" href="kit-' + k.slug + '"><span class="cc-res-media" aria-hidden="true">' + kitThumbs(k, 3).map(function (h) { return '<span>' + h + '</span>'; }).join('') + '</span><span class="cc-res-kt"><strong>' + esc(k.name) + '</strong><span>' + k.items.length + '개 구성 · ' + esc(k.short) + '</span></span></a>' : '') +
      '<p class="cc-res-act"><a class="btn btn-navy btn-sm" href="kit-' + M0.kit + '">키트 구성 보기</a> <a class="btn btn-outline btn-sm" href="#steps" data-open-tab="' + M0.tab + '">설치 순서 보기</a>' +
      (a.n === 'l' ? ' <a class="btn btn-outline btn-sm" href="sigongso">업체 연결 상담</a>' : '') + '</p>';
  }
  if (form) { form.addEventListener('change', renderPick); renderPick(); }

  /* ---------- 설치 순서 탭 ---------- */
  var tabs = $$('.cc-tabs [role="tab"]');
  function openTab(id, focus) {
    tabs.forEach(function (t) {
      var on = t.id === 'tab-' + id;
      t.setAttribute('aria-selected', on ? 'true' : 'false'); t.tabIndex = on ? 0 : -1;
      var panel = document.getElementById(t.getAttribute('aria-controls')); if (panel) panel.hidden = !on;
      if (on && focus) t.focus();
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { openTab(t.id.slice(4)); });
    t.addEventListener('keydown', function (e) {
      var j = e.key === 'ArrowRight' ? i + 1 : e.key === 'ArrowLeft' ? i - 1 : e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length - 1 : null;
      if (j == null) return; e.preventDefault(); j = (j + tabs.length) % tabs.length; openTab(tabs[j].id.slice(4), true);
    });
  });
  document.addEventListener('click', function (e) { var a = e.target.closest ? e.target.closest('[data-open-tab]') : null; if (a) openTab(a.getAttribute('data-open-tab')); });

  /* ---------- 저장 용량 계산기 ---------- */
  var HDD = [1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18, 20];
  function gb(n) { return n >= 100 ? Math.round(n).toLocaleString('ko-KR') + 'GB' : (Math.round(n * 10) / 10).toLocaleString('ko-KR') + 'GB'; }
  function days(n) { return n >= 1 ? '약 ' + Math.floor(n).toLocaleString('ko-KR') + '일' : '하루가 안 됩니다'; }
  function calc() {
    var n = Math.max(1, Math.min(64, parseInt($('#cN').value, 10) || 1));
    var custom = parseFloat($('#cBit').value);
    var mbps = custom > 0 ? custom : parseFloat($('#cRes').value) * parseFloat($('#cCodec').value);
    var ratio = parseFloat($('#cMode').value), keep = parseInt($('#cDays').value, 10);
    var perDay = mbps * 86400 / 8 / 1000 * ratio;          // GB, 카메라 1대 하루
    var total = perDay * n * keep * 1.1;                      // GB, 여유 10%
    var tb = total / 1000, rec = null;
    for (var i = 0; i < HDD.length; i++) if (HDD[i] >= tb) { rec = HDD[i]; break; }
    $('#oHdd').textContent = rec ? rec + 'TB' : Math.ceil(tb) + 'TB 이상';
    $('#oTotal').textContent = '계산값 ' + (tb >= 1 ? (Math.round(tb * 10) / 10) + 'TB' : gb(total)) + ' · 카메라 ' + n + '대 × ' + keep + '일' + (rec ? '' : ' · 하드 2개 이상이 들어가는 녹화기인지 확인하세요');
    $('#oDay').textContent = gb(perDay);
    $('#oSd128').textContent = days(128 * 0.95 / perDay);
    $('#oSd256').textContent = days(256 * 0.95 / perDay);
  }
  var cf = $('#calcForm');
  if (cf) { cf.addEventListener('input', calc); cf.addEventListener('change', calc); cf.addEventListener('submit', function (e) { e.preventDefault(); }); calc(); }

  /* ---------- 안내판 문구 복사 ---------- */
  var sc = $('#signCopy');
  if (sc) sc.addEventListener('click', function () {
    var t = $('#signText').textContent, done = function () { sc.textContent = '복사했습니다'; setTimeout(function () { sc.textContent = '문구 복사'; }, 2000); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, function () { fallback(t); done(); });
    else { fallback(t); done(); }
  });
  function fallback(t) { var a = document.createElement('textarea'); a.value = t; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select(); try { document.execCommand('copy'); } catch (e) {} document.body.removeChild(a); }

  /* ---------- 키트 ---------- */
  var kitsEl = $('#ccKits');
  if (kitsEl) {
    kitsEl.innerHTML = ['cctv-wifi', 'cctv-poe', 'cctv-replace'].map(function (s) {
      var k = kitBy[s]; if (!k) return '';
      var names = k.items.map(function (id) { return byId[id] ? byId[id].name.replace(/\(.*?\)/g, '').trim() : ''; }).filter(Boolean);
      var badge = k.grade === '◎' ? '<span class="badge badge-direct">셀프 가능</span>' : '<span class="badge badge-cond">조건부 셀프</span>';
      return '<article class="kc"><a class="kc-media" href="kit-' + k.slug + '" tabindex="-1" aria-hidden="true">' + kitThumbs(k, 4).map(function (h) { return '<span class="kc-cell">' + h + '</span>'; }).join('') + '<span class="kc-count">' + k.items.length + '개 구성</span></a>' +
        '<div class="kc-body"><div class="kc-top">' + badge + '<span class="kc-grp">CCTV</span></div><h3><a href="kit-' + k.slug + '">' + esc(k.name) + '</a></h3><p class="kc-short">' + esc(k.short) + '</p>' +
        '<p class="kc-items"><span class="sr-only">구성: </span>' + esc(names.slice(0, 4).join(', ')) + (names.length > 4 ? ' 외 ' + (names.length - 4) + '개' : '') + '</p>' +
        '<div class="kc-act"><a class="btn btn-navy btn-sm" href="kit-' + k.slug + '">키트 구성 보기</a></div></div></article>';
    }).join('');
  }

  /* ---------- 상품 (CCTV 카테고리) ---------- */
  var shop = $('#ccShop');
  if (shop && S.buyLinks) {
    var GROUP = [['CCTV · 카메라', '카메라'], ['CCTV · 녹화기', '녹화기·모니터'], ['CCTV · 저장', '저장 장치'], ['CCTV · 네트워크·배선', '네트워크·배선'], ['CCTV · 전원', '전원'], ['CCTV · 설치 부자재', '설치 부자재'], ['CCTV · 안내', '안내판']];
    var list = M.products.filter(function (p) { return p.cat === 'cctv'; });
    function card(p) {
      var x = pick(p);
      var more = '<dl>' + (p.spec ? '<dt>규격</dt><dd>' + esc(p.spec) + '</dd>' : '') + '<dt>쓰는 곳</dt><dd>' + esc(p.use) + '</dd>' + (p.brand ? '<dt>추천</dt><dd>' + esc(p.brand) + '</dd>' : '') + (p.tip ? '<dt>고르는 법</dt><dd>' + esc(p.tip) + '</dd>' : '') + '</dl>';
      return '<article class="prod sc" data-pid="' + p.id + '">' +
        (S.pickImg(p.q, 'prod-img') || '<div class="pick-img prod-img is-empty" aria-hidden="true"></div>') +
        '<div class="sc-body"><div class="sc-cat">' + esc(p.sub.replace('CCTV · ', '')) + '</div><h4 class="sc-nm">' + esc(p.name) + '</h4>' +
        '<div class="sc-price"><span>참고가</span> ' + esc(p.price) + '</div>' +
        (x ? '<p class="sc-pick"><span class="sc-pick-lb">대표 상품</span>' + esc(x.n) + (x.rc ? ' <span class="sc-rc">후기 ' + Number(x.rc).toLocaleString('ko-KR') + '</span>' : '') + '</p>' : '') +
        S.buyLinks(p.q) + S.addBtn(p.q, p.name, 'CCTV') +
        '<details class="sc-more"><summary>쓰는 곳·고르는 법</summary>' + more + '</details></div></article>';
    }
    shop.innerHTML = GROUP.map(function (g) {
      var items = list.filter(function (p) { return p.sub === g[0]; });
      if (!items.length) return '';
      return '<div class="cc-shop-grp"><h3>' + esc(g[1]) + ' <span>' + items.length + '</span></h3><div class="prod-grid shop-grid">' + items.map(card).join('') + '</div></div>';
    }).join('');
  }
})();
