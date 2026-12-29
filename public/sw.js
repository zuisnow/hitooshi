// build.py が作るファイル。手で直さない
const F = {
"audio/ashika.mp3": "83b908eaa91126cb",
"audio/bijutsu.mp3": "1fd3df5a4ec70b5c",
"audio/clock.mp3": "2c9a850ad555e8c4",
"audio/dango.mp3": "3e9ed6479ccabeab",
"audio/hiyoko.mp3": "e91e7813baa1b079",
"audio/hyaku.mp3": "fa1edc7682f91d85",
"audio/jizo.mp3": "7d0e6d2086f89aa9",
"audio/kaba.mp3": "50f56a369649b605",
"audio/kai.mp3": "b635ae373fdebf37",
"audio/kappa.mp3": "97a14fa2cff2f257",
"audio/kingyo.mp3": "70d1d6ac5654fed3",
"audio/maki.mp3": "79b5476d6b495c9b",
"audio/mix.mp3": "50aca1a60911a639",
"audio/mix2.mp3": "7c31e07d1ec5805b",
"audio/mix3.mp3": "f2c8bef391922126",
"audio/mix4.mp3": "78ad7020fcf5e39d",
"audio/mix5.mp3": "06d89f9970e847e1",
"audio/mochi.mp3": "db483d1fbfcb0acc",
"audio/p_ashika.mp3": "e67a0395bb3d5ccc",
"audio/p_bijutsu.mp3": "f9051e554bb47452",
"audio/p_clock.mp3": "076aa2436c91f51c",
"audio/p_dango.mp3": "86b61879419c58f7",
"audio/p_hiyoko.mp3": "92ed37cdd12e5232",
"audio/p_hyaku.mp3": "53082cbd0e8210a8",
"audio/p_jizo.mp3": "a13763b204611aa3",
"audio/p_kaba.mp3": "d5c133a419a15b19",
"audio/p_kai.mp3": "06f99585a520f582",
"audio/p_kappa.mp3": "787961eba60cf1b1",
"audio/p_kingyo.mp3": "1340d8781a9c1324",
"audio/p_maki.mp3": "60f7312698d5af21",
"audio/p_mochi.mp3": "79f8cd7debd2d0fd",
"audio/p_panda.mp3": "6968bde800eb23c3",
"audio/p_sento.mp3": "b8fb7a94dc3bff5b",
"audio/p_tako.mp3": "3490499eef0664e1",
"audio/p_tapza.mp3": "f0532b1bff85ff49",
"audio/p_tokoro.mp3": "1a63e09365acb6bb",
"audio/p_whale.mp3": "ed953ef812c9ef41",
"audio/p_yagi.mp3": "a537b5d92ac73840",
"audio/p_yuki.mp3": "fa395311fe13f258",
"audio/panda.mp3": "170ecc19e0f2190d",
"audio/sento.mp3": "7abb9a4ccfdf7c6e",
"audio/sfx.mp3": "5c8adfb202504133",
"audio/tako.mp3": "d8755d18ce93d83a",
"audio/tapza.mp3": "b533d09624de5606",
"audio/title.mp3": "5ede6520826450b4",
"audio/tokoro.mp3": "326223ef16b276b5",
"audio/whale.mp3": "d7237e51caae92aa",
"audio/yagi.mp3": "a637637e33375b69",
"audio/yuki.mp3": "dc082bc5acd3906b",
"font/rocknroll.woff2": "7d2ad545059e2614",
"font/zen500.woff2": "e2c0d580afadebbb",
"font/zen700.woff2": "5f500c4db8fb5859",
"icon/180.png": "6f3033c9ac175956",
"icon/192.png": "9cb281d1db29bbb4",
"icon/512.png": "f249c68f0ef612c2",
"icon/mask.png": "c09e0a533a2640a5",
"index.html": "efa65bbafcb6c9bb",
"js/app.js": "8927ae9cd7f700c7",
"js/audio.js": "8ac3e4018e56e6d3",
"js/charts.js": "ef8655075a3cd016",
"js/main.js": "7b84521698af2a7a",
"js/map.js": "1cc8da5627a28b0e",
"js/move.js": "5ab6f410580fb69d",
"js/scenes.js": "0857d64a62e8889b",
"js/scenes2.js": "835412bd4e2773b3",
"js/scenes3.js": "df2525f672aaf2c2",
"js/scenes4.js": "d628f072296cd29d",
"js/scenes5.js": "9c80ce1832cb3c98",
"js/scenes6.js": "803db1ca622df3be",
"js/scenes7.js": "9c61e2979fc2567e",
"manifest.json": "7374376bf590fb22"
};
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
