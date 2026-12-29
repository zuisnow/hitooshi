from themes5 import *; from themes2 import sw,_m8
# 集団ワールドの4曲。土台は1つの作りで、楽器とノリを変える
DC=[(38,(57,62,65,69)),(34,(58,62,65,70)),(36,(55,60,64,67)),(33,(57,60,64,67)),(38,(57,62,65,69)),(43,(58,62,67,70)),(45,(57,61,64,67)),(45,(57,61,64,67))]
DB=[(34,(58,62,65,69)),(36,(55,60,64,67)),(33,(57,60,64,67)),(38,(57,62,65,69)),(43,(58,62,65,67)),(36,(58,60,64,67)),(41,(57,60,65,69)),(45,(57,61,64,67))]
KC=[(43,(58,62,65,67)),(41,(57,60,65,67)),(39,(58,62,63,67)),(38,(57,60,62,66)),(43,(58,62,65,67)),(46,(58,62,65,69)),(39,(58,62,63,67)),(38,(57,60,62,66))]
KBB=[(39,(58,62,63,67)),(41,(57,60,65,69)),(43,(58,62,65,67)),(43,(58,62,65,67)),(39,(58,62,63,67)),(41,(57,60,65,69)),(38,(57,60,62,66)),(38,(57,60,62,66))]
HC=[(36,(55,60,64,67)),(33,(57,60,64,67)),(41,(57,60,65,69)),(43,(55,59,62,65)),(36,(55,60,64,67)),(40,(56,59,62,64)),(45,(57,60,64,67)),(43,(55,59,62,65))]
HB=[(41,(57,60,64,65)),(43,(55,59,62,67)),(40,(55,59,62,64)),(45,(57,60,64,67)),(38,(57,60,62,65)),(43,(55,59,62,65)),(36,(55,60,64,67)),(43,(55,59,62,65))]
UC=[(46,(58,62,65,67)),(43,(59,62,65,68)),(36,(58,60,63,67)),(41,(57,60,63,67)),(38,(57,60,62,65)),(43,(59,62,65,68)),(36,(58,60,63,67)),(41,(57,60,63,67))]
UB=[(38,(57,60,62,66)),(38,(57,60,62,66)),(43,(59,62,65,69)),(43,(59,62,65,68)),(36,(58,60,64,67)),(36,(58,60,64,67)),(41,(57,60,63,67)),(41,(57,60,63,69))]
def chords(s,i,off,A,B,part,b0,tr):
    rt,v=(A if part=='A' else B)[(i+off)%8]; b=b0+i*4; reg(b,[m+tr for m in v]); return b,rt+tr,[m+tr for m in v]
def dango(s,b0,bars,part='A',mel=0,lvl=2,tr=0,off=0): # 探検隊の行進: 低い弦の刻みと金管
    for i in range(bars):
        b,rt,v=chords(s,i,off,DC,DB,part,b0,tr)
        for q in range(8): s.note('bass',I('bass'),b+q*.5,rt+(12 if q in(3,6) and rt<46 else 0),.42,.92 if q%2==0 else .75)
        for q,c in enumerate('X.xxX.xxX.xxX.xx'):
            if c!='.': s.note('cel',I('vlcsp'),b+q*.25,max(38,rt),.2,.9 if c=='X' else .62); 
            if c=='X' or q%4==2: [s.note('stg',I('vlnsp'),b+q*.25,m,.2,.8 if c=='X' else .6) for m in v[1:]]
        s.pat('kick',O('k2'),b,'X.....x.X...x...',vel=.95); s.pat('snare',O('s2'),b,('....X..g....X.gg' if i%4<3 else '....X..gX.xxXxXX'),vel=.9); s.pat('hat',O('hc1'),b,'x.x.x.x.x.x.x.x.',vel=.45)
        if lvl>1:
            s.pat('taiko',O('taiko'),b,'X.....X...X.....' ,vel=.9)
            for t,d in((0,.3),(.75,.3),(1.5,1.2)) if i%2==0 else ((2.5,.3),(3,.8)):
                for m in v[1:]: s.note('brass',I('hn'),b+t,m,d,.9)
                s.note('brass',I('tb'),b+t,v[0]-12 if v[0]-12>=40 else v[0],d,.9)
