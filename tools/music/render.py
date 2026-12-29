import sys; from themes import *
def stems(s,lv_):
    pass
def out(x,n):
    import json,os
    # 和音を書き出す（ゲームの打点の音程用）
    p='/home/claude/mus/ch.json'; J=json.load(open(p)) if os.path.exists(p) else {}; new=[list(c) for c in sorted(CHS)]
    if J.get(n)!=json.loads(json.dumps(new)): J[n]=new; json.dump(J,open(p,'w')); print('和音が変わった',n)
    CHS.clear()
    rep(x,n); sf.write(f'/home/claude/mus/{n}.wav',x,SR)
def s_kai():
    s=Song(116,42); b=0
    # intro 4
    kai(s,0,4,'A',mel=False,brass=False,lvl=.6,drums=False); s.pat('kick',O('k1'),0,'X.....x...X.....'*3+'X.....x.........',vel=.85); s.pat('hat',O('hc1'),0,'X.x.'*15+'....',vel=.5); s.pat('snare',O('s1'),14,'xxXXgxXX',vel=.85); crash(s,0,.4,'cr1')
    kai(s,16,8,'A'); crash(s,16,.5,'cr1'); kai(s,48,8,'B',brass=True,strs=True); crash(s,48,.45,'cr1')
    kai(s,80,8,'A',mel=2,strs=True,busy=2); crash(s,80,.5,'cr1')
    kai(s,112,4,'B',mel=False,brass=False,lvl=.6,drums=False); s.pat('perc',O('conh'),112,'x..x..x.x..x.xx.'*4,vel=.55,pn=-.4); s.pat('perc',O('shk'),112,'x.o.'*16,vel=.4); s.pat('snare',O('s1'),124,'g.g.x.x.xxxxXXXX',vel=.85); s.pat('kick',O('k1'),112,'X.......X.......'*4,vel=.8); cres(s,128)
    kai(s,128,8,'A',mel=2,strs=True,busy=2,four=True,tr=2); crash(s,128,.6,'cr1'); 
    for m in (58,65,69,72,77): s.note('keys',I('rhodes'),160,m,5,.7); s.note('str',I('vln'),160,m+(12 if m<65 else 0),5,.5)
    for m in (70,74,81): s.note('brass',I('tpst'),160,m,.4,.9)
    s.note('bass',I('bass'),160,34,5,.9); s.hit('kick',O('k1'),160,.95); crash(s,160,.6,'cr1')
    s.pat('perc',O('tamb'),128,'..x...x...x...x.'*8,vel=.6,pn=.35)
    mixfunk(s); widen(s,['gtr','str']); x=submix(s,dict(kick=1.25,snare=1.0,bass=1.35,hat=.42,perc=.4,gtr=.42,keys=.8,brass=.62,str=.42,lead=.64,lead2=.4,fx=.5),dict(kick=.01,bass=0,snare=.12,hat=.05,gtr=.08,keys=.16,brass=.22,str=.35,lead=.22,lead2=.3,fx=.3),1.3,duck=('kick',('bass','keys','str'),1.8),pans=dict(gtr=-.35,brass=.2))
    out(master(auto(x,s,[(0,-1),(16,-2),(48,-1.8),(80,-1),(112,-2),(128,.6)]),hs=2.5),'kai')
