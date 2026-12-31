// ワールド6〜10。ズラシは○○2だけに入れる。ズラシ：札が出たあと、フレーズがまるごと半拍（または16分）うしろへずれる
// 新しい場面の型。hold は [押す, 離す]
const LN = {}; const def = (pre, o) => { for (const [k, [cue, hit, len, hold]] of Object.entries(o)) { T[pre + k] = { cue, hit: hit || [], hold }; LN[pre + k] = len; } };
const at3 = (n, ...bs) => bs.map((b, i) => [b, Array.isArray(n) ? n[Math.min(i, n.length - 1)] : n]);
const CN = ['cnA', 'cnB', 'cnC'];
def('R', { a: [at3(CN, 0, 1, 2), [3], 4], b: [at3(CN, 0, .75, 1.5), [2.25], 4], c: [at3(CN, 0, .5, 1), [1.5], 2], e: [at3(CN, 0, .25, .5), [.75], 2] }); // ロケット：3つ数えて、同じ間で発射
def('V', { a: [at3(['cho', 'kiC'], 0, J), [2, 2 + J], 4], b: [at3('kiC', 0, 1 / 3, J), [1], 2], c: [[[0, 'choL']], [1 + 1 / 3], 2], d: [at3(['cho', 'kiC', 'cho', 'kiC'], 0, J, 1, 1 + J), [2, 2 + J, 3, 3 + J], 4] }); // 床屋：1拍を3つに割る
def('F', { r: [[[0, 'shuR']], [1], 2], l: [[[0, 'shuL']], [1.5], 2], d: [[[0, 'shuR'], [.25, 'shuR']], [1, 1.25], 2], s: [[[0, 'kemu']], [2.75], 4], x: [[[0, 'shuX'], [1, 'shuL']], [1.75, 2.5], 4] }); // 忍者
def('D', { a: [[[-1, 'hiA'], [0, 'nawa'], [2, 'nawa']], [0, 2], 4], b: [[[-1, 'hiB'], [-.5, 'hiB'], [0, 'nawa'], [1, 'nawa'], [2, 'nawa'], [3, 'nawa']], [0, 1, 2, 3], 4], c: [[[-1, 'hiC'], [-.75, 'hiC'], [-.5, 'hiC'], [0, 'nawa'], [1.5, 'nawa'], [3, 'nawa']], [0, 1.5, 3], 4], r: [[[-1, 'hiR']], [], 4] }); // 大縄：回る速さが変わる
const ec = (n, bs, g = 4) => [at3(n, ...bs), bs.map(b => b + g), g * 2]; // お手本のあと、同じ形で返す
def('A', { a: ec('juu', [0, 1.5, 3]), b: ec('juu', [0, .75], 2), c: ec('juu', [0, .75, 1.5, 2.25, 3]), d: ec('juu', [0, .5, 1.25], 2), e: ec('juu', [0, 1], 2) }); // たこ焼き：8分3つ・16分3つのかたまり
def('I', { n: [[[0, 'bun'], [1.5, 'bun']], [3], 4], t: [[[0, 'bunS'], [1, 'bunS']], [2], 3], q: [[[0, 'bunQ']], [.75], 2], d: [[[0, 'bunD'], [.75, 'bunD']], [1.5, 2.25], 3], w: [[[0, 'bunW'], [1.5, 'bunW'], [3, 'bunW']], [4.5], 6], r: [[], [], 1] }); // カメレオン：3拍で1回りする虫
def('J', { a: [[[0, 'hasA'], [1, 'hasA'], [2.5, 'shin'], [3, 'shin'], [3.5, 'shin']], [], 6, [2, 4]], b: [[[0, 'hasB'], [1, 'hasB'], [2.5, 'shin'], [3, 'shin']], [], 4, [2, 3.5]], c: [[[0, 'hasA'], [.5, 'hasA'], [1, 'hasA']], [1.5], 2] }); // 棒高跳び：棒をついて押し、てっぺんで離す
def('X', { a: ec('ponT', [0, 1, 1.5, 2]), b: ec('ponT', [0, .75, 1.5, 2.5, 3]), c: ec('ponT', [.5, 1.5, 2, 3]), d: ec('ponT', [0, .25, .75, 1.5, 2.25, 3]), e: ec('ponT', [.5, 1.25, 2, 2.75, 3.5]), f: ec('ponT', [0, .75], 2), g: ec('ponT', [.5, .75, 1.5], 2) }); // 腹つづみ
def('P', { a: [[[0, 'puu']], [2], 4], b: [at3('pu', 0, .5, 1), [3.5], 4], c: [at3('pu', 0, .5), [1.5, 2], 4], d: [[[0, 'puu'], [1, 'pu']], [2.5, 3.5], 4] }); // 交通整理：小節の頭を食う
def('Q', { a: [at3('konS', 0), [1], 2], b: [at3('konR', 0, .5), [2, 2.5], 4], c: [at3('konR', 0, .25, .5), [2, 2.25, 2.5], 4], d: [at3('konR', 0, .25, .5, .75), [2, 2.25, 2.5, 2.75], 4], e: [at3('konR', 0, .75), [2, 2.75], 4] }); // 貝わり：16分
def('W', { a: [at3('piiH', 0, 1), [2, 3], 4], b: [at3('puuL', 0, 1), [2.5, 3.5], 4], c: [at3('piiH', 0, .5, 1), [2, 2.5, 3], 4], d: [at3('puuL', 0, .5, 1), [2.5, 3, 3.5], 4] }); // へび：高い音は表、低い音は裏
def('Z', { a: [at3('donS', 0, 1), [2, 3], 4], b: [at3('donS', 0, J, 2 * J), [2, 2 + J, 2 + 2 * J], 4], c: [at3('donS', 0, .5, 1, 1.5), [2, 2.5, 3, 3.5], 4] }); // 獅子舞：2拍を2・3・4つに割る
def('S', { a: [at3('poko', 0), [], 4, [1, 2]], b: [at3('poko', 0, .5), [], 4, [1, 2.5]], c: [at3('poko', 0, .25, .5), [], 4, [1, 3.5]], d: [at3('pokoH', 0), [1], 2] }); // フグ：あわの数で、ふくらむ長さ
def('O', { a: [[[0, 'gata'], [.5, 'goto']], [2], 4], b: [[[0, 'gata'], [.5, 'goto'], [1, 'gata']], [2, 2.5], 4], c: [[[0, 'kii']], [1], 2], d: [[[0, 'tetsu'], [1, 'tetsu']], [2, 2.5, 3], 4] }); // トロッコ
// ルールが1つだけの、単純な3つ。並び方だけで遊ばせる
def('hk', { a: [at3('kami', 0), [1], 2], b: [at3('kami', 0, 1), [1, 2], 2], c: [at3('kami', 0, 1.5, 3), [1, 2.5, 4], 4], d: [at3('kami', 0, .5), [1, 1.5], 2], e: [at3('kami', .5), [1.5], 2], r: [[], [], 2] }); // ハンコ：紙の1拍あと
def('kt', { a: [at3('kaki', 0), [1, 2, 3], 4], b: [at3('kaki', 0, .25), [1, 1.5, 2], 4] }); // くぎ打ち：いつも3回
def('mg', { a: [at3('bui', 0), [1.5], 2], c: [at3('bui', 0, 1, 2, 3), [1.5, 2.5, 3.5, 4.5], 4], r: [[], [], 2] }); // 新聞：いつも裏
for (const n of [6, 7, 8, 9, 10]) T['fin' + n] = { cue: at3('don', 0, 1, 2), hit: [3] };
// 並べる。前の書き方（seq）と同じ長さの決まりを使う
const LENof = (pre, w) => LN[pre + w] ?? (/[CGEHU]/.test(pre) ? L4[pre + w] || 4 : LEN[w]);
const sq = (s, from, row, pre) => { let b = from; return row.trim().split(/\s+/).map(w => { const e = { s, k: pre === 't' && w !== 't' ? w : pre + w, b }; b += LENof(pre, w); return e; }); };
// [始まり, 終わり, ずらす量] のあいだの譜面を、うしろへずらす
const zz = (ev, spans) => { const o = ev.map(e => { const z = spans.find(([a, b]) => e.b >= a && e.b < b); return z ? { ...e, b: e.b + z[2], z: z[2] } : e; }); for (const [a, b, d] of spans) { o.push({ s: 'zura', k: 'z', b: a + d, d }); o.push({ s: 'zura', k: 'm', b, d: ev.some(e => e.b >= b) ? d : 0 }); } return o.sort((p, q) => p.b - q.b); };
const PF = { kaba: 'K', maki: 'M', yagi: 'Y', panda: 'N', kappa: 'C', sento: '', bijutsu: 'b', yuki: 'y', tokoro: 't', dango: 'G', kingyo: 'E', tapza: 'U', hiyoko: 'H', roket: 'R', kani: 'V', ninja: 'F', daruma: 'D', yaki: 'A', kame: 'I', bou: 'J', tanuki: 'X', ahiru: 'P', rakko: 'Q', hebi: 'W', shishi: 'Z', fugu: 'S', hamu: 'O', hanko: 'hk', kitsu: 'kt', mogu: 'mg' };
const S2 = (s, from, row) => sq(s, from, row, PF[s]);
// 曲の終わり（to）まで、後半のことばを順番を変えながら続ける
const SF = (s, row, to = 176, tail = '') => { const pre = PF[s], w = row.trim().split(/\s+/), h = w.slice(w.length >> 1), o = []; let b = 16; for (let i = 0; i < 400; i++) { const k = i < w.length ? w[i] : h[(i * 5 + (i / 7 | 0)) % h.length], l = LENof(pre, k); if (b + l > to) { if (i >= w.length && to - b < 2) break; if (i > 380) break; continue; } o.push(k); b += l; if (b >= to) break; } return S2(s, 16, o.join(' ') + ' ' + tail); };
const base = id => STAGES.find(s => s.id === id);
const two_ = (id, o) => { const b = base(id); STAGES.push({ ...b, id: id + '2', base: id, name: b.name + '2', ...o }); };

/* ---------- ワールド6：半拍のズラシ ---------- */
two_('kaba', { sub: '夜のプール。途中から、返す拍が半拍ずれる', bpm: 148, tint: '#8f8fe0', color: '#6a5bc0', ink: '#ffffff',
  ev: zz(SF('kaba', 'u k k u k k f u k k k k ' + 'd k k u k k f d u k k ' + 'k k k k d u f k k d k k ' + 'd u k k d f k k k k u ' + 'k k d k k d f k k d d'), [[48, 64, .5], [96, 112, .5], [128, 144, .5]]),
  prac: [{ ev: S2('kaba', 0, 'u k k d u') }, { ev: zz(S2('kaba', 0, 'u u u k k'), [[8, 16, .5]]) }],
  say: { bad: '「夜のほうが、水、こわい」', ok: '「半分は、浮いてたよ」', good: '「おとなの返し方だねえ」', max: '「月まで、とんとん、いった」' } });
// 停電：この間は画面がまっ暗。数える音だけで発射する
const teiden = (ev, ...rs) => { rs.forEach(([a, z]) => ev.forEach(e => { if (e.b >= a && e.b < z) e.dark = 1; })); return ev; };
STAGES.push({ id: 'roket', name: 'ねこのロケット基地', sub: '3つ数えた間かくのまま、発射する。途中で停電', bpm: 126, bpb: 4, end: 182, scene: 'roket', loop: 16, color: '#3b4fa8', ink: '#ffffff',
  ev: teiden(S2('roket', 16, 'a a a a a b a b ' + 'c c a b c c b b a c c b ' + 'c c a b c c c c a b c c ' + 'b a c c b b c c a b ' + 'b c c b a c c b'), [56, 72], [84, 104], [116, 140], [148, 176]),
  prac: [{ ev: S2('roket', 0, 'a a a a') }, { ev: S2('roket', 0, 'b b a b') }, { ev: S2('roket', 0, 'c c b c c a') }, { ev: teiden(S2('roket', 0, 'b c c a b'), [0, 16]) }],
  say: { bad: '「また、池に落ちたにゃ」', ok: '「大気けんは、ぬけたにゃ」', good: '「軌道、ぴったり」', max: '「月の裏がわにも、肉球のあと」' } });
