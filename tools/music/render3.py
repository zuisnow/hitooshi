import sys; from themes5 import *; from render import out,lv
YB_=[116]*4+[round(116+60*i/39,3) for i in range(40)]+[176]*4
MUTES=[(50,54),(66,70),(82,86),(90,94),(106,110),(114,126),(138,142)]
def s_sento():
    s=Song(84,34); sento(s,0,4,'A',mel=0,lvl=1,off=4); sento(s,16,8,'A'); sento(s,48,8,'B',mel=2)
    for i in range(4):
        b=80+i*4; rt,v=EA[i]; reg(b,v); [s.note('bass',I('bass'),b+t,m-12 if m>46 else m,d,.92) for t,m,d in((0,rt,.8),(1.5,v[1]-12,.4),(2,min(v[2]-12,55),.8),(3,rt,.4))]; s.hit('kick',O('k1'),b+2,.95); s.hit('snare',O('ss1'),b+2,.9); s.pat('hat',O('hc1'),b,'x...x...x...x.o.',vel=.45)
        [s.note('gtr',I('gst'),b+.5+(0 if i%2 else 2),m+12,.16,.8) for m in v]
    s.mel('lead',I('tps'),80,[(.5,76,.5),(8.5,79,.5),(12.5,80,.5)],.8); cres(s,96,.4); sento(s,96,8,'B',mel=2,tr=2); 
    for q in(16,48,96,128): crash(s,q,.4,'cr1')
    for m in(47,59,62,66,69): s.note('org',I('org'),128,m,3,.6); s.note('gtr',I('gtr'),128,m+(12 if m<55 else 0),4,.8,ms=(m-47)*1.5)
    s.note('bass',I('bass'),128,35,4,.95); s.hit('kick',O('k1'),128,.95)
    mixsento(s); widen(s,['org']); out(master(auto(submix(s,LE,SE,1.6,pans=dict(gtr=-.3,org=.25)),s,[(0,0),(16,-1.2),(48,-.5),(80,-.5),(96,.8)]),-14.5,hs=3),'sento')
def s_tokoro():
    s=Song(124,44); tokoro(s,0,4,'A',mel=0,lvl=1,off=4); tokoro(s,16,8,'A'); tokoro(s,48,8,'B'); tokoro(s,80,8,'A',mel=2)
    tokoro(s,112,4,'B',mel=0,lvl=1); s.mel('lead',I('solo'),112,[(0,79,3),(4,77,3),(8,76,3),(12,81,3)],.7,0,atk=.05); cres(s,128,.4); tokoro(s,128,8,'B',mel=2,tr=2)
    for q in(48,80,128): crash(s,q,.35,'cr1')
    for t in(0,1):
        for m in(52,59,64,67,71): s.note('str',I('vlnsp') if m>58 else I('vlcsp'),160+t,m,.3,.95); s.note('pno',I('piano'),160+t,m,.3,.85); s.note('lead',I('tacc'),160+t,m+12,.25,.8)
        s.note('cb',I('cbp'),160+t,40-12*t if False else 40,.5,.95); s.hit('kick',O('k1'),160+t,.8)
    mixtokoro(s); widen(s,['sus']); out(master(auto(submix(s,LO,SO,1.7,pans=dict(pno=-.2)),s,[(0,0),(16,-1),(48,-.6),(80,-.4),(112,-1.2),(128,.8)]),-14.5,hs=3),'tokoro')
def s_yuki():
    s=Song(YB_,48); yuki(s,0,4,'A',mel=0,lvl=1,off=4); yuki(s,16,8,'A'); yuki(s,48,8,'B'); yuki(s,80,8,'A',mel=2); yuki(s,112,8,'B',mel=2); yuki(s,144,8,'A',mel=2,tr=2)
    for q in(16,48,80,112,144,176): crash(s,q,.4,'cr1')
    for m in(57,61,64,69,73,76): s.note('acc',I('acc'),176,m,2.5,.85); s.note('lead',I('tp'),176,m+12,2,.7) if m>60 else None
    s.note('tuba',I('tuba'),176,33,2,.95); s.hit('kick',O('k1'),176,.95); s.hit('snare',O('s1'),176,.9)
    mixyuki(s); out(master(auto(submix(s,LY,SY,1.3,pans=dict(pz=.25)),s,[(0,0),(16,-1.6),(48,-1.2),(80,-.8),(112,-.3),(144,.6)]),-14.5,hs=2),'yuki')
