# リミックス: ワールドごとに1つの曲。調もサビも楽器も最初から最後まで同じで、ノリだけが場面の拍に寄る
import sys,re,json; from hook import *; import hook
SC={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10)}
def crd(x):
    m=re.match(r'([A-G])([#b]?)(m7|m|7|)$',x); r=(dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[m[1]]+{'#':1,'b':-1,'':0}[m[2]])%12; pc=[(r+q)%12 for q in SC[m[3]]]; v=[n for n in range(55,69) if n%12 in pc]; return r,pc,v
def mm(t): # 「拍,高さ」を小節ごとに。次の音まで伸ばす
    o=[]
    for i,b in enumerate(t.split('|')): o+=[(i*4+float(a),int(p)) for a,p in (q.split(',') for q in b.split())]
    L=4*len(t.split('|')); return [(a,min(2.6,(o[i+1][0] if i+1<len(o) else L)-a)*.93,p) for i,(a,p) in enumerate(o)],L
SONG=dict(
 mix4=dict(bpm=128,A='G D Em Bm C G Am D',B='Em Bm C G Am Em F D',C='C D Bm Em Am D G G7',
  mA='0,74 .5,74 1,79 1.5,78 2.5,74|.5,74 1,78 1.5,81 3,78|0,79 .5,78 1,76 1.5,71 2.5,76|0,78 1,74 2,71 3,74',mB='0,83 2,81 3,79|0,78 2.5,74|0,76 1.5,79 3,84|0,83 3,81',
  mC='0,79 .5,79 1,83 2,81 2.5,79 3.5,76|.5,78 1,81 1.5,81 2.5,78 3,74|0,78 .5,78 1,83 2,81 2.5,78 3.5,74|0,76 1.5,79 2,83|0,84 .5,84 1,83 1.5,81 2.5,79 3,76|0,78 .5,79 1,81 2,84 3,86|0,83 1.5,81 2,79 3.5,74|.5,74 1,76 1.5,79 2.5,81 3,83',
  lead=('fl','sham'),comp='gst',key='rhodes',riff='sham',col='taiko',end='A'),
 mix2=dict(bpm=132,A='Bm G A D Bm G Em A',B='G A F#m Bm Em F#m G A',C='D A Bm F#m G D Em A',
  mA='.5,71 1,74 1.5,78 3,76|0,74 1.5,71 2,74|.5,73 1,76 1.5,81 3,79|0,78 1.5,74 2,69',mB='0,86 1,83 2,79|0,81 1,76 2,73 3,76|0,81 2,78 3,73|0,74 1,78 2,83',
  mC='0,74 .5,76 1,78 2,81 3,78|0,76 1.5,73 2,76 3,81|0,78 .5,81 1,83 2,86 3,83|0,81 1.5,78 2,73 3,76|0,79 .5,81 1,83 2,86 3.5,83|0,81 1,78 2,74 3,78|0,79 .5,79 1,83 1.5,81 2.5,79 3,78|0,76 1,81 2,85 3,88',
  lead=('fl','vib'),comp='gst',key='piano',riff='mar',col='conga',end='E'),
 mix3=dict(bpm=128,A='Em C D Bm Em C Am B7',B='Am Bm C D Am Bm C B7',C='Am D G C Am B7 Em E7',
  mA='0,76 .75,76 1.5,79 2,76 3,74|0,76 1.5,72 2,67|0,74 .75,74 1.5,78 2,81 3,78|0,74 1.5,71 2,66',mB='0,81 3,83|0,83 2,78|0,79 3,81|0,81 2,86',
  mC='0,84 .5,83 1,84 1.5,83 2,81 3,76|0,81 1.5,78 2,74|0,83 .5,81 1,83 1.5,81 2,79 3,74|0,79 1.5,76 2,72|0,76 .5,79 1,81 2,84 3,83|0,81 .5,78 1,75 2,78 3,83|0,79 1,78 2,76|.5,76 1,80 1.5,83 2.5,86 3,88',
  lead=('sax','vib'),comp='gst',key='rhodes',riff='gst',col='slb',end='F#'),
 mix5=dict(bpm=116,A='F Bb F C Dm Bb Gm C',B='Dm Am Bb F Gm Am Bb C',C='Bb C Am Dm Gm C F F7',
  mA='0,72 .5,77 1,77 1.5,79 2,81 3,77|0,82 1,81 2,77|0,72 .5,77 1,77 1.5,79 2,81 3,84|0,79 1,76 2,72',mB='0,81 1,79 2,77 3,74|0,76 2,72|0,74 1,77 2,82 3,81|0,81 2,77',
  mC='0,82 .5,81 1,82 2,86 3,82|0,84 1.5,82 2,79|0,81 .5,79 1,81 2,84 3,81|0,81 1.5,77 2,74|0,79 .5,77 1,79 2,82 3,86|0,84 .5,82 1,79 2,76 3,79|0,77 1,81 2,84|.5,84 1,87 1.5,84 2.5,81 3,77',
  lead=('tp','fl'),comp='gst',key='piano',riff='tpst',col='tamb',end='G'),
 mix=dict(bpm=132,A='Cm Ab Bb Eb Cm Ab Fm G7',B='Fm G7 Cm Cm Ab Bb Eb G7',C='Ab Bb Cm Eb Ab Bb G7 Cm',
  mA='0,67 .5,72 1,75 1.5,74 2.5,72 3,70|0,72 1.5,68 2,75|0,74 .5,70 1,74 1.5,77 3,74|0,75 2,70',mB='0,80 2,77 3,80|0,79 2,74|0,75 1,79 2,84|0,82 2,79',
  mC='0,72 .5,75 1,80 1.5,79 2,77 3,75|0,77 1.5,74 2,70 3,74|0,75 .5,77 1,79 2,84 3,82|0,79 1.5,75 2,82|0,84 .5,84 1,82 1.5,80 2.5,79 3,75|0,77 .5,79 1,82 2,86 3,84|0,83 1,79 2,77 3,74|0,75 1.5,74 2,72',
  lead=('vln','koto'),comp='vlcsp',key='piano',riff='koto',col='taiko',end='D'))
