# サビの層: 覚えやすい2小節の形を3回くり返し、4回目で開く。和音に合わせて音だけ動かす
import eng; from eng import *; from themes7 import *; from render import *; import sys,json
class Saw:
    rel=.09
    def __init__(s,cut=5200,det=(-.13,-.06,0,.07,.12),sub=0): s.c={}; s.cut=cut; s.det=det; s.sub=sub
    def get(s,m,v=.8):
        if m not in s.c:
            t=np.arange(int(3.2*SR))/SR; r=np.random.default_rng(int(m)); L=0; Rr=0
            for i,d in enumerate(s.det):
                f=440*2**((m+d-69)/12); ph=r.random(); k=np.arange(1,int(min(9000,s.cut*2.2)/f)+1); w=0
                for h in k: w=w+np.sin(2*np.pi*h*(f*t+ph))/h/(1+(h*f/s.cut)**4)**.5
                p=(i/(len(s.det)-1)-.5)*1.5; L=L+w*(1-p)/2; Rr=Rr+w*(1+p)/2
            if s.sub: w=np.sin(2*np.pi*440*2**((m-12-69)/12)*t)*s.sub*2; L=L+w; Rr=Rr+w
            x=np.stack([L,Rr],1); x*=(np.minimum(1,t/.004)*(.72+.28*np.exp(-t*7)))[:,None]; s.c[m]=(x/np.abs(x).max()).astype(np.float32)
        return s.c[m]
class One:
    rel=.05
    def __init__(s,x): s.x=np.stack([x,x],1).astype(np.float32)/np.abs(x).max() if x.ndim==1 else x/np.abs(x).max()
    def get(s,v=.8,p=0): return s.x
_r=np.random.default_rng(5)
def _clap():
    n=int(.24*SR); t=np.arange(n)/SR; z=sosfilt(butter(2,[900,5200],'band',fs=SR,output='sos'),_r.standard_normal((n,2)),axis=0); e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,260),(.009,260),(.018,240),(.026,22))); return z*e[:,None]
def _hey():
    n=int(.34*SR); u=np.arange(n)/n; o=np.zeros((n,2)); 
    for j in range(6):
        f=(190 if j%2 else 285)*2**(_r.normal(0,.9)/12)*np.interp(u,[0,.2,1],[.86,1.12,.8]); ph=2*np.pi*np.cumsum(f)/SR; F=[np.interp(u,[0,.5,1],q)*(1+.04*(j%2)) for q in((520,480,330),(1750,1950,2250),(2500,2600,2900))]; x=0
        for k in range(1,34):
            fk=f*k; x=x+sum(a/(1+((fk-F[i])/w)**2) for i,(a,w) in enumerate(((1,100),(.55,140),(.3,200))))*np.sin(k*ph)/k**.3*(fk<8500)
        x=x+.12*sosfilt(butter(2,[1500,7000],'band',fs=SR,output='sos'),_r.standard_normal(n))*np.exp(-u*18); d=int(abs(_r.normal(0,.006))*SR); x=np.roll(x,d); p=_r.uniform(.15,.85); o+=np.stack([x*(1-p),x*p],1)
    return o*np.interp(u,[0,.03,.55,1],[0,1,.7,0])[:,None]
LEAD=Saw(5200); FAT=Saw(1500,(-.1,0,.1),.5); CLAP=None; HEY=None
def _stab(): # 合いの手は、声ではなく金管と鉦で
    n=int(.3*SR); o=np.zeros((n,2),np.float32)
    for ins,m,g in(('tpst',72,.6),('tpst',79,.5),('tbst',60,.6),('sham',72,.4)): x=I(ins).get(m,.95)[:n]; o[:len(x)]+=x/np.abs(x).max()*g
    for d,g in(('agh',.5),('tamb',.4)): x=O(d).get(.95)[:n]; o[:len(x)]+=x/np.abs(x).max()*g
    return o*np.interp(np.arange(n)/n,[0,.55,1],[1,.7,0])[:,None]
