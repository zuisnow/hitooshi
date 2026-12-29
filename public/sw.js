// build.py が作るファイル。手で直さない
const F = {
"audio/ashika.mp3": "232fe3626b27174d",
"audio/bijutsu.mp3": "1fd3df5a4ec70b5c",
"audio/clock.mp3": "2c9a850ad555e8c4",
"audio/dango.mp3": "79cf85358e286604",
"audio/hiyoko.mp3": "b21ff0878a14cf7e",
"audio/hyaku.mp3": "fa1edc7682f91d85",
"audio/jizo.mp3": "551b7265dcd7e705",
"audio/kaba.mp3": "9d50b12ddffd2241",
"audio/kai.mp3": "1c932801d75d1ca1",
"audio/kingyo.mp3": "7a51031e00fdcc41",
"audio/maki.mp3": "1833c557d7f71f06",
"audio/mix.mp3": "e387ace27e31b13b",
"audio/mix2.mp3": "cb05052e7ad3036b",
"audio/mix3.mp3": "8fc157b4de16869b",
"audio/mix4.mp3": "409e0a6a7ce77582",
"audio/mix5.mp3": "a0b7d84a039bd971",
"audio/mochi.mp3": "db483d1fbfcb0acc",
"audio/p_ashika.mp3": "e67a0395bb3d5ccc",
"audio/p_bijutsu.mp3": "f9051e554bb47452",
"audio/p_clock.mp3": "620fd1e950af00bf",
"audio/p_dango.mp3": "86b61879419c58f7",
"audio/p_hiyoko.mp3": "92ed37cdd12e5232",
"audio/p_hyaku.mp3": "53082cbd0e8210a8",
"audio/p_jizo.mp3": "a13763b204611aa3",
"audio/p_kaba.mp3": "d5c133a419a15b19",
"audio/p_kai.mp3": "06f99585a520f582",
"audio/p_kingyo.mp3": "1340d8781a9c1324",
"audio/p_maki.mp3": "60f7312698d5af21",
"audio/p_mochi.mp3": "79f8cd7debd2d0fd",
"audio/p_panda.mp3": "87505fbad5d95e0b",
"audio/p_sento.mp3": "b8fb7a94dc3bff5b",
"audio/p_tako.mp3": "3490499eef0664e1",
"audio/p_tapza.mp3": "f0532b1bff85ff49",
"audio/p_tokoro.mp3": "1a63e09365acb6bb",
"audio/p_whale.mp3": "ed953ef812c9ef41",
"audio/p_yagi.mp3": "a537b5d92ac73840",
"audio/p_yuki.mp3": "fa395311fe13f258",
"audio/panda.mp3": "c8bf1c7ffa5c1f39",
"audio/sento.mp3": "cdf2966715f13aa1",
"audio/sfx.mp3": "2b9ed2ca89771616",
"audio/tako.mp3": "ba6117803a9f1195",
"audio/tapza.mp3": "b799d532a895febe",
"audio/title.mp3": "5ede6520826450b4",
"audio/tokoro.mp3": "10ec6341cf05516f",
"audio/whale.mp3": "d7237e51caae92aa",
"audio/yagi.mp3": "1197d4412dfa7185",
"audio/yuki.mp3": "a795bb54fbfd3b38",
"font/rocknroll.woff2": "504ced1459b185ae",
"font/zen500.woff2": "8838e5e373ae2a52",
"font/zen700.woff2": "41342075b1d5b56f",
"icon/180.png": "6f3033c9ac175956",
"icon/192.png": "9cb281d1db29bbb4",
"icon/512.png": "f249c68f0ef612c2",
"icon/mask.png": "c09e0a533a2640a5",
"index.html": "34774b77133c557e",
"js/app.js": "8927ae9cd7f700c7",
"js/audio.js": "950743e61cb31626",
"js/charts.js": "15068c94c63bcf51",
"js/main.js": "efed3bc59836b044",
"js/map.js": "ee77e342cb2f766b",
"js/move.js": "038bf79fc3abd897",
"js/scenes.js": "0857d64a62e8889b",
"js/scenes2.js": "e3cadb73c2a94f0d",
"js/scenes3.js": "df2525f672aaf2c2",
"js/scenes4.js": "d628f072296cd29d",
"js/scenes5.js": "9c80ce1832cb3c98",
"js/scenes6.js": "380e2998c2da6d2f",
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
