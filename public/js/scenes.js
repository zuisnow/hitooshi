// 絵。中心が(0,0)、横±360・縦±300は必ず見える。その外は背景だけが広がる
let c; const INK = '#2b1d2f', SKIN = '#ffd9b5';
const cache = new Map(), P2 = s => { let p = cache.get(s); if (!p) { if (cache.size > 900) cache.clear(); cache.set(s, p = new Path2D(s)); } return p; };
const P = (s, f, st = INK, w = 5) => { const p = P2(s); if (f) { c.fillStyle = f; c.fill(p); } if (st) { c.strokeStyle = st; c.lineWidth = w; c.stroke(p); } };
const O = (x, y, rx, ry, f, st = INK, w = 5, r = 0) => { c.beginPath(); c.ellipse(x, y, Math.max(0, rx), Math.max(0, ry), r, 0, 7); if (f) { c.fillStyle = f; c.fill(); } if (st) { c.strokeStyle = st; c.lineWidth = w; c.stroke(); } };
const R = (x, y, w, h, f, st, lw = 5, r = 0) => { c.beginPath(); c.roundRect(x, y, w, h, r); if (f) { c.fillStyle = f; c.fill(); } if (st) { c.strokeStyle = st; c.lineWidth = lw; c.stroke(); } };
const L = (pts, st = INK, w = 5) => { c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.strokeStyle = st; c.lineWidth = w; c.stroke(); };
const Q = (a, k, b, st, w) => { c.beginPath(); c.moveTo(...a); c.quadraticCurveTo(...k, ...b); c.strokeStyle = st; c.lineWidth = w; c.stroke(); };
const limb = (a, k, b, col, w = 14) => { Q(a, k, b, INK, w + 9); Q(a, k, b, col, w); };
const G = (x, y, r, sx, sy, f) => { c.save(); c.translate(x, y); if (r) c.rotate(r); c.scale(sx, sy); f(); c.restore(); };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), ez = x => 1 - (1 - clamp(x)) ** 3, mix = (a, b, t) => a + (b - a) * t;
const fr = b => ((b % 1) + 1) % 1, bop = (b, k = 5) => Math.exp(-fr(b) * k), rnd = i => { const x = Math.sin(i * 127.1 + 11.7) * 43758.5; return x - Math.floor(x); };
// 拍で潰れて、ぷるんと戻る
const jel = (t, a = .13, k = 5, w = 13) => t < 0 ? 0 : a * Math.exp(-t * k) * Math.cos(t * w), beat = (b, a = .1) => jel(fr(b), a);
const SQ = (x, y, k, f, r = 0) => G(x, y, r, 1 + k, 1 - k, f);
const back = t => { t = clamp(t); return 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2; };
const last = (S, f) => { let r = null; for (const n of S.notes) { if (f && !f(n)) continue; if (n.done != null && (!r || n.done > r.done)) r = n; } return r; };
const since = (S, n) => n && n.done != null && S.b > n.done - .05 ? S.b - n.done : 99;
const dots = (vx, y0, y1, col, s = 46, r = 6) => { for (let y = y0, j = 0; y < y1; y += s * .8, j++) for (let x = -Math.ceil(vx / s) * s + (j % 2) * s / 2; x < vx; x += s) O(x, y, r, r, col, null); };
const rays = (x, y, n, r0, r1, col, w = 8, a0 = 0, a1 = 6.283) => { for (let i = 0; i < n; i++) { const a = a0 + (a1 - a0) * i / n; L([[x + Math.cos(a) * r0, y + Math.sin(a) * r0], [x + Math.cos(a) * r1, y + Math.sin(a) * r1]], col, w); } };
const drop = (x, y, s) => G(x, y, 0, s, s, () => P('M0 -16Q14 4 0 10Q-14 4 0 -16Z', '#8fdcf5', INK, 4));
/* 顔。目は離れて低め、口は小さく。気分だけが大きく変わる */
function F(m, e = 20, s = 1, x = 0, y = 0, cheek = '#ff9c94') {
  G(x, y, 0, s, s, () => {
    if (cheek) { O(-e - 13, 13, 8.5, 5.5, cheek, null); O(e + 13, 13, 8.5, 5.5, cheek, null); }
    const arc = (q, u) => P(`M${q - 8} ${u ? -3 : 3}Q${q} ${u ? 7 : -9} ${q + 8} ${u ? -3 : 3}`, null, INK, 5);
    if (m === 'ok') { arc(-e); arc(e); P('M-12 10Q0 7 12 10Q10 28 0 28Q-10 28 -12 10Z', '#d23c3c', INK, 4.5); }
    else if (m === 'ng') { O(-e, -2, 13, 14, '#fff', INK, 4.5); O(e, -2, 13, 14, '#fff', INK, 4.5); O(-e, -2, 2.6, 2.6, INK, null); O(e, -2, 2.6, 2.6, INK, null); P('M-15 22q5 -9 10 0q5 9 10 0q5 -9 10 0', null, INK, 4.5); }
    else if (m === 'x') { for (const q of [-e, e]) { L([[q - 7, -7], [q + 7, 7]], INK, 5); L([[q + 7, -7], [q - 7, 7]], INK, 5); } O(0, 20, 6, 7, '#d23c3c', INK, 4); }
    else if (m === 'zz') { arc(-e, 1); arc(e, 1); O(2, 20, 8, 7, '#d23c3c', INK, 4); }
    else if (m === 'sing') { arc(-e, 1); arc(e, 1); O(0, 20, 9, 11, '#d23c3c', INK, 4.5); }
    else if (m === 'sly') { L([[-e - 8, -2], [-e + 8, -2]], INK, 6); L([[e - 8, -2], [e + 8, -2]], INK, 6); O(-e + 3, 1, 4, 4, INK, null); O(e + 3, 1, 4, 4, INK, null); L([[-6, 17], [8, 15]], INK, 4.5); }
    else { O(-e, 0, 4.6, 6.4, INK, null); O(e, 0, 4.6, 6.4, INK, null); if (m === 'puff') O(0, 15, 4, 4, INK, null); else L([[-5, 15], [5, 15]], INK, 4.5); }
  });
}
/* ---------- 登場するものたち（足もとが原点） ---------- */
const feet = (st, w, h, col, shoe = INK) => { for (const s of [-1, 1]) { const lift = Math.max(0, st * s) * 15, dx = s * w + st * s * 11; limb([s * w * .8, -h], [s * w, -h / 2], [dx, -7 - lift], col, 10); P(`M${dx - 9} ${-lift}Q${dx - 11} ${-15 - lift} ${dx + 3} ${-15 - lift}Q${dx + 20} ${-12 - lift} ${dx + 20} ${-lift}Z`, shoe, INK, 3); } };
const Who = {
  man(st, m) { // くたびれた会社員。四角い
    feet(st, 13, 26, '#3a4470'); P('M-31 -20L-27 -78L27 -78L31 -20Z', '#5468ad'); P('M-9 -78L0 -58L9 -78Z', '#fff', INK, 3); G(0, -64, st * .5, 1, 1, () => P('M-4 0L4 0L8 24L0 33L-8 24Z', '#ef4a3d', INK, 3.5));
    G(28, -66, st * -.7, 1, 1, () => { limb([0, 0], [6, 14], [4, 30], '#5468ad', 11); R(-19, 32, 46, 33, '#b8713a', INK, 5, 6); L([[-19, 46], [27, 46]], INK, 3); }); limb([-26, -68], [-40, -54], [-36 + st * 8, -40], '#5468ad', 11);
    G(0, -74, st * .05, 1, 1, () => { R(-48, -90, 96, 92, SKIN, INK, 5.5, 24); P('M-50 -52Q-56 -104 -8 -104Q58 -108 50 -52Q44 -70 14 -76Q-30 -72 -50 -52Z', '#2f2740'); L([[-14, -100], [-6, -78]], '#5a4d70', 4); F(m, 19, 1, 4, -38); if (!m) { L([[-24, -26], [-14, -24]], '#d59a78', 3.5); L([[22, -24], [32, -26]], '#d59a78', 3.5); } });
  },
  kid(st, m) { // 塾帰り。帽子が大きい
    feet(st, 10, 18, SKIN, '#ef4a3d'); G(-22, -36, st * .15, 1, 1, () => R(-25, -22, 34, 42, '#ef4a3d', INK, 5, 11)); P('M-24 -12Q-28 -52 0 -54Q28 -52 24 -12Z', '#4fc3d9'); limb([20, -40], [34, -36], [36, -24 - st * 14], '#4fc3d9', 9);
    G(2, -50, -st * .06, 1, 1, () => { O(0, -36, 45, 41, SKIN); F(m, 18, .98, 4, -28); P('M-47 -42Q-46 -86 2 -86Q48 -84 47 -44Q0 -56 -47 -42Z', '#ffcf33'); P('M20 -52Q62 -60 72 -40Q50 -34 24 -40Z', '#f2b51d'); O(2, -87, 6, 5, '#f2b51d', INK, 4); });
  },
  gran(st, m) { // あの、ばあさん。おだんごのほうが目立つ
    P('M-34 0Q-40 -56 0 -60Q40 -56 34 0Z', '#a066c4'); P('M-37 -28Q0 -20 37 -28L36 -13Q0 -5 -36 -13Z', '#ffd76a'); limb([26, -42], [40, -44], [46 + st * 7, -44], '#a066c4', 11); limb([46 + st * 7, -56], [48 + st * 7, -30], [50 + st * 9, -2], '#c98d4f', 4);
    G(6, -54, .08 + st * .04, 1, 1, () => Head.gran(m));
  },
  dash(st, m) { // 食パンみたいな柴犬。走ると足がぐるぐる
    if (Math.abs(st) > .2) { for (const x of [-26, 26]) { O(x, -13, 21, 14, '#f0a95a', INK, 4); Q([x - 13, -13], [x + st * 9, -26], [x + 12, -10], INK, 4); Q([x + 8, -5], [x - 6, -4], [x - 7, -15], INK, 4); } } else for (const x of [-32, -14, 16, 34]) R(x - 7, -24, 14, 24, '#f0a95a', INK, 5, 6);
    G(-50, -62, -.3 + st * .4, 1, 1, () => P('M0 12Q-32 6 -24 -20Q-8 -30 2 -14Q-8 -14 -8 -6Q0 -4 10 2Z', '#f0a95a')); P('M-56 -26Q-62 -78 -20 -78L26 -78Q56 -72 52 -26Q0 -12 -56 -26Z', '#f0a95a'); P('M-40 -24Q0 -14 38 -25Q34 -44 0 -44Q-36 -44 -40 -24Z', '#fff4e0', null);
    G(38, -74, -st * .08, 1, 1, () => { P('M-36 -20L-34 -56L-8 -38Z', '#f0a95a'); P('M36 -20L34 -56L8 -38Z', '#f0a95a'); O(0, -6, 43, 37, '#f0a95a'); O(0, 8, 28, 20, '#fff4e0', null); O(-19, -26, 6, 4, '#fff4e0', null); O(19, -26, 6, 4, '#fff4e0', null); if (m === 'ng' || m === 'ok') F(m, 18, .95, 0, -6, null); else { O(-18, -8, 4.6, 6, INK, null); O(18, -8, 4.6, 6, INK, null); P('M-9 13Q-4 19 0 13Q4 19 9 13', null, INK, 4); } O(0, 5, 7, 5, INK, null); if (m === 'ok') P('M-4 22Q0 40 7 22', '#ff8f8f', INK, 3.5); }); P('M12 -48Q36 -36 64 -46', null, INK, 15); P('M12 -48Q36 -36 64 -46', null, '#ef4a3d', 7);
  },
  chief(p, m) { // 駅長。指さし確認が生きがい
    P('M-36 0L-32 -66Q0 -78 32 -66L36 0Z', '#2f6fb3'); for (const y of [-50, -32, -14]) O(0, y, 4.5, 4.5, '#ffd76a', INK, 3); limb([30, -58], [44, -46], [38, -28], '#2f6fb3', 13); O(38, -24, 10, 10, '#fff', INK, 4.5);
    const a = mix(-.95, .5, p); G(-28, -58, a, 1, 1, () => { limb([0, 0], [-20, 2], [-42, 0], '#2f6fb3', 14); O(-50, 0, 12, 11, '#fff', INK, 4.5); if (p > .4) R(-80, -6, 26, 11, '#fff', INK, 4.5, 6); });
    G(0, -64, 0, 1, 1, () => { O(0, -34, 47, 43, SKIN); F(m, 19, 1, -4, -28); if (m !== 'ng') P('M-22 -12Q-10 -22 -4 -14Q2 -22 14 -12Q4 -6 -4 -9Q-12 -6 -22 -12Z', '#7a4a33', INK, 3); P('M-52 -46L-46 -88Q0 -104 46 -88L52 -46Q0 -60 -52 -46Z', '#2f6fb3'); P('M-54 -48Q0 -66 54 -48L42 -36Q-8 -52 -58 -32Z', INK, null); O(0, -74, 9, 9, '#ffd76a', INK, 4); });
  },
  oni(m, arm) { // 鬼。体より顔が大きい
    for (const s of [-1, 1]) limb([s * 20, -26], [s * 26, -16], [s * 28, -6], '#f0503f', 20); P('M-46 -22Q-56 -88 0 -92Q56 -88 46 -22Q0 -8 -46 -22Z', '#f0503f'); P('M-50 -46Q0 -32 50 -46L47 -20L20 -8L0 -20L-20 -8L-47 -20Z', '#ffd23a'); for (const [x, y] of [[-32, -28], [-6, -26], [20, -28]]) P(`M${x} ${y}l6 9l6 -9`, null, INK, 4.5); if (arm) arm(); G(0, -80, 0, 1, 1, () => Head.oni(m));
  },
  girl(bl, m) { // 吹き消す子
    P('M-44 0Q-48 -58 0 -62Q48 -58 44 0Z', '#e83f4c'); for (const [x, y] of [[-24, -10], [22, -12], [-20, -44], [24, -42]]) O(x, y, 6, 6, '#ffd3cf', null); P('M-46 -34Q0 -24 46 -34L46 -19Q0 -9 -46 -19Z', '#ffd23a'); G(-bl * 9, -54, -bl * .16, 1 + bl * .08, 1 - bl * .06, () => { P('M-52 6Q-62 -92 0 -92Q62 -92 52 6L36 6L36 -30L-36 -30L-36 6Z', '#2f2740'); O(0, -28, 43 + bl * 5, 38, '#ffe6d3', INK, 5); P('M-46 -30Q-46 -84 0 -84Q46 -84 46 -30Q30 -48 0 -48Q-30 -48 -46 -30Z', '#2f2740', null); if (bl > .25) { F('zz', 18, .95, -6, -22, '#ff7f86'); O(-10, -5, 9, 9, '#d23c3c', INK, 4.5); } else F(m, 18, 1, -2, -22); });
  },
  monk(nk, m) { // 話に熱が入ると首が伸びる和尚
    P('M-58 0Q-60 -62 0 -68Q60 -62 58 0Z', '#f0a531'); P('M-26 -66L6 -4L34 -66Q4 -76 -26 -66Z', '#6b4aa0'); O(-20, -18, 6, 6, '#8a5a34', INK, 3); O(-6, -10, 6, 6, '#8a5a34', INK, 3); O(10, -12, 6, 6, '#8a5a34', INK, 3);
    const sx = Math.sin(nk * .05) * 12; if (nk > 2) { Q([2, -60], [2 + sx, -70 - nk / 2], [2 + sx, -78 - nk], INK, 35); Q([2, -60], [2 + sx, -70 - nk / 2], [2 + sx, -78 - nk], '#f2c79c', 25); for (let i = 1; i < nk / 22; i++) L([[-9 + sx * i * 22 / nk, -64 - i * 22], [12 + sx * i * 22 / nk, -64 - i * 22]], '#d59a78', 3.5); }
    G(2 + sx, -62 - nk, sx * .006, 1, 1, () => { O(0, -40, 49, 46, '#f2c79c'); O(-18, -72, 10, 5, '#fff', null, 0, -.4); P('M-34 -50Q-22 -62 -10 -50', null, INK, 13); P('M-34 -50Q-22 -62 -10 -50', null, '#fff', 7); P('M12 -50Q24 -62 36 -50', null, INK, 13); P('M12 -50Q24 -62 36 -50', null, '#fff', 7); F(m, 21, 1, 1, -32); });
  },
  whale(w, m, col, bel, extra) { // くじら（中心が原点）
    G(118, -34, w, 1, 1, () => { P('M-24 18Q8 6 14 -22Q-18 -34 -8 -54Q16 -60 24 -36Q36 -60 58 -50Q64 -26 34 -18Q28 22 -14 40Z', col, INK, 6); });
    P('M-124 0Q-128 -92 -10 -96Q104 -92 124 -22Q116 62 0 68Q-120 70 -124 0Z', col, INK, 6); P('M-123 10Q-40 34 56 22Q92 16 118 2Q100 62 0 65Q-112 66 -123 10Z', bel, null); for (let i = 0; i < 4; i++) P(`M${-88 + i * 27} 36q7 12 3 22`, null, 'rgba(60,90,120,.35)', 4);
    G(20, 34, w * .8, 1, 1, () => P('M-14 0Q-6 44 34 46Q38 16 20 -4Z', col, INK, 6)); F(m, 27, 1.35, -66, -16); extra && extra();
  },
};
const Head = {
  gran(m) { O(0, -78, 24, 21, '#dcd8ea'); O(0, -36, 46, 41, SKIN); P('M-48 -34Q-50 -80 0 -80Q50 -80 48 -34Q32 -58 0 -58Q-32 -58 -48 -34Z', '#dcd8ea'); L([[-16, -78], [16, -78]], '#ef4a3d', 7);
    if (m === '' || m === undefined) { P('M-28 -26Q-19 -34 -10 -26', null, INK, 5); P('M10 -26Q19 -34 28 -26', null, INK, 5); O(-32, -14, 8, 5, '#ff9c94', null); O(32, -14, 8, 5, '#ff9c94', null); P('M-7 -10Q0 -14 7 -10', null, INK, 4.5); } else F(m, 19, 1, 0, -26); L([[-8, -48], [8, -48]], '#d59a78', 3); },
  oni(m) { P('M-42 -84Q-60 -112 -44 -132Q-22 -112 -14 -92Z', '#fff0b8'); P('M42 -84Q60 -112 44 -132Q22 -112 14 -92Z', '#fff0b8'); O(0, -42, 68, 57, '#f0503f'); P('M-70 -42Q-76 -98 -40 -98Q-28 -112 -8 -102Q8 -114 28 -100Q74 -98 70 -42Q58 -66 40 -72Q22 -62 4 -76Q-16 -62 -34 -74Q-56 -66 -70 -42Z', '#2f2740');
    if (m === 'zz' || m === 'x' || m === 'ok') F(m, 27, 1.2, 0, -34, '#ff9a7d'); else if (m === 'ng') F('ng', 27, 1.2, 0, -34, '#ff9a7d'); else { L([[-42, -58], [-16, -48]], INK, 8); L([[42, -58], [16, -48]], INK, 8); O(-26, -36, 11, 11, '#fff', INK, 4.5); O(26, -36, 11, 11, '#fff', INK, 4.5); O(-22, -34, 4.5, 4.5, INK, null); O(30, -34, 4.5, 4.5, INK, null); P('M-26 -12Q0 -4 26 -12', null, INK, 5.5); P('M-22 -10L-17 -25L-10 -8Z', '#fff', INK, 3.5); P('M22 -10L17 -25L10 -8Z', '#fff', INK, 3.5); } },
};
/* 改札機。腕と顔がある。これが自分 */
function gate(op, m, sq = 0) { SQ(0, 0, sq, () => {
  R(-86, -122, 172, 122, '#f7f8fb', INK, 6, 22); P('M-86 -36L86 -36L86 -22Q86 0 64 0L-64 0Q-86 0 -86 -22Z', '#35b6a8', INK, 6); R(-66, -106, 132, 60, op > .3 ? '#1d5a48' : '#24324f', INK, 5, 16);
  const e = op > .3 ? '#8dffb0' : m === 'ng' ? '#ff8d7a' : '#fff'; if (m === 'ng') { for (const q of [-28, 28]) { L([[q - 9, -86], [q + 9, -70]], e, 6); L([[q + 9, -86], [q - 9, -70]], e, 6); } P('M-9 -58Q0 -66 9 -58', null, e, 5); } else if (op > .3) { P('M-38 -74Q-28 -90 -18 -74', null, e, 6); P('M18 -74Q28 -90 38 -74', null, e, 6); P('M-10 -66Q0 -54 10 -66Z', e, null); } else { O(-28, -78, 6, 8, e, null); O(28, -78, 6, 8, e, null); L([[-6, -62], [6, -62]], e, 5); } }); }