def s_mochi():
    s=Song(128,42)
    mochi(s,0,4,'A',drums=False); s.pat('taiko',O('taiko'),0,'X.....x.X..x..x.'*3+'X.X.X.X.XXXXXXXX',vel=.9); s.pat('kane',O('agh'),0,'x..xo.x.x..xo.xo'*4,vel=.35,pn=.4); s.pat('fx',O('trim'),12,'....x.x.x.xxXXXX',vel=.8); cres(s,16)
    mochi(s,16,8,'A'); crash(s,16); mochi(s,48,8,'B'); crash(s,48)
    mochi(s,80,4,'A',drums=False,sham=True); s.pat('taiko',O('taiko'),80,'X.x.x.X.x.x.X.x.'*3+'X.XxX.XxXXXXXXXX',vel=.95); s.pat('kick',O('k2'),80,'X...X...X...X...'*3,vel=.8); cres(s,96)
    mochi(s,96,8,'A'); crash(s,96); mochi(s,128,8,'B',tr=2); crash(s,128); s.pat('kane',O('tamb'),128,'..x...x...x...x.'*8,vel=.55)
    for m in (40,52): s.note('bass',I('bass'),160,m,3,.9)
    for m in (64,71,76,83): s.note('koto',I('koto'),160,m,4,.9); s.note('sham',I('sham'),160,m-12,2,.9)
    for m in (64,67,71,76): s.note('str',I('vlnsp'),160,m,.5,.9)
    s.hit('taiko',O('taiko'),160,.95); s.hit('kick',O('k2'),160,.95); crash(s,160); 
    mixmochi(s); widen(s,['koto','str']); x=submix(s,dict(kick=1.25,snare=1.05,bass=1.3,hat=.45,taiko=.85,kane=.3,sham=.8,koto=.6,str=.55,lead=.72,lead2=.5,pno=.5,fx=.6),dict(kick=.02,bass=0,snare=.1,hat=.05,taiko=.25,kane=.2,sham=.16,koto=.25,str=.3,lead=.25,lead2=.25,pno=.2,fx=.3),1.4,duck=('kick',('bass','str','pno'),1.8))
    out(master(auto(x,s,[(0,-1),(16,-2),(48,-1),(80,-1.5),(96,-1.5),(128,.8)]),hs=1,lowg=3),'mochi')
def s_whale():
    s=Song(108,56,3,4)
    whale(s,0,4,'A',lvl=0); whale(s,12,16,'A'); whale(s,60,16,'B',lvl=1,mel=True); whale(s,108,16,'A',lvl=2,harp=True); whale(s,156,2,'A',lvl=1)
    cres(s,108,.5); crash(s,108,.35); 
    for q,m in enumerate((38,50,57,62,66,69,74,78,81,86,90)): s.note('harp',I('harp'),162+q*.12,m,6,.6)
    for m in (50,57,62,66,69): s.note('str',I('vln') if m>55 else I('vlc'),162,m,5,.5,atk=.4,rel=1.2)
    s.note('pno',I('piano'),162,38,6,.6,rel=1)
    # 主旋律への合いの手: ソロ・バイオリン(最後の16小節)
    N=[(0,81,2.5),(3,78,2.5),(6,83,1.9),(8,81,.9),(9,76,2.6),(12,73,2.5),(15,76,2.5),(18,79,1.9),(20,78,.9),(21,74,2.6)]
    s.mel('lead',I('solo'),108,N,.62,0,atk=.05,rel=.4); s.mel('lead',I('solo'),132,[(a,m+(5 if i in(6,) else 0),d) for i,(a,m,d) in enumerate(N)],.7,0,atk=.05,rel=.4)
    mixwhale(s); widen(s,['str']); x=submix(s,dict(pno=1.15,cb=.95,str=.8,harp=.55,cel=.35,hn=.5,perc=.22,drm=.6,lead=.62,fx=.4),dict(pno=.28,cb=.06,str=.45,harp=.45,cel=.6,hn=.5,perc=.3,drm=.35,lead=.45,fx=.4),2.6)
    out(master(auto(x,s,[(0,0),(12,-2),(60,-1.5),(108,1.2)]),-15.5,hs=5,lowg=-1),'whale')
