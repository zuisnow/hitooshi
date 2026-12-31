// 記録の引っ越し。点数と判定を短いコードにして、別の場所（アプリなど）で読みこむ
(() => {
  // この並びはコードの中身そのもの。ステージが増えたら必ず後ろに足す
  const IDS = 'kaba maki yagi panda mix4 jizo ashika tako clock mix2 sento bijutsu yuki tokoro mix3 kai whale hyaku mochi mix dango kingyo tapza hiyoko mix5 kappa kaba2 roket ahiru mix6 rakko kani ashika2 ninja mix7 hebi daruma dango2 yaki mix8 shishi kame fugu bou mix9 tanuki hamu tokoro2 mochi2 mix10 hanko kitsu mogu flam swan mix11 tsuri fune awao mix12 yado raku kitsu2 kang mix13 shiso bossa oumu hata mix14 zou yomaw hachi rinsho mix15 yubi tango kiss fan mix16 samba bar dj tala mix17 disco tako2 flame kagami mix18 takkyu bossa2 hanabi roka mix19'.split(' ');
  const { D, STAGES } = __game, el = id => document.getElementById(id), two = n => n.toString(36).padStart(2, '0').toUpperCase(), sum = t => [...t].reduce((a, ch) => (a * 31 + ch.charCodeAt(0)) % 1296, 7);
  const make = () => { const t = IDS.map(id => { const b = D.best[id]; return two(b && b.rk >= 0 ? 1 + Math.round(b.pt) * 8 + b.rk * 2 + (b.one ? 1 : 0) : 0); }).join(''); return 'HITO' + t + two(sum(t)); };
  const read = x => { const m = x.normalize('NFKC').toUpperCase().replace(/[^0-9A-Z]/g, '').match(/HITO((?:[0-9A-Z]{2})+)([0-9A-Z]{2})$/); if (!m || two(sum(m[1])) !== m[2]) return null; const o = {}; (m[1].match(/../g)).forEach((w, i) => { const v = parseInt(w, 36) - 1; if (v < 0 || !IDS[i]) return; const pt = v >> 3, rk = v >> 1 & 3; if (pt <= 100) o[IDS[i]] = { pt, rk, one: v & 1 }; }); return o; };
  const save = () => { try { localStorage.setItem('hitooshi', JSON.stringify(D)); } catch {} };
  el('mvopen').onclick = () => { __game.toMove(); const n = Object.keys(D.best).length; el('mvo').value = n ? make() : ''; el('mvo').placeholder = n ? '' : 'まだ記録がありません'; el('mvc').disabled = !n; el('mvi').value = ''; el('mvr').textContent = el('mvs').textContent = ''; };
  el('mvc').onclick = async () => { const t = el('mvo'); t.focus(); t.select(); t.setSelectionRange(0, 999); let ok = false; try { ok = document.execCommand('copy'); } catch {} if (!ok) try { await navigator.clipboard.writeText(t.value); ok = true; } catch {} el('mvs').textContent = ok ? 'コピーしました。' : '自動でコピーできません。文字を長押しして、コピーしてください。'; };
  el('mvg').onclick = () => { const o = read(el('mvi').value); if (!o) { el('mvr').textContent = 'コードが違うようです。はじめのHITOから最後まで貼ってください。'; return; } let n = 0;
    for (const [id, b] of Object.entries(o)) { const a = D.best[id]; if (!a || b.pt > a.pt || b.rk > a.rk || b.one && !a.one) n++; const r = { pt: Math.max(b.pt, a ? a.pt : 0), rk: Math.max(b.rk, a ? a.rk : 0) }; if (b.one || a && a.one) r.one = 1; D.best[id] = r; D.seen[id] = 1; }
    save(); el('mvr').textContent = n ? `${n}ステージぶんの記録を取りこみました。` : 'ここの記録のほうが新しいので、変わったところはありません。'; };
  el('mvx').onclick = () => __game.menu();
})();