HEY=One(_stab())
class Claps: # 本物の手拍子(6人ぶんの録音)を、毎回ちがう2つ重ねて左右に
    def __init__(s): s.i=0; s.c={}
    def get(s,v=.8,p=0):
        s.i+=1; k=s.i%6
        if k not in s.c:
            f=lambda j,q: soxr.resample(load(sorted(glob.glob(R+'vcsl/**/Clap_rr*.wav',recursive=True))[j%6]),SR*q,SR)[:int(.42*SR)]
            a,b=f(k,1.),f(k+3,.94); m=min(len(a),len(b)); a=a[:m]/np.abs(a).max(); b=b[:m]/np.abs(b).max(); d=int(.006*SR); b=np.concatenate([np.zeros((d,2)),b[:-d]]); x=np.stack([a[:,0]+.45*b[:,0],.45*a[:,1]+b[:,1]],1); x[-2000:]*=np.linspace(1,0,2000)[:,None]; x=bq(x,'hp',220); s.c[k]=(x/np.abs(x).max()).astype(np.float32)
        return s.c[k]
CLAP=Claps()
M=dict(
 kai=[(0,.25,79),(.5,.25,79),(.75,.6,82),(1.5,.5,79),(2.5,.25,77),(2.75,.8,79),(4,.25,79),(4.5,.25,79),(4.75,.6,82),(5.5,.6,84),(6.5,1.2,82)],
 mochi=[(0,.5,76),(.5,.25,79),(.75,.7,81),(1.5,.5,83),(2,1.,76),(3.5,.5,74),(4,.5,76),(4.5,.25,79),(4.75,.7,81),(5.5,.5,86),(6,1.7,83)],
 whale=[(0,2,81),(2,1,78),(3,2.7,83),(6,2,81),(8,1,78),(9,2.7,76)],
 hyaku=[(0,.75,77),(.75,.5,80),(1.5,1.4,84),(3,.9,82),(4,.75,80),(4.75,.5,79),(5.5,2.2,77)],
 tako=[(0,.9,79),(1.5,.4,79),(2.5,.4,77),(3,.9,74),(4,.9,79),(5.5,.4,79),(6.5,.4,82),(7,.9,79)],
 ashika=[(0,.4,78),(.75,.4,78),(1.5,.4,81),(2,.5,83),(2.75,1,81),(4,.4,78),(4.75,.4,78),(5.5,.4,81),(6,1.6,76)],
 clock=[(0,1.9,78),(2,.9,78),(3,.9,81),(4,2.8,83),(7,1.9,81),(9,.9,78),(10,.9,76),(11,2.8,78)],
 jizo=[(0,.95,78),(1,.45,81),(1.5,1.4,83),(3,.9,81),(4,.95,78),(5,.45,76),(5.5,2.2,78)],
 sento=[(.5,.25,74),(.75,.25,76),(1,.5,78),(1.5,1.2,81),(3,.5,78),(3.5,.4,76),(4.5,.25,74),(4.75,.25,76),(5,.5,78),(5.5,2,74)],
 tokoro=[(0,1.4,83),(1.5,.25,81),(1.75,.25,79),(2,.9,78),(3,.9,76),(4,1.4,79),(5.5,.25,78),(5.75,.25,76),(6,1.8,75)],
 yuki=[(0,.45,76),(.5,.45,76),(1,.9,81),(2,.45,80),(2.5,.45,78),(3,.9,76),(4,.45,76),(4.5,.45,76),(5,.9,83),(6,1.7,81)],
 kaba=[(0,1.4,78),(1.5,.9,76),(2.5,1.3,74),(4.5,.45,74),(5,.45,76),(5.5,2.1,78)],
 maki=[(0,.2,76),(.25,.2,76),(.75,.6,79),(1.5,.4,81),(2,.25,82),(2.25,.6,81),(3,.8,79),(4,.2,76),(4.25,.2,76),(4.75,.6,79),(5.5,.4,83),(6,1.4,86)],
 yagi=[(0,.6,80),(.75,.6,80),(1.5,.6,82),(2.25,.6,84),(3,.9,80),(4,.6,80),(4.75,.6,80),(5.5,.6,82),(6.25,1.5,77)],
 kappa=[(0,.4,78),(.5,.4,76),(1,.4,75),(1.5,.9,76),(2.5,.4,71),(3,.9,73),(4,.4,78),(4.5,.4,76),(5,.4,75),(5.5,.9,80),(6.5,1.3,78)],
 dango=[(0,.7,77),(.75,.2,77),(1,.45,79),(1.5,1.3,81),(3,.45,77),(3.5,.45,74),(4,.7,77),(4.75,.2,77),(5,.45,79),(5.5,.45,82),(6,1.7,81)],
 kingyo=[(0,.45,79),(.5,.45,79),(1,.45,82),(1.5,.9,84),(2.5,.45,82),(3,.8,79),(4,.45,77),(4.5,.45,79),(5,.45,82),(5.5,2,79)],
 hiyoko=[(0,.45,79),(.5,.45,79),(1,.45,81),(1.5,.45,79),(2,.9,84),(3,.9,79),(4,.45,77),(4.5,.45,77),(5,.45,79),(5.5,.45,77),(6,1.7,76)],
 tapza=[(0,.6,77),(.667,.3,79),(1,.6,82),(1.667,.9,82),(3,.6,79),(3.667,.3,77),(4,.6,77),(4.667,.3,79),(5,.6,82),(5.667,1.8,84)],
 panda=[(0,.45,81),(.5,.9,79),(1.5,.9,77),(2.5,.45,79),(3,.9,81),(4,.45,81),(4.5,.9,79),(5.5,.9,77),(6.5,1.3,72)])
