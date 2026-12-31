// 譜面。拍の番号は曲の頭を0とする。ev: {s:場面, k:種類, b:拍, n:音}
const T = {
  // 改札：足音のあと、通る瞬間に押す
  man:  { cue: [[0, 'man'], [1, 'man'], [2, 'man']], hit: [3] },
  kid:  { cue: [[0, 'kid'], [.5, 'kid'], [1, 'kid']], hit: [1.5] },
  gran: { cue: [[0, 'gran'], [1.5, 'gran']], hit: [3] },
  dash: { cue: [[0, 'dash'], [.25, 'dash'], [.5, 'dash'], [.75, 'dash']], hit: [1] },
  // 餅つき：杵のあとに返す
  n: { cue: [[0, 'pound']], hit: [1] },
  x: { cue: [[-1, 'kati'], [-.5, 'kati'], [0, 'pound'], [1, 'pound']], hit: [.5, 1.5] },
  t: { cue: [[-1, 'kane'], [-.75, 'kane'], [-.5, 'kane'], [0, 'pound']], hit: [.5, 1, 1.5] },
  r: { cue: [[0, 'oni']], hit: [] },
};
// タコのバー：グラスが届く瞬間に受け取る（はねる拍は 2/3）
const J = 2 / 3;
Object.assign(T, {
  s: { cue: [[0, 'slide']], hit: [2] }, q: { cue: [[0, 'slideq']], hit: [1] },
  w: { cue: [[0, 'slide'], [J, 'slide']], hit: [2, 2 + J] }, o: { cue: [[0, 'cork']], hit: [1 + J] },
  // からくり時計：7拍子（1拍＝8分音符）
  L: { cue: [[0, 'cog1'], [2, 'cog1']], hit: [4] }, D: { cue: [[0, 'cog1'], [1, 'cog2'], [2, 'cog1']], hit: [4, 6] },
  T3: { cue: [[0, 'cog1'], [1, 'cog2'], [2, 'cog1'], [3, 'cog2']], hit: [4, 5, 6] },
  R: { cue: [[0, 'cogR'], [3, 'cogR']], hit: [5] }, Q: { cue: [[0, 'cogR'], [1, 'cogR2'], [3, 'cogR']], hit: [5, 6] },
  Z: { cue: [[0, 'cog1'], [2, 'cog1'], [4, 'cog1']], hit: [7] },
});
const tako = (from, rows) => rows.split('|').flatMap((r, i) => r.trim().split(/\s+/).map(w => ({ s: 'tako', k: w[0], b: from + i * 4 + (+w.slice(1) || 0) })));
const clock = (from, row, u = 1) => row.trim().split(/\s+/).map((k, i) => ({ s: 'clock', k: k === 'T' ? 'T3' : k, b: from + i * 7 * u, u }));
// アシカ：数字は次に落ちてくるまでの拍数
const ashika = (from, gap, rows) => rows.map((iv, i) => { let t = 2; return { s: 'ashika', k: 'a', b: from + i * gap, n: [2, ...iv.map(d => t += d)], iv }; });
// お地蔵さん：d は1歩の長さ。2回の鈴のあと4歩あるいて止まる
const jizo = (from, ds) => ds.flatMap((d, i) => { const b = from + i * 8; return d === 'w' ? [{ s: 'jizo', k: 'j', b, d: .5, o: 1 }, { s: 'jizo', k: 'j', b: b + 4, d: .5, o: 1 }] : [{ s: 'jizo', k: 'j', b, d, o: 2 }]; });
// 銭湯の桶：裏拍だけをたたく / ところてん：3連の合図 / 雪だるま坂 / 美術館：数える
Object.assign(T, {
  A: { cue: [[0, 'oke'], [1, 'oke']], hit: [2.5, 3.5] }, B: { cue: [[0, 'okeL']], hit: [1.5, 2.5, 3.5] },
  C: { cue: [[0, 'okeH'], [1, 'okeH']], hit: [2.5, 3.5, 4.5, 5.5, 6.5] }, W: { cue: [[0, 'pocha']], hit: [] },
  tt: { cue: [[0, 'ten'], [1 / 3, 'ten'], [2 / 3, 'ten']], hit: [1, 4 / 3, 5 / 3] },
  yg: { cue: [[0, 'rinY'], [1, 'rinY']], hit: [2] }, yd: { cue: [[0, 'kon'], [.5, 'kon']], hit: [2, 2.5] },
  ys: { cue: [[0, 'mok'], [.5, 'mok'], [1, 'mok']], hit: [2, 3] }, yh: { cue: [[0, 'hyu']], hit: [1] }, yz: { cue: [[0, 'rinZ'], [1, 'rinZ'], [2, 'rinZ'], [3, 'rinZ']], hit: [4] },
  ba: { cue: [[0, 'kin']], hit: [2] }, bb: { cue: [[0, 'kin'], [.5, 'kin']], hit: [6] }, bc: { cue: [[0, 'kin'], [.25, 'kin'], [.5, 'kin']], hit: [2, 3] }, be: { cue: [[0, 'kin'], [.5, 'kin'], [1, 'kin'], [1.5, 'kin']], hit: [14] },
  yukifin: { cue: [[0, 'rinY'], [1, 'rinY'], [2, 'rinY']], hit: [3] },
});
// カバのプール / 薪割りくま / やぎの郵便局
Object.assign(T, {
  Ku: { cue: [[0, 'bon']], hit: [2] }, Kf: { cue: [[0, 'fuwa']], hit: [3] }, Kk: { cue: [[0, 'kero'], [.5, 'kero']], hit: [1.5] }, Kd: { cue: [[0, 'bon'], [.5, 'bon']], hit: [2, 2.5] },
  Mn: { cue: [[0, 'buun']], hit: [1] }, Mo: { cue: [[0, 'kyun']], hit: [1.5] }, Mr: { cue: [[0, 'buun'], [.5, 'buun'], [1, 'buun']], hit: [2, 2.5, 3] }, Mz: { cue: [[0, 'gogo'], [1, 'gogo'], [2, 'gogo']], hit: [4] },
  Yj: { cue: [[0, 'pera']], hit: [1] }, Yq: { cue: [[0, 'dosu']], hit: [1, 1.5] }, Ym: { cue: [[0, 'mee']], hit: [] }, Yx: { cue: [[0, 'chirin'], [.5, 'chirin']], hit: [2, 2.5, 3] },
});
T.matsuri = { cue: [[0, 'don'], [1, 'don'], [2, 'don']], hit: [3] };
// パンダのうちわ：相手が表、こちらは裏
Object.assign(T, { Nn: { cue: [[0, 'pasu']], hit: [1.5] }, Ns: { cue: [[0, 'awa']], hit: [3.5] }, Nx: { cue: [[0, 'haneA'], [1, 'hane'], [2, 'hane'], [3, 'hane']], hit: [1.5, 2.5, 3.5] } });
// みんなで合わせるワールド
Object.assign(T, {
  Gn: { cue: [[0, 'koro']], hit: [1] }, Gw: { cue: [[0, 'koro'], [.5, 'koro'], [1, 'koro']], hit: [1.5] },
  Ep: { cue: [[0, 'teke'], [1, 'teke']], hit: [2, 3] }, Eq: { cue: [[0, 'teke'], [.5, 'teke'], [1, 'teke']], hit: [2, 2.5, 3] }, Er: { cue: [[0, 'teke'], [.75, 'teke'], [1.5, 'teke']], hit: [2, 2.75, 3.5] }, Es: { cue: [[0, 'soya'], [1, 'soya']], hit: [2, 2.5, 3, 3.5] },
  Hi: { cue: [[0, 'pipi'], [1, 'pipi'], [2, 'pipi'], [3, 'pipH']], hit: [] }, Hm: { cue: [[0, 'zak'], [1, 'zak'], [2, 'zak'], [3, 'zak']], hit: [0, 1, 2, 3] },
  Hu: { cue: [[0, 'pipi'], [1, 'pipi'], [2, 'pipi'], [3, 'pipH']], hit: [0, 1, 2, 3] }, Ho: { cue: [[.5, 'zak'], [1.5, 'zak'], [2.5, 'zak'], [3.5, 'zak']], hit: [.5, 1.5, 2.5, 3.5] },
  Hb: { cue: [[.5, 'paa'], [1.5, 'paa'], [2.5, 'paH']], hit: [.5, 1.5, 2.5] }, Hj: { cue: [[0, 'paa'], [.5, 'paa'], [1, 'paH']], hit: [0, 1, 2, 2.5, 3] },
  Ut: { cue: [[0, 'tapA'], [1, 'tapA']], hit: [2, 3] }, Us: { cue: [[0, 'tapA'], [J, 'tapB'], [1, 'tapA']], hit: [2, 2 + J, 3] }, Uw: { cue: [[0, 'tapA'], [1 / 3, 'tapB'], [J, 'tapB'], [1, 'tapA']], hit: [2, 2 + 1 / 3, 2 + J, 3] }, Uf: { cue: [[0, 'tapA'], [J, 'tapB'], [1, 'tapA'], [1 + J, 'tapB']], hit: [2, 2 + J, 3, 3 + J] },
  daien: { cue: [[0, 'don'], [1, 'don'], [2, 'don']], hit: [3] },
});
// かっぱの流しそうめん：上から来て、節で「コトッ」、次の拍ですくう
Object.assign(T, { Cn: { cue: [[0, 'sara'], [1, 'koto']], hit: [2] }, Cq: { cue: [[0, 'kyuu']], hit: [1] }, Cw: { cue: [[0, 'sara'], [.5, 'sara'], [1, 'koto'], [1.5, 'koto']], hit: [2, 2.5] } });
// 種類ごとの長さを足しながら並べる
const LEN = { u: 4, f: 4, k: 2, n: 2, o: 2, r: 4, l: 4, j: 2, q: 2, m: 2, x: 4, A: 4, B: 4, C: 8, W: 4, P: 4, S: 4, t: 2, g: 4, d: 4, s: 4, h: 2, z: 4, a: 4, b: 8, c: 4, e: 16 };
const L4 = { Gn: 2, Gw: 2, Cn: 2, Cq: 2 }; // 前置きつきで長さが違うもの
const seq = (s, from, row, pre = '') => { let b = from; return row.trim().split(/\s+/).map(w => { const e = { s, k: pre === 't' ? (w === 't' ? 'tt' : w) : pre + w, b }; b += /[CGEHU]/.test(pre) ? L4[pre + w] || 4 : LEN[w]; return e; }); };
const line = (s, from, step, rows) => rows.split('|').flatMap((r, i) => r.trim().split(/\s+/).filter(Boolean).map(w => {
  const m = w.match(/^([a-z]+)([\d.]*)$/); return { s, k: ({ m: 'man', k: 'kid', g: 'gran', d: 'dash' })[m[1]] || m[1], b: from + i * step + (+m[2] || 0) };
}));
const mochi = (from, rows) => rows.replace(/\|/g, ' ').trim().split(/\s+/).map((k, i) => ({ s: 'mochi', k, b: from + i * 2 }));
const whale = (from, gap, units) => units.map((u, i) => ({ s: 'whale', k: 'w', b: from + i * gap * 2, gap, n: u }));
const hyaku = (from, units) => units.map((u, i) => ({ s: 'hyaku', k: 'h', b: from + i * 8, n: u }));
const H = {
  F: [72, 68, 67, 75, 72, 65], G: [77, 72, 70, 65, 72, 77], D: [73, 70, 65, 72, 77, 73], C: [76, 72, 78, 70, 76, 72] };
