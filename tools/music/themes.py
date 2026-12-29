from inst import *
# ---------- 改札: 丸サ進行のシティポップ・ファンク (Eb) ----------
KA=[[56,60,63,67,70],[55,59,63,65,70],[60,63,67,70,74],[58,61,65,68,72]]          # Abmaj9 G7#5 Cm9 Bbm9(→Eb13)
KB=[[53,56,60,63,67],[58,62,65,68,79-12],[55,58,62,65,70],[60,64,70,73,76],[53,56,60,63,67],[50,56,60,65,71],[60,63,67,70,74],[58,61,65,68,72]]
MA=[(.5,72,.5),(1,75,.5),(1.5,79,1.3),(3,77,.5),(3.5,75,.95), (4.5,74,1.3),(6,71,.5),(6.5,74,.5),(7,77,.8), (8,75,1.4),(9.5,74,.5),(10,72,.5),(10.5,67,1.6), (12.5,68,.5),(13,70,.5),(13.5,73,.5),(14,72,.5),(14.5,70,.5),(15,67,.5),(15.5,70,.45),
 (16,72,.4),(16.5,72,.5),(17,75,.5),(17.5,82,1.3),(19,80,.5),(19.5,79,.9), (20.5,77,1.3),(22,74,.5),(22.5,75,.5),(23,77,.5),(23.5,80,.5), (24,79,2.2),(26.5,75,.5),(27,77,.5),(27.5,79,.5), (28,82,.75),(29.5,80,.5),(30,79,.5),(30.5,77,.5),(31,75,.9)]
MB=[(0,80,1.5),(1.5,79,.5),(2,75,1),(3,72,.9),(4,74,1.5),(5.5,75,.5),(6,77,1),(7,79,.9),(8,82,1.5),(9.5,80,.5),(10,77,1),(11,74,.9),(12,76,1.5),(13.5,77,.5),(14,79,1),(15,73,.9),
 (16,84,2),(18,80,1),(19,79,.9),(20,77,1.5),(21.5,80,.5),(22,77,1),(23,74,.9),(24,75,3.4),(28,77,1),(29,73,1),(30,72,1.8)]
def bassfunk(s,b,root,nx,vel=.8,busy=1,tr=0):
    r=root+tr; B=I('bass'); S=I('bassst')
    P=[(0,0,.62,1.),(.75,0,.18,.55),(1.5,12,.2,.8),(2,0,.4,.85),(2.5,10,.2,.75),(2.75,12,.2,.7),(3.5,7,.22,.75),(3.75,None,.2,.8)]
    if busy==2: P=[(0,0,.4,1.),(.5,12,.18,.8),(.75,12,.12,.5),(1.25,0,.2,.6),(1.5,10,.2,.8),(1.75,12,.2,.7),(2,0,.4,.95),(2.5,12,.18,.8),(2.75,0,.15,.5),(3,7,.2,.75),(3.25,10,.2,.7),(3.5,12,.2,.8),(3.75,None,.2,.8)]
    for t,i,d,v in P:
        m=(nx+tr-1 if i is None else r+i); 
        while m>57: m-=12
        s.note('bass',B if d>.15 else S,b+t,m,d,vel*v,hum=2)
def funk_drums(s,b,bars,lvl=1,fill=True,four=False):
    for i in range(bars):
        o=b+i*4; last=fill and i==bars-1
        s.pat('kick',O('k1'),o,'X.....x...X..g..' if not four else 'X...X...X...X.x.',vel=.85,hum=1)
        s.pat('snare',O('s1'),o,'....X..g.g..X..g' if not last else '....X..g.gx.XxXX',vel=.8,hum=1.5)
        s.pat('hat',O('hc1'),o,'XoxoXoxoXoxoXo.o' if i%2 else 'XoxoXoxoXoxoXoxo',vel=.55*lvl,hum=2)
        if i%2: s.hit('hat',O('ho1'),o+3.5,.6,g=.35*lvl,dur=.42)
        if lvl>=1: s.pat('perc',O('shk'),o,'x.o.x.o.x.o.x.o.',vel=.4,pn=.5); s.pat('perc',O('shu'),o,'.o.o.o.o.o.o.o.o',vel=.3,pn=.5)
        s.pat('perc',O('conh'),o,'......x....x....',vel=.5,pn=-.45); s.pat('perc',O('conl'),o,'..x.......x...xx' ,vel=.5,pn=-.35)