# (始まり, 終わり, どの曲の形か, 強さ)  強さ .5=ひとりで口ずさむ程度 1=サビ 1.2=最後のサビ
def sec(n,*a): return [(p,q,n,g) for p,q,g in a]
CFG=dict(kappa=sec('kappa',(8,16,.5),(48,80,1),(112,144,1),(144,176,1.2)),mix5=[(4,36,'dango',1),(36,68,'kingyo',1),(68,100,'hiyoko',1),(100,132,'tapza',1),(132,148,'dango',1.1),(148,164,'tapza',1.1),(164,180,'hiyoko',1.1),(180,196,'kingyo',1.2)],**{n:sec(n,(8,48,.5),(48,80,1),(80,112,.5),(112,144,1),(144,176,1.2)) for n in('dango','kingyo','hiyoko','tapza')},kai=sec('kai',(8,16,.5),(48,80,1),(128,160,1.2)),mochi=sec('mochi',(8,16,.5),(48,80,1),(128,160,1.2)),whale=sec('whale',(60,108,.7),(108,156,1)),hyaku=sec('hyaku',(48,80,.8),(96,144,1.1)),
 tako=sec('tako',(8,16,.5),(80,112,1),(144,176,1.2)),ashika=sec('ashika',(8,16,.5),(48,80,1),(128,160,1.2)),clock=sec('clock',(84,140,.9),(252,308,1),(308,364,1.2)),jizo=sec('jizo',(48,80,1),(128,160,1),(160,192,1.2)),
 sento=sec('sento',(8,16,.5),(48,80,1),(96,128,1.2)),tokoro=sec('tokoro',(8,16,.5),(48,80,1),(128,160,1.2)),yuki=sec('yuki',(8,16,.5),(48,80,1),(112,144,1),(144,176,1.2)),
 kaba=sec('kaba',(8,16,.5),(48,80,.9),(112,144,1),(144,176,1.1)),maki=sec('maki',(8,16,.5),(48,80,1),(128,144,1.2)),yagi=sec('yagi',(8,16,.5),(48,80,1),(128,176,1.2)),panda=sec('panda',(8,16,.5),(48,80,.9),(112,144,1),(144,176,1.2)),
 mix4=[(4,36,'kaba',.9),(36,68,'maki',1),(68,100,'yagi',1),(100,132,'panda',1),(132,148,'kaba',1.1),(148,164,'panda',1.1),(164,180,'maki',1.2),(180,196,'yagi',1.2)],
 mix2=[(4,36,'tako',.9),(36,68,'ashika',1),(68,96,'kappa',1),(96,128,'jizo',1),(128,144,'tako',1.1),(144,160,'kappa',1.1),(160,176,'ashika',1.2),(176,200,'jizo',1.2)],
 mix3=[(4,36,'sento',.9),(36,68,'tokoro',1),(68,100,'yuki',1),(132,148,'sento',1.1),(164,180,'yuki',1.2),(180,196,'tokoro',1.2)],
 mix=[(8,40,'kai',1),(40,72,'mochi',1),(104,136,'hyaku',1),(136,152,'kai',1.1),(152,168,'mochi',1.2),(168,184,'hyaku',1.1)])
