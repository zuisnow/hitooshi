# 「せーの」: 音声合成（HTS Voice "Mei"）を、WORLDで幼い声の高さ・声道の長さに作り変える
import numpy as np, pyopenjtalk as oj, pyworld as pw, soundfile as sf
from scipy.signal import resample_poly
from pyopenjtalk import extract_fullcontext
def base():
    x,sr=oj.tts('せーの！',speed=.9); x=np.asarray(x,float)/32768; return x,sr
def analyze(x,sr):
    f,t=pw.harvest(x,sr,f0_floor=120,f0_ceil=600); f=pw.stonemask(x,f,t,sr); return f,pw.cheaptrick(x,f,t,sr),pw.d4c(x,f,t,sr)
def warp(S,k): # 周波数軸をk倍に伸ばす＝声道を短く（幼く）する
    n=S.shape[1]; q=np.arange(n)/k; return np.exp(np.array([np.interp(q,np.arange(n),np.log(r+1e-16)) for r in S]))
def make(S,A,sr,segs,f0,k=1.27,g=((0,0),(1,0))): # segs: (元の始, 終, 新しい長さ)
    fr=[];
    for a,b,d in segs: n=int(d/.005); fr+=list(np.linspace(a/.005,b/.005,n,endpoint=False))
    fr=np.array(fr); i=np.floor(fr).astype(int); w=(fr-i)[:,None]; S2=np.exp(np.log(S[i])*(1-w)+np.log(S[i+1])*w); A2=A[i]*(1-w)+A[i+1]*w; t=np.arange(len(fr))*.005
    f=np.interp(t,*zip(*f0)); f=np.where(np.interp(t,*zip(*f0))<60,0,f*(1+.008*np.sin(2*np.pi*5.5*t))); S2=warp(S2,k); A2=np.array([np.interp(np.arange(A.shape[1])/k,np.arange(A.shape[1]),r) for r in A2])
    y=pw.synthesize(f,S2.copy(order='C'),A2.copy(order='C'),sr); e=np.interp(np.arange(len(y))/sr,*zip(*g)); y=y*e; return resample_poly(y,147,160) if sr==48000 else y
def seeno():
    x,sr=base(); f,S,A=analyze(x,sr)
    # 「せ」の息は拍の前、母音が拍ちょうどに来る（前に出す長さは .07 と .055 秒）
    se=make(S,A,sr,[(.447,.517,.07),(.517,.685,.33)],[(0,0),(.069,0),(.07,455),(.15,500),(.30,520),(.4,505)],g=[(0,0),(.02,.75),(.07,.95),(.12,1),(.33,.85),(.4,0)])
    no=make(S,A,sr,[(.70,.755,.055),(.755,.885,.30)],[(0,560),(.055,620),(.12,690),(.2,660),(.355,540)],g=[(0,0),(.012,.8),(.06,1),(.22,.9),(.355,0)])
    return se/np.abs(se).max(),no/np.abs(no).max()
if __name__=='__main__':
    a,b=seeno()
    for n,x in(('see',a),('noo',b)): print(n,len(x)/44100,'重心Hz',round((np.abs(np.fft.rfft(x))**2*np.fft.rfftfreq(len(x),1/44100)).sum()/(np.abs(np.fft.rfft(x))**2).sum())); 
