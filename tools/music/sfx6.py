# ワールド18の効果音
def _syn(d,a,b): t=T(d); f=a*(b/a)**(t/d); ph=2*np.pi*np.cumsum(f)/SR; return np.tanh(1.3*sum(np.sin(k*ph)/k for k in range(1,9)))*np.interp(t,[0,.01,d*.85,d],[0,1,.9,0])
S['agaru']=norm(add((bp(_syn(.36,330,1500),250,6000),1.),(sweep_nz(.36,900,6500),.35)),.5); S['sagaru']=norm(add((bp(_syn(.36,1500,260),200,5000),1.),(sweep_nz(.36,6000,700),.35)),.52)
S['janO']=norm(add(*[(cut(I(q).get(m,.98),.34,.12),g) for q,m,g in(('vlcsp',57,.8),('tpst',69,.7),('tpst',76,.7),('tbst',57,.8),('vlcsp',64,.7),('tpst',72,.6))],(cut(O('taiko').get(.95,2),.3,.12),.4)),.64)
S['dokoT']=norm(add(*[(np.concatenate([np.zeros((int(q*.105*SR),2),np.float32),st(add((glide(330-q*42,150-q*16,.13,18)*dec(.13,16),1.),(bp(nz(.04),600,3000)*dec(.04,70),.45)))]),.75+.08*q) for q in range(4)]),.66)
S['odoD']=norm(add((bp(nz(.09),900,4200)*dec(.09,42),1.),(np.concatenate([np.zeros((int(.011*SR),2),np.float32),st(bp(nz(.1),1000,5000)*dec(.1,36))]),.8),(cut(O('tamb').get(.9,2),.14,.07),.35)),.6)
S['funA']=norm(add((glide(190,75,.13,30)*dec(.13,22),1.),(cut(O('ss2').get(.95,-2),.1,.05),.8),(bp(nz(.04),900,4500)*dec(.04,80),.5)),.72); S['funT']=norm(add((cut(O('clv').get(.8,9),.04,.02),.6),(bp(nz(.025),2500,8000)*dec(.025,130),.4)),.24)
S['palY']=norm(add((bp(nz(.07),1300,5200)*dec(.07,58),1.),(np.concatenate([np.zeros((int(.008*SR),2),np.float32),st(bp(nz(.06),1600,6500)*dec(.06,66))]),.7),(np.sin(2*np.pi*1180*T(.04))*dec(.04,110),.4)),.62)
for _i,_m in enumerate((74,76,78,81)):
    S['kag%d'%(_i+1)]=norm(add((cut(I('mar').get(_m-12,.95),.3,.14),.8),(cut(I('cel').get(_m,.9),.4,.2),.7),(cut(I('harp').get(_m-12,.9),.4,.2),.5)),.6)
    S['kar%d'%(_i+1)]=norm(add((cut(I('vib').get(_m,.95),.5,.25),.7),(cut(I('glock').get(_m+12,.8),.4,.2),.4),(cut(O('conh').get(.85,5),.06,.03),.45)),.56)
S['kumoS']=norm(add((sweep_nz(.7,300,3800)*np.interp(T(.7),[0,.1,.45,.7],[0,.9,.8,0]),.8),(cut(I('tb').get(45,.7),.7,.3),.55),(cut(O('tri').get(.9,-5),.7,.35),.5)),.6) # くもった鏡
S['tn_disco']=_t2('vib','rhodes',.6,.4); S['tn_flame']=_t2('nyl','mar',.65,.4)