CLAPS=dict(kappa=(1,3),dango=(1,3),kingyo=(1,3),hiyoko=(1,3),tapza=(1,3),kai=(1,3),mochi=(1,3),ashika=(1,3),jizo=(1,3),sento=(2,),yuki=(1,3),maki=(1,3),yagi=(1,3),panda=(1,3),tako=(1,3),tokoro=(),kaba=(1.5,3),whale=(),hyaku=(2,),clock=())
HEYS=('kai','ashika','yuki','maki','jizo','tako','kingyo','kappa')
# ---- 元の旋律をサビだけ休ませ、低音の根音を控える ----
NT=[]; ROOT=[]; NT_=[]; ROOT_=[]; ST=dict(args=None,mute=[]); _in=Song.__init__; _me=Song.mel; _no=Song.note
def init(s,*a,**k): _in(s,*a,**k); ST['args']=ST['args'] or (a,k)
def mel(s,k,ins,b0,notes,*a,**kw): return _me(s,k,ins,b0,[q for q in notes if not any(p<=b0+q[0]<e for p,e in ST['mute'])],*a,**kw)
def note(s,k,ins,beat,m,*a,**kw):
    if not str(k).startswith(('lead','solo','syn')): NT.append((beat,dur,m)) if (dur:=a[0] if a else kw.get('dur',1)) else None
    if k in('bass','cb','sub','tuba','b'): ROOT.append((beat,m))
    return _no(s,k,ins,beat,m,*a,**kw)
