import sys; from themes4 import *; from render import out,lv
def s_kaba():
    s=Song(132,46); kaba(s,0,4,'A',mel=0,lvl=1,off=4); kaba(s,16,8,'A'); kaba(s,48,8,'B'); kaba(s,80,8,'A',mel=2); kaba(s,112,8,'B',mel=2); kaba(s,144,8,'A',mel=2,tr=2)
    for q in(48,80,112,144): crash(s,q,.25,'cr1')
    for j,m in enumerate((45,52,57,61,64,68,71,76)): s.note('gtr',I('nyl'),176+j*.08,m,7,.8); s.note('str',I('vln'),176,max(m,57)+(12 if m<60 else 0),6,.4,atk=.1)
    s.note('bass',I('cbp'),176,33,5,.9); s.note('lead2',I('vib'),176,83,5,.6); mixkaba(s); widen(s,['str']); out(master(auto(submix(s,LK,SK,1.6,pans=dict(gtr=-.2,rho=.3)),s,[(0,0),(16,-1),(48,-.6),(112,0),(144,.6)]),-15,hs=3),'kaba')
def s_maki():
    s=Song(112,38); s.pat('kick',O('k2'),0,'X.....x...x..x..'*3+'X...X...X.X.XXXX',vel=.95); s.pat('snare',O('rs2'),0,'....X.......X...'*3+'....X...X.X.XxXX',vel=.9); s.pat('hat',O('hl2'),0,'X.x.X.x.X.x.X.x.'*4,vel=.5)
    for t,m,d in[(b*4+t,m,d) for b in(2,3) for t,m,d in GA[b%2]]: s.note('bass',I('bass'),t,m,d,.95)
    reg(0,(55,59,62,64)); maki(s,16,8,'A',lvl=1); maki(s,48,8,'B'); maki(s,80,8,'A'); 
    for i in range(4): # ほぼ無音のブレイク。投げる音だけが目立つ
        b=112+i*4; reg(b,(55,59,62,64)); s.hit('kick',O('k2'),b,.95); s.pat('hat',O('hc2'),b,'x...x...x...x...',vel=.4); s.note('bass',I('bass'),b,28,.5,.95)
    cres(s,128,.5); maki(s,128,4,'B',tr=2); maki(s,144,0) if False else None
    for q in(16,48,80,128): crash(s,q,.5)
    for m in(30,42): s.note('bass',I('bass'),144,m,4,.95)
    for m in(57,61,64,66,73,78): s.note('brass',I('tp') if m>58 else I('tb'),144,m,2.5,.9)
    s.hit('kick',O('k2'),144,.98); s.hit('snare',O('rs2'),144,.95); crash(s,144,.8)
    mixmaki(s); widen(s,['clv']); out(master(auto(submix(s,LM,SM,1.3,duck=DM,pans=dict(clv=.35,gtr=-.25)),s,[(0,-.5),(16,-1.2),(48,-.4),(80,-.8),(112,0),(128,.8)]),-14,hs=2),'maki')
def s_yagi():
    s=Song(124,46); yagi(s,0,4,'A',drums=False,lvl=0,mel=0); s.pat('kick',O('k1'),8,'X...X...X...X...X...X...XXXXXXXX',vel=.9); yagi(s,16,8,'A',mel=0,lvl=1); yagi(s,48,8,'B'); yagi(s,80,8,'A',mel=2)
    yagi(s,112,4,'B',drums=False,lvl=0,mel=0); s.pat('snare',O('s1'),120,'x...x...x...x...x.x.x.x.xxxxXXXX',vel=.75); cres(s,128,.5); yagi(s,128,8,'B',tr=2); yagi(s,160,4,'B',tr=2,mel=1)
    for q in(16,48,80,128,160,176): crash(s,q,.45,'cr1')
    for m in(43,55,58,62,65,69,74): s.note('pno',I('piano'),176,m,5,.85)
    s.note('bass',I('bass'),176,31,4,.95); s.hit('kick',O('k1'),176,.98)
    mixyagi(s); widen(s,['str']); out(master(auto(submix(s,LG,SG,1.4,duck=DG),s,[(0,-1),(16,-1.2),(48,-.4),(112,-1),(128,.7)]),-14,hs=2),'yagi')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()['s_'+a]()
