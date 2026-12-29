import numpy as np, soundfile as sf, soxr, glob, re, os, hashlib
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
SR=44100; R='/home/claude/smp/'
rng=np.random.default_rng(7)
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def n2m(s):
    m=re.match(r'([A-Ga-g])([#b]?)(-?\d)$',s); return NN[m[1].upper()]+{'#':1,'b':-1,'':0}[m[2]]+12*(int(m[3])+1)
_c={}
def load(p):
    if p not in _c:
        x,sr=sf.read(p,dtype='float32',always_2d=True)
        if x.shape[1]==1: x=np.repeat(x,2,1)
        x=x[:,:2]
        pk=np.abs(x).max()+1e-9; e=np.abs(x).max(1)
        on=np.argmax(e>pk*0.03); on=max(0,on-int(sr*.001))
        x=x[on:int(on+sr*9)]
        if sr!=SR: x=soxr.resample(x,sr,SR)
        _c[p]=x.astype(np.float32)
    return _c[p]
def f0(x):
    x=x[int(.08*SR):int(.5*SR)].mean(1)
    if len(x)<4000: return None
    n=1<<17; X=np.abs(np.fft.rfft(x*np.hanning(len(x)),n)); ac=np.fft.irfft(X**2)
    lo,hi=int(SR/2200),int(SR/27); ac=ac[:hi+2]; ac=ac/ac[0]; i=lo
    while i<hi and ac[i]>ac[i+1]: i+=1
    pk=ac[i:hi].max(); j=i
    while not(ac[j]>.85*pk and ac[j]>=ac[j-1] and ac[j]>=ac[j+1]): 
        j+=1
        if j>=hi: return None
    a,b,c=ac[j-1],ac[j],ac[j+1]; return SR/(j+.5*(a-c)/(a-2*b+c+1e-12))