def s_hyaku():
    s=Song(86,38,4,4)
    hyaku(s,0,4,lvl=0); cres(s,16,.4); hyaku(s,16,8,1); hyaku(s,48,8,2); hyaku(s,80,4,0); cres(s,96,.6); hyaku(s,96,12,2,viol=True); crash(s,96,.4)
    s.mel('solo',I('solo'),128,[(0,79,1.4),(1.5,80,.5),(2,84,1.9),(4,82,1),(5,80,1),(6,79,1.9),(8,77,1.4),(9.5,78,.5),(10,82,1.9),(12,84,3.6)],.75,0,atk=.03)
    s.hit('bell',O('tub'),144,.8,g=.9,p=-7); s.hit('kick',O('k2'),144,.95); subn(s,144,41,5,1.,.5)
    for m in(41,53,56,60,66): s.note('pno',I('piano'),144,m,7,.6,rel=1)
    mixhyaku(s); widen(s,['trem']); x=submix(s,dict(kick=1.15,snare=1.0,sub=1.75,hat=.36,pno=.95,vlc=.6,trem=.36,bell=.5,stab=.6,solo=.58,fx=.4),dict(kick=.03,snare=.16,sub=0,hat=.08,pno=.3,vlc=.3,trem=.5,bell=.6,stab=.4,solo=.45,fx=.4),2.2,bright=3500)
    out(master(auto(x,s,[(0,3),(16,-2),(48,-1),(80,3),(96,.8)]),-14.8,hs=5),'hyaku')
