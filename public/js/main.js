{
const $ = i => document.getElementById(i), cv = $('cv'), JUST = .045, OK = .100, FAR = .140;
c = cv.getContext('2d'); const down = new Set(); let S = null, mode = 'title', dpr = 1;
const store = { d: { best: {}, off: 0, vol: 1, gauge: true, seen: {} }, load() { try { Object.assign(this.d, JSON.parse(localStorage.getItem('hitooshi') || '{}')); } catch {} }, save() { try { localStorage.setItem('hitooshi', JSON.stringify(this.d)); } catch {} } }; store.load(); if (store.d.v !== 2) { store.d.v = 2; store.d.off = 0; store.d.seen = {}; store.save(); } // 判定の測り方を変えたので、補正は練習からやり直す
const D = store.d; A.vol = D.vol; A.fix = (D.base || {})[D.dev || 0] ?? null; if (!D.offs) { D.dev = D.off > 70 ? 1 : 0; D.offs = D.dev ? [0, D.off] : [D.off, null]; } D.snd = D.snd || 'auto';
// 押した音は、押してから鳴らすと指と機器の遅れぶん必ずずれて聞こえる。だから拍の位置に先に置いておき、押さなかったら途中で消す
if (D.snd !== 'now') D.snd = 'pre'; const early = () => D.snd !== 'now';
// 曲に負けやすい合図は大きめに鳴らす（曲と合図の音量差を測って決めた値）
const CG = {"geroA":1.25,"see":0.8,"noo":0.82,"kero":1.2,"buun":1.74,"kyun":1.3,"gogo":1.74,"dosu":1.32,"chirin":1.04,"pasu":1.07,"haneA":1.09,"hane":1.74,"don":1.74,"rin":1.74,"yo":1.74,"toss":1.74,"koto":1.74,"slide":1.32,"slideq":1.25,"oke":1.62,"pocha":1.26,"okeH":1.57,"rinY":1.74,"hyu":1.47,"mok":1.57,"ton":1.74,"ten":1.74,"koro":1.74,"teke":1.32,"soya":1.2,"tapA":1.74,"tapB":1.74,"zak":1.74,"paa":1.58,"paH":1.41,"man":1.74,"kid":1.74,"gran":1.74,"dash":1.37,"call":1.4,"pound":1.38,"kati":1.74,"kane":1.74,"oni":1.74,"cnC":1.68,"pu":1.15,"cog1":1.74,"cog2":1.54,"cogR":1.74,"cho":1.74,"kiC":1.55,"piiH":1.04,"hiA":1.74,"nawa":1.69,"hiB":1.58,"hiC":1.74,"hiR":1.74,"donS":1.74,"bun":1.14,"bunS":1.5,"bunQ":1.53,"hasA":1.74,"hasB":1.55,"ponT":1.74,"gata":1.74,"goto":1.74,"tetsu":1.24,"kaki":1.74,"bui":1.4,"kami":1.3,"shuR":1.07,"tsun":1.06,"kaiD":1.74,"kaiK":1.74,"kaiT":1.74,"kaneA":1.74,"oodo":1.06,"suz":1.17,"suzE":1.11,"st2":1.74,"st4":1.19,"aiB":1.66,"aiA":1.74,"shiF":1.09,"bunD":1.35,"st3":1.07,"sq2":1.74,"sq1":1.71,"sq4":1.74,"sq3":1.51,"siC":1.63,"konS":1.17,"shuX":1.29,"mae":1.74,"yuzu":1.04,"koko":1.74,"kuruB":1.04,"stick":1.74,"hacS":1.19,"hacL":1.05};
const hush = () => { if (!S || !A.ctx) return; const t = beatOf(A.ctx.currentTime) - .1; for (const q of S.cues) if (q.h && q.b > t) q.h.stop(); for (const n of S.notes) if (n.b > t && n.q) cut(n); };
const cut = n => { n.h && n.h.stop(); (n.hs || []).forEach(h => h && h.stop()); };
const RANK = ['TRY AGAIN', 'NO BAD', 'GREAT', 'PERFECT'], RKEY = ['bad', 'ok', 'good', 'max'];
const show = id => { document.querySelectorAll('.scr').forEach(e => e.hidden = e.id !== id); document.body.dataset.m = id || 'play'; if (id) $(id).scrollTop = 0; };

/* ---------- 画面 ---------- */
function fit() { dpr = Math.min(2, devicePixelRatio || 1); const r = cv.getBoundingClientRect(); cv.width = Math.max(1, r.width * dpr); cv.height = Math.max(1, r.height * dpr); }
new ResizeObserver(fit).observe(cv); fit();
function view(s) { const W = cv.width, HH = cv.height, k = Math.min(W / 720, HH / 600); c.setTransform(k, 0, 0, k, W / 2, HH / 2); c.lineJoin = c.lineCap = 'round'; s.vx = W / 2 / k + 2; s.vy = HH / 2 / k + 2; }
const idle = { b: 0, id: 'title' };
function frame() {
  requestAnimationFrame(frame); if (A.ctx) A.tick();
  if (S) { step(); if (!S) return; view(S); const zs = zura(S), zt = S.reduce ? 0 : zs * .045; if (zt) { c.save(); c.rotate(zt); c.scale(1 + Math.abs(zt) * 2, 1 + Math.abs(zt) * 2); } paint(S); veil(S); if (zt) c.restore(); if (zs) badge(S, zs); if (S.prac) { const l = $('pfig').querySelector('.ph'); if (l) { const st = S.stage, row = +l.dataset.row, q = ((S.b % S.loop) + S.loop) % S.loop - l.dataset.from, y = Math.floor(q / row); l.setAttribute('transform', q >= 0 && y < 2 ? `translate(${43 + (q - y * row) / row * 596} ${y * 104})` : 'translate(0 0)'); } } nameTag(S); gauge(); }
  else if (mode === 'cal' && cal) { const u = (A.heard() - D.off / 1000 - cal.t0) / CS; $('pad').style.setProperty('--g', cal.ok && u > 0 ? Math.max(0, 1 - fr(u) * 3) : 0); }
  else if (mode === 'title') { idle.b = titleT0 != null ? Math.max(0, (A.heard() - titleT0) * 100 / 60) : performance.now() / 1000 * 1.67; view(idle); Scenes.title.draw(idle); }
  else if (mode === 'result' && epi) { const k = $('epi').getContext('2d'), m = c; c = k; c.setTransform(1.2, 0, 0, 1.2, 300, 264); c.lineJoin = c.lineCap = 'round'; (Epi[epi.id] || Epi[epi.base] || Epi.mix5)(epi.rk, matchMedia('(prefers-reduced-motion:reduce)').matches ? 0 : (performance.now() - epi.t) / 1000 * 2); c = m; }
}
// ズラシのあいだは画面も少し傾く。1＝半拍ずれている
function zura(S) { let v = 0, p = 0, b0 = -9; for (const e of S.evs) if (e.s === 'zura' && e.b - 1 <= S.b) { p = v; v = e.k === 'z' ? Math.min(1, e.d * 2) : 0; b0 = e.b - 1; } return mix(p, v, ez((S.b - b0) * 1.4)); }
function shade(S, col) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = col; c.fillRect(-S.vx, -S.vy, S.vx * 2, S.vy * 2); c.restore(); for (let i = 0; i < 26; i++) { const t = fr(rnd(i) + S.b * (.02 + rnd(i + 40) * .03)), x = (rnd(i + 9) * 2 - 1) * S.vx + Math.sin(S.b * .5 + i) * 16; c.globalAlpha = .75 * Math.sin(t * Math.PI); O(x, S.vy - t * S.vy * 2, 3 + rnd(i + 3) * 3, 3 + rnd(i + 3) * 3, '#fff6c0', null); } c.globalAlpha = 1; }
function badge(S, k) { G(0, -S.vy + (S.prac ? S.vy * 2 - 74 : 44), -.04, k, k, () => { P('M-88 -24L96 -24L82 26L-98 26Z', '#d8372a', INK, 5); c.font = "27px 'RocknRoll One',sans-serif"; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#fff'; c.fillText('ズラシ中', 0, 2); }); }
let epi = null;
// 場面のつなぎ。次の場面が、形を広げながら前の場面の上に現れる。黒い幕で隠さない
const FINALE = /^(joya|hinode|yukifin|matsuri|daien|fin\d+)$/;
function scn(S, name, tint) { let q = S; if (FINALE.test(name) && S.smile) { q = Object.create(S); q.notes = S.notes.map(n => n.ev.s === name && n.st !== undefined && !(n.st > 0) ? Object.assign(Object.create(n), { st: 1 }) : n); } Scenes[name].draw(q); if (tint) shade(S, tint); if (Scenes[name].over) Scenes[name].over(q); } // ここまでの出来がGREATなら、最後の一打をはずしても笑顔で終わる
const TR = [
  (u, R_, x, y) => { c.arc(0, 0, R_ * u, 0, 6.3); }, // まる
  (u, R_, x, y) => { const e = -x - y * .7 + (x * 2 + y * 1.4) * u; c.moveTo(-x - y - 40, -y - 20); c.lineTo(e + y * .7, -y - 20); c.lineTo(e - y * .7, y + 20); c.lineTo(-x - y - 40, y + 20); c.closePath(); }, // ななめ
  (u, R_, x, y) => { const r = R_ * 2.7 * u * u, a0 = u * .9; for (let i = 0; i < 10; i++) { const a = a0 - 1.571 + i * .6283, q = i % 2 ? r * .46 : r; c[i ? 'lineTo' : 'moveTo'](Math.cos(a) * q, Math.sin(a) * q); } c.closePath(); }, // ほし
  (u, R_, x, y) => { const h = (y + 20) * u; c.rect(-x - 20, -h, x * 2 + 40, h * 2); }, // とびら
  (u, R_, x, y) => { const n = 6, w = (x * 2 + 2) / n; for (let i = 0; i < n; i++) { const q = clamp(u * 1.6 - i * .12), h = (y * 2 + 40) * q; c.rect(-x + i * w, i % 2 ? y + 20 - h : -y - 20, w + 1, h); } }, // たんざく
  (u, R_, x, y) => { const r = R_ * 1.5 * u; c.moveTo(0, -r); c.lineTo(r, 0); c.lineTo(0, r); c.lineTo(-r, 0); c.closePath(); }]; // ひしがた
function paint(S) {
  const w = S.wipe == null ? 9 : (S.b - S.wipe) / S.wlen; if (w >= 1 || w < 0 || S.reduce || !S.old) return scn(S, S.scene, S.tint);
  const u = w < .5 ? 2 * w * w : 1 - 2 * (1 - w) * (1 - w), R_ = Math.hypot(S.vx, S.vy) + 30, f = () => { c.beginPath(); TR[S.wk % TR.length](u, R_, S.vx, S.vy); };
  c.save(); c.scale(1 + u * .1, 1 + u * .1); scn(S, S.old[0], S.old[1]); c.restore(); // 前の場面は奥へ
  c.save(); f(); c.lineJoin = 'round'; c.strokeStyle = INK; c.lineWidth = 34; c.stroke(); c.strokeStyle = '#fff3dc'; c.lineWidth = 22; c.stroke(); c.clip(); const z = 1.16 - .16 * ez(w * 1.1); c.scale(z, z); scn(S, S.scene, S.tint); c.restore();
}
// 何が来たのかわかるように、場面の名前を札で出す
function nameTag(S) { if (!S.scenes || S.scenes.length < 2 || S.wipe == null || FINALE.test(S.scene)) return; const t = (S.b - S.wipe) / S.wlen; if (t < .55 || t > 3.4) return; const st = STAGES.find(q => q.scene === S.scene && (S.tint ? q.tint === S.tint : !q.tint)); if (!st) return; const k = back(clamp((t - .55) * 2.2)) * (1 - clamp((t - 2.9) * 2)); if (k <= 0) return; c.save(); c.font = "25px 'RocknRoll One',sans-serif"; const w = c.measureText(st.name).width + 44; c.translate(-S.vx + w / 2 + 18, S.vy - 52); c.scale(k, k); c.rotate(-.03); R(-w / 2, -24, w, 46, st.color, INK, 5, 14); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = st.ink; c.fillText(st.name, 0, 0); c.restore(); }
const word = (t, x, y, col, al = 'center') => { c.save(); c.globalAlpha = 1; c.font = "22px 'RocknRoll One',sans-serif"; c.textAlign = al; c.textBaseline = 'middle'; c.lineWidth = 6; c.strokeStyle = INK; c.fillStyle = col; c.strokeText(t, x, y); c.fillText(t, x, y); c.restore(); };
function gauge() { // どれだけ早い・遅いか
  if (!D.gauge || S.over) return; const y = S.vy - 20, w = 110; c.globalAlpha = .9; R(-w - 14, y - 11, w * 2 + 28, 22, 'rgba(20,14,30,.72)', null, 0, 11); const px = d => clamp(d / OK, -1.1, 1.1) * w * .9; R(px(-JUST), y - 6, px(JUST) * 2, 12, '#58c08a', null, 0, 4);
  S.marks = S.marks.filter(m => S.b - m.b < 3); if (S.slip != null && S.b - S.slip < .7) word('空振り', 0, y - 30, '#ff8a6d'); for (const m of S.marks) { c.globalAlpha = clamp(1.2 - (S.b - m.b) / 3); R(px(m.d) - 3, y - 9, 6, 18, m.st === 2 ? '#fff' : m.st ? '#ffcf33' : '#ff6a4d', null, 0, 3); } const mk = S.marks[S.marks.length - 1]; c.globalAlpha = 1; if (mk && S.b - mk.b < .8 && mk.st < 2) { c.font = "22px 'RocknRoll One',sans-serif"; c.textAlign = mk.d < 0 ? 'right' : 'left'; c.textBaseline = 'middle'; c.lineWidth = 6; c.strokeStyle = INK; c.fillStyle = mk.st ? '#ffcf33' : '#ff8a6d'; const t = mk.d < 0 ? '早い' : '遅い', x = mk.d < 0 ? -w - 22 : w + 22; c.strokeText(t, x, y); c.fillText(t, x, y); }
}

/* ---------- 演奏 ---------- */
function start(stage, opt = {}) { hush();
  const ev = (opt.ev || stage.ev).map(e => ({ ...e })), x = expand(ev), tp = tempo(opt.prac ? { bpm: stage.bpm } : stage), sp = tp.sp(0); if (!opt.prac) { tune(x.notes, AMAP.ch[stage.id] || []); melody(stage.id, x.notes); }
  S = { id: stage.id, stage, ...x, sp, tp, end: stage.end, scene: stage.scene, b: -9, press: -99, rel: -99, hold: null, ci: 0, marks: [], errs: [], stray: 0, prac: opt.prac, one: opt.one, pounds: x.cues.filter(q => q.s === 'pound').map(q => q.b), loopN: 0, hitN: 0, cold: 0 };
  S.far = opt.prac && opt.prac.i === 0 && !['hyaku', 'clock', 'tanuki'].includes(stage.id) ? .22 : FAR; S.lag = []; // 最初の練習では広く拾って、機器の遅れを測る
  S.tint = stage.tint; S.reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
  S.total = S.notes.reduce((a, n) => a + (n.b2 ? 2 : 1), 0);
  A.stop(); const t0 = A.ctx.currentTime + (opt.prac ? .25 : 1.1); S.t0 = t0;
  if (opt.prac) { if (opt.keep && opt.keep.t0) { S.t0 = opt.keep.t0; } A.song('p_' + stage.id, S.t0, AMAP.loops['p_' + stage.id]); S.loop = stage.loop; }
  else A.song(stage.id, t0);
  if (!opt.prac) { S.scenes = []; ev.forEach(e => { if (e.s === 'zura') return; const l = S.scenes[S.scenes.length - 1]; if (!l || l.s !== e.s || l.tint !== e.tint) S.scenes.push({ s: e.s, eb: e.b, tint: e.tint, b: e.b - (/joya|hinode|yukifin|matsuri|daien|^fin/.test(e.s) ? .6 : e.u ? .5 : 1) }); }); S.scenes[0].b = -99; S.scenes.forEach((q, i) => { if (!i) return; const e = ev.find(z => z.b === q.eb && z.s === q.s) || { b: q.eb }; let la = -9; for (const n of x.notes) if (n.b < e.b && n.ev.s !== q.s || n.b < e.b && n.ev.b < e.b) la = Math.max(la, n.b2 ?? n.b); q.b = Math.min(e.b - .2, Math.max(q.b, la + .14)); q.len = clamp(e.b + .2 - q.b, .45, .8); }); }
  A.hold = true; down.clear(); mode = 'play'; show(''); $('pbox').hidden = !opt.prac; $('stop').hidden = false; schedule();
}
const at = b => S.t0 + S.tp.t(b);
const beatOf = t => S.tp.b(t - S.t0);
function spawnLoop() { // 練習はくり返すたびに譜面を足す
  const base = expand(S.stage.prac[S.prac.i].ev.map(e => ({ ...e, b: e.b + S.loop * S.loopN })));
  tune(base.notes, AMAP.ch['p_' + S.stage.id] || [], S.loop); S.evs.push(...base.evs); S.cues.push(...base.cues); S.notes.push(...base.notes); S.pounds.push(...base.cues.filter(q => q.s === 'pound').map(q => q.b)); S.loopN++;
  if (S.evs.length > 60) { S.evs.splice(0, 20); }
}
function schedule() {
  if (!S || S.paused) return; const now = beatOf(A.ctx.currentTime);
  if (S.prac) while (S.loopN * S.loop < now + S.loop * .75) { if (S.loopN === 0 && !S.evs.length) S.loopN = Math.max(0, Math.ceil((now + .5) / S.loop)); spawnLoop(); }
  if (early()) { const nw = A.ctx.currentTime, tc = nw + .3; for (const n of S.notes) { if (at(n.b) > tc) break;
    if (!n.q && at(n.b) > tc - .3 && n.st !== 0 && S.cold < 2) { n.q = 1; if (at(n.b) > nw - .015) { if (n.b2) holdOn(n, at(n.b)); else n.hs = hitSnd(n, at(n.b), 2, 1); } } // 2回続けて押さなければ鳴らさない
    if (n.b2 && n.q && !n.q2 && at(n.b2) < tc && n.st !== 0) { n.q2 = 1; n.h && n.h.stop(at(n.b2)); if (at(n.b2) > nw - .015) n.hs = holdOff(n, at(n.b2), 2); } } }
  while (S.ci < S.cues.length && at(S.cues[S.ci].b) < A.ctx.currentTime + 1) { const q = S.cues[S.ci++]; if (q.s !== 'yo' /* 「！」は絵だけ。音は鳴らさない */ && q.b > now - .1) { const g = CG[q.s] || 1; A.dip(at(q.b)); q.h = A.sfx(q.s, at(q.b) - ({ call: .02, paa: .02, paH: .016, teke: .012, mee: .01 }[q.s] || 0), { p: q.p, len: q.len ? q.len * S.sp : 0, g }); } }
}
setInterval(schedule, 40);
const stageTint = S => S.stage.tint; // 続編はステージごと、リミックスでは場面ごとに色が変わる
function step() {
  if (S.paused) return; schedule(); const tn = A.heard() - D.off / 1000, b = S.b = beatOf(tn); S.sp = S.tp.sp(b); // 絵も補正後の時計で動かす。音と絵が同じ瞬間にそろう
  for (const q of S.cues) if ((q.s === 'kati' || q.s === 'kane') && q.b <= b && q.b > b - .5) S.sig = q;
  if (S.scenes) { let k = 0; while (k + 1 < S.scenes.length && b >= S.scenes[k + 1].b) k++; if (S.scene !== S.scenes[k].s || S.tint !== S.scenes[k].tint && !stageTint(S)) { S.old = [S.scene, S.tint]; S.scene = S.scenes[k].s; S.tint = S.scenes[k].tint; S.wipe = b; S.wlen = S.scenes[k].len || .6; S.wk = (S.wk ?? -1) + 1; if (FINALE.test(S.scene)) { S.wk = 0; } } }
  const fr_ = performance.now(), jam = fr_ - (S.lf || fr_) > 45 && (S.jn = (S.jn || 0) + 1) < 4; if (!jam) S.jn = 0; S.lf = fr_; // 画面が固まった直後は、たまっていた指の操作が届くまで失敗を決めない
  if (!jam) for (const n of S.notes) { if (n.st === undefined && tn > at(n.b) + Math.max(S.far, n.b2 ? LONG + .02 : 0)) miss(n); if (S.hold === n && tn > at(n.b2) + .22) release(null, true); if (S.hold === n && S.lost === n && tn >= at(n.b2)) release(performance.now()); }
  if (S.prac) { $('pcount').style.setProperty('--n', S.hitN / S.prac.need); return; }
  if (S.scenes && FINALE.test(S.scene)) { let g = 0, m = 0; for (const n of S.notes) if (n.st !== undefined) { m += n.b2 != null ? 2 : 1; g += (n.st === 2 ? 1 : n.st ? .5 : 0) + (n.b2 != null ? n.st2 === 2 ? 1 : n.st2 ? .5 : 0 : 0); } S.smile = (g - S.stray * .5) / Math.max(1, m) >= .845 || !!S.one; }
  if (!S.over && b > S.end) { S.over = true; finish(); }
}
function miss(n) { S.cold++; cut(n); n.st = 0; n.done = S.b; if (n.b2) { n.st2 = 0; S.errs.push(null); } S.errs.push(null); bad(n); }
// 失敗の音。遅れる機器では、次の半拍にそろえて小さく鳴らす
function late(name, g = 1) { if (!early()) return A.sfx(name, 0, { g }); const b = Math.ceil((beatOf(A.ctx.currentTime) + .12) * 2) / 2; if (S.lb === b) return; S.lb = b; A.sfx(name, at(b), { g: g * .5 }); }
function hitSnd(n, t, st, c0) { const sc = n.ev.s; return [sc === 'joya' ? A.sfx('bell', t, { p: 38 }) : A.sfx(HITS[sc], t, { p: n.p, g: st === 2 ? 1 : .55 }), A.tone(sc, n.tone, st === 2 ? (c0 ? 1 : .8) : .35, t)]; }
function holdOn(n, t) { const sc = n.ev.s; if (sc === 'jizo') n.h = A.sfx('shinobi', t); else if (sc === 'fugu') { n.h = A.sfx('pukuL', t); A.sfx('pukuS', t); } else if (sc === 'bou') { n.h = A.sfx('gyuD', t, { g: .6 }); A.sfx('bouo', t); } else if (sc === 'maki') n.h = A.sfx('guu', t); else if (sc === 'dango') { n.h = A.sfx('gyuD', t); A.sfx('marD', t); } else if (sc === 'tokoro') { n.h = A.sfx('gyu', t); A.sfx('toki', t, { g: .6 }); } else if (HOLDS[sc]) { n.h = A.sfx(HOLDS[sc][0], t); A.sfx(HOLDS[sc][1], t); } else { n.h = A.sfx('sing', t, { p: n.p }); A.sfx('dive', t, { g: .5 }); } }
function holdOff(n, t, st) { return [A.tone(n.ev.s, n.tone2 || n.tone, st === 2 ? 1 : .4, t), A.sfx({ jizo: 'pita', tokoro: 'nyu', maki: 'dogan', dango: 'ponD', bou: 'sora', fugu: 'puha', swan: 'tomaH', fune: 'basha', yado: 'poyo' }[n.ev.s] || 'spout', t, { g: st === 2 ? 1 : .6 })]; }
// 一発勝負が終わったわけを、言葉で残す
const nameOf = e => { const q = STAGES.find(q => q.scene === e.s && !/2$/.test(q.id)) || STAGES.find(q => q.scene === e.s); return q ? q.name : '最後のしめ（合図が3つ鳴った、次の拍で1回）'; };
function whyBad(n) { if (!S.one || S.why) return; const m = S.marks[S.marks.length - 1], d = m && Math.abs(m.b - S.b) < .01 ? m.d : null, ms = d === null ? 0 : Math.round(Math.abs(d) * 1000), w = nameOf(n.ev); S.why = n.st2 === 0 && n.st ? d === null ? `「${w}」の長押しで、離すところを外しました。` : `「${w}」の長押しで、離すのが${ms}ミリ秒${d < 0 ? '早' : '遅'}すぎました。` : d === null ? `「${w}」で、1回押していません。` : `「${w}」で、${ms}ミリ秒${d < 0 ? '早' : '遅'}すぎました。`; }
function whyStray(t) { if (!S.one || S.why) return; const e = [...S.evs].reverse().find(e => e.s !== 'zura' && e.b <= S.b + .05) || S.evs[0], w = nameOf(e); if (e.k === 'Ym' && S.b < e.b + 1.6) { S.why = `「${w}」の角笛で押しました。角笛は、何も押しません。`; return; } let q = null; for (const n of S.notes) { const d = t - at(n.b); if (!q || Math.abs(d) < Math.abs(q)) q = d; } S.why = q !== null && Math.abs(q) < .35 ? `「${w}」で、余計に1回押しました（いちばん近い拍より、${Math.round(Math.abs(q) * 1000)}ミリ秒${q < 0 ? '早い' : '遅い'}）。` : `「${w}」で、押さないところで押しました。`; }
function bad(n) { whyBad(n); const s = n.ev.s; late({ zou: 'ng', yomaw: 'kara', hachi: 'poka', rinsho: 'bocha', fin15: 'kara', shiso: 'zubo', bossa: 'bota', oumu: 'ng', hata: 'poka', fin14: 'kara', flam: 'kara', swan: 'suber', tsuri: 'bocha', fune: 'bocha', awao: 'poka', yado: 'ng', raku: 'poka', kang: 'gon', fin11: 'kara', fin12: 'kara', fin13: 'kara', hanko: 'pusu', kitsu: 'gon', mogu: 'poka', ahiru: 'ng', rakko: 'bocha', hebi: 'pusu', shishi: 'poka', fugu: 'pusu', hamu: 'gon', roket: 'bota', kani: 'pusu', ninja: 'gon', daruma: 'poka', yaki: 'jiji', kame: 'pusu', bou: 'zubo', tanuki: 'poka', fin6: 'kara', fin7: 'kara', fin8: 'kara', fin9: 'kara', fin10: 'kara', matsuri: 'kara', daien: 'kara', kappa: 'bocha', dango: 'marD', kingyo: 'bocha', hiyoko: 'poka', tapza: 'kara', panda: 'pusu', kai: 'ng', mochi: 'ouch', whale: 'bubble', hyaku: 'ghost', joya: 'kara', tako: 'wari', ashika: 'bota', clock: 'bane', jizo: 'kora', hinode: 'kara', sento: 'suber', tokoro: 'bocha', yuki: 'zubo', bijutsu: 'jiji', kaba: 'bashan', maki: 'gon', yagi: 'ng', yukifin: 'zubo' }[s]); if (S.prac) S.hitN = 0; if (S.one) { S.over = true; hush(); A.stop(.25); setTimeout(() => S && finish(true), 900); } }
const LONG = .18; // 長押しは、押すのも離すのも広めに受ける
function judge(d, long) { const a = Math.abs(d); return a <= (long ? .06 : JUST) ? 2 : a <= (long ? LONG : OK) ? 1 : 0; }
function press(ts, id) {
  if (!S || S.paused || S.over) return; S.cold = 0; const t = A.heard(ts) - D.off / 1000; S.press = S.b = Math.max(S.b, beatOf(t));
  if (S.auto) return; let best = null; for (const n of S.notes) if (n.st === undefined) { const d = t - at(n.b); if (d < -Math.max(S.far > FAR ? S.far : OK, n.b2 ? LONG : 0)) { if (n.b > S.b + 4) break; continue; } /* 早すぎる手は、その拍を使わずに「余計な手」だけにする */ if (d <= Math.max(S.far, n.b2 ? LONG : 0) && (!best || Math.abs(d) < Math.abs(best.d))) best = { n, d }; }
  if (!best && t - (S.lp ?? -9) < .085) return; /* 指が跳ねて一瞬で2回触れたぶんは、数えない */ S.lp = t; if (!best) whyStray(t);
  if (best && S.hold) release(ts); /* 離すのと次を押すのが重なったら、ここで離したことにする */ S.pid = id; hit(best);
}
function hit(best) {
  if (S.prac && best) S.air = 0; if (!best && S.prac && (S.air = (S.air || 0) + 1) >= 6) return refit(S.stage, S.prac.i);
  if (!best) { S.stray++; const s = S.scene; if (S.one && !S.over && S.b > S.notes[0].b - 2 && S.notes.some(n => n.st === undefined)) { S.over = true; hush(); A.sfx('poka', 0, { g: .8 }); A.stop(.25); setTimeout(() => S && finish(true), 900); return; } /* 一発勝負では、余計な手も外しと同じ。連打では突破できない */ if (s === 'yagi') { const e = S.evs.find(e => e.k === 'Ym' && S.b > e.b && S.b < e.b + 1.6); if (e && !e.ate) { e.ate = S.b; late('musha'); if (S.prac) S.hitN = 0; return; } } if (early()) S.slip = S.b; else A.sfx({ kai: 'kara', mochi: 'poka', whale: 'dive', hyaku: 'poka', joya: 'kara' }[s] || 'poka', 0, { g: .8 }); if (S.prac) S.hitN = Math.max(0, S.hitN - 1); return; }
  const { n, d } = best; if (S.prac) autoFit(d); const st = judge(d, n.b2); n.st = st; n.done = S.b; S.errs.push(d * 1000); S.marks.push({ d, st, b: S.b });
  const c0 = Math.abs(d) < .02, pre = n.q || early();
  if (n.b2) { if (st) { S.hold = n; S.holdId = S.pid; if (!pre) holdOn(n, 0); } else { n.h && n.h.stop(); n.st2 = 0; S.errs.push(null); bad(n); } return; }
  if (!st) { cut(n); return bad(n); } if (pre && !n.q && A.lat + D.off / 1000 < .07) { n.q = 1; n.hs = hitSnd(n, at(n.b), 2, 1); } // 休んだあとの一打目
  if (!pre) { hitSnd(n, 0, st, c0); if (st === 1) A.sfx('poka', 0, { g: .5 }); } good(st);
}
const HOLDS = { swan: ['fuwaH', 'fumi'], fune: ['kogu', 'pasha'], yado: ['jiiH', 'kakuS'] }; // 長押し：[続く音, 押した瞬間]
const HITS = { zou: 'clapY', yomaw: 'hyoY', hachi: 'hanaY', rinsho: 'geroY', fin15: 'asa', shiso: 'siY', bossa: 'bosY', oumu: 'ouB', hata: 'hataY', fin14: 'asa', flam: 'wanaY', swan: 'fumi', tsuri: 'tsuY', fune: 'pasha', awao: 'odoY', yado: 'poyo', raku: 'sunaY', kang: 'chaku', fin11: 'asa', fin12: 'asa', fin13: 'asa', hanko: 'ponH', kitsu: 'kanK', mogu: 'paku', ahiru: 'pipA', rakko: 'pakaR', hebi: 'shaka', shishi: 'kapu', fugu: 'pukuS', hamu: 'pyon', roket: 'hassha', kani: 'chokiY', ninja: 'kakin', daruma: 'pyon', yaki: 'kuru', kame: 'pero', bou: 'pyon', tanuki: 'ponY', fin6: 'asa', fin7: 'asa', fin8: 'asa', fin9: 'asa', fin10: 'asa', matsuri: 'asa', daien: 'asa', kappa: 'zuru', dango: 'hopD', kingyo: 'shan', hiyoko: 'zakY', tapza: 'tapY', panda: 'patan', kai: 'pi', mochi: 'flip', hyaku: 'blow', tako: 'catch', ashika: 'boing', clock: 'poppo', hinode: 'asa', sento: 'kapo', tokoro: 'toki', yuki: 'tobu', bijutsu: 'pachi', kaba: 'boyo', maki: 'pakan', yagi: 'petan', yukifin: 'asa' };
// 練習で空振りが続くのは、腕ではなく遅れの設定が外れているとき。その場で合わせ直して、練習に戻る
async function refit(stage, i) { hush(); A.stop(); S = null; $('pbox').hidden = $('stop').hidden = true; await A.renew(); await calOpen(); calNext = async () => { await A.load('p_' + stage.id); explain(stage, i); }; $('calr').textContent = '音の遅れがずれているようです。8回たたいて、合わせ直してください。'; $('calx').textContent = '練習に戻る'; }
// 練習中、毎回同じだけずれるなら機器の遅れとみなして自動で合わせる
function autoFit(d) { const l = S.lag; l.push(d); if (l.length < 4) return; const a = l.slice(-6).sort((x, y) => x - y), m = (a[(a.length - 1) >> 1] + a[a.length >> 1]) / 2, sp = a[a.length - 1] - a[0]; if (sp < .09 && Math.abs(m) > ((D.base || {})[D.dev] == null ? .012 : .05)) { setOff(Math.round(D.off + m * 1000)); S.lag = []; $('pfit').textContent = `機器の遅れを${Math.abs(Math.round(m * 1000))}ミリ秒ぶん直しました`; } }
const good = st => { if (S.prac && ++S.hitN >= S.prac.need) nextPrac(); };
function release(ts, forced) {
  if (!S || !S.hold) return; const n = S.hold; S.hold = null; S.rel = S.b; const pre = n.q || early(); if (!pre && n.h) n.h.stop(); const d = forced ? 9 : A.heard(ts) - D.off / 1000 - at(n.b2) - .02 /* 指は、離そうとしてから離れるまで少しかかる */, a = Math.abs(d); n.st2 = a <= .075 ? 2 : a <= LONG ? 1 : 0; n.done = S.b; S.errs.push(a > .5 ? null : d * 1000); if (a < .5) S.marks.push({ d, st: n.st2, b: S.b });
  if (n.st2) { if (!pre) holdOff(n, 0, n.st2); good(n.st2); } else { n.q2 = 1; if (n.h) n.h.stop(); if (n.hs) n.hs.forEach(h => h && h.stop()); bad(n); }
}
/* ---------- 練習 ---------- */
// まず説明と拍の図を見せて、押されてから練習を始める
function explain(stage, i = 0) {
  if (!stage.prac) return begin(stage); hush(); S = null; A.stop(.2); A.hold = false; mode = 'how'; $('pbox').hidden = $('stop').hidden = true; const p = stage.prac[i]; const h = $('how'); h.style.setProperty('--sc', stage.color); h.style.setProperty('--si', stage.ink);
  $('hstep').textContent = `${stage.name}　練習 ${i + 1} / ${stage.prac.length}`; $('hk').textContent = p.k; $('ht').innerHTML = p.t.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>'); $('hfig').innerHTML = diagram(stage, p); $('hh').hidden = !expand(p.ev.map(e => ({ ...e }))).notes.some(n => n.b2 != null); $('hw').textContent = [['裏', '裏＝拍のまん中'], ['16分', '16分＝1拍の4分の1'], ['3連', '3連＝1拍を3つに割る']].filter(w => (p.k + p.t).includes(w[0])).map(w => w[1]).join('　'); $('hz').hidden = !p.ev.some(e => e.s === 'zura'); show('how');
  $('hgo').onclick = async () => { $('hgo').onclick = null; await A.init(); A.sfx('ui'); if (mode === 'how') practice(stage, i); }; $('hskip').onclick = () => { D.seen[stage.id] = 1; store.save(); begin(stage); }; $('hback').onclick = menu;
}
function practice(stage, i = 0, keep) {
  if (!stage.prac) return begin(stage); const p = stage.prac[i], need = { whale: 3, jizo: 4, tokoro: 4, bou: 4, kame: 5, fugu: 4 }[stage.base || stage.id] || (stage.id === 'clock' && i === 2 ? 9 : stage.id === 'yomaw' ? 10 : 6); $('pfig').innerHTML = diagram(stage, p); start(stage, { ev: [], prac: { i, need }, keep }); S.scene = stage.scene; $('ptext').textContent = p.k; $('pcount').innerHTML = '<i></i>'; $('pfit').textContent = ''; $('pstep').textContent = `練習 ${i + 1} / ${stage.prac.length}`;
}
function nextPrac() { const s = S.stage, i = S.prac.i + 1, me = S; S.hitN = 0; S.prac.need = 1e9; A.sfx('go'); $('ptext').textContent = i < s.prac.length ? 'できた。次。' : 'よし、本番。'; setTimeout(() => { if (S !== me) return; if (i < s.prac.length) explain(s, i); else { D.seen[s.id] = 1; store.save(); begin(s); } }, 1300); }
async function begin(stage, one) { const me = { }; loadTok = me; hush(); A.stop(); A.hold = false; S = null; mode = 'load'; $('ln').textContent = stage.name; $('lb').style.width = '0'; show('load'); try { const tot = AMAP.size[stage.id]; await A.load(stage.id, n => $('lb').style.width = Math.min(100, n / tot * 100) + '%'); } catch { $('ln').textContent = '曲を読み込めませんでした。電波を確かめて、もう一度どうぞ。'; setTimeout(menu, 2600); return; } if (loadTok === me) start(stage, { one }); }
let loadTok = null, titleT0 = null, cur = STAGES[0];
async function enter(stage, prac) { cur = stage; const me = {}; loadTok = me; await A.init(); if (prac && stage.prac) { S = null; mode = 'load'; $('ln').textContent = stage.name; $('lb').style.width = '40%'; show('load'); try { await A.load('p_' + stage.id); } catch { return begin(stage); } if (loadTok === me) explain(stage); } else begin(stage); }
/* ---------- 結果 ---------- */
function finish(dead) {
  const s = S.stage, just = S.notes.reduce((a, n) => a + (n.st === 2) + (n.st2 === 2), 0), ok = S.notes.reduce((a, n) => a + (n.st === 1) + (n.st2 === 1), 0), tot = S.total, es = S.errs.filter(e => e !== null), so = [...es].sort((a, b) => a - b), mean = es.length ? so[so.length >> 1] : 0;
  const pt = Math.max(0, Math.round((just + ok * .5 - S.stray * .5) / tot * 100)), rk = dead ? 0 : S.one ? 3 /* PERFECTは、一発勝負を最後まで外さずに突破した印 */ : pt >= 85 ? 2 : pt >= 70 ? 1 : 0, old = D.best[s.id] || { pt: -1, rk: -1 }, nw = pt > old.pt;
  const first = !dead && rk >= 1 && !passed(s), ix = STAGES.indexOf(s), nxt = STAGES[ix + 1]; if (!dead) D.best[s.id] = { pt: Math.max(pt, old.pt), rk: Math.max(rk, old.rk) }; if (S.one && !dead) D.best[s.id].one = 1; else if (old.one) D.best[s.id].one = 1; store.save();
  const one = S.one, strayN = S.stray, why = S.why; hush(); S = null; mode = 'result'; A.stop(.3); $('stop').hidden = true; show('result'); const root = $('result'); root.style.setProperty('--sc', s.color); root.style.setProperty('--si', s.ink); root.dataset.rk = rk; epi = { id: s.id, base: s.base, rk, t: performance.now() };
  $('rname').textContent = s.name + (one ? '　一発勝負' : ''); $('rsay').textContent = dead ? why || '一回でも外すか、余計に押したら、そこまで。' : s.say[RKEY[rk]]; $('rpt').textContent = pt; $('rnew').hidden = !nw || dead || old.pt < 0; $('stamp').textContent = RANK[rk];
  $('rn').innerHTML = [['ぴったり', just], ['少しずれ', ok], ['外した', tot - just - ok], ['余計な手', strayN]].map(([a, n]) => `<div><dt>${a}</dt><dd>${n}</dd></div>`).join('');
  const bins = Array(19).fill(0); es.forEach(e => { const i = Math.round(e / 10) + 9; if (i >= 0 && i < 19) bins[i]++; }); const mx = Math.max(1, ...bins); $('hist').innerHTML = bins.map((n, i) => `<i class="${Math.abs(i - 9) <= 4 ? 'j' : ''}" style="height:${n / mx * 100}%"></i>`).join('');
  $('rtip').textContent = es.length < 5 ? '' : Math.abs(mean) < 8 ? 'かたよりなし。あとは一打ずつの正確さです。' : `だいたい${Math.abs(mean).toFixed(0)}ミリ秒${mean < 0 ? '早い' : '遅い'}。${mean < 0 ? '少し待つと合います。' : '少し早く出ると合います。'}`;
  const fx = es.length >= 8 && Math.abs(mean) >= 12; $('fix').hidden = !fx; $('fix').textContent = `${Math.abs(mean).toFixed(0)}ミリ秒のずれを直してもう一回`; $('fix').onclick = () => { setOff(Math.round(D.off + mean)); begin(cur, one ? 1 : 0); };
  pick = first && nxt && unlocked(nxt) ? ix + 1 : ix; const go = nxt && unlocked(nxt) && !(rk < 1 && !dead); $('next').hidden = !go; $('again').classList.toggle('big', !go); $('next').onclick = () => { pick = ix + 1; playPick(); };
  $('rgo').textContent = first && !(nxt && !unlocked(nxt)) ? !nxt ? '全ワールド、合格です。' : isMix(s) ? `ワールド${Math.floor(ix / 5) + 2}が、${ix >= 24 ? '現れ' : '開き'}ました。` : `次の「${nxt.name}」が開きました。` : nxt && !unlocked(nxt) ? passed(s) && gate(ix + 1) ? `次へ進むには、GREAT以上があと${gate(ix + 1).need - gate(ix + 1).got}ステージ必要です。` : '70点以上で、次のステージが開きます。' : rk === 2 && D.best[s.id].rk < 3 ? just + ok === tot && !strayN ? '外したところなし。「一発勝負」で同じようにできれば、PERFECTです。' : '「一発勝負」を突破すると、PERFECTになります。' : '';
  $('again').textContent = (one ? '一発勝負を' : '') + (rk ? 'もう一回' : 'やり直す'); $('again').dataset.one = one ? 1 : ''; root.classList.remove('in'); void root.offsetWidth; root.classList.add('in'); setTimeout(() => mode === 'result' && A.sfx(['j_bad', 'j_ok', 'j_great', 'j_great'][rk]), 250); drawMenu();
}
/* ---------- 一覧 ---------- */
// 1から順に一本道。合格するまで次は開かない（前に合格したところは、いつでも遊べる）
const passed = s => (D.best[s.id] || {}).rk >= 1 || (D.best[{ kappa: 'clock', hanko: 'mix8', kitsu: 'mix9', mogu: 'mix10' }[s.id]] || {}).rk >= 1, /* 入れ替える前に先へ進んだ人は、足止めしない */ front = () => { const i = STAGES.findIndex(s => !passed(s)); return i < 0 ? STAGES.length - 1 : i; }, GATE = 74, /* リミックス15の番号。ここから先は、それまでのステージの75%でGREAT以上が要る */ gate = i => { if (i < GATE) return null; const n = i === GATE ? GATE : GATE + 1, need = Math.ceil(n * .75), got = STAGES.slice(0, n).filter(s => { const r = D.best[s.id]; return r && (r.rk >= 2 || r.pt >= 85); }).length; return got >= need ? null : { need, got, n }; },
  unlocked = s => { if (passed(s)) return true; const i = STAGES.indexOf(s); return i <= front() && !gate(i); }, shown = i => { const k = Math.floor(i / 5) * 5; return i < 25 || k <= front() || passed(STAGES[k]); }, /* ワールド6からは、前のリミックスに合格すると現れる */ no = i => `${Math.floor(i / 5) + 1}-${i % 5 + 1}`;
const isMix = s => s.id.startsWith('mix'), TB = { zou: 19.1, yomaw: 20.1, hachi: 29.1, rinsho: 33.1, mix15: 346, shiso: 25.9, bossa: 33.1, oumu: 18.1, hata: 17.1, mix14: 201, flam: 18.6, swan: 14.2, tsuri: 19.1, fune: 18.5, awao: 18.1, yado: 16.6, raku: 14.1, kang: 25.5, mix11: 209, mix12: 201, mix13: 209, hanko: 18.05, kitsu: 18.1, mogu: 18.7, kai: 18.4, mochi: 17.5, whale: 13.4, hyaku: 18.6, mix: 201, tako: 17.2, ashika: 22.7, kappa: 18.95, clock: 32.3, jizo: 20, mix2: 201, sento: 18.6, tokoro: 18.7, yuki: 18.2, bijutsu: 17.2, mix3: 201, kaba: 17.2, maki: 17.85, yagi: 18.8, panda: 18.9, mix4: 201, dango: 16.6, kingyo: 18.12, hiyoko: 20.6, tapza: 18.1, mix5: 201, mix6: 201, mix7: 201, mix8: 201, mix9: 201, mix10: 289, ahiru: 18.1, rakko: 22.1, hebi: 19.1, shishi: 18.1, fugu: 17.8, hamu: 18.2, roket: 18.7, kani: 18.1, ninja: 16.8, daruma: 18.3, yaki: 21.6, kame: 19.05, bou: 19, tanuki: 21.1 };
// 一覧は縦の列が1ワールド。下から1つめ、2つめと上がっていき、一番上がそのワールドのリミックス
let pick = -1;
function drawMenu() { for (const b of Object.values(D.best)) { if (b.rk === 1 && b.pt >= 85) b.rk = 2; if (b.one) b.rk = 3; } // GREATは85点から。前の記録も引き上げる
  if (pick < 0 || !unlocked(STAGES[pick])) { pick = STAGES.findIndex(s => unlocked(s) && !((D.best[s.id] || {}).rk >= 1)); if (pick < 0) { pick = STAGES.length - 1; while (pick && !unlocked(STAGES[pick])) pick--; } }
  let h = ''; for (let g = 0; g < STAGES.length && shown(g); g += 5) h += `<li${STAGES.length - g < 5 ? ' class="part"' : ''}>` + STAGES.slice(g, g + 5).map((s, k) => { const i = g + k, b = D.best[s.id], u = unlocked(s); return `<button id="st-${s.id}" data-i="${i}" class="${isMix(s) ? 'mix' : ''}${u ? '' : ' lock'}${b && b.rk === 3 ? ' rainbow' : b && b.rk === 2 ? ' gold' : ''}" style="--sc:${s.color}" aria-label="${no(i)} ${s.name}${u ? b && b.rk >= 0 ? '、' + RANK[b.rk] : '' : '、まだ開いていません'}"><canvas width="240" height="240" data-c="${i}" aria-hidden="true"></canvas></button>`; }).reverse().join('') + '</li>';
  $('list').innerHTML = h; $('menu').style.setProperty('--n', Math.min(6, $('list').children.length)); document.querySelectorAll('#list canvas').forEach(k => thumb(k, +k.dataset.c)); choose(pick);
}
function choose(i) {
  const li = $('st-' + STAGES[i].id); if (li) { const l = $('list'), q = li.parentElement; if (l.scrollWidth > l.clientWidth + 4) l.scrollTo({ left: q.offsetLeft - l.clientWidth / 2 + q.offsetWidth / 2, behavior: mode === 'menu' ? 'smooth' : 'auto' }); }
  pick = i; const s = STAGES[i], b = D.best[s.id], u = unlocked(s); document.querySelectorAll('#list button').forEach(e => { const on = +e.dataset.i === i; e.classList.toggle('on', on); e.tabIndex = on ? 0 : -1; });
  const p = $('info'); p.style.setProperty('--sc', s.color); p.style.setProperty('--si', s.ink); $('inm').textContent = s.name; $('ino').textContent = no(i); $('isb').textContent = u ? s.sub : gate(i) && i <= front() + 1 ? `GREAT以上が、あと${gate(i).need - gate(i).got}ステージ必要です（${gate(i).n}のうち${gate(i).need}、いま${gate(i).got}）` : i === front() + 1 ? `「${STAGES[i - 1].name}」に合格すると開きます` : 'ワールド1から順に開きます'; $('ibp').textContent = b && b.rk >= 0 ? `${b.rk >= 2 ? RANK[b.rk] + '　' : ''}${b.pt}点${b.rk < 1 ? '　次が開くまであと' + Math.max(1, 70 - b.pt) + '点' : ''}${b.rk === 2 ? '　一発勝負を突破するとPERFECT' : ''}` : u ? 'まだ遊んでいません' : ''; $('go').hidden = !u; $('gp').hidden = !(u && s.prac && D.seen[s.id]); $('g1').hidden = !(b && b.rk >= 2); thumb($('ipic'), i);
}
function thumb(k, i) { // 小さい絵は主役に寄せる
  const main = c, s = STAGES[i], x = expand(s.ev.map(e => ({ ...e }))), W = k.width, HH = k.height, tile = W === HH, b = TB[s.id] ?? TB[s.base] ?? 18, [fx, fy, z] = tile ? FOC[s.id] || FOC[s.base] || [0, 60, .42] : isMix(s) ? [0, 0, .54] : [0, 65, .62]; c = k.getContext('2d'); c.lineJoin = c.lineCap = 'round';
  x.notes.forEach(n => { if (n.b < b) { n.st = 2; if (n.b2) n.st2 = 2; n.done = n.b; } }); const Z = { ...x, id: s.id, b, end: s.end, press: -99, rel: -99, marks: [], pounds: x.cues.filter(q => q.s === 'pound').map(q => q.b), vx: Math.max(360, W / 2 / z + Math.abs(fx)), vy: Math.max(300, HH / 2 / z + Math.abs(fy)) }; c.setTransform(z, 0, 0, z, W / 2 - fx * z, HH / 2 - fy * z); Scenes[{ mix: 'joya', mix2: 'hinode', mix3: 'yukifin', mix4: 'matsuri', mix5: 'daien', mix6: 'fin6', mix7: 'fin7', mix8: 'fin8', mix9: 'fin9', mix10: 'fin10', mix11: 'fin11', mix12: 'fin12', mix13: 'fin13', mix14: 'fin14', mix15: 'fin15' }[s.id] || s.scene].draw(Z); if (s.tint) shade(Z, s.tint);
  if (!unlocked(s)) { c.setTransform(1, 0, 0, 1, W / 2, HH / 2); c.fillStyle = 'rgba(20,16,30,.78)'; c.fillRect(-W, -HH, W * 2, HH * 2); c.beginPath(); c.arc(0, -14, 24, Math.PI, 0); c.strokeStyle = '#fff3dc'; c.lineWidth = 12; c.stroke(); R(-38, -14, 76, 60, '#fff3dc', null, 0, 10); O(0, 12, 8, 8, INK, null); R(-4, 12, 8, 18, INK, null); } c = main; }
const FOC = { zou: [0, 130, .6], yomaw: [0, 90, .56], hachi: [-20, 60, .56], rinsho: [0, 90, .56], mix15: [0, 110, .6], shiso: [30, 70, .56], bossa: [0, 110, .6], oumu: [0, 60, .6], hata: [0, 120, .56], mix14: [0, 110, .6], flam: [40, 60, .56], swan: [40, 100, .6], tsuri: [20, 90, .62], fune: [70, 120, .56], awao: [70, 130, .66], yado: [50, 130, .64], raku: [10, 110, .58], kang: [0, 80, .62], mix11: [0, 110, .6], mix12: [0, 110, .6], mix13: [0, 110, .6], hanko: [0, 60, .58], kitsu: [20, 90, .58], mogu: [30, 90, .56], clock: [0, 40, .62], kai: [60, 120, .62], mochi: [-60, 110, .62], whale: [130, 90, .62], hyaku: [140, 150, .65], mix: [10, 20, .6], tako: [-90, 70, .62], ashika: [10, 130, .8], kappa: [140, 110, .72], jizo: [-110, 160, .68], mix2: [0, 40, .55], sento: [204, 110, .8], tokoro: [10, 90, .8], yuki: [-70, 0, .62], bijutsu: [-120, 150, .75], mix3: [0, 90, .62], kaba: [-200, 120, .75], maki: [-30, 120, .75], yagi: [10, 110, .8], panda: [190, 130, .75], mix4: [0, 90, .62], dango: [150, 110, .72], kingyo: [0, 160, .72], hiyoko: [50, 170, .72], tapza: [170, 120, .75], mix5: [0, 130, .6], mix6: [0, 110, .6], mix7: [0, 110, .6], mix8: [0, 110, .6], mix9: [0, 110, .6], mix10: [0, 110, .5], ahiru: [0, 80, .6], rakko: [40, 110, .62], hebi: [0, 60, .56], shishi: [0, 80, .55], fugu: [0, 60, .6], hamu: [0, 80, .6], roket: [40, 40, .5], kani: [0, 60, .62], ninja: [0, 90, .62], daruma: [0, 100, .62], yaki: [40, 90, .62], kame: [0, 60, .55], bou: [60, 60, .5], tanuki: [0, 90, .62] };
async function menu() { hush(); loadTok = null; A.hold = false; S = null; mode = 'menu'; $('stop').hidden = $('pbox').hidden = true; drawMenu(); show('menu'); choose(pick); if (A.ctx) { A.stop(.2); await bgm(); } }
async function bgm() { try { await A.load('title'); if (mode !== 'menu' && mode !== 'title') return; titleT0 = A.ctx.currentTime + .1; A.song('title', titleT0, AMAP.loops.title, .4); } catch {} }
const playPick = async how => { const s = STAGES[pick]; if (!unlocked(s)) return; if (moved) { moved = false; await A.renew(); } await A.init(); if ((D.base || {})[D.dev] == null) { await calOpen(); calNext = () => playPick(how); $('calr').textContent = '遊ぶ前に、音の遅れを合わせます。8回以上たたいてください。'; $('calx').textContent = '合わせずに遊ぶ'; return; } // 端末の遅れを知らないまま始めない
 A.sfx('go'); if (how === 1) enter(s, true); else if (how === 2) begin(cur = s, true); else enter(s, !D.seen[s.id]); };
$('list').onclick = async e => { const t = e.target.closest('button'); if (!t) return; const i = +t.dataset.i; if (i === pick) return playPick(); await A.init(); A.sfx('ui'); choose(i); };
$('go').onclick = () => playPick(); $('gp').onclick = () => playPick(1); $('g1').onclick = () => playPick(2);
$('list').onkeydown = e => { const d = { ArrowUp: 1, ArrowDown: -1, ArrowRight: 5, ArrowLeft: -5 }[e.code]; if (!d) return; e.preventDefault(); const n = pick + d; if (n >= 25 && n < STAGES.length && !shown(n)) return; if (n < 0 || n >= STAGES.length || Math.abs(d) === 1 && Math.floor(n / 5) !== Math.floor(pick / 5)) return; choose(n); $('st-' + STAGES[n].id).focus(); if (A.ctx) A.sfx('ui'); };
$('play').onclick = async () => { $('play').disabled = true; $('play').textContent = '読み込み中'; try { await A.init(); await A.load('sfx'); A.sfx('go'); await menu(); } catch (e) { $('tmsg').textContent = '音を読み込めませんでした。再読み込みしてみてください。'; } $('play').disabled = false; $('play').textContent = 'はじめる'; };
$('again').onclick = () => begin(cur, $('again').dataset.one ? 1 : 0); /* 一発勝負のやり直しは、一発勝負のまま */ $('back').onclick = menu; $('skip').onclick = () => { const s = S && S.stage; if (s) { D.seen[s.id] = 1; store.save(); begin(s); } };
/* ---------- 一時停止 ---------- */
function pause() { down.clear(); if (!S || S.paused || S.over || mode !== 'play') return; S.paused = true; if (S.hold) { S.hold.h && S.hold.h.stop(); } A.ctx.suspend(); /* 再開時は長押しの前から */ $('pause').hidden = false; $('resume').focus(); }
$('stop').onclick = pause; $('resume').onclick = async () => { $('pause').hidden = true; if (S && !S.prac) { for (const q of S.cues) if (q.h && q.b > S.b - 4) q.h.stop(); for (const n of S.notes) if (n.q && n.b > S.b - 1) cut(n); } await A.ctx.resume(); A.reset(); if (!S) return;
  if (!S.prac) { let p = S.b - 5; if (S.hold) { const n = S.hold; p = Math.min(p, n.b - 2); n.st = undefined; n.done = undefined; S.hold = null; S.errs.pop(); } p = Math.max(0, p); const w = A.ctx.currentTime + .25; A.song(S.id, w, 0, .25, S.tp.t(p)); S.t0 = w - S.tp.t(p); S.ci = S.cues.findIndex(q => q.b >= p); if (S.ci < 0) S.ci = S.cues.length; S.press = S.rel = -99; S.marks = []; S.b = p; S.lb = S.slip = undefined; for (const n of S.notes) if (n.b >= p) n.q = n.q2 = 0; }
  S.paused = false; };
$('retry').onclick = async () => { $('pause').hidden = true; await A.ctx.resume(); A.reset(); const s = S.stage, p = S.prac; hush(); S = null; p ? explain(s, p.i) : begin(s); }; $('quit').onclick = async () => { $('pause').hidden = true; await A.ctx.resume(); A.reset(); menu(); };
document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); if (document.hidden && A.ctx && !S) A.ctx.suspend(); else if (A.ctx && !(S && S.paused)) A.ctx.resume(); }); addEventListener('blur', pause);
/* ---------- 入力 ---------- */
 const isKey = e => e.code === 'Space' || e.code === 'Enter' || /^(Key[A-Z]|Arrow)/.test(e.code);