class Inst:
    """zones: list of (midi, vel layer 0..1, path)"""
    def __init__(s,name,files,rx,layer=None,shift=None,rel=.12,tune=True):
        s.name=name; s.rel=rel; s.z={}; s.k={}; s.pc={}; s.ft={}
        ly=set(); raw=[]
        for f in files:
            m=re.search(rx,os.path.basename(f))
            if not m: continue
            l=float(layer(f)) if layer else 0
            raw.append((n2m(m[1]),l,f)); ly.add(l)
        ly=sorted(ly)
        if shift is None:
            d=[]
            for m,l,f in raw[::max(1,len(raw)//12)]:
                h=f0(load(f))
                if h: d.append(round((69+12*np.log2(h/440)-m)/12)*12)
            shift=int(np.median(d)) if d else 0
        s.shift=shift
        for m,l,f in raw: s.z.setdefault(m+shift,{}).setdefault(ly.index(l),[]).append(f)
        s.nl=len(ly); s.ms=sorted(s.z); s.tune=tune
        print(f'{name}: {len(raw)} zones {s.ms[0]}-{s.ms[-1]} layers {s.nl} shift {shift}')
    def get(s,m,vel):
        zm=min(s.ms,key=lambda a:abs(a-m)+(.1 if a<m else 0)); L=s.z[zm]
        l=min(L,key=lambda a:abs(a-min(s.nl-1,int(vel*s.nl)))); fs=L[l]
        k=(zm,l); s.k[k]=(s.k.get(k,0)+1); f=fs[s.k[k]%len(fs)]
        q=round(m,3)
        if (f,q) not in s.pc:
            x=load(f); c=0
            if s.tune:
                if f not in s.ft:
                    h=f0(x); d=0
                    if h: 
                        d=69+12*np.log2(h/440)-zm; d=((d+6)%12)-6
                        if abs(d)>.6: d=0
                    s.ft[f]=d
                c=s.ft[f]
            r=2**((m-zm-c)/12)
            y=x if abs(r-1)<1e-4 else soxr.resample(x,SR*r,SR,quality='HQ')
            s.pc[(f,q)]=y/(np.abs(x).max()+1e-9)
        return s.pc[(f,q)]
class One:
    """unpitched, mic layers summed. groups: list of globs with weights; velocity layers by number"""
    def __init__(s,parts,rx=r'vl?(\d+)'):
        s.L={}; s.k={}
        base,_=parts[0]; fs=sorted(glob.glob(R+base))
        assert fs,base
        for f in fs:
            m=re.search(rx,os.path.basename(f)); l=int(m[1]) if m else 0
            s.L.setdefault(l,[]).append([f])
        s.parts=parts; s.ls=sorted(s.L); s.c={}
    def get(s,vel,p=0):
        l=s.ls[min(len(s.ls)-1,int(vel*len(s.ls)))]; a=s.L[l]
        s.k[l]=s.k.get(l,0)+1; i=s.k[l]%len(a); key=(l,i,p)
        if key not in s.c:
            f=a[i][0]; out=None; b0=s.parts[0][0]
            for sub,w in s.parts:
                if isinstance(sub,tuple): g=f
                g=f
                if sub is not b0:
                    for x,y in sub: g=g.replace(x,y)
                x,sr=sf.read(g,dtype='float32',always_2d=True)
                if x.shape[1]==1:x=np.repeat(x,2,1)
                x=x[:int(sr*5),:2]*w
                if out is None: out=x.copy()
                else:
                    n=min(len(out),len(x)); out=out[:n]+x[:n]
            e=np.abs(out).max(1); on=max(0,np.argmax(e>e.max()*.08)-int(sr*.0008)); out=out[on:]
            out=soxr.resample(out,sr*2**(p/12),SR); s.c[key]=out/np.abs(out).max()
        return s.c[key]
def env(x,dur,rel,atk=0):
    n=int(dur*SR); r=int(rel*SR); y=x[:n+r].copy()
    if len(y)>n: y[n:]*=np.exp(-np.linspace(0,6,r))[:len(y)-n,None]
    if atk: a=min(len(y),int(atk*SR)); y[:a]*=np.linspace(0,1,a)[:,None]**1.3
    f=min(len(y),400); y[-f:]*=np.linspace(1,0,f)[:,None]
    return y
def bq_(x,typ,f,q=.707,g=0):
    A=10**(g/40); w=2*np.pi*f/SR; a=np.sin(w)/(2*q); c=np.cos(w)
    if typ=='pk': b=[1+a*A,-2*c,1-a*A]; d=[1+a/A,-2*c,1-a/A]
    elif typ=='ls':
        t=2*np.sqrt(A)*a; b=[A*((A+1)-(A-1)*c+t),2*A*((A-1)-(A+1)*c),A*((A+1)-(A-1)*c-t)]; d=[(A+1)+(A-1)*c+t,-2*((A-1)+(A+1)*c),(A+1)+(A-1)*c-t]
    elif typ=='hs':
        t=2*np.sqrt(A)*a; b=[A*((A+1)+(A-1)*c+t),-2*A*((A-1)+(A+1)*c),A*((A+1)+(A-1)*c-t)]; d=[(A+1)-(A-1)*c+t,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-t]
    elif typ=='hp': b=[(1+c)/2,-(1+c),(1+c)/2]; d=[1+a,-2*c,1-a]
    elif typ=='lp': b=[(1-c)/2,1-c,(1-c)/2]; d=[1+a,-2*c,1-a]
    return lfilter(np.array(b)/d[0],np.array(d)/d[0],x,axis=0).astype(np.float32)
def bq(x,*a,**k):
    return bq_(x+1e-9,*a,**k)  # 無音区間の非正規化数で極端に遅くなるのを防ぐ
def comp(x,th=-18,ratio=3,atk=.008,rel=.12,mk=0,key=None):
    k=x if key is None else key
    h=64; e=np.abs(k).max(1); n=len(e)//h; e=e[:n*h].reshape(n,h).max(1); db=20*np.log10(e+1e-6)
    g=np.minimum(0,(th-db)*(1-1/ratio)); o=np.zeros(n); s=0; a=np.exp(-h/SR/atk); r=np.exp(-h/SR/rel)
    for i in range(n):
        c=a if g[i]<s else r; s=c*s+(1-c)*g[i]; o[i]=s
    G=np.interp(np.arange(len(x)),np.arange(n)*h,o); return (x*(10**((G+mk)/20))[:,None]).astype(np.float32)
_ir={}
def ir(t60,pre=.018,bright=6500,seed=1,early=True):
    k=(t60,pre,bright,seed)
    if k in _ir: return _ir[k]
    r=np.random.default_rng(seed); n=int(SR*t60*1.2); t=np.arange(n)/SR; out=np.zeros((n,2),np.float32)
    for lo,hi,m in((80,400,1.05),(400,2000,1.),(2000,5000,.7),(5000,12000,.42)):
        z=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),r.standard_normal((n,2)),axis=0)
        w=1 if hi<=2000 else (.9 if bright>4000 else .4)
        out+=(z*w*np.exp(-6.91*t/(t60*m))[:,None]).astype(np.float32)
    out*=(1-np.exp(-t/.012))[:,None]
    if early:
        for i in range(14): 
            p=int(SR*(.004+r.random()*.07)); out[p,r.integers(2)]+=r.choice([-1,1])*3*np.exp(-p/SR*18)
    out=np.concatenate([np.zeros((int(pre*SR),2),np.float32),out]); out/=np.sqrt((out**2).sum(0)).mean(); out=bq(out,'hp',160)
    _ir[k]=out.astype(np.float32); return _ir[k]