STAGES.push({ id: 'ahiru', name: 'アヒルの交通整理', sub: '車を止める。小節の頭を、待たずに入る', bpm: 120, bpb: 4, end: 182, scene: 'ahiru', loop: 16, color: '#f0b92e', ink: '#2b1d2f',
  ev: SF('ahiru', 'a a a b a a b b ' + 'c a c b c c b a ' + 'd a d b c d b b ' + 'c d b c d d c b'),
  prac: [{ ev: S2('ahiru', 0, 'a a a a') }, { ev: S2('ahiru', 0, 'b b b b') }, { ev: S2('ahiru', 0, 'c d c d') }],
  say: { bad: '「交差点が、池になった」', ok: '「ガーガー、よし。だいたいよし」', good: '「信号より、信用できる」', max: '「町じゅうの車が、おじぎした」' } });
/* ---------- ワールド7：3連と16分 ---------- */
STAGES.push({ id: 'rakko', name: 'ラッコの貝わり', sub: '母さんがたたいた数だけ、おなかの上でたたく', bpm: 118, bpb: 4, end: 182, scene: 'rakko', loop: 16, color: '#3aa6b8', ink: '#ffffff',
  ev: SF('rakko', 'a a b a a b c b a a c ' + 'd b c a a d e b c ' + 'e d c a a e d d ' + 'c e a a d c e'),
  prac: [{ ev: S2('rakko', 0, 'a a b a a b') }, { ev: S2('rakko', 0, 'c c d d') }, { ev: S2('rakko', 0, 'e b e b') }],
  say: { bad: '「おなかを、たたいただけ」', ok: '「ふたつ割れて、ひとつ流れた」', good: '「波のほうが、ついてきた」', max: '「真珠まで、出てきちゃった」' } });
STAGES.push({ id: 'kani', name: 'カニの床屋', sub: '1拍を3つに割って、チョキチョキ切る', bpm: 116, bpb: 4, end: 182, scene: 'kani', loop: 16, color: '#e0644a', ink: '#ffffff',
  ev: SF('kani', 'a a b b a a a b b ' + 'c c a b b c c d a ' + 'd b c a c b d b b c b ' + 'c c d c b a d c c d ' + 'b c d c c a d d d b c'),
  prac: [{ ev: S2('kani', 0, 'a a a a') }, { ev: S2('kani', 0, 'b b b b b b b b') }, { ev: S2('kani', 0, 'c b c b c c a') }],
  say: { bad: '「耳は、切ってないよ。たぶん」', ok: '「帽子をかぶれば、平気さ」', good: '「お客さん、風が似合うね」', max: '「毛のほうが、列にならんだ」' } });
two_('ashika', { sub: '夜の海のショー。笛のあとが、もっと細かい', bpm: 130, tint: '#7f8fe8', color: '#2f55b8', ink: '#ffffff',
  ev: zz(ashika(16, 16, [[1, 1, 1.5, 1.5, 1, 2, 2], [.5, .5, 1, 1.5, .5, 2, 1, 1, 2], [1.5, 1.5, 1, 1, .5, .5, 1, 1, 2], [1.5, .5, 1.5, .5, 1, 1, 1.5, 1.5, 1], [.5, .5, .5, .5, 1, 1, 1.5, 1.5, 1, 1],
    [1.5, 1.5, .5, .5, 1, 1.5, 1.5, 1, 1], [1, .5, .5, 1.5, 1.5, 1, .5, .5, 1, 1], [1.5, .5, .5, .5, 1, 1.5, 1.5, 1, .5, .5], [.5, .5, 1.5, 1.5, .5, .5, 1, 1, 1.5, .5], [1.5, 1.5, .5, .5]]), [[48, 64, .5], [112, 128, .5]]),
  prac: [{ ev: ashika(0, 16, [[1, .5, .5, 1, .5, .5, 1, 1, 2]]) }, { ev: ashika(0, 16, [[1.5, .5, 1.5, .5, 1, 1, 1, 1]]) }],
  say: { bad: '「ボール、どこ。くらい」', ok: '「お客さんは、星だと思ってる」', good: '「魚、箱ごとあげよう」', max: '「灯台が、よけて光った」' } });
STAGES.push({ id: 'ninja', name: '忍者ガエル', sub: '右の手裏剣は表、左の手裏剣は裏ではじく', bpm: 134, bpb: 4, end: 182, scene: 'ninja', loop: 16, color: '#3f8f5f', ink: '#ffffff',
  ev: SF('ninja', 'r r r r l l r l r r l r r l l r ' + 'd r l r s d l r d s l l ' + 'x r l d d x s r l l d ' + 's x d d l r x s d l ' + 'x d l s d d x l l s'),
  prac: [{ ev: S2('ninja', 0, 'r r r r l l l l') }, { ev: S2('ninja', 0, 'd r d l d r d l') }, { ev: S2('ninja', 0, 's r l s x') }],
  say: { bad: '「おでこは、的ではない」', ok: '「三本に二本。まあ、忍べた」', good: '「うしろにも、目があるケロ」', max: '「手裏剣が、弟子入りした」' } });
/* ---------- ワールド8：速さと、3つ取り ---------- */
STAGES.push({ id: 'hebi', name: 'へびの壺', sub: '高い笛は表で、低い笛は裏で、へびが伸びる', bpm: 124, bpb: 4, end: 182, scene: 'hebi', loop: 16, color: '#b8582e', ink: '#ffffff',
  ev: SF('hebi', 'a a b a b b a b ' + 'c a d b c b d a ' + 'd d c b a d c d ' + 'c d b c d a d c'),
  prac: [{ ev: S2('hebi', 0, 'a a a a') }, { ev: S2('hebi', 0, 'b b a b') }, { ev: S2('hebi', 0, 'c d c d') }],
  say: { bad: '「へびが、結び目になった」', ok: '「壺から、顔だけは出た」', good: '「しっぽまで、のってたね」', max: '「笛のほうが、踊りだした」' } });
STAGES.push({ id: 'daruma', name: 'だるまの大縄', sub: '合図の数で、縄の回る速さが変わる', bpm: 128, bpb: 4, end: 182, scene: 'daruma', loop: 16, color: '#d8392e', ink: '#ffffff',
  ev: SF('daruma', 'a a a b a b a b ' + 'c c a c b c b c ' + 'r b c c a c b r ' + 'c c b b c a c r ' + 'b c b c c b c b'),
  prac: [{ ev: S2('daruma', 0, 'a a b b') }, { ev: S2('daruma', 0, 'c c c c') }, { ev: S2('daruma', 0, 'b r b r') }],
  say: { bad: '「七回ころんだ。あと一回」', ok: '「手も足もないのに、えらい」', good: '「縄のほうが、目を回した」', max: '「両目とも、入れておこう」' } });
two_('dango', { sub: '岩の谷。笛と岩が、ずれて来る', bpm: 134, tint: '#ff9f8f', color: '#a8453f', ink: '#ffffff',
  ev: zz(SF('dango', 'n w w a w n n a w ' + 'a w w n a w a w ' + 'w a n w w a a w n ' + 'a w a w n a w w a ' + 'w w a a n w a w w w'), [[48, 64, .5], [96, 112, .5], [144, 160, .5]]),
  prac: [{ ev: S2('dango', 0, 'w w a w w a') }, { ev: zz(S2('dango', 0, 'n n a n w a'), [[8, 16, .5]]) }],
  say: { bad: '「谷が、ひとつ増えた」', ok: '「番号！　……三！」', good: '「岩が、道をゆずったな」', max: '「四ひきとも、傷ひとつなし」' } });
STAGES.push({ id: 'yaki', name: 'はりねずみのたこ焼き', sub: '焼ける音の間かくどおりに、くるっと返す', bpm: 120, bpb: 4, end: 182, scene: 'yaki', loop: 16, color: '#e08a2e', ink: '#2b1d2f',
  ev: SF('yaki', 'a a b b b e a ' + 'c b d a d b ' + 'c c d b d d ' + 'a d d c b b b d ' + 'c d d a c'),
  prac: [{ ev: S2('yaki', 0, 'a a') }, { ev: S2('yaki', 0, 'b b b e') }, { ev: S2('yaki', 0, 'c d d') }],
  say: { bad: '「炭になったのは、おまけだよ」', ok: '「中は、とろとろ。外も」', good: '「針より、手が速いねえ」', max: '「たこが、よろこんで入ってる」' } });
/* ---------- ワールド9：3拍で回る ---------- */
STAGES.push({ id: 'shishi', name: '獅子舞の歯がため', sub: '2拍を、2つにも3つにも4つにも割る', bpm: 132, bpb: 4, end: 182, scene: 'shishi', loop: 16, color: '#c8322e', ink: '#ffffff',
  ev: SF('shishi', 'a a c c b b a b ' + 'c b a b c b b c ' + 'b a c b b c a b ' + 'c b c b a b c b'),
  prac: [{ ev: S2('shishi', 0, 'a a c c') }, { ev: S2('shishi', 0, 'b b b b') }, { ev: S2('shishi', 0, 'a b c b') }],
  say: { bad: '「頭をかむ前に、舌をかんだ」', ok: '「福は、半分こぼれたよ」', good: '「歯の音で、年が明けたね」', max: '「中の人も、泣いていた」' } });
STAGES.push({ id: 'kame', name: 'カメレオンの昼ごはん', sub: '3拍で回る虫を、舌でつかまえる', bpm: 138, bpb: 4, end: 182, scene: 'kame', loop: 12, color: '#4a9f4a', ink: '#ffffff',
  ev: SF('kame', 'n n n n t t t t n q q n q q ' + 't t t t w w n q q ' + 'w w t t t t q q n ' + 't d t t w w q q d q q t d t ' + 'd w t d w q q w d t d q q'),
  prac: [{ ev: S2('kame', 0, 'n n n') }, { ev: S2('kame', 0, 't t t t') }, { ev: S2('kame', 0, 'q q q q n') }, { ev: S2('kame', 0, 'w d d') }],
  say: { bad: '「きょうは、空気がごはん」', ok: '「腹、五分目。色も、五分目」', good: '「舌が、巻き尺みたいだった」', max: '「虫のほうが、入ってきた」' } });
STAGES.push({ id: 'fugu', name: 'フグの風船', sub: 'あわの数だけふくらんで、裏でしぼむ', bpm: 126, bpb: 4, end: 182, scene: 'fugu', loop: 16, color: '#2f7fc0', ink: '#ffffff',
  ev: SF('fugu', 'a a b a b b d d a ' + 'c b c d d a c b ' + 'c c d d b a c d d ' + 'b c d d c a b c'),
  prac: [{ ev: S2('fugu', 0, 'a a a a') }, { ev: S2('fugu', 0, 'b b b b') }, { ev: S2('fugu', 0, 'c d d c d d') }],
  say: { bad: '「しぼんだまま、海の底」', ok: '「まあるく、なりかけた」', good: '「うちわになるのは、早いね」', max: '「海が、ひとつ、ふくらんだ」' } });
STAGES.push({ id: 'bou', name: 'ペンギンの棒高跳び', sub: '棒をついて押し、てっぺんで離す', bpm: 124, bpb: 4, end: 182, scene: 'bou', loop: 12, color: '#2f9fc8', ink: '#ffffff',
  ev: SF('bou', 'a c c b b c c a ' + 'b b c c a b c ' + 'b c b a c c b ' + 'b b a b c c a c ' + 'b a b b a c c c b b'),
  prac: [{ ev: S2('bou', 0, 'a a') }, { ev: S2('bou', 0, 'b b b') }, { ev: S2('bou', 0, 'c c b c c') }],
  say: { bad: '「棒だけ、こえたね」', ok: '「おしりが、すこし、さわった」', good: '「飛べない鳥とは、言わせない」', max: '「審判が、バーを見失った」' } });
/* ---------- ワールド10：ぜんぶ ---------- */
STAGES.push({ id: 'tanuki', name: 'たぬきの腹つづみ', sub: '目ではなく耳で。16分まじりの節をまねる', bpm: 112, bpb: 4, end: 182, scene: 'tanuki', loop: 16, color: '#8a5a34', ink: '#ffffff',
  ev: SF('tanuki', 'a a f f b ' + 'c b f g c ' + 'd e g g b ' + 'e d f g e ' + 'd g g e d'),
  prac: [{ ev: S2('tanuki', 0, 'a a') }, { ev: S2('tanuki', 0, 'b f f') }, { ev: S2('tanuki', 0, 'c g g') }],
  say: { bad: '「それは、おなかの虫だね」', ok: '「三こ山むこうまで、聞こえた」', good: '「ぽんと鳴って、月が出た」', max: '「化けたのは、太鼓のほうさ」' } });
