// 押した音の高さを、曲の主旋律(leads.json)から決めて game/js/tones.js に書く。譜面を変えたら作り直す
const fs=require('fs'),G='/home/claude/game/js/',L=JSON.parse(fs.readFileSync('/home/claude/mus/leads.json','utf8'));
const s=fs.readFileSync(G+'map.js','utf8')+';'+fs.readFileSync(G+'charts.js','utf8').replace(/Object.assign\(Who/,'0&&Object.assign(Who')+fs.readFileSync(G+'charts2.js','utf8');
const X=new Function(s+';return {STAGES,expand,lineOf,AMAP}')(),out={},mels={},st={all:0};
const dbg=process.argv.slice(2);
for(const S of X.STAGES){const ch=X.AMAP.ch[S.id]||[],notes=X.expand(S.ev.map(e=>({...e}))).notes;let mel=L[S.id];if(!mel||!mel.length||!ch.length||S.scene==='whale')continue;
 X.lineOf(notes,mel,ch); st.all+=notes.length;
 if(S.mixup){mels[S.id]=mel;continue}
 out[S.id]=notes.map(n=>String.fromCharCode(n.tone-22,n.tone2-22)).join('');if(dbg.includes(S.id))console.log(S.id,notes.slice(0,40).map(n=>n.b2!=null?n.tone+'>'+n.tone2:n.tone).join(' '))}
fs.writeFileSync(G+'tones.js','const TONES = '+JSON.stringify(out)+';\nconst MELS = '+JSON.stringify(mels)+';\n');console.log(JSON.stringify(st),Object.keys(out).length,'曲',fs.statSync(G+'tones.js').size,'バイト');
