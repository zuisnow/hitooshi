from themes import *; import json,subprocess
r=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
def st(x): return np.stack([x,x],1).astype(np.float32) if x.ndim==1 else x.astype(np.float32)
def nz(d): return r.standard_normal(int(d*SR))
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x,axis=0)
def dec(d,k): return np.exp(-T(d)*k)
def add(*a):
    n=max(len(x) for x,_ in a); o=np.zeros((n,2),np.float32)
    for x,g in a: o[:len(x)]+=st(x)*g
    return o
def norm(x,p=.8,fade=.01):
    x=st(x); x=x/np.abs(x).max()*p; f=int(fade*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; return x
def cut(x,d,rel=.05): return env(x,d,rel)
def glide(f0_,f1,d,k): t=T(d); f=f1+(f0_-f1)*np.exp(-t*k); return np.sin(2*np.pi*np.cumsum(f)/SR)
def voice(path,f0s,d,amp):
    n=int(d*SR); t=np.arange(n)/n; f=np.interp(t,*zip(*f0s)); ph=2*np.pi*np.cumsum(f)/SR; x=np.zeros(n)
    F=[np.interp(t,[p[0] for p in path],[p[1][i] for p in path]) for i in range(3)]
    for k in range(1,40):
        fk=f*k; g=sum(a/(1+((fk-F[i])/(b))**2) for i,(a,b) in enumerate(((1,90),(.6,120),(.25,180)))); x+=g*np.sin(k*ph)/k**.35*(fk<9000)
    x+=.05*bp(nz(d),1500,6000); return x*np.interp(t,*zip(*amp))
S={}
S['man']=norm(add((cut(O('clv').get(.7,-9),.09),.5),(bp(nz(.05),700,3500)*dec(.05,90),.6),(glide(240,120,.09,60)*dec(.09,45),.5)),.6)
S['kid']=norm(add((cut(O('bgh').get(.8,5),.09),.7),(bp(nz(.03),2000,7000)*dec(.03,150),.25)),.6)
S['gran']=norm(add((cut(O('ss2').get(.8,-4),.14),.6),(glide(190,110,.16,40)*dec(.16,26),.6)),.65)
S['dash']=norm(add((cut(O('bgl').get(.9,7),.08),.7),(bp(nz(.04),1500,6000)*dec(.04,100),.4)),.6)
t=T(.13); a=np.minimum(1,t/.003)*np.minimum(1,(.13-t)/.02)
S['pi']=norm(add(((np.sin(2*np.pi*1864.7*t)+.25*np.sin(4*np.pi*1864.7*t))*a,.3),(cut(O('ss2').get(.6,5),.08),.45)),.45)
t=T(.34); b=sum(np.sin(2*np.pi*f*k*t)/k for f in(155,164) for k in(1,2,3,5,7)); S['ng']=norm(bp(b,120,2500)*np.minimum(1,(.34-t)/.03),.5)
S['kara']=norm(add((cut(O('ss2').get(.5,-7),.12),.6),(bp(nz(.06),400,1800)*dec(.06,60),.5)),.45)
S['pound']=norm(add((cut(O('taiko').get(.9,2),.5,.2),.75),(bp(nz(.09),300,2500)*dec(.09,38),.45),(glide(200,62,.25,30)*dec(.25,13),.8)),.85)
S['flip']=norm(add((bp(nz(.07),900,5000)*dec(.07,55),.6),(glide(700,260,.1,45)*dec(.1,30),.45),(cut(O('conh').get(.8,3),.12,.06),.3)),.62)
S['kati']=norm(cut(O('clv').get(.95,3),.25,.1),.6); S['kane']=norm(cut(O('agh').get(.9,2),.3,.2),.5)
S['oni']=norm(voice([(0,(300,2100,2700)),(.3,(400,1300,2400)),(.6,(480,850,2400)),(1,(450,800,2300))],[(0,120),(.25,165),(1,105)],.2,[(0,0),(.08,1),(.6,.9),(1,0)]),.55)
S['ouch']=norm(voice([(0,(800,1300,2500)),(1,(500,900,2400))],[(0,420),(.2,560),(1,260)],.32,[(0,0),(.05,1),(.6,.7),(1,0)]),.5)
def wh(br):
    d=5.2; t=T(d); f=440*(1-.06*np.exp(-t*16))*(1+.004*np.sin(2*np.pi*5*t)*np.minimum(1,t/.8)); ph=2*np.pi*np.cumsum(f)/SR; x=0
    for k,w in enumerate((1,.42*br,.2*br,.09*br,.05*br),1): x=x+w*np.sin(k*ph+.5*k)*(1+.12*np.sin(2*np.pi*(.7+.3*k)*t))
    x=x+.35*np.sin(ph/2); x=x+.05*bp(nz(d),500,2500); return x*np.minimum(1,t/.035)
W1=st(wh(.6)); W1=W1*.6+rev(W1,2.2)*.5; S['call']=norm(W1,.42,.3); W2=st(wh(1.5)); S['sing']=norm(W2*.8+rev(W2,1.2)*.2,.46,.3)
S['spout']=norm(add((bp(nz(.55),1500,9000)*np.exp(-T(.55)*7)*np.minimum(1,T(.55)/.012),.6),(cut(I('cel').get(93,.8),.5,.3),.5),(glide(350,1100,.12,20)*dec(.12,20),.25)),.5)
S['dive']=norm(add((bp(nz(.18),300,1800)*dec(.18,20),.6),(glide(500,180,.16,25)*dec(.16,18),.5)),.4)
S['bubble']=norm(add((glide(220,500,.12,-9)*dec(.12,16),.6),(np.concatenate([np.zeros(3500),glide(260,620,.12,-9)*dec(.12,16)]),.5)),.5)
def bell():
    d=1.9; t=T(d); x=0; f=523.25
    for m,w,k in((.5,.16,1.6),(1,1,2.2),(2.0,.5,3.2),(3.01,.3,4.6),(4.2,.18,7),(5.43,.1,10),(6.8,.05,14)): x=x+w*np.exp(-t*k)*(np.sin(2*np.pi*f*m*t)+.5*np.sin(2*np.pi*f*m*1.0016*t))
    x=st(x*np.minimum(1,t/.0015)); return x*.75+rev(x,2.0)*.25
S['bell']=norm(add((bell(),1),(bp(nz(.05),300,1500)*dec(.05,60),.25)),.55,.2)
k=cut(I('koto').get(72,.9),1.3,.4); S['blow']=norm(add((k,.8),(bp(nz(.16),900,5000)*np.exp(-((T(.16)-.03)/.035)**2),.5)),.62,.1)
t=T(.7); S['ghost']=norm(add((voice([(0,(350,900,2300)),(1,(320,700,2300))],[(0,300),(.3,390),(1,210)],.7,[(0,0),(.2,1),(.7,.6),(1,0)]),.6)),.42); S['ghost']=norm(S['ghost']*.6+rev(S['ghost'],1.4)*.5,.42)
S['tick']=norm(cut(O('clv').get(.8,0),.12,.05),.6); S['tock']=norm(cut(O('clv').get(.8,-5),.12,.05),.5)
S['ui']=norm(cut(I('koto').get(81,.7),.25,.2),.4); S['go']=norm(add((cut(O('taiko').get(.9,3),.4,.2),.7),(cut(I('koto').get(74,.9),.5,.3),.5),(cut(I('koto').get(81,.9),.5,.3),.4)),.6)
S['poka']=norm(add((glide(300,120,.12,30)*dec(.12,28),.7),(bp(nz(.04),500,2500)*dec(.04,90),.3)),.4)

from themes4 import *
def sweep_nz(d,f0_,f1,q=.5):
    n=int(d*SR); x=nz(d); o=np.zeros(n); k=12
    for i in range(k):
        a,b=int(n*i/k),min(n,int(n*(i+1)/k)+400); f=f0_*(f1/f0_)**(i/(k-1)); y=bp(x,f*(1-q/2),min(f*(1+q/2),20000)); w=np.zeros(n); w[a:b]=1; w=np.convolve(w,np.hanning(801)/400,'same'); o+=y*w
    return o
cl=lambda p,d=.3:cut(I('glock').get(p,.8),d,.2)
t=T(.72); S['slide']=norm(add((cl(91,.12),.35),(sweep_nz(.72,900,3800)*(.25+.75*(t/.72)**1.6)*np.minimum(1,(.72-t)/.02),.6),(np.sin(2*np.pi*(500+700*(t/.72)**1.5)*t)*.12*(t/.72),.5)),.5)
t=T(.34); S['slideq']=norm(add((cl(98,.12),.5),(sweep_nz(.34,2200,7000)*(.2+.8*(t/.34)**1.4)*np.minimum(1,(.34-t)/.015),.6)),.5)
S['cork']=norm(add((glide(260,900,.07,-14)*dec(.07,40),.9),(bp(nz(.03),900,5000)*dec(.03,120),.5)),.62)
S['catch']=norm(add((cl(103,.3),.4),(cut(O('trm').get(.7,3),.15,.1),.5),(bp(nz(.03),2500,8000)*dec(.03,140),.3)),.45)
S['wari']=norm(add((bp(nz(.5),2500,12000)*dec(.5,14),.5),(cl(101,.3),.3),(np.concatenate([np.zeros(2600),cl(106,.3)[:,0]]),.3),(np.concatenate([np.zeros(5200),cl(97,.3)[:,0]]),.3)),.5)
S['toss']=norm(cut(O('agh').get(.8,0),.18,.1),.5)
def whi(f): 
    def g(t): return f(t)
    return g
def whistle(d,fa):
    t=T(d); f=fa(t/d); ph=2*np.pi*np.cumsum(f)/SR; x=np.sin(ph)*(1+.25*np.sin(2*np.pi*28*t))+.25*np.sin(2*ph)+.16*bp(nz(d),1800,6000); return x*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
S['pi1']=norm(whistle(.11,lambda u:2300+0*u),.42); S['pi2']=norm(whistle(.09,lambda u:2750+0*u),.42)
S['piL']=norm(whistle(.78,lambda u:1500+1300*np.sin(np.pi*u)),.4)
S['boing']=norm(add((glide(170,420,.22,-5)*dec(.22,13),.7),(cut(O('conh').get(.9,2),.2,.1),.55),(bp(nz(.03),800,4000)*dec(.03,120),.25)),.6)
S['bota']=norm(add((glide(190,70,.2,20)*dec(.2,14),.8),(bp(nz(.06),200,1200)*dec(.06,50),.4)),.55)
S['cog1']=norm(cut(O('clv').get(.9,-2),.12,.06),.55); S['cog2']=norm(cut(O('ss2').get(.8,2),.12,.06),.55); S['cogR']=norm(cut(O('trm').get(.9,-2),.16,.08),.5); S['cogR2']=norm(cut(O('agl').get(.9,0),.14,.08),.5)
S['poppo']=norm(add((cut(O('clv').get(.7,-4),.06,.03),.5),(glide(500,900,.06,-10)*dec(.06,30),.5)),.42)
S['bane']=norm(sum(np.sin(2*np.pi*f*T(.5)*(1+.05*np.sin(2*np.pi*17*T(.5))))*dec(.5,9) for f in(310,467,622)),.42)
S['moku']=norm(add((glide(420,300,.16,40)*dec(.16,24),.8),(cut(O('ss2').get(.8,-6),.12,.06),.35)),.62); S['rin']=norm(cut(O('tri').get(.7,-7),.35,.25),.42)
g=int(.17*SR); sn=np.zeros((int(4.2*SR),2),np.float32)
for i in range(24):
    y=cut(I('vlnpz').get([60,64,67,71][i%4] if i%2==0 else 72,.6),.12,.08)*.7; a=i*g; sn[a:a+len(y)]+=y[:max(0,len(sn)-a)]
S['shinobi']=norm(sn,.34)
S['pita']=norm(add((cut(O('taiko').get(.9,4),.3,.2),.7),(cut(O('clv').get(.9,2),.1,.05),.4)),.62)
S['kora']=norm(voice([(0,(400,850,2300)),(.45,(420,900,2300)),(.55,(750,1200,2400)),(1,(700,1150,2400))],[(0,130),(.3,150),(.5,210),(1,110)],.34,[(0,0),(.04,1),(.42,.8),(.5,.35),(.56,1),(.8,.8),(1,0)]),.55)
S['asa']=norm(add((cl(86,1.4),.5),(cl(90,1.4),.4),(cl(93,1.4),.4),(cl(98,1.4),.4),(cut(O('taiko').get(.9,2),.6,.3),.6),(cut(I('koto').get(74,.9),1.2,.4),.5)),.75)
# 3組目
S['oke']=norm(add((cut(O('clv').get(.8,-10),.16,.08),.6),(glide(520,430,.14,40)*dec(.14,30),.5)),.55); S['okeL']=norm(add((cut(O('clv').get(.9,-16),.2,.1),.5),(glide(300,215,.2,40)*dec(.2,20),.8)),.6); S['okeH']=norm(add((cut(O('clv').get(.8,-4),.14,.07),.6),(glide(860,760,.1,40)*dec(.1,38),.5)),.5)
S['pocha']=norm(add((glide(420,1500,.13,-9)*dec(.13,20),.7),(bp(nz(.2),700,4000)*dec(.2,22),.35)),.45)
kp=add((glide(640,560,.22,30)*dec(.22,18),.6),(cut(O('clv').get(.9,-7),.18,.1),.5)); S['kapo']=norm(kp*.7+rev(np.concatenate([kp,np.zeros((int(.5*SR),2),np.float32)]),1.1)[:len(kp)]*.4,.55)
S['suber']=norm(add((glide(700,180,.3,6)*dec(.3,8),.5),(bp(nz(.35),600,5000)*dec(.35,12),.5)),.5)
S['ton']=norm(add((cut(O('conl').get(.8,0),.2,.1),.7),(cut(O('ss2').get(.7,-3),.1,.05),.35)),.55); S['ten']=norm(add((cut(O('clv').get(.7,5),.09,.04),.7),(cut(O('bgh').get(.7,6),.09,.04),.4)),.45); S['don']=norm(cut(O('taiko').get(.95,0),.6,.3),.7)
t=T(2.4); S['gyu']=norm(sum(np.sin(2*np.pi*np.cumsum(120*k*(1+.35*np.minimum(1,t/1.4)))/SR)/k for k in(1,2,3,4))*(.55+.45*np.sign(np.sin(2*np.pi*np.cumsum(11+7*np.minimum(1,t))/SR)))*np.minimum(1,t/.02),.16,.1); S['gyu']=bq(S['gyu'],'lp',1800)
S['nyu']=norm(add((sweep_nz(.26,700,4500)*dec(.26,6),.7),(glide(180,620,.18,-6)*dec(.18,12),.6),(cut(O('conh').get(.9,5),.12,.06),.4)),.6); S['toki']=norm(add((cut(O('clv').get(.9,8),.07,.03),.5),(bp(nz(.04),2000,9000)*dec(.04,90),.5)),.45); S['bocha']=norm(add((glide(260,90,.22,16)*dec(.22,13),.7),(bp(nz(.25),300,2500)*dec(.25,18),.5)),.55)
S['rinY']=norm(add((cut(O('slb').get(.9,0),.25,.15),.8),(cut(O('tri').get(.5,0),.15,.1),.3)),.5); S['kon']=norm(voice([(0,(500,900,2400)),(.5,(700,1100,2500)),(1,(450,850,2300))],[(0,430),(.25,640),(1,380)],.14,[(0,0),(.05,1),(.6,.8),(1,0)]),.45)
S['mok']=norm(add((cut(O('clv').get(.8,-8),.1,.05),.6),(glide(360,300,.09,40)*dec(.09,40),.6)),.5); S['hyu']=norm(whistle(.34,lambda u:900+1500*np.sin(np.pi*u*.8))*.4+sweep_nz(.34,900,4200)*1.2,.42)
S['tobu']=norm(add((glide(210,560,.16,-7)*dec(.16,15),.7),(bp(nz(.09),1200,7000)*dec(.09,40),.4)),.5); S['zubo']=norm(add((glide(170,60,.25,14)*dec(.25,11),.9),(bp(nz(.3),500,5000)*dec(.3,14),.5)),.6)
kn=add((cl(88,1.2),.7),(cl(95,.9),.25)); S['kin']=norm(kn*.75+rev(kn,1.8)*.35,.45); S['pachi']=norm(add((bp(nz(.02),1500,9000)*dec(.02,200),.8),(cut(O('ss2').get(.9,3),.07,.03),.6),(glide(300,140,.08,40)*dec(.08,40),.5)),.55); S['jiji']=norm(bp(b,200,4000)[:int(.3*SR)]*(.5+.5*np.sign(np.sin(2*np.pi*23*T(.3)))),.35)
# 追加の3つ
S['bon']=norm(add((glide(330,150,.16,26)*dec(.16,20),.8),(cut(O('conm').get(.8,3),.16,.08),.45)),.55); S['fuwa']=norm(sum(np.sin(2*np.pi*np.cumsum(k*(300+430*(T(.7)/.7)**.8)*(1+.03*np.sin(2*np.pi*7*T(.7))))/SR)*w for k,w in((1,1),(2,.25)))*np.minimum(1,T(.7)/.012)*np.exp(-T(.7)*3.2),.42)
S['kero']=norm(voice([(0,(500,1000,2400)),(.5,(620,1500,2500)),(1,(480,900,2300))],[(0,150),(.4,230),(1,170)],.15,[(0,0),(.04,1),(.35,.35),(.5,1),(1,0)]),.5)
S['boyo']=norm(add((glide(190,460,.2,-6)*dec(.2,13),.7),(cut(O('conh').get(.9,0),.18,.1),.5),(bp(nz(.05),500,2500)*dec(.05,70),.2)),.6); S['bashan']=norm(add((bp(nz(.45),500,6000)*dec(.45,9)*np.minimum(1,T(.45)/.006),.8),(glide(240,80,.2,16)*dec(.2,14),.5)),.55)
S['buun']=norm(sweep_nz(.42,500,2600)*np.minimum(1,T(.42)/.004)*(.55+.45*np.sin(2*np.pi*13*T(.42)))+np.pad(bp(nz(.04),900,4000)*dec(.04,80),(0,int(.42*SR)-int(.04*SR)))*1.4,.5)
S['kyun']=norm(add((sweep_nz(.5,1800,7000)*np.minimum(1,T(.5)/.004),.6),(cut(O('anv').get(.7,5),.35,.2),.5)),.45); S['gogo']=norm(add((cut(O('t2').get(.95,-2),.45,.2),.8),(bp(nz(.3),80,600)*dec(.3,9),.5)),.65)
wd=add((cut(O('clv').get(.95,-14),.16,.08),.7),(cut(O('rs2').get(.95,-2),.22,.12),.6),(bp(nz(.09),600,6000)*dec(.09,42),.7),(glide(230,75,.2,28)*dec(.2,15),.9)); S['pakan']=norm(wd,.8)
S['guu']=norm(sum(np.sin(2*np.pi*np.cumsum(70*k*(1+.8*np.minimum(1,T(1.6)/1.1)))/SR)/k for k in range(1,6))*np.minimum(1,T(1.6)/.05),.2,.1); S['dogan']=norm(add((wd,.8),(cut(O('taiko').get(.98,-2),.9,.4),.8),(cut(O('anv').get(.8,-4),.3,.2),.25),(bp(nz(.35),200,5000)*dec(.35,11),.45)),.88); S['gon']=norm(add((cut(O('anv').get(.9,-7),.5,.3),.7),(glide(170,90,.2,20)*dec(.2,12),.5)),.5)
S['pera']=norm(bp(nz(.16),2200,10000)*(.4+.6*np.abs(np.sin(2*np.pi*19*T(.16))))*dec(.16,14)+np.pad(cut(O('clv').get(.6,9),.05,.02)[:,0]*.5,(0,int(.16*SR)))[:int(.16*SR)],.5); S['dosu']=norm(add((glide(180,60,.22,22)*dec(.22,14),1),(bp(nz(.08),200,1500)*dec(.08,45),.5)),.68)
S['mee']=norm(voice([(0,(450,1900,2600)),(.2,(600,1800,2600)),(1,(560,1700,2500))],[(0,300),(.15,360),(.8,340),(1,280)],.38,[(0,0),(.05,1),(.8,.8),(1,0)])*(.62+.38*np.sin(2*np.pi*15*T(.38))),.45); S['chirin']=norm(add((cl(100,.18),.7),(cl(107,.14),.35)),.45)
S['petan']=norm(add((glide(260,95,.13,34)*dec(.13,22),.9),(cut(O('ss2').get(.95,-3),.12,.06),.6),(bp(nz(.05),700,5000)*dec(.05,75),.5)),.72); S['musha']=norm(np.concatenate([bp(nz(.09),900,5000)*dec(.09,25),np.zeros(1600),bp(nz(.09),700,4000)*dec(.09,25),np.zeros(1600),bp(nz(.12),500,3500)*dec(.12,20)]),.45)
# パンダ
S['pasu']=norm(add((glide(420,250,.12,34)*dec(.12,26),.7),(bp(nz(.1),1500,8000)*dec(.1,42),.5),(cut(O('conm').get(.7,6),.1,.05),.3)),.55); S['hane']=norm(add((cut(O('clv').get(.95,-1),.12,.06),.8),(bp(nz(.03),1200,6000)*dec(.03,120),.3)),.52); S['haneA']=norm(add((voice([(0,(350,1900,2600)),(.4,(750,1300,2600)),(1,(600,1100,2500))],[(0,330),(.4,520),(1,470)],.2,[(0,0),(.05,1),(.6,.8),(1,0)]),.6),(cut(O('clv').get(.8,-1),.1,.05),.45)),.52)
S['awa']=norm(add((np.sin(2*np.pi*np.cumsum(420+620*np.linspace(0,1,int(.5*SR))**1.5+25*np.sin(2*np.pi*11*T(.5)))/SR)*np.minimum(1,T(.5)/.006)*np.exp(-T(.5)*4),.7),(cl(98,.3),.25)),.46)
S['patan']=norm(add((bp(nz(.06),900,6000)*dec(.06,70),.7),(glide(320,130,.13,34)*dec(.13,24),.7),(cut(O('conh').get(.95,2),.14,.07),.45)),.66); S['pusu']=norm(add((sweep_nz(.4,3500,700)*dec(.4,6),.7),(glide(420,140,.3,7)*dec(.3,8),.3)),.45)
# 集団ワールド
def vo(f0s,d,F=((420,1900,2600),(700,1250,2500)),n=4,sp=.05): return sum(voice([(0,F[0]),(.35,F[1]),(1,F[1])],[(t,f*2**(k*sp-.07)) for t,f in f0s],d,[(0,0),(.05,1),(.6,.8),(1,0)]) for k in range(n))
S['see']=norm(vo([(0,300),(.4,330),(1,320)],.24,((380,2000,2700),(420,1950,2700))),.55); S['noo']=norm(vo([(0,340),(.3,470),(1,430)],.24,((420,900,2500),(480,900,2500))),.58)
def yo_():  # 低い男の声。胸に響く「よっ」
    d=.27; f=[(0,104),(.2,150),(.5,142),(1,92)]; F0,F1=(255,2050,2650),(410,780,2350); x=sum(voice([(0,F0),(.26,F1),(1,F1)],[(t,q*k) for t,q in f],d,[(0,0),(.04,1),(.62,.9),(.82,.25),(1,0)])*a for k,a in((1,1),(1.012,.6),(.985,.6)))
    return add((x/np.abs(x).max(),.85),(glide(150,95,d,6)*dec(d,9),.22))
S['yo']=norm(yo_(),.66)
S['koro']=norm(add((cut(O('t2').get(.9,3),.16,.08),.7),(bp(nz(.14),200,1400)*dec(.14,24),.5),(cut(O('clv').get(.7,-9),.08,.04),.35)),.55)
S['gyuD']=norm(sum(np.sin(2*np.pi*np.cumsum(k*(95+22*np.sin(2*np.pi*7*T(2.6))))/SR)/k for k in(1,2,3,4))*(.6+.4*np.sin(2*np.pi*14*T(2.6)))*np.minimum(1,T(2.6)/.01),.26,.1); S['marD']=norm(add((glide(420,170,.12,30)*dec(.12,24),.8),(bp(nz(.05),600,4000)*dec(.05,70),.4)),.55)
S['ponD']=norm(add((glide(180,640,.2,-6)*dec(.2,13),.8),(cut(O('conh').get(.95,5),.14,.07),.5),(cl(98,.3),.3)),.62); S['hopD']=norm(add((glide(240,520,.13,-9)*dec(.13,18),.8),(cut(O('conh').get(.9,2),.12,.06),.5)),.58)
S['teke']=norm(add((cut(I('sham').get(74,.95),.2,.1),.8),(cut(O('agh').get(.9,2),.14,.08),.4)),.58); S['soya']=norm(vo([(0,360),(.25,500),(1,440)],.2,((480,900,2500),(760,1250,2500))),.55)
S['shan']=norm(add((bp(nz(.05),1000,7000)*dec(.05,60),.6),(cut(O('tamb').get(.95,0),.18,.1),.6),(cut(I('sham').get(67,.9),.16,.08),.4)),.6)
S['zak']=norm(add((bp(nz(.07),700,5000)*dec(.07,45),.7),(glide(180,80,.09,40)*dec(.09,34),.6)),.42); S['pipi']=norm(whistle(.14,lambda u:2100+0*u),.45); S['pipH']=norm(whistle(.2,lambda u:2500+500*u),.48); S['paa']=norm(add((cut(I('tpst').get(72,.95),.3,.12),.7),(cut(I('tpst').get(76,.95),.3,.12),.6)),.55); S['paH']=norm(add((cut(I('tpst').get(77,.95),.34,.12),.7),(cut(I('tpst').get(81,.95),.34,.12),.6)),.58)
S['zakY']=norm(add((bp(nz(.08),600,6000)*dec(.08,42),.7),(glide(230,85,.11,36)*dec(.11,28),.8),(cut(O('ss2').get(.8,-2),.08,.04),.35)),.62)
S['tapA']=norm(add((cut(O('ss2').get(.95,6),.08,.04),.8),(bp(nz(.02),3000,11000)*dec(.02,180),.5)),.5); S['tapB']=norm(add((cut(O('clv').get(.95,9),.07,.03),.7),(bp(nz(.02),3500,12000)*dec(.02,180),.4)),.48); S['tapY']=norm(add((cut(O('ss2').get(.98,2),.1,.05),.8),(bp(nz(.03),2000,9000)*dec(.03,120),.6),(glide(320,160,.06,40)*dec(.06,45),.5)),.62)
S['tn_dango']=norm(add((cut(I('mar').get(79,.9),.7,.3),.7),(cut(I('hn').get(67,.8),.4,.2),.35)),.5,.1); S['tn_kingyo']=norm(add((cut(I('sham').get(79,.95),.6,.3),.7),(cut(I('koto').get(79,.9),.8,.4),.4)),.5,.1); S['tn_hiyoko']=norm(add((cut(I('flst').get(79,.95),.25,.1),.7),(cut(I('mar').get(79,.8),.4,.2),.4)),.5,.1); S['tn_tapza']=norm(add((cut(I('vib').get(79,.9),.7,.3),.7),(cut(I('piano').get(79,.8),.5,.3),.4)),.5,.1)
S['sara']=norm(add((sweep_nz(.42,1500,5200)*np.minimum(1,T(.42)/.02)*np.exp(-T(.42)*5),.8),(glide(700,1100,.1,16)*dec(.1,26),.35),(cut(O('clv').get(.6,2),.06,.03),.3)),.5)
S['koto']=norm(add((cut(O('clv').get(.95,-7),.12,.06),.8),(glide(520,300,.09,30)*dec(.09,34),.5)),.56); S['kyuu']=norm(add((vo([(0,520),(.4,860),(1,800)],.16,((300,2300,3000),(320,2100,2900)),n=2),.8),(cut(O('clv').get(.8,4),.07,.03),.35)),.56)
S['zuru']=norm(add((cut(O('clv').get(.95,5),.06,.03),.7),(cut(O('ss2').get(.8,6),.06,.03),.4),(np.concatenate([np.zeros(int(.03*SR)),sweep_nz(.13,900,3200)*dec(.13,12)]),.55)),.62); S['tn_kappa']=norm(add((cut(I('vib').get(79,.9),.7,.3),.7),(cut(I('koto').get(79,.9),.7,.35),.45)),.5,.1)
S['tn_panda']=norm(add((cut(I('koto').get(79,.9),1.,.5),.7),(cut(I('mar').get(79,.8),.6,.3),.5)),.5,.1)
# 押した音の音程。場面ごとに楽器が違う (基準はG5=79)
def tn(k,m=79,d=1.1,g=.5): x=cut(I(k).get(m,.85),d,.5); return x*g
S['tn_kai']=norm(add((tn('rhodes'),.8),(cl(91,.7),.35)),.5,.1); S['tn_mochi']=norm(tn('koto',79,1.2),.5,.1); S['tn_tako']=norm(tn('vib',79,1.),.48,.1); S['tn_ashika']=norm(add((tn('mar'),.8),(tn('nyl',67),.45)),.5,.1); S['tn_clock']=norm(add((tn('cel',91),.5),(cut(I('flst').get(79,.9),.3,.1),.6)),.5,.1)
S['tn_jizo']=norm(tn('gtr',67,.8),.45,.1); S['tn_sento']=norm(add((tn('kal'),.8),(tn('org',79,.12),.3)),.5,.1); S['tn_tokoro']=norm(add((tn('vlnpz'),.8),(tn('koto',91,.5),.25)),.5,.1); S['tn_yuki']=norm(add((cl(91,1.),.6),(tn('mbox',79),.5)),.46,.1); S['tn_bijutsu']=norm(tn('piano',79,1.5),.55,.1)
S['tn_kaba']=norm(tn('nyl',79,1.),.5,.1); S['tn_maki']=norm(add((tn('tpst',79,.35),.6),(tn('gtr',67,.5),.5)),.46,.1); S['tn_yagi']=norm(add((tn('piano',79,.9),.8),(cl(91,.7),.3)),.5,.1)
# ジングル
def jing(f,bpm,bars,lv_=None):
    s=Song(bpm,bars,4,2.2); f(s); return master(submix(s,lv_ or {},dict(k=.02,b=0),1.6),-15)
def jf(s):
    for q,m in enumerate((67,66,65)): 
        for o,i in((0,'tbst'),(12,'tpst')): s.note('br',I(i),q*.75,m-12+o,.4,.7)
    for m in(36,48,55,60,64-1): s.note('p',I('piano'),2.25+.25,m,2,.6)
    s.hit('k',O('k1'),2.5,.8); s.hit('d',O('s1'),2.5,.6)
def jo(s):
    for t,m in((0,72),(.5,75),(1,79),(1.5,77),(2.5,75)): s.note('v',I('vib'),t,m,.5 if t<2 else 2,.8); s.note('f',I('fl'),t,m,.45 if t<2 else 1.8,.7)
    for t,c in((0,KA[0]),(1.5,KA[1]),(2.5,[51,58,62,67,70])):
        for m in c: s.note('r',I('rhodes'),t,m,.9 if t<2 else 2.5,.6)
    for t,m in((0,32),(1.5,34),(2.5,39)): s.note('b',I('bass'),t,m,.8 if t<2 else 2,.85); s.hit('k',O('k1'),t,.8)
    s.hit('d',O('s1'),1,.7); s.hit('d',O('s1'),2,.6)
def jg(s):
    for t,c in((0,(70,74,77)),(.5,(70,74,77)),(.75,(72,75,80)),(1.5,(73,77,82)),(2.5,(75,79,82,87))):
        for m in c: s.note('br',I('tpst') if t<2 else I('tp'),t,m-0,.2 if t<2 else 2.6,.9)
        s.note('tb',I('tbst') if t<2 else I('tb'),t,c[0]-12,.2 if t<2 else 2.6,.9); s.hit('k',O('k2'),t,.95)
        for m in c: s.note('st',I('vln'),t,m+(0 if m>78 else 12),.2 if t<2 else 2.8,.7,atk=.01)
    for t,m in((0,34),(.75,32),(1.5,30),(2.5,39)): s.note('b',I('bass'),t,m,.5 if t<2 else 2.6,.9)
    s.pat('d',O('s2'),1.5,'xxXX',vel=.9); s.hit('c',O('cr2'),2.5,.9); s.hit('c',O('taiko'),2.5,.9)
    for q,m in enumerate((63,67,70,75,79,82,87,91)): s.note('h',I('harp'),2.5+q*.12,m,3,.7)
J={}
J['j_bad']=jing(jf,132,1.6); J['j_ok']=jing(jo,120,1.8,dict(b=1.2,k=1.1)); J['j_great']=jing(jg,126,2,dict(b=1.2,k=1.2,tb=.8,st=.7,h=.6))
for k,v in J.items(): S[k]=norm(v*.8,min(.8,np.abs(v).max()*.8),.3)
# スプライト
pos={}; cur=int(.5*SR); buf=[np.zeros((cur,2),np.float32)]; buf[0][int(.1*SR)]=.95
for k,x in S.items():
    pos[k]=[round((cur-int(.1*SR))/SR,5),round(len(x)/SR,5)]; g=int(.12*SR); buf+= [x,np.zeros((g,2),np.float32)]; cur+=len(x)+g
def enc(x,name,q):
    sf.write('/tmp/a.wav',np.clip(x,-1,1),SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/a.wav','-c:a','libmp3lame',*q,f'/home/claude/game/audio/{name}.mp3'],check=True)
def lead(x): h=np.zeros((int(.5*SR),2),np.float32); h[int(.1*SR)]=.95; return np.concatenate([h,x])
enc(np.concatenate(buf),'sfx',['-b:a','160k'])
# ループ(練習・タイトル)
CP={}
def loop(f,bpm,bpb,bars,name,mixf,lv_,snd,t60=1.4,lufs=-18):
    CHS.clear(); s=Song(bpm,bars*2+1,bpb,1); f(s,0); CP[name]=sorted(q for q in CHS if q[0]<bars*bpb-.01); f(s,bars*bpb); f(s,2*bars*bpb) if False else None; mixf(s); x=submix(s,lv_,snd,t60); x=master(x,lufs)
    n=int(round(bars*bpb*s.sp*SR)); y=x[n:2*n].copy(); y=np.concatenate([y,x[2*n:2*n+int(.0*SR)]]) ; tail=x[2*n:2*n+int(.4*SR)]; y[:len(tail)]+=0; z=np.concatenate([y,y[:int(.3*SR)]])
    enc(lead(z),name,['-b:a','128k']); return n/SR
def p_kai(s,b): kai(s,b,4,'A',mel=False,brass=False,lvl=.6)
def p_mochi(s,b): mochi(s,b,4,'A',v=.7,fill=False)
def p_whale(s,b): whale(s,b,8,'A',lvl=0 if False else 1,harp=False)
def p_hyaku(s,b): hyaku(s,b,4,1)
def p_title(s,b):
    kai(s,b,8,'B',mel=False,brass=False,lvl=.6,drums=False); s.pat('perc',O('shk'),b,'x.o.x.o.x.o.x.o.'*8,vel=.4); s.pat('kick',O('k1'),b,'X.......x.X.....'*8,vel=.7); s.pat('snare',O('ss1'),b,'....X.......X..g'*8,vel=.6); s.mel('lead2',I('vib'),b,MB,.55)
L={}
def p_tako(s,b): tako(s,b,8,'A',mel=0)
def p_ashika(s,b): samba(s,b,4,'A',mel=0,lvl=1,fill=False)
def p_clock(s,b): clock(s,b,8,'A',mel=0,lvl=1)
def p_jizo(s,b): jizo(s,b,8,'B',mel=0,lvl=1,fill=False)
Fl=dict(kick=1.1,snare=.8,bass=1.2,hat=.35,perc=.35,gtr=.35,keys=.9,lead2=.6); Fs=dict(kick=.01,bass=0,snare=.12,keys=.2,lead2=.35,gtr=.1)
L['p_kai']=loop(p_kai,116,4,4,'p_kai',mixfunk,Fl,Fs)
L['p_mochi']=loop(p_mochi,128,4,4,'p_mochi',mixmochi,dict(kick=1.1,snare=.8,bass=1.2,hat=.35,taiko=.6,kane=.2,sham=.6,koto=.4,str=.4),dict(kick=.02,bass=0,taiko=.2))
L['p_whale']=loop(p_whale,108,3,8,'p_whale',mixwhale,dict(pno=1.,cb=.9,str=.6,cel=.3,perc=.2),dict(pno=.25,cb=.05,str=.4),2.2)
L['p_hyaku']=loop(p_hyaku,86,4,4,'p_hyaku',mixhyaku,dict(kick=1.1,snare=.8,sub=1.5,hat=.35,pno=.8,bell=.3,stab=.3),dict(sub=0,kick=.03,pno=.3),1.8)
L['title']=loop(p_title,100,4,8,'title',mixfunk,Fl,Fs,1.6,-17)
L['p_tako']=loop(p_tako,152,4,8,'p_tako',mixtako,LT,ST); L['p_ashika']=loop(p_ashika,116,4,4,'p_ashika',mixsamba,LS,SS); L['p_clock']=loop(p_clock,264,7,8,'p_clock',mixclock,LC,SC); L['p_jizo']=loop(p_jizo,164,4,8,'p_jizo',mixjizo,LJ,SJ)
def p_sento(s,b): sento(s,b,4,'A',mel=0,lvl=1)
def p_tokoro(s,b): tokoro(s,b,4,'A',mel=0,lvl=1)
def p_yuki(s,b): yuki(s,b,4,'A',mel=0,lvl=1)
def p_bijutsu(s,b): bijutsu(s,b,4,'A',lvl=1)
L['p_sento']=loop(p_sento,84,4,4,'p_sento',mixsento,LE,SE); L['p_tokoro']=loop(p_tokoro,124,4,4,'p_tokoro',mixtokoro,LO,SO); L['p_yuki']=loop(p_yuki,116,4,4,'p_yuki',mixyuki,LY,SY); L['p_bijutsu']=loop(p_bijutsu,104,4,4,'p_bijutsu',mixbiju,LB,SB_,1.8)
def p_kaba(s,b): kaba(s,b,4,'A',mel=0,lvl=1)
def p_maki(s,b): maki(s,b,4,'A',lvl=0,horn=0)
def p_yagi(s,b): yagi(s,b,4,'A',mel=0,lvl=1)
L['p_kaba']=loop(p_kaba,132,4,4,'p_kaba',mixkaba,LK,SK); L['p_maki']=loop(p_maki,112,4,4,'p_maki',mixmaki,LM,SM); L['p_yagi']=loop(p_yagi,124,4,4,'p_yagi',mixyagi,LG,SG)
from themes7 import *
for _n,(_f,_b) in FN.items(): L['p_'+_n]=loop(lambda s,b,_f=_f:_f(s,b,4,'A',lvl=1),_b,4,4,'p_'+_n,mix7,L7,S7)
def p_panda(s,b): panda(s,b,4,'A',mel=0,lvl=1)
L['p_panda']=loop(p_panda,136,4,4,'p_panda',mixpanda,LP,SP)
from render import *
from render3 import YB_
HT=json.load(open('/home/claude/mus/hits.json')); BP=dict(kai=(116,4),mochi=(128,4),mix=(132,4),tako=(152,4),ashika=(116,4),clock=(264,7),mix2=(132,4),sento=(84,4),tokoro=(124,4),yuki=(YB_,4),mix3=(128,4),kaba=(132,4),maki=(112,4),yagi=(124,4),panda=(136,4),mix4=(128,4),dango=(120,4),kingyo=(126,4),hiyoko=(132,4),tapza=(108,4),mix5=(116,4),kappa=(118,4))
def lean(n,x):
    # 打つ場所に、うすい打楽器を足して曲のほうから寄り添う
    if n not in BP: return x
    bp_,q=BP[n]; bars=len(YB_) if n=='yuki' else int(len(x)/SR*bp_/60/q)+1; s=Song(bp_,bars,q,1)
    for h,h2,sc in HT[n]:
        if sc in('whale','hyaku','jizo','bijutsu','joya','hinode','yukifin','matsuri','daien'): continue
        t=h if h2 is None else h2; s.hit('a',O('ss1'),t,.6,hum=0); s.hit('a',O('shk'),t,.7,g=.5,hum=0); s.hit('a',O('k1'),t,.5,g=.45,hum=0)
    y=s.tr('a'); y=y/np.abs(y).max()*.11; m=min(len(x),len(y)); z=x.copy(); z[:m]+=y[:m]; return limit(z,.89)
META={}
for n,q in dict(kai='2',mochi='2',whale='2',hyaku='2',mix='2',tako='2',ashika='2',clock='2',jizo='2',mix2='2',sento='2',tokoro='2',yuki='2',bijutsu='2',mix3='2',kaba='2',maki='2',yagi='2',panda='2',mix4='2',dango='2',kingyo='2',hiyoko='2',tapza='2',mix5='2',kappa='2').items():
    x,_=sf.read(f'/home/claude/mus/{n}.wav',dtype='float32'); x=lean(n,x); enc(lead(x),n,['-q:a',q]); META[n]=len(x)/SR
CP.update(json.load(open('/home/claude/mus/ch.json'))); json.dump(dict(sfx=pos,loops=L,len=META,ch=CP),open('/home/claude/game/audio/map.json','w'))
print(json.dumps(pos)); print(L)