const HB = Array.from({ length: 48 }, (_, i) => +(i < 4 ? 122 : i < 16 ? 122 + (i - 4) * 2.5 : i < 24 ? 152 - (i - 16) * 4.5 : i < 42 ? 116 + (i - 24) * 3.2 : 173.6).toFixed(3));
STAGES.push({ id: 'hamu', name: 'ハムスターのトロッコ', sub: '下って速く、上って遅く。レールの切れ目を跳ぶ', bpm: 122, bpms: HB, bpb: 4, end: 182, scene: 'hamu', loop: 16, color: '#a8683a', ink: '#ffffff',
  ev: SF('hamu', 'a a b a c c d b c c ' + 'd b c c a d b c c d ' + 'b d c c b d c c c c ' + 'd b c c d d b c c'),
  prac: [{ ev: S2('hamu', 0, 'a a b b') }, { ev: S2('hamu', 0, 'c c a c c b') }, { ev: S2('hamu', 0, 'd d d d') }],
  say: { bad: '「トロッコだけ、先に着いた」', ok: '「ほっぺの種は、無事だった」', good: '「坂の気もちが、わかるんだね」', max: '「レールが、あとから敷かれた」' } });
two_('tokoro', { sub: '祭りの夜。ためるひまもなく、ずれて来る', bpm: 136, tint: '#d08fd8', color: '#8a3f9f', ink: '#ffffff',
  ev: zz(SF('tokoro', 'P S t t S P t t S ' + 'S t t S P t t t t S ' + 't t S P S t t S t t P ' + 'S t t t t S ' + 'S t t S t t t t P', 156).concat([{ s: 'tokoro', k: 'fin', b: 160 }]), [[48, 60, .5], [96, 112, .5]]),
  prac: [{ ev: S2('tokoro', 0, 'S t t S t t') }, { ev: zz(S2('tokoro', 0, 'P t t S t t'), [[8, 16, .5]]) }],
  say: { bad: '「麺ではない。こなごなだ」', ok: '「箸でつかめる。上出来だ」', good: '「のれんを、分けてやろう」', max: '「師匠と、呼ばせてくれ」' } });
two_('mochi', { sub: '大みそかの大臼。鬼が、本気を出す', bpm: 142, tint: '#ff9a8a', color: '#8f2438', ink: '#ffffff',
  ev: mochi(16, 'n x|n x|n t|n x|x n|n t|x x|n r|' + 'n t|x t|n x|x x|n t|x t|x x|n r|' + 'x r|n t|r x|x t|' + 'x x|x t|n t|x x|t t|n r|x t|x x|' + 'x t|x x|t t|x r|x t|t x|x x|t n').concat([{ s: 'mochi', k: 'end', b: 160 }]),
  prac: [{ ev: mochi(0, 'n x|x n|n x|x x') }, { ev: mochi(0, 'n t|x t|n t|t n') }],
  say: { bad: '「ゆび、数えてみろ」', ok: '「もち、だいたい白い」', good: '「鬼の、嫁にこないか」', max: '「もう、おまえが鬼だ」' } });

/* ---------- 単純な3つ（ワールド8・9・10の1つ目） ---------- */
STAGES.push({ id: 'hanko', name: 'ハンコ屋のアライグマ', sub: '紙が来たら、1拍あとに押す。それだけ', bpm: 128, bpb: 4, end: 182, scene: 'hanko', loop: 16, color: '#d8574a', ink: '#ffffff',
  ev: SF('hanko', 'a a a a a a b b ' + 'a b a e a e b b ' + 'd a d a d b e e ' + 'c c a b c r a ' + 'd d b c e b c d r ' + 'c b d e c c b d a e d b'),
  prac: [{ ev: S2('hanko', 0, 'a a a a b b a a') }, { ev: S2('hanko', 0, 'c c d e d e') }],
  say: { bad: '「それ、つくえに押してるよ」', ok: '「名前は、読める。だいたい」', good: '「まっすぐ、まんまる、まっか」', max: '「役所から、弟子入りが来た」' } });
STAGES.push({ id: 'kitsu', name: 'くぎ打ちキツツキ', sub: '合図のあとは、いつも3回。曲が止まっても3回', bpm: 132, bpb: 4, end: 182, scene: 'kitsu', loop: 16, color: '#5f8f3a', ink: '#ffffff',
  ev: SF('kitsu', 'a a a a a b a b ' + 'b a b b a b a a ' + 'b b a b b b a b ' + 'a b b a b a b b ' + 'b a b b a b b a'),
  prac: [{ ev: S2('kitsu', 0, 'a a a a') }, { ev: S2('kitsu', 0, 'b b a b') }],
  say: { bad: '「くぎが、虫ピンになった」', ok: '「すきま風は、サービスです」', good: '「三回で、きっちり入ったな」', max: '「森いちばんの、大黒柱だ」' } });
STAGES.push({ id: 'mogu', name: 'モグラの新聞配達', sub: '飛んでくる朝刊を、いつも裏拍で受ける', bpm: 152, bpb: 4, end: 182, scene: 'mogu', loop: 16, color: '#4a6fa8', ink: '#ffffff',
  ev: SF('mogu', 'a a a a c a a ' + 'c c a r a c ' + 'a a c c c r ' + 'c a c c a a c r ' + 'c c c a c r c a c'),
  prac: [{ ev: S2('mogu', 0, 'a a a a a a a a') }, { ev: S2('mogu', 0, 'c c a a c') }],
  say: { bad: '「一面が、おでこに写ってる」', ok: '「夕刊までには、くばれるね」', good: '「朝いちばんの、いい音だ」', max: '「あしたの新聞、もう届いた」' } });

/* ---------- リミックス ---------- */
const mk = (n, name, sub, bpm, ev, o) => STAGES.push({ id: 'mix' + n, name, sub, bpm, bpb: 4, end: 208, scene: ev[0].s === 'zura' ? ev[1].s : ev[0].s, ev, prac: null, ...o });
const F_ = (n, b = 197) => [{ s: 'fin' + n, k: 'fin' + n, b }], t2 = (tint, ev) => ev.map(e => ({ ...e, tint }));
const TI = id => base(id).tint;
mk(6, 'リミックス6', 'ワールド6の4つが、続けて来る', 138, [].concat(clock(4, 'L D L T D L D T', .5), t2(TI('kaba2'), S2('kaba', 36, 'u k k d f k k u d')), S2('roket', 68, 'a b c c a b c c a'), S2('ahiru', 100, 'a b c d b c d'),
  clock(132, 'D T L D', .5), S2('ahiru', 148, 'a c d a'), teiden(S2('roket', 164, 'c c b a c c'), [168, 180]), t2(TI('kaba2'), zz(S2('kaba', 180, 'k k d u d'), [[184, 192, .5]])), F_(6)), { color: '#4a4fb0', ink: '#ffffff', say: { bad: '「夜は、まだこれから」', ok: '「提灯が、半分ついた」', good: '「宵の口にしては、上出来」', max: '「一番星が、アンコールした」' } });
mk(7, 'リミックス7', 'ワールド7の4つが、続けて来る', 130, [].concat(S2('rakko', 4, 'a a b c e d a a b c'), S2('kani', 36, 'a b b c c d b c a c b'), t2(TI('ashika2'), ashika(68, 16, [[1, .5, .5, 1.5, 1.5, 1, 2, 2], [1.5, .5, 1, 1, 1.5, 1.5, 1, 1.5]])), S2('ninja', 100, 'r l d r s x l d r l s r').filter(e => e.b < 130),
  S2('rakko', 132, 'd c a a e'), S2('ninja', 148, 'd l x d r s'), S2('kani', 164, 'd c c b b a'), t2(TI('ashika2'), ashika(180, 16, [[1, .5, .5, 1, 1.5, 1.5, 1, 1]])), F_(7)), { color: '#c8643f', ink: '#ffffff', say: { bad: '「みんな、流されてった」', ok: '「川下で、だいたい会えた」', good: '「石まで、はねていたね」', max: '「川が、逆立ちした」' } });
mk(8, 'リミックス8', 'ワールド8の4つが、続けて来る', 134, [].concat(S2('hebi', 4, 'a b c d b c d'), S2('daruma', 36, 'b c c a b c b c'), t2(TI('dango2'), S2('dango', 68, 'w a w w a n w a w')).filter(e => e.b < 98), S2('hanko', 100, 'a b d a c c b b e d b d a'),
  S2('hebi', 132, 'd c b d'), S2('hanko', 148, 'c b d c e b'), t2(TI('dango2'), zz(S2('dango', 164, 'w a w w a'), [[164, 179, .5]])), S2('daruma', 181, 'c b c b').map(e => ({ ...e, b: e.b - 1 })), F_(8)), { color: '#b83a4a', ink: '#ffffff', say: { bad: '「金魚も、逃げてった」', ok: '「りんごあめ、半分あげる」', good: '「太鼓が、手をとめて見てた」', max: '「屋台が、列になって踊った」' } });
mk(9, 'リミックス9', 'ワールド9の4つが、続けて来る', 144, [].concat(S2('shishi', 4, 'a b c b a b c b'), S2('kitsu', 36, 'a a b b a b b'), S2('fugu', 68, 'a b c d d b c'), S2('bou', 100, 'a b c c b b c c b'),
  S2('shishi', 132, 'b c b a'), S2('kitsu', 148, 'b a b'), S2('bou', 164, 'b c c b b'), S2('fugu', 180, 'b d d c'), F_(9)), { color: '#3a5a9f', ink: '#ffffff', say: { bad: '「月が、くもに帰った」', ok: '「だんごは、まだ三つある」', good: '「影まで、そろっていたね」', max: '「月のほうが、見あげてた」' } });
// リミックス10：これまでの全部。1つ8拍で、39作品をかけ抜ける
{ const E = [
  b => S2('kaba', b, 'u k k'), b => S2('maki', b, 'n n r'), b => S2('yagi', b, 'j q x'), b => S2('panda', b, 'n n x'),
  b => jizo(b, ['w']), b => ashika(b, 8, [[1, 1.5, 1.5]]), b => S2('kappa', b, 'n q w'), b => tako(b, 's|q q2'),
  b => S2('sento', b, 'A B'), b => S2('bijutsu', b, 'a c'), b => S2('yuki', b, 'd s'), b => S2('tokoro', b, 'S t t'),
  b => S2('dango', b, 'a w n'), b => S2('kingyo', b, 'q r'), b => S2('tapza', b, 's w'), b => S2('hiyoko', b, 'i m'),
  b => line('kai', b, 4, 'k k2|d d2'), b => whale(b, 4, [[[0, 1, 71, 69], [2, 1, 74, 73]]]), b => hyaku(b, [h('F', 0, 1, 2)]), b => mochi(b, 'n x|n t'),
  b => clock(b, 'L D', .5), b => S2('roket', b, 'c c b'), b => S2('ahiru', b, 'c b'),
  b => S2('rakko', b, 'a a d'), b => S2('kani', b, 'd b c'), b => S2('ninja', b, 'd l x'),
  b => S2('hebi', b, 'c d'), b => S2('daruma', b, 'c b'), b => S2('hanko', b, 'c b d'),
  b => S2('shishi', b, 'b c'), b => S2('kitsu', b, 'b a'), b => S2('fugu', b, 'b d d'), b => S2('bou', b, 'b c c'),
  b => S2('mogu', b, 'c a'), b => S2('hamu', b, 'c c b')];
  // 並びは固定。ワールド順には並べず、次が読めないように混ぜてある
  const lay = o => o.flatMap((j, i) => E[j](4 + i * 8)).concat(F_(10, 285));
  mk(10, 'リミックス10', '全作品が、ばらばらの順番で来る', 138, lay([16, 10, 34, 13, 31, 25, 33, 5, 28, 2, 22, 8, 30, 3, 15, 29, 1, 20, 4, 19, 26, 9, 17, 6, 23, 12, 27, 0, 21, 32, 7, 14, 24, 11, 18]), { end: 296, color: '#e0a020', ink: '#2b1d2f', say: { bad: '「みんな、いるよ。もう一回」', ok: '「ここまで来た手だ。大丈夫」', good: '「全員が、きみの名前を呼んでる」', max: '「——ジャストン！」' } }); }
