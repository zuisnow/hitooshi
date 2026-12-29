// アプリとして入れたときの更新。新しい版は裏で全部そろえてから、遊んでいないときに入れ替える
(() => {
  if (!('serviceWorker' in navigator) || !/^https?:$/.test(location.protocol) || /claude/.test(location.hostname) || self !== top) return;
  let reg = null, had = !!navigator.serviceWorker.controller, last = 0, done = false;
  const idle = () => !__game.S && (__game.mode === 'title' || document.hidden), swap = () => { if (reg && reg.waiting && idle()) reg.waiting.postMessage('swap'); };
  const check = () => { if (!reg || Date.now() - last < 6e4) return; last = Date.now(); reg.update().catch(() => {}); };
  navigator.serviceWorker.addEventListener('controllerchange', () => { if (!had) { had = true; return; } if (!done && idle()) { done = true; location.reload(); } });
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => { reg = r; last = Date.now(); swap(); r.addEventListener('updatefound', () => { const w = r.installing; w && w.addEventListener('statechange', () => { if (w.state === 'installed') swap(); }); }); }).catch(() => {});
  document.addEventListener('visibilitychange', () => { swap(); if (!document.hidden) check(); }); setInterval(check, 18e5);
})();
