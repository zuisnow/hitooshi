from themes3 import *; from themes2 import _m8
# ---------- カバのプール: ボサノバ (G) ----------
VA=[(45,(55,59,60,64)),(38,(54,60,63,66)),(43,(54,57,59,62)),(36,(55,59,62,64)),(42,(57,60,64,66)),(35,(57,60,63,66)),(40,(55,59,62,66)),(40,(56,59,62,65))]
VB=[(45,(55,59,60,64)),(38,(54,59,60,66)),(35,(57,59,62,66)),(40,(56,59,62,65)),(45,(55,59,60,64)),(38,(54,57,60,66)),(43,(54,57,59,62)),(43,(55,57,59,64))]
VMA=_m8([[(.5,71,.5),(1,72,.5),(1.5,76,1.4),(3.5,74,1.4)],[(1,72,.5),(1.5,69,.5),(2,66,.5),(2.5,69,1.4)],[(.5,71,.5),(1,74,.5),(1.5,78,1.4),(3.5,76,1.4)],[(1,74,.5),(1.5,71,.5),(2,67,1.9)],[(.5,69,.5),(1,72,.5),(1.5,76,1.4),(3.5,75,1.4)],[(1,72,.5),(1.5,69,.5),(2,66,.5),(2.5,63,1.4)],[(0,64,.5),(.5,67,.5),(1,71,.5),(1.5,74,2.4)],[(.5,74,.5),(1,71,.5),(1.5,68,.5),(2,65,1.9)]])
VMB=_m8([[(0,79,1.5),(1.5,76,.5),(2,74,.5),(2.5,72,1.4)],[(.5,74,.5),(1,78,.5),(1.5,81,2.4)],[(0,78,1.5),(1.5,74,.5),(2,71,.5),(2.5,69,1.4)],[(.5,71,.5),(1,74,.5),(1.5,77,.5),(2,76,1.9)],[(0,79,1.5),(1.5,83,.5),(2,81,.5),(2.5,79,1.4)],[(.5,78,.5),(1,76,.5),(1.5,74,.5),(2,72,1.9)],[(0,71,3.4)],[(1.5,74,.5),(2,76,.5),(2.5,79,1.4)]])
def kaba(s,b0,bars,part='A',mel=1,lvl=2,tr=0,off=0):
    CH=VA if part=='A' else VB
    for i in range(bars):
        b=b0+i*4; rt,v=CH[(i+off)%8]; reg(b,[m+tr for m in v]); f=rt+7 if rt<41 else rt-5
        for t,m,d,a in((0,rt,1.3,.9),(1.5,f,.45,.62),(2,f,1.3,.85),(3.5,CH[(i+off+1)%8][0],.45,.6)): s.note('bass',I('cbp'),b+t,m+tr,d,a); s.note('bass2',I('bass'),b+t,m+tr,d,a*.7)
        for q in ((0,1,2.5,3.5),(.5,1.5,2,3))[i%2]:
            for j,m in enumerate(v): s.note('gtr',I('nyl'),b+q,m+tr,.7,.7,ms=j*3)
        for q in((0,1.5,3),(1,2.5))[i%2]: s.hit('rim',O('ss1'),b+q,.62)
        s.pat('hat',O('shk'),b,'x.o.x.o.x.o.x.o.',vel=.38); s.hit('kick',O('k1'),b,.5); s.hit('kick',O('k1'),b+1.5,.32); s.hit('kick',O('k1'),b+2,.5)
        if lvl>1:
            for q in((.5,2.5),(1.5,3.5))[i%2]:
                for m in v: s.note('rho',I('rhodes'),b+q,m+tr,.35,.5)
            if part=='B': [s.note('str',I('vln'),b,m+12+tr,3.95,.42,atk=.12) for m in v[1:]]
    if mel:
        N=[(q[0]-off*4,)+q[1:] for q in(VMA if part=='A' else VMB) if off*4<=q[0]<(off+bars)*4]; s.mel('lead',I('fl' if mel==1 else 'cla'),b0,N,.7,tr,atk=.012); s.mel('lead2',I('vib'),b0,N,.5,tr)
        if mel==2: s.mel('lead2',I('fl'),b0,N,.5,tr+(12 if part=='A' else 0),atk=.012)
def mixkaba(s):
    t=s.t; t['bass']=comp(bq(t['bass'],'pk',85,1,3),-20,3); t['gtr']=bq(bq(t['gtr'],'hp',150),'hs',5000,.7,2)
