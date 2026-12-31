# 声のまねをする音は使わない。人や動物のかけ声だった合図を、すべて楽器の音に置きかえる
def _sl(f0,f1,d,k=0): t=T(d); f=f0*(f1/f0)**((t/d)**(1.6 if k==0 else k)); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.18*np.sin(2*p)+.08*np.sin(3*p))*np.interp(t,[0,.012,d*.8,d],[0,1,.85,0])
_c=lambda n,m,v,d,r: cut(I(n).get(m,v),d,r); _d=lambda n,v,p,d,r: cut(O(n).get(v,p),d,r)
# せー（スライド笛が上がる）→ の！（鈴と木琴で着地）
S['see']=norm(add((_sl(620,1180,.36),.7),(_d('clv',.8,3,.06,.03),.3)),.5); S['noo']=norm(add((_c('mar',84,.95,.3,.15),.8),(_c('cel',91,.9,.3,.15),.5),(_d('conh',.95,4,.12,.06),.5)),.62)
# よっ！→ 鼓。ソイヤ → 締太鼓と当たり鉦
S['yo']=norm(add((glide(150,420,.22,-5)*dec(.22,11),.8),(_d('conm',.95,3,.2,.1),.7),(_d('clv',.85,-4,.07,.03),.3)),.62)
S['soya']=norm(add((_d('t1',.95,7,.26,.12),.7),(_d('agh',.95,4,.2,.1),.5),(_c('sham',79,.95,.24,.1),.6),(np.concatenate([np.zeros((int(.0*SR),)),bp(nz(.05),2500,9000)*dec(.05,70)]),.3)),.62)
# 鬼の休み → 拍子木と低い太鼓。こら → 銅鑼の頭と低い弦。羽根つきのはじまり → 三味線の駆け上がり
S['oni']=norm(add((_d('t2',.98,-2,.3,.15),.8),(_d('clv',.95,-8,.1,.05),.5)),.58); S['ouch']=norm(add((_sl(900,240,.26,.8),.7),(_d('ss2',.9,-3,.1,.05),.5)),.5)
S['kora']=norm(add((_c('tbst',43,.98,.34,.15),.8),(_c('tbst',49,.95,.34,.15),.6),(_d('t2',.98,-4,.3,.15),.7)),.58); S['haneA']=norm(add((_c('sham',74,.95,.2,.08),.6),(_c('sham',81,.98,.22,.1),.6),(_d('agh',.95,6,.14,.07),.5)),.56)
# 動物の声(きつね・かえる・やぎ・くじら)は sfx.py の元の声のまま。きゅうり＝こすれる音、おばけ＝風
def _guiro(d,n,f0): 
    x=np.zeros(int(d*SR)); 
    for i in range(n): k=int((i/n)**1.15*d*SR); s=bp(nz(.016),f0*(1+.4*i/n),f0*3.2)*dec(.016,160); m=min(len(s),len(x)-k); x[k:k+m]+=s[:m]*(.6+.4*i/n)
    return x
S['kyuu']=norm(add((_sl(1300,2300,.1,1),.6),(_d('clv',.85,6,.06,.03),.5)),.52)
S['ghost']=norm(add((sweep_nz(.6,300,1500)*np.interp(T(.6),[0,.2,.6],[0,1,0]),.8),(_c('cel',61,.7,.6,.3),.3)),.4)
# ズラシ：まき戻る音 → つんのめる太鼓。もどし：上がる鈴
S['zura']=norm(add((sweep_nz(.34,5200,500)*np.interp(T(.34),[0,.02,.34],[0,1,.1]),.6),(_sl(980,330,.34,1),.45),(np.concatenate([np.zeros(int(.24*SR)),st(_d('t1',.95,3,.16,.08)).mean(1)]),.7)),.56)
S['modo']=norm(add(*[(np.concatenate([np.zeros(int(q*.075*SR)),st(_c('cel',m,.9,.26,.14)).mean(1)]),.6) for q,m in enumerate((79,83,86,91))]),.52)
# カニのハサミ：頭の一瞬だけ高く、あとが薄かったので、密度を上げて刃の鳴りを少し長く残す
def _big(k,pk,ring,f0,d):
    a=S[k].mean(1); n=max(len(a),int(d*SR)); x=np.zeros(n); x[:len(a)]=a/np.abs(a).max(); t=np.arange(n)/SR
    r=bp(np.random.default_rng(7).standard_normal(n),f0*.8,f0*2.6)*np.exp(-t/(d*.33)); r=r/np.abs(r).max(); w=sum(np.sin(2*np.pi*f0*q*t)*g for q,g in((1,1),(1.51,.6),(2.32,.4)))*np.exp(-t/(d*.4))/2
    y=np.tanh((x+ring*(.6*r+.5*w))*2.6); S[k]=norm(y,pk,.012)
_o={k:S[k].copy() for k in('cho','kiC','choL','chokiY')}
_big('cho',.35,.5,2700,.1); _big('kiC',.34,.5,3900,.09); _big('choL',.42,.5,1500,.13); _big('chokiY',.52,.4,2300,.11)
for _k,_v in _o.items():
    f=lambda x:20*np.log10(np.sqrt((np.pad(x.mean(1),(0,6000))[:int(.1*SR)]**2).mean())); print('ハサミ',_k,'%.1f → %.1f dB'%(f(_v),f(S[_k])),'長さ %.2f→%.2f'%(len(_v)/SR,len(S[_k])/SR))
# だんごむしの「せーの」：体育の先生の、玉入りの笛。「ピー」「ピッ」。近い高さの音が3つ重なり、玉がころがって震える
def _fue(d,up=0.):
    t=T(d); r=1+.012*np.sin(2*np.pi*34*t); g=np.minimum(1,t/.012)*np.minimum(1,(d-t)/.018); x=0
    for f,a in((2480,1.),(2790,.8),(3120,.45)): x=x+a*np.sin(2*np.pi*np.cumsum(f*r*(1+up*t/d-.05*np.exp(-t*70)))/SR)
    x=x*(.68+.32*np.sin(2*np.pi*34*t+1)); return (np.tanh(x*.9)+.22*bp(nz(d),2200,8000))*g
S['see']=norm(_fue(.38),.5); S['noo']=norm(add((_fue(.13,.05),.9),(_d('clv',.85,6,.05,.03),.25)),.62)
# 金魚ばやしの合図（もとは「ソイヤ」）。祭りの高い笛で「ピィッ、ピィッ」
S['soya']=norm(add((whistle(.23,lambda u:2250+650*np.minimum(1,u*5)),.9),(_d('clv',.85,7,.05,.03),.2)),.6)
