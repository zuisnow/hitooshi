from themes2 import *
import inst; from themes2 import _m8
def ex3(n,q,rl=.1): 
    if n not in inst._m: inst._m[n]=Inst(n,G(f'mjs/FluidR3_GM/{q}-mp3/*.mp3'),r'^'+NOTE+r'\.',None,0,rel=rl,tune=False)
for a in(('acc','accordion'),('tacc','tango_accordion'),('org','drawbar_organ',.05),('cla','clarinet',.08),('tuba','tuba',.07)): ex3(*a)
# ---------- 銭湯の桶: レゲエ (Am) ----------
EA=[(45,(57,60,64)),(38,(57,62,65)),(43,(55,59,62)),(36,(55,60,64)),(41,(57,60,65)),(38,(57,62,65)),(40,(56,59,62)),(45,(57,60,64))]
EB=[(41,(57,60,65)),(43,(55,59,62)),(40,(55,59,64)),(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(36,(55,60,64)),(40,(56,59,62))]
EMA=_m8([[(.5,76,.5),(1,79,.5),(1.5,76,.9),(2.5,74,.5),(3,72,.9)],[(.5,74,.5),(1,77,1.4),(2.5,76,.5),(3,74,.9)],[(.5,71,.5),(1,74,.5),(1.5,79,1.4),(3,77,.5),(3.5,74,.5)],[(0,76,2.5)],[(.5,72,.5),(1,77,.5),(1.5,81,1.4),(3,79,.9)],[(.5,77,.5),(1,74,1.4),(2.5,72,.5),(3,74,.9)],[(.5,71,.5),(1,76,.5),(1.5,80,1.4),(3,83,.5),(3.5,80,.5)],[(0,81,2.5)]])
EMB=_m8([[(0,81,1.5),(1.5,79,.5),(2,77,1),(3,72,1)],[(0,79,1.5),(1.5,77,.5),(2,74,2)],[(0,76,1.5),(1.5,79,.5),(2,83,1),(3,79,1)],[(0,76,3)],[(0,77,1),(1,81,1),(2,84,2)],[(0,83,1.5),(1.5,79,.5),(2,74,2)],[(0,79,1),(1,76,1),(2,72,2)],[(0,71,1),(1,74,1),(2,80,2)]])
def sento(s,b0,bars,part='A',mel=1,lvl=2,tr=0,off=0,fast=False):
    CH=EA if part=='A' else EB
    for i in range(bars):
        b=b0+i*4; rt,v=CH[(i+off)%8]; reg(b,[m+tr for m in v]); v3=v[1]-12; v5=v[2]-12
        for t,m,d,a in ((0,rt,.8,1),(1.5,v3,.4,.75),(2,v5 if v5<56 else v5-12,.8,.9),(3,rt,.4,.8),(3.5,CH[(i+off+1)%8][0]+(2 if i%2 else -2),.4,.7)):
            while m>46: m-=12
            s.note('bass',I('bass'),b+t,m+tr,d,.92*a)
        for q in range(4):
            for j,m in enumerate(v): s.note('gtr',I('gst'),b+q+.5,m+12+tr if m<60 else m+tr,.16,.85,ms=j*2); 
            for m in v: s.note('org',I('org'),b+q+.5,m+tr,.2,.6); 
            if lvl>1: [s.note('org',I('org'),b+q+t,m+tr,.12,.4) for t in(.25,.75) for m in v[1:]]
        if lvl>0:
            s.hit('kick',O('k1'),b+2,.95); s.hit('snare',O('ss1'),b+2,.9); s.pat('hat',O('hc1'),b,'x.o.x.o.x.o.x.oo' if i%2 else 'x.o.x.o.x.o.x.o.',vel=.55)
            if lvl>1: s.hit('kick',O('k1'),b,.5); s.pat('perc',O('shk'),b,'o.x.o.x.o.x.o.x.',vel=.35,pn=.4); s.pat('perc',O('conh'),b,'......x....x.x..',vel=.45,pn=-.4)
            if i%4==3: s.pat('snare',O('s1'),b,'..........x.xx.X',vel=.75)
    if mel:
        N=[(q[0]-off*4,)+q[1:] for q in(EMA if part=='A' else EMB) if off*4<=q[0]<(off+bars)*4]; s.mel('lead',I('tps'),b0,N,.72,tr,atk=.008); s.mel('lead2',I('cla'),b0,N,.6,tr-12)
        if mel==2: s.mel('lead',I('tb'),b0,N,.6,tr-12,atk=.01,g=.35)
def mixsento(s):
    t=s.t; t['bass']=comp(bq(bq(bq(t['bass'],'pk',75,.9,4),'lp',2600),'hp',32),-20,4,.012,.14); t['gtr']=bq(t['gtr'],'hp',300); t['org']=bq(bq(t['org'],'hp',220),'lp',5000)
    d=int(.75*s.sp*SR)
    for k,g in(('lead',.34),('snare',.22)):
        if k in t:
            x=t[k]; y=x.copy()
            for i in range(1,4): e=np.zeros_like(x); e[d*i:]=bq(x[:-d*i],'lp',2600)*g**i; e[:,i%2]*=.35; y+=e
            t[k]=y
LE=dict(bass=1.45,gtr=.5,org=.42,kick=.95,snare=.6,hat=.3,perc=.28,lead=.56,lead2=.34,fx=.4); SE=dict(bass=0,gtr=.12,org=.12,kick=.03,snare=.16,hat=.06,perc=.12,lead=.24,lead2=.22,fx=.3)
# ---------- ところてん: タンゴ (Dm) ----------
OA=[[(38,(57,62,65))],[(43,(58,62,67))],[(45,(57,61,64,67))],[(38,(57,62,65))],[(34,(58,62,65))],[(43,(58,62,64))],[(40,(58,62,67)),(45,(57,61,67))],[(38,(57,62,65))]]
OB=[[(43,(58,62,67))],[(38,(57,62,65))],[(45,(57,61,64,67))],[(38,(57,62,65))],[(43,(58,62,67))],[(36,(58,60,64))],[(41,(57,60,65))],[(45,(57,61,64,67))]]
R3=2/3
OMA=_m8([[(0,69,.5),(.5,74,.5),(1,77,1),(2,76,.5),(2.5,74,.5),(3,73,1)],[(0,74,1.5),(1.5,70,.5),(2,67,1.8)],[(0,69,.5),(.5,73,.5),(1,76,1),(2,79,R3),(2+R3,77,R3),(2+2*R3,76,R3)],[(0,77,1.5),(1.5,76,.5),(2,74,1.8)],[(0,82,1.5),(1.5,81,.5),(2,79,1),(3,77,1)],[(0,76,1.5),(1.5,74,.5),(2,70,1.8)],[(0,79,R3),(R3,77,R3),(2*R3,76,R3),(2,73,1),(3,76,1)],[(0,74,3)]])
OMB=_m8([[(0,79,1),(1,82,1),(2,86,1.9)],[(0,81,1.5),(1.5,77,.5),(2,74,1.9)],[(0,76,1),(1,79,1),(2,85,1),(3,82,1)],[(0,81,3)],[(0,82,1.5),(1.5,81,.5),(2,79,1),(3,74,1)],[(0,76,1.5),(1.5,79,.5),(2,82,1.9)],[(0,81,1),(1,77,1),(2,72,1.9)],[(0,73,1),(1,76,1),(2,79,1),(3,81,1)]])
def tokoro(s,b0,bars,part='A',mel=1,lvl=2,tr=0,off=0):
    CH=OA if part=='A' else OB
    for i in range(bars):
        b=b0+i*4; cs=CH[(i+off)%8]
        for k,(rt,v) in enumerate(cs):
            o=b+k*2; reg(o,[m+tr for m in v]); n=4//len(cs); hits=((0,1),(1.5,.7),(3,.85)) if n==4 else ((0,1),(1,.8))
            for t,a in hits: s.note('cb',I('cbp'),o+t,rt-(12 if rt>=41 else 0)+tr,.6,.9*a); s.note('vc',I('vlcsp'),o+t,rt+(12 if rt<48 else 0)+tr,.3,.9*a); s.note('pno',I('piano'),o+t,rt+tr,.4,.72*a); s.note('pno',I('piano'),o+t,rt-12+tr if rt>=36 else rt+tr,.4,.6*a)
            for q in range(n):
                for m in v: s.note('str',I('vlnsp'),o+q,m+(12 if m<60 else 0)+tr,.22,.85 if q in(0,3) else .6); s.note('pno',I('piano'),o+q,m+tr,.22,.55 if q else .68)
        if lvl>1:
            s.pat('snare',O('s1'),b,'x..g..x.g...x.x.' if i%2 else 'x..g..x.g...x...',vel=.4); s.hit('kick',O('k1'),b,.6); s.hit('kick',O('k1'),b+3,.4)
            for m in cs[0][1]: s.note('sus',I('vln'),b,m+12+tr,4/len(cs)*.96,.45,atk=.06)
            if len(cs)>1:
                for m in cs[1][1]: s.note('sus',I('vln'),b+2,m+12+tr,1.9,.45,atk=.06)
        if i%4==3: 
            g=cs[-1][1][-1]+12+tr
            for q in range(6): s.note('str',I('vlnsp'),b+3+q/6,g-5+q,.14,.5+.06*q)
    if mel:
        N=[(q[0]-off*4,)+q[1:] for q in(OMA if part=='A' else OMB) if off*4<=q[0]<(off+bars)*4]; s.mel('lead',I('tacc'),b0,N,.8,tr,atk=.01)
        if mel==2 or part=='B': s.mel('lead',I('solo'),b0,N,.7,tr,atk=.02,g=.4)
        s.mel('lead2',I('tacc'),b0,N,.55,tr-12)
def mixtokoro(s):
    t=s.t; t['cb']=comp(bq(t['cb'],'pk',90,1,4),-20,3.5); t['pno']=bq(bq(t['pno'],'hp',70),'hs',5000,.7,2); t['str']=bq(t['str'],'hs',5000,.7,2)
LO=dict(cb=.95,vc=.65,pno=.8,str=.65,snare=.4,kick=.6,sus=.36,lead=.46,lead2=.24,fx=.4); SO=dict(cb=.05,vc=.16,pno=.14,str=.2,snare=.16,kick=.04,sus=.35,lead=.22,lead2=.2,fx=.3)
# ---------- 雪だるま坂: ポルカ (G)。だんだん速くなる ----------
YA=[[(43,(59,62,67))],[(36,(60,64,67))],[(38,(57,60,66))],[(43,(59,62,67))],[(43,(59,62,67))],[(40,(59,64,67))],[(45,(57,61,67)),(38,(57,60,66))],[(43,(59,62,67))]]
YB=[[(36,(60,64,67))],[(43,(59,62,67))],[(38,(57,60,66))],[(43,(59,62,67))],[(36,(60,64,67))],[(43,(59,62,67))],[(45,(57,61,67))],[(38,(57,60,66))]]
YMA=_m8([[(0,74,.5),(.5,79,.5),(1,79,.5),(1.5,81,.5),(2,83,1),(3,79,1)],[(0,84,1),(1,83,.5),(1.5,81,.5),(2,79,1.8)],[(0,78,.5),(.5,79,.5),(1,81,1),(2,84,1),(3,81,1)],[(0,83,1),(1,79,1),(2,74,1.8)],[(0,74,.5),(.5,79,.5),(1,79,.5),(1.5,81,.5),(2,83,1),(3,86,1)],[(0,88,1),(1,86,.5),(1.5,83,.5),(2,79,1.8)],[(0,81,.5),(.5,83,.5),(1,85,1),(2,84,.5),(2.5,81,.5),(3,78,1)],[(0,79,2.5)]])
YMB=_m8([[(0,84,1.5),(1.5,83,.5),(2,84,1),(3,88,1)],[(0,86,2),(2,83,1.8)],[(0,81,1.5),(1.5,80,.5),(2,81,1),(3,84,1)],[(0,83,3)],[(0,88,1.5),(1.5,86,.5),(2,84,1.8)],[(0,86,1),(1,83,1),(2,79,1.8)],[(0,85,1),(1,81,1),(2,79,1),(3,76,1)],[(0,78,1),(1,81,1),(2,84,1),(3,86,1)]])
def yuki(s,b0,bars,part='A',mel=1,lvl=2,tr=0,off=0):
    CH=YA if part=='A' else YB
    for i in range(bars):
        b=b0+i*4; cs=CH[(i+off)%8]
        for q in range(4):
            rt,v=cs[-1] if q>=2 else cs[0]
            if q%2==0: 
                if q==0 or len(cs)>1: reg(b+q,[m+tr for m in v])
                m=rt if q==0 or len(cs)>1 else (rt+7 if rt<41 else rt-5); s.note('tuba',I('tuba'),b+q,m+tr,.7,.95); s.note('tuba',I('cbp'),b+q,m-12+tr if m>=40 else m+tr,.7,.7)
            else:
                for m in v: s.note('acc',I('acc'),b+q,m+tr,.3,.8); s.note('pz',I('vlnpz'),b+q,m+12+tr,.3,.6)
        if lvl>0: s.pat('kick',O('k1'),b,'X.......X.......',vel=.75); s.pat('snare',O('s1'),b,'....X..g....X.gg' if i%4<3 else '....X.x.x.x.XxXX',vel=.6); s.pat('bell',O('slb'),b,'x.o.X.o.x.o.X.o.',vel=.4,pn=.3)
        if lvl>1: s.pat('hat',O('hc1'),b,'..x...x...x...x.',vel=.45); s.pat('bell',O('tri'),b,'....x.......x...',vel=.3,pn=-.4)
    if mel:
        N=[(q[0]-off*4,)+q[1:] for q in(YMA if part=='A' else YMB) if off*4<=q[0]<(off+bars)*4]; s.mel('lead',I('acc'),b0,N,.8,tr,atk=.006); s.mel('lead2',I('cla'),b0,N,.7,tr) 
        if mel==2: s.mel('lead2',I('glock'),b0,N,.55,tr+12); s.mel('lead',I('tps'),b0,N,.6,tr-12,atk=.008,g=.3)
def mixyuki(s):
    t=s.t; t['tuba']=comp(bq(t['tuba'],'pk',95,1,3),-20,3); t['acc']=bq(t['acc'],'hp',220)
LY=dict(tuba=1.15,acc=.6,pz=.5,kick=.7,snare=.6,hat=.25,bell=.3,lead=.34,lead2=.24,fx=.4); SY=dict(tuba=.05,acc=.12,pz=.2,kick=.03,snare=.12,hat=.05,bell=.15,lead=.2,lead2=.25,fx=.3)
# ---------- 美術館: ミニマル (A) ----------
BA=[[45,52,61,64,68,71],[42,49,57,61,64,68],[38,50,57,61,66,68],[40,52,56,59,61,66]]; BB=[[47,54,57,62,66,69],[49,52,56,61,64,71],[38,50,57,64,66,73],[42,49,57,61,66,68]]
def bijutsu(s,b0,bars,part='A',lvl=1,tr=0,off=0):
    CH=BA if part=='A' else BB
    for i in range(bars):
        b=b0+i*4; c=[m+tr for m in CH[((i+off)//2)%4]]; h=(i+off)%2; reg(b,c[1:])
        if h==0: s.note('pno',I('piano'),b,c[0]-12 if c[0]>=40 else c[0],7.6,.62,rel=.6); s.note('pno',I('piano'),b,c[0],7.6,.55,rel=.6)
        u=c[2:]; pt=[0,2,1,3,2,0,3,1,2,3,0,2,1,3,2,1]
        for q in range(16):
            s.note('pno',I('piano'),b+q*.25,u[pt[(q+h*3)%16]]+(12 if q%8 in(3,6) else 0),.5,(.6 if q%4==0 else .4)*rng.uniform(.9,1.1),hum=2,rel=.3)
            if lvl>0 and q%3==(i%3): s.note('mar',I('mar'),b+q*.25,u[(q//3)%4]+12,.4,.5,p=.4)
        for q in range(4): s.note('pul',I('vib'),b+q,u[-1]+12,.8,.42 if q else .55,p=-.3)
        if lvl>0: 
            for m in c[2:]: s.note('str',I('vln'),b,m+(12 if m<62 else 0),3.95,.36,atk=.2,hum=6,rel=.4)
            s.note('str',I('vlc'),b,c[1] if c[1]<58 else c[1]-12,3.95,.45,atk=.15,rel=.4); s.hit('kick',O('k1'),b,.6); s.hit('kick',O('k1'),b+2.5,.4)
        if lvl>1: s.hit('kick',O('k1'),b+2,.5); s.pat('perc',O('shk'),b,'x.oxx.oxx.oxx.ox',vel=.32,pn=.4); s.hit('perc',O('ss1'),b+1,.4); s.hit('perc',O('ss1'),b+3,.45)
    if lvl>1:
        N=[(0,80,3),(4,76,2),(6,73,1.8),(8,78,3),(12,76,2),(14,71,1.8),(16,81,3),(20,80,2),(22,76,1.8),(24,78,5)]; s.mel('lead',I('solo'),b0,[q for q in N if q[0]<bars*4],.62,tr,atk=.05,rel=.3); s.mel('lead',I('fl'),b0,[q for q in N if q[0]<bars*4],.5,tr,atk=.03)
def mixbiju(s):
    t=s.t; t['pno']=bq(bq(t['pno'],'pk',300,1,-2),'hs',5000,.7,3)
LB=dict(pno=1.15,mar=.34,pul=.3,str=.42,kick=.6,perc=.24,lead=.46,fx=.4); SB_=dict(pno=.2,mar=.3,pul=.35,str=.4,kick=.05,perc=.15,lead=.4,fx=.4)
def mute(x,s,spans):
    g=np.ones(len(x))
    for a,b in spans: i,j=int(s.T(a)*SR),int(s.T(b)*SR)-int(.012*SR); k=int(.42*SR); g[i:i+k]=np.minimum(g[i:i+k],np.linspace(1,0,k)**1.6); g[i+k:j]=0; m=int(.008*SR); g[j:j+m]=np.linspace(0,1,m)
    return (x*g[:,None]).astype(np.float32)
