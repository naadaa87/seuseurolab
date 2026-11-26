/**
 * POST /api/indexnow — 바뀐 페이지를 검색엔진에 바로 알립니다 (관리자: 헤더 X-Admin-Key)
 *  본문 { "urls": ["https://seuseurolab.com/notes", ...] } 를 보내면 그 주소만, 비우면 sitemap.xml 의 모든 주소를 보냅니다.
 *  받는 곳: 네이버 서치어드바이저 IndexNow, api.indexnow.org (Bing 등 IndexNow 참여 검색엔진에 공유)
 *  키 파일: 사이트 맨 위의 bafb4c7d43a61a4f9db94408cf42b241.txt (키를 바꾸면 파일 이름과 내용도 같이 바꿉니다)
 */
const KEY = 'bafb4c7d43a61a4f9db94408cf42b241';
const HOST = 'seuseurolab.com';
const ENDPOINTS = [
  ['naver', 'https://searchadvisor.naver.com/indexnow'],
  ['indexnow', 'https://api.indexnow.org/indexnow'],
];
const json = (b, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });

export async function onRequestPost({ request, env }) {
  if (!env.ADMIN_KEY || (request.headers.get('X-Admin-Key') || '') !== env.ADMIN_KEY) return json({ ok: false, error: 'forbidden' }, 403);
  const origin = 'https://' + HOST;
  let urls = [];
  try { const b = await request.json(); if (Array.isArray(b.urls)) urls = b.urls; } catch (e) { /* 본문 없음 → 사이트맵 */ }
  if (!urls.length) {
    const r = await fetch(origin + '/sitemap.xml', { cf: { cacheTtl: 0 } });
    if (!r.ok) return json({ ok: false, error: 'sitemap ' + r.status }, 502);
    urls = [...(await r.text()).matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());
  }
  urls = [...new Set(urls.map((u) => String(u).trim()).filter((u) => u.startsWith(origin + '/') || u === origin))].slice(0, 10000);
  if (!urls.length) return json({ ok: false, error: 'no-urls' }, 400);
  const body = JSON.stringify({ host: HOST, key: KEY, keyLocation: origin + '/' + KEY + '.txt', urlList: urls });
  const results = await Promise.all(ENDPOINTS.map(async ([name, url]) => {
    try {
      const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json; charset=utf-8' }, body });
      const t = (await r.text()).slice(0, 300);
      return { name, status: r.status, ok: r.status === 200 || r.status === 202, body: t };
    } catch (e) {
      return { name, status: 0, ok: false, body: String(e).slice(0, 200) };
    }
  }));
  return json({ ok: results.some((x) => x.ok), count: urls.length, results });
}
