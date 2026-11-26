// 노트별 공유 이미지(1200×630) 만들기 — node tools/seo/og.js <cards.json>
// cards.json: [{"file":"note-paint","title":"...","cat":"..."}]  (build.py --og 가 만듭니다)
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');
const cards = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const LOGO = '<svg viewBox="0 0 132 108" width="58" height="48" fill="none" stroke="#0D1B2A" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><g stroke-width="1.5" stroke-dasharray="4 4" opacity=".5"><line x1="18" y1="6" x2="18" y2="104"/><line x1="114" y1="6" x2="114" y2="104"/><line x1="2" y1="96" x2="130" y2="96"/></g><path d="M18 96V52L50 30h64v66"/><path d="M18 74h46M64 74v22M42 74v22"/><rect x="64" y="44" width="30" height="24"/><rect x="94" y="76" width="16" height="20" fill="#FF6A00" stroke="none"/></svg>';
const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const page = c => `<!doctype html><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#0D1B2A;position:relative;overflow:hidden}
.top{position:absolute;left:84px;top:64px;display:flex;align-items:center;gap:16px;font-size:26px;font-weight:700;letter-spacing:-.01em}
.top span{color:#6B7480;font-weight:500;margin-left:6px}
h1{position:absolute;left:84px;right:120px;top:178px;font-size:${c.title.length > 22 ? 62 : 70}px;line-height:1.28;font-weight:800;letter-spacing:-.035em;word-break:keep-all}
.cat{position:absolute;left:84px;bottom:74px;font-size:26px;font-weight:700;color:#FF6A00}
.dim{position:absolute;left:0;right:0;bottom:44px;border-top:2px dashed #C9D0D8}
.door{position:absolute;right:84px;bottom:44px;width:64px;height:96px;background:#FF6A00}
.url{position:absolute;right:170px;bottom:74px;font-size:22px;color:#6B7480;font-family:Montserrat,'Noto Sans CJK KR',sans-serif;font-weight:500}
</style><body><div class="top">${LOGO}스스로연구소<span>${esc(c.kicker || '셀프시공 노트')}</span></div><h1>${esc(c.title)}</h1><div class="cat">${esc(c.cat)}</div><div class="url">seuseurolab.com</div><div class="dim"></div><div class="door"></div></body>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const c of cards) {
    await p.setContent(page(c), { waitUntil: 'load' });
    const out = path.join(ROOT, 'assets/img/og', c.file + '.png');
    await p.screenshot({ path: out });
    console.log(c.file, fs.statSync(out).size);
  }
  await b.close();
})();