const h = (c, ...ts) => ts.map((t, i) => [t, H[c][i]]);

const STAGES = [
  { id: 'kai', name: '終電改札', sub: '足音を聴いて、通る瞬間に開ける', bpm: 116, bpb: 4, end: 164, scene: 'kai', loop: 16,
    color: '#f7874f', ink: '#2b1d2f',
    ev: line('kai', 16, 4,
      'm|m|m|k k2|m|k k2|m|k k2|' +
      'g|m|g|k k2|g|g|m|k k2|' +
      'd d2|m|d k2|m|g|d d2|k d2|m|' +
      'g|g|k k2|d d2|' +
      'm|k d2|g|k k2|d d2|m k2|g k2|m1'),
    prac: [
      { t: '会社員は「コツ」が3回。\nその次の拍で改札を開ける。', ev: line('kai', 0, 4, 'm|m|m|m') },
      { t: '子どもは足が速い。\n「タ・タ・タ」の次、裏の拍で開ける。', ev: line('kai', 0, 4, 'k k2|k|k k2|k') },
      { t: 'おばあちゃんはゆっくり2歩。\n同じ間をあけて、3歩目で開ける。', ev: line('kai', 0, 4, 'g|g|g|g') }],
    say: { bad: '「お客さま、ぶつかりました」', ok: '「まあ、だいたい間に合った」', good: '「本日も定刻どおりです」', max: '「一人も、一秒も、止めなかった」' } },
  { id: 'mochi', name: '鬼のもちつき', sub: '杵のすきまに手を入れて返す', bpm: 128, bpb: 4, end: 163, scene: 'mochi', loop: 16,
    color: '#ff9d8a', ink: '#2b1d2f',
    ev: mochi(16, 'n n|n n|n n|n x|n x|n n|n x|n n|' + 'n t|n n|n t|n n|n x|n t|n x|n t|' + 'n r|n r|r n|n r|' +
      'n x|n x|n t|n r|x x|n n|x x|n r|' + 'n t|n x|n t|n x|x t|n x|x t|x n').concat([{ s: 'mochi', k: 'end', b: 160 }]),
    prac: [
      { t: '鬼がついたら、次の拍で返す。\nつく、返す、つく、返す。', ev: mochi(0, 'n n|n n|n n|n n') },
      { t: '「カッ、カッ」と鳴ったら倍の速さ。\n裏の拍で2回返す。', ev: mochi(0, 'n n|n x|n n|n x') },
      { t: '「チチチン」と鳴ったら3回続けて返す。\n鬼が「ヨッ」と休んだら、手を出さない。', ev: mochi(0, 'n t|n r|n t|n r') }],
    say: { bad: '「手が、もちよりふくれたわ」', ok: '「まあまあ、のびるもちになった」', good: '「鬼より速いのは、あたしだけ」', max: '「今年いちばんの、もちじゃ」' } },
  { id: 'whale', name: 'くじらの返事', sub: '同じ長さだけ押して、離す', bpm: 108, bpb: 3, end: 168, scene: 'whale', loop: 24,
    color: '#2c86c7', ink: '#ffffff',
    ev: whale(12, 6, [
      [[0, 3, 69, 71]], [[0, 2, 73, 74]], [[0, 2.5, 69, 71], [3, 2, 73, 74]], [[0, 2, 69, 71], [3, 2, 66, 69]],
      [[0, 3, 74, 73], [3.5, 2, 70, 69]], [[0, 1, 71, 69], [1.5, 1, 74, 73], [3, 2, 70, 66]], [[0, 1, 74, 73], [2, 1, 74, 73], [3.5, 1.5, 70, 75]], [[0, 4, 71, 69]],
      [[0, 2.5, 69, 71], [3, 2.5, 73, 74]], [[0, .5, 69, 67], [1, .5, 73, 71], [2, 2, 76, 74]], [[0, 1.5, 69, 71], [2, .5, 74, 74], [3, 2, 73, 76]], [[0, .5, 73, 71], [1, .5, 69, 67], [2, .5, 73, 71], [3, 2, 74, 74]]]),
    prac: [
      { t: '母さんが歌った長さを覚えて、\n同じ長さだけ押し続け、同じところで離す。', ev: whale(0, 6, [[[0, 3, 69, 71]], [[0, 3, 69, 71]]]) },
      { t: '長さは毎回ちがう。\n離す瞬間も、拍に合わせる。', ev: whale(0, 6, [[[0, 2, 73, 74]], [[0, 1, 69, 71], [2, 2, 73, 71]]]) }],
    say: { bad: '「……迷子になるよ」', ok: '「聞こえてるよ、だいたいね」', good: '「いい声になったね」', max: '「海の向こうまで届いたよ」' } },
  { id: 'hyaku', name: '百物語', sub: '灯ったとおりのリズムで吹き消す', bpm: 86, bpb: 4, end: 150, scene: 'hyaku', loop: 16,
    color: '#6a4cb8', ink: '#fff0b8',
    ev: hyaku(16, [h('F', 0, 1, 2), h('G', 0, 1, 1.5), h('D', 0, 1.5, 2), h('C', 0, .5, 1.5, 2.5),
      h('F', 0, .75, 1.5, 2), h('G', 0, .5, 1, 2.5), h('D', .5, 1.5, 2.5), h('C', 0, .75, 1.5, 2.25, 3),
      h('F', 0, 1, 2.5), h('G', .5, 1.5, 2),
      h('F', 0, .75, 1.5, 2, 2.5), h('G', .5, 1, 1.5, 2.75), h('D', 0, .25, 1, 1.75, 2.5), h('C', .75, 1.5, 2.25, 3), h('F', .5, .75, 1.5, 2.5, 2.75), h('G', 0, .5, .75, 1.5, 2.25, 3)]),
    prac: [
      { t: 'ろうそくが灯るリズムを1小節聴く。\n次の小節で、同じリズムで吹き消す。', ev: hyaku(0, [h('F', 0, 1, 2), h('G', 0, 1, 2)]) },
      { t: '拍の裏に灯ることもある。\n体で数えて、同じ場所で消す。', ev: hyaku(0, [h('F', 0, 1.5, 2), h('G', 0, .75, 1.5)]) }],
    say: { bad: '「一本、消し忘れておるぞ」', ok: '「おや、うしろに誰かおるな」', good: '「お見事。もう何も見えぬ」', max: '「……百本目は、だれが消した？」' } },
  { id: 'mix', name: 'リミックス5', sub: 'ワールド5の4つが、続けて来る', bpm: 132, bpb: 4, end: 206, scene: 'kai',
    color: '#33357f', ink: '#ffd76a',
    ev: [].concat(
      line('kai', 8, 4, 'm|k k2|m|d d2|g|k k2|m|d k2'),
      mochi(40, 'n x|n x|n t|n n|x x|n n|n t|n t'),
      whale(72, 8, [[[0, 3, 69, 71], [4, 2, 73, 74]], [[0, 1, 69, 67], [2, 1, 73, 71], [4, 3, 74, 74]]]),
      hyaku(104, [h('F', 0, 1, 2), h('G', 0, 1, 1.5), h('C', 0, .5, 1.5, 2.5), h('F', 0, .75, 1.5, 2)]),
      line('kai', 136, 4, 'd d2|m|g|k d2'), mochi(152, 'n t|n x|x n|n t'), hyaku(168, [h('D', 0, 1.5, 2.5), h('G', 0, 1, 1.5, 2.5)]),
      whale(184, 8, [[[0, 1, 74, 73], [2, 1, 74, 73], [4, .5, 70, 69]]]),
      [{ s: 'joya', k: 'joya', b: 197 }]),
    say: { bad: '「年が、またげなかった」', ok: '「なんとか、年は越した」', good: '「よいお年を」', max: '「来年も、このままで」' } },
  { id: 'tako', name: 'タコのバー', sub: '滑ってくるグラスを、届く瞬間に取る', bpm: 152, bpb: 4, end: 184, scene: 'tako', loop: 32,
    color: '#1f8f92', ink: '#fff3dc',
    ev: tako(16, 's|s|s|q q2|s|q q2|s|q q2|' + 'o|s|o o2|s|q q2|o|s|q o2|' + 'w|s|w|q q2|w|o o2|w|q q2|' +
      'q q1 q2|s|o o2|w|q q1 q2|s|o q2|w|' + 'w|q q1 q2|o o2|w|s|o o2|q q1 q2|s2'),
    prac: [
      { t: '「シャーッ」とグラスが滑ってくる。\n2拍で届くので、その瞬間に取る。', ev: tako(0, 's|s|s|s|s|s|s|s') },
      { t: '高い音は小さいグラス。\n1拍で届く。', ev: tako(0, 's|q q2|s|q q2|s|q q2|s|q q2') },
      { t: '「ポン」はコルク。\n2拍目より少し早く、はねる拍で飛んでくる。', ev: tako(0, 'o|o|o o2|o|o|o|o o2|o') }],
    say: { bad: '「弁償ね。ぜんぶで48杯」', ok: '「まあ、割れてはいないね」', good: '「きみ、手が2本とは思えないね」', max: '「8本あっても、きみには負けるよ」' } },
  { id: 'ashika', name: 'アシカのリフティング', sub: '笛を聴いて、落ちてくる拍で突く', bpm: 116, bpb: 4, end: 172, scene: 'ashika', loop: 16,
    color: '#38b6e8', ink: '#2b1d2f',
    ev: ashika(16, 16, [[2, 2, 2, 2, 2, 2], [2, 1, 1, 2, 1, 1, 2, 2], [2, 1.5, 1.5, 1, 2, 2, 2], [1.5, 1.5, 1, 1.5, 1.5, 1, 2, 2], [1, 1, 1, 1, 2, 1.5, 1.5, 1, 2],
      [2, .5, .5, 1, 2, .5, .5, 1, 2, 2], [1.5, .5, 2, 1.5, .5, 2, 1, 1, 2], [1.5, 1.5, 1, .5, .5, 1, 1.5, 1.5, 1, 2], [1, 1.5, 1.5, 2, .5, .5, 1, 1.5, 1.5, 1], [1.5, 1.5, 1, .5, .5, 1]]),
    prac: [
      { t: '「カン、カン」の次の拍で、最初のひと突き。\n長い笛「ピーッ」なら、2拍後に落ちてくる。', ev: ashika(0, 16, [[2, 2, 2, 2, 2, 2]]) },
      { t: '短い「ピッ」なら、次の拍ですぐ落ちてくる。', ev: ashika(0, 16, [[2, 1, 1, 2, 1, 1, 2, 2]]) },
      { t: '「ピッピッピッ」は1拍半。\n3つの笛の、すぐあとで突く。', ev: ashika(0, 16, [[1.5, 1.5, 1, 1.5, 1.5, 1, 2, 2]]) }],
    say: { bad: '「鼻が、もう、まっかだよ」', ok: '「お客さん、半分は残ったね」', good: '「魚、もう一匹あげよう」', max: '「ボールのほうが、きみを好きみたいだ」' } },
  { id: 'clock', name: 'からくり時計', sub: '7拍子のおしまいで、鳩を出す', bpm: 264, bpb: 7, end: 382, scene: 'clock', loop: 56,
    color: '#c9574b', ink: '#fff3dc',
    ev: clock(28, 'L L L D L D L D ' + 'D D L T D L D T ' + 'T D L D T D D T ' + 'R R R R Q R Q R ' + 'D T L T D T T D ' + 'T D T T D T L T ' + 'Z'),
    prac: [
      { t: '「カッ・カッ・ポッ」で7拍子。\n木の音が2つ鳴ったら、次に鳩を出す。', ev: clock(0, 'L L L L L L L L') },
      { t: 'あいだに「コ」が入ったら、鳩は2回。', ev: clock(0, 'L D L D L D L D') },
      { t: '', ev: clock(0, 'D T D T L T D T') },
      { t: '金の音は、間があく合図。\n「チン・・チン・・ポッ」', ev: clock(0, 'R R L L R R L L') },
      { t: '', ev: clock(0, 'R Q R Q R R Q Q') }],
    say: { bad: '「この時計、午後がない」', ok: '「1日に5分ずれる。まあ使える」', good: '「正確すぎて、昼寝ができない」', max: '「時間のほうが、時計に合わせてきた」' } },
  { id: 'jizo', name: 'お地蔵さんがころんだ', sub: '4歩あるいて、振り向く前に止まる', bpm: 164, bpb: 4, end: 200, scene: 'jizo', loop: 32,
    color: '#5b4bb0', ink: '#ffe58a',
    ev: jizo(16, [1, 1, .5, 1, .75, 1, .75, .5, 'w', 1, 'w', .75, 1, .75, 'w', .75, 1, 'w', .75, 'w', 'w']).concat([{ s: 'jizo', k: 'j', b: 184, d: 1, o: 4 }]),
    prac: [
      { t: '鈴が2回。次の拍から押し続けて歩く。\n木魚が4つ鳴り終わった次の拍で、離して止まる。', ev: jizo(0, [1, 1, 1, 1]) },
      { t: '鈴の間かくが、歩く速さ。\nたぬきが「よっ！」と言ったら、速い鈴が来る。', ev: jizo(0, [1, .5, 1, .5]) },
      { t: 'その中間もある。\n4つ数えて、5つ目で止まる。', ev: jizo(0, [.75, .75, 1, .75]) }],
    say: { bad: '「……見えておるぞ、ぜんぶ」', ok: '「しっぽだけ、見えておった」', good: '「はて。風か」', max: '「今日は、だれも来なかったのう」' } },
  { id: 'kappa', name: 'かっぱの流しそうめん', sub: '節で「コトッ」、その次の拍ですくう', bpm: 118, bpb: 4, end: 182, scene: 'kappa', loop: 16,
    color: '#57b7d9', ink: '#2b1d2f',
    ev: seq('kappa', 16, 'n n n n n n n n n q n n n q n n ' + 'w n n w n q w n n w q q ' + 'n q n q w n n n q n q w w ' + 'w w n n q q w n q w w q n ' + 'n q w n q w q q w w n n', 'C'),
    prac: [
      { t: 'そうめんが流れてくる。\n節で「コトッ」と鳴ったら、次の拍ですくう。', ev: seq('kappa', 0, 'n n n n n n n n', 'C') },
      { t: '「キュッ」はきゅうり。速い。\nすぐ次の拍ですくう。', ev: seq('kappa', 0, 'n q n q n n q q', 'C') },
      { t: '「サラサラ」と続いたら2つ。\n「コトコト」のあと、半拍で2回。', ev: seq('kappa', 0, 'w n n w n q', 'C') }],
    say: { bad: '「つゆだけ、飲んだ」', ok: '「おなか七分目。わるくない」', good: '「一本も、川に返さなかったね」', max: '「お皿の水まで、おいしくなった」' } },
  { id: 'mix2', name: 'リミックス2', sub: 'ワールド2の4つが、続けて来る', bpm: 132, bpb: 4, end: 208, scene: 'tako',
    color: '#ff8a5c', ink: '#2b1d2f',
    ev: [].concat(tako(4, 's|q q2|w|o o2|q q1 q2|s|o o2|w'), ashika(36, 16, [[2, 1, 1, 1.5, 1.5, 1, 2, 2], [1.5, 1.5, 1, .5, .5, 1, 2, 2]]), seq('kappa', 68, 'n n n q w n n q n w n q', 'C'),
      jizo(96, [1, .75, .5, 'w']), tako(128, 'o o2|q q1 q2|s|w'), seq('kappa', 144, 'n q w n n w', 'C'), ashika(160, 16, [[1, 1, 1.5, 1.5, 1, 2, 1, 1]]), jizo(176, [.75, 'w']), [{ s: 'jizo', k: 'j', b: 192, d: .5, o: 1 }],
      [{ s: 'hinode', k: 'hinode', b: 197 }]),
    say: { bad: '「日が、のぼりそこねた」', ok: '「雲ごしに、見えた気がする」', good: '「あけまして、おめでとう」', max: '「太陽が、きみを待っていた」' } },
  { id: 'sento', name: '銭湯の桶', sub: '拍のすきま、裏だけをたたく', bpm: 84, bpb: 4, end: 134, scene: 'sento', loop: 16,
    color: '#4fb8c9', ink: '#2b1d2f',
    ev: seq('sento', 16, 'A A A W A B A B ' + 'C A B W B C ' + 'W B W A ' + 'C B B C A B'),
    prac: [
      { t: '「カン、カン」のあと、\n拍と拍のあいだで2回たたく。', ev: seq('sento', 0, 'A A A A') },
      { t: '低い「コン」なら、すぐに3回。\n「ポチャ」は休み。', ev: seq('sento', 0, 'B A B W') },
      { t: '高い「キン、キン」は5回。\n表の拍につられない。', ev: seq('sento', 0, 'C C') }],
    say: { bad: '「のぼせたかね」', ok: '「背中くらいは、流してやろう」', good: '「いい湯だ。いい裏だ」', max: '「湯が、きみに合わせて波うった」' } },
  { id: 'tokoro', name: 'ところてん職人', sub: 'ためて、3連の合図で突き出す', bpm: 124, bpb: 4, end: 165, scene: 'tokoro', loop: 16,
    color: '#e0475b', ink: '#fff3dc',
    ev: seq('tokoro', 16, 'P P P P S P S P ' + 't t P S t t P t t S P ' + 'S t t P S t t t t P S ' + 'P P t t S ' + 't t S t t S P t t t t S', 't').concat([{ s: 'tokoro', k: 'fin', b: 160 }]),
    prac: [
      { t: '「トン、トン」の次で押して、ためる。\n「テ・テ・テ」の次の拍で離して突き出す。', ev: seq('tokoro', 0, 'P P P P', 't') },
      { t: 'すぐに「テ・テ・テ」が鳴ることもある。\n1拍だけためて突く。', ev: seq('tokoro', 0, 'P S P S', 't') },
      { t: '「トン」がなければ、ためずに3回。\n同じ3連で切る。', ev: seq('tokoro', 0, 'P t t S t t', 't') }],
    say: { bad: '「それは、ただの寒天だ」', ok: '「太さは、まあ、味だな」', good: '「うむ。角が立っておる」', max: '「もう、教えることはない」' } },
  { id: 'yuki', name: '雪だるま坂', sub: 'だんだん速くなる坂を跳び越える', bpm: 116, bpms: [116, 116, 116, 116, ...Array.from({ length: 40 }, (_, i) => +(116 + 60 * i / 39).toFixed(3)), 176, 176, 176, 176], bpb: 4, end: 182, scene: 'yuki', loop: 16,
    color: '#8fc7f2', ink: '#2b1d2f',
    ev: seq('yuki', 16, 'g g g d g d g d ' + 'g h h d s g h h s d ' + 's d h h s g d h h s ' + 'd h h s d h h d s d ' + 's d h h s h h d s z', 'y'),
    prac: [
      { t: '鈴が2回鳴ったら、次の拍で柵を跳ぶ。', ev: seq('yuki', 0, 'g g g g', 'y') },
      { t: 'きつねは「コンコン」。\n少し間をおいて、2回続けて跳ぶ。', ev: seq('yuki', 0, 'g d g d', 'y') },
      { t: '切り株は「コココ」のあと、2拍つづけて。\n風が「ヒュッ」なら、次の拍ですぐ。', ev: seq('yuki', 0, 's h h s h h', 'y') }],
    say: { bad: '「ふもとで、ただの雪になった」', ok: '「頭は、なんとか残ったね」', good: '「りっぱな大玉だ」', max: '「坂のほうが、ついてこられなかった」' } },
  { id: 'bijutsu', name: '美術館の消灯係', sub: '音楽が消えても数えて、明かりを消す', bpm: 104, bpb: 4, end: 162, scene: 'bijutsu', loop: 16,
    color: '#3f4a7a', ink: '#ffe9a8',
    ev: seq('bijutsu', 16, 'a a a a c a c a ' + 'b a c b a c ' + 'b b c a b ' + 'e c a b c a', 'b'),
    prac: [
      { t: 'チャイムが1つ鳴ったら、2拍あとに消す。', ev: seq('bijutsu', 0, 'a a a a', 'b') },
      { t: 'すばやく3つなら、2拍あとと、その次。', ev: seq('bijutsu', 0, 'a c a c', 'b') },
      { t: '2つなら、6拍あと。\n本番では、そのあいだ音楽が止まる。', ev: seq('bijutsu', 0, 'b b', 'b') }],
    say: { bad: '「石像が、もう帰ってしまった」', ok: '「1部屋、ついたままだったぞ」', good: '「闇でも、時計いらずだな」', max: '「静けさまで、きみの言うとおりだ」' } },
  { id: 'mix3', name: 'リミックス3', sub: 'ワールド3の4つが、続けて来る', bpm: 128, bpb: 4, end: 208, scene: 'sento',
    color: '#5f7fd0', ink: '#ffffff',
    ev: [].concat(seq('sento', 4, 'A B A B C A B'), seq('tokoro', 36, 'P S t t P S t t P t t', 't'), seq('yuki', 68, 'g d h h s d h h s g', 'y'), seq('bijutsu', 100, 'a c b a c b', 'b'),
      seq('sento', 132, 'A B C'), seq('bijutsu', 148, 'a c b', 'b'), seq('yuki', 164, 'd h h s d', 'y'), seq('tokoro', 180, 'S t t P t', 't'), [{ s: 'yukifin', k: 'yukifin', b: 197 }]),
    say: { bad: '「春まで、寝てなさい」', ok: '「しもやけくらいで済んだね」', good: '「いい冬になりそうだ」', max: '「雪が、降るのをやめて聴いていた」' } },
  { id: 'kaba', name: 'カバのプール', sub: '親子で渡し合う。物で、返る拍がちがう', bpm: 132, bpb: 4, end: 182, scene: 'kaba', loop: 16,
    color: '#ffb7a8', ink: '#2b1d2f',
    ev: seq('kaba', 16, 'u u u u u f u f ' + 'k k u f k k u k k f u ' + 'd u d f k k d u k k ' + 'f k k d f k k k k d u ' + 'k k d k k f d k k d u', 'K'),
    prac: [
      { t: 'ビーチボールは「ポン」から2拍で届く。\nおなかで返す。', ev: seq('kaba', 0, 'u u u u', 'K') },
      { t: '風船はふわっと3拍。\nつられて早く出ない。', ev: seq('kaba', 0, 'u f u f', 'K') },
      { t: 'かえるのおもちゃは「ケロケロ」と来て、\n1拍半ではねてくる。', ev: seq('kaba', 0, 'k k u k k f', 'K') }],
    say: { bad: '「水、ぜんぶ飲んじゃったの？」', ok: '「おなかで受けられたら一人前よ」', good: '「今日は、夕方まで落とさないね」', max: '「ボールが、帰りたがらないわ」' } },
  { id: 'maki', name: '薪割りくま', sub: '飛んでくる丸太を、一撃で割る', bpm: 112, bpb: 4, end: 150, scene: 'maki', loop: 16,
    color: '#e8803a', ink: '#2b1d2f',
    ev: seq('maki', 16, 'n n n n n n n n n o n n n o n n ' + 'r n n n n n o l n n r n n ' + 'l n n r n o l n n r n o ' + 'n n n o n n r ' + 'r l o n z', 'M'),
    prac: [
      { t: '「ブン」と丸太が飛んでくる。\n次の拍で割る。', ev: seq('maki', 0, 'n n n n n n n n', 'M') },
      { t: '「キュン」は、なべ。\n半拍おくれて、裏で届く。', ev: seq('maki', 0, 'n o n o n o n o', 'M') },
      { t: '「ゴン、ゴン」は大木。\n次の拍で押してため、1拍半で離す。', ev: seq('maki', 0, 'l n n l n n', 'M') }],
    say: { bad: '「冬が、来てしまうぞ」', ok: '「まあ、ふろ1回ぶんはある」', good: '「いい音だ。山まで返ってきた」', max: '「木のほうから、割れに来た」' } },
  { id: 'yagi', name: 'やぎの郵便局', sub: '手紙に判を押す。おやつは、がまん', bpm: 124, bpb: 4, end: 182, scene: 'yagi', loop: 16,
    color: '#5fb574', ink: '#2b1d2f',
    ev: seq('yagi', 16, 'j j j j j j q j j j q j j q j q ' + 'j m j j q m j q j m q j m j q q ' + 'x j m q m x m j q j x q m ' + 'm m j m q m m j ' + 'x q m x m j q q m x j m q ' + 'x j q x m j', 'Y'),
    prac: [
      { t: '「ペラ」は手紙。次の拍で判を1回。\n「ドスッ」は小包。続けて2回。', ev: seq('yagi', 0, 'j j q j j j q j', 'Y') },
      { t: '「メェ」と鳴いたら、おやつの紙。\n食べたくても、押さない。', ev: seq('yagi', 0, 'j m q m j m q j', 'Y') },
      { t: '「チリンチリン」は速達。\n少し待って、3回続けて押す。', ev: seq('yagi', 0, 'x j q x m j', 'Y') }],
    say: { bad: '「手紙は、おいしかったです」', ok: '「はしっこだけ、かじってあるね」', good: '「本日も、ぜんぶ届きました」', max: '「がまんの味が、いちばんうまい」' } },
  { id: 'panda', name: 'パンダのうちわ', sub: '相手は表、こちらは裏。落とさず打ち返す', bpm: 136, bpb: 4, end: 182, scene: 'panda', loop: 16,
    color: '#8fd3b6', ink: '#2b1d2f',
    ev: seq('panda', 16, 'n n n n n n n n s n n n n s ' + 'x n n x n n x s x n n ' + 's n n s x n n n n x x ' + 'x x n n s n n s x n n ' + 'n n x s x x n n x x', 'N'),
    prac: [
      { t: '紙ふうせんは「パスッ」から1拍半。\n拍と拍のあいだで打ち返す。', ev: seq('panda', 0, 'n n n n n n n n', 'N') },
      { t: 'しゃぼん玉は、ゆっくり3拍半。\n急がず、これも裏で返す。', ev: seq('panda', 0, 's n n s n n', 'N') },
      { t: '「ハイッ」で羽根つき。\n相手の「カッ」のすぐあと、裏を3回。', ev: seq('panda', 0, 'x n n x n n', 'N') }],
    say: { bad: '「すずしかった。風だけは来てた」', ok: '「笹、半分わけてあげる」', good: '「いい風だ。日が暮れるまでやろう」', max: '「羽根が、地面を忘れてるよ」' } },
  { id: 'mix4', name: 'リミックス1', sub: 'ワールド1の4つが、続けて来る', bpm: 128, bpb: 4, end: 208, scene: 'kaba',
    color: '#c65a7c', ink: '#ffffff',
    ev: [].concat(seq('kaba', 4, 'u u k k f k k u d f', 'K'), seq('maki', 36, 'n n n o n r o n l n n r n', 'M'), seq('yagi', 68, 'j j q m j q x m j x j q m j', 'Y'), seq('panda', 100, 's n n x x n n s n n x', 'N'),
      seq('kaba', 132, 'u k k f d', 'K'), seq('panda', 148, 'n n x n n x', 'N'), seq('maki', 164, 'n o r o n r', 'M'), seq('yagi', 180, 'x q m x j q', 'Y'), [{ s: 'matsuri', k: 'matsuri', b: 197 }]),
    say: { bad: '「太鼓、やぶれちゃった」', ok: '「まあ、祭りだしね」', good: '「もう一周、踊っていこう」', max: '「今年の祭りは、終わりたくないな」' } },
  { id: 'dango', name: 'だんごむし探検隊', sub: '笛の「ピー、ピッ」で丸まり、同じ拍で開く', bpm: 120, bpb: 4, end: 182, scene: 'dango', loop: 16,
    color: '#8a6fb0', ink: '#ffffff',
    ev: seq('dango', 16, 'n n n n a n n n n a n n a ' + 'n w n w b n w a n n w b n ' + 'w w a b n n w w a b n w ' + 'a b w n a w w n n b w n ' + 'b w w a b n w w w a b ', 'G'),
    prac: [
      { t: '「コロッ」で岩が落ちてくる。\n目の前に着く拍で、みんなと跳ぶ。', ev: seq('dango', 0, 'n n n n n n n n', 'G') },
      { t: '「せー、の」の次の拍で押して丸まる。\n2拍ころがって、離して開く。', ev: seq('dango', 0, 'a n n a n n', 'G') },
      { t: '「コロコロコロ」は連続の岩。\n仲間が順に跳ぶ。1拍半で自分の番。', ev: seq('dango', 0, 'w n w n w n w n', 'G') }],
    say: { bad: '「だれか、ひとり、まだ丸い」', ok: '「だいたい全員、いる。よし」', good: '「せまい道ほど、息が合うな」', max: '「四ひきで、ひとつの玉だった」' } },
  { id: 'kingyo', name: '金魚ばやし', sub: 'お手本の振りを、みんなでそろえる', bpm: 126, bpb: 4, end: 182, scene: 'kingyo', loop: 16,
    color: '#e2543f', ink: '#ffffff',
    ev: seq('kingyo', 16, 'p p p q p q p q ' + 'r p r q r r s q ' + 's p s q r s r q ' + 'q s r s p r q s ' + 'r s r s q r s s', 'E'),
    prac: [
      { t: '先生の手拍子を聴いて、\n次の2拍で同じリズムをそろえる。', ev: seq('kingyo', 0, 'p p q q', 'E') },
      { t: '「テケ、テケ、テケ」と、はねる振り。\n間は4分の3拍ずつ。', ev: seq('kingyo', 0, 'r r q r', 'E') },
      { t: '「ソイヤ、ソイヤ」と声がかかったら、\n半拍で4回。', ev: seq('kingyo', 0, 's p s r', 'E') }],
    say: { bad: '「ひれが、からまっちゃった」', ok: '「水は、だいぶ飛んだけどね」', good: '「やぐらの上から、輪に見えたよ」', max: '「池ごと、踊ってたね」' } },
  { id: 'hiyoko', name: 'ひよこの大行進', sub: '毎拍そろえて歩き、笛で裏拍に切り替える', bpm: 132, bpb: 4, end: 182, scene: 'hiyoko', loop: 16,
    color: '#ffd23a', ink: '#2b1d2f',
    ev: seq('hiyoko', 16, 'i m m j m m u o ' + 'b m j m u o o b ' + 'm j u o b m u o ' + 'o b j m u o b j ' + 'u o b u o o b j', 'H'),
    prac: [
      { t: '笛4つで出発。毎拍、足並みをそろえて押す。', ev: seq('hiyoko', 0, 'i m m m', 'H') },
      { t: '笛が「ピッピッピッピー」と鳴ったら、\n次から半拍ずらして、裏で歩く。', ev: seq('hiyoko', 0, 'i u o o', 'H') },
      { t: '「パッパッパー」で表に戻る。\n最後の裏のあと、1拍半あけて次の1拍目へ。', ev: seq('hiyoko', 0, 'u o b m', 'H') }],
    say: { bad: '「二列目、どこ行った」', ok: '「ちょっと、もこもこしてた」', good: '「足音が、ひとつに聞こえたぞ」', max: '「地面のほうが、合わせてきた」' } },
  { id: 'tapza', name: 'ねずみのタップ座', sub: 'はねる足音を、3びきでそろえる', bpm: 108, bpb: 4, end: 182, scene: 'tapza', loop: 16,
    color: '#a3283f', ink: '#ffe9b0',
    ev: seq('tapza', 16, 't t s t s s t w ' + 's f t w s f w t ' + 'f s w w f t s w ' + 'w f s w f f w s ' + 'f w f w s w f w', 'U'),
    prac: [
      { t: '座長が2拍ふんだら、\n次の2拍で同じステップ。', ev: seq('tapza', 0, 't t s s', 'U') },
      { t: '「タタタタン」は3連。\n1拍を3つに割って、4打。', ev: seq('tapza', 0, 'w t w t', 'U') },
      { t: '「タンタ、タンタ」は、はねて4打。', ev: seq('tapza', 0, 'f s f w', 'U') }],
    say: { bad: '「床が、いちばん拍手してた」', ok: '「チーズ代くらいは出そうだ」', good: '「幕が、閉まりたがらない」', max: '「足が六本に、見えなかった」' } },
  { id: 'mix5', name: 'リミックス4', sub: 'みんなで合わせる4つが、続けて来る', bpm: 116, bpb: 4, end: 208, scene: 'dango',
    color: '#d8892b', ink: '#2b1d2f',
    ev: [].concat(seq('dango', 4, 'n n a w n b w n a w n b', 'G'), seq('kingyo', 36, 'p q r q s r s q', 'E'), seq('hiyoko', 68, 'i m u o b j u o', 'H'), seq('tapza', 100, 's f w s f w f t', 'U'),
      seq('dango', 132, 'a w n b n w', 'G'), seq('tapza', 148, 's w f w', 'U'), seq('hiyoko', 164, 'i m u o', 'H'), seq('kingyo', 180, 's r s q', 'E'), [{ s: 'daien', k: 'daien', b: 197 }]),
    say: { bad: '「アンコールは、またこんど」', ok: '「客席も、いっしょにずれてた」', good: '「全員、整列。礼」', max: '「みんなの『ジャスト』が、トンと鳴った」' } },
];
T.joya = { cue: [[0, 'kati'], [1, 'kati'], [2, 'kati']], hit: [3] };
T.fin = { cue: [[0, 'don'], [1, 'don']], hit: [] };
T.hinode = { cue: [[0, 'rin'], [1, 'rin'], [2, 'rin']], hit: [3] };
T.end = { cue: [[0, 'pound'], [0, 'oni']], hit: [] };

