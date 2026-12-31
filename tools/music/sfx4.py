# ワールド16「大人の夜」の効果音
_v=lambda x,g=1:st(x)*g
S['sxA']=norm(add((cut(I('sax').get(67,.9),3.2,.1),1.),(cut(I('vib').get(67,.7),.5,.3),.18)),.6) # 合図のサックス。長さはゲーム側で切る
S['sxE']=norm(add((cut(I('mar').get(55,.9),.16,.08),.5),(cut(O('bgl').get(.8,0),.12,.06),.6),(bp(nz(.05),2500,8000)*dec(.05,70),.25)),.42) # やんだ印
S['pachY']=norm(add((bp(nz(.09),1500,3600)*dec(.09,62),1.),(np.sin(2*np.pi*1750*T(.05))*dec(.05,95),.6),(cut(O('clv').get(.9,-3),.04,.02),.35)),.62) # 指パッチン
S['hiru']=norm(add((cut(O('ss2').get(.95,2),.1,.05),.8),(cut(O('clv').get(.9,-6),.06,.03),.5),(glide(190,90,.06,40)*dec(.06,45),.5)),.62)
S['zuri']=norm(add((sweep_nz(.42,700,4200)*np.interp(T(.42),[0,.06,.36,.42],[0,1,.8,0]),.8),(cut(O('ss2').get(.9,-3),.08,.04),.4)),.56)
S['kaT']=norm(add((cut(O('clv').get(.8,-8),.05,.03),.7),(cut(O('ss2').get(.7,5),.06,.03),.4)),.3)
S['nobi']=norm(add((cut(I('vlntr').get(74,.8),2.6,.3),.8),(cut(I('vlntr').get(69,.8),2.6,.3),.5)),.36)
S['hiruY']=norm(add((cut(O('rs1').get(.9,0),.1,.05),.6),(cut(O('conh').get(.95,-3),.12,.06),.7)),.58)
S['kasuY']=norm(add((np.concatenate([np.zeros((int(.0*SR),2),np.float32),cut(O('clv').get(.9,6),.05,.03)]),.7),(np.concatenate([np.zeros((int(.055*SR),2),np.float32),cut(O('clv').get(.95,8),.06,.03)]),.8),(cut(O('tamb').get(.8,2),.14,.07),.4)),.56)
S['kori']=norm(add((cl(100,.12),.5),(cl(107,.08),.35),(bp(nz(.05),3500,10000)*dec(.05,85),.5),(cut(O('tri').get(.7,6),.09,.05),.3)),.52) # 氷がグラスに落ちる
S['shaY']=norm(add((bp(nz(.09),1800,9000)*dec(.09,38),.8),(cut(O('shk').get(.95,3),.12,.05),.6),(cut(O('conh').get(.8,7),.06,.03),.35)),.6)
S['tsugY']=norm(add((np.sin(2*np.pi*np.cumsum(np.interp(T(.3),[0,.3],[420,980])*(1+.16*np.sin(2*np.pi*22*T(.3))))/SR)*np.interp(T(.3),[0,.01,.2,.3],[0,1,.7,0]),.6),(bp(nz(.3),900,5000)*dec(.3,9),.35),(cl(88,.2),.4)),.56) # 注ぐ
S['senH']=norm(add((bp(nz(.05),2500,9000)*dec(.05,75),.5),(cut(O('clv').get(.95,1),.07,.03),.7),(cut(I('mar').get(84,.9),.14,.07),.45)),.56); S['senL']=norm(add((bp(nz(.06),500,2500)*dec(.06,60),.45),(cut(O('conl').get(.95,-2),.14,.07),.8),(cut(I('mar').get(55,.95),.18,.09),.6)),.62)
S['toiki']=norm(add((sweep_nz(.5,3200,500)*np.interp(T(.5),[0,.05,.3,.5],[0,1,.55,0]),.75),(glide(880,330,.42,4)*np.interp(T(.42),[0,.04,.3,.42],[0,.7,.4,0]),.4)),.56) # ため息のような、下がる風
S['baraY']=norm(add((cut(I('harp').get(79,.95),.45,.25),.7),(cut(O('conh').get(.9,2),.08,.04),.5),(cl(91,.2),.2)),.58)
S['tn_yubi']=_t2('vib','mar',.7,.35); S['tn_tango']=_t2('nyl','vib') if False else _t2('harp','mar',.6,.4); S['tn_bar']=_t2('cel','vib',.6,.4); S['tn_fan']=_t2('harp','rhodes',.6,.5)

# 投げキッス。声は使わず、ワウのギターとマリンバで呼びかける
def _wah(f0_,f1,d,w=9,a=500,b=2600): # のこぎり波を、うねるフィルターに通す
    t=T(d); f=f0_*(f1/f0_)**(t/d); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph)/k for k in range(1,14)); c=a+(b-a)*(.5-.5*np.cos(2*np.pi*w*t)); o=np.zeros(len(t)); s1=s2=0.
    for i in range(len(t)):
        g=2*np.sin(np.pi*c[i]/SR); s2+=g*s1; h=x[i]-s2-.35*s1; s1+=g*h; o[i]=s1
    return o*np.interp(t,[0,.008,d*.75,d],[0,1,.8,0])
S['amaA']=norm(add((norm(_wah(392,392,.34,3),1),.8),(cut(I('mar').get(79,.9),.2,.1),.5)),.56); S['amaB']=norm(add((norm(_wah(587,523,.5,2.4),1),.8),(cut(I('mar').get(86,.9),.2,.1),.5)),.56)
S['haya']=norm(add((cut(I('mar').get(91,.95),.1,.05),.7),(cut(I('gst').get(67,.9),.09,.04),.7),(cut(O('bgh').get(.9,4),.07,.03),.5)),.58)
S['toro']=norm(add((norm(_wah(523,196,.86,2.2,300,1900),1),.9),(sweep_nz(.8,2600,400)*np.interp(T(.8),[0,.1,.8],[0,.35,0]),.4)),.58)
S['pyuu']=norm(add((np.sin(2*np.pi*np.cumsum(np.interp(T(.34),[0,.13,.2,.34],[900,1750,1500,1050]))/SR)*np.interp(T(.34),[0,.02,.27,.34],[0,1,.8,0]),.8),(bp(nz(.34),1500,5000)*.12,1.)),.5)
def _chu(d,a,b): return add((sweep_nz(d,a,b)*np.interp(T(d),[0,d*.75,d*.95,d],[.25,.8,1,0]),.8),(np.concatenate([np.zeros((int(d*.8*SR),2),np.float32),st(glide(1500,480,.05,60)*dec(.05,60))]),.9))
S['chuY']=norm(add((cut(_chu(.055,2200,6200),.1,.04),1.),(cut(O('conh').get(.9,7),.07,.03),.35)),.62)
S['toroY']=norm(add((np.sin(2*np.pi*np.cumsum(np.interp(T(2.2),[0,2.2],[330,740]))/SR)*(.7+.3*np.sin(2*np.pi*6*T(2.2)))*.5,.6),(sweep_nz(2.2,500,3000)*.25,.6)),.32)
S['chuB']=norm(add((cut(_chu(.085,1500,6800),.15,.05),1.),(cut(I('harp').get(84,.95),.4,.2),.35),(cl(96,.2),.25)),.66)
S['tn_kiss']=_t2('vib','cel',.65,.4)