# (始まり, 終わり, 部分, ノリ)
FORM=dict(
 mix4=[(4,36,'A','st'),(36,68,'C','st'),(68,100,'A','st'),(100,132,'B','off'),(132,148,'C','st'),(148,164,'C','off'),(164,180,'C','st'),(180,196,'C','st')],
 mix2=[(4,36,'A','tri'),(36,68,'C','st'),(68,96,'A','st'),(96,100,'A','half'),(100,128,'B','st'),(128,132,'B','tri'),(132,144,'C','tri'),(144,160,'C','st'),(160,176,'C','st'),(176,196,'C','st')],
 mix3=[(4,36,'A','off'),(36,68,'C','tri'),(68,100,'A','st'),(100,132,'B','half'),(132,148,'C','off'),(148,164,'C','half'),(164,180,'C','st'),(180,196,'C','tri')],
 mix5=[(4,36,'A','st'),(36,68,'C','st'),(68,100,'A','st'),(100,132,'B','tri'),(132,148,'C','st'),(148,164,'C','tri'),(164,180,'C','st'),(180,196,'C','st')],
 mix=[(8,40,'A','st'),(40,72,'C','st'),(72,104,'A','half'),(104,136,'B','half'),(136,152,'C','st'),(152,168,'C','st'),(168,184,'C','st'),(184,196,'C','half')])
QUIET=dict(mix3=[(110,114),(126,130),(158,162)])
HT=json.load(open('/home/claude/mus/hits.json'))
def swing(t):
    b=np.floor(t+1e-6); f=t-b; return b+{.25:1/3,.5:2/3,.75:2/3}.get(round(float(f),2),f)
