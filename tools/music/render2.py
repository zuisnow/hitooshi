import sys; from themes5 import *; from render import out,lv
def s_tako():
    s=Song(152,46); b=0
    s.pat('ride',O('rd1'),0,'x...x..ox...x..o'*2,vel=.6) if False else None
    tako(s,0,4,'A',mel=0,off=4,lvl=0); tako(s,16,8,'A'); tako(s,48,8,'A',brass=True); tako(s,80,8,'B',mel=2); tako(s,112,8,'A',brass=True); tako(s,144,8,'A',mel=2,brass=True,tr=2); crash(s,16,.35,'cr1'); crash(s,80,.35,'cr1'); crash(s,144,.5,'cr1')
    for t,c in((0,(60,64,67,69)),(1.667,(60,64,67,69)),(4,(57,60,64,66,71))):
        for m in c: s.note('pno',I('piano'),176+t,m,.4 if t<4 else 4,.8); s.note('brass',I('tpst') if t<4 else I('tp'),176+t,m+(12 if m<62 else 0),.3 if t<4 else 3,.8)
        s.note('cb',I('cbp'),176+t,45 if t<4 else 33,.5 if t<4 else 4,.9); s.hit('kick',O('k1'),176+t,.8); s.hit('snare',O('s1'),176+t,.7)
    crash(s,180,.6,'cr1'); s.pat('snare',O('s1'),178,'....xxXX',vel=.6)
    mixtako(s); widen(s,['pno']); out(master(auto(submix(s,LT,ST,1.5,pans=dict(pno=-.25,brass=.25,ride=.2)),s,[(0,0),(16,-1.5),(80,-1),(112,-.8),(144,.8)]),-14.5,hs=2.5),'tako')
def s_ashika():
    s=Song(116,44)
    samba(s,0,4,'A',mel=0,lvl=1); samba(s,16,8,'A'); samba(s,48,8,'B'); samba(s,80,8,'A',mel=2); s.pat('surdo',O('t2'),112,'x...X...x...X..o'*4,vel=.85); s.pat('ago',O('agh'),112,'x...x.x...x...x...x.x...x.x.x...'*2,vel=.45,pn=.4); s.pat('ago',O('agl'),112,'..x....x.x..x...x....xx....x..x.'*2,vel=.45,pn=.4); s.pat('perc',O('shk'),112,'X.o.'*16,vel=.4); s.pat('tmb',O('ss1'),112,'x.x.xx.x.x.xx.x..x.x.xx.x.x.x.xx'*2,vel=.55,p=5,pn=-.35); s.pat('snare',O('s1'),124,'x.xxX.XXxxxxXXXX',vel=.8); s.pat('kick',O('k1'),112,'x..xx..xx..xx..x'*4,vel=.6)
    samba(s,128,8,'B',mel=2,tr=2); samba(s,160,2,'A',mel=0,tr=2,off=0)
    for m in (54,57,61,64,69,73): s.note('gtr',I('nyl'),168,m,5,.9,ms=(m-54)*1.6); s.note('str',I('vln'),168,max(m,58)+(12 if m<62 else 0),4,.5)
    for m in(69,73,76,78): s.note('brass',I('tp'),168,m,2.5,.8)
    s.note('bass',I('bass'),168,38,4,.9); s.hit('surdo',O('t2'),168,.95); crash(s,16,.35,'cr1'); crash(s,48,.35,'cr1'); crash(s,80,.4,'cr1'); crash(s,128,.5,'cr1'); crash(s,168,.6,'cr1'); cres(s,128,.4)
    mixsamba(s); widen(s,['str']); out(master(auto(submix(s,LS,SS,1.3,duck=('surdo',('bass',),1.4),pans=dict(gtr=-.2,brass=.25)),s,[(0,0),(16,-1.5),(80,-.6),(112,-1),(128,.6)]),-14.5,hs=2),'ashika')
def s_clock():
    s=Song(264,54,7,8)
    clock(s,0,4,'A',mel=0,lvl=0); clock(s,28,8,'A',lvl=1); clock(s,84,8,'B',mel=1); clock(s,140,8,'A',mel=2); clock(s,196,8,'R',grp='R',mel=1); clock(s,252,8,'B',mel=2); clock(s,308,8,'A',mel=2,tr=2); crash(s,84,.35); crash(s,140,.35); crash(s,196,.35); crash(s,252,.4); crash(s,308,.5); cres(s,308,.4); cres(s,84,.3)
    clock(s,364,1,'A',mel=0,tr=2,lvl=1)
    for q,m in enumerate((47,54,59,62,66,71,74,78,83)): s.note('harp',I('harp'),371+q*.4,m,12,.7)
    for m in(47,59,62,66,71): s.note('str',I('vln') if m>55 else I('vlc'),371,m,9,.55,atk=.01,rel=.8)
    s.note('cb',I('cbp'),371,35,8,.9); s.hit('drm',O('k2'),371,.9); s.hit('bell',O('tub'),371,.8,p=-1); s.note('lead2',I('glock'),371,95,6,.6); crash(s,371,.4)
    mixclock(s); widen(s,['str','pz']); out(master(auto(submix(s,LC,SC,1.9),s,[(0,1),(28,-1),(84,-1),(140,-.5),(308,.8)]),-15,hs=2.5),'clock')
