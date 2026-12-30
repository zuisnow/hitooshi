# 曲の主旋律を控える(音は作らない)。押した音の高さを、これに合わせる
import sys,json; sys.path.insert(0,'/home/claude/mus')
import numpy as np, eng
R=[]; F=[0]; n_=eng.Song.note; m_=eng.Song.mel
def touch(s,k,beat):
    x=s.tr(k); i=min(len(x)-2,max(0,int(s.T(beat)*eng.SR))); x[i]+=.1; x[i+1]-=.1
def note(s,k,ins,beat,m,dur,vel=.7,g=None,hum=3,*a,**kw): touch(s,k,beat); R.append((float(beat),float(dur),int(round(m)),k,F[0]))
def mel(s,*a,**k):
    F[0]+=1
    try: return m_(s,*a,**k)
    finally: F[0]-=1
eng.Song.note=note; eng.Song.mel=mel; eng.Song.hit=lambda s,k_,o=None,beat=0,*a,**k:touch(s,k_,beat if isinstance(beat,(int,float,np.floating)) else 0); eng.Song.put=lambda s,k_,x=None,beat=0,*a,**k:touch(s,k_,beat)
import render,hook,songs8,songs9,sequels,heavy
def none(*a,**k): raise RuntimeError('ここまで')
heavy.heavy=none; heavy.from_hook=none; hook.thick=none
L={}
def take(n,f):
    R.clear(); F[0]=0
    try: f()
    except BaseException as e: err=repr(e)[:60]
    top={}
    for b,d,m,k,me in R:
        pr=3 if k=='lead' and n not in OLD else 2 if k in('lead','lead2','syn') else 1 if me else 0
        if not pr: continue
        b=round(b*24)/24; c=top.setdefault(b,{}); c.setdefault(pr,[]).append((m,d))
    out=[]
    for b in sorted(top):
        v=top[b][max(top[b])]; m,d=max(v); out.append([round(b,3),round(d,3),m])
    L[n]=out; print(n,len(out),err if not out else '', [k for k in sorted({k for *_,k,_ in R})][:14],flush=True)
OLD=()
if __name__=='__main__':
    from inspect import signature
    np.seterr(all='ignore'); import warnings; warnings.simplefilter('ignore')
    def h9(n): songs9.BAR.clear() if hasattr(songs9,'BAR') else 0; songs8.BAR.clear(); songs9.song(n)
    for n in 'kaba maki yagi panda jizo ashika kappa tako sento bijutsu yuki tokoro dango kingyo tapza hiyoko kai whale hyaku mochi clock'.split(): take(n,lambda:hook.go([n]))
    for n in 'mix4 mix2 mix3 mix5 mix'.split(): take(n,lambda:(songs8.BAR.clear(),songs8.song(n)))
    for n in 'roket ahiru rakko kani ninja hanko hebi daruma kitsu shishi fugu bou mogu hamu mix6 mix7 mix8 mix9 mix10'.split(): take(n,lambda:h9(n))
    for n in sequels.USE: take(n+'2',lambda:sequels.run([n]))
    json.dump(L,open('leads.json','w'),separators=(',',':'))