LK=dict(bass=.95,bass2=.4,gtr=.8,rim=.42,hat=.28,kick=.45,rho=.34,str=.36,lead=.52,lead2=.3,fx=.4); SK=dict(bass=.04,bass2=0,gtr=.16,rim=.18,hat=.08,kick=.02,rho=.2,str=.35,lead=.28,lead2=.3,fx=.3)
# ---------- 薪割りくま: 重いファンク (Em) ----------
GA=[[(0,28,.7),(1.5,28,.2),(1.75,31,.2),(2.5,33,.4),(3,34,.2),(3.25,35,.6)],[(0,28,.7),(1.5,28,.2),(1.75,26,.2),(2.5,31,.4),(3.25,33,.2),(3.5,34,.4)]]
def maki(s,b0,bars,part='A',lvl=2,tr=0,off=0,horn=1):
    for i in range(bars):
        b=b0+i*4; j=(i+off)%8; B=part=='B'; rt=[28,28,33,33,24,24,35,35][j] if B else 28; v={28:(55,59,62,64),33:(55,60,61,64),24:(52,58,60,64),35:(57,61,63,69)}[rt]; reg(b,[m+tr for m in v])
        for t,m,d in GA[i%2]:
            n=m-28+rt; n=n+12 if n<27 else n; s.note('bass',I('bass'),b+t,n+tr,d,.95); s.note('gtr',I('gtr'),b+t,n+12+tr if n+12>=40 else n+24+tr,d,.8,rel=.04)
        s.pat('kick',O('k2'),b,('X.....x...x..x..','X..x..x...X.....')[i%2],vel=.95,hum=1); s.pat('snare',O('rs2'),b,'....X.......X..g' if i%4<3 else '....X.......X.xX',vel=.92,hum=1); s.pat('snare',O('s2'),b,'.g.....g.g......',vel=.5)
        s.pat('hat',O('hl2'),b,'X.x.X.x.X.x.X.x.',vel=.55); 
        if lvl>1: s.pat('perc',O('cow'),b,'x...x...x...x...',vel=.3,pn=.4); s.pat('perc',O('tamb'),b,'....x.......x...',vel=.6,pn=-.3)
        if lvl>0:
            for q,c in enumerate('..x..x.x..x..x.x'):
                if c=='x': [s.note('clv',I('gst'),b+q*.25,m+12+tr,.12,.72,ms=k*2) for k,m in enumerate(v[1:])]
        if horn and i%2==1:
            for t,d in((.5,.2),(1.5,.2),(2.5,.5)) if j%4==1 else ((2,.2),(2.5,.2),(3.5,.4)):
                for m in v[1:]: s.note('brass',I('tpst'),b+t,m+12+tr,d,.95); 
                s.note('brass',I('tbst'),b+t,v[0]+tr,d,.95); s.note('brass',I('tbst'),b+t,max(40,v[0]-12)+tr,d,.9)
    if part=='B':
        N=_m8([[(0,76,1.5),(1.5,79,.5),(2,83,1.9)],[(.5,82,.25),(.75,81,.25),(1,79,.9),(2,76,1.9)],[(0,76,1.5),(1.5,79,.5),(2,81,1.9)],[(.5,82,.25),(.75,81,.25),(1,79,.9),(2,76,1.9)],[(0,76,1.),(1,79,1),(2,82,1.9)],[(0,84,1.5),(1.5,82,.5),(2,79,1.9)],[(0,83,1.5),(1.5,81,.5),(2,78,1.9)],[(0,75,1),(1,78,1),(2,81,1.9)]]); s.mel('lead',I('tp'),b0,[q for q in N if q[0]<bars*4],.8,tr,atk=.008); s.mel('lead',I('org'),b0,[q for q in N if q[0]<bars*4],.6,tr,g=.25)
def mixmaki(s):
    t=s.t; t['kick']=comp(sat(bq(bq(t['kick'],'pk',58,1.1,5),'pk',3500,1,3),1.3),-14,4,.014,.09); t['snare']=comp(sat(bq(bq(t['snare'],'pk',190,1,4),'hs',5000,.7,2),1.4),-16,4,.009,.12); t['bass']=comp(sat(bq(bq(t['bass'],'hp',30),'pk',70,.9,3)*1.4,1.9),-20,4,.01,.12); t['gtr']=bq(sat(bq(t['gtr'],'hp',140)*1.8,2.4),'lp',4200)
