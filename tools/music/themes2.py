from themes import *
import inst
def extra(n):
    if n in inst._m: return
    V='vsco/'
    D=dict(nyl=lambda:Inst('nyl',G('mjs/FluidR3_GM/acoustic_guitar_nylon-mp3/*.mp3'),r'^'+NOTE+r'\.',None,0,rel=.12,tune=False),
     tph=lambda:Inst('tph',G(V+'Brass/Trumpet/harmonM-sus/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.09),
     tps=lambda:Inst('tps',G(V+'Brass/Trumpet/straightM-sus/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.09))
    inst._m[n]=D[n]()
for _n in('nyl','tph','tps'): extra(_n)
def sw(t,a=.667):
    f=t%1; i=t-f; return i+(f/.5*a if f<=.5 else a+(f-.5)/.5*(1-a))
# ---------- タコのバー: スウィング (Gm) ----------
TA=[[(31,(58,62,64,69))],[(31,(58,62,64,69)),(33,(55,61,63,69)),][:1],[(31,(58,62,64,69))],[(38,(56,60,65,67)),(31,(56,59,65,69))],[(36,(58,62,63,67))],[(29,(57,62,63,67))],[(34,(57,60,62,65)),(39,(55,61,65,67))],[(33,(55,60,63,67)),(38,(54,60,63,66))]]
TA[1]=[(31,(58,62,64,69)),(33,(55,61,63,67))]
TB=[[(39,(55,58,62,65))],[(40,(55,58,62,67)),(33,(55,61,64,70))],[(38,(57,60,64,65))],[(31,(56,59,65,69))],[(36,(58,62,63,67))],[(29,(57,60,63,67))],[(34,(55,58,62,65))],[(33,(55,60,63,67)),(38,(54,60,63,66))]]
def _m8(rows): return [(i*4+q[0],)+tuple(q[1:]) for i,r in enumerate(rows) for q in r]
TMA=_m8([[(0,67,.5),(.5,70,.5),(1,74,1),(2.5,73,.5),(3,74,.5),(3.5,70,.5)],[(0,72,1),(1.5,75,.5),(2,74,.5),(2.5,72,.5),(3,69,.5),(3.5,66,.5)],[(0,67,.5),(.5,70,.5),(1,74,1),(2.5,77,.5),(3,79,1)],[(.5,80,.5),(1,79,.5),(1.5,77,.5),(2,74,.5),(2.5,71,.5),(3,68,.5),(3.5,71,.5)],
 [(0,75,1.5),(1.5,74,.5),(2,72,.5),(2.5,70,.5),(3,67,1)],[(.5,69,.5),(1,72,.5),(1.5,74,.5),(2,79,1),(3.5,75,.5)],[(0,74,1),(1.5,70,.5),(2,73,1),(3,70,.5),(3.5,67,.5)],[(0,69,.5),(.5,72,.5),(1,75,1),(2.5,78,.5),(3,74,1)]])
TMB=_m8([[(0,79,2),(2.5,77,.5),(3,74,1)],[(0,76,1.5),(1.5,74,.5),(2,73,1),(3,76,1)],[(0,77,2),(2.5,76,.5),(3,72,1)],[(0,74,1.5),(1.5,71,.5),(2,68,1),(3,71,1)],[(0,75,1),(1,79,1),(2,82,1.5),(3.5,79,.5)],[(0,81,1.5),(1.5,77,.5),(2,75,1),(3,72,1)],[(0,74,3)],[(1,78,.5),(1.5,75,.5),(2,72,.5),(2.5,69,.5),(3,66,1)]])
def tako(s,b0,bars,part='A',mel=1,brass=False,tr=0,lvl=1,off=0):
    CH=TA if part=='A' else TB; r=np.random.default_rng(11+int(b0))
    for i in range(bars):
        b=b0+i*4; c=CH[(i+off)%8]; [reg(b+k*2,[m+tr for m in v]) for k,(_,v) in enumerate(c)]; nx=CH[(i+off+1)%8][0][0]
        # 歩くベース
        seq=[]
        for k,(rt,v) in enumerate(c):
            tg=c[k+1][0] if k+1<len(c) else nx; T=[(m%12) for m in v]; pool=[m for m in range(rt,rt+14) if m%12 in T or m%12==(rt+7)%12]
            if len(c)==1: a=pool[min(1,len(pool)-1)]; a2=pool[min(2+(i&1),len(pool)-1)]; seq+=[rt,a,a2,tg+(1 if r.random()<.5 else -1)]
            else: seq+=[rt,tg+(1 if tg<rt else -1)]
        for q,m in enumerate(seq): 
            while m+tr>48: m-=12
            while m+tr<28: m+=12
            s.note('cb',I('cbp'),b+q,m+tr,.92,.82 if q%2==0 else .74)
        for t,v in((0,.6),(1,.72),(1.5,.45),(2,.6),(3,.72),(3.5,.45)): s.hit('ride',O('rd1'),b+sw(t),v,g=v*.55,dur=1.1)
        s.hit('hat',O('hc1'),b+1,.5); s.hit('hat',O('hc1'),b+3,.5); 
        if lvl: s.pat('kick',O('k1'),b,'g...g...g...g...',vel=.8)
        for t in ((1.5,),(3.5,),(.5,2.5),(1.5,3))[i%4]: s.hit('snare',O('s1'),b+sw(t),.34)
        if i%8==7: 
            for t,v in((2,.5),(2.5,.5),(3,.7),(3.33,.7),(3.66,.85)): s.hit('snare',O('s1'),b+(sw(t) if t in(2.5,) else t),v)
        for k,(rt,v) in enumerate(c):
            o=b+k*2
            for t,d,vl in (((0,.35,.55),(1.5,.5,.6)) if len(c)==1 and i%2==0 else ((.5,.4,.55),(2 if len(c)==1 else 1.5,.4,.5)) if len(c)==1 else ((0,.35,.55),)):
                for j,m in enumerate(v): s.note('pno',I('piano'),o+sw(t),m+tr,d,vl,ms=j*2,rel=.12)
    if mel:
        N=[(sw(q[0]-off*4),q[1],q[2]*.92) for q in (TMA if part=='A' else TMB) if off*4<=q[0]<(off+bars)*4]
        s.mel('lead',I('tph' if mel==1 else 'tp'),b0,N,.75,tr,atk=.006); s.mel('lead2',I('vib'),b0,N,.6,tr)
        if mel==2: s.mel('lead2',I('fl'),b0,N,.55,tr+(0 if part=='A' else 0),atk=.01)
    if brass:
        for i in range(bars):
            c=CH[(i+off)%8]; b=b0+i*4
            for t,d in(((1.5,.25),(3.5,.4)) if i%2 else ((3,.2),)):
                v=c[-1][1] if t>=2 else c[0][1]
                for m in v[1:]: s.note('brass',I('tpst'),b+sw(t),m+(12 if m<62 else 0)+tr,d,.85)
                s.note('brass',I('tbst'),b+sw(t),v[0]+tr,d,.85); s.note('brass',I('tbst'),b+sw(t),v[1]-12+tr if v[1]-12>=34 else v[1]+tr,d,.8)
def mixtako(s):
    t=s.t; t['cb']=comp(bq(bq(t['cb'],'pk',90,1,3),'pk',900,1,3),-20,3.5,.01,.12); t['pno']=bq(bq(t['pno'],'hp',140),'hs',5000,.7,2)
    if 'lead' in t: t['lead']=bq(bq(t['lead'],'hp',250),'hs',7000,.7,-2)
LT=dict(cb=.95,ride=.55,hat=.3,kick=.4,snare=.6,pno=.8,lead=.52,lead2=.38,brass=.62,fx=.4); ST=dict(cb=.05,ride=.12,hat=.08,kick=.03,snare=.16,pno=.18,lead=.26,lead2=.28,brass=.22,fx=.3)
# ---------- アシカ: サンバ (C) ----------
SA=[(38,(53,57,60,64)),(43,(53,57,59,64)),(36,(52,55,59,62)),(45,(55,61,64,65)),(38,(53,57,60,64)),(43,(53,57,59,64)),(40,(55,59,62,66)),(45,(55,61,64,65))]
SB=[(41,(52,55,57,60)),(46,(50,56,60,62)),(40,(50,55,59,62)),(45,(55,58,61,65)),(38,(53,57,60,64)),(43,(53,56,59,64)),(36,(52,55,57,62)),(36,(52,55,58,62))]
SMA=_m8([[(0,76,.5),(.75,77,.25),(1,81,1),(2.5,79,.5),(3,77,.5),(3.5,76,.5)],[(0,74,.75),(.75,76,.75),(1.5,74,1),(3,71,.5),(3.5,72,.5)],[(0,71,.5),(.75,72,.25),(1,76,1),(2.5,74,.5),(3,72,.5),(3.5,71,.5)],[(0,69,.75),(.75,73,.75),(1.5,76,1.5)],
 [(0,77,.5),(.75,76,.25),(1,77,.5),(1.5,81,1),(3,84,.9)],[(0,83,.75),(.75,81,.75),(1.5,79,1),(3,77,.5),(3.5,79,.5)],[(0,78,.75),(.75,79,.75),(1.5,83,1.),(3,79,.5),(3.5,76,.5)],[(0,77,.75),(.75,76,.75),(1.5,73,1.5)]])
SMB=_m8([[(0,84,1.5),(1.5,81,.5),(2,79,1),(3,76,1)],[(0,80,1.5),(1.5,77,.5),(2,74,2)],[(0,79,1.5),(1.5,76,.5),(2,74,1),(3,71,1)],[(0,73,.75),(.75,74,.75),(1.5,76,.5),(2,82,1),(3,81,1)],[(0,81,1.5),(1.5,77,.5),(2,76,1),(3,74,1)],[(0,77,.75),(.75,76,.75),(1.5,74,.5),(2,80,1),(3,79,1)],[(0,76,3)],[(1,74,.5),(1.5,76,.5),(2,79,.5),(2.5,82,.5),(3,81,1)]])
def samba(s,b0,bars,part='A',mel=1,tr=0,lvl=2,off=0,fill=True):
    CH=SA if part=='A' else SB
    for i in range(bars):
        b=b0+i*4; rt,v=CH[(i+off)%8]; reg(b,[m+tr for m in v]); nx=CH[(i+off+1)%8][0]
        for t,o,d,a in((0,0,.6,.9),(.75,7,.2,.7),(1,7,.8,.85),(1.75,7,.2,.6),(2,0,.6,.9),(2.75,7,.2,.7),(3,7,.7,.85),(3.75,None,.2,.7)):
            m=nx-1 if o is None else rt+o
            while m>50: m-=12
            s.note('bass',I('bass'),b+t,m+tr,d,.8*a)
        for q,ch in enumerate('X.xX.x.xx.Xx.x.X' if i%2==0 else '.xX.xx.X.xX.x.x.'):
            if ch!='.':
                for k,m in enumerate(v): s.note('gtr',I('nyl'),b+q*.25,m+(12 if m<55 else 0)+tr,.2 if ch=='x' else .34,.6 if ch=='x' else .78,ms=k*3)
        s.pat('surdo',O('t2'),b,'x...X...x...X..o',vel=.8); s.pat('kick',O('k1'),b,'x..xx..xx..xx..x',vel=.6)
        if lvl>0: s.pat('perc',O('shk'),b,'X.o.X.o.X.o.X.o.',vel=.42,pn=.4); s.pat('perc',O('shu'),b,'.o.x.o.x.o.x.o.x',vel=.36,pn=.4)
        if lvl>1:
            s.pat('tmb',O('ss1'),b,'x.x.xx.x.x.xx.x.' if i%2==0 else '.x.x.xx.x.x.x.xx',vel=.5,pn=-.35,p=5); s.pat('ago',O('agh'),b,'x...x.x...x...x.' if i%2==0 else '..x.x...x.x.x...',vel=.3,pn=.5); s.pat('ago',O('agl'),b,'..x....x.x..x...' if i%2==0 else 'x....xx....x..x.',vel=.3,pn=.5)
            s.pat('perc',O('tamb'),b,'o.oXo.oXo.oXo.oX',vel=.34,pn=-.5)
        if fill and i==bars-1: s.pat('snare',O('s1'),b,'........x.xxX.XX',vel=.75)
        elif lvl>1: s.pat('snare',O('s1'),b,'g.gxg.gxg.gxg.gx',vel=.5)
        if part=='B' or mel==2:
            for m in v[1:]: s.note('str',I('vln'),b,m+12+tr,3.9,.45,atk=.07)
    if mel:
        N=[(q[0]-off*4,)+q[1:] for q in (SMA if part=='A' else SMB) if off*4<=q[0]<(off+bars)*4]; s.mel('lead',I('fl'),b0,N,.75,tr,atk=.008); s.mel('lead2',I('vib'),b0,N,.5,tr)
        if mel==2: s.mel('lead',I('tps'),b0,N,.6,tr,atk=.008,g=.3)
        for i in range(0,bars,2):
            for t,ms in((6.5,(71,76)),(7.5,(71,74))): 
                if i*4+t<bars*4 and mel==2:
                    for m in ms: s.note('brass',I('tpst'),b0+i*4+t,m+tr,.2,.8); s.note('brass',I('tbst'),b0+i*4+t,m-12+tr,.2,.8)
def mixsamba(s):
    t=s.t; t['bass']=comp(bq(bq(t['bass'],'pk',90,1,3),'hs',2500,.7,-3),-20,4,.01,.12); t['gtr']=bq(bq(t['gtr'],'hp',170),'hs',5000,.7,2); t['surdo']=comp(bq(t['surdo'],'pk',70,1,3),-16,3)
LS=dict(bass=1.2,gtr=.62,surdo=.9,kick=.6,perc=.36,tmb=.3,ago=.22,snare=.45,str=.4,lead=.62,lead2=.36,brass=.5,fx=.4); SS=dict(bass=.02,gtr=.14,surdo=.1,kick=.02,perc=.08,tmb=.12,ago=.2,snare=.12,str=.3,lead=.24,lead2=.28,brass=.2,fx=.3)
# ---------- からくり時計: 7/8 (Am)。1拍=8分音符 ----------
KCA=[(45,(57,60,64)),(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(45,(57,60,64)),(40,(55,59,64)),(41,(57,60,65)),(40,(56,59,62))]
KCB=[(48,(55,60,64)),(47,(55,59,62)),(45,(57,60,64)),(40,(55,59,64)),(41,(57,60,65)),(40,(55,60,64)),(38,(57,62,65)),(40,(56,59,62))]
def _m7(rows): return [(i*7+q[0],)+tuple(q[1:]) for i,r in enumerate(rows) for q in r]
CMA=_m7([[(0,76,2),(2,72,2),(4,69,3)],[(0,71,1),(1,72,1),(2,74,2),(4,76,3)],[(0,77,2),(2,76,2),(4,72,3)],[(0,74,1),(1,76,1),(2,74,2),(4,71,3)],[(0,72,2),(2,76,2),(4,81,3)],[(0,79,2),(2,76,2),(4,71,3)],[(0,69,1),(1,72,1),(2,77,2),(4,76,2),(6,74,1)],[(0,71,2),(2,74,2),(4,68,3)]])
CMB=_m7([[(0,79,4),(4,76,3)],[(0,74,2),(2,76,2),(4,79,3)],[(0,81,4),(4,79,2),(6,76,1)],[(0,79,2),(2,76,2),(4,71,3)],[(0,77,2),(2,79,2),(4,81,3)],[(0,79,2),(2,76,2),(4,72,3)],[(0,74,2),(2,77,2),(4,81,3)],[(0,80,2),(2,76,2),(4,74,1),(5,71,1),(6,68,1)]])
CMR=_m7([[(0,81,3),(3,76,2),(5,72,2)],[(0,74,3),(3,71,2),(5,67,2)],[(0,77,3),(3,72,2),(5,69,2)],[(0,71,3),(3,74,2),(5,76,2)]]*2)
def clock(s,b0,bars,part='A',grp='L',mel=1,lvl=2,tr=0,off=0,u=1.):
    """u: 8分音符が何拍ぶんか"""
    CH=KCA if part!='B' else KCB; ac=(0,2,4) if grp=='L' else (0,3,5)
    if part=='R': CH=[(45,(57,60,64)),(43,(55,59,62)),(41,(57,60,65)),(40,(56,59,64))]
    for i in range(bars):
        b=b0+i*7*u; rt,v=CH[(i+off)%len(CH)]; reg(b,[m+tr for m in v]); up=[v[0],v[1],v[2],v[0]+12,v[1]+12]; id_=[0,2,3,2,4,2,3] if grp=='L' else [0,2,3,4,2,3,2]
        for q,k in enumerate(id_): s.note('mar',I('mar'),b+q*u,up[k]+tr,1.4*u,.8 if q in ac else .5,p=.3 if q%2 else -.3,rel=.3)
        for j,q in enumerate(ac): 
            s.note('cb',I('cbp'),b+q*u,(rt if j==0 else rt+7 if j==1 and rt<43 else rt)-(12 if rt>=43 else 0)+tr,1.6*u,.85 if j==0 else .65)
            if lvl>0:
                for m in v: s.note('pz',I('vlnpz'),b+(q+(1 if j<2 or grp=='R' else 1))*u,m+12+tr,.6*u,.55)
        s.hit('clk',O('clv'),b,.4,p=-6); [s.hit('clk',O('clv'),b+q*u,.28,p=-9) for q in range(1,7)]
        if lvl>1:
            s.hit('drm',O('k2'),b,.75); s.hit('drm',O('k2'),b+ac[1]*u,.5); s.hit('drm',O('ss2'),b+ac[2]*u,.7); s.hit('drm',O('ss2'),b+6*u,.35); 
            for q in range(7): s.hit('perc',O('tamb'),b+q*u,.5 if q in ac else .28,pn=.45)
            for m in v: s.note('str',I('vln'),b,m+12+tr,6.9*u,.42,atk=.08)
            s.note('str',I('vlc'),b,rt+tr,6.9*u,.5,atk=.05)
        if i%4==3:
            for q in range(4): s.note('cel',I('cel'),b+(3+q)*u,[v[0],v[1],v[2],v[0]+12][q]+24+tr,1.5*u,.55,p=.4)
        if i%8==0 and lvl>0:
            for q,m in enumerate([rt,rt+12,v[1],v[2],v[0]+12,v[1]+12,v[2]+12]): s.note('harp',I('harp'),b+q*u,m+tr,3*u,.6)
    if mel:
        N=[((q[0]-off*7)*u,q[1],q[2]*u) for q in {'A':CMA,'B':CMB,'R':CMR}[part] if off*7<=q[0]<(off+bars)*7]
        s.mel('lead',I('solo'),b0,N,.72,tr,atk=.015); s.mel('lead2',I('glock'),b0,N,.5,tr+12) if mel==2 else s.mel('lead2',I('fl'),b0,N,.5,tr,atk=.01)
        if mel==2: s.mel('lead',I('vln'),b0,N,.6,tr,atk=.02)
def mixclock(s):
    t=s.t; t['cb']=comp(bq(t['cb'],'pk',85,1,3),-20,3); t['mar']=bq(t['mar'],'hs',4000,.7,2)
LC=dict(mar=.95,cb=1.0,pz=.42,clk=.24,drm=.75,perc=.24,str=.42,cel=.32,harp=.42,lead=.62,lead2=.34,fx=.4); SC=dict(mar=.18,cb=.05,pz=.2,clk=.15,drm=.1,perc=.12,str=.35,cel=.5,harp=.35,lead=.32,lead2=.4,fx=.3)
# ---------- お地蔵さん: サーフロック (E) ----------
JA=[(40,(52,59,64,68)),(40,(52,59,64,68)),(41,(53,60,65,69)),(40,(52,59,64,68)),(45,(57,60,64,69)),(41,(53,60,65,69)),(38,(50,57,62,65)),(40,(52,59,64,68))]
JB=[(45,(57,60,64,69)),(43,(55,59,62,67)),(41,(53,57,60,65)),(40,(52,56,59,64))]*2
JT=[[(64,3),(65,1)],[(68,2),(69,1),(71,1)],[(72,3),(71,1)],[(71,4)],[(69,2),(68,2)],[(65,2),(68,2)],[(65,1),(64,1),(62,2)],[(64,4)]]
JM=_m8([[(0,76,1.5),(1.5,74,.5),(2,72,2)],[(0,74,1.5),(1.5,72,.5),(2,71,2)],[(0,72,1.5),(1.5,71,.5),(2,69,1),(3,72,1)],[(0,71,3),(3,68,1)],[(0,69,1),(1,72,1),(2,76,2)],[(0,79,1.5),(1.5,77,.5),(2,74,2)],[(0,77,1),(1,76,1),(2,72,1),(3,69,1)],[(0,68,1),(1,71,1),(2,76,2)]])
def jizo(s,b0,bars,part='A',lvl=2,tr=0,mel=1,off=0,fill=True):
    CH=JA if part=='A' else JB; GT=I('gtr'); ST_=I('gst')
    for i in range(bars):
        b=b0+i*4; k=(i+off)%8; rt,v=CH[k]; reg(b,[m+tr for m in v]); nx=CH[(k+1)%8][0]; last=fill and i==bars-1
        for t,o,a in((0,0,1),(.5,0,.7),(1,0,.8),(1.5,7,.75),(2,0,.95),(2.5,0,.7),(3,7,.8),(3.5,None,.8)):
            m=(nx-1 if nx>rt else nx+1) if o is None else rt+o; m=m-12 if m>50 else m; s.note('bass',I('bass'),b+t,m+tr,.42,.85*a)
        s.pat('kick',O('k2'),b,'X.....x.X.X.....' if not last else 'X...X...X...X...',vel=.9); s.pat('snare',O('s2'),b,'....X..x.x..X...' if not last else 'xxXxxxXxxxXxXXXX',vel=.85)
        if lvl>0: s.pat('ride',O('rd2' if part=='B' else 'hl2'),b,'X.x.X.x.X.x.X.x.',vel=.5)
        for q,ch in enumerate('..X...X...X...X.'):
            if ch=='X':
                for j,m in enumerate(v[1:]): s.note('rg',ST_,b+q*.25,m+tr,.2,.75,ms=j*4)
        if part=='A' and mel:
            t=0
            for m,d in JT[k]:
                for q in range(d*4): s.note('lead',GT,b+t+q*.25,m+tr,.24,.85 if q%4==0 else .68,rel=.03,hum=2)
                t+=d
        if part=='B' and lvl>1:
            for q in range(8): s.note('arp',GT,b+q*.5,(v+(v[1]+12,v[2]+12))[[0,2,3,4,5,4,3,2][q]]+tr,.55,.62)
    if part=='B' and mel:
        N=[(q[0]-off*4,)+q[1:] for q in JM if off*4<=q[0]<(off+bars)*4]; s.mel('hn',I('tp'),b0,N,.8,tr,atk=.008); s.mel('hn',I('tb'),b0,N,.65,tr-12,atk=.01,g=.4)
def mixjizo(s):
    t=s.t; n=np.arange(s.n)/SR
    for k in('lead','arp','rg'):
        if k in t:
            x=sat(bq(bq(t[k],'hp',200),'pk',2600,.9,5)*1.6,1.7); t[k]=(x*(1-.28*(.5+.5*np.sin(2*np.pi*6.2*n)))[:,None]).astype(np.float32) if k!='lead' else x
    # スプリングリバーブ風のはね返り
    if 'lead' in t:
        y=np.zeros_like(t['lead']); 
        for d,g in((.043,.35),(.079,-.28),(.121,.2),(.171,-.14)): k=int(d*SR); y[k:]+=t['lead'][:-k]*g
        t['lead']=t['lead']+bq(bq(y,'hp',500),'lp',4500)
    t['kick']=comp(bq(t['kick'],'pk',62,1.1,4),-14,4,.012,.08); t['snare']=comp(bq(bq(t['snare'],'pk',200,1,2),'hs',5000,.7,3),-16,4,.008,.09); t['bass']=comp(sat(bq(bq(t['bass'],'hp',36),'pk',85,.9,3)*1.2,1.5),-20,4,.01,.1)
LJ=dict(bass=1.25,kick=1.15,snare=1.,ride=.4,rg=.5,lead=.66,arp=.5,hn=.52,fx=.5); SJ=dict(bass=0,kick=.02,snare=.14,ride=.08,rg=.2,lead=.3,arp=.28,hn=.24,fx=.3)
DK=('kick',('bass',),1.6)
