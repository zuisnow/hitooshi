// build.py が作るファイル。手で直さない
const F = __FILES__;
const C = 'hitooshi-files', root = new URL('./', location).href, key = p => root + p + '?h=' + F[p];
// 届いた中身が一覧と同じか確かめてから入れる（公開直後に古いファイルが混ざるのを防ぐ）
async function get(p) {
  const r = await fetch(key(p), { cache: 'no-store' }); if (!r.ok) throw Error(p); const b = await r.arrayBuffer(), d = [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 16);
  if (d !== F[p]) throw Error('まだ古い: ' + p); return new Response(b, { headers: { 'Content-Type': r.headers.get('Content-Type') || 'application/octet-stream' } });
}
addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(C), had = new Set((await c.keys()).map(q => q.url.slice(root.length).split('?')[0]));
  // 曲は遊んだものだけ持つ。持っている曲が変わっていたら、それも新しくする
  const want = Object.keys(F).filter(p => !p.startsWith('audio/') || had.has(p)); for (const p of want) if (!await c.match(key(p))) await c.put(key(p), await get(p));
})()));
addEventListener('activate', e => e.waitUntil((async () => { const c = await caches.open(C), ok = new Set(Object.keys(F).map(key)); for (const q of await c.keys()) if (!ok.has(q.url)) await c.delete(q); await clients.claim(); })()));
addEventListener('message', e => { if (e.data === 'swap') skipWaiting(); });
addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || !u.href.startsWith(root)) return; const p = decodeURIComponent(u.href.slice(root.length).split(/[?#]/)[0]) || 'index.html'; if (!Object.hasOwn(F, p)) return;
  e.respondWith((async () => { const c = await caches.open(C), h = await c.match(key(p)); if (h) return h; try { const r = await get(p); await c.put(key(p), r.clone()).catch(() => {}); return r; } catch (x) { return fetch(e.request); } })());
});
