# 3拍子・5拍子・小節の長さが変わる曲。4拍の小節は songs8 の伴奏をそのまま使い、それ以外の長さはここで弾く
import sys,json,inspect; import songs8,songs9; from songs8 import *
KB=json.load(open('/home/claude/mus/kang.json')); LL={}
# 結び（songs8.ending）は小節を4拍と決めているので、実際の長さに差しかえる
_s=inspect.getsource(songs8.ending); assert _s.count("seg.append((b,4,")==1; songs8.LL=LL; exec(_s.replace("seg.append((b,4,","seg.append((b,LL.get(b,4),"),songs8.__dict__)
def ml(t,L):
    o=[]; B=t.split('|')
    for i,b in enumerate(B): o+=[(i*L+float(a),int(p)) for a,p in (q.split(',') for q in b.split())]
    E=L*len(B); return [(a,min(2.6,(o[i+1][0] if i+1<len(o) else E)-a)*.93,p) for i,(a,p) in enumerate(o)],E
GR={2:(2,),3:(3,),4:(4,),5:(3,2),6:(3,3),7:(4,3)}
def bandL(s,n,g,en,L,mel,L0,L1,cm,ky,H,z0,fin,gr=None,lite=False):
    b,p,f,i,tr,a,e=en; C=[crd(x) for x in g['A' if p=='I' else p].split()]; r,pc,v=C[i%8]; nr=C[(i+1)%8][0]; pc=[(x+tr)%12 for x in pc]; v=[x+tr for x in v]; r=(r+tr)%12+(36 if (r+tr)%12<7 else 24); r=r if r>=31 else r+12; H[b]=(pc,v); reg(b,v)
    gr=gr or GR[L]; st=[sum(gr[:k]) for k in range(len(gr))]; full=p=='C' and not lite; big=b>=fin; last=b+L>=e; fifth=r+7 if (r+7)%12 in pc else r+12; w3=L==3 and g.get('waltz')
    for j,(q,d) in enumerate(zip(st,gr)):
        s.note('bass',I('bass'),b+q,r if j==0 else fifth,min(d,1.6)*.9 if not w3 else 1.2,.95); s.hit('kick',O('k1'),b+q,.97 if j==0 else .85,hum=.5)
        if d>=3 and not w3: s.note('bass',I('bass'),b+q+d-1.5,r+12,.35,.8); s.hit('kick',O('k1'),b+q+d-1.5,.6,hum=.5)
        if w3 and full: s.note('bass',I('bass'),b+2,fifth,.7,.75)
        if full or big: s.hit('low',O('taiko'),b+q,.9 if j==0 else .7,hum=.5)
    if full: s.note('sub',FAT,b,r,L-.2,.8,g=.5,rel=.1); s.hit('low',O('k2'),b,.85)
    off=[k for k in range(L) if k not in st]
    for k in off:
        s.hit('snare',O('ss1' if w3 and not full else 's1'),b+k,.85 if k==L-1 or w3 else .45,hum=1)
        for q,m in enumerate(v[-3:]): s.note('comp',cm,b+k,m,.3 if w3 else .18,.85,ms=q*2)
        if full: s.hit('clap',CLAP,b+k,.8 if k==L-1 or w3 else .4,hum=0)
    if last and not lite: [s.hit('snare',O('s1'),b+L-1+q*.25,.55+.12*q) for q in range(4)]
    for k in range(L*2): s.hit('hat',O('hc1'),b+k*.5,.55 if k%2==0 else .32,hum=1)
    for k in range(L*(4 if g['col']!='tamb' else 2)): u=.25 if g['col']!='tamb' else .5; s.hit('perc',O({'conga':'conh','slb':'slb','taiko':'taiko'}.get(g['col'],'tamb')),b+k*u,.5 if (k*u)%1==.5 or k*u in off else .2,hum=1)
    if b==a: crash(s,b,.6 if full else .42,'cr1')
    for m in v[-4:]:
        for j,(q,d) in enumerate(zip(st,gr)): s.note('key',ky,b+q,m,d*.92,.7 if j==0 else .55)
    if w3: # ワルツは、分散和音がくるくる回る
        up=[m+12 for m in v[-3:]]+[v[-3]+24]; [s.note('arp',I('harp'),b+k*.5,up[(0,1,2,3,2,1)[k]],1.2,.6) for k in range(6)]
    for m in v[-3:]: s.note('str',I('vln'),b,m+12 if m<62 else m,L-.05,.55 if not full else .75,atk=.05)
    if full or p=='B': s.note('str',I('vlc'),b,r+12 if r+12>=36 else r+24,L-.05,.7,atk=.04)
    if full: [s.note('pad',LEAD,b,m,L-.1,.6,g=.14) for m in v[-3:]]
    if p=='I' or lite: return
    if mel: ms,E_=mel[p]; o=i*L%E_; ms=[(t-o,d,x+tr) for t,d,x in ms if o<=t<o+L]
    else: # 小節の長さが毎回違う曲では、和音の音をのぼりおりして歌う
        up=sorted({x for m in v for x in(m+12,m+24) if 70<=x<=86}); k0=(i*2)%max(1,len(up)-2); ms=[(k*(1 if L>2 else .5),.9 if L>2 else .45,up[min(len(up)-1,k0+(k if i%2==0 else L-1-k))]) for k in range(L if L>2 else 4)]; ms=ms[:-1]+[(ms[-1][0],ms[-1][1],ms[-1][2])]
    for t,d,x in ms:
        T_=b+t; m=snap(x,pc) if d>=.7 or t%2<.01 else x
        if p=='A': s.note('lead',L0,T_,m,d,.9,atk=.01); s.note('lead',L1,T_,m,d,.75)
        elif p=='B': s.note('lead',I('vln'),T_,m,d,.9,atk=.03); s.note('lead',I('hn'),T_,m-12,d,.85); s.note('lead',L1,T_,m,d,.7)
        else:
            s.note('syn',LEAD,T_,m,d,.8,g=.5,rel=.08); mt=m if m<=84 else m-12; s.note('lead',I('tp' if d>.4 else 'tpst'),T_,mt,d,.95); s.note('lead',I('vln' if d>.4 else 'vlnsp'),T_,m if m<=88 else m-12,d,.9); s.note('lead',I('tb' if d>.4 else 'tbst'),T_,mt-24 if mt-24>=40 else mt-12,d,.9); s.note('lead',L1,T_,m,d,.7)
            if big: s.note('lead',I('vln'),T_,max(max((x for x in range(m-9,m-2) if x%12 in pc),default=m-12),56),d,.7)
