# 続編: 元の曲を、速さと高さを変えて弾き直し、太鼓・16分のハット・アルペジオを足す
import sys, eng
#          元の速さ, 新しい速さ, 上げる半音
SEQ=dict(kaba=(132,148,3),maki=(112,132,2),kappa=(118,136,3),ashika=(116,130,2),yagi=(124,142,3),dango=(120,134,2),panda=(136,150,-2),jizo=(164,178,2),yuki=(116,138,2),tokoro=(124,136,3),mochi=(128,142,2))
USE=('kaba','ashika','dango','tokoro','mochi') # いま出しているもの。残りは先のワールド用
def run(names):
    import hook; from hook import np,Song,LEAD,CHS,O,I,submix,master,comp,bq,sat
    import render,render2,render3,render4,render5,render6,render7
    R_=(render7,render6,render5,render4,render3,render2,render); _o=render.out; TR=[0]; RA=[1.]
    i0,m0,n0=hook.init,hook.mel,hook.note
    def init(s,bpm,*a,**k): 
        bpm=[round(x*RA[0],3) for x in bpm] if hasattr(bpm,'__len__') else bpm*RA[0]; i0(s,bpm,*a,**k)
    def note(s,k,ins,beat,m,*a,**kw): return n0(s,k,ins,beat,m+TR[0],*a,**kw)
    def out2(x,n):
        tr=TR[0]; TR[0]=0; ra=RA[0]; RA[0]=1.
        for i,q in enumerate(CHS): CHS[i]=[q[0],[m+tr for m in q[1]]]
        z=hook.layer(x,n); z=hook.thick(z,n); a,k=hook.ST['args']; s=Song(*a,**k); ch=sorted(CHS); end=max(b for b,_ in ch)
        cf=[(p,q) for p,q,_,g in hook.CFG[n] if g>=.7]; bars=int(end//4)
        for i in range(4,bars):
            b=i*4; full=any(p<=b<q for p,q in cf); v=[c for t,c in ch if t<=b+.01][-1]; top=[m+12 if m<62 else m for m in v][-4:]
            s.pat('hat',O('hc1'),b,'XxxxXxxxXxxxXxxx',vel=.42); s.pat('kick',O('k1'),b,'X...X...X...X...',vel=.8,hum=.5); s.pat('perc',O('conh'),b,'..x..x.x..x..xx.',vel=.45)
            if full:
                for j in range(16): s.note('arp',LEAD,b+j*.25,top[(j*3)%len(top)]+(12 if j%8>5 else 0),.2,.7 if j%4 else .95,g=.5 if j%4 else .7)
                s.pat('low',O('taiko'),b,'X.....X.X...X.X.',vel=.8)
            if i%8==7: s.pat('low',O('s1'),b+2,'xxXxXXXX',vel=.7)
        s.t['arp']=bq(s.t['arp'],'hp',420) if 'arp' in s.t else s.tr('arp'); y=submix(s,dict(hat=.34,kick=.8,perc=.3,arp=.36,low=.55),dict(kick=.01,hat=.05,perc=.1,arp=.3,low=.05),1.4); m=min(len(z),len(y)); r=lambda q:np.sqrt((q.astype(np.float64)**2).mean()+1e-12)
        z=z[:m]+y[:m]*r(z)/r(y[:m])*.34; z=master(z,-13.8,hs=1.2,lowg=.5); _o(z,n+'2'); TR[0]=tr; RA[0]=ra
    Song.__init__=init; Song.mel=m0; Song.note=note
    for r in R_: r.out=out2
    for n in names:
        a,b,t=SEQ[n]; TR[0]=t; RA[0]=1.14 if n=='yuki' else b/a
        f=next(getattr(r,'s_'+n) for r in R_ if hasattr(r,'s_'+n)); hook.CHS.clear(); hook.ROOT.clear(); hook.NT.clear(); hook.ST['args']=None; hook.ST['mute']=[(p,q) for p,q,_,g in hook.CFG[n] if g>=.7]; f()
if __name__=='__main__': run(sys.argv[1:] or list(USE))