def rev(x,t60=1.6,**k):
    h=ir(t60,**k); return np.stack([fftconvolve(x[:,c],h[:,c]) for c in(0,1)],1)[:len(x)].astype(np.float32)
def sat(x,d=1.5): return (np.tanh(x*d)/np.tanh(d)).astype(np.float32)
def width(x,w):
    m=x.mean(1,keepdims=True); s=x-m; return m+s*w
def pan(x,p):
    m=np.stack([x[:,0]*np.cos((p+1)*np.pi/4),x[:,1]*np.sin((p+1)*np.pi/4)],1)*1.414; return m
def att(x):
    e=np.abs(x[:int(.25*SR)]).max(1); return min(.09,max(0,np.argmax(e>=.45*e.max())/SR-.003))*1000
class Song:
    def __init__(s,bpm,bars,bpb=4,tail=2.5):
        # bpmに小節ごとのリストを渡すとテンポが変わる
        s.bpb=bpb; L_=list(bpm) if hasattr(bpm,'__len__') else None; s.map=None
        if L_: s.map=np.concatenate([[0],np.cumsum([60/x*bpb for x in L_])]); s.last=60/L_[-1]; bpm=bars*bpb*60/s.map[bars]
        s.bpm=bpm; s.sp=60/bpm; s.n=int((s.T(bars*bpb)+tail)*SR); s.t={}
    def T(s,b):
        if s.map is None: return b*s.sp
        q=b/s.bpb; k=len(s.map)-1
        return float(np.interp(q,np.arange(k+1),s.map)) if q<=k else float(s.map[-1]+(b-k*s.bpb)*s.last)
    def tr(s,k):
        if k not in s.t: s.t[k]=np.zeros((s.n,2),np.float32)
        return s.t[k]
    def put(s,k,x,beat,g=1,ms=0):
        i=int((s.T(beat)+ms/1000)*SR); b=s.tr(k)
        if i<0: x=x[-i:]; i=0
        e=min(s.n,i+len(x)); 
        if e>i: b[i:e]+=x[:e-i]*g
    def note(s,k,ins,beat,m,dur,vel=.7,g=None,hum=3,rel=None,atk=0,det=0,ms=0,p=0):
        x=env(ins.get(m+det,vel),s.T(beat+dur)-s.T(beat),ins.rel if rel is None else rel,atk)
        if p: x=pan(x,p)
        s.put(k,x,beat,(vel**1.4 if g is None else g),ms+rng.normal(0,hum)*.5-att(x))
    def mel(s,k,ins,b0,notes,vel=.7,tr=0,leg=1.0,**kw):
        for q in notes: s.note(k,ins,b0+q[0],q[1]+tr,q[2]*leg,vel*(q[3] if len(q)>3 else 1)*rng.uniform(.94,1.04),**kw)
    def hit(s,k,o,beat,vel=.7,g=None,hum=2,p=0,pn=0,ms=0,dur=None,rel=.05):
        x=o.get(min(.99,vel),p)
        if dur: x=env(x,dur,rel)
        if pn: x=pan(x,pn)
        s.put(k,x,beat,(vel**1.3 if g is None else g),ms+rng.normal(0,hum)*.4-att(x))
    def pat(s,k,o,b0,st,step=.25,vel=.7,sw=0,bars=1,**kw):
        V={'X':1.,'x':.72,'o':.5,'.':0,'g':.3,' ':0}
        st=st.replace(' ','').replace('|','')
        for i,c in enumerate(st):
            v=V[c]*vel
            if v: s.hit(k,o,b0+i*step+(sw*step if i%2 else 0),v*rng.uniform(.93,1.05),**kw)
