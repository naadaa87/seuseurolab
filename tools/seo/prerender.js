// 자바스크립트로 그리는 목록을 HTML 안에 미리 넣어 두기 (검색엔진이 스크립트 없이도 내용을 읽도록)
//   NODE_PATH=$(npm root -g) node tools/seo/prerender.js
// 페이지를 브라우저로 열어 목록이 그려진 뒤의 내용을 <!--pre--> … <!--/pre--> 사이에 넣습니다.
// 화면에서는 스크립트가 같은 내용을 다시 그리므로 보이는 모습은 달라지지 않습니다.
// 자료(library-data.js, mall-data.js 등)를 고친 뒤에 다시 실행하세요.
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');

const PAGES = {
  catalog: ['catList'],
  tools: ['toolList'],
  materials: ['matList'],
  stores: ['storeList'],
  guide: ['guideList', 'lawList'],
  checklist: ['procList', 'adminList', 'designList', 'inspectList', 'ckShop'],
  calc: ['formulaList', 'stdList'],
  resources: ['featList'],
  sigongso: ['featList'],
  mall: ['catRail', 'kitGrid', 'prodGrid'],
  cctv: ['ccKits', 'ccShop'],
};

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json' };
function serve() {
  return new Promise((ok) => {
    const srv = http.createServer((req, res) => {
      const u = decodeURIComponent(req.url.split('?')[0]);
      if (u.startsWith('/api/')) { res.writeHead(200, { 'Content-Type': 'application/json' }); return res.end('{}'); }
      let f = path.join(ROOT, u === '/' ? 'index.html' : u);
      if (!path.extname(f)) f += '.html';
      if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => ok(srv));
  });
}

// 이미 넣어 둔 내용(<!--pre-->…<!--/pre-->)을 비운 원본으로 되돌린 뒤 브라우저에 보여 줍니다.
const clean = (s) => s.replace(/<!--pre-->[\s\S]*?<!--\/pre-->/g, '');

(async () => {
  const srv = await serve();
  const base = 'http://127.0.0.1:' + srv.address().port;
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => r.abort());
  await ctx.route(/127\.0\.0\.1:\d+\/[^?]*\.html?$|127\.0\.0\.1:\d+\/[a-z0-9-]*(\?.*)?$/, async (r) => {
    // 페이지 HTML은 미리 넣은 내용을 뺀 원본으로 응답
    const u = new URL(r.request().url());
    let f = path.join(ROOT, u.pathname === '/' ? 'index.html' : u.pathname);
    if (!path.extname(f)) f += '.html';
    if (!fs.existsSync(f)) return r.continue();
    r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: clean(fs.readFileSync(f, 'utf8')) });
  });
  for (const [p, ids] of Object.entries(PAGES)) {
    const page = await ctx.newPage();
    const errs = [];
    page.on('pageerror', (e) => errs.push(e.message));
    await page.goto(base + '/' + p, { waitUntil: 'load' });
    await page.waitForTimeout(400);
    const got = await page.evaluate((ids) => ids.map((id) => { const el = document.getElementById(id); return el ? el.innerHTML : null; }), ids);
    await page.close();
    if (errs.length) console.warn(p, '스크립트 오류:', errs.join(' / '));
    const file = path.join(ROOT, p + '.html');
    let s = fs.readFileSync(file, 'utf8');
    ids.forEach((id, i) => {
      const h = got[i];
      if (!h || !h.trim()) { console.warn(p, id, '내용 없음 — 건너뜀'); return; }
      const inner = '<!--pre-->' + h.replace(/\s+loading="lazy"/g, ' loading="lazy"') + '<!--/pre-->';
      const re = new RegExp('(<([a-z]+)\\b[^>]*\\bid="' + id + '"[^>]*>)(?:<!--pre-->[\\s\\S]*?<!--\\/pre-->)?(</\\2>)');
      if (!re.test(s)) { console.warn(p, id, '자리를 찾지 못함'); return; }
      s = s.replace(re, (m, open, tag, close) => open + inner + close);
    });
    fs.writeFileSync(file, s);
    console.log(p.padEnd(10), ids.map((id, i) => id + ' ' + (got[i] ? got[i].length : 0)).join(', '), '→', Math.round(s.length / 1024) + 'KB');
  }
  await b.close();
  srv.close();
})();