def kai(s,b0,bars,part='A',mel=True,brass=True,strs=False,tr=0,lvl=1,busy=1,four=False,drums=True,off=0):
    if drums: funk_drums(s,b0,bars,lvl,four=four)
    roots=[32,31,36,34] if part=='A' else [29,34,31,36,29,31,36,34]; CH=KA if part=='A' else KB
    for i in range(bars):
        j=(i+off)%len(CH); b=b0+i*4; c=CH[j]; nx=roots[(j+1)%len(roots)]; reg(b,[m+tr for m in c])
        bassfunk(s,b,roots[j],nx,busy=busy,tr=tr)
        # rhodes: ジャストより少し後ろで
        for t,d,v in ((0,1.2,.62),(1.5,.35,.5),(2.75,.9,.58)):
            for k,m in enumerate(c[1:] if part=='A' else c): s.note('keys',I('rhodes'),b+t,m+tr,d,v,ms=4+k*2)
        if part=='A' and j==3:
            for m in (55,61,65,72): s.note('keys',I('rhodes'),b+2,m+tr,1.6,.55)
        top=[m+12 if m<62 else m for m in c[-3:]]
        for q,ch in enumerate('x.Xx.xX..xX.xX.x'):
            if ch!='.':
                for k,m in enumerate(top): s.note('gtr',I('gst'),b+q*.25,m+tr,.13 if ch=='x' else .24,(.38 if ch=='x' else .7)*rng.uniform(.9,1.1),ms=k*3*(1 if q%2 else -1)+3)
        if strs:
            for m in c[-3:]: s.note('str',I('vln'),b,m+12+tr,3.9,.5,atk=.09,hum=6)
            s.note('str',I('vlc'),b,c[0]+tr,3.9,.5,atk=.09)
    M=MA if part=='A' else MB
    if mel:
        N=[(q[0]-off*4,)+q[1:] for q in M if off*4<=q[0]<(off+bars)*4]
        s.mel('lead',I('fl'),b0,N,.72,tr,atk=.012); s.mel('lead2',I('vib'),b0,N,.6,tr)
        if mel==2: s.mel('lead',I('tp'),b0,N,.7,tr-12,atk=.01,g=.42)
    if brass:
        for i in range(0,bars,4):
            b=b0+i*4
            for t,ms,d in ((13.5,(70,73,77),.2),(14.5,(68,72,77),.2),(15.5,(67,73,79),.35)) if part=='A' else ((6.5,(70,74,80),.2),(7.5,(70,74,80),.3),(14.5,(70,76,79),.2),(15.5,(70,73,76),.3)):
                if i*4+t<bars*4:
                    for m in ms: s.note('brass',I('tpst'),b+t,m+tr,d,.85)
                    s.note('brass',I('tbst'),b+t,ms[0]-12+tr,d,.8); s.note('brass',I('tbst'),b+t,ms[1]-12+tr,d,.7)
def mixfunk(s):
    t=s.t; g={}
    t['kick']=comp(bq(bq(t['kick'],'pk',62,1.2,4),'pk',3200,1,4),-14,4,.01,.08)
    t['snare']=comp(bq(bq(t['snare'],'pk',190,1,2.5),'hs',6000,.7,3),-16,3.5,.006,.1)
    t['bass']=comp(sat(bq(bq(bq(t['bass'],'hp',36),'pk',95,.9,3),'pk',900,1,3)*1.2,1.4),-20,4,.01,.12)
    t['gtr']=bq(bq(t['gtr'],'hp',260),'hs',4500,.7,3)
    if 'keys' in t:
        n=np.arange(s.n)/SR; tm=np.sin(2*np.pi*n*s.bpm/60/2)*.22; t['keys']=bq(t['keys'],'hp',150)*np.stack([1+tm,1-tm],1).astype(np.float32)
    for k in ('str','lead'): 
        if k in t: t[k]=bq(t[k],'hp',220)
    return t