addEventListener('keydown', e => { if (e.code === 'Escape') { if (S) S.paused ? $('resume').click() : pause(); return; } if (mode === 'cal' && isKey(e) && !e.repeat && !e.target.closest('input,#cal button')) { e.preventDefault(); calTap(e.timeStamp); return; } if (mode !== 'play' || !S || S.paused || !isKey(e) || e.ctrlKey || e.metaKey) return; e.preventDefault(); if (e.repeat || down.has(e.code)) return; down.add(e.code); press(e.timeStamp, e.code); });
addEventListener('keyup', e => { if (down.delete(e.code)) lift(e.timeStamp, e.code); if (mode === 'play' && S && !S.paused && isKey(e)) e.preventDefault(); });
cv.addEventListener('pointerdown', e => { if (mode !== 'play' || e.button) return; e.preventDefault(); if (document.activeElement) document.activeElement.blur(); down.add('p' + e.pointerId); press(e.timeStamp, 'p' + e.pointerId); });
// 長押しは、押した指が離れたときだけ終わる。端末が操作を取り消しただけ（pointercancel）なら、指が画面から離れるまで待つ
const lift = (ts, id) => { if (S && S.hold && (S.holdId === id || !down.size)) release(ts); };
addEventListener('pointerup', e => { const id = 'p' + e.pointerId; if (down.delete(id)) lift(e.timeStamp, id); });
addEventListener('pointercancel', e => { if (e.pointerType === 'touch') return; const id = 'p' + e.pointerId; if (down.delete(id)) lift(e.timeStamp, id); });
addEventListener('touchcancel', () => { if (S && S.hold) S.lost = S.hold; for (const k of [...down]) if (k[0] === 'p') down.delete(k); }); // 端末の都合で触れなくなったときは、最後まで押していたことにする
for (const t of ['touchend']) addEventListener(t, e => { if (e.touches.length) return; let had = 0; for (const k of [...down]) if (k[0] === 'p' && down.delete(k)) had = 1; if (had && S && S.hold) release(e.timeStamp); });
addEventListener('contextmenu', e => { if (mode === 'play') e.preventDefault(); }); addEventListener('touchstart', e => { if (e.target === cv) e.preventDefault(); }, { passive: false });
/* ---------- 音ズレ調整 ---------- */
let cal = null; const CS = .6;
let calNext = null;
async function calOpen() { calNext = null; $('calx').textContent = 'これでよし'; await A.init(); await A.load('sfx'); A.stop(); A.hold = false; mode = 'cal'; show('cal'); $('off').value = D.off; $('offv').textContent = D.off + ' ミリ秒'; $('vol').value = D.vol * 100; $('gz').checked = D.gauge; cal = { t0: A.ctx.currentTime + .4, i: 0, e: [] }; $('calr').textContent = '音に合わせて、8回以上たたいてください。'; }
setInterval(() => { if (mode !== 'cal' || !cal) return; while (cal.t0 + cal.i * CS < A.ctx.currentTime + .2) { A.sfx(cal.i % 4 ? 'tock' : 'tick', cal.t0 + cal.i * CS); cal.i++; } }, 50);
function calTap(ts) { if (A.fix == null) keep(); const t = A.heard(ts) - cal.t0, e = (t - Math.floor((t + .15) / CS) * CS) * 1000; $('pad').animate([{ transform: 'scale(.95)' }, { transform: 'none' }], 120); cal.e.push(e); if (cal.e.length > 24) cal.e.shift(); if (cal.e.length < 8) { $('calr').textContent = `あと${8 - cal.e.length}回`; return; } const a = [...cal.e].sort((x, y) => x - y), m = Math.round(a[a.length >> 1]), sd = a[Math.floor(a.length * .8)] - a[Math.floor(a.length * .2)]; if (sd > 90) { $('calr').textContent = 'ばらつきが大きめです。続けてたたくと落ち着きます。'; return; } setOff(m); cal.ok = 1; $('calx').textContent = calNext ? 'これで遊ぶ' : 'これでよし'; $('calr').textContent = `ずれは${m}ミリ秒。ボタンの光と音が重なっていれば、合っています。`; }
const setOff = v => { D.off = Math.max(-200, Math.min(450, v)); D.offs[D.dev] = D.off; $('off').value = D.off; $('offv').textContent = D.off + ' ミリ秒'; store.save(); };
$('pad').addEventListener('pointerdown', e => { e.preventDefault(); calTap(e.timeStamp); }); $('off').oninput = e => { if (A.fix == null) keep(); setOff(+e.target.value); }; $('vol').oninput = e => { D.vol = A.vol = e.target.value / 100; A.out.gain.value = D.vol; store.save(); }; $('gz').onchange = e => { D.gauge = e.target.checked; store.save(); };
const DEV = ['スピーカー・有線', 'ワイヤレス'];
// 耳までの遅れ＝base（基準）＋off（補正）。2つは必ず1組で覚え、baseは一度決めたら変えない
function keep() { A.fix = A.lat; D.base = { ...D.base, [D.dev]: A.fix }; store.save(); }
function setDev(i) { D.dev = i; A.fix = (D.base || {})[i] ?? null; A.ls = []; const v = D.offs[i], nw = v == null; setOff(nw ? 0 : v); if (nw) D.offs[i] = null; store.save(); devUI(); return nw; } // 補正は出口ごとに別々に覚える
function devUI() { $('dev').textContent = D.dev ? 'ワイヤレス' : 'スピーカー'; $('dev').setAttribute('aria-label', '音の出口：' + DEV[D.dev] + '。押すと切り替え'); document.querySelectorAll('[name=dv]').forEach(e => e.checked = +e.value === D.dev); $('snd').value = D.snd; }
// 出口を切り替えたら、音の装置ごと作り直して、必ず合わせ直す（前に合わせてあれば、そのまま閉じてもよい）
$('dev').onclick = async () => { const nw = setDev(1 - D.dev); await A.renew(); await calOpen(); if (!nw && A.fix != null) { $('calr').textContent = '切り替えました。8回たたくと、いまの音に合わせ直します。'; $('calx').textContent = '前の設定のまま'; } };
let moved = false; try { navigator.mediaDevices.addEventListener('devicechange', () => { moved = true; }); } catch {} /* イヤホンの抜き差し */
 document.querySelectorAll('[name=dv]').forEach(e => e.onchange = () => { setDev(+e.value); if (cal) { cal.e = []; cal.ok = 0; } $('calr').textContent = 'この音で、8回以上たたいてください。'; }); $('snd').onchange = e => { D.snd = e.target.value; store.save(); }; devUI();
$('calx').onclick = () => { D.fit = { ...D.fit, [D.dev]: 1 }; if (A.fix == null) keep(); store.save(); const f = calNext; calNext = null; if (f) { cal = null; f(); } else menu(); }; document.querySelectorAll('.tocal').forEach(b => b.onclick = calOpen);
document.querySelectorAll('.tocred').forEach(b => b.onclick = () => { mode = 'cred'; show('cred'); }); $('credx').onclick = menu;
/* 動作確認用 */
window.__game = { explain, get calT0() { return cal && cal.t0; }, toMove() { A.stop(.2); pick = -1; cal = null; mode = 'move'; show('move'); }, A, D, STAGES, get S() { return S; }, press, release, begin, start, finish, enter, menu, practice, show, get mode() { return mode; }, set b(v) { S.t0 = A.ctx.currentTime - S.tp.t(v); }, err: d => press(performance.now() + d) };
show('title'); drawMenu(); frame(); document.fonts && document.fonts.load("34px 'RocknRoll One'", '最終月見台').then(() => drawMenu()).catch(() => {});
}
