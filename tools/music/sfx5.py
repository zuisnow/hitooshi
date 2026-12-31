# ワールド17の効果音
def _pul(d,f,am,dp=.5): t=T(d); return np.sin(2*np.pi*np.cumsum(np.full(len(t),f)+30*np.sin(2*np.pi*am*t))/SR)*(1-dp+dp*np.sin(2*np.pi*am*t))
S['fueS']=norm(add((_pul(.2,2350,38)*np.interp(T(.2),[0,.008,.15,.2],[0,1,.8,0]),.8),(_pul(.2,3140,38)*np.interp(T(.2),[0,.008,.15,.2],[0,1,.7,0]),.35),(bp(nz(.2),2000,6000)*.1,1.)),.56) # サンバの笛
S['marY']=norm(add((cut(O('conh').get(.98,2),.14,.07),.7),(bp(nz(.07),3000,10000)*dec(.07,45),.6),(cut(O('tamb').get(.9,0),.16,.08),.45)),.6)
def _scr(d,a,b,k=3.): # 盤をこする音：のこぎり波と雑音の高さを、手の動きで上げ下げする
    t=T(d); f=np.interp(t,[0,d*.45,d],[a,b,a*.7]); ph=2*np.pi*np.cumsum(f)/SR; x=np.tanh(1.6*sum(np.sin(q*ph)/q for q in range(1,9))); return (x*.7+bp(nz(d),900,6500)*np.interp(t,[0,d*.45,d],[.4,1,.3])*k*.3)*np.interp(t,[0,.004,d*.7,d],[0,1,.8,0])
S['sukuA']=norm(add((bp(_scr(.13,260,980),250,7000),1.),(cut(O('conh').get(.8,4),.05,.02),.3)),.6); S['sukuB']=norm(add((bp(_scr(.13,900,240),200,6000),1.),(cut(O('conl').get(.8,2),.05,.02),.3)),.6)
S['sukuH']=norm(add((bp(nz(2.2),200,1400)*(.5+.5*np.sin(2*np.pi*5*T(2.2)))*.6,.6),(np.sin(2*np.pi*110*T(2.2))*.4,.5)),.26)
S['hoL']=norm(add((cut(I('tbst').get(50,.98),.34,.1),.8),(cut(I('tbst').get(57,.98),.34,.1),.6),(cut(I('bass').get(38,.95),.3,.1),.6)),.6) # 低いラッパ
S['hoH']=norm(add((cut(I('glock').get(93,.9),.25,.12),.5),(cut(I('mar').get(81,.98),.12,.06),.7),(cut(I('mar').get(86,.98),.12,.06),.6),(cut(O('cow').get(.9,3),.1,.05),.35)),.58) # 高い鐘
S['saiR']=norm(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(T(.6),[0,.28,.32,.6],[520,1250,520,1250]))/SR))*.35*np.interp(T(.6),[0,.02,.52,.6],[0,1,1,0])+np.sin(2*np.pi*np.cumsum(np.interp(T(.6),[0,.28,.32,.6],[520,1250,520,1250]))/SR)*.5*np.interp(T(.6),[0,.02,.52,.6],[0,1,1,0]),.42) # 警報
S['gyaku']=norm(add((bp(_scr(.8,1500,160,5.),150,5000)*np.interp(T(.8),[0,.05,.8],[.3,1,.2]),1.),(sweep_nz(.8,5000,300),.5)),.56) # 逆回し
def _tab(f,d,k,h=(1,2,3),w=(1,.6,.35)): t=T(d); return sum(b*np.sin(2*np.pi*f*a*t)*np.exp(-t*k*(1+.4*a)) for a,b in zip(h,w))
S['taA']=norm(add((_tab(392,.34,9.),1.),(bp(nz(.03),1500,6000)*dec(.03,120),.5)),.64); S['taT']=norm(add((_tab(300,.08,45.),.6),(bp(nz(.05),600,3000)*dec(.05,80),.5)),.3)
S['taS']=norm(add((cut(I('koto').get(62,.9),1.2,.4),.5),(np.concatenate([np.zeros((int(.05*SR),2),np.float32),cut(I('koto').get(69,.9),1.1,.4)]),.5),(np.concatenate([np.zeros((int(.1*SR),2),np.float32),cut(I('koto').get(74,.95),1.,.4)]),.6),(cut(O('tri').get(.9,0),.6,.3),.35)),.56) # ティハイの合図
S['taY']=norm(add((glide(210,88,.24,16)*dec(.24,9),1.),(_tab(262,.12,24.),.35),(bp(nz(.03),800,4000)*dec(.03,110),.35)),.68)
S['tn_samba']=_t2('vib','mar',.6,.5); S['tn_dj']=_t2('cel','rhodes',.5,.5); S['tn_tala']=_t2('koto','mar',.65,.4)
# ゾウの太鼓「ドドン」：スマホの小さいスピーカーでも抜けるよう、胴の鳴り(300〜900Hz)と、ばちの当たりを足す
def _don1(g=1.): return add((glide(230,105,.26,15)*dec(.26,8),.8*g),(glide(520,330,.16,20)*dec(.16,17),.75*g),(bp(nz(.09),350,1600)*dec(.09,38),.9*g),(bp(nz(.025),1800,6000)*dec(.025,120),.45*g))
S['dodon']=norm(add((_don1(.75),1.),(np.concatenate([np.zeros((int(.13*SR),2),np.float32),st(_don1(1.))]),1.)),.86)