def submix(s,lv,send,t60=1.5,bright=6500,drv=1.0,duck=None,pans={}):
    out=np.zeros((s.n,2),np.float32); r=np.zeros_like(out); LE=np.zeros(s.n)
    for k,x in s.t.items():
        q=np.abs(x[::7]).max(1); q=q[q>1e-3*q.max()]; a=x*lv.get(k,1)/(np.percentile(q,99) if len(q) else 1)*.25
        if k in pans: a=pan(a,pans[k])
        if duck and k in duck[1]: a=comp(a,-30,duck[2],.004,.14,key=s.t[duck[0]]/(np.abs(s.t[duck[0]]).max()+1e-9))
        out+=a; r+=a*send.get(k,.12)
        if k in('lead','lead2','solo'): LE+=a.mean(1)
    if LE.any():
        f=butter(3,[500,4000],'band',fs=SR,output='sos'); l=sosfilt(f,LE); o=sosfilt(f,out.mean(1)-LE); k_=np.concatenate([[0],np.cumsum(np.abs(l).astype(np.float64))]); w=np.pad((k_[4000:]-k_[:-4000])/4000>.004,(0,3999))
        print('   lead/rest 500-4k: %.1f dB'%(10*np.log10((l[w]**2).mean()/(o[w]**2).mean())))
    return out+rev(r,t60,bright=bright)*1.0
def auto(x,s,pts):
    t=[];g=[]
    for b,d in pts: t+=[s.T(b)*SR-1,s.T(b)*SR]; g+=[g[-1] if g else d,d]
    return (x*(10**(np.interp(np.arange(len(x)),t,g)/20))[:,None]).astype(np.float32)
def widen(s,ks,ms=13):
    for k in ks:
        if k in s.t:
            x=s.t[k]; d=int(ms/1000*SR); y=x.copy(); y[d:,1]=x[:-d,1]; s.t[k]=y
# ---------- 餅つき: 都節×ブレイクビーツ (D) ----------
SH=[[(0,62),(.25,62),(.75,63),(1,62),(1.5,57),(1.75,60),(2,62),(2.5,67),(2.75,69),(3,70),(3.25,69),(3.5,67),(3.75,63)],
    [(0,62),(.25,62),(.75,63),(1,62),(1.5,57),(2,55),(2.25,57),(2.5,58),(2.75,57),(3,55),(3.25,57),(3.5,51+12-0),(3.75,62)]]
MM=[(0,74,1),(1,77,.5),(1.5,79,1.4),(3,81,.9),(4,79,1.5),(5.5,76,.5),(6,72,1),(7,74,.9),(8,77,1),(9,81,.5),(9.5,84,1.4),(11,81,.9),(12,82,1),(13,81,.5),(13.5,77,.5),(14,74,1.8),
 (16,74,.5),(16.5,77,.5),(17,79,1),(18,82,1),(19,86,.9),(20,86,1.5),(21.5,82,.5),(22,81,1),(23,79,.9),(24,81,1),(25,77,1),(26,76,1),(27,74,.9),(28,73,1),(29,76,1),(30,79,1),(31,82,.9)]
