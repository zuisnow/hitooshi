# 重厚感の層: 低弦・チューバ・ホルン・ビオラとバイオリンの厚い和音・大太鼓・ティンパニを、曲の和音と低音に合わせて足す
from eng import *; from inst import I,O,R
from themes import submix
class Timp:
    P=((1,41.56),(2,53.59),(5,54.62),(3,56.33),(4,59.02))
    def __init__(s): s.c={}; s.rel=.6
    def get(s,m,v=.8):
        while m>60: m-=12
        while m<40: m+=12
        if m not in s.c:
            i,p=min(s.P,key=lambda q:abs(q[1]-m)); s.c[m]=[]
            for r in(1,2):
                f=sorted(glob.glob(R+f'vcsl/**/Timpani 1/Hit/Timpani{i}_Hit_v4_rr{r}*',recursive=True))[0]; x=load(f); q=2**((m-p)/12); y=soxr.resample(x,SR*q,SR); s.c[m].append(y/np.abs(y).max())
        s.c[m]=s.c[m][::-1]; return s.c[m][0]
TIMP=Timp()
# 強さ: 全体, 打楽器, 刻み(低弦の8分)
W=dict(kaba=(-10,0,0),panda=(-10,0,0),sento=(-10,0,0),tako=(-10.5,0,0),whale=(-8,0,0),hyaku=(-7.5,1,0),bijutsu=(-9.5,0,0),tapza=(-9,1,0),kai=(-8.5,1,1),clock=(-8.5,1,0),kame=(-9,1,0),kani=(-9,1,0),rakko=(-9,1,0))
WD=(-7.5,1,1)
_sus={}
def swell(s,b,big):
    # シンバルのロールの山を、場面の頭にぴったり合わせる
    n,pk=(('2s',1.61) if big else ('1.5s',1.03))
    if n not in _sus: _sus[n]=load(sorted(glob.glob(R+f'vcsl/**/susCymb1_cresc_{n}.wav',recursive=True))[0])
    x=_sus[n]; x=x/np.abs(x).max(); i=int((s.T(b)-pk)*SR); 
    if i<0: return
    y=x[:int((pk+1.2)*SR)].copy(); f=int(1.1*SR); y[-f:]*=np.linspace(1,0,f)[:,None]**2; t=s.tr('cym'); e=min(s.n,i+len(y)); t[i:e]+=y[:e-i]*(.8 if big else .55)