const LATER = []; // たこ焼き・カメレオン・腹つづみは、覚える形が多いので先のワールドへ回す
const W2 = 'kaba2 roket ahiru clock mix6 rakko kani ashika2 ninja mix7 hanko hebi daruma dango2 mix8 kitsu shishi fugu bou mix9 mogu hamu tokoro2 mochi2 mix10'.split(' ');
{ const O = ORDER.filter(x => x !== 'clock').concat(W2); for (let i = STAGES.length; i--;) if (!O.includes(STAGES[i].id)) LATER.push(...STAGES.splice(i, 1)); STAGES.sort((a, b) => O.indexOf(a.id) - O.indexOf(b.id)); }
fitPitch('mix10');

/* ================ ワールド11〜13：3拍子・はねる拍・変わる拍子 ================ */
const J3 = 1 / 3;
const MIXBARS = {}, MIX15_ORD = 'tokoro hanko oumu shishi bijutsu yado kitsu tanuki ahiru swan dango roket yaki kingyo fugu awao kappa raku rakko whale daruma hiyoko yagi flam jizo rinsho yuki fune ninja zou panda kame kani hyaku mogu tapza ashika mochi hamu yomaw kaba clock sento tsuri maki shiso tako kang hebi bossa kai hachi bou hata'.split(' '); // 拍子の並びは、曲作りにも渡す
def('fl', { a: [at3('wana', 0), [2], 2], b: [at3('wana', 0, 1), [2, 3], 2], c: [at3('wana', 0, .5), [2, 2.5], 2], d: [at3('wana', .5), [2.5], 2], e: [at3('wana', 0, .5, 1), [2, 2.5, 3], 2], r: [[], [], 2] }); // 輪投げ：いつも2拍あと
def('sw', { a: [at3('zun', 0), [1, 2], 3], b: [at3('chin', 0), [2], 3], c: [at3(['zun', 'kuru3'], 0, 0), [1, 2], 6, [3, 6]], e: [[[-1, 'mae'], [0, 'zun'], [.5, 'chir']], [1, 1.5, 2], 3], d: [at3(['hpA', 'hpB', 'hpC'], 0, 1, 2), [3, 5, 7], 9] }); // ワルツ：「ズン」が鳴ったら必ず2・3拍目。小節の頭の音だけで、押すところが決まる
def('ts', { a: [at3('dobo', 0), [1], 2], b: [at3(['tsun', 'dobo'], 0, 1), [2], 4], c: [at3(['tsun', 'tsun', 'dobo'], 0, 1, 2), [3], 4], g: [at3(['tsun', 'dobo'], 0, J), [1 + J], 2], h: [at3(['tsun', 'tsun', 'tsun', 'dobo'], 0, J, 1, 1 + J), [2 + J], 4], f: [at3('tsun', 0, 1), [], 2], x: [at3(['tsun', 'tsun', 'tsun'], 0, J, 1), [], 2] }); // 釣り：ドボンの1拍あとだけ
def('fu', { a: [at3('kaiD', 0, 1), [], 4, [2, 3]], b: [at3('kaiK', 0, J3, J), [1, 1 + J3, 1 + J], 2], c: [at3('kaiT', 0, J, 2 * J), [2, 2 + J, 2 + 2 * J], 4] }); // 船こぎ：8分の6拍子
def('aw', { a: [at3('kaneA', 0, J, 1), [2, 2 + J, 3], 4], b: [at3('kaneA', 0, 1), [2, 3], 4], c: [at3('fueA', 0), [1 + J, 2 + J, 3], 4], d: [at3('kaneA', 0, J, 1, 1 + J), [2, 2 + J, 3, 3 + J], 4], e: [at3('oodo', 0, 1), [3], 4] }); // 阿波おどり
def('yd', { a: [at3(['taka', 'haya'], 0, 2), [], 4, [1, 3]], b: [at3(['taka', 'haya'], 0, 1), [], 4, [1, 2]], c: [at3(['taka', 'haya'], 0, 1.5), [], 4, [1, 2.5]], d: [at3(['taka', 'haya'], 0, 2.5), [], 4, [1, 3.5]], e: [at3(['taka', 'haya'], 0, 4), [], 6, [1, 5]], f: [at3(['taka', 'haya'], 0, .5), [], 2, [1, 1.5]] }); // ヤドカリ：1拍あとに押し、1拍あとに離す
def('rk', { a: [at3(['suz', 'suz', 'suzE'], 0, 1, 2), [3, 4], 5], b: [at3(['suz', 'suzE'], 0, 1), [2, 3, 4], 5], c: [at3(['suz', 'suz', 'suz', 'suzE'], 0, 1, 2, 3), [4], 5], d: [at3('suzE', 0), [1, 2, 3, 4], 5] }); // ラクダ：5拍の残りを打つ
def('kt', { c: [at3('kaki', 0, .25, .5), [1, 1 + J3, 1 + J], 4] });
def('kg', { 1: [at3('st1', 0), [1], 2], 2: [at3(['st2', 'st1'], 0, 1), [2], 3], 3: [at3(['st3', 'st2', 'st1'], 0, 1, 2), [3], 4], 4: [at3(['st4', 'st3', 'st2', 'st1'], 0, 1, 2, 3), [4], 5], t: [at3(['sq2', 'sq1'], 0, .5), [1], 2], u: [at3(['sq4', 'sq3', 'sq2', 'sq1'], 0, .5, 1, 1.5), [2], 3] }); // カンガルー：段の数だけ下りて、地面で着地
Object.assign(PF, { flam: 'fl', swan: 'sw', tsuri: 'ts', fune: 'fu', awao: 'aw', yado: 'yd', raku: 'rk', kang: 'kg' });
for (const n of [11, 12, 13]) T['fin' + n] = { cue: at3('don', 0, 1, 2), hit: [3] };
STAGES.push(...LATER.splice(0));
STAGES.push({ id: 'flam', name: 'フラミンゴの輪投げ', sub: '投げた輪は、いつも2拍あとに首へ届く', bpm: 126, bpb: 4, end: 182, scene: 'flam', loop: 16, color: '#ff7f9c', ink: '#2b1d2f',
  ev: SF('flam', 'a a a a b a b r ' + 'a b b a c a c r ' + 'b d a d c b d r ' + 'c c b d e a c r ' + 'e b d c c e d b', 174),
  prac: [{ ev: S2('flam', 0, 'a a a a b b b r') }, { ev: S2('flam', 0, 'c d a c d c b r') }],
  say: { bad: '「輪が、くつに入った」', ok: '「首が長くて、よかったね」', good: '「輪のほうが、寄ってくる」', max: '「首から、足まで、満員」' } });
STAGES.push({ id: 'swan', name: '白鳥のワルツ', sub: '3拍子。低い「ズン」が鳴ったら、2・3拍目をふむ', bpm: 166, bpb: 3, end: 210, scene: 'swan', loop: 12, color: '#7fa8e8', ink: '#2b1d2f',
  ev: S2('swan', 12, 'a a a a b b a a a b a b c a a c ' + 'a e a e b a c d a e c b a ' + 'c c a e d b a d c a e ' + 'e a d b c e e a'),
  prac: [{ ev: S2('swan', 0, 'a a b a') }, { ev: S2('swan', 0, 'c a a') }, { ev: S2('swan', 0, 'd e') }],
  say: { bad: '「みずうみに、しりもち」', ok: '「足は水の中。ばれてない」', good: '「羽のさきまで、三拍子」', max: '「月が、もう一曲とねだった」' } });
STAGES.push({ id: 'tsuri', name: 'ネコの釣り堀', sub: '「ドボン」の1拍あとに上げる。「ツン」は、がまん', bpm: 132, bpb: 4, end: 182, scene: 'tsuri', loop: 16, color: '#3fa89a', ink: '#ffffff',
  ev: SF('tsuri', 'a a b a a c b ' + 'a g b f a c g a ' + 'h a g x a b g g a ' + 'c h x a g f a g h ' + 'g g x a h g f g a c'),
  prac: [{ ev: S2('tsuri', 0, 'a a b a a c') }, { ev: S2('tsuri', 0, 'g g f a h x a') }],
  say: { bad: '「長ぐつを、三足つった」', ok: '「今夜は、小魚だにゃ」', good: '「ヌシが、目をそらした」', max: '「魚のほうから、びくに入った」' } });
STAGES.push({ id: 'fune', name: 'ウサギの船こぎ', sub: '8分の6拍子。太鼓に合わせて、ぐいっとこぐ', bpm: 98, bpb: 4, end: 146, scene: 'fune', loop: 16, color: '#2f86c9', ink: '#ffffff',
  ev: SF('fune', 'a a b b a b b ' + 'c a c b b a ' + 'b b c a b b c ' + 'a b b c b b c a', 140),
  prac: [{ ev: S2('fune', 0, 'a a a a') }, { ev: S2('fune', 0, 'b b b b a b b') }, { ev: S2('fune', 0, 'c c b b c') }],
  say: { bad: '「ぐるぐる回って、岸についた」', ok: '「となり村には、着いたよ」', good: '「波が、道をあけた」', max: '「船が、月まで行く気でいる」' } });
STAGES.push({ id: 'awao', name: 'スズメの阿波おどり', sub: '鉦は同じ形で返す。笛が鳴ったら、裏・裏・表', bpm: 122, bpb: 4, end: 182, scene: 'awao', loop: 16, color: '#e8566f', ink: '#ffffff',
  ev: SF('awao', 'b b a b a a b e ' + 'c c a e c d a b ' + 'd c a d e c d c ' + 'a d c e d c c d ' + 'c d e c d a c d'),
  prac: [{ ev: S2('awao', 0, 'b a b a') }, { ev: S2('awao', 0, 'c c a c') }, { ev: S2('awao', 0, 'd e d e') }],
  say: { bad: '「となりの連に、まざってた」', ok: '「踊らにゃ損。だいたい得」', good: '「足袋が、地面を笑わせた」', max: '「見る方まで、踊りだした」' } });
STAGES.push({ id: 'yado', name: 'ヤドカリの留守番', sub: '低い声で1拍あとに隠れ、高い声で1拍あとに出る', bpm: 124, bpb: 4, end: 182, scene: 'yado', loop: 16, color: '#d8894a', ink: '#2b1d2f',
  ev: SF('yado', 'a a b a b b a ' + 'c a c b f f e f ' + 'd c a d f f c e f ' + 'f f d c e f b d c ' + 'e f d f f c d b a c'),
  prac: [{ ev: S2('yado', 0, 'a a b b') }, { ev: S2('yado', 0, 'c d c a') }, { ev: S2('yado', 0, 'e f f f f f') }],
  say: { bad: '「しっぽが、出てたよ」', ok: '「るすです、と声がした」', good: '「貝だと、思われていた」', max: '「海鳥が、郵便を置いていった」' } });
STAGES.push({ id: 'raku', name: 'ラクダの隊商', sub: '5拍子。高い鈴が鳴ったら、5拍目まで足ぶみ', bpm: 152, bpb: 5, end: 216, scene: 'raku', loop: 20, color: '#e0a040', ink: '#2b1d2f',
  ev: S2('raku', 10, 'a a a a b b a b ' + 'a b a b c c b a ' + 'b c a b d a c b ' + 'd b c a d c b a ' + 'c d a c b d c d'),
  prac: [{ ev: S2('raku', 0, 'a a a a') }, { ev: S2('raku', 0, 'b b a b') }, { ev: S2('raku', 0, 'c d c d') }],
  say: { bad: '「砂丘を、ひとまわりして戻った」', ok: '「水は、半分のこってる」', good: '「砂に、きれいな足あと」', max: '「オアシスが、むかえに来た」' } });
two_('kitsu', { sub: '夜の普請。3連の3回と、ズラシがまざる', bpm: 142, tint: '#9a8fe0', color: '#4a5a9f', ink: '#ffffff',
  ev: zz(SF('kitsu', 'a b a b c b c a ' + 'c b c b a c b c ' + 'b c c b c a b c ' + 'b c b a c b c b ' + 'c b c c b a c b'), [[48, 64, .5], [96, 112, .5], [144, 160, .5]]),
  prac: [{ ev: S2('kitsu', 0, 'c c b c') }, { ev: zz(S2('kitsu', 0, 'b a b b'), [[8, 16, .5]]) }],
  say: { bad: '「月に、くぎを打ったのは誰だ」', ok: '「朝までには、家になる」', good: '「となりの棟梁が、のぞいてる」', max: '「一晩で、お城が建った」' } });