// リミックスの中の「歌う高さ」を、そのとき鳴っている和音に合わせる
const fitPitch = (id, ev) => { if (typeof AMAP === 'undefined' || !AMAP.ch[id]) return; const ch = AMAP.ch[id], at = b => { let k = ch[0][1]; for (const q of ch) if (q[0] <= b + .01) k = q[1]; return k.map(m => m % 12); };
  const near = (p, b, len = 0) => { let ok = at(b); for (let t = b + 1; t < b + len; t++) { const w = ok.filter(x => at(t).includes(x)); if (w.length) ok = w; } let r = p, d = 99; for (let m = p - 5; m <= p + 6; m++) if (ok.includes(m % 12) && Math.abs(m - p) < d) { d = Math.abs(m - p); r = m; } return r; };
  for (const e of ev || STAGES.find(s => s.id === id).ev) if (e.s === 'whale') e.n = e.n.map(([o, l, a, r]) => [o, l, near(a, e.b + o, l), near(r, e.b + e.gap + o, l)]); else if (e.s === 'hyaku') e.n = e.n.map(([o, p]) => [o, near(p, e.b + o)]); }; fitPitch('mix')

// 並び順。5つで1列、下から上へ
const ORDER = 'kaba maki yagi panda mix4 jizo ashika kappa tako mix2 sento bijutsu yuki tokoro mix3 dango kingyo tapza hiyoko mix5 kai whale hyaku mochi mix clock'.split(' '); /* 26個目からはワールド6 */ STAGES.sort((a, b) => ORDER.indexOf(a.id) - ORDER.indexOf(b.id));
// 譜面を、鳴らす音 cues と、押す場所 notes にひらく
function expand(evs) {
  const cues = [], notes = [];
  const firstOf = {}; evs.forEach(e => { firstOf[e.s] ??= e; });
  evs.forEach((e, ei) => {
    e.notes = [];
    if (e.s === 'zura') { if (e.k === 'z') cues.push({ b: e.b - 1, s: 'zura' }); else if (e.d) cues.push({ b: e.b - 1, s: 'modo' }); return; } // ズラシの声
    const add = n => { n.ev = e; e.notes.push(n); notes.push(n); };
    if (e.s === 'whale') e.n.forEach(([o, l, a, r], i) => { cues.push({ b: e.b + o, s: 'call', p: a, len: l }); add({ b: e.b + e.gap + o, b2: e.b + e.gap + o + l, p: r, i }); });
    else if (e.k === 'h') e.n.forEach(([o, p], i) => { cues.push({ b: e.b + o, s: 'bell', p }); add({ b: e.b + 4 + o, p, i }); });
    else if (e.k === 'a') { [0, 1].forEach(o => cues.push({ b: e.b + o, s: 'toss' })); e.n.forEach((o, i) => { add({ b: e.b + o, i }); const d = e.iv[i], t = e.b + o; if (d === 2) cues.push({ b: t, s: 'piL' }); else if (d === 1) cues.push({ b: t, s: 'pi1' }); else if (d === 1.5) [0, .5, 1].forEach(q => cues.push({ b: t + q, s: q ? 'pi2' : 'pi1' })); else if (d === .5) [0, .25].forEach(q => cues.push({ b: t + q, s: 'pi2' })); }); }
    else if (e.k === 'j') { const a = e.b + e.o; // 速い鈴の1拍前に「！」。前の足が止まる拍と重なるなら半拍あと
      if (e.d <= .5) { const p = evs[ei - 1], end = p && p.k === 'j' ? p.b + p.o + 4 * p.d : -9, r = a - 2 * e.d, y = end > r - 1.01 ? r - .5 : r - 1; if (y >= 0) cues.push({ b: y, s: 'yo', a }); }
      [-2, -1].forEach(q => cues.push({ b: a + q * e.d, s: 'rin' })); [0, 1, 2, 3].forEach(q => cues.push({ b: a + q * e.d, s: 'moku' })); add({ b: a, b2: a + 4 * e.d, i: 0 }); }
    else if (e.k === 'P' || e.k === 'S') { [0, 1].forEach(q => cues.push({ b: e.b + q, s: 'ton' })); const o = e.k === 'P' ? 3 : 2; [0, 1, 2].forEach(q => cues.push({ b: e.b + o + q / 3, s: 'ten' })); add({ b: e.b + 2, b2: e.b + o + 1, i: 0 }); }
    else if (e.k === 'Ga' || e.k === 'Gb') { cues.push({ b: e.b, s: 'see' }, { b: e.b + 1, s: 'noo' }); add({ b: e.b + 2, b2: e.b + 4, i: 0 }); }
    else if (e.k === 'Ml') { [0, 1].forEach(q => cues.push({ b: e.b + q, s: 'gogo' })); add({ b: e.b + 2, b2: e.b + 3.5, i: 0 }); }
    else { const t = T[e.k], u = e.u || 1; t.cue.forEach(([o, s, l]) => { if (o >= 0 || e.b > 0) cues.push(l ? { b: e.b + o * u, s, len: l * u } : { b: e.b + o * u, s }); }); t.hit.forEach((o, i) => add({ b: e.b + o * u, i })); if (t.hold) add({ b: e.b + t.hold[0], b2: e.b + t.hold[1], i: 0 }); }
  });
  cues.sort((a, b) => a.b - b.b); notes.sort((a, b) => a.b - b.b);
  return { evs, cues, notes };
}