MC=[[55,58,62,65,69],[48,58,64,67,74],[53,57,60,64,67],[58,62,65,69,72],[55,58,62,65,70],[57,62,64,67,74],[50,57,62,65,69],[57,61,67,70,73]]
MR=[31,36,29,34,31,33,38,33]
def brk(s,b,bars,v=1,fill=True,tk=True):
    for i in range(bars):
        o=b+i*4; q=i%4
        K=['X.x.......xX....','X.x.......X..x..','X.x.......xX....','X..x..X...X.....'][q]; S=['....X..g.g..X..g','....X..g.g....X.','....X..g.g..X..g','....X..gXg.xX.xX'][q]
        if fill and i==bars-1: S='....X..gX.xXXXXX'
        s.pat('kick',O('k2'),o,K,vel=.9*v,hum=1); s.pat('snare',O('s2'),o,S,vel=.88*v,hum=1)
        s.pat('hat',O('hl2' if v>=1 else 'hc2'),o,'X.x.X.x.X.x.X.x.',vel=.62*v,hum=2); s.pat('hat',O('hc2'),o,'.o.o.o.o.o.o.o.o',vel=.4*v,hum=2)
        if tk:
            s.pat('taiko',O('taiko'),o,'X.....x.X..x....' if q%2==0 else 'X..x..x.X.x.x.X.',vel=.8*v); s.pat('kane',O('agh'),o,'x..xo.x.x..xo.xo',vel=.34*v,pn=.4)
def mochi(s,b0,bars,part='A',mel=True,tr=0,v=1,drums=True,sham=True,fill=True):
    if drums: brk(s,b0,bars,v,fill)
    for i in range(bars):
        b=b0+i*4; j=i%8
        reg(b,[m+tr for m in (((62,65,69),(62,67,69),(62,65,70),(63,67,70))[j%4] if part=='A' else MC[j])])
        if part=='A':
            rt=[38,38,34,39][j%4]
            for t,d,a in ((0,.4,1),(.75,.2,.7),(1.5,.4,.85),(2.5,.2,.75),(2.75,.45,.9),(3.5,.4,.8)): s.note('bass',I('bass'),b+t,(rt if a>.8 or t==0 else rt)+(12 if t in(1.5,) else 0)-(0 if rt<40 else 12)+tr,d,.88*a,hum=1.5)
            if sham:
                for t,m in SH[j%2]:
                    m2=m
                    if j%4==2 and m==57: m2=58
                    if j%4==3 and m in(57,60): m2=58
                    for ins,o,g,pn in(('sham',0,1,-.25),('koto',12,.5,.4)): s.note(ins,I(ins),b+t,m2+o+tr,.3,.85 if t%1==0 else .7,p=pn,hum=3)
            for m in {0:(62,69),1:(62,69),2:(62,65,69),3:(63,67,70)}[j%4]: s.note('str',I('vlnsp'),b,m+tr,.3,.75); s.note('str',I('vlnsp'),b+1.5,m+tr,.3,.65); s.note('str',I('vlnsp'),b+2.75,m+tr,.3,.7)
        else:
            c=MC[j]; r=MR[j]
            for t,o,d,a in ((0,0,.45,1),(.5,12,.2,.75),(.75,0,.2,.6),(1.25,0,.2,.6),(1.5,12,.4,.85),(2,0,.4,.9),(2.5,12,.2,.7),(2.75,7,.2,.7),(3,0,.4,.85),(3.5,12,.35,.8)): s.note('bass',I('bass'),b+t,r+(o if r+o<56 else 0)+tr,d,.88*a,hum=1.5)
            for m in c[1:]: s.note('str',I('vln'),b,(m if m>59 else m+12)+tr,3.9,.6,atk=.06)
            s.note('str',I('vlc'),b,c[0]+tr,3.9,.6,atk=.05)
            ar=[c[k] for k in(0,2,3,4,3,2,4,3)]
            for q in range(16): s.note('koto',I('koto'),b+q*.25,ar[q%8]+(12 if q>=8 else 0)+tr,.6,.6+.2*(q%4==0),p=.35 if q%2 else -.1)
            for m in c[2:]: 
                s.note('pno',I('piano'),b,m+tr,1.4,.6); s.note('pno',I('piano'),b+1.5,m+tr,1.,.55); s.note('pno',I('piano'),b+2.75,m+tr,1.,.6)
    if mel and part=='B':
        N=[q for q in MM if q[0]<bars*4]; s.mel('lead',I('fl'),b0,N,.8,tr,atk=.006); s.mel('lead2',I('koto'),b0,N,.85,tr); s.mel('lead2',I('sham'),b0,N,.6,tr)