const KG = '3 3 3 2 2 3 1 1 2 3 ' + '2 3 1 4 2 1 3 4 1 2 ' + '4 t t 2 u 3 1 u 4 t 2 ' + 'u u 1 4 3 t t 2 u 1 4 ' + 't u 3 2 t 4 u t t 1 u 4 3 2 u t';
STAGES.push({ id: 'kang', name: 'カンガルーの階段', sub: '高い音ほど、段が多い。地面で着地', bpm: 172, bpb: 4, end: 0, scene: 'kang', loop: 16, color: '#c8743f', ink: '#ffffff',
  ev: S2('kang', 16, KG),
  prac: [{ ev: S2('kang', 0, '3 3 2 4') }, { ev: S2('kang', 0, '1 1 4 3 2') }, { ev: S2('kang', 0, 'u u 1 t u 2') }],
  say: { bad: '「階段が、すべり台になった」', ok: '「あと一段、あると思った」', good: '「ポケットの子も、起きてない」', max: '「階段のほうが、数えてた」' } });
{ const s = base('kang'), e = s.ev[s.ev.length - 1]; s.fin = e.b + LENof('kg', e.k.slice(2)); s.end = s.fin + 7; }
mk(11, 'リミックス11', 'ワールド11の4つが、続けて来る', 138, [].concat(S2('flam', 4, 'a a b a b c a b d c e b a b c r'), S2('swan', 36, 'a a b a c e a d a'), S2('yaki', 72, 'a b b e d c'), S2('kame', 104, 'n n t t q q q q w n'),
  S2('swan', 136, 'e a c b a b a'), S2('flam', 160, 'c b d e c b a r'), S2('kame', 176, 't t q q q'), S2('yaki', 188, 'b d c').filter(e => e.b < 200), F_(11, 205)).filter(Boolean), { end: 216, color: '#d86f9a', ink: '#ffffff', say: { bad: '「目が回って、三歩あるけない」', ok: '「いち、に、さん。たぶん、さん」', good: '「どの足も、輪をえがいてた」', max: '「地球まで、三拍子で回った」' } });
mk(12, 'リミックス12', 'ワールド12の4つが、続けて来る', 124, [].concat(S2('tsuri', 4, 'a a b g g c h a x a a c'), S2('fune', 36, 'a b b c a b b c b b a').filter(e => e.b < 68), S2('awao', 68, 'a c b d e c a d'), S2('tanuki', 100, 'a b f g f g'),
  S2('fune', 132, 'c b b a c'), S2('tsuri', 148, 'g g x a h a g'), S2('awao', 164, 'd c d a'), S2('tanuki', 180, 'g f a'), F_(12)), { color: '#c84a5f', ink: '#ffffff', say: { bad: '「はねすぎて、川に落ちた」', ok: '「手ぬぐいが、いい味だした」', good: '「祭りが、一日のびた」', max: '「山も川も、はねていた」' } });
mk(13, 'リミックス13', 'ワールド13の4つが、続けて来る', 144, [].concat(S2('yado', 4, 'a b c f f d a e f'), S2('raku', 36, 'a b a c b d a b'), t2(TI('kitsu2'), S2('kitsu', 76, 'a b c b c a b c')), S2('kang', 108, '3 2 1 4 t 3 u 1 2'),
  S2('raku', 136, 'b c d a'), S2('yado', 156, 'c f f d a'), S2('kang', 172, 't 3 u 2 3'), t2(TI('kitsu2'), zz(S2('kitsu', 188, 'b c b'), [[192, 200, .5]])), F_(13, 205)), { end: 216, color: '#7a5ab0', ink: '#ffffff', say: { bad: '「何拍子だったのか、だれも知らない」', ok: '「数えるのは、あきらめた」', good: '「足が、かってに知ってた」', max: '「拍子のほうが、合わせてきた」' } });
{ const O = STAGES.map(s => s.id).slice(0, 50).concat('flam swan yaki kame mix11 tsuri fune awao tanuki mix12 yado raku kitsu2 kang mix13'.split(' ')); STAGES.sort((a, b) => O.indexOf(a.id) - O.indexOf(b.id)); }

/* ================ ワールド14：入れ替わる ================ */
def('si', { a: [at3('siA', 0), [1], 2], b: [at3('siB', 0), [2], 4], c: [at3('siC', 0), [.5], 1], C: [[[-1, 'mae'], [0, 'siC']], [.5], 1] }); // シーソー：笛の長さだけ飛ぶ。C は「コッ」の始まりで、1拍前に予告が鳴る
{ // ボッサ：手前（ゆず）は 1拍目・2拍目の裏・4拍目、奥（ヤシの実）は 2拍目・3拍目の裏。球は1拍前に投げられる。相手の分は相手が受ける
  const A_ = [0, 1.5, 3], B_ = [1, 2.5], C_ = (m, sw) => [...(sw ? [[-1, m ? 'kuruB' : 'kuruF']] : []), ...A_.map(o => [o - 1, 'yuzu']), ...B_.map(o => [o - 1, 'koko']), ...(m ? A_ : B_).map(o => [o, m ? 'aiA' : 'aiB'])];
  def('bs', { f: [C_(0), A_, 4], b: [C_(1), B_, 4], F: [C_(0, 1), A_, 4], B: [C_(1, 1), B_, 4], n: [[], [], 4] }); }
def('ov', { a: [at3('ouA', 0, .75, 1.5), [2, 2.75, 3.5], 4], c: [at3('ouA', 0, 1), [2, 3], 4], d: [at3('ouA', 0, .5, 1, 1.5), [2, 2.5, 3, 3.5], 4], k: [at3('ouA', 2, 2.75, 3.5), [0, .75, 1.5], 4], x: [at3(['kouA', 'kouH'], 0, 1), [], 2], y: [at3(['kouA', 'kouL'], 0, 1), [], 2] }); // オウム：笛で先攻と後攻が替わる
def('ht', { r: [at3('akaF', 0), [1], 1], q: [at3('akaF', 0), [], 1], w: [at3('shiF', 0), [], 1], v: [at3('shiF', 0), [1], 1], R: [at3('akaF', 0), [1], .5], Q: [at3('akaF', 0), [], .5], W: [at3('shiF', 0), [], .5], V: [at3('shiF', 0), [1], .5], n: [[], [], 1], s: [at3(['kouA', 'kouL'], 0, 1), [], 2], z: [at3(['kouA', 'kouH'], 0, 1), [], 2] }); // 旗：いまの色だけ、1拍あとに上げる
Object.assign(PF, { shiso: 'si', bossa: 'bs', oumu: 'ov', hata: 'ht' }); T.fin14 = { cue: at3('don', 0, 1, 2), hit: [3] };
// 数字は、同じ場所にいる小節の数。1つ進むごとに、手前と奥がひとりでに入れ替わる。hz: ウミガメが横切る小節
const bosa = (runs, at = 0) => runs.flatMap((n, i) => [...Array(n)].map((_, k) => (k || !i ? 'fb' : 'FB')[(at + i) % 2])).join(' ');
const kakusu = (ev, ...rs) => { rs.forEach(([a, z]) => ev.forEach(e => { if (e.b >= a && e.b < z) e.hz = [a, z]; })); return ev; };
// r/w=1拍ずつ R/W=半拍ずつ。s のたびに、上げる色が替わる
const hataR = (row, at = 0) => row.replace(/\s+/g, '').split('').map(k => k === 's' ? (at ^= 1) ? 's' : 'z' : k === 'n' ? 'n' : at ? { r: 'q', w: 'v', R: 'Q', W: 'V' }[k] : k).join(' ');
STAGES.push({ id: 'shiso', name: 'カバとひよこのシーソー', sub: '笛の長さだけ飛んで、着地で返す', bpm: 122, bpb: 4, end: 182, scene: 'shiso', loop: 16, color: '#5fb87a', ink: '#ffffff',
  ev: S2('shiso', 16, 'a a a a b a a b b a a a a b ' + 'C c a C c a b a a b C c c c a ' + 'b C c a a C c b C c c c b a a ' + 'C c a C c a b C c c c a b b a a C c ' + 'c c c c b C c a C c a b C c c c a C c a b a a'),
  prac: [{ ev: S2('shiso', 0, 'a a b a a b') }, { ev: S2('shiso', 0, 'C c c c a b C c a a') }],
  say: { bad: '「公園の砂は、やわらかかった」', ok: '「カバも、ちょっと浮いた」', good: '「雲に、足あとがついた」', max: '「ひよこ、宇宙へ一泊」' } });
STAGES.push({ id: 'bossa', name: 'カワウソのボッサ', sub: '手前は3つ、奥は2つ。場所は、ひとりでに入れ替わる', bpm: 134, bpb: 4, end: 182, scene: 'bossa', loop: 16, color: '#ff9a5a', ink: '#2b1d2f',
  ev: kakusu(S2('bossa', 16, bosa([4, 4, 2, 2, 2, 1, 1, 2, 1, 1, 1, 1, 3, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1])), [80, 96], [116, 128], [152, 168]),
  prac: [{ ev: S2('bossa', 0, 'n f f f') }, { ev: S2('bossa', 0, 'b b b b') }, { ev: S2('bossa', 0, 'n f B F') }],
  say: { bad: '「ゆずは、海へ帰っていった」', ok: '「どっちが手前か、忘れてた」', good: '「夕日も、くるっと回った」', max: '「波まで、裏で打ちよせた」' } });
STAGES.push({ id: 'oumu', name: 'オウムの先攻後攻', sub: '笛が鳴ったら、まねる側とまねされる側が入れ替わる', bpm: 126, bpb: 4, end: 182, scene: 'oumu', loop: 16, color: '#3fae6a', ink: '#ffffff',
  ev: S2('oumu', 16, 'a a c d x k k y a ' + 'd a x k k k y c d ' + 'x k y a x k k y d a ' + 'x k y c x k y d x k k y a ' + 'x k y d x k y a'),
  prac: [{ ev: S2('oumu', 0, 'a c d a') }, { ev: S2('oumu', 0, 'x k k y a') }],
  say: { bad: '「どっちも、まねしていた」', ok: '「先に言ったもの勝ち」', good: '「どっちが本物か、わからない」', max: '「森じゅうが、まねしはじめた」' } });
STAGES.push({ id: 'hata', name: 'アライグマの旗あげ', sub: 'いまの色だけ、1拍あとに上げる。笛で色が入れ替わる', bpm: 118, bpb: 4, end: 182, scene: 'hata', loop: 16, color: '#d8463c', ink: '#ffffff',
  ev: S2('hata', 16, hataR('rrrnrwrnrrwrwrn' + 'nswwwnwrwnrwwnwn' + 'nsrwRRnwrRRnwwrn' + 'RWrnnswrWWnrwWRn' + 'wwnnsrwRWnRRwrnn' + 'swrWRnWWrwnnsRRWWn' + 'rwRRnnsWWRRnwrWWn' + 'nsRWRRnwrnnsWWRWnwwRWn' + 'wwnnsRRRRnWRrnrwRRn' + 'nsWWWWnRWwnwsRWRRnrrn')),
  prac: [{ ev: S2('hata', 0, hataR('rrwrrwwrrwrrwwrn')) }, { ev: S2('hata', 0, hataR('rwrnswwrwnsrwn')) }, { ev: S2('hata', 0, hataR('RRnRWnWRnRRnrwRWnrwn')) }],
  say: { bad: '「両方あげて、おこられた」', ok: '「しっぽが、つられて上がった」', good: '「審判が、旗をまちがえた」', max: '「旗のほうが、先に知ってた」' } });
mk(14, 'リミックス14', 'ワールド14の4つが、続けて来る', 130, [].concat(S2('shiso', 4, 'a a b C c a b C c c c a C c b a a'), kakusu(S2('bossa', 36, bosa([2, 2, 1, 1, 1, 1], 1).replace('b', 'B')), [52, 64]), S2('oumu', 68, 'a d x k k y c x k y'), S2('hata', 100, hataR('rwrnRRnwnswwrnWWnrwWWnnsrwRWnrn')),
  S2('bossa', 132, bosa([1, 1, 1, 1], 1).replace('b', 'B')), S2('shiso', 148, 'C c a b C c a C c a'), S2('oumu', 164, 'x k y d a'), S2('hata', 180, hataR('rRRnrsnwWWnrwn')), F_(14)), { color: '#3f7a5a', ink: '#ffffff', say: { bad: '「自分が誰だか、わからなくなった」', ok: '「家に帰ったら、となりの家だった」', good: '「入れ替わっても、息はそのまま」', max: '「右も左も、大かっさい」' } });
{ const O = STAGES.map(s => s.id).slice(0, 65).concat('shiso bossa oumu hata mix14'.split(' ')); STAGES.sort((a, b) => O.indexOf(a.id) - O.indexOf(b.id)); }