def song(n):
    g=SONG[n]; F=[tuple(q)+(None,)*(5-len(q)) for q in FORM[n]]; E=g.get('E',200); brk=g.get('brk',4); s=Song(g['bpm'],E//4+4,4,6); CHS.clear(); z0=F[0][0]; fin=g.get('fin') or next(q[0] for q in F if q[0]>=132 and q[2]=='C'); anch={}
    for a,b,p,f,t_ in F: # 同じ部分が続くあいだは、小節の数えを引き継ぐ
        k=(p,a>=fin if t_ is None else t_); prev=[q for q in anch if q==k and anch[q][1]==a]; anch_=anch[k][0] if prev else a; anch[k]=(anch_,b)
        for bar in range((b-a)//4): BAR.append((a+bar*4,p,f,(a-anch_)//4+bar,(2 if a>=fin else 0) if t_ is None else t_,a,b))
    M_={k:mm(g['m'+k]) for k in 'ABC'}; L0,L1=I(g['lead'][0]),I(g['lead'][1]); cmp_=I(g['comp']); ky=I(g['key']); H={}
    # 出だし: 太鼓の呼びこみと、サビの頭だけの予告
    r0,_,v0=crd(g['C'].split()[0]); 
    if z0>=4:
        for q in range(z0-4,z0): s.hit('snare',O('s1'),q,.6); [s.hit('snare',O('s1'),q+k*.25,.3+.12*(q-z0+4)+.05*k) for k in(1,2,3)]
        s.pat('low',O('taiko'),z0-4,'X.....x.X.x.X.X.',vel=.8); cres(s,z0,.35)
    band(s,n,g,BAR,M_,L0,L1,cmp_,ky,H,z0,fin,C_=None)
    ending(s,n,g,H,E,brk,F,fin)
def band(s,n,g,BAR,M_,L0,L1,cmp_,ky,H,z0,fin,C_=None,lite=False):
    for b,p,f,i,tr,a,e in BAR:
        C=[crd(x) for x in g['A' if p=='I' else p].split()]; r,pc,v=C[i%8]; nr=C[(i+1)%8][0]; pc=[(x+tr)%12 for x in pc]; v=[x+tr for x in v]; r=(r+tr)%12+(36 if (r+tr)%12<7 else 24)+0; r=r if r>=31 else r+12; H[b]=(pc,v); reg(b,v)
        first=b==a; last=b+4>=e; full=p=='C' and not lite; big=b>=fin; tri=f=='tri'; fifth=r+7 if (r+7-0)%12 in pc else r+12; g_=1. if full else .85
        # 低音
        if f=='st': BL=[(0,r,.45),(.75,r,.2),(1.5,r+12,.3),(2,r,.45),(2.5,r+12,.25),(3,fifth,.4),(3.5,r+12 if not last else fifth,.35)]
        elif tri: BL=[(0,r,.6),(2/3,r,.25),(1,r+12,.55),(5/3,fifth,.25),(2,r,.6),(8/3,r+12,.25),(3,fifth,.55),(11/3,r+12,.25)]
        elif f=='off': BL=[q for k in range(4) for q in((k,r,.4),(k+.5,r+12,.35))]
        else: BL=[(0,r,1.4),(1.5,r,.4),(2,fifth,1.2),(3.5,r+12,.4)]
        for t,m,d in BL: s.note('bass',I('bass'),b+t,m,d,.95); 
        if full: s.note('sub',FAT,b,r,3.8,.8,g=.5,rel=.1)
        # 太鼓: 同じ2台を、ノリに合わせて叩き分ける
        K=g.get('K',{}).get(f) or {'st':'X.....x.X.x.....','off':'X...X...X...X...','half':'X.....x...x.....','tri':'X....xX....x'}[f]; N=g.get('N',{}).get(f) or {'st':'....X..g....X..g','off':'....X.......X...','half':'........X......g','tri':'...X..g..X.g'}[f]; h={'st':'X.x.X.x.X.x.X.x.','off':'..X...X...X...X.','half':'x...x...x...x...','tri':'X.xX.xX.xX.x'}[f]; sp=1/3 if tri else .25
        s.pat('kick',O('k1'),b,K,step=sp,vel=.97,hum=.5); s.pat('hat',O('ho1' if f=='off' else 'hc1'),b,h,step=sp,vel=.5,dur=.13 if f=='off' else None)
        s.pat('snare',O('s1'),b,N if not last else (N[:8]+('XXXXXXXX' if big else 'x.xxXxXX') if not tri else N[:6]+'XxXXXX'),step=sp,vel=.9)
        if full: s.pat('low',O('k2'),b,'X.......X.......',vel=.8); s.pat('low',O('taiko'),b,'X...............' if i%2==0 else 'X.........X.X...',vel=.85) if not tri else s.hit('low',O('taiko'),b,.85)
        if full or f=='off': [s.hit('clap',CLAP,b+t,.9,hum=0) for t in((1,3) if f!='half' else(2,))]
        if g['col']=='conga': s.pat('perc',O('conh'),b,'..x..x.x..x..xx.' if not tri else '..x.xx..x.xx',step=sp,vel=.5,pn=.35)
        elif g['col']=='slb': s.pat('perc',O('slb'),b,'x.x.x.x.x.x.x.x.' if not tri else 'x.xx.xx.xx.x',step=sp,vel=.42,pn=.3)
        elif g['col']=='taiko': s.pat('perc',O('taiko'),b,'X.....x...x.X...' if not tri else 'X....xX.x...',step=sp,vel=.55)
        else: s.pat('perc',O('tamb'),b,'x.x.X.x.x.x.X.x.' if not tri else 'x.xX.xx.xX.x',step=sp,vel=.42,pn=.3)
        if first: crash(s,b,.6 if full else .42,'cr1')
        # 刻みと鍵盤
        ct={'st':(.5,1.25,1.5,2.5,3.25,3.5),'off':(.5,1.5,2.5,3.5),'tri':(2/3,1+2/3,2+2/3,3+2/3),'half':(1,3)}[f]
        if g['comp']=='vlcsp': ct=tuple(np.arange(0,4,.5)) if f!='tri' else ct
        for t in ct:
            for k,m in enumerate(v[-3:] if g['comp']!='vlcsp' else [r+12,r+19 if fifth==r+7 else r+24]): s.note('comp',cmp_,b+t,m,.16,.8,ms=k*2)
        for t,d in {'st':((0,1.3),(1.5,.9),(2.5,1.3)),'off':((.5,.4),(1.5,.4),(2.5,.4),(3.5,.4)),'tri':((0,.6),(5/3,1.),(3,.9)),'half':((0,3.8),)}[f]:
            for m in v[-4:]: s.note('key',ky,b+t,m,d,.7)
        # 弦の幕は曲全体でつながる
        for m in v[-3:]: s.note('str',I('vln'),b,m+12 if m<62 else m,3.95,.55 if not full else .75,atk=.05)
        if full or p=='B': s.note('str',I('vlc'),b,r+12 if r+12>=36 else r+24,3.95,.7,atk=.04)
        if full: [s.note('pad',LEAD,b,m,3.9,.6,g=.14) for m in v[-3:]]
        if g['col']=='choir' and(full or p=='B'): [s.note('choir',I('choir'),b,m+12 if m<62 else m,3.9,.7) for m in v[-3:]]
        if full and i%4==3 and f!='half': s.hit('hey',HEY,b+3,.9,hum=0,g=.8); s.hit('hey',HEY,b+(3.5 if not tri else 11/3),.9,hum=0,g=.65)
        # 旋律: 高さは和音に吸いつき、はねる場面では、はねて歌う
        if p=='I' or lite: continue
        ms,L=M_[p]; o=i*4%L; allm=sorted({x for q in(i,i+1,i-1) for x in [(y+tr)%12 for y in C[q%8][1]]})
        for t,d,pp in ms:
            if not o<=t<o+4: continue
            q=swing(t-o) if tri else t-o; m=snap(pp+tr,pc if d>=.7 or abs(t%2)<.01 else sorted(set(allm)|{(pp+tr)%12})); T_=b+q
            if any(x-.6<T_<y for x,y in QUIET.get(n,[])): continue
            if p=='A':
                s.note('lead',L0,T_,m,d,.9,atk=.01); s.note('lead',L1,T_,m,d,.75)
                if a>z0: s.note('lead',LEAD,T_,m-12,d,.7,g=.22)
            elif p=='B': s.note('lead',I('vln'),T_,m,d,.9,atk=.03); s.note('lead',I('hn'),T_,m-12,d,.85); s.note('lead',L1,T_,m,d,.7)
            else:
                s.note('syn',LEAD,T_,m,d,.8,g=.5,rel=.08); s.note('syn',LEAD,T_,m-12,d,.8,g=.5,rel=.08); mt=m if m<=84 else m-12
                s.note('lead',I('tp' if d>.4 else 'tpst'),T_,mt,d,.95); s.note('lead',I('vln' if d>.4 else 'vlnsp'),T_,m if m<=88 else m-12,d,.9); s.note('lead',I('tb' if d>.4 else 'tbst'),T_,mt-24 if mt-24>=40 else mt-12,d,.9); s.note('lead',L1,T_,m,d,.7)
                if big: 
                    hm=max((x for x in range(m-9,m-2) if x%12 in pc),default=m-12); s.note('syn',LEAD,T_,hm,d,.8,g=.32); s.note('lead',I('vln'),T_,max(hm,56),d,.7)
def ending(s,n,g,H,E,brk,F,fin):
    # 押す拍を、伴奏の合いの手として曲に織り込む
    pr=77
    for b,b2,_ in HT[n]:
        if b>=E-brk: continue
        q=max((x for x in H if x<=b+.01),default=None)
        if q is None: continue
        pc,v=H[q]; c=[x for x in range(67,82) if x%12 in pc and x!=pr] or [pr]; m=min(c,key=lambda x:abs(x-(74 if pr>74 else 77))); pr=m; d=(b2-b) if b2 else .22
        for k,x in enumerate((m,max((y for y in range(m-9,m-2) if y%12 in pc),default=m-12))): s.note('riff',I(g['riff']),b,x,d if g['riff']!='tpst' else .25,.95,hum=0)
        s.hit('acc',O('k2'),b,.7,hum=0,g=.4); s.hit('acc',O('tamb'),b,.8,hum=0,g=.35)
        if b2: s.hit('acc',O('ss1'),b2,.8,hum=0,g=.5)
    # 結び: 属和音で溜めて、主和音
    er=crd(g['end']); r=er[0]; rb=r+36 if r<7 else r+24; dom=(r+7)%12;
    if brk:
        reg(E-4,[x for x in range(55,69) if x%12 in((dom),(dom+4)%12,(dom+7)%12)]); s.pat('snare',O('s1'),E-4,'x...x...x.x.XXXX',vel=.75); s.pat('low',O('taiko'),E-4,'X...X...X.X.XXXX',vel=.85); cres(s,E,.7)
        for x in range(55,74):
            if x%12 in(dom,(dom+4)%12,(dom+7)%12): s.note('str',I('vln'),E-4,x,3.8,.7,atk=.3)
        s.note('bass',I('bass'),E-4,dom+36 if dom<5 else dom+24+0 if dom+24>=31 else dom+36,3.7,.9);
    reg(E,er[2])
    for k,x in enumerate([x for x in range(rb,88) if x%12 in er[1]][:11]): s.note('harp',I('harp' if n!='mix4' else 'koto'),E+k*.18,max(x,38),7,.8)
    for x in range(50,76):
        if x%12 in er[1]: s.note('end',I('vln') if x>55 else I('vlc'),E,x,7,.65,atk=.02,rel=1)
    for x in range(62,80):
        if x%12 in er[1]: s.note('end',I('tp'),E,x,4,.85,rel=.3); s.note('end',I('tb'),E,x-12 if x-12<=70 else x-24,4,.8,rel=.3)
    s.note('bass',I('bass'),E,rb if rb>=31 else rb+12,6,.95); s.hit('low',O('taiko'),E,.95); s.hit('low',O('k2'),E,.95); crash(s,E,.85)
    if n=='mix': s.hit('fx',O('gong'),E,.9,g=.8)
    s.t['bass']=comp(bq(s.t['bass'],'pk',85,1,2),-20,3); s.t['syn']=bq(bq(s.t['syn'],'hp',240),'pk',3000,1,-2); s.t['str']=bq(s.t['str'],'hp',220); s.t['key']=bq(s.t['key'],'hp',170); widen(s,['str','key'])
    x=submix(s,dict(kick=1.3,snare=1.,bass=1.35,sub=.3,low=.7,hat=.4,clap=.5,perc=.42,comp=.5,key=.6,str=.5,pad=.16,choir=.45,lead=.95,syn=.27,riff=.66,acc=.4,hey=.4,harp=.6,end=1.,fx=.55),dict(kick=.01,bass=0,sub=0,snare=.12,low=.06,hat=.05,clap=.12,comp=.1,key=.16,str=.35,choir=.4,lead=.22,syn=.14,riff=.18,acc=.05,hey=.16,harp=.4,end=.35,fx=.3),1.5,duck=('kick',('bass','sub','str','pad','key'),1.9),pans=dict(comp=-.35,riff=.22,key=.1))
    x=auto(x,s,[(0,-1),(F[0][0],-1.5),(F[1][0],0),(F[2][0],-1.2),(F[3][0],-1),(fin,.6)]+([(100,-1.8),(132,.6),(148,-1),(164,.6)] if n=='mix5' else []))
    if n in QUIET: x=mute(x,s,QUIET[n])
    x=x+.28*sat(bq(comp(x,-28,5,.004,.1)*2.2,'lp',7000),1.6)*np.sqrt((x**2).mean())/.3
    if n in QUIET: x=mute(x,s,QUIET[n])
    import render; from heavy import heavy
    seg=[]; pf=None
    for b,p,f,i,tr,a,e in BAR:
        r=(crd(g['A' if p=='I' else p].split()[i%8])[0]+tr)%12; L=0 if p!='C' else 2 if b>=fin else 1; k=(p,L); seg.append((b,4,r,H[b][1],L,L>0 and k!=pf)); pf=k
    seg.append((E,5,er[0],er[2],2,True)); x=heavy(x,((g['bpm'],E//4+4,4,6),{}),n,seg,4,tri=all(q[3]=='tri' for q in F))
    if n in QUIET: x=mute(x,s,QUIET[n])
    render.out(master(x,-13.8,hs=1.5,lowg=.5),n)
BAR=[]
from themes3 import mute
if __name__=='__main__':
    for n in sys.argv[1:]: BAR.clear(); song(n)