def s_bijutsu():
    s=Song(104,42); bijutsu(s,0,4,'A',lvl=0); bijutsu(s,16,8,'A',lvl=1); bijutsu(s,48,8,'B',lvl=2); bijutsu(s,80,8,'A',lvl=2); bijutsu(s,112,10,'B',lvl=2)
    for q in(54,70,86,94,110,126,142): s.note('pno',I('piano'),q,33 if q!=142 else 38,4,.85,rel=.6); crash(s,q,.35,'cr1'); s.hit('kick',O('k1'),q,.9)
    for m in(33,45,52,59,61,64,68,71,76): s.note('pno',I('piano'),152,m,8,.7,rel=1); s.note('str',I('vln') if m>56 else I('vlc'),152,max(m,40),7,.5,atk=.1,rel=1) if m>40 else None
    mixbiju(s); widen(s,['str']); x=mute(submix(s,LB,SB_,2.0),s,MUTES); out(master(auto(x,s,[(0,1),(16,-1),(48,-.6),(80,0),(112,.6)]),-15,hs=4),'bijutsu')
def s_mix3():
    N=54; mk=lambda:Song(128,N,4,6)
    s=mk(); s.pat('snare',O('s1'),0,'..x.x.xxxxxxXXXX',vel=.8); s.pat('kick',O('k1'),0,'X...X...X.X.XXXX',vel=.8); sento(s,4,8,'A',mel=2); crash(s,4,.4,'cr1'); mixsento(s); tot=lv(submix(s,LE,SE,1.4,pans=dict(gtr=-.3,org=.25)))
    s=mk(); tokoro(s,36,8,'B',mel=2); crash(s,36,.4,'cr1'); tokoro(s,180,4,'A',mel=2,tr=2); crash(s,180,.5,'cr1'); mixtokoro(s); widen(s,['sus']); tot+=lv(submix(s,LO,SO,1.5,pans=dict(pno=-.2)))
    s=mk(); yuki(s,68,8,'A',mel=2); crash(s,68,.4,'cr1'); yuki(s,164,4,'B',mel=2,tr=2); crash(s,164,.5,'cr1'); mixyuki(s); tot+=lv(submix(s,LY,SY,1.3))
    s=mk(); bijutsu(s,100,8,'B',lvl=2); crash(s,100,.35,'cr1'); [crash(s,q,.35,'cr1') for q in(114,130)]; mixbiju(s); widen(s,['str']); tot+=lv(mute(submix(s,LB,SB_,1.8),s,[(110,114),(126,130)]))*1.05
    s=mk(); sento(s,132,4,'B',mel=2,tr=2); crash(s,132,.4,'cr1'); mixsento(s); widen(s,['org']); tot+=lv(submix(s,LE,SE,1.4,pans=dict(gtr=-.3,org=.25)))
    s=mk(); bijutsu(s,148,4,'B',lvl=2); crash(s,148,.35,'cr1'); crash(s,162,.35,'cr1'); mixbiju(s); widen(s,['str']); tot+=lv(mute(submix(s,LB,SB_,1.8),s,[(158,162)]))*1.05
    s=mk(); cres(s,200,.7); s.pat('b',O('slb'),196,'x.x.x.x.xxxxXXXX',vel=.6); reg(196,(52,59,64,67,71))
    for q,m in enumerate((40,52,59,64,68,71,76,80,83,88)): s.note('harp',I('harp'),200+q*.2,m,7,.7)
    for m in(52,59,64,68,71,76): s.note('str',I('vln') if m>55 else I('vlc'),200,m,8,.6,atk=.02,rel=1)
    for m in(64,68,71,76,80): s.note('br',I('tp'),200,m,4,.8,rel=.3); s.note('br',I('acc'),200,m,4,.6)
    s.note('b2',I('tuba'),200,40,5,.95); s.hit('b2',O('taiko'),200,.95); crash(s,200,.8)
    tot+=lv(submix(s,dict(b=.3,b2=1),dict(harp=.4,str=.4,br=.3,b2=.1,fx=.3),2.1),.8); out(master(tot),'mix3')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()['s_'+a]()
