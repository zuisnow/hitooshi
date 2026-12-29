# 声の効果音。元はKokoro-82M（Apache 2.0）の合成音声。声の作り直し（ボコーダー）はせず、切り出し・重ね・わずかな早回しだけ
#  seeno_src: jf_tebukuro 'seːno!' speed .5 / yo_src: jm_kumo 'joʔ!' speed 1.0
import numpy as np, soundfile as sf
from fractions import Fraction
from scipy.signal import resample_poly
V='/home/claude/mus/voice/'
def rs(y,sr,k): q=Fraction(44100/(sr*k)).limit_denominator(400); return resample_poly(y,q.numerator,q.denominator) # k倍の早回し
def cutx(x,sr,a,b,g,k=1.): y=x[int(a*sr):int(b*sr)]; return rs(y*np.interp(np.arange(len(y))/sr,*zip(*g)),sr,k)
def seeno():
    x,sr=sf.read(V+'seeno_src.wav')
    se=cutx(x,sr,0,.47,[(0,0),(.01,1),(.38,1),(.47,0)]); no=cutx(x,sr,.515,.80,[(0,0),(.02,1),(.19,1),(.245,.5),(.285,0)])
    return se/np.abs(se).max(),no/np.abs(no).max()
def yo(): x,sr=sf.read(V+'yo_src.wav'); z=cutx(x,sr,.05,.37,[(0,0),(.01,1),(.28,1),(.32,0)],1.06); return z/np.abs(z).max()
def onset(x,sr): e=np.array([np.sqrt((x[i:i+240]**2).mean()) for i in range(0,len(x)-240,120)]); return int(np.argmax(e>.5*e.max()))*120/sr
def crowd(w,parts,pre,d,tail): # 何人かの声を、母音の頭でそろえて重ねる。kは早回し（体の小ささ・張り）
    o=0
    for v,g,ms,k in parts:
        x,sr=sf.read(V+f'{w}_{v}.wav'); a=onset(x,sr); x=np.pad(x,(int(.3*sr),int(.6*sr))); a+=.3; p=pre*k; D=d*k; z=cutx(x,sr,a-p-ms/1000,a+D-ms/1000,[(0,0),(.006,1),(p+D-tail*k,1),(p+D,0)],k); n=int((pre+d)*44100)-200; o=o+z[:n]/np.abs(z).max()*g
    return o/np.abs(o).max()
def soya(): return crowd('soya',(('jm_kumo',1,0,1.3),('jm_kumo',.6,9,1.42),('jf_alpha',.6,5,1.04),('jf_tebukuro',.35,-6,1.)),.06,.35,.05)
def hey(): return crowd('hey',(('jm_kumo',1,0,1.35),('jm_kumo',.6,10,1.5),('jf_alpha',.55,5,1.08),('jf_gongitsune',.45,-7,1.1),('jf_tebukuro',.3,3,1.)),.05,.27,.06)
if __name__=='__main__':
    for n,z in zip(('see','noo','yo','soya','hey'),(*seeno(),yo(),soya(),hey())): e=[int(100*np.sqrt((z[j:j+1323]**2).mean())) for j in range(0,len(z)-1323,1323)]; print(n,round(len(z)/44100,3),e)