/* ================ ワールド15：指より頭 ================ */
def('el', { i: [at3('stick', 0, 1, 2, 3), [], 4], a: [[], [1, 3], 4], n: [at3('rappa', 0), [3], 4], m: [at3('rappa', 2), [1], 4], d: [at3('dodon', 0), [1, 1.5, 3], 4], e: [at3('dodon', 2), [1, 3, 3.5], 4], x: [at3('rappa', 0, 2), [], 4], y: [at3(['rappa', 'dodon'], 0, 2), [3, 3.5], 4], z: [at3(['dodon', 'rappa'], 0, 2), [1, 1.5], 4] }); // 手びょうし：いつも2・4拍目。ラッパは次を休み、太鼓は次を2回
{ // 夜まわり：鐘の数だけ間を空けて、押し続ける。鐘の4拍あとから新しい間かくになり、それまでは前の間かくのまま。低い鐘で終わる
  const kn = (n, len) => [at3('kanN', ...[...Array(n)].map((_, i) => i * .5)), [...Array(Math.ceil(len / n))].map((_, i) => 4 + i * n), len], o = { q: [at3('kanE', 0), [], 4] };
  for (const n of [1, 2, 3, 4]) for (const l of [4, 8, 10, 12, 16]) { const a = o[`${n}:${l}`] = kn(n, l); o[`${n}s:${l}`] = [[...a[0], ...[...Array(l)].map((_, i) => i).filter(i => i % n).map(i => [4 + i, 'tock'])], a[1], l]; } def('nw', o); } // s は練習用。休みの拍に、小さく「コッ」と鳴る
{ const nn = (...q) => [q.map((o, i) => [o, ((q[i + 1] ?? 9) - o) === 3 ? 'hacL' : 'hacS']), q.map(o => o + 9), 18]; def('be', { a: nn(0, 2, 4, 6), b: nn(0, 3, 5, 7), c: nn(0, 2, 5, 7), d: nn(0, 2, 4, 7) }); } // ミツバチ：8分の9拍子。2・2・2・3 の、長い3の場所が動く
{ const rn = (...q) => [q.map(o => [o, 'geroA']), q.map(o => o + 4), 4]; def('rn', { h: rn(0, 2), a: rn(0, 1, 2), b: rn(0, 2, 3), e: rn(0, 1, 3), c: rn(0, 1, 1.5, 2), g: rn(0, .5, 1, 2), f: rn(0, 1.5, 3), k: rn(0, 1, 2, 2.5, 3), n: [[], [], 4] }); } // 輪唱：1小節おくれで追いかける
Object.assign(PF, { zou: 'el', yomaw: 'nw', hachi: 'be', rinsho: 'rn' }); T.fin15 = { cue: at3('don', 0, 1, 2), hit: [3] };
STAGES.push({ id: 'zou', name: 'ゾウの手びょうし', sub: 'ずっと2・4拍目。ラッパの次は休み、太鼓の次は2回', bpm: 118, bpb: 4, end: 182, scene: 'zou', loop: 16, color: '#7a6fd0', ink: '#ffffff',
  ev: S2('zou', 12, 'i a a a a n a a m a ' + 'd a n a e a m d a n ' + 'a y a z a n e a x a ' + 'd m y a z n a x e y a'),
  prac: [{ ev: S2('zou', 0, 'i a a a') }, { ev: S2('zou', 0, 'a n a m') }, { ev: S2('zou', 0, 'a d a e') }],
  say: { bad: '「拍手が、前の席にめりこんだ」', ok: '「アンコールは、半分もらえた」', good: '「会場が、ひとつの手になった」', max: '「歌手のほうが、拍手した」' } });
STAGES.push({ id: 'yomaw', name: 'フクロウの夜まわり', sub: '鐘が3つなら、3拍ごと。数えながら打ち続ける', bpm: 132, bpb: 4, end: 182, scene: 'yomaw', loop: 16, color: '#33508a', ink: '#ffffff',
  ev: S2('yomaw', 16, '2:12 1:4 2:8 3:12 q ' + '2:8 3:12 1:4 4:12 2:8 q ' + '3:8 2:4 4:8 1:4 3:12 2:8 4:8 3:8 1:4 q'),
  prac: [{ ev: S2('yomaw', 0, '2s:12 q') }, { ev: S2('yomaw', 0, '3s:12 q') }, { ev: S2('yomaw', 0, '1s:4 2s:8 q') }, { ev: S2('yomaw', 0, '1:4 4:8 q') }],
  say: { bad: '「火の用心より、足もと用心」', ok: '「三丁目まで、異常なし」', good: '「町じゅう、ぐっすり」', max: '「月が、提灯を持ってくれた」' } });
STAGES.push({ id: 'hachi', name: 'ミツバチの花畑', sub: '9拍子。長い1歩が、どこに来たかをまねる', bpm: 276, bpb: 9, end: 370, scene: 'hachi', loop: 36, color: '#f0b030', ink: '#2b1d2f',
  ev: S2('hachi', 18, 'a a a b b a b ' + 'd d a d b c ' + 'c b d c a c'),
  prac: [{ ev: S2('hachi', 0, 'a a') }, { ev: S2('hachi', 0, 'b a') }, { ev: S2('hachi', 0, 'c d') }],
  say: { bad: '「となりの畑の、カボチャに着いた」', ok: '「はちみつ、小さじ一ぱい」', good: '「花が、まちきれず咲いた」', max: '「女王ばちから、招待状」' } });
STAGES.push({ id: 'rinsho', name: 'カエルの輪唱', sub: '1小節おくれで追いかける。打ちながら、次を聴く', bpm: 112, bpb: 4, end: 182, scene: 'rinsho', loop: 16, color: '#3a9a5f', ink: '#ffffff',
  ev: S2('rinsho', 16, 'h h h h a a b b n ' + 'a b a e b n ' + 'c a c b f f n ' + 'a f e c b g n ' + 'f a k e c f g b k a n'),
  prac: [{ ev: S2('rinsho', 0, 'h h a n') }, { ev: S2('rinsho', 0, 'a b e n') }, { ev: S2('rinsho', 0, 'c f g n') }],
  say: { bad: '「ひとりだけ、来年の歌を歌っていた」', ok: '「だいたい、同じ池にいた」', good: '「輪が、きれいに閉じた」', max: '「池の水まで、一小節おくれた」' } });
{ // リミックス15：これまでの全作品（○○2は抜く）。ワールド1〜10は、リミックス10で出た形から4拍だけ。11〜15は8〜12拍
  const M = STAGES.find(s => s.id === 'mix10').ev, old = (w, a = 0, z = 8) => { const L = M.filter(e => e.s === w), o = 4 + Math.floor((L[0].b - 4) / 8) * 8; return at => JSON.parse(JSON.stringify(L.filter(e => e.b - o >= a && e.b - o < z))).map(e => ({ ...e, b: at + e.b - o - a })); };
  const C = {}; 'kai yuki hamu kingyo ninja yagi ahiru kitsu jizo hebi kappa roket'.split(' ').forEach(w => C[w] = [4, old(w, 0, 4)]); 'fugu hanko sento panda shishi maki mochi bijutsu rakko dango daruma kaba bou tako tapza kani'.split(' ').forEach(w => C[w] = [4, old(w, 4, 8)]); 'ashika whale hyaku hiyoko clock tokoro'.split(' ').forEach(w => C[w] = [8, old(w)]); C.mogu = [4, b => S2('mogu', b, 'a a')];
  const nw = (w, len, row, bars) => C[w] = [len, b => S2(w, b, row), bars]; nw('flam', 8, 'b c a r'); nw('swan', 12, 'c a e', [3, 3, 3, 3]); nw('yaki', 8, 'b e'); nw('kame', 8, 'q w'); nw('tsuri', 8, 'g h g'); nw('fune', 8, 'a b b'); nw('awao', 8, 'c d'); nw('tanuki', 8, 'g f'); nw('yado', 8, 'd f f'); nw('raku', 10, 'b c', [5, 5]); nw('kang', 8, 't 3 1'); nw('shiso', 8, 'b C c c c'); nw('bossa', 12, 'B b F'); nw('oumu', 10, 'a x k', [4, 2, 4]); nw('hata', 8, 'z r w R R w r n'); nw('zou', 8, 'i e'); nw('yomaw', 12, '3:8 q'); nw('rinsho', 12, 'a f n'); C.hachi = [9, b => [{ ...S2('hachi', b, 'b')[0], u: .5 }], [4.5, 4.5]];
  const ord = MIX15_ORD, ev = []; let b = 4; const BR = MIXBARS.mix15 = []; for (const w of ord) { const [len, f, bars] = C[w]; ev.push(...f(b)); (bars || Array(len / 4).fill(4)).forEach(l => { BR.push([b, l, w]); b += l; }); } MIXBARS.cells = C;
  mk(15, 'リミックス15', 'これまでの全作品が、かけ足で来る', 140, ev.concat(F_(15, b + 1)), { end: b + 12, color: '#2f3f8a', ink: '#ffffff', say: { bad: '「頭から、湯気が出た」', ok: '「半分は、勘で合っていた」', good: '「考えるより先に、手が知っていた」', max: '「譜面のほうが、覚えられてしまった」' } }); fitPitch('mix15'); }

/* ================ ワールド16：大人の夜 ================ */
{ const sx = (o, l) => [[o, 'sxA', l], [o + l, 'sxE']], yb = (l, len) => [sx(0, l), [l + 1], len]; def('qy', { a: yb(1, 4), b: yb(2, 4), e: yb(1, 2), f: yb(2, 3), c: [[...sx(0, 3), ...sx(5, 1)], [4, 7], 8] }); } // 指パッチン：サックスがやんだ、次の拍
def('qt', { a: [[[0, 'hiru'], [1, 'hiru']], [], 4, [2, 3]], b: [[[0, 'hiru'], [.5, 'hiru'], [1, 'hiru'], [2.75, 'kaT']], [], 4, [2, 3.5]], c: [[[0, 'zuri'], [2, 'kaT']], [], 4, [1, 3]] }); // タンゴ：足音で、のけぞる長さが決まる
{ const br = (...q) => [q.map(o => [2 + o, 'kori']), [...q.map(o => 4 + o), 6], 4]; def('qb', { 0: [[], [], 4], 1: br(0), 2: br(0, J), 3: br(0, J, 2 * J), 4: br(0, J, 2 * J, 1), w: br(0, 2 * J), v: br(0, 2 * J, 1) }); } // カクテル：氷の音のとおりに振って、3拍目で注ぐ
{ const G_ = { e: [0, 1, 2], g: [0, .5, 1.5], k: [0, 1.5, 2.5] }, o = {}; for (const [k, q] of Object.entries(G_)) for (const lo of [0, 1]) { const K = lo ? k.toUpperCase() : k, s = lo ? 'senL' : 'senH'; o[K] = [q.map(b => [b, s]), [lo ? 3.5 : 3], 4]; o[K + 'x'] = [q.map((b, i) => [b, i < 2 ? s : 'toiki']), [], 4]; } def('qw', o); } // 口説き：どう焦らされても4拍目。低い音なら、その裏。ため息なら、出さない
def('qk', { a: [[[0, 'amaA'], [.75, 'amaB']], [2, 3], 4], b: [at3('haya', 0, .25, .5), [2.5, 3, 3.5], 4], c: [[[0, 'toro']], [], 4, [2, 3.5]], d: [[[0, 'pyuu']], [1], 2] }); // 投げキッス：甘い音は2回、早口は裏・表・裏、とろける音は長いキス、口笛はすぐ1回
Object.assign(PF, { yubi: 'qy', tango: 'qt', kiss: 'qk', bar: 'qb', fan: 'qw' }); T.fin16 = { cue: at3('don', 0, 1, 2), hit: [3] };
STAGES.push({ id: 'yubi', name: 'ジャズバーの指パッチン', sub: 'サックスがやんだ、次の拍で鳴らす。それだけ', bpm: 104, bpb: 4, end: 182, scene: 'yubi', loop: 16, color: '#7a2340', ink: '#ffffff',
  ev: S2('yubi', 16, 'a a a a b b a b ' + 'e e b e e a e e f f e b ' + 'c a b f f e e e e e ' + 'f f e b a e e f f e b ' + 'e e e e f f e c f f e'),
  prac: [{ ev: S2('yubi', 0, 'a a a a') }, { ev: S2('yubi', 0, 'b b a b') }, { ev: S2('yubi', 0, 'e e f f e a') }],
  say: { bad: '「夜が、足をすべらせた」', ok: '「マスターが、片目で聴いていた」', good: '「月まで、拍に乗ってきた」', max: '「サックスが、帽子をとった」' } });