def snap(p,pc): return min((q for q in range(p-6,p+7) if q%12 in pc),key=lambda q:(abs(q-p),q))
def layer(x,n):
    ROOT_[:]=ROOT; NT_[:]=NT
    cf=CFG.get(n)
    if not cf: return x
    a,k=ST['args']; s=Song(*a,**k); q=s.bpb if n!='mix2' else 4; ch=sorted(CHS)
    if not ch: # 和音の控えがない曲は、鳴っている音から1小節ごとに拾う
        for i in range(int(max(t for t,_,_ in NT)/q)+1):
            w=sorted({int(m) for t,d,m in NT if t<(i+1)*q-.3 and t+d>i*q+.3 and 50<=m<=74}); ch.append([i*q,w or ch[-1][1]])
    bs=np.array([c[0] for c in ch])
    def C(b): i=max(0,int(np.searchsorted(bs,b+.01))-1); return {m%12 for m in ch[i][1]},{m%12 for j in range(max(0,i-1),min(len(ch),i+2)) for m in ch[j][1]},ch[i][1]
    rt=sorted(ROOT); env_=np.ones(s.n,np.float32); on=np.zeros(s.n,bool)
    for b0,b1,nm,g in cf:
        u=.5 if n=='mix2' and nm=='clock' else 1; mo=[(t*u,d*u,p) for t,d,p in M[nm]]; P={'whale':12,'clock':14*u}.get(nm,8); full=g>=.7; base=np.mean([m for _,_,m in M[nm]]); reps=int(np.ceil((b1-b0)/P)); i0=int(s.T(b0)*SR); i1=int(s.T(b1)*SR)
        if full: env_[i0:i1]=.8; 
        on[i0:i1]=full
        for r in range(reps):
            e=(r%4==3) or r==reps-1
            for j,(t,d,p) in enumerate(mo):
                if e and t>=P/2:   # 4回目は上へ開いて伸ばす
                    if t-P/2>mo[0][0]+.01: continue
                    t=P/2; d=P/2*.8; p=int(max(m for _,_,m in M[nm]))+2
                b=b0+r*P+t
                if b>=b1: continue
                tt=b if nm!='tako' else np.floor(b)+(.667 if abs(b%1-.5)<.01 else b%1); c,w,v=C(tt); strong=d>=.7*u or abs(t%(2*u))<.01; m=snap(p,c if strong else w); d=min(d,b1-b)
                if not full: s.note('lead',I('vib' if nm not in('mochi','tokoro','panda') else 'koto'),tt,m,d,.8); s.note('lead',LEAD,tt,m-12,d,.7,g=.12); continue
                soft=nm in('kaba','panda','whale','sento')
                s.note('syn',LEAD,tt,m,d,.8,g=.34 if soft else .5,rel=.08); s.note('syn',LEAD,tt,m-12,d,.8,g=.3 if soft else .55,rel=.08)
                if soft: s.note('lead',I('fl'),tt,m,d,.9); s.note('lead',I('vln'),tt,m,d,.8,atk=.02); s.note('lead',I('vib'),tt,m,d,.8)
                else: s.note('lead',I('tp' if d>.35 else 'tpst'),tt,m if m<=84 else m-12,d,.95); s.note('lead',I('vlnsp' if d<.35 else 'vln'),tt,m if m<=86 else m-12,d,.9,atk=.01 if d>.35 else 0); s.note('lead',I('tb' if d>.35 else 'tbst'),tt,m-24 if m-24>=40 else m-12,d,.9)
                if g>1.05:   # 最後は下にハモり
                    h=max((z for z in range(m-9,m-2) if z%12 in c),default=m-12); s.note('syn',LEAD,tt,h,d,.8,g=.3); s.note('lead',I('vln'),tt,max(h,56),d,.7,atk=.02)
        if not full: continue
        # 厚み: 根音のオクターブ、伸ばす和音、手拍子、足踏み、合いの手
        bars=int(round((b1-b0)/q)) if nm!='clock' else 0
        for i in range(bars):
            b=b0+i*q; c,w,v=C(b); near=[m for t,m in rt if b-.01<=t<b+.6] or [min(v)]; r0=near[0]
            while r0>45: r0-=12
            while r0<33: r0+=12
            for m,gg in((r0,.55),(r0+7 if (r0+7)%12 in c else r0+12,.3)): s.note('pad',FAT,b,m,q*.96,.8,g=gg*(.6 if nm in('kaba','panda','whale') else 1),rel=.1)
            for m in sorted(v)[-3:]:
                mm=m+12 if m<62 else m; s.note('pad',I('vln'),b,mm,q*.97,.7,atk=.05); s.note('pad',LEAD,b,mm-12,q*.96,.6,g=.1)
            s.note('pad',I('vlc'),b,r0+12,q*.97,.7,atk=.04)
            for t in CLAPS[nm]: s.hit('clap',CLAP,b+t,.9,hum=0); s.hit('clap',O('tamb'),b+t,.7,g=.4)
            if CLAPS[nm] and nm not in('kaba','panda','sento'):
                s.hit('low',O('taiko'),b,.95,g=.6); s.hit('low',O('k2'),b,.95,g=.5)
            if nm in HEYS and i%4==3: s.hit('hey',HEY,b+q-1,.9,g=.8,hum=0); s.hit('hey',HEY,b+q-.5 if nm!='tako' else b+q-.333,.9,g=.65,hum=0)
        if g>=1:
            for t in((0,.25,.5,.75) if nm not in('whale','clock') else()): s.hit('low',O('taiko'),b0-1+t,.6+.12*t*4,g=.5)
    lv_=dict(lead=1.05,syn=.26,pad=.4,clap=.5,low=.8,hey=.42); sd=dict(lead=.2,syn=.14,pad=.12,clap=.12,low=.03,hey=.16)
    if 'syn' in s.t: s.t['syn']=bq(bq(s.t['syn'],'hp',240),'pk',3000,1,-2)
    if 'pad' in s.t: s.t['pad']=comp(s.t['pad'],-20,3)
    y=submix(s,lv_,sd,1.5); m=min(len(x),len(y)); x=x[:m]; y=y[:m]; on=on[:m]
    r=lambda z:np.sqrt((z.astype(np.float64)**2).mean()+1e-12)
    k=r(x[on])*10**(-1.5/20)/r(y[on]) if on.any() else 1
    e=np.convolve(env_[:m:64],np.hanning(41)/20,'same'); e=np.interp(np.arange(m),np.arange(len(e))*64,e)
    z=x*e[:,None]+y*k
    z=z+.3*sat(bq(comp(z,-28,5,.004,.1)*2.2,'lp',7000),1.6)*r(z)/.3   # 並列の圧縮で密度を出す
    print(n,'hook %.1fdB'%(20*np.log10(k*r(y[on])/r(x[on])))); return z
def thick(z,n,chs=None):
    from heavy import from_hook
    a,k=ST['args']; q=a[2] if len(a)>2 else k.get('bpb',4); return from_hook(z,(a,k),n,CFG.get(n,[]),[list(c) for c in(chs or CHS)],list(ROOT_),list(NT_),q)
def go(names):
    import render,render2,render3,render4,render5,render6,render7
    def out2(x,n):
        z=layer(x,n); z=thick(z,n); z=master(z,-13.8,hs=1.5,lowg=.5); _o(z,n)
    _o=render.out; Song.__init__=init; Song.mel=mel; Song.note=note
    for r in(render,render2,render3,render4,render5,render6,render7): r.out=out2
    for n in names:
        f=next(getattr(r,'s_'+n) for r in(render7,render6,render5,render4,render3,render2,render) if hasattr(r,'s_'+n)); CHS.clear(); ROOT.clear(); NT.clear(); ST['args']=None; ST['mute']=[(a,b) for a,b,_,g in CFG.get(n,[]) if g>=.7]; f()
if __name__=='__main__': go(sys.argv[1:])