def s_mix():
    s=Song(132,52,4,5); 
    s.pat('snare',O('s1'),0,'g.g.x.x.xxxxXXXX',vel=.85,ms=0); s.pat('taiko',O('taiko'),0,'X.......X.......X.......X.X.XXXX',vel=.9); cres(s,8)
    kai(s,8,8,'A',busy=2,four=True); crash(s,8,.5,'cr1')
    s.t={k:v for k,v in s.t.items()}
    f=mixfunk; parts=[]
    lf=dict(kick=1.25,snare=1.0,bass=1.35,hat=.42,perc=.4,gtr=.42,keys=.8,brass=.62,str=.42,lead=.64,lead2=.4,fx=.5,taiko=.7); sf_=dict(kick=.01,bass=0,snare=.12,hat=.05,gtr=.08,keys=.16,brass=.22,str=.35,lead=.22,lead2=.3,fx=.3,taiko=.25)
    f(s); widen(s,['gtr','str']); x=submix(s,lf,sf_,1.3,duck=('kick',('bass','keys','str'),1.8),pans=dict(gtr=-.35,brass=.2)); tot=lv(x)
    s=Song(132,52,4,5); mochi(s,40,8,'B'); crash(s,40); mixmochi(s); widen(s,['koto','str'])
    tot+=lv(submix(s,dict(kick=1.25,snare=1.05,bass=1.3,hat=.45,taiko=.85,kane=.3,koto=.6,str=.55,lead=.72,lead2=.5,pno=.5,fx=.6),dict(kick=.02,bass=0,snare=.1,hat=.05,taiko=.25,kane=.2,koto=.25,str=.3,lead=.25,lead2=.25,pno=.2,fx=.3),1.4,duck=('kick',('bass','str','pno'),1.8)))
    s=Song(132,52,4,5); whale(s,72,8,'A',lvl=2,bpb=4); 
    s.pat('drm',O('k2'),72,'X.....x.X.....x.'*8,vel=.7); s.pat('drm',O('s1'),72,'....X.......X...'*8,vel=.6,g=None); s.pat('perc',O('hc1'),72,'x.x.x.x.x.x.x.x.'*8,vel=.4); cres(s,72,.4)
    whale(s,184,4,'B',lvl=2,bpb=4,mel=True); s.pat('drm',O('k2'),184,'X.....x.X.....x.'*4,vel=.7); s.pat('drm',O('s1'),184,'....X.......X...'*3+'....X...XxXXXXXX',vel=.6); s.pat('perc',O('hc1'),184,'x.x.x.x.x.x.x.x.'*4,vel=.4)
    mixwhale(s); widen(s,['str']); tot+=lv(submix(s,dict(pno=1.15,cb=1.1,str=.8,harp=.55,cel=.35,hn=.5,perc=.3,drm=1.1,lead=.8,fx=.4),dict(pno=.25,cb=.04,str=.4,harp=.4,cel=.5,hn=.4,perc=.2,drm=.12,lead=.35,fx=.4),1.9))*.95
    s=Song(132,52,4,5); hyaku(s,104,8,2,viol=True); crash(s,104,.4); cres(s,136,.6)
    mixhyaku(s); widen(s,['trem']); tot+=lv(submix(s,dict(kick=1.15,snare=1.0,sub=1.75,hat=.36,pno=.95,vlc=.6,trem=.36,bell=.5,stab=.6,solo=.58,fx=.4),dict(kick=.03,snare=.16,sub=0,hat=.08,pno=.3,vlc=.3,trem=.5,bell=.6,stab=.4,solo=.45,fx=.4),1.8,bright=4000))
    s=Song(132,52,4,5); kai(s,136,4,'A',mel=2,strs=True,busy=2,four=True,tr=2); crash(s,136,.55,'cr1'); mixfunk(s); widen(s,['gtr','str']); tot+=lv(submix(s,dict(kick=1.25,snare=1.0,bass=1.35,hat=.42,perc=.4,gtr=.42,keys=.8,brass=.62,str=.42,lead=.64,lead2=.4,fx=.5),dict(kick=.01,bass=0,snare=.12,hat=.05,gtr=.08,keys=.16,brass=.22,str=.35,lead=.22,lead2=.3,fx=.3),1.3,duck=('kick',('bass','keys','str'),1.8)))
    s=Song(132,52,4,5); mochi(s,152,4,'B',tr=2); crash(s,152,.5); mixmochi(s); widen(s,['koto','str']); tot+=lv(submix(s,dict(kick=1.25,snare=1.05,bass=1.3,hat=.45,taiko=.85,kane=.3,koto=.6,str=.55,lead=.72,lead2=.5,pno=.5,fx=.6),dict(kick=.02,bass=0,snare=.1,hat=.05,taiko=.25,kane=.2,koto=.25,str=.3,lead=.25,lead2=.25,pno=.2,fx=.3),1.4,duck=('kick',('bass','str','pno'),1.8)))
    s=Song(132,52,4,5); hyaku(s,168,4,2); crash(s,168,.45); mixhyaku(s); widen(s,['trem']); tot+=lv(submix(s,dict(kick=1.15,snare=1.0,sub=1.75,hat=.36,pno=.95,vlc=.6,trem=.36,bell=.5,stab=.6,solo=.58,fx=.4),dict(kick=.03,snare=.16,sub=0,hat=.08,pno=.3,vlc=.3,trem=.5,bell=.6,stab=.4,solo=.45,fx=.4),1.6,bright=4000))
    s=Song(132,52,4,5)  # 結び
    for m in (38,50): s.note('pno',I('piano'),200,m,7,.8,rel=1)
    for q,m in enumerate((57,62,66,69,74,78,81,86)): s.note('harp',I('harp'),200+q*.25,m,6,.65)
    for m in (50,57,62,66,69,74): s.note('str',I('vln') if m>55 else I('vlc'),200,m,6,.6,atk=.02,rel=1.2)
    for m in (62,66,69,74): s.note('br',I('tp'),200,m,3,.7,rel=.3); s.note('br',I('tb'),200,m-12,3,.7,rel=.3)
    s.hit('drm',O('taiko'),200,.95); s.hit('drm',O('k2'),200,.95); crash(s,200,.8); s.hit('fx',O('gong'),200,.9,g=.8)
    tot+=lv(submix(s,dict(),dict(pno=.3,harp=.4,str=.4,br=.3,drm=.2,fx=.3),2.4),.8)
    out(master(tot),'mix')
def lv(x,g=1):
    e=(x.astype(np.float64)**2).mean(1)[::32]; k=np.concatenate([[0],np.cumsum(e)]); e=np.sqrt(np.maximum(0,k[2000:]-k[:-2000])/2000); r=np.sqrt((e[e>e.max()*.3]**2).mean()); return x/r*.12*g
if __name__=='__main__':
    for a in sys.argv[1:]: globals()['s_'+a]()