STAGES.push({ id: 'tango', name: '真夜中のタンゴ', sub: '足音で、のけぞる長さが決まる。押して支え、離して起こす', bpm: 120, bpb: 4, end: 182, scene: 'tango', loop: 16, color: '#b3203a', ink: '#ffffff',
  ev: S2('tango', 16, 'a a a a b a b a ' + 'c c a b c c b a ' + 'c b c b a c b c ' + 'a b c c b b a c ' + 'c c b c a b c b'),
  prac: [{ ev: S2('tango', 0, 'a a a a') }, { ev: S2('tango', 0, 'b b a b') }, { ev: S2('tango', 0, 'c c a b') }],
  say: { bad: '「床に、恋をした」', ok: '「視線だけは、合っていた」', good: '「バラが、口からこぼれた」', max: '「曲のほうが、ふたりを追いかけた」' } });
STAGES.push({ id: 'kiss', name: '投げキッス・サマー', sub: '呼びかけの音で、返しかたが決まる。甘い掛け合い', bpm: 100, bpb: 4, end: 182, scene: 'kiss', loop: 16, color: '#d83a78', ink: '#ffffff',
  ev: S2('kiss', 16, 'a a a a b a b a ' + 'c a c b d d a c b ' + 'd d b c d d a b c a ' + 'b c d d a c b d d c ' + 'd b d c d a d b c a'),
  prac: [{ ev: S2('kiss', 0, 'a a a a') }, { ev: S2('kiss', 0, 'b b a b') }, { ev: S2('kiss', 0, 'c c a c') }, { ev: S2('kiss', 0, 'd d a d d c') }],
  say: { bad: '「キスが、プールに落ちた」', ok: '「ほっぺに、かすった」', good: '「夏が、延長になった」', max: '「月が、両手で目をかくした」' } });
STAGES.push({ id: 'fan', name: '月夜の口説き', sub: '焦らされても、バラは4拍目。低い音なら、その裏', bpm: 100, bpb: 4, end: 182, scene: 'fan', loop: 16, color: '#4a2a6a', ink: '#ffffff',
  ev: S2('fan', 16, 'e e E e g e g E ' + 'e ex g G k e kx K ' + 'k E gx g K ex G k ' + 'kx e K g Ex k G gx ' + 'K kx g E k Gx e K'),
  prac: [{ ev: S2('fan', 0, 'e g k e') }, { ev: S2('fan', 0, 'e E g E') }, { ev: S2('fan', 0, 'e ex g kx') }],
  say: { bad: '「バラだけ、先に帰った」', ok: '「名前くらいは、覚えてもらえた」', good: '「扇子の向こうで、笑った」', max: '「窓のあかりが、朝まで消えなかった」' } });
mk(16, 'リミックス16', 'ワールド16の4つが、続けて来る', 116, [].concat(S2('yubi', 4, 'a b e e a f f e b b'), S2('tango', 36, 'a b c c a b c a'), S2('kiss', 68, 'a b c a d d b c a'), S2('fan', 100, 'e g E ex k G kx K'),
  S2('yubi', 132, 'f f e b a'), S2('tango', 148, 'c b c a'), S2('kiss', 164, 'c d d b a'), S2('fan', 180, 'e K gx G'), F_(16)), { color: '#5a1a3a', ink: '#ffffff', say: { bad: '「終電は、とっくに出た」', ok: '「夜は、まだ浅い」', good: '「香りだけ、残していった」', max: '「朝が、来るのをためらった」' } });

/* ================ ワールド17 ================ */
{ const wh = (...o) => [o.map(x => [x, 'fueS']), o.map(x => x + 1.5), 4]; def('qs', { a: wh(0), b: wh(0, 1), c: wh(0, 1, 2), d: wh(0, 2), e: wh(1), g: wh(0, .5), h: wh(0, .5, 2), i: wh(0, .75, 1.5), k: wh(2, 3), m: wh(.5, 2.5) }); } // サンバ：笛の、1拍半あと
def('qd', { a: [[[0, 'hoL']], [2, 2.5, 3, 3.5], 4], b: [[[0, 'hoH']], [2, 2.75, 3.5], 4], c: [[[0, 'saiR']], [2, 3, 3.25, 3.5], 4], d: [[[0, 'gyaku']], [], 4, [2, 3.5]] }); // スマホDJ：低いラッパ・高い鐘・警報・逆回し
{ const gu = (...h) => [[0, 1, 2, 3, 4, 5, 6].map(i => [i, h.includes(i) ? 'taA' : 'taT']), h.map(i => i + 7), 14], canon = (...h) => [...gu(...h).slice(0, 2), 7]; def('qn', { a: gu(0, 3, 5), b: gu(0, 2, 4), c: gu(0, 2, 5), A: canon(0, 3, 5), B: canon(0, 2, 4), C: canon(0, 2, 5), t: [[[0, 'taS'], [0, 'taA'], [2, 'taA'], [4, 'taA']], [5, 7, 9, 10, 12, 14], 14] }); } // インドの太鼓：7つの分けかたを、次の7つで返す。弦が鳴ったら、同じ形をあと2回つづけて、次の頭に着地
Object.assign(PF, { samba: 'qs', dj: 'qd', tala: 'qn' }); T.fin17 = { cue: at3('don', 0, 1, 2), hit: [3] };
STAGES.push({ id: 'samba', name: 'サンバの笛', sub: '笛の1拍半あとに鳴らす。何回鳴っても、ずれて鳴っても同じ', bpm: 126, bpb: 4, end: 182, scene: 'samba', loop: 16, color: '#f0a020', ink: '#2b1d2f',
  ev: S2('samba', 16, 'a b d c g h c d ' + 'i a i c m b h k ' + 'c i g m d k i h ' + 'k m i c h k g i ' + 'm k h i k c i d'),
  prac: [{ ev: S2('samba', 0, 'a a a a') }, { ev: S2('samba', 0, 'c d g h') }, { ev: S2('samba', 0, 'i a m d') }],
  say: { bad: '「行列が、逆に進みだした」', ok: '「羽根が3枚、飛んでいった」', good: '「通りの窓が、全部ひらいた」', max: '「笛が、おじぎをした」' } });
STAGES.push({ id: 'bar', name: 'ペンギンのカクテル', sub: '氷の音のとおりに振って、3拍目でかならず注ぐ', bpm: 96, bpb: 4, end: 182, scene: 'bar', loop: 16, color: '#1f3f5f', ink: '#ffffff',
  ev: S2('bar', 12, '1 2 3 2 4 3 w 2 0 ' + '4 w 3 v 4 1 w 0 ' + 'v 4 w 3 v 2 4 0 ' + 'w v 4 w 1 v 4 0 ' + '4 v w 4 v w 4 0'),
  prac: [{ ev: S2('bar', 0, '1 1 2 0') }, { ev: S2('bar', 0, '3 4 2 0') }, { ev: S2('bar', 0, 'w v w 0') }],
  say: { bad: '「床のほうが、先に酔った」', ok: '「お代は、半分でけっこう」', good: '「グラスに、夜景が映った」', max: '「氷が、溶けるのを忘れた」' } });
STAGES.push({ id: 'dj', name: 'スマホDJ', sub: '合図の音で、こすりかたが決まる。画面を本当にこすってもいい', bpm: 102, bpb: 4, end: 182, scene: 'dj', loop: 16, color: '#22304f', ink: '#ffffff',
  ev: S2('dj', 16, 'a b a c b d a c ' + 'b c d b c a d b ' + 'c b d c b c d a ' + 'd c b d c a c b ' + 'c d b c d b c d'),
  prac: [{ ev: S2('dj', 0, 'a a a a') }, { ev: S2('dj', 0, 'b b a b') }, { ev: S2('dj', 0, 'c c a c') }, { ev: S2('dj', 0, 'd a d b') }],
  say: { bad: '「画面が、先に割れた」', ok: '「通知が来て、少し飛んだ」', good: '「電池が、踊って減った」', max: '「電波が、拍に乗った」' } });
STAGES.push({ id: 'tala', name: 'インドの太鼓', sub: '7つの分けかたを聴いて、次の7つで返す', bpm: 196, bpb: 7, end: 320, scene: 'tala', loop: 28, color: '#c0522a', ink: '#ffffff',
  ev: S2('tala', 14, 'a b c t ' + 'b a t c ' + 'A B C B A C a ' + 't b c t ' + 'A C B A C A b ' + 't'), // 大文字は、返しているあいだに次の形が鳴る
  prac: [{ ev: S2('tala', 0, 'a a') }, { ev: S2('tala', 0, 'b c') }, { ev: S2('tala', 0, 't a') }, { ev: S2('tala', 0, 'A C b') }],
  say: { bad: '「先生が、お茶を飲みに行った」', ok: '「しっぽだけは、合っていた」', good: '「太鼓が、もう1つ出てきた」', max: '「先生が、弟子になった」' } });
{ const ta = (from, row) => S2('tala', 0, row).map(e => ({ ...e, b: from + e.b / 2, u: .5 }));
mk(17, 'リミックス17', 'ワールド17の4つが、続けて来る', 126, [].concat(S2('samba', 4, 'b d c g h i k d'), S2('bar', 36, '2 3 w 4 v 3 4 0'), S2('dj', 68, 'a b d b a d b a'), ta(100, 'a t B C a'), S2('samba', 128, 'i h k a'), S2('bar', 144, 'v w 4 0'), S2('dj', 160, 'b d b a'), ta(176, 'B A c'), F_(17, 191)), { end: 202, color: '#8a3a1a', ink: '#ffffff', say: { bad: '「荷物だけ、別の国に着いた」', ok: '「地図の端は、踏んだ」', good: '「世界が、少し近くなった」', max: '「地球が、裏拍で回った」' } }); }

/* ================ ワールド18 ================ */
{ const u = [.5, 1.5, 2.5, 3.5], o = [0, 1, 2, 3]; def('qo', { u: [[], u, 4], U: [[[-1, 'sagaru']], u, 4], o: [[], o, 4], O: [[[-1, 'agaru']], o, 4], P: [[[-1, 'janO']], [0], 4], T: [[[-1, 'dokoT']], [0, .5, 1, 1.5, 2, 2.5, 3, 3.5], 4] }); } // ディスコ：小節の1拍前の合図で、次の小節の踊りかたが決まる
{ const fu = (...h) => [[0, 1, 2, 3, 4, 5].map(i => [i, h.includes(i) ? 'funA' : 'funT']), [0, 1, 2, 3, 4, 5].filter(i => !h.includes(i)).map(i => i + 6), 12]; def('qf', { a: fu(0, 2, 4), b: fu(0, 1, 2), c: fu(0, 3), d: fu(0, 2, 3, 5), e: fu(0, 1, 3, 4), f: fu(0, 3, 5), g: fu(0, 1, 4), h: fu(0, 4), i: fu(0, 2, 3) }); } // フラメンコ：踏まなかった拍だけを、次の6拍でたたく
{ const o = {}, K = { a: [0, 1, 1.5], b: [0, .5, 1.5], c: [0, 1.5, 2], d: [0, .5, 2], e: [0, 1, 1.5, 3], f: [0, .5, 1, 2.5], g: [0, 1.5, 2, 2.5], h: [0, .75, 1.5, 2.5], i: [0, 1, 2, 2.5], j: [0, .5, 1.5, 3] };
  for (const [k, q] of Object.entries(K)) { const end = q[q.length - 1], cue = q.map((t, i) => [t, 'kag' + (i + 1)]); o[k] = [cue, q.map(t => 4 + end - t).reverse(), 8]; o[k.toUpperCase()] = [[[-1, 'kumoS'], ...cue], q.map(t => 4 + t), 8]; } def('qm', o); } // 鏡の間：逆の順番で返す。大文字は、鏡がくもっているので、そのまま返す