LM=dict(kick=1.35,snare=1.2,bass=1.35,gtr=.42,hat=.36,perc=.26,clv=.4,brass=.62,lead=.5,fx=.5); SM=dict(kick=.03,snare=.18,bass=0,gtr=.08,hat=.05,perc=.1,clv=.08,brass=.2,lead=.22,fx=.3); DM=('kick',('bass','gtr'),1.6)
# ---------- やぎの郵便局: ピアノハウス (Fm) ----------
IA=[(29,(56,60,63,67)),(29,(56,60,63,67)),(36,(55,58,63,67)),(36,(55,58,63,67)),(37,(56,60,65,68)),(37,(56,60,65,68)),(39,(55,58,61,65)),(39,(55,58,61,67))]
IB=[(37,(56,60,63,65)),(39,(55,58,63,67)),(36,(55,58,60,63)),(41,(56,60,63,67)),(37,(56,60,63,65)),(39,(55,58,63,67)),(41,(56,60,63,67)),(40,(55,58,61,64))]
IM=_m8([[(0,80,1.5),(1.5,79,.5),(2,77,.75),(2.75,75,1.2)],[(0,79,1.5),(1.5,82,.5),(2,80,.75),(2.75,79,1.2)],[(0,75,1.5),(1.5,77,.5),(2,79,.75),(2.75,82,1.2)],[(0,84,1.5),(1.5,82,.5),(2,80,1.8)],[(0,80,1.5),(1.5,79,.5),(2,77,.75),(2.75,80,1.2)],[(0,82,1.5),(1.5,84,.5),(2,87,1.8)],[(0,84,1.5),(1.5,80,.5),(2,79,.75),(2.75,77,1.2)],[(0,76,1),(1,79,1),(2,82,1.8)]])
def yagi(s,b0,bars,part='A',lvl=2,tr=0,off=0,mel=1,drums=True):
    CH=IA if part=='A' else IB
    for i in range(bars):
        b=b0+i*4; rt,v=CH[(i+off)%8]; reg(b,[m+tr for m in v])
        for q in(0,.75,1.5,2.5,3.25):
            for m in v: s.note('pno',I('piano'),b+q,m+tr,.42 if q!=1.5 else .8,.82 if q in(0,1.5) else .7,hum=1); 
            s.note('pno',I('piano'),b+q,v[0]-12+tr,.42,.6,hum=1); s.note('pno',I('piano'),b+q,v[-1]+12+tr if v[-1]<66 else v[1]+12+tr,.4,.62,hum=1)
        for t,o,d in((.5,0,.3),(.75,12,.15),(1.5,0,.3),(2.5,0,.3),(2.75,12,.15),(3.5,0,.25),(3.75,7,.15)):
            m=rt+o; m=m-12 if m>50 else m; s.note('bass',I('bass'),b+t,m+tr,d,.9)
        if drums:
            s.pat('kick',O('k1'),b,'X...X...X...X...',vel=.98,hum=.5); s.pat('hat',O('ho1'),b,'..x...x...x...x.',vel=.5,dur=.13); s.pat('hat',O('hc1'),b,'x.oxx.oxx.oxx.ox',vel=.4)
            if lvl>0: s.pat('snare',O('s1'),b,'....x..g....x...' if i%4<3 else '....x..g.g..x.xx',vel=.7); s.pat('perc',O('tamb'),b,'....x.......x...',vel=.7,pn=.2)
            if lvl>1: s.pat('perc',O('shk'),b,'x.oxx.oxx.oxx.ox',vel=.4,pn=-.4); s.pat('perc',O('conh'),b,'..x..x....x..x.x',vel=.45,pn=.4)
        if lvl>1:
            for m in v[1:]: s.note('str',I('vln'),b,m+12+tr,3.95,.5,atk=.08)
    if mel:
        N=[(q[0]-off*4,)+q[1:] for q in IM if off*4<=q[0]<(off+bars)*4]
        if part=='B' or mel==2: s.mel('lead',I('fl'),b0,N,.75,tr,atk=.008); s.mel('lead',I('vln'),b0,N,.7,tr,atk=.03,g=.4); s.mel('lead2',I('vib'),b0,N,.55,tr)
def mixyagi(s):
    t=s.t; t['pno']=comp(bq(bq(t['pno'],'hp',130),'hs',4000,.7,5),-18,3,.006,.1)
    if 'kick' in t: t['kick']=comp(sat(bq(bq(t['kick'],'pk',58,1.1,6),'pk',3000,1,4),1.3),-14,4,.012,.08)
    t['bass']=comp(bq(t['bass'],'pk',80,.9,3),-20,4)
LG=dict(pno=1.1,bass=.9,kick=1.25,hat=.46,snare=.62,perc=.34,str=.46,lead=.36,lead2=.26,fx=.4); SG=dict(pno=.12,bass=0,kick=.01,hat=.05,snare=.14,perc=.1,str=.3,lead=.26,lead2=.28,fx=.3); DG=('kick',('bass','pno','str'),2.4)