def kingyo(s,b0,bars,part='A',mel=0,lvl=2,tr=0,off=0): # 音頭とディスコの合わせ技
    for i in range(bars):
        b,rt,v=chords(s,i,off,KC,KBB,part,b0,tr); r=rt-12 if rt>42 else rt
        for q in range(8): s.note('bass',I('bass'),b+q*.5,r+(12 if q%2 else 0),.34,.92)
        s.pat('kick',O('k1'),b,'X...X...X...X...',vel=.98,hum=.5); s.pat('snare',O('s1'),b,'....X.......X..g' if i%4<3 else '....X..xX.xxXXXX',vel=.8); s.pat('hat',O('ho1'),b,'..x...x...x...x.',vel=.5,dur=.13)
        s.pat('taiko',O('taiko'),b,'X..x..x.X.x.....' if i%2==0 else 'X..x..x.X.X.xxx.',vel=.85); s.pat('kane',O('agh'),b,'x..xx.x.x..xx.x.',vel=.42,pn=.4)
        if lvl>1:
            for q,c in enumerate('x.xx..x.x.xx..x.'):
                if c=='x': m=v[(q//2)%len(v)]; s.note('sham',I('sham'),b+q*.25,m+(0 if q%8 else 12),.24,.9)
            for q in(.5,1.5,2.5,3.5): [s.note('gtr',I('gst'),b+q,m+12 if m<62 else m,.16,.8,ms=k*2) for k,m in enumerate(v[1:])]
            for m in v[1:]: s.note('str',I('vln'),b,m+12,3.9,.55,atk=.05)
# かっぱの流しそうめん: 夏の夕方のシティポップ (E)
QA=[(45,(56,59,61,64)),(47,(54,57,59,63)),(44,(56,59,63,66)),(37,(56,59,61,64)),(42,(54,57,61,64)),(47,(54,57,61,64)),(40,(56,59,63,66)),(40,(56,59,62,64))]
QB=[(42,(54,57,61,64)),(44,(56,59,63,66)),(45,(56,59,61,64)),(47,(54,57,59,63)),(42,(54,57,61,64)),(44,(56,59,63,66)),(45,(56,59,61,64)),(47,(54,57,61,64))]
QM=_m8([[(.5,71,.5),(1,73,.5),(1.5,76,1.2),(3,73,.9)],[(0,75,1.4),(1.5,73,.5),(2.5,71,1.2)],[(.5,71,.5),(1,75,.5),(1.5,78,1.2),(3,75,.9)],[(0,76,1.4),(1.5,73,.5),(2.5,71,1.2)],[(.5,69,.5),(1,73,.5),(1.5,76,1.2),(3,78,.9)],[(0,76,1.4),(1.5,73,.5),(2.5,71,1.2)],[(0,71,.9),(1,75,.9),(2,78,1.8)],[(0,76,1.4),(1.5,74,.5),(2.5,71,1.2)]])
def kappa(s,b0,bars,part='A',mel=0,lvl=2,tr=0,off=0):
    for i in range(bars):
        b,rt,v=chords(s,i,off,QA,QB,part,b0,tr); r=rt-12 if rt>44 else rt
        for t,m,d,a in((0,r,.7,.95),(.75,r+12,.2,.7),(1.5,r,.4,.85),(2,r,.4,.9),(2.5,r+12,.2,.75),(3,r+7,.4,.85),(3.5,r+12,.3,.75)): s.note('bass',I('bass'),b+t,m,d,a)
        s.pat('kick',O('k1'),b,'X...X...X...X...' if lvl>1 else 'X.....x.X.......',vel=.95,hum=.5); s.pat('snare',O('s1'),b,'....X.......X..g' if i%4<3 else '....X..g.x..XxXX',vel=.85); s.pat('hat',O('hc1'),b,'x.xxx.xxx.xxx.xx',vel=.42); s.pat('hat',O('ho1'),b,'..x...x...x...x.',vel=.36,dur=.12)
        for t in(.5,1.75,2.5,3.75): [s.note('gtr',I('gst'),b+t,m+12 if m<59 else m,.14,.8,ms=k*2) for k,m in enumerate(v[1:])]
        for t,d in((0,1.3),(1.5,2.3)): [s.note('pno',I('rhodes'),b+t,m,d,.62) for m in v]
        if lvl>1:
            s.pat('perc',O('conh'),b,'..x..x.x..x..xx.',vel=.45,pn=.35); [s.note('str',I('vln'),b,m+12,3.9,.5,atk=.06) for m in v[1:]]
            if i%2: [s.note('pic',I('vib'),b+3+k*.25,v[k%4]+12,.4,.6) for k in range(4)]
    if mel: s.mel('lead',I('fl'),b0,[q for q in QM if q[0]<bars*4],.8,tr,atk=.01); s.mel('lead2',I('vib'),b0,[q for q in QM if q[0]<bars*4],.6,tr)
def hiyoko(s,b0,bars,part='A',mel=0,lvl=2,tr=0,off=0): # 足踏みの大行進
    for i in range(bars):
        b,rt,v=chords(s,i,off,HC,HB,part,b0,tr); f=rt+7 if rt<40 else rt-5
        for t,m in((0,rt),(1,f),(2,rt),(3,f)): s.note('tuba',I('tuba'),b+t,m,.6,.95); s.note('bass',I('bass'),b+t,m,.55,.8)
        for t in(.5,1.5,2.5,3.5): [s.note('stab',I('tpst'),b+t,m+(12 if m<60 else 0),.2,.75) for m in v[1:]]; [s.note('acc',I('acc'),b+t,m,.3,.7) for m in v]
        s.pat('kick',O('k2'),b,'X...X...X...X...',vel=.95); s.pat('snare',O('s1'),b,'..x...x...x.xxx.' if i%2 else '..x..gx...x..gx.',vel=.75); s.pat('snare',O('s1'),b+3,'xxXX',vel=.7) if i%8==7 else None
        if lvl>1:
            s.pat('perc',O('tamb'),b,'..x...x...x...x.',vel=.55,pn=.3)
            for m in v[1:]: s.note('str',I('vln'),b,m+12,3.9,.55,atk=.05)
            if i%4==1:
                for t,k in((1.5,1),(2,2),(2.5,3),(3,2)): s.note('pic',I('flst'),b+t,v[k%4]+24,.3,.7)
def tapza(s,b0,bars,part='A',mel=0,lvl=2,tr=0,off=0): # はねる大劇場
    for i in range(bars):
        b,rt,v=chords(s,i,off,UC,UB,part,b0,tr); r=rt-12 if rt>42 else rt; f=r+7
        for t,m,a in((0,r,.95),(1,f,.8),(2,r,.92),(3,f,.8),(3.667,f+2,.6)): s.note('cb',I('cbp'),b+t,m,.7,a); s.note('bass',I('bass'),b+t,m,.6,a*.8)
        for t,a in((0,.7),(1,.75),(1.667,.5),(2,.7),(3,.75),(3.667,.5)): s.hit('ride',O('rd1'),b+t,a,g=a*.5,dur=.9)
        for t,a in((0,.9),(1.667,.6),(2,.9)): s.hit('kick',O('k1'),b+t,a)
        for t in(1,3): s.hit('snare',O('s1'),b+t,.8)
        if i%4==3: [s.hit('snare',O('s1'),b+2+t/3,.45+.08*t) for t in range(1,6)]
        for t in(.667,1.667,2.667): [s.note('pno',I('piano'),b+t,m,.28,.75) for m in v]
        if lvl>1:
            for t,d in((0,.3),(.667,.8)) if i%2==0 else ((2,.25),(2.667,.25),(3,.5)):
                for m in v[1:]: s.note('brass',I('tpst') if d<.4 else I('tp'),b+t,m+(12 if m<62 else 0),d,.9)
                s.note('brass',I('tbst'),b+t,v[0],d,.9)
            for m in v[1:]: s.note('str',I('vln'),b,m+12,3.9,.42,atk=.06)
def mix7(s):
    t=s.t
    if 'kick' in t: t['kick']=comp(sat(bq(bq(t['kick'],'pk',60,1.1,5),'pk',3200,1,3),1.3),-14,4,.012,.09)
    if 'snare' in t: t['snare']=comp(bq(bq(t['snare'],'pk',200,1,3),'hs',5000,.7,2),-16,3.5,.009,.12)
    t['bass']=comp(sat(bq(t['bass'],'pk',75,.9,3)*1.3,1.6),-20,4)
L7=dict(bass=1.05,cb=.6,tuba=.6,cel=.6,stg=.5,kick=1.15,snare=.8,hat=.38,taiko=.7,kane=.24,brass=.62,sham=.6,gtr=.42,str=.42,stab=.45,acc=.35,pic=.35,perc=.28,ride=.45,pno=.6,lead=.6,lead2=.34,fx=.45)
S7=dict(bass=0,cb=.05,tuba=.08,cel=.1,stg=.18,kick=.02,snare=.12,hat=.05,taiko=.2,kane=.15,brass=.24,sham=.14,gtr=.08,str=.34,stab=.15,acc=.12,pic=.3,perc=.1,ride=.12,pno=.15,lead=.26,lead2=.25,fx=.3); D7=('kick',('bass','cel'),1.4)
FN=dict(dango=(dango,120),kingyo=(kingyo,126),hiyoko=(hiyoko,132),tapza=(tapza,108),kappa=(kappa,118))
