// 押した音の高さを、曲の主旋律(leads.json)から決めて game/js/tones.js に書く。譜面を変えたら作り直す
const fs=require('fs'),G='/home/claude/game/js/',L=JSON.parse(fs.readFileSync('/home/claude/mus/leads.json','utf8'));
const s=fs.readFileSync(G+'map.js','utf8')+';'+fs.readFileSync(G+'charts.js','utf8').replace(/Object.assign\(Who/,'0&&Object.assign(Who')+fs.readFileSync(G+'charts2.js','utf8');
const X=new Function(s+';return {STAGES,expand,tune,AMAP}')(),out={},st={all:0,on:0,sus:0,none:0,leap:0,same:0};
const dbg=process.argv.slice(2);
for(const S of X.STAGES){const ch=X.AMAP.ch[S.id]||[],notes=X.expand(S.ev.map(e=>({...e}))).notes;let mel=L[S.id];if(!mel||!mel.length||!ch.length||S.scene==='whale')continue;
 X.tune(notes,ch); // 旋律がない所の予備
 const med=[...mel.map(q=>q[2])].sort((a,b)=>a-b)[mel.length>>1],sh=Math.round((78-med)/12)*12,fold=m=>{m+=sh;while(m>87)m-=12;while(m<70)m+=12;return m};
 const at=b=>{let k=ch[0][1];for(const q of ch)if(q[0]<=b+.01)k=q[1];else break;return [...new Set(k.map(m=>m%12))]};
 let prev=null,pb=-9;const pick=(b,avoid,low)=>{let i=-1;for(let j=0;j<mel.length;j++)if(mel[j][0]<=b+.17)i=j;else break;const c=mel[i],nx=mel[i+1];
  if(c&&Math.abs(c[0]-b)<=.17)return [fold(c[2]),'on'];
  const k=at(b),cur=c&&b<c[0]+Math.max(c[1],1)+.5?fold(c[2]):null,to=nx&&nx[0]-b<4?fold(nx[2]):cur??78,from=prev!=null&&b-pb<3?prev:cur??to;
  let best=null,bs=1e9;for(let m=70;m<=87;m++){if(!k.includes(m%12))continue;const semi=cur!=null&&Math.abs(m-cur)===1?6:0,rough=k.some(x=>(m-x+144)%12===1)?2:0,dir=(to-from)*(m-from)<0?3:0,sc=Math.abs(m-(from+to)/2)+semi+rough+dir+(m===from?4:0)+(m===avoid?9:0)+(Math.abs(m-from)>7?6:0);if(sc<bs){bs=sc;best=m}}
  return [best??cur??78,cur!=null?'sus':'none']};
 let t='';const seq=[];for(const n of notes){const [m,w]=pick(n.b);st.all++;st[w]++;if(prev!=null&&n.b-pb<4){if(Math.abs(m-prev)>9)st.leap++;if(m===prev)st.same++}prev=m;pb=n.b;let r=m;if(n.b2!=null){[r]=pick(n.b2);if(r===m){const k=at(n.b2);for(let q=m+3;q<=Math.min(88,m+9);q++)if(k.includes(q%12)){r=q;break}}prev=r;pb=n.b2}t+=String.fromCharCode(m-22,r-22);seq.push(n.b2!=null?m+'>'+r:m)}
 out[S.id]=t;if(dbg.includes(S.id))console.log(S.id,seq.slice(0,40).join(' '))}
fs.writeFileSync(G+'tones.js','const TONES = '+JSON.stringify(out)+';\n');console.log(JSON.stringify(st),Object.keys(out).length,'曲',fs.statSync(G+'tones.js').size,'バイト');