SECT={}
def band9(s,n,g,en,u,mel,L0,L1,cm,ky,H,z0,fin,lite=False): # 8分の9拍子（2・2・2・3）。u: 8分音符の長さ
    b,p,f,i,tr,a,e=en; C=[crd(x) for x in g['A' if p=='I' else p].split()]; r,pc,v=C[i%8]; pc=[(x+tr)%12 for x in pc]; v=[x+tr for x in v]; r=(r+tr)%12+(36 if (r+tr)%12<7 else 24); r=r if r>=31 else r+12; H[b]=(pc,v); reg(b,v)
    full=p=='C' and not lite; fifth=r+7 if (r+7)%12 in pc else r+12; at=lambda k:b+k*u
    for k,m,d in((0,r,1.8),(4,fifth,1.8),(6,r+12,1.2),(8,fifth,.8)): s.note('bass',I('bass'),at(k),m,d*u*.95,.95 if k==0 else .8)
    for k in(0,4): s.hit('kick',O('k1'),at(k),.97 if k==0 else .8,hum=.5)
    if full: s.hit('kick',O('k1'),at(7),.6,hum=.5); s.hit('low',O('taiko'),b,.9,hum=.5); s.note('sub',FAT,b,r,8.6*u,.75,g=.5,rel=.1)
    for k,vl in((2,.7),(6,.95),(8,.55)): s.hit('snare',O('s1'),at(k),vl,hum=1)
    if full: s.hit('clap',CLAP,at(6),.8,hum=0)
    for k in range(9): s.hit('hat',O('hc1'),at(k),.55 if k in(0,2,4,6) else .3,hum=1); s.hit('perc',O('tamb'),at(k),.5 if k in(1,3,5,7,8) else .2,hum=1)
    for k in(1,3,5,7,8):
        for q,m in enumerate(v[-3:]): s.note('comp',cm,at(k),m,.16,.8,ms=q*2)
    if b==a: crash(s,b,.6 if full else .42,'cr1')
    for m in v[-4:]: s.note('key',ky,b,m,3.8*u,.65); s.note('key',ky,at(4),m,1.8*u,.5); s.note('key',ky,at(6),m,2.8*u,.55)
    for m in v[-3:]: s.note('str',I('vln'),b,m+12 if m<62 else m,8.9*u,.55 if not full else .75,atk=.05)
    if p=='I' or lite: return
    for t,d,x in [q for q in mel[p] if (i%(len(mel[p+'n'])))*9<=q[0]<(i%len(mel[p+'n']))*9+9]:
        T_=at(t-(i%len(mel[p+'n']))*9); m=x+tr; d*=u
        if p=='A': s.note('lead',L0,T_,m,d,.9,atk=.01); s.note('lead',L1,T_,m,d,.75)
        elif p=='B': s.note('lead',I('vln'),T_,m,d,.9,atk=.03); s.note('lead',I('hn'),T_,m-12,d,.85); s.note('lead',L1,T_,m,d,.7)
        else: s.note('syn',LEAD,T_,m,d,.8,g=.5,rel=.08); mt=m if m<=84 else m-12; s.note('lead',I('tp'),T_,mt,d,.95); s.note('lead',I('vln'),T_,m if m<=88 else m-12,d,.9); s.note('lead',I('tb'),T_,mt-12 if mt-24<40 else mt-24,d,.85); s.note('lead',L1,T_,m,d,.7)