def s_jizo():
    s=Song(164,50)
    jizo(s,0,4,'A',lvl=0,fill=False); jizo(s,16,8,'A'); jizo(s,48,8,'B'); jizo(s,80,8,'A')
    s.pat('kick',O('t2'),112,'X.xxX.xxX.xxX.xx'*4,vel=.8); s.pat('snare',O('s2'),112,'....x.......x...'*3+'xxXxxxXxxxXxXXXX',vel=.8)
    for i,(m) in enumerate((52,53,56,57)): 
        for q in range(16): s.note('lead',I('gtr'),112+i*4+q*.25,m,.24,.6+.015*q,rel=.03)
    for i in range(16): s.note('bass',I('bass'),112+i,40,.5,.8)
    cres(s,128,.5); jizo(s,128,8,'B',mel=1); jizo(s,160,8,'A',tr=2); 
    for k,(q) in enumerate((16,48,80,128,160,192)): crash(s,q,.5)
    for m in(42,54,61,66,70,73): s.note('lead',I('gtr'),192,m,6,.95,ms=(m-42)*1.2)
    s.note('bass',I('bass'),192,42,5,.95); s.hit('kick',O('k2'),192,.95); s.hit('snare',O('s2'),192,.95)
    for m in(66,70,73): s.note('hn',I('tp'),192,m,2,.8)
    mixjizo(s); widen(s,['rg','arp']); out(master(auto(submix(s,LJ,SJ,1.5,duck=DK,pans=dict(rg=-.35,arp=.3)),s,[(0,0),(16,-1.4),(48,-1.2),(80,-.8),(112,-1.5),(128,-.4),(160,.8)]),-14.5,hs=1.5,lowg=1),'jizo')
def s_mix2():
    B,N=132,54; mk=lambda:Song(B,N,4,6); tot=0
    s=mk(); s.pat('taiko',O('taiko'),0,'X.....x.X.x.X.XX',vel=.9); s.pat('snare',O('s1'),0,'........x.xxXXXX',vel=.8); 
    tot=lv(submix(s,dict(taiko=1,snare=.7),dict(taiko=.2),1.4))*0+0
    s=mk(); s.pat('snare',O('s1'),0,'........x.xxXXXX',vel=.8); s.pat('kick',O('k1'),0,'X.......X...X...',vel=.8); tako(s,4,8,'A',mel=2,brass=True); crash(s,4,.4,'cr1'); mixtako(s); widen(s,['pno']); tot=lv(submix(s,LT,ST,1.5,pans=dict(pno=-.25,brass=.25)))
    s=mk(); samba(s,36,8,'B',mel=2); crash(s,36,.4,'cr1'); mixsamba(s); widen(s,['str']); tot+=lv(submix(s,LS,SS,1.3,pans=dict(gtr=-.2,brass=.25)))
    s=mk(); clock(s,68,8,'A',mel=2,u=.5); crash(s,68,.35); mixclock(s); widen(s,['str','pz']); tot+=lv(submix(s,LC,SC,1.7))
    s=mk(); jizo(s,96,8,'A'); crash(s,96,.5); mixjizo(s); widen(s,['rg','arp']); tot+=lv(submix(s,LJ,SJ,1.4,duck=DK,pans=dict(rg=-.35,arp=.3)))
    s=mk(); tako(s,128,4,'B',mel=2,brass=True,tr=2); crash(s,128,.45,'cr1'); mixtako(s); widen(s,['pno']); tot+=lv(submix(s,LT,ST,1.5,pans=dict(pno=-.25,brass=.25)))
    s=mk(); clock(s,144,4,'B',mel=2,u=.5,tr=2); crash(s,144,.4); s.pat('drm',O('s1'),158,'xxXxXXXX',vel=.8); mixclock(s); widen(s,['str','pz']); tot+=lv(submix(s,LC,SC,1.7))
    s=mk(); samba(s,160,4,'B',mel=2,tr=2); crash(s,160,.5,'cr1'); mixsamba(s); widen(s,['str']); tot+=lv(submix(s,LS,SS,1.3,pans=dict(gtr=-.2,brass=.25)))
    s=mk(); jizo(s,176,6,'B',tr=2); crash(s,176,.5); mixjizo(s); widen(s,['rg','arp']); tot+=lv(submix(s,LJ,SJ,1.4,duck=DK,pans=dict(rg=-.35,arp=.3)))*1.05
    s=mk(); cres(s,200,.7)
    for q,m in enumerate((38,50,57,62,66,69,74,78,81,86)): s.note('harp',I('harp'),200+q*.25,m,7,.7); s.note('koto',I('koto'),200+q*.25,max(m,55),5,.7)
    for m in(50,57,62,66,69,74): s.note('str',I('vln') if m>55 else I('vlc'),200,m,8,.6,atk=.02,rel=1)
    for m in(62,66,69,74,78): s.note('br',I('tp'),200,m,4,.8,rel=.3)
    for m in(38,50,57): s.note('br',I('tb'),200,m,4,.8,rel=.3)
    s.hit('drm',O('taiko'),200,.95); s.hit('drm',O('k2'),200,.95); crash(s,200,.8); s.note('b',I('bass'),200,38,7,.9)
    tot+=lv(submix(s,dict(),dict(harp=.4,koto=.3,str=.4,br=.3,drm=.2,fx=.3),2.2),.8)
    out(master(tot),'mix2')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()['s_'+a]()