const paddle = (x, y, op, s) => G(x, y, mix(0, -1.9, op) * s, 1, 1, () => { limb([0, 0], [s * 22, -4], [s * 46, 0], '#ff8a3d', 22); O(s * 52, 0, 17, 17, '#ff8a3d'); });
const WALK = { man: { st: [0, 1, 2], h: 3, x0: -305 }, kid: { st: [0, .5, 1], h: 1.5, x0: -290 }, gran: { st: [0, 1.5], h: 3, x0: -270 }, dash: { st: [0, .25, .5, .75], h: 1, x0: -330 } };
const mochiBlob = (x, y, sx, sy, m, r = 0) => G(x, y, r, sx, sy, () => { P('M-58 14Q-62 -34 0 -38Q62 -34 58 14Q30 26 0 24Q-30 26 -58 14Z', '#fffdf6', INK, 5.5); F(m, 18, .9, 0, -10); });
const ghosts = [
  (m) => { P('M-40 44Q-52 -56 0 -60Q52 -56 40 44Q30 26 20 42Q10 56 0 42Q-10 56 -20 42Q-30 26 -40 44Z', '#f3efff'); limb([-40, -4], [-56, 0], [-54, 16], '#f3efff', 9); limb([40, -4], [56, 0], [54, 16], '#f3efff', 9); F(m, 16, 1, 0, -18); },
  (m) => { P('M-56 4Q-44 -72 0 -78Q44 -72 56 4Q42 -8 28 4Q14 -8 0 4Q-14 -8 -28 4Q-42 -8 -56 4Z', '#b064c9'); limb([0, 6], [0, 24], [0, 44], '#c98d4f', 7); O(0, -32, 19, 19, '#fff'); O(0, -30, 7, 8, INK, null); P('M-7 -4Q0 34 12 -4Z', '#ff7f86', INK, 4.5); },
  (m) => { P('M-38 -20L-46 -66L-10 -46Z', '#ffb03a'); P('M38 -20L46 -66L10 -46Z', '#ffb03a'); O(0, -4, 48, 44, '#ffb03a'); F(m, 20, 1.05, 0, -8); for (const s of [-1, 1]) { L([[s * 34, 4], [s * 54, 0]], INK, 3.5); L([[s * 34, 12], [s * 54, 14]], INK, 3.5); } },
];
const Scenes = {
  /* ---------- 改札 ---------- */
  kai: { draw(S) {
    const { vx, vy, b } = S; R(-vx, -vy, vx * 2, vy * 2, '#ffd23a'); dots(vx, -vy, 60, '#ffdc5e'); R(-vx, 84, vx * 2, vy, '#f7874f'); R(-vx, 84, vx * 2, 7, INK); R(-vx, 212, vx * 2, 18, '#fff3d0', INK, 5);
    // 案内板と時計（曲の終わりにちょうど0時）
    const sw = Math.sin(b * Math.PI / 2) * .02; G(-150, -vy, sw, 1, 1, () => { const y = vy - 236; L([[-80, 0], [-80, y]], INK, 6); L([[80, 0], [80, y]], INK, 6); R(-150, y, 300, 70, '#24324f', INK, 6, 16); c.fillStyle = '#ffd76a'; c.font = "32px 'RocknRoll One',sans-serif"; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('最終', -132, y + 37); c.fillStyle = '#fff'; c.fillText('月見台ゆき', -56, y + 37); });
    const pr = clamp(b / S.end), nl = last(S, n => n.ev.s === 'kai'), ns = since(S, nl), md = ns < 1 ? (nl.st > 0 ? 'ok' : 'ng') : ''; SQ(258, -186 + 56, beat(b, .08), () => { O(0, -56, 54, 54, '#fff', INK, 6); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; L([[Math.sin(a) * 40, -56 - Math.cos(a) * 40], [Math.sin(a) * 45, -56 - Math.cos(a) * 45]], INK, 4); } const a = -(1 - pr) / 3 * 6.283; L([[0, -56], [Math.sin(a) * 36, -56 - Math.cos(a) * 36]], INK, 6); L([[0, -56], [Math.sin(a / 12) * 23, -56 - Math.cos(a / 12) * 23]], INK, 8); O(0, -56, 6, 6, '#ef4a3d', null); });
    const lp = b - S.press, op = lp >= 0 ? (lp < .12 ? back(lp / .12) : clamp(1 - (lp - .42) * 5)) : 0;
    SQ(296, 118, md === 'ok' ? jel(ns, .2) : beat(b, .07), () => Who.chief(md === 'ok' ? 1 - clamp((ns - .6) * 4) : 0, md)); if (md === 'ng' && ns < .8) drop(346, -44 + ns * 30, 1.2);
    for (const e of S.evs) { if (e.s !== 'kai') continue; const w = WALK[e.k], t = b - e.b; if (t < -.35 || t > w.h + 3.4) continue; const n = e.notes[0], N = w.st.length, step = w.h - w.st[N - 1], gx = 108; let x, y = 0, st = 0, m = '', rot = 0, k = -1, sq = 0, flat = 0; w.st.forEach((s, i) => { if (t >= s) k = i; }); const xs = i => mix(w.x0, gx - 92, (i + 1) / N);
      if (t < w.h - .04 || (n && n.st === undefined && t < w.h + .3)) { const q = k < 0 ? clamp((t + .35) / .35) : clamp((t - w.st[k]) / Math.min(.2, step * .75)), p0 = k < 0 ? w.x0 - 130 : k === 0 ? w.x0 : xs(k - 1), p1 = k < 0 ? w.x0 : xs(k); x = mix(p0, p1, back(q)); const air = Math.sin(clamp(q) * Math.PI); y = -air * 26; st = (k % 2 ? 1 : -1) * (.25 + air * .75) * (q < 1 || e.k === 'dash' ? 1 : .3); if (k < 0) st = 0; sq = k < 0 ? 0 : jel(t - w.st[k] - Math.min(.2, step * .75) * .8, .16, 6 / Math.min(1, step), 16); rot = air * .07; }
      else if (n && n.st > 0) { const u = t - w.h, per = Math.min(step, .75), q = u / per, f = Math.floor(q), z = clamp((q - f) / .5), air = Math.sin(z * Math.PI); x = gx - 92 + (f + ez(z)) * 118; y = -air * (n.st === 2 ? 40 : 18); st = (f % 2 ? 1 : -1) * (.2 + air * .8); sq = jel((q - f - .5) * per, .16, 7, 16) - air * .06; m = 'ok'; if (n.st === 1) { m = f ? 'ok' : 'ng'; rot = Math.sin(u * 22) * .14 * Math.exp(-u * 2.4); } }
      else { const u = t - w.h; m = 'ng'; x = gx - 78; flat = clamp(1 - (u - 1.1) * 5) * back(u * 9); y = 0; if (u > 1.2) { x -= (u - 1.2) * 420; st = Math.sin(u * 24); y = -Math.abs(Math.sin(u * 12)) * 16; } }
      G(x, 188 + y, rot, 1, 1, () => { c.globalAlpha = .16; O(0, 3 - y, 52, 9, INK, null); c.globalAlpha = 1; SQ(0, 0, sq, () => G(0, 0, 0, (1 - .72 * flat) * (m === 'ng' && t - w.h > 1.2 ? -1 : 1), 1 + .16 * flat, () => Who[e.k](st, m)));
        if (flat > .3 && t - w.h < .7) rays(10, -86, 7, 62 + (t - w.h) * 60, 90 + (t - w.h) * 60, '#ef4a3d', 9, -2.6, 1.3); });
    }
    paddle(38, 128, op, 1); paddle(186, 128, op, -1);
    SQ(112, 268, md === 'ok' && ns < .7 ? jel(ns, .16) : beat(b, .06), () => gate(op, md === 'ng' ? 'ng' : ''));
    if (ns < .4 && nl.st === 2) { rays(112, 178, 10, 104 + ns * 90, 136 + ns * 110, '#fff', 9, .2, 6.48); }
  } },
  /* ---------- 餅つき ---------- */
  mochi: { draw(S) {
    const { vx, vy, b } = S; R(-vx, -vy, vx * 2, vy * 2, '#ff9d8a'); G(0, 60, 0, 1, 1, () => { for (let i = 0; i < 16; i += 2) { const a = Math.PI + i * Math.PI / 16 + b * .015; c.fillStyle = '#ffab98'; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, a, a + Math.PI / 16); c.fill(); } }); O(206, -170, 66, 66, '#fff0b8', INK, 6); P('M-900 130L-330 128Q-190 -96 -140 -140L-60 -140Q-10 -96 130 128L900 130Z', '#5a7fd6', INK, 6); P('M-186 -84Q-160 -122 -140 -140L-60 -140Q-40 -122 -14 -84L-44 -106L-72 -76L-100 -106L-130 -76L-158 -104Z', '#fff', INK, 5);
    R(-vx, 122, vx * 2, vy, '#fff7ea'); R(-vx, 122, vx * 2, 6, INK);
    const pounds = S.pounds; let p0 = -9, p1 = 1e9; for (const p of pounds) { if (p <= b) p0 = p; else { p1 = p; break; } } const gap = p1 - b, sp = b - p0, hit = Math.exp(-sp * 6);
    const nl = last(S, n => n.ev.s === 'mochi'), ns = since(S, nl), good = ns < .8 && nl.st > 0, bad = ns < 1.3 && nl && nl.st <= 0;
    // 見物のだるま。みんな拍で跳ねる
    for (let i = -Math.ceil(vx / 82); i <= vx / 82; i++) { const j = Math.abs(Math.sin((b + (i & 1) * .5) * Math.PI)) ** .7, x = i * 82 + 20; SQ(x, 134 - j * 14, .1 - j * .14, () => { O(0, -32, 34, 33, ['#ef4a3d', '#ffd23a', '#fff'][((i % 3) + 3) % 3]); O(0, -28, 24, 19, '#ffe6d3', INK, 4.5); F(bad ? 'ng' : good && nl.st === 2 ? 'ok' : '', 9, .72, 0, -29, null); }); }
    const all = S.notes.filter(n => n.ev.s === 'mochi'), lv = Math.min(6, Math.floor(all.filter(n => n.st > 0).length / Math.max(1, all.length) * 7)); if (!S.prac) SQ(-306, 236, beat(b, .05), () => { P('M-44 0L-34 -24L34 -24L44 0Z', '#d99a55'); for (let i = 0; i < lv; i++) O(0, -36 - i * 22, 42 - i * 5, 15, '#fffdf6'); if (lv >= 6) { O(0, -168, 15, 14, '#ff9a2e'); P('M0 -182Q14 -200 24 -184Q12 -176 0 -182Z', '#58b04f', INK, 3.5); } });
    const rest = S.evs.some(e => e.k === 'r' && b >= e.b && b < e.b + 1.9); let up = sp < .12 ? 0 : back((sp - .12) / .3); if (gap < .2) up = Math.min(up, (gap / .2) ** .7); if (gap < .55 && gap > .2 && sp > .5) up *= 1 + .12 * Math.sin((.55 - gap) / .35 * Math.PI);
    const shake = sp < .25 ? Math.sin(sp * 60) * 6 * hit : 0; c.save(); c.translate(0, shake);
    const pd = b - S.press, reach = pd >= 0 ? (pd < .09 ? pd / .09 : clamp(1 - (pd - .13) * 5)) : 0, sig = S.sig && b - S.sig.b < .4 ? S.sig : null;
    // 鬼
    SQ(-150, 246, hit * .14 - (gap < .2 ? .06 : 0) + (rest ? 0 : 0), () => G(0, 0, (1 - up) * .09, 1.18, 1.18, () => Who.oni(rest ? 'zz' : bad ? 'ok' : '')));
    if (rest) { const u = fr(b * .7); G(-60, 0 - u * 40, 0, 1, 1, () => { c.globalAlpha = 1 - u; O(0, 0, 13 + u * 12, 13 + u * 12, '#d8f2ff', INK, 5); c.globalAlpha = 1; }); }
    if (sig) rays(-150, 90, 5, 124, 152 + (sig.s === 'kane' ? 14 : 0), sig.s === 'kane' ? '#fff' : '#ffd23a', 11, -2.6, -.1);
    // ばあさん
    SQ(224, 250 - (good && nl.st === 2 ? Math.sin(clamp(ns / .45) * Math.PI) * 26 : 0) - (bad ? Math.sin(clamp(ns / .4) * Math.PI) * 46 : 0), good ? jel(ns, .14) : beat(b + .5, .06), () => { P('M-46 0Q-54 -74 0 -80Q54 -74 46 0Z', '#a066c4'); P('M-51 -36Q0 -26 51 -36L50 -17Q0 -7 -50 -17Z', '#ffd76a'); G(-4, -72, bad ? .2 : -.05, 1.12, 1.12, () => { Head.gran(bad ? 'ng' : good && nl.st === 2 ? 'ok' : ''); P('M-48 -60Q0 -84 48 -60', null, INK, 17); P('M-48 -60Q0 -84 48 -60', null, '#fff', 9); }); });
    // 臼
    SQ(34, 276, hit * .12, () => { P('M-78 -98L-62 -8Q0 12 62 -8L78 -98Z', '#c9854a'); P('M-71 -52Q0 -34 71 -52', null, '#8f5628', 7); O(0, -98, 78, 23, '#8f5628'); O(0, -96, 62, 15, '#6e3f1b', null); });
    // 餅。顔がある
    const fly = good ? clamp(ns / .5) : 1, hop = good ? Math.sin(fly * Math.PI) * (nl.st === 2 ? 78 : 34) : 0, land = good ? jel(ns - .5, .18) : 0; mochiBlob(34, 172 - hop, 1 + hit * .42 + land, 1 - hit * .6 - land, sp < .2 ? 'x' : hop > 5 ? 'ok' : bad ? 'sly' : '', good && nl.st === 2 && fly < 1 ? fly * 6.283 : 0);
    // 杵
    const an = mix(-.2, -1.32, up); G(-92, 152, an, 1, 1, () => { limb([-28, 0], [50, 0], [150, 0], '#d99a55', 11); R(118, -56, 58, 122, '#eebd7a', INK, 6, 12); R(118, 42, 58, 24, '#c9854a', INK, 6, 9); }); const h1 = [-92 + Math.cos(an) * -8, 152 + Math.sin(an) * -8], h2 = [-92 + Math.cos(an) * 40, 152 + Math.sin(an) * 40]; limb([-190, 186], [-160, 204], h1, '#f0503f', 21); limb([-112, 184], [-72, h2[1] + 40], h2, '#f0503f', 21); O(...h1, 15, 15, '#f0503f'); O(...h2, 15, 15, '#f0503f');
    // 手
    const hx = mix(152, 84, reach), hy = mix(196, 166, reach), hr = bad ? 32 + Math.sin(b * 26) * 3 : 16; limb([194, 190], [172, 206], [hx + 8, hy], '#a066c4', 15); O(hx - 6, hy, hr, hr * .94, bad ? '#ff5c4d' : SKIN, INK, 5.5); if (bad) { rays(hx - 6, hy, 6, hr + 8, hr + 22, '#fff', 7, b * 3, b * 3 + 6.28); drop(286, 60 + ns * 60, 1.4); drop(168, 66 + ns * 50, 1.2); }
    c.restore(); if (sp < .28 && p0 > -5) rays(34, 172, 9, 92 + sp * 190, 122 + sp * 210, '#fff', 10, Math.PI + .2, 6.283);
  } },
  /* ---------- くじら ---------- */
  whale: { draw(S) {
    const { vx, vy, b } = S, sea = 78; R(-vx, -vy, vx * 2, vy * 2, '#3a3f8f'); O(214, -176, 120, 120, '#4a51a6', null);
    for (let i = 0; i < 46; i++) { const s = 2 + rnd(i + 7) * 3 + bop(b + rnd(i)) * 2; O((rnd(i) * 2 - 1) * vx, -vy + rnd(i + 99) * (vy + 20), s, s, i % 3 ? '#fff' : '#ffd76a', null); } O(214, -176, 62, 62, '#fff0b8', INK, 6); F('zz', 15, 1, 214, -176);
    const ST = [[-300, -150], [-262, -196], [-206, -214], [-146, -204], [-98, -172], [-66, -134], [-30, -160], [-8, -196], [-26, -128], [-70, -112], [-130, -96], [-210, -98], [-268, -114], [-300, -150]], ev = S.evs.filter(e => e.s === 'whale'), seg = ev.filter(e => e.notes.length && e.notes.every(n => n.st2 > 0)).length / Math.max(1, ev.length) * 13;
    if (!S.prac) { for (let i = 0; i < 13; i++) { const q = clamp(seg - i); if (q > 0) L([ST[i], [mix(ST[i][0], ST[i + 1][0], q), mix(ST[i][1], ST[i + 1][1], q)]], '#ffd76a', 4); } ST.forEach((p, i) => O(...p, i <= seg ? 7 : 3.5, i <= seg ? 7 : 3.5, i <= seg ? '#fff' : '#8f97dd', null)); }
    let md = 0, ms = 0, sing = 0; for (const q of S.cues) if (q.s === 'call') { const t = b - q.b; if (t > 0 && t < q.len + 1.2) { md = Math.max(md, t < q.len ? ez(t * 6) : 1 - ez((t - q.len) * 7)); if (t >= q.len) ms = Math.max(ms, 1 - (t - q.len) / 1.1); else sing = 1; } }
    const nl = last(S, n => n.b2), ns = since(S, nl), bad = ns < 1.4 && nl.st2 <= 0, rl = b - S.rel, okj = nl && nl.st2 > 0 && !S.hold && rl >= 0 && rl < 1, jt = okj ? clamp(rl / .75) : 1, jh = okj ? Math.sin(jt * Math.PI) * (nl.st2 === 2 ? 150 : 60) : 0, cd = S.hold ? ez((b - S.press) * 6) : rl >= 0 && rl < .2 ? 1 - ez(rl * 7) : 0;
    const wave = (y, col, k, a) => { c.beginPath(); c.moveTo(-vx - 20, vy + 20); for (let x = -vx - 20; x <= vx + 30; x += 14) c.lineTo(x, y + Math.sin(x * .026 * k + b * 1.2 * k) * a - Math.abs(Math.sin(x * .013 * k + b * .6)) * a * .6); c.lineTo(vx + 20, vy + 20); c.fillStyle = col; c.fill(); c.strokeStyle = INK; c.lineWidth = 5.5; c.stroke(); };
    wave(sea - 4, '#2c86c7', 1, 8);
    // 氷の上のペンギン合唱団
    G(20, 82 + Math.sin(b * 1.05) * 4, 0, 1, 1, () => { P('M-92 0L-76 -20L80 -20L96 0Q0 22 -92 0Z', '#e8fbff'); for (let i = 0; i < 3; i++) { const m = sing || S.hold ? 'sing' : bad ? 'ng' : okj ? 'ok' : '', r = Math.sin(b * Math.PI / 1.5 + i * .5) * .13; SQ(-50 + i * 48, -18, beat(b + i * .06, .1), () => { P('M-23 0Q-29 -62 0 -66Q29 -62 23 0Z', '#33406e'); P('M-15 0Q-19 -44 0 -46Q19 -44 15 0Z', '#fff', null); G(0, -40, 0, 1, 1, () => { O(-9, -3, 3, 4, i === 9 ? INK : '#fff', null); O(9, -3, 3, 4, '#fff', null); if (m === 'sing' || m === 'ok') O(0, 8, 6, 8, '#ff9a2e', INK, 3.5); else P('M-6 4L6 4L0 12Z', '#ff9a2e', INK, 3); }); limb([-22, -34], [-32, -26], [-30, m === 'ok' ? -54 : -14], '#33406e', 6); limb([22, -34], [32, -26], [30, m === 'ok' ? -54 : -14], '#33406e', 6); }, r); } });
    const spout = (x, y, s, u) => { if (u <= 0) return; const t = 1 - u; for (let i = -3; i <= 3; i++) { const h = ez(t * 2) * 100 * s; Q([x, y], [x + i * 6 * s, y - h * 1.2], [x + i * 22 * s, y - h + Math.abs(i) * 12 * s + t * t * 90 * s], INK, (15 * u + 5) * s); Q([x, y], [x + i * 6 * s, y - h * 1.2], [x + i * 22 * s, y - h + Math.abs(i) * 12 * s + t * t * 90 * s], '#bdeeff', (15 * u) * s); } };
    const w1 = Math.sin(b * Math.PI / 1.5) * 5; SQ(-196, sea + 40 + w1 + md * 74, sing ? .05 * Math.sin(b * 12) : beat(b, .05), () => G(0, 0, -md * .08, 1.05, 1.05, () => Who.whale(Math.sin(b * Math.PI / 1.5) * .16, sing ? 'sing' : '', '#5a86e0', '#eaf3ff', () => { P('M-46 -92Q-76 -128 -84 -96Q-80 -80 -46 -92Q-20 -80 -10 -98Q-16 -126 -46 -92Z', '#ff7f9c'); O(-46, -94, 9, 9, '#ff7f9c', INK, 5); }))); spout(-150, sea - 58 + w1, 1, ms);
    const cx = 246, cy = sea + 46 + Math.sin(b * Math.PI / 1.5 + 1) * 5 + cd * 62 - jh; const calf = () => SQ(cx, cy, S.hold ? .06 * Math.sin((b - S.press) * 12) : okj ? jel(rl - .75, .2) - (jh > 4 ? .05 : 0) : beat(b + .5, .06), () => G(0, 0, okj && nl.st2 === 2 ? -jt * 6.283 : 0, .6, .6, () => Who.whale(Math.sin(b * 3) * .2 + (jh > 4 ? .3 : 0), bad ? 'ng' : S.hold ? 'sing' : okj ? 'ok' : '', '#7fd6ea', '#fff', () => { P('M-88 -84Q-50 -132 -8 -92Q-48 -74 -88 -84Z', '#fff'); P('M-88 -84Q-48 -72 -8 -92L-4 -80Q-46 -60 -88 -72Z', '#3a5fc0'); if (bad) G(-30, -112, .3, 1, 1, () => { P('M-34 0Q-8 -24 22 -4L44 -20L42 20L22 4Q-8 24 -34 0Z', '#ff9a2e'); O(-16, -3, 3.5, 3.5, INK, null); }); }))); calf(); if (okj) spout(cx + 10, cy - 50, .6, 1 - rl); 
    const ring = (x, y, t, col) => { for (let i = 0; i < 3; i++) { const u = fr(t * .9 + i / 3); c.globalAlpha = 1 - u; O(x, y, 60 + u * 110, 14 + u * 30, null, col, 7); } c.globalAlpha = 1; };
    wave(sea + 72, '#2473b5', 1.3, 9); if (sing) ring(-196, sea + 70, b, '#fff'); if (S.hold) ring(cx, sea + 74, b - S.press, '#ffd76a'); wave(sea + 134, '#1d5f9e', .9, 10); if (okj && rl > .72 && rl < 1) rays(cx, sea + 62, 7, 50 + (rl - .7) * 160, 80 + (rl - .7) * 200, '#fff', 9, Math.PI, 6.283);
  } },
  /* ---------- 百物語 ---------- */
  hyaku: { draw(S) {
    const { vx, vy, b } = S, evs = S.evs.filter(e => e.s === 'hyaku'), prog = S.prac ? .3 : clamp(evs.filter(e => b > e.b + 7).length / Math.max(1, evs.length)); let cur = null; for (const e of evs) if (b >= e.b - .6) cur = e; const nl = last(S, n => n.ev.s === 'hyaku'), ns = since(S, nl), bad = ns < 1 && nl.st <= 0;
    const lit = cur ? cur.notes.map((n, i) => ({ on: b >= cur.b + cur.n[i][0] && !(n.st > 0), t: b - cur.b - cur.n[i][0], n })) : [], L1 = lit.filter(q => q.on).length, gl = L1 / 6;
    R(-vx, -vy, vx * 2, vy * 2, '#46308a'); for (let x = -Math.ceil(vx / 200) * 200 - 100; x < vx; x += 200) { R(x + 9, -230, 182, 336, '#6a4cb8', INK, 6, 4); for (let i = 1; i < 3; i++) L([[x + 9 + i * 61, -230], [x + 9 + i * 61, 106]], '#46308a', 6); for (let i = 1; i < 5; i++) L([[x + 9, -230 + i * 67], [x + 191, -230 + i * 67]], '#46308a', 6); }
    O(0, 190, 210 + gl * 260 + beat(b, .05) * 90, 130 + gl * 190, `rgba(255,176,72,${.12 + gl * .35})`, null);
    // 消すほど、うしろが混んでくる。みんな拍でゆれる
    const gp = [[0, 52, 1], [-96, 30, .9], [100, 34, .9], [-318, -96, .95], [316, -96, .95], [-112, -112, .85], [112, -112, .85], [0, -150, .95]]; gp.forEach(([x, y, s], i) => { const a = clamp(prog * 8.4 - i); if (a > 0) G(x + Math.sin((b + (i & 1)) * Math.PI) * 7, y + (1 - back(a)) * 90, Math.sin((b + (i & 1)) * Math.PI) * .12, s, s, () => { c.globalAlpha = clamp(a * 2); SQ(0, 44, beat(b, .1), () => G(0, -44, 0, 1, 1, () => ghosts[i % 3](bad ? 'ok' : ns < .5 && nl.st === 2 ? 'ok' : ''))); c.globalAlpha = 1; }); });
    R(-vx, 104, vx * 2, vy, '#8a7a3e'); R(-vx, 104, vx * 2, 7, INK); for (let x = -Math.ceil(vx / 220) * 220; x < vx; x += 220) L([[x, 110], [x * 1.6, vy]], '#6f6130', 8); O(0, 226, 190, 44, '#a08e4c', null);
    // 和尚。灯すたびに首が伸びる
    let nk = 0; if (cur) { const t = b - cur.b; lit.forEach((q, i) => { if (q.t >= 0) nk += 24 * back(q.t * 7); }); nk *= clamp(1 - (t - 3.7) * 5); } const tell = cur && b >= cur.b && b < cur.b + 3.8; SQ(-256, 262, beat(b, .05), () => Who.monk(Math.max(0, nk), tell ? (lit.some(q => q.t >= 0 && q.t < .3) ? 'sing' : '') : bad ? 'ok' : 'sly'));
    const pd = b - S.press, bl = pd >= 0 ? (pd < .06 ? pd / .06 : clamp(1 - (pd - .1) * 4.5)) : 0; SQ(258, 264, beat(b + .5, .05), () => G(0, 0, 0, 1.1, 1.1, () => Who.girl(bl, bad ? 'ng' : tell ? '' : 'puff')));
    if (bl > .1) { const u = clamp(pd * 3.4); c.globalAlpha = 1 - u; for (let i = 0; i < 3; i++) O(186 - u * (90 + i * 46), 184 + (i - 1) * 9, 15 + i * 6 - u * 5, 12 + i * 4 - u * 4, '#fff', INK, 5); c.globalAlpha = 1; }
    // ろうそくたち。灯ると起きて、消えると気絶する
    const N = cur ? cur.n.length : 0; for (let i = 0; i < N; i++) { const q = lit[i], x = (i - (N - 1) / 2) * 60 - 4, out = q.n.st > 0, u = b - (q.n.done ?? 1e9), miss = q.n.st !== undefined && q.n.st <= 0, k = q.on && q.t < .8 ? -jel(q.t, .3, 6, 14) : out ? jel(u, .22) : beat(b + i * .1, .04); SQ(x, 250, k, () => { P('M-26 0Q-24 -13 0 -13Q24 -13 26 0Q0 9 -26 0Z', '#e8b94a', INK, 5); P('M-19 -8L-19 -60Q-18 -72 0 -72Q18 -72 19 -60L19 -8Q0 -1 -19 -8Z', '#fff8e8', INK, 5.5); F(out ? 'x' : miss ? 'ok' : q.on ? (q.t < .25 ? 'sing' : '') : 'zz', 8, .62, 0, -40, '#ffb1a0'); L([[0, -73], [0, -81]], INK, 5);
        if (q.on) { const f = 1.05 + .8 * Math.exp(-q.t * 6) + bop(b) * .12; G(0, -78, Math.sin(b * 6 + i) * .09 + bl * -.5, f, f, () => { P('M0 0Q-23 -11 -9 -33Q-4 -42 2 -52Q24 -28 15 -9Q10 0 0 0Z', miss ? '#8d6bff' : '#ff8a2b', INK, 5); P('M1 -3Q-10 -11 -1 -26Q12 -14 7 -5Z', '#ffe58a', null); }); } else if (out && u < 1.3) { c.globalAlpha = clamp(1 - u / 1.3); O(Math.sin(u * 6) * 8, -96 - u * 40, 11 + u * 9, 10 + u * 8, '#ddd3f5', INK, 4.5); c.globalAlpha = 1; } }); }
    if (S.id === 'hyaku' && b > S.end - 5.6) { c.fillStyle = `rgba(16,8,34,${clamp((b - S.end + 5.6) / .3)})`; c.fillRect(-vx, -vy, vx * 2, vy * 2); if (b > S.end - 4.4) for (let i = 0; i < 11; i++) { const k = b - S.end + 4.4 - i * .14; if (k < 0) continue; const x = (rnd(i + 3) * 2 - 1) * 320, y = (rnd(i + 31) * 2 - 1) * 220, bk = fr(b * .6 + rnd(i)) < .06 ? .1 : 1, z = back(k * 5); O(x - 18, y, 13 * z, 16 * z * bk, '#fff', null); O(x + 18, y, 13 * z, 16 * z * bk, '#fff', null); O(x - 14, y, 4.5, 6 * bk, INK, null); O(x + 22, y, 4.5, 6 * bk, INK, null); } }
  } },
  /* ---------- 除夜の鐘 ---------- */
  joya: { draw(S) {
    const { vx, vy, b } = S; R(-vx, -vy, vx * 2, vy * 2, '#33357f'); for (let i = 0; i < 50; i++) O((rnd(i) * 2 - 1) * vx, (rnd(i + 99) * 2 - 1) * vy * .8 - 60, 3, 3, i % 3 ? '#fff' : '#ffd76a', null); const n = S.notes.find(n => n.ev.s === 'joya'), t = n ? b - n.b : -9, ok = n && n.st > 0, rung = ok && t > 0;
    if (rung) for (let k = 0; k < 7; k++) { const u = t - k * .45; if (u < 0) continue; const x = (rnd(k + 5) * 2 - 1) * 300, y = -130 - rnd(k + 9) * 120, col = ['#ffd23a', '#ff7f86', '#7fe3d6', '#fff'][k % 4]; c.globalAlpha = clamp(1.8 - u * .6); rays(x, y, 12, 20 + ez(u) * 60, 34 + ez(u) * 78, col, 9); O(x, y, 9, 9, col, null); c.globalAlpha = 1; }
    R(-vx, 210, vx * 2, vy, '#f4f1ff'); R(-vx, 210, vx * 2, 6, INK); R(-196, -200, 30, 420, '#e8574a', INK, 6); R(196, -200, 30, 420, '#e8574a', INK, 6); P('M-290 -190Q-160 -216 -110 -286L140 -286Q190 -216 320 -190Q14 -172 -290 -190Z', '#4a6fd0', INK, 6); limb([16, -190], [16, -170], [16, -146], '#d99a55', 9);
    const sw = rung ? Math.sin(t * 6) * .16 * Math.exp(-t * .5) : Math.sin(b * Math.PI / 2) * .02; G(16, -150, sw, 1, 1, () => SQ(0, 0, rung ? jel(t, .22, 3, 18) : 0, () => { P('M-88 236Q-66 200 -76 76Q-72 0 0 -4Q72 0 76 76Q66 200 88 236Q0 256 -88 236Z', '#62b58f', INK, 6); P('M-77 62Q0 80 77 62', null, '#3f8a69', 8); P('M-78 188Q0 206 78 188', null, '#3f8a69', 8); F(rung ? 'ok' : t > -1 ? 'ng' : 'zz', 28, 1.4, 0, 118); }));
    const wind = clamp(t + 1), sx = t < 0 ? -56 * wind : rung ? -56 + 90 * ez(t * 9) * Math.exp(-t * 1.4) : -56 + 30 * ez(t * 4); G(sx, 0, 0, 1, 1, () => { SQ(-262, 246, beat(b, .06), () => Who.oni(n && n.st <= 0 ? 'ng' : rung ? 'ok' : '')); limb([-190, 20], [-140, 20], [-84, 20], '#eebd7a', 40); O(-78, 20, 14, 25, '#d99a55', INK, 6); limb([-236, 176], [-214, 120], [-196, 46], '#f0503f', 17); O(-196, 44, 14, 14, '#f0503f'); });
    if (rung && t < .5) rays(-60, 20, 9, 40 + t * 120, 80 + t * 150, '#ffd23a', 11); SQ(296, 256, rung ? jel(t, .2) : beat(b + .5, .06), () => G(0, 0, 0, 1.15, 1.15, () => { P('M-34 0Q-40 -56 0 -60Q40 -56 34 0Z', '#a066c4'); P('M-37 -28Q0 -20 37 -28L36 -13Q0 -5 -36 -13Z', '#ffd76a'); G(0, -54, 0, 1, 1, () => Head.gran(rung ? 'ok' : '')); }));
  } },
  /* ---------- 表紙 ---------- */
  title: { draw(S) {
    const { vx, vy, b } = S; R(-vx, -vy, vx * 2, vy * 2, '#ffd23a'); for (let i = 0; i < 24; i += 2) { const a = Math.PI + i * Math.PI / 24 + b * .02; c.fillStyle = '#ffdf6b'; c.beginPath(); c.moveTo(0, 200); c.arc(0, 200, 1700, a, a + Math.PI / 24); c.fill(); }
    P('M-1500 130Q0 60 1500 130L1500 1200L-1500 1200Z', '#ef5a46', INK, 7); const d = i => { const t = b + i * .5, a = Math.abs(Math.sin(t * Math.PI)) ** .8; return [-a * 20, .12 - a * .17, Math.sin(t * Math.PI) * .09]; };
    const put = (x, y, s, i, f) => { const [dy, k, r] = d(i); G(x, y - 14 + dy, r, s * (1 + k), s * (1 - k), f); }; put(4, 34, .74, 0, () => Who.whale(Math.sin(b * 3) * .2, 'ok', '#5a86e0', '#eaf3ff', () => { P('M-46 -92Q-76 -128 -84 -96Q-80 -80 -46 -92Q-20 -80 -10 -98Q-16 -126 -46 -92Z', '#ff7f9c'); O(-46, -94, 9, 9, '#ff7f9c', INK, 5); }));
    put(-266, 168, 1.02, 0, () => Who.oni('ok')); put(-158, 184, .98, 1, () => Who.gran(0, 'ok')); put(-62, 176, .98, 0, () => Who.kid(Math.sin(b * Math.PI) * .6, 'ok')); put(46, 180, 1, 1, () => Who.dash(0, 'ok')); put(166, 174, .92, 0, () => Who.man(Math.sin(b * Math.PI) * .6, 'ok')); put(278, 182, 1.02, 1, () => Who.girl(0, 'ok'));
  } },
};
/* 結果の一枚絵。rk: 0 出直し / 1 合格 / 2〜 お見事 */
const Epi = {
  kai(k, b) { R(-400, -300, 800, 600, '#ffd23a'); R(-400, 70, 800, 300, '#f7874f'); R(-400, 70, 800, 7, INK); if (k === 0) { ['man', 'kid', 'gran', 'dash'].forEach((w, i) => G(-196 + i * 58, 176 - (i & 1) * 12, 0, .3, 1.12, () => Who[w](0, 'ng'))); paddle(74, 76, 0, 1); paddle(206, 76, 0, -1); SQ(140, 180, beat(b), () => gate(0, 'ng')); drop(236, 30, 1.6); } else { const u = k > 1; if (u) rays(0, 60, 16, 130, 420, '#ffe27a', 22, b * .2, b * .2 + 6.283); R(-400, 70, 800, 300, '#f7874f'); R(-400, 70, 800, 7, INK); paddle(-66, 78, u ? 1 : .4, 1); paddle(66, 78, u ? 1 : .4, -1); SQ(0, 184, beat(b, .08), () => gate(1, '')); const y = i => u ? -Math.abs(Math.sin((b + i * .5) * Math.PI)) * 34 : 0; G(-178, 184 + y(0), 0, 1, 1, () => Who.man(0, u ? 'ok' : 'zz')); G(166, 186 + y(1), 0, 1, 1, () => Who.chief(u ? 1 : 0, u ? 'ok' : '')); } },
  mochi(k, b) { R(-400, -300, 800, 600, '#ff9d8a'); O(120, -110, 60, 60, '#fff0b8', INK, 6); R(-400, 90, 800, 300, '#fff7ea'); R(-400, 90, 800, 7, INK); SQ(-150, 190, beat(b), () => Who.oni(k === 0 ? 'ok' : k > 1 ? 'x' : '')); G(136, 190, 0, 1.2, 1.2, () => { Who.gran(0, k === 0 ? 'ng' : k > 1 ? 'ok' : ''); }); if (k === 0) { O(66, 128, 46 + beat(b) * 40, 44, '#ff5c4d', INK, 6); for (let i = 0; i < 3; i++) limb([30 + i * 22, 92], [28 + i * 23, 74], [28 + i * 25, 62], '#ff5c4d', 20); } else for (let i = 0; i < (k > 1 ? 5 : 2); i++) mochiBlob(10, 176 - i * 44 + (k > 1 ? beat(b, .1) * -40 * i : 0), .95 - i * .08, .9, k > 1 ? 'ok' : ''); },
  whale(k, b) { R(-400, -300, 800, 600, '#3a3f8f'); O(150, -120, 54, 54, '#fff0b8', INK, 6); for (let i = 0; i < 30; i++) O((rnd(i) * 2 - 1) * 300, -200 + rnd(i + 99) * 220, 4, 4, i % 3 ? '#fff' : '#ffd76a', null); const w = Math.sin(b * 1.5) * 5; R(-400, 60, 800, 400, '#2c86c7', INK, 6); if (k !== 0) G(-60, 66 + w, 0, 1, 1, () => Who.whale(Math.sin(b * 2) * .15, k > 1 ? 'ok' : '', '#5a86e0', '#eaf3ff')); G(k === 0 ? 20 : k > 1 ? -36 : 178, (k > 1 ? -72 : 70) - w, 0, k === 0 ? .8 : .52, k === 0 ? .8 : .52, () => Who.whale(Math.sin(b * 3) * .2, k === 0 ? 'ng' : 'ok', '#7fd6ea', '#fff')); if (k === 0) drop(-110, 50 + fr(b * .7) * 40, 1.8); R(-410, 118, 820, 300, '#2473b5', INK, 6); },
  hyaku(k, b) { R(-400, -300, 800, 600, k > 1 ? '#21143f' : '#46308a'); R(-400, 90, 800, 300, k > 1 ? '#4a4026' : '#8a7a3e'); R(-400, 90, 800, 7, INK); const g = k === 0 ? 0 : k > 1 ? 7 : 3; [[0, 20], [-120, -10], [120, -10], [-60, -96], [64, -96], [-180, -90], [184, -90]].slice(0, g).forEach(([x, y], i) => G(x, y, Math.sin((b + (i & 1)) * Math.PI) * .14, 1, 1, () => ghosts[i % 3]('ok'))); G(-140, 190, 0, 1, 1, () => Who.monk(k === 0 ? 120 : 0, k === 0 ? 'ng' : k > 1 ? 'x' : 'sly')); G(140, 190, 0, 1.05, 1.05, () => Who.girl(0, k === 0 ? 'ng' : k > 1 ? 'ok' : '')); if (k === 0) G(0, 186, 0, 1.5, 1.5, () => { P('M-19 -8L-19 -60Q-18 -72 0 -72Q18 -72 19 -60L19 -8Q0 -1 -19 -8Z', '#fff8e8'); F('ok', 8, .62, 0, -40); P('M0 -78Q-23 -89 -9 -111Q-4 -120 2 -130Q24 -106 15 -87Q10 -78 0 -78Z', '#ff8a2b'); }); },
  mix(k, b) { R(-400, -300, 800, 600, '#33357f'); for (let i = 0; i < 6; i++) if (k > 0) rays((rnd(i + 5) * 2 - 1) * 260, -160 + rnd(i) * 100, 12, 18 + beat(b + i * .2) * 60, 46, ['#ffd23a', '#ff7f86', '#7fe3d6'][i % 3], 8); R(-400, 110, 800, 300, '#f4f1ff'); R(-400, 110, 800, 7, INK); G(0, -130, k ? Math.sin(b * 3) * .1 : .5, .95, .95, () => { P('M-88 236Q-66 200 -76 76Q-72 0 0 -4Q72 0 76 76Q66 200 88 236Q0 256 -88 236Z', '#62b58f', INK, 6); F(k === 0 ? 'ng' : k > 1 ? 'ok' : 'zz', 28, 1.4, 0, 118); }); const m = k === 0 ? 'x' : 'ok', y = i => k > 1 ? -Math.abs(Math.sin((b + i * .5) * Math.PI)) * 24 : 0; G(-168, 196 + y(0), 0, .9, .9, () => Who.oni(m)); G(-78, 206 + y(1), 0, .85, .85, () => Who.kid(0, m)); G(94, 206 + y(0), 0, .85, .85, () => Who.gran(0, m)); G(184, 204 + y(1), 0, .85, .85, () => Who.man(0, m)); },
};