def m9(g):
    o={}
    for k in 'ABC': q=ml(g['w9'][k],9); o[k]=[(t,min(d,3),x) for t,d,x in q[0]]; o[k+'n']=g['w9'][k].split('|')
    return o
def bars(a,z,L): return [(q,L) for q in range(a,z,L)]
def song(n):
    # SECT: (部分, ノリ, 上げる半音, 小節の並び)
    g=SONG[n]; E=g['E']; s=Song(g['bpm'],int(E)//4+4,4,6); CHS.clear(); LL.clear(); songs8.BAR.clear(); fin=g['fin']; H={}; L0,L1=I(g['lead'][0]),I(g['lead'][1]); cm,ky=I(g['comp']),I(g['key']); M4={k:mm(g['m'+k]) for k in 'ABC'} if 'mA' in g else None; z0=SECT[n][0][3][0][0]; F=[]
    if z0>=4:
        for q in range(int(z0)-4,int(z0)): [s.hit('snare',O('s1'),q+k*.25,.3+.12*(q-z0+4)+.05*k) for k in range(4)]
        s.pat('low',O('taiko'),z0-4,'X.....x.X.x.X.X.',vel=.8); cres(s,z0,.35)
    for p,f,tr,bs in SECT[n]:
        a=bs[0][0]; e=bs[-1][0]+bs[-1][1]; F.append((a,e,p,f,tr))
        for i,(b,L) in enumerate(bs):
            en=(b,p,f,i,tr,a,e); songs8.BAR.append(en); LL[b]=L
            if L in(9,4.5) and 'w9' in g: band9(s,n,g,en,L/9,m9(g),L0,L1,cm,ky,H,z0,fin); continue
            if L==4 and M4: songs8.band(s,n,g,[en],M4,L0,L1,cm,ky,H,z0,fin)
            else: bandL(s,n,g,en,L,{k:ml(g['w%d'%L][k],L) for k in 'ABC'} if 'w%d'%L in g else None,L0,L1,cm,ky,H,z0,fin,g.get('gr'))
    if 'arp' in s.t: s.t['str']=s.tr('str')+s.t.pop('arp')*.8
    songs8.ending(s,n,g,H,E,g.get('brk',0),F,fin)
def p_loop(n):
    g=SONG[n]; L=g['L']; nb=12//3 if L==3 else 4
    def fn(s,b):
        if L==9: [band9(s,n,g,(b+i*9,'A','st',i,0,b,b+36),1,None,None,None,I(g['comp']),I(g['key']),{},0,9999,lite=True) for i in range(4)]; return
        for i in range(4): bandL(s,n,g,(b+i*L,'A','st',i,0,b,b+4*L),L,None,None,None,I(g['comp']),I(g['key']),{},0,999,g.get('gr') if L!=4 else (1,1,1,1),lite=True)
        if 'arp' in s.t: s.t['key']=s.tr('key')+s.t.pop('arp')*.6
    return fn
# ワルツ。舞踏会の円舞曲。2小節ひとつの大きなうねり
SONG['swan']=dict(bpm=166,L=3,waltz=1,E=204,fin=156,brk=0,A='D Bm Em A D G Em A7',B='G A F#m Bm Em A D D7',C='G A F#m Bm Em A D A7',end='E',lead=('fl','vib'),comp='gst',key='piano',riff='cel',col='tamb',
 w3=dict(A='0,78 2,81|0,83 2,81|0,79 1,78 2,76|0,73 2,76|0,78 2,81|0,86 2,83|0,79 1,83 2,79|0,76 2,73',B='0,83 2,86|0,85 2,81|0,81 2,85|0,83 2,78|0,79 1,83 2,88|0,85 1,81 2,76|0,78 1,81 2,86|0,84 2,81',
  C='0,83 1,86 2,83|0,81 1,85 2,88|0,85 1,81 2,78|0,83 2,86|0,88 1,86 2,83|0,85 1,83 2,81|0,86 1,81 2,78|0,81 1,79 2,76'))
def pq(p,f,tr,a,z,L): return (p,f,tr,bars(a,z,L))
SECT['swan']=[pq('I','st',0,0,12,3),pq('A','st',0,12,60,3),pq('C','st',0,60,108,3),pq('B','st',0,108,156,3),pq('C','st',2,156,204,3)]
# 5拍子。砂漠の行進。3＋2で歩く
SONG['raku']=dict(bpm=152,L=5,E=210,fin=170,brk=0,A='Dm Dm Eb Dm Gm Dm Eb A7',B='Bb C Dm Dm Gm Dm Eb A7',C='Bb C Am Dm Gm C F A7',end='Dm',lead=('sax','sham'),comp='gst',key='koto',riff='mar',col='conga',
 w5=dict(A='0,74 1.5,75 2,78 3,79 4,78|0,81 1,79 2,78 3,75 4,74|0,79 1,78 2,75 3,79|0,74 3,69|0,74 1,79 2,82 3,81 4,79|0,81 1,77 2,74 3,77|0,75 1,79 2,82 3,79 4,75|0,73 1,76 3,81',B='0,82 3,86|0,84 3,79|0,81 2,77 3,74|0,77 3,81|0,79 2,82 3,86|0,81 3,77|0,79 1,82 3,87|0,85 3,81',
  C='0,82 1,81 2,82 3,86 4,82|0,84 1,82 2,79 3,76 4,79|0,81 1,79 2,81 3,84 4,81|0,77 1,76 2,74 3,81|0,79 1,82 2,86 3,82 4,79|0,84 1,79 2,76 3,84|0,81 1,84 2,89 3,84 4,81|0,85 1,81 2,79 3,76'))
SECT['raku']=[pq('I','st',0,0,10,5),pq('A','st',0,10,50,5),pq('C','st',0,50,90,5),pq('B','st',0,90,130,5),pq('A','st',0,130,170,5),pq('C','st',0,170,210,5)]
# 小節の長さが階段の段数で変わる。着地が小節の頭にくる
_k=KB['kang']; _h=[b+L-1 for b,L in _k]; _bs=[(_h[i],_h[i+1]-_h[i]) for i in range(len(_h)-1)]+[(_h[-1],1)]; _bs=_bs[:-1]; _n=len(_bs); _q=[0,_n//5,2*_n//5,3*_n//5,4*_n//5,_n]
SONG['kang']=dict(bpm=172,L=4,E=_h[-1],fin=_bs[_q[4]][0],brk=0,A='F Bb F C F Dm Bb C',B='Dm Am Bb F Gm Am Bb C',C='Bb C Am Dm Gm C F F7',end='F',lead=('mar','fl'),comp='gst',key='piano',riff='tpst',col='conga')
SECT['kang']=[('I','st',0,bars(0,16,4)+([(16,int(_h[0]-16))] if _h[0]>17 else []))]+[(p,'st',0,_bs[_q[i]:_q[i+1]]) for i,p in enumerate('ACBAC')]
_C11=dict(A='G Em C D G Bm Am D',B='Em Bm C G Am Bm C D',C='C D Bm Em Am D G G7')
SONG['mix11']=dict(bpm=138,L=4,E=208,fin=160,brk=4,waltz=1,**_C11,end='A',lead=('sax','fl'),comp='gst',key='piano',riff='mar',col='tamb',
 mA='0,74 .75,79 1.5,83 3,81|0,79 1.5,76 3,71|0,72 .75,76 1.5,79 3,84|0,81 1.5,78 3,74',mB='0,83 2,79|0,81 2,78|0,79 1,84 2,88|0,86 2,83',mC='0,84 .75,83 1.5,84 3,88|0,86 .75,83 1.5,81 3,78|0,83 .75,81 1.5,78 3,83|0,79 1,83 2,88|0,84 .75,83 1.5,81 3,84|0,86 1.5,81 3,78|0,79 .75,83 1.5,86 3,83|0,83 1,79 2,77',
 w3=dict(A='0,79 2,83|0,83 2,79|0,76 1,79 2,84|0,81 2,78|0,83 2,86|0,83 2,78|0,76 1,81 2,84|0,81 2,78',B='0,83 2,79|0,81 2,78|0,79 2,84|0,83 2,79|0,81 2,84|0,83 2,86|0,84 1,88 2,84|0,86 2,81',C='0,84 1,88 2,84|0,86 1,83 2,81|0,83 1,81 2,78|0,79 1,83 2,88|0,84 1,81 2,84|0,86 1,81 2,78|0,83 1,86 2,83|0,83 1,79 2,77'))
SECT['mix11']=[pq('A','st',0,4,36,4),pq('C','st',0,36,72,3),pq('A','st',0,72,104,4),pq('B','st',0,104,136,4),pq('C','st',0,136,160,3),pq('C','st',2,160,208,4)]
_m=KB['mix13']; 
def kbars(a,z): # 着地を頭にした小節。はじめと終わりの半端も小節にする
    h=[b+L-1 for b,L in _m if a<=b<z]; c=[a]+h+[z]; return [(int(x),int(y-x)) for x,y in zip(c,c[1:]) if y>x]
def fold(bs): # 1拍だけの小節は前にくっつける
    o=[]
    for b,L in bs:
        if L==1 and o: o[-1]=(o[-1][0],o[-1][1]+1)
        else: o.append((b,L))
    if len(o)>1 and o[0][1]==1: o[:2]=[(o[0][0],o[1][1]+1)]
    return o
SONG['mix13']=dict(bpm=144,L=4,E=208,fin=156,brk=4,A='Am F G E7 Am C Dm E7',B='F G Am Am Dm Am Bb E7',C='F G Em Am Dm G C E7',end='Bm',lead=('tp','vib'),comp='gst',key='piano',riff='tpst',col='conga',
 mA='0,69 .5,72 1,76 2,74 3,72|0,72 1.5,69 2,77|0,74 .5,71 1,74 2,79|0,76 1,71 2,68',mB='0,81 2,84|0,83 2,79|0,76 1,81 2,84|0,81 2,76',mC='0,81 .5,79 1,81 2,84 3,81|0,83 1,79 2,86|0,83 .5,81 1,79 2,76 3,79|0,76 1,81 2,84|0,81 .5,82 1,84 2,86 3,81|0,83 1,79 2,74|0,76 .5,79 1,84 2,88 3,84|0,83 1,80 2,76',
 w5=dict(A='0,76 1,74 2,72 3,76 4,81|0,77 1,76 2,72 3,69|0,74 2,79 3,83|0,80 1,76 3,83|0,81 2,76 3,72|0,79 1,76 2,72 3,79|0,77 2,81 3,86|0,83 1,80 3,76',B='0,81 3,84|0,83 3,79|0,81 3,76|0,76 3,72|0,77 3,81|0,76 3,81|0,82 3,86|0,83 3,80',C='0,81 1,79 2,81 3,84 4,81|0,83 2,79 3,86|0,83 1,79 2,76 3,79|0,81 2,84 3,88|0,86 1,84 2,81 3,77|0,79 2,83 3,86|0,84 1,79 2,76 3,84|0,83 2,80 3,76'))
SECT['mix13']=[pq('A','st',0,4,36,4),pq('C','st',0,36,76,5),pq('B','st',0,76,108,4),('A','st',0,fold(kbars(108,136))),pq('C','st',0,136,156,5),pq('C','st',2,156,172,4),('C','st',2,fold(kbars(172,188))),pq('C','st',2,188,208,4)]
# 9拍子。花畑を飛びまわる
def b45(a,z): return [(a+4.5*i,4.5) for i in range(int((z-a)/4.5))]
_w9=dict(A='0,79 2,76 4,79 6,83|0,81 2,79 4,76 6,74|0,72 2,76 4,79 6,84|0,83 2,81 4,78 6,74',B='0,83 4,88 6,86|0,86 4,83 6,79|0,84 4,79 6,76|0,81 4,78 6,86',
 C='0,84 2,83 4,84 6,88|0,86 2,84 4,81 6,78|0,83 2,81 4,83 6,86|0,88 2,86 4,83 6,79|0,84 2,83 4,84 6,91|0,90 2,88 4,86 6,81|0,83 2,86 4,91 6,86|0,89 2,86 4,83 6,79')
SONG['hachi']=dict(bpm=276,L=9,E=360,fin=288,brk=0,A='Em D C D Em G C D',B='Em G C D Em Bm C D',C='C D Bm Em C D G G7',end='F#m',lead=('fl','mar'),comp='gst',key='koto',riff='mar',col='tamb',w9=_w9)
SECT['hachi']=[pq('I','st',0,0,18,9),pq('A','st',0,18,90,9),pq('C','st',0,90,162,9),pq('B','st',0,162,216,9),pq('A','st',0,216,288,9),pq('C','st',2,288,360,9)]
_b15=KB['mix15']; _e15=int(_b15[-1][0]+_b15[-1][1])
SONG['mix15']=dict(bpm=140,L=4,E=_e15+4,fin=0,brk=4,waltz=1,A='Em C D Bm Em G Am B7',B='Am Bm C G Am Em C B7',C='C D Bm Em Am D G B7',end='F#m',lead=('tp','fl'),comp='gst',key='piano',riff='tpst',col='conga',w9=_w9,
 mA='0,76 .75,79 1.5,83 3,81|0,79 1.5,76 3,72|0,78 .75,81 1.5,86 3,83|0,83 1.5,78 3,74',mB='0,84 2,81|0,83 2,78|0,79 1,84 2,88|0,86 2,83',
 mC='0,84 .75,83 1.5,84 3,88|0,86 .75,83 1.5,81 3,78|0,83 .75,81 1.5,78 3,83|0,79 1,83 2,88|0,84 .75,83 1.5,81 3,84|0,86 1.5,81 3,78|0,79 .75,83 1.5,86 3,83|0,83 1,81 2,75')
def _split15(): # 作品の切れ目で、曲の部分をかえる。最後は半音2つ上げて締める
    W=[]; 
    for b,L,w in _b15:
        if W and W[-1][0]==w: W[-1][1].append((b,L))
        else: W.append((w,[(b,L)]))
    P=[('A',0),('C',0),('B',0),('A',0),('C',0),('B',0),('C',2),('C',2)]; tot=_e15-4; o=[]; k=0; cur=[]
    for w,bs in W:
        cur+=bs
        if bs[-1][0]+bs[-1][1]-4>=tot*(k+1)/len(P)-2 and k<len(P)-1: o.append((P[k][0],'st',P[k][1],cur)); cur=[]; k+=1
    cur.append((_e15,4)); o.append((P[k][0],'st',P[k][1],cur)); return o
SECT['mix15']=_split15(); SONG['mix15']['fin']=SECT['mix15'][-2][3][0][0]
if __name__=='__main__':
    for n in sys.argv[1:]: print(n,[(q[0],q[3][0][0],[x[1] for x in q[3]][:14]) for q in SECT[n]]); song(n)