// 小節ごとにテンポが変わる曲のための、拍と秒の対応
function tempo(stage) {
  if (!stage.bpms) { const sp = 60 / stage.bpm; return { t: b => b * sp, b: t => t / sp, sp: () => sp }; }
  const q = stage.bpb, m = [0]; stage.bpms.forEach(x => m.push(m[m.length - 1] + 60 / x * q)); const n = stage.bpms.length, sp = i => 60 / stage.bpms[Math.max(0, Math.min(n - 1, i))];
  return { t: b => { const i = Math.max(0, Math.min(n, Math.floor(b / q))); return m[i] + (b - i * q) * sp(i); }, b: t => { let i = 0; while (i < n && t >= m[i + 1]) i++; return i * q + (t - m[i]) / sp(i); }, sp: b => sp(Math.floor(b / q)) };
}
// 押したときに鳴る音程。いまの和音の中から、前の音に近いところを上がり下がりする
// 練習など、旋律の表(tones.js)がない所で使う。和音の音をなめらかにたどる
function tune(notes, ch, loop) {
  let p = 77, up = 1; for (const n of notes) { const b = loop ? n.b % loop : n.b; let k = null; for (const q of ch) { if (q[0] <= b + .01) k = q[1]; else break; } if (!k) continue;
    const pool = []; for (let m = 71; m <= 86; m++) if (k.some(x => (x - m) % 12 === 0)) pool.push(m); const c = pool.filter(m => up > 0 ? m > p : m < p); if (!c.length || Math.abs((c[up > 0 ? 0 : c.length - 1]) - p) > 7) up = -up; const c2 = pool.filter(m => up > 0 ? m > p : m < p); p = c2.length ? (up > 0 ? c2[0] : c2[c2.length - 1]) : pool[0]; n.tone = p; } }
