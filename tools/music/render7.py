import sys; from themes7 import *; from render import out,lv
def full(n):
    f,bpm=FN[n]; s=Song(bpm,46); f(s,0,4,'A',lvl=1); f(s,16,8,'A',mel=1); f(s,48,8,'B'); f(s,80,8,'A',mel=1); f(s,112,8,'B',lvl=2); f(s,144,8,'A',tr=2)
    for q in(16,48,80,112,144): crash(s,q,.45 if q>16 else .3,'cr1')
    cres(s,48,.4); cres(s,144,.5); c=dict(dango=(38,(57,62,65,69,74)),kingyo=(43,(55,62,67,70,74)),hiyoko=(36,(55,60,64,67,72)),tapza=(34,(58,62,65,70,74)),kappa=(40,(56,59,64,68,71)))[n]
    s.note('bass',I('bass'),176,c[0]+2,4,.95); s.hit('kick',O('k2'),176,.98); s.hit('taiko',O('taiko'),176,.95); crash(s,176,.7)
    for m in c[1]: s.note('brass',I('tp') if m>58 else I('tb'),176,m+2,2.4,.9); s.note('str',I('vln'),176,max(m,57)+2,4,.6)
    mix7(s); widen(s,['str']); out(master(auto(submix(s,L7,S7,1.4,duck=D7,pans=dict(gtr=-.3,stab=.2)),s,[(0,-.5),(16,-1.2),(48,-.5),(80,-.9),(112,-.2),(144,.7)]),-14.5,hs=2),n)
def s_dango(): full('dango')
def s_kingyo(): full('kingyo')
def s_hiyoko(): full('hiyoko')
def s_tapza(): full('tapza')
def s_kappa(): full('kappa')
def s_mix5():
    N=54; B=116; mk=lambda:Song(B,N,4,6); tot=0; s=mk(); s.pat('snare',O('s1'),0,'g.g.x.x.xxxxXXXX',vel=.8); s.pat('taiko',O('taiko'),0,'X.....x.X.x.X.X.',vel=.9)
    tot=lv(submix(s,dict(snare=.7,taiko=1),dict(taiko=.2),1.4))*.0
    for n,p in dict(dango=[(4,8,'A',0),(132,4,'B',2)],kingyo=[(36,8,'A',0),(180,4,'B',2)],hiyoko=[(68,8,'A',0),(164,4,'B',2)],tapza=[(100,8,'A',0),(148,4,'B',2)]).items():
        s=mk()
        if n=='dango': s.pat('snare',O('s1'),0,'g.g.x.x.xxxxXXXX',vel=.8); s.pat('taiko',O('taiko'),0,'X.....x.X.x.X.X.',vel=.9)
        for b,k,pt,tr in p: FN[n][0](s,b,k,pt,tr=tr); crash(s,b,.5,'cr1')
        mix7(s); widen(s,['str']); tot=tot+lv(submix(s,L7,S7,1.4,duck=D7,pans=dict(gtr=-.3,stab=.2)))
    s=mk(); cres(s,200,.7); s.pat('b',O('taiko'),196,'x...x...x...xxXX',vel=.6); reg(196,(50,57,62,66,69))
    for q,m in enumerate((38,50,57,62,66,69,74,78,81,86)): s.note('harp',I('harp'),200+q*.18,m,7,.8)
    for m in(50,57,62,66,69,74): s.note('str',I('vln') if m>55 else I('vlc'),200,m,8,.6,atk=.02,rel=1)
    for m in(62,66,69,74,78): s.note('br',I('tp'),200,m,4,.8,rel=.3); s.note('br',I('tb'),200,m-12,4,.8,rel=.3)
    s.note('b2',I('tuba'),200,38,5,.95); s.hit('b2',O('taiko'),200,.95); s.hit('b2',O('k2'),200,.95); crash(s,200,.8)
    tot+=lv(submix(s,dict(b=.35,b2=1),dict(harp=.4,str=.4,br=.3,b2=.1,fx=.3),2.1),.8); out(master(tot),'mix5')