Object.assign(PF, { disco: 'qo', flame: 'qf', kagami: 'qm' }); T.fin18 = { cue: at3('don', 0, 1, 2), hit: [3] };
STAGES.push({ id: 'disco', name: 'ひつじのディスコ', sub: 'ふだんは裏拍。小節の前の合図で、次の踊りが決まる', bpm: 124, bpb: 4, end: 182, scene: 'disco', loop: 16, color: '#a02a9a', ink: '#ffffff',
  ev: S2('disco', 16, 'u u u O o U u P ' + 'U u O T U u O P ' + 'O U T U O P T O ' + 'U O U P T U O U ' + 'T P O U T O U T'),
  prac: [{ ev: S2('disco', 0, 'u u u u') }, { ev: S2('disco', 0, 'U O o U') }, { ev: S2('disco', 0, 'U P U P') }, { ev: S2('disco', 0, 'U T O T') }],
  say: { bad: '「ミラーボールが、目をそらした」', ok: '「毛糸が、少しほつれた」', good: '「床が、いっしょに光った」', max: '「土曜の夜が、終わらなくなった」' } });
two_('tako', { sub: '閉店まぎわの大混雑。グラスもコルクも、ずれて飛ぶ', bpm: 176, end: 182, loop: 16, tint: '#c86fe0', color: '#7a1f5a', ink: '#ffffff',
  ev: zz(tako(16, 'w1|o1 o2|o o2|s1 q3|w2|o s1|q1 o2|o1 q3|q1 s3|s1 s3|s s1 s2|q o3|o1 s3|o o2 s3|s2 w3|s1 w3|s1 o3|o1 o2|o1 o3|s s2|s s1 s3|s s1 o3|o1 w3|q2 w3|q2 q3|s o1 o2 o3|o1 s2 o3|s s1 o2|q1 o2 o3|o w2|q1 q2 o3|q2 w3|s1 s2 s3|s o1 s3|s s1 o2 o3|w q3|w q3|o s1 o2|q w2|s o1 o2'), [[64, 80, 2 / 3], [104, 120, 2 / 3], [148, 164, 2 / 3]]),
  prac: [{ ev: tako(0, 's q3|o o2|s|q q2') }, { ev: tako(0, 's o1|w|o o1 o2|s') }, { ev: zz(tako(0, 's s1|s s1|s s1|s'), [[8, 16, 2 / 3]]) }],
  say: { bad: '「弁償ね。店ごとで」', ok: '「まあ、天井には残ってないね」', good: '「9本目の手、隠してるね？」', max: '「今日から、きみが店長だ」' } });
STAGES.push({ id: 'flame', name: 'フラメンコの穴うめ', sub: '踏まなかった拍だけを、次の6拍でたたく', bpm: 205, bpb: 6, end: 324, scene: 'flame', loop: 24, color: '#b3202a', ink: '#ffffff',
  ev: S2('flame', 12, 'a a b a c b ' + 'd a e b f c ' + 'g d h e a i ' + 'f g b h d i ' + 'g'),
  prac: [{ ev: S2('flame', 0, 'a b') }, { ev: S2('flame', 0, 'c d') }, { ev: S2('flame', 0, 'e f') }],
  say: { bad: '「バラが、くしゃみをした」', ok: '「かかとだけは、情熱的だった」', good: '「ギターの弦が、赤くなった」', max: '「夕日が、オーレと言って沈んだ」' } });
STAGES.push({ id: 'kagami', name: '鏡の間', sub: '聞こえたリズムを、逆の順番で返す。くもった鏡なら、そのまま', bpm: 104, bpb: 4, end: 182, scene: 'kagami', loop: 16, color: '#3a4a7a', ink: '#ffffff',
  ev: S2('kagami', 16, 'a b a c ' + 'd e A b ' + 'g f D c ' + 'j E i h ' + 'G e J f'),
  prac: [{ ev: S2('kagami', 0, 'a b') }, { ev: S2('kagami', 0, 'c d') }, { ev: S2('kagami', 0, 'e f') }, { ev: S2('kagami', 0, 'a B') }],
  say: { bad: '「鏡のほうが、先に帰った」', ok: '「右手が、どちらか分からない」', good: '「向こうの自分が、うなずいた」', max: '「どちらが鏡か、鏡も知らない」' } });
{ const fl = (from, row) => S2('flame', 0, row).map(e => ({ ...e, b: from + e.b * 2 / 3, u: 2 / 3 }));
mk(18, 'リミックス18', 'ワールド18の4つが、続けて来る', 128, [].concat(S2('disco', 4, 'u O U P U T O U'), t2(TI('tako2'), tako(36, 's o1|w|o o1 o2|s s1 q3|q1 o2|s1 w3|q3')), fl(68, 'a c d b'), S2('kagami', 100, 'b e A f'), S2('disco', 132, 'O T U P'), t2(TI('tako2'), tako(148, 'o s1 o2|w q3|s s1 o2')), fl(164, 'e g'), S2('kagami', 180, 'j D'), F_(18)), { color: '#4a1f6a', ink: '#ffffff', say: { bad: '「出口も、鏡だった」', ok: '「半分は、向こう側に残った」', good: '「夜と、握手した」', max: '「どの扉も、拍手で開いた」' } }); }

/* ================ ワールド19 ================ */
def('qp', { a: [[[0, 'opA'], [.5, 'bou']], [1], 2], L: [[[0, 'opL'], [1, 'bou'], [3, 'opF']], [2, 3.5], 4], F: [[[-1, 'kyuS'], ...at3('opF', 0, 1, 2, 3)], [.5, 1.5, 2.5, 3.5], 4], G: [[[-1, 'kyuS'], [-.5, 'kyuS'], ...at3('opF', 0, .75, 1.25, 1.75, 2.25, 2.75, 3.25)], [.5, 1, 1.5, 2, 2.5, 3, 3.5], 4] }); // 卓球：はずんだら次で返す。靴が1回鳴ると裏の連打、2回鳴ると半拍の連打。山なりの次は、必ずスマッシュが来る
{ const ty = n => [[...Array(n)].map((_, i) => [i / 2, 'hyoH']), [], 4, [2, 2 + n / 2]]; def('qh', { 1: ty(1), 2: ty(2), 3: ty(3), 4: ty(4), x: [[[0, 'hyoH']], [], 1, [2, 2.5]], y: [[[0, 'hyoH']], [], 3, [2, 2.5]], s: [[[0, 'doro']], [2, 2.5, 3, 3.5], 4] }); } // 花火師：拍子木の数だけ、半拍ずつ長く押す。いつも3拍目から
{ const as = (d, len, n = 4, q = 0) => [[...(n > 4 ? [[0, 'kaneB']] : []), [0, 'ashiO'], [d, 'ashiO']], [...Array(n)].map((_, i) => d * (i + 2)), len]; def('qr', { a: as(1, 8), b: as(1.5, 8), c: as(.75, 4), d: as(.5, 4), e: as(1.25, 8), f: as(J, 4), A: as(1, 12, 8), C: as(.75, 8, 8), D: as(.5, 8, 8), F: as(J, 8, 8) }); } // 消える廊下：足音2つの間かくのまま、4歩。鐘が一緒に鳴ったら8歩
Object.assign(PF, { takkyu: 'qp', hanabi: 'qh', roka: 'qr' }); T.fin19 = { cue: at3('don', 0, 1, 2), hit: [3] };
STAGES.push({ id: 'takkyu', name: '温泉たっきゅう', sub: 'はずんだら返す。靴が鳴ったら、連打が来る', bpm: 138, bpb: 4, end: 182, scene: 'takkyu', loop: 16, color: '#2f7a5a', ink: '#ffffff',
  ev: S2('takkyu', 16, 'a a a a F a a ' + 'L a a F a a G a a ' + 'L F a a G L a a ' + 'F G a a L F G ' + 'a a G F L G a a ' + 'F L G L a a G F L ' + 'L G F G'),
  prac: [{ ev: S2('takkyu', 0, 'a a a a a a a a') }, { ev: S2('takkyu', 0, 'L a a L a a') }, { ev: S2('takkyu', 0, 'a a F a a F') }, { ev: S2('takkyu', 0, 'a a G a a F') }],
  say: { bad: '「浴衣のほうが、よく動いた」', ok: '「1点は、台のおかげ」', good: '「牛乳を、一気に飲みほした」', max: '「旅館の人が、全員見に来た」' } });
two_('bossa', { sub: '日が沈んだあとの浜。入れ替わりも、波も、早い', bpm: 150, end: 182, tint: '#9a86e0', color: '#4a3a8a', ink: '#ffffff',
  ev: kakusu(zz(S2('bossa', 16, bosa([2, 2, 1, 1, 2, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1])), [[56, 72, .5], [104, 120, .5], [148, 164, .5]]), [40, 56], [84, 104], [124, 140], [148, 176]),
  prac: [{ ev: S2('bossa', 0, 'n f B F') }, { ev: S2('bossa', 0, 'n B F B') }, { ev: zz(S2('bossa', 0, 'n f B F'), [[8, 16, .5]]) }],
  say: { bad: '「ヤシの実だけ、上手に浮いていた」', ok: '「月が、拍を貸してくれた」', good: '「どっちも、手前に見えてきた」', max: '「夜の海が、拍手で返した」' } });
STAGES.push({ id: 'hanabi', name: '花火師の夜', sub: '拍子木の数だけ、火を長く。押すのは、いつも3拍目', bpm: 116, bpb: 4, end: 182, scene: 'hanabi', loop: 16, color: '#1f2a5a', ink: '#ffffff',
  ev: S2('hanabi', 16, '2 2 1 2 3 1 2 s ' + 'x y 3 2 4 1 s x y ' + '3 1 4 x y s 2 4 1 ' + 'x y 3 s 4 x y 1 3 ' + 's 4 x y 2 s 3 x y 4 s 3'),
  prac: [{ ev: S2('hanabi', 0, '2 1 2 1') }, { ev: S2('hanabi', 0, '3 2 4 1') }, { ev: S2('hanabi', 0, 'x y s x y s') }],
  say: { bad: '「川だけが、よく燃えた」', ok: '「煙が、いちばんきれいだった」', good: '「橋の上が、しんとなった」', max: '「夜空が、もう一発とせがんだ」' } });
STAGES.push({ id: 'roka', name: '消える廊下', sub: '足音2つの間かくのまま、4歩。曲も明かりも消える', bpm: 112, bpb: 4, end: 182, scene: 'roka', loop: 16, color: '#2a3a3f', ink: '#ffffff',
  ev: S2('roka', 16, 'a a d d a ' + 'b c c a d f ' + 'A e C ' + 'f c b ' + 'F d f A ' + 'e D b'),
  prac: [{ ev: S2('roka', 0, 'a a') }, { ev: S2('roka', 0, 'd c f c') }, { ev: S2('roka', 0, 'b e') }, { ev: S2('roka', 0, 'C D') }],
  say: { bad: '「廊下のほうが、先に帰った」', ok: '「足だけは、覚えていた」', good: '「おばけが、道をゆずった」', max: '「暗やみが、拍をまねしはじめた」' } });
mk(19, 'リミックス19', 'ワールド19の4つが、続けて来る', 126, [].concat(S2('takkyu', 4, 'a a L F a a G L G'), t2(TI('bossa2'), kakusu(S2('bossa', 36, bosa([1, 1, 2, 1, 1, 1, 1], 1).replace('b', 'B')), [52, 68])), S2('hanabi', 68, '2 3 x y s 1 4 x y 1'), S2('roka', 100, 'a d c C b'), S2('takkyu', 132, 'F G L G'), t2(TI('bossa2'), S2('bossa', 148, bosa([1, 1, 1, 1], 1).replace('b', 'B'))), S2('hanabi', 164, 's 4 x y 1'), S2('roka', 180, 'c d D'), F_(19)), { color: '#1f3a4a', ink: '#ffffff', say: { bad: '「宿の鍵を、廊下に落とした」', ok: '「朝ごはんには、間に合った」', good: '「月と、相部屋だった」', max: '「宿帳に、星が5つ付いた」' } });
