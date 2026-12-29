import sys; from themes5 import *; from render import out,lv
def s_panda():
    s=Song(136,46); panda(s,0,4,'A',mel=0,lvl=1,off=4); panda(s,16,8,'A'); panda(s,48,8,'B'); panda(s,80,8,'A',mel=2); panda(s,112,8,'B',mel=2); panda(s,144,8,'A',mel=2,tr=2)
    cres(s,144,.35)
    for q in(48,80,112,144): crash(s,q,.28,'cr1')
    for j,m in enumerate((43,50,58,62,66,69,74,81)): s.note('gtr',I('nyl'),176+j*.07,m,6,.82); s.note('lead2',I('koto'),176+j*.07,m+(12 if m<62 else 0),5,.6)
    s.note('bass',I('cbp'),176,31,5,.92); s.hit('kick',O('k1'),176,.8); mixpanda(s); widen(s,['str']); out(master(auto(submix(s,LP,SP,1.5,pans=dict(gtr=-.2,rho=.3)),s,[(0,0),(16,-1),(48,-.5),(112,0),(144,.7)]),-14.5,hs=3),'panda')
if __name__=='__main__': s_panda()