// 主旋律(mel: [拍, 長さ, 高さ])から、押した音の高さを決める
const lineOf = (notes, mel, ch) => { const med = [...mel.map(q => q[2])].sort((a, b) => a - b)[mel.length >> 1], sh = Math.round((78 - med) / 12) * 12, fold = m => { m += sh; while (m > 87) m -= 12; while (m < 70) m += 12; return m; }, at = b => { let k = ch[0][1]; for (const q of ch) if (q[0] <= b + .01) k = q[1]; else break; return [...new Set(k.map(m => m % 12))]; }; let prev = null, pb = -9;
  const pick = b => { let i = -1; for (let j = 0; j < mel.length; j++) if (mel[j][0] <= b + .17) i = j; else break; const c = mel[i], nx = mel[i + 1]; if (c && Math.abs(c[0] - b) <= .17) return fold(c[2]); const k = at(b), cur = c && b < c[0] + Math.max(c[1], 1) + .5 ? fold(c[2]) : null, to = nx && nx[0] - b < 4 ? fold(nx[2]) : cur ?? 78, from = prev != null && b - pb < 3 ? prev : cur ?? to; let best = null, bs = 1e9;
    for (let m = 70; m <= 87; m++) { if (!k.includes(m % 12)) continue; const sc = Math.abs(m - (from + to) / 2) + (cur != null && Math.abs(m - cur) === 1 ? 6 : 0) + (k.some(x => (m - x + 144) % 12 === 1) ? 2 : 0) + ((to - from) * (m - from) < 0 ? 3 : 0) + (m === from ? 4 : 0) + (Math.abs(m - from) > 7 ? 6 : 0); if (sc < bs) { bs = sc; best = m; } } return best ?? cur ?? 78; };
  for (const n of notes) { const m = pick(n.b); prev = m; pb = n.b; let r = m; if (n.b2 != null) { r = pick(n.b2); if (r === m) { const k = at(n.b2); for (let q = m + 3; q <= Math.min(88, m + 9); q++) if (k.includes(q % 12)) { r = q; break; } } prev = r; pb = n.b2; } n.tone = m; n.tone2 = r; } };
// 本番の押した音は、曲の主旋律の音にする。並びが変わるステージは、その場で決める。表は tools/music/tones.js が作る
const melody = (id, notes) => { if (typeof MELS !== 'undefined' && MELS[id]) return lineOf(notes, MELS[id], AMAP.ch[id]); const t = typeof TONES !== 'undefined' && TONES[id]; if (!t || t.length !== notes.length * 2) return; notes.forEach((n, i) => { n.tone = t.charCodeAt(i * 2) + 22; n.tone2 = t.charCodeAt(i * 2 + 1) + 22; }); };