def limit(x,ceil=.89,la=.004,rel=.09):
    h=32; e=np.abs(x).max(1); n=-(-len(e)//h); e=np.pad(e,(0,n*h-len(e))).reshape(n,h).max(1); g=np.minimum(1,ceil/(e+1e-9))
    L=int(la*SR/h)+1; from numpy.lib.stride_tricks import sliding_window_view as sw
    gm=sw(np.pad(g,(L,L),constant_values=1),2*L+1).min(1); o=np.empty(n); s=1.; r=np.exp(-h/SR/rel)
    for i in range(n): s=gm[i] if gm[i]<s else r*s+(1-r)*gm[i]; o[i]=s
    ker=np.hanning(L+2)[1:-1]; o=np.convolve(np.pad(o,(L//2,L-1-L//2),mode='edge'),ker/ker.sum(),'valid')
    G=np.interp(np.arange(len(x)),np.arange(n)*h+h/2,o); return np.clip(x*G[:,None],-ceil,ceil).astype(np.float32)
def master(x,lufs=-14.5,ceil=.89,hs=1.5,lowg=0):
    import pyloudnorm as pl
    x=bq(bq(bq(x,'hp',28),'hs',5500,.7,hs),'ls',95,.7,lowg); lo=sosfilt(butter(2,120,fs=SR,output='sos'),x,axis=0); hi=x-lo; x=np.repeat(lo.mean(1,keepdims=True),2,1)+hi
    x=comp(x,-14,1.6,.03,.2); m=pl.Meter(SR)
    for _ in range(3): x=x*10**((lufs-m.integrated_loudness(x))/20); y=limit(x,ceil)
    for _ in range(2):
        x=x*10**((lufs-m.integrated_loudness(y))/20); y=limit(x,ceil)
    return y
def rep(x,name):
    import pyloudnorm as pl
    m=x.mean(1); P=np.abs(np.fft.rfft(m))**2; f=np.fft.rfftfreq(len(m),1/SR); T=P.sum()
    b=[(20,60),(60,120),(120,300),(300,1000),(1000,4000),(4000,16000)]
    print(name,'%.1fs LUFS %.1f crest %.1f peak %.2f |'%(len(x)/SR,pl.Meter(SR).integrated_loudness(x),20*np.log10(np.abs(x).max()/np.sqrt((x**2).mean())),np.abs(x).max()),' '.join('%d-%d:%.1f%%'%(a,c,100*P[(f>=a)&(f<c)].sum()/T) for a,c in b))

# 曲の和音を控えておき、ゲーム側で「押した音」の音程に使う
CHS=[]
def reg(b,ns): CHS.append([round(float(b),3),sorted({int(m) for m in ns})])