def heavy(x,args,n,seg,q,w=None,tri=False):
    """seg: [(始まり, 長さ, 根音の高さ, 和音, 強さ 0弱 1サビ 2最後, 場面の頭か)]"""
    g,pc_,ost=w or W.get(n,WD); g+=1.5; a,k=args; s=Song(*a,**k); s.T(0); top=76; low=[]
    for j,(b,d,r,v,L,hd) in enumerate(seg):
        pc={m%12 for m in v}; r0=r%12+36 if r%12<4 else r%12+24; r1=r0+12 if r0<38 else r0; fifth=r1+7 if (r1+7)%12 in pc else r1+12; D=d*.98; full=L>0
        # 底: コントラバスとチューバ
        s.note('lowstr',I('cbs'),b,r0,D,.85 if full else .55,atk=.02)
        s.note('lowstr',I('vlc'),b,r1 if r1>=36 else r1+12,D,.8 if full else .55,atk=.03)
        if full: s.note('lowstr',I('vlc'),b,fifth if fifth>=43 else fifth+12,D,.7,atk=.03); s.note('tuba',I('tubaR'),b,r0,min(D,q*.9),.85 if L>1 else .7,atk=.015)
        # まん中: ビオラは和音、バイオリンは前の音に近い所へなめらかに
        mid=sorted({(m-55)%12+55 for m in v})[:4]
        for m in mid: s.note('strs',I('vla'),b,m,D,.75 if full else .5,atk=.05,p=.3)
        c=[m for m in range(68,85) if m%12 in pc]; top=min(c,key=lambda m:(abs(m-top)+(0 if 71<=m<=81 else 3),-m)) if c else top; sec=max((m for m in c if m<top-2),default=top-12)
        if full:
            for m,vv in((top,.85),(sec,.7),(top-12,.65)): s.note('strs',I('vln'),b,m,D,vv,atk=.05,p=-.35)
            hn=[m for m in range(53,68) if m%12 in pc][-3:]
            for m in(hn if L>1 else hn[::2]): s.note('horn',I('hn'),b,m,D,.85 if L>1 else .7,atk=.03,p=-.15)
            if L>1:
                for m in(r1+12 if r1<46 else r1,): s.note('horn',I('tb'),b,m,D,.8,atk=.02,p=.2)
            if ost and not tri and q==4:
                for i in range(int(d*2)):
                    m=(r1,r1,fifth,r1,r1+12,r1,fifth,r1)[i%8]; s.note('ost',I('vlcsp'),b+i*.5,m if m>=36 else m+12,.4,.95 if i%4==0 else .7)
        elif hd is None: pass
        if pc_:
            if full: s.hit('bd',O('bd'),b,.95 if hd or L>1 else .8,g=1. if hd else .6); 
            if hd: s.note('timp',TIMP,b,r%12+48,min(3,d),.9,g=1.)
            elif L>1 and j%2: s.note('timp',TIMP,b,r%12+48,1,.8,g=.6); s.note('timp',TIMP,b+d-q/4 if d>=q else b,r%12+48,1,.7,g=.45)
        elif hd and full: s.hit('bd',O('bd'),b,.7,g=.5)
        if hd and full: swell(s,b,L>1); s.hit('cym',O('clash'),b,.9,g=.75 if pc_ else .3)
        if hd and L>1: s.note('bell',I('bell'),b,r%12+48 if r%12+48<=64 else r%12+48-12,6,.9,g=.8)
        if hd and full and pc_ and b>=q: # 場面の前の駆けこみ
            for i in range(4): s.hit('bd',O('taiko'),b-1+i*.25,.5+.13*i,g=.25+.12*i)
    for z,(f,qq,gg) in dict(strs=(260,.7,-2),horn=(300,.7,-1.5)).items():
        if z in s.t: s.t[z]=bq(bq(s.t[z],'hp',130),'pk',f,qq,gg)
    if 'lowstr' in s.t: s.t['lowstr']=comp(bq(s.t['lowstr'],'pk',160,1,1.5),-20,3)
    y=submix(s,dict(lowstr=1.15,tuba=.75,strs=.8,horn=.62,ost=.5,bd=.95,timp=.6,cym=.32,bell=.3),dict(lowstr=.12,tuba=.16,strs=.4,horn=.34,ost=.2,bd=.12,timp=.22,cym=.25,bell=.45),2.3)
    m=min(len(x),len(y)); x=x[:m]; y=y[:m]
    # 元の曲が黙る所では、いっしょに黙る
    h=2048; N=m//h+1; f=lambda z:np.sqrt(np.array([ (z[i*h:(i+1)*h]**2).mean() if i*h<m else 0 for i in range(N)])+1e-12); ex=f(x); ref=np.percentile(ex,60)
    gt=np.clip((20*np.log10(ex/ref)+30)/14,0,1); gt=np.maximum(gt,np.concatenate([[0,0],gt[:-2]])*.7); G=np.interp(np.arange(m),np.arange(N)*h+h/2,np.convolve(np.pad(gt,2,mode='edge'),np.ones(5)/5,'valid')); 
    on=np.zeros(m,bool)
    for b,d,r,v,L,hd in seg:
        if L>0: on[int(s.T(b)*SR):int(s.T(b+d)*SR)]=1
    if not on.any(): on[:]=1
    rm=lambda z:np.sqrt((z.astype(np.float64)**2).mean()+1e-12); y=y*(10**(g/20)*rm(x[on])/rm(y[on]))
    # 元の太鼓が鳴った瞬間だけ、少し引っこんで道をあける
    lo=np.abs(sosfilt(butter(2,130,fs=SR,output='sos'),x.mean(1))); y=comp(y,-26,1.5,.004,.13,key=np.stack([lo,lo],1)/(np.percentile(lo,99.5)+1e-9)*.5)
    # いちばん底: 根音の深い低音を、曲の低音のふくらみに合わせて鳴らす。もともと深い曲には足さない
    bs=sosfilt(butter(2,[55,140],'band',fs=SR,output='sos'),x.mean(1)); e=np.sqrt(np.convolve(bs**2,np.ones(1764)/1764,'same')); e=np.minimum(1,e/(np.percentile(e,90)+1e-9)); u=np.zeros(m); ph=0.
    for b,d,r,v,L,hd in seg:
        i0,i1=int(s.T(b)*SR),min(m,int(s.T(b+d)*SR))
        if i1<=i0: continue
        k=r%12+24; k=k+12 if k<27 else k; f=440*2**((k-69)/12); t=np.arange(i1-i0); p=ph+2*np.pi*f*t/SR; ph=(p[-1]+2*np.pi*f/SR)%(2*np.pi); w=np.minimum(1,np.minimum(t/500,(i1-i0-t)/500)); u[i0:i1]=(np.sin(p)+.12*np.sin(2*p))*(.55,1,1.1)[L]*(.35+.65*w)
    u*=e; P=np.abs(np.fft.rfft(x.mean(1)))**2; fr=np.fft.rfftfreq(m,1/SR); cur=P[(fr>25)&(fr<60)].sum()/P.sum(); tgt=.09 if pc_ else .055; need=max(0,tgt-cur)
    u*=np.sqrt(need*(x.mean(1)**2).mean()/((u**2).mean()+1e-12)); print('   底 %.1f%% → %.1f%%'%(cur*100,max(cur,tgt)*100))
    z=x+y*G[:,None]+u.astype(np.float32)[:,None]
    z=polish(z)
    # 強弱: ふだんは一歩引き、サビで開く
    P=[]; 
    for b,d,r,v,L,hd in seg: t=s.T(b)*SR; gg=(-2.3,0,.9)[L]; P+=([(t-900,P[-1][1]),(t,gg)] if P and P[-1][1]!=gg else [(t,gg)])
    c=np.interp(np.arange(0,m,64),[p for p,_ in P],[g for _,g in P]); c=np.repeat(c,64)[:m]; return (z*(10**(c/20))[:,None]).astype(np.float32)
