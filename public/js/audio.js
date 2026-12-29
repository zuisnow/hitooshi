// 音まわり。MP3の頭にある合図のパルスを探して、どのブラウザでも頭出しをそろえる
const A = {
  ctx: null, buf: {}, vol: 1, playing: null,
  init() {
    if (this.ctx) return this.ctx.resume();
    this.ctx = new (window.AudioContext || window.webkitAudioContext)({ latencyHint: 'interactive' });
    this.out = this.ctx.createGain(); this.out.gain.value = this.vol; const lm = this.ctx.createDynamicsCompressor(); lm.threshold.value = -4; lm.knee.value = 3; lm.ratio.value = 20; lm.attack.value = .001; lm.release.value = .09; this.out.connect(lm); lm.connect(this.ctx.destination); // 重なっても割れないように
    this.mus = this.ctx.createGain(); this.mus.gain.value = .68; this.eq = this.ctx.createBiquadFilter(); this.eq.type = 'peaking'; this.eq.frequency.value = 1900; this.eq.Q.value = .6; this.eq.gain.value = 0; this.mus.connect(this.eq); this.eq.connect(this.out);
    this.fx = this.ctx.createGain(); this.fx.gain.value = .85; this.fx.connect(this.out);
    return this.ctx.resume();
  },
  // 出口が変わると、前の装置は古い遅れのまま動き続けることがあるので、新しく作る
  async renew() { const o = this.ctx; if (!o) return; this.stop(0); this.ctx = null; this.reset(); this.ls = []; this.lat = 0; try { await o.close(); } catch {} await this.init(); },
  async load(name, onp) {
    if (this.buf[name]) return this.buf[name];
    const r = await fetch('audio/' + name + '.mp3'); if (!r.ok) throw Error(name);
    const chunks = []; let n = 0; 
    if (r.body && onp) { const rd = r.body.getReader(); for (;;) { const { done, value } = await rd.read(); if (done) break; chunks.push(value); n += value.length; onp(n); } }
    const ab = chunks.length ? await new Blob(chunks).arrayBuffer() : await r.arrayBuffer();
    const b = await new Promise((ok, ng) => { const p = this.ctx.decodeAudioData(ab, ok, ng); if (p && p.catch) p.catch(ng); });
    const d = b.getChannelData(0), m = Math.min(d.length, b.sampleRate * .3 | 0); let k = 0, v = 0;
    for (let i = 0; i < m; i++) { const a = Math.abs(d[i]); if (a > v) { v = a; k = i; } }
    return this.buf[name] = { b, z: k / b.sampleRate };
  },
  // 合図が鳴る瞬間だけ、曲の中音域をすこし譲る
  dip(t) { const g = this.eq.gain; g.setTargetAtTime(-7, Math.max(this.ctx.currentTime, t - .012), .006); g.setTargetAtTime(0, Math.max(this.ctx.currentTime, t) + .11, .05); },
  tone(sc, m, g, when = 0) { return m && AMAP.sfx['tn_' + sc] ? this.sfx('tn_' + sc, when, { p: m, g }) : null; },
  sfx(name, when = 0, { p, len, g = 1 } = {}) {
    const s = this.buf.sfx; if (!s) return null;
    const [o, d] = AMAP.sfx[name], n = this.ctx.createBufferSource(), a = this.ctx.createGain();
    const root = { call: 69, sing: 69, bell: 72, blow: 72 }[name] || (name.startsWith('tn_') ? 79 : 0); n.buffer = s.b; const rate = p && root ? 2 ** ((p - root) / 12) : 1;
    n.playbackRate.value = rate; n.connect(a); a.connect(this.fx); a.gain.value = g;
    const t = Math.max(when - (LEAD[name] || 0), this.ctx.currentTime); n.start(t, s.z + o, d);
    const h = { stop: (at = 0) => { const q = Math.max(at, this.ctx.currentTime); a.gain.cancelScheduledValues(q); a.gain.setValueAtTime(g, q); a.gain.setTargetAtTime(0, q, .035); try { n.stop(q + .3); } catch {} } };
    if (len) h.stop(t + len - .03);
    return h;
  },
  song(name, when, loopLen, fade, pos = 0) {
    this.stop(); const s = this.buf[name], n = this.ctx.createBufferSource(), g = this.ctx.createGain(); n.buffer = s.b;
    if (loopLen) { n.loop = true; n.loopStart = s.z + .4; n.loopEnd = s.z + .4 + loopLen; }
    if (fade) { g.gain.setValueAtTime(0, when); g.gain.linearRampToValueAtTime(1, when + fade); }
    n.connect(g); g.connect(this.mus); n.start(when, s.z + .4 + pos); this.playing = { n, g }; return n;
  },
  stop(f = .06) { const p = this.playing; if (!p) return; this.playing = null; const t = this.ctx.currentTime; p.g.gain.cancelScheduledValues(t); p.g.gain.setValueAtTime(p.g.gain.value, t); p.g.gain.linearRampToValueAtTime(0, t + f); try { p.n.stop(t + f + .02); } catch {} },
  // いま耳に届いている音の時刻。
  // currentTimeは階段状に進むので直近2秒の最大値を真の線とみなす。出力遅延の申告値は揺れるので、中央値をとって演奏中は動かさない
  off: null, q: [], ls: [], lat: 0, fix: null, hold: false, pt: 0,
  reset() { this.off = null; this.q = []; },
  tick() {
    if (this.ctx.state !== 'running') return this.reset();
    const p = performance.now() / 1000, d = this.ctx.currentTime - p; this.q.push([p, d]); while (this.q[0][0] < p - 1) this.q.shift(); const dt = Math.min(.1, p - this.pt); this.pt = p;
    let m = -1e9; for (const e of this.q) if (e[1] > m) m = e[1];
    if (this.off === null || Math.abs(m - this.off) > .05) this.off = m; else this.off += clampN(m - this.off, .06 * dt);
    const c = this.ctx, l = c.outputLatency > 0 ? c.outputLatency : (c.baseLatency || .01) + .015; if (!(l < .7)) return;
    this.ls.push(l); if (this.ls.length > 121) this.ls.shift(); const md = [...this.ls].sort((a, b) => a - b)[this.ls.length >> 1];
    if (this.fix != null) this.lat = this.fix; else if (!this.hold || !this.lat) this.lat = md; // 音合わせをしたときの値に固定。端末の申告は途中で変わるので、演奏中は追わない
  },
  heard(perf = performance.now()) { if (this.off === null) this.off = this.ctx.currentTime - performance.now() / 1000; return perf / 1000 + this.off - this.lat; },
};
// 立ち上がりがゆっくりな音は、そのぶん早く出して、耳には拍ちょうどに届くようにする
const LEAD = { tn_tokoro: .045, sing: .02, guu: .022, gyu: .012, shinobi: .01, gyuD: .006, tn_kaba: .004, tn_bijutsu: .004 };
const clampN = (x, m) => Math.max(-m, Math.min(m, x));