def mixmochi(s):
    t=s.t
    t['kick']=comp(bq(bq(t['kick'],'pk',58,1.1,5),'pk',3500,1,4),-14,4,.012,.08); t['snare']=comp(sat(bq(bq(t['snare'],'pk',200,1,3),'hs',5000,.7,3),1.3),-16,4,.008,.09)
    t['bass']=comp(sat(bq(bq(t['bass'],'hp',34),'pk',80,.9,3)*1.4,2.),-20,4,.01,.1)
    for k in('hat','kane','sham','koto','str','lead'):
        if k in t: t[k]=bq(t[k],'hp',200)
    if 'taiko' in t: t['taiko']=bq(t['taiko'],'pk',85,1,3)
    if 'pno' in t: t['pno']=bq(t['pno'],'hp',180)
    return t
# ---------- くじら: 3/4 (D) ----------
WA=[[50,57,61,64,66],[47,54,61,62,66],[43,50,59,62,66],[45,52,59,62,66],[42,52,57,61,64],[47,54,57,61,66],[40,50,55,59,66],[45,52,55,62,64]]
WB=[[43,50,59,62,66],[43,50,58,62,64],[42,52,57,61,64],[47,51,57,60,66],[40,50,55,59,66],[45,55,58,61,64],[50,57,61,64,66],[50,54,60,64,69]]
FB=[(0,78,2),(2,81,.9),(3,79,1.5),(4.5,77,.5),(5,74,.9),(6,76,2),(8,81,.9),(9,78,1.5),(10.5,75,.5),(11,72,.9),(12,74,2),(14,78,.9),(15,76,1),(16,73,1),(17,70,.9),(18,69,3.5),(22.5,74,.5),(23,76,.9)]
def whale(s,b0,bars,part='A',lvl=1,bpb=3,mel=False,tr=0,harp=True):
    W=WA if part=='A' else WB
    for i in range(bars):
        b=b0+i*bpb; c=[m+tr for m in W[i%8]]; n=int(bpb*2)
        up=c[1:]+[c[2]+12,c[3]+12]; idx=[0,2,3,4,5,3] if n==6 else [0,2,3,5,4,3,5,2]
        if i%2: idx=[1,3,4,5,4,2] if n==6 else [1,3,5,4,3,2,4,3]
        s.note('pno',I('piano'),b,c[0]-(12 if c[0]>47 else 0),bpb*1.05,.5,rel=.5); s.note('pno',I('piano'),b,c[0],bpb*1.05,.42,rel=.5)
        for q,k in enumerate(idx[:n]): s.note('pno',I('piano'),b+q*.5,up[min(k,len(up)-1)]+(12 if lvl>1 and q%2 else 0),1.6,(.5 if q==0 else .4)*rng.uniform(.88,1.08),hum=6,rel=.5)
        s.note('cb',I('cbp'),b,c[0]-(12 if c[0]>=47 else 0) if c[0]-12>=28 else c[0],1.8,.75)
        if lvl>=1: s.note('cb',I('cbp'),b+bpb-1,(c[1] if c[1]<55 else c[1]-12),.9,.5)
        if lvl>=1:
            for m in c[2:]: s.note('str',I('vln'),b,m+12,bpb*1.02,.42,atk=.35,hum=8,rel=.6)
            s.note('str',I('vla'),b,c[1]+(12 if c[1]<52 else 0),bpb*1.02,.45,atk=.3,rel=.6); s.note('str',I('vlc'),b,c[0],bpb*1.02,.5,atk=.25,rel=.6)
        if lvl>=2:
            s.note('hn',I('hn'),b,c[1]+(12 if c[1]<50 else 0),bpb*1.,.5,atk=.12,rel=.5); s.note('hn',I('hn'),b,c[2],bpb*1.,.45,atk=.12,rel=.5)
        if harp and i%2==0:
            seq=[c[1],c[2],c[3],c[4],c[2]+12,c[3]+12,c[4]+12]
            for q,m in enumerate(seq): s.note('harp',I('harp'),b+q*(.25 if lvl<2 else .1667),m,2.5,.42+.04*q,p=-.5+.15*q)
        if i%4==3: 
            for q,m in enumerate((c[4]+12,c[3]+24,c[4]+24)): s.note('cel',I('cel'),b+1+q*.5,m,1.5,.5,p=.4)
        if lvl>=1:
            s.hit('perc',O('rd1'),b,.35,g=.16,dur=1.6); s.pat('perc',O('shk'),b,('x.o.o.' if n==6 else 'x.o.o.o.'),step=.5/1 if False else .5,vel=.3,pn=.4) if n==8 else s.pat('perc',O('shk'),b,'xooxoo',step=.5,vel=.26,pn=.4)
        if lvl>=2:
            s.hit('drm',O('k2'),b,.6,g=.5); s.hit('drm',O('k2'),b+bpb-.5,.4,g=.25); s.hit('drm',O('ss2'),b+(1 if bpb==3 else 2),.5,g=.22); s.hit('drm',O('t2'),b+bpb-1,.5,g=.2)
    if mel:
        N=[q for q in FB if q[0]<bars*3] if bpb==3 else [(q[0]//3*4+q[0]%3*4/3,q[1],q[2]*4/3) for q in FB if q[0]//3<bars]
        s.mel('lead',I('fl'),b0,N,.66,tr,atk=.03); s.mel('lead',I('vln'),b0,N,.6,tr,atk=.08,rel=.4); 
def mixwhale(s):
    t=s.t; t['str']=bq(bq(t['str'],'hp',130),'hs',7000,.7,-2); t['pno']=bq(bq(t['pno'],'pk',300,1,-2),'hs',5000,.7,2); t.update({'harp':bq(t['harp'],'hp',140)} if 'harp' in t else {}); t['cb']=comp(bq(t['cb'],'pk',80,1,3),-18,3)
    return t
# ---------- 百物語: Fフリジアンのハーフタイム ----------
HC=[[29,56,60,63,67],[30,58,60,65,70],[25,58,61,65,67],[24,58,64,66,70]]
def subn(s,b,m,d,g=1,pre=.5,tr=0):
    """裏拍から唸って拍に入る、歪ませないサブ"""
    f=440*2**((m+tr-69)/12); n=int((pre+d)*s.sp*SR); t=np.arange(n)/SR; p=int(pre*s.sp*SR)
    a=np.ones(n); 
    if p: a[:p]=np.linspace(0,1,p)**2.2
    r=int(.12*SR); a[-r:]*=np.linspace(1,0,r)**1.5; a[p:]*=np.exp(-np.arange(n-p)/SR*.55)
    x=np.zeros(n); ph=2*np.pi*f*t
    for k,w in((1,1.),(2,.62),(3,.34),(4,.17),(5,.09),(6,.05)): x+=w*np.sin(k*ph+.3*k)*a**(1+.55*(k-1))
    x=np.stack([x,x],1).astype(np.float32)*.5; s.put('sub',x,b-pre,g)
def hyaku(s,b0,bars,lvl=1,tr=0,cpb=2,viol=False,off=0,drums=True):
    """cpb = 和音1つあたりの小節数"""
    for i in range(bars):
        b=b0+i*4; c=HC[((i+off)//cpb)%4]; reg(b,[m+tr for m in c]); j=(i+off)%cpb; last=i==bars-1
        rt=c[0]
        if lvl>0:
            subn(s,b,rt+12,1.7,1.,.5 if i or b0>0 else 0,tr); subn(s,b+2.5,rt+12+(1 if j==cpb-1 and rt!=24 else 0),1.2,.85,.5,tr)
        if drums and lvl>0:
            s.pat('kick',O('k2'),b,('X.....g.....X.x.','X..x......x..X..','X.....X...x.....','X.x.......X..x..')[i%4],vel=.9,hum=2)
            s.hit('snare',O('rs2'),b+2,.85,p=-3,ms=4); s.hit('snare',O('s2'),b+2,.8,p=-4,ms=4)
            s.pat('snare',O('s2'),b,('.....g.......g..','...g......g....g','.....g....g.....','...g.......g.g.g')[i%4],vel=.6,p=-2,hum=4)
            s.pat('hat',O('hc2'),b,'x.o.x.o.x.o.x.oo' if i%2 else 'x.o.x.oox.o.x.o.',vel=.42,sw=.12,hum=3)
            if lvl>1: s.pat('hat',O('shk'),b,'.o.o.o.o.o.o.o.o',vel=.3,sw=.12,pn=.5)
        else: s.pat('hat',O('clv'),b,'x...o...x...o...',vel=.3,p=-5)
        # 低いピアノと、チェロの刻み
        if j==0:
            for m in (c[0]+12,c[0]+24): s.note('pno',I('piano'),b,m+tr,5,.62,rel=.8)
            for k,m in enumerate(c[1:]): s.note('pno',I('piano'),b+.0,m+tr,4,.42,ms=k*17,rel=.8)
        else:
            for t,m in((1.5,c[2]),(2.5,c[3]),(3.25,c[1])): s.note('pno',I('piano'),b+t,m+12+tr,1.5,.36,rel=.8,p=-.3)
        if lvl>1:
            for q,cx in enumerate('X..x..x.X..x..xx'):
                if cx!='.': s.note('vlc',I('vlcsp'),b+q*.25,c[0]+(24 if q%8<6 else 25 if c[0]!=24 else 30)+tr,.22,.8 if cx=='X' else .55)
            for m in c[2:]: s.note('trem',I('vlntr'),b,m+12+tr,3.95,.35+.03*(i%4),atk=.25)
        if j==0 and lvl>0: s.hit('bell',O('tub'),b,.6,g=.5,p=[5,6,1,0][((i+off)//cpb)%4]-12+tr)
        if c[0]==24 and j==cpb-1 and lvl>0:
            for m in (58,64,66,70): 
                s.note('stab',I('vlnsp'),b+3,m+tr,.4,.9); s.note('stab',I('tbst'),b+3,m-12+tr,.4,.8)
    if viol:
        N=[(0,79,1.4),(1.5,80,.5),(2,79,1),(3,75,1),(4,72,3.6),(8,77,1.4),(9.5,78,.5),(10,77,1),(11,72,1),(12,70,3.6),(16,73,1.4),(17.5,75,.5),(18,77,1),(19,82,1),(20,79,3.6),(24,78,1.4),(25.5,76,.5),(26,78,1),(27,82,1),(28,84,3.4)]
        s.mel('solo',I('solo'),b0,[q for q in N if q[0]<bars*4],.7,tr,atk=.03,leg=1.04)
def mixhyaku(s):
    t=s.t
    if 'kick' in t: t['kick']=comp(bq(bq(t['kick'],'pk',60,1.1,4),'lp',9000),-14,3.5,.015,.1)
    if 'snare' in t: t['snare']=comp(bq(bq(t['snare'],'pk',170,1,3),'hs',6000,.7,-1),-16,3,.01,.12)
    if 'sub' in t and 'kick' in t: t['sub']=comp(t['sub'],-26,2.2,.004,.16,key=t['kick']/(np.abs(t['kick']).max()))
    for k in('solo','trem','vlc','stab'):
        if k in t: t[k]=bq(t[k],'hp',110)
    if 'pno' in t: t['pno']=bq(bq(t['pno'],'hp',60),'hs',4000,.7,1.5)
    return t
def cres(s,b,g=.5):
    x=O('cresc').get(.8); e=np.abs(x).max(1); pk=int(np.argmax(np.convolve(e[::100],np.ones(20),'same')))*100
    s.put('fx',x[:pk+int(.05*SR)]*np.concatenate([np.ones(pk),np.linspace(1,0,int(.05*SR))])[:min(len(x),pk+int(.05*SR)),None],b-pk/SR/s.sp,g)
def crash(s,b,g=.55,k='cr2'): s.hit('fx',O(k),b,.8,g=g)