def polish(z):
    # つや: 低音の倍音(小さいスピーカーでも重さが分かる)と、高い帯の空気
    lo=sosfilt(butter(2,[45,130],'band',fs=SR,output='sos'),z,axis=0); r=np.sqrt((z**2).mean()); h=np.tanh(lo/(r+1e-9)*1.6); h=h+.5*np.abs(h); h=sosfilt(butter(2,[150,520],'band',fs=SR,output='sos'),h,axis=0)*r
    hi=sosfilt(butter(2,3500,'high',fs=SR,output='sos'),z,axis=0); a=np.tanh(hi/(np.sqrt((hi**2).mean())+1e-9)*.9); a=sosfilt(butter(2,[7000,16000],'band',fs=SR,output='sos'),a,axis=0)*np.sqrt((hi**2).mean())
    z=z+.22*h+.4*a; z=bq(z,'pk',330,.8,-1.2); return comp(z,-20,1.8,.02,.16,mk=1).astype(np.float32)
# hook.layer から: 控えた低音と和音から、小節ごとの土台を作る
def from_hook(x,args,n,cf,chs,root,nt,q):
    if not chs: # 和音の控えがない曲は、鳴っている音から1小節ごとに拾う
        chs=[]
        for i in range(int(max(t for t,_,_ in nt)/q)+1):
            w_=sorted({int(m) for t,d,m in nt if t<(i+1)*q-.3 and t+d>i*q+.3 and 50<=m<=74})
            if w_ or chs: chs.append([i*q,w_ or chs[-1][1]])
    ch=sorted(chs); ev=[]
    for i,(b,v) in enumerate(ch):
        e=ch[i+1][0] if i+1<len(ch) else b+q*1.5
        if e-b<.45: continue
        k=b
        while k<e-.4: d=min(q if q!=7 else 7,e-k); ev.append((k,d,v)); k+=d
    rt=sorted(root); seg=[]; pv=-1; end=ch[-1][0]
    for b,d,v in ev:
        pc={m%12 for m in v}; c=[m for t,m in rt if b-.05<=t<b+.35] or [min((m for t,dd,m in nt if t<=b+.1 and t+dd>b+.2),default=min(v))]; r=int(min(c)); 
        if r%12 not in pc: r=int(min(v)) if min(v)%12 in pc else r
        L=max((2 if g>1.05 else 1 for p,e,_,g in cf if g>=.7 and p-.01<=b<e),default=0)
        if b>=end-.01: L=max([1]+[2 for *_,g in cf if g>1.05])
        seg.append((b,d,r,v,L,L!=pv and (L>0 or pv>0))); pv=L
    return heavy(x,args,n,seg,q)
