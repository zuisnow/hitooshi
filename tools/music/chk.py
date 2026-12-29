import soundfile as sf,numpy as np,sys
from scipy.signal import butter,sosfilt
D=dict(kai=(116,4),mochi=(128,4),whale=(108,3),hyaku=(86,4),mix=(132,4))
for n,(b,p) in D.items():
    x,sr=sf.read(n+'.wav'); L=int(4*p*60/b*sr); m=x.mean(1)
    hi=sosfilt(butter(4,5000,'high',fs=sr,output='sos'),m); lo=sosfilt(butter(4,120,'low',fs=sr,output='sos'),m)
    r=lambda a:' '.join('%.0f'%(20*np.log10(np.sqrt((a[i:i+L]**2).mean())+1e-9)) for i in range(0,len(a)-L//2,L))
    print(n,'\n all',r(m),'\n low',r(lo),'\n hi ',r(hi))
    # タイミング: 各拍のオンセットずれ
    w=np.abs(sosfilt(butter(2,[2000,9000],'band',fs=sr,output='sos'),m)); h=int(sr*.001); e=w[:len(w)//h*h].reshape(-1,h).mean(1); e=np.convolve(e,np.ones(3)/3,'same'); d=np.maximum(0,e[4:]-e[:-4]); bs=60/b*1000; o=[]
    for k in range(16,int(len(e)/bs)-8):
        i=int(k*bs); s=d[i-40:i+40]; 
        if s.max()>np.percentile(d,97): o.append(np.argmax(s)-40+2)
    print(' onset offset ms: med %.0f p10 %.0f p90 %.0f n%d'%(np.median(o),*np.percentile(o,[10,90]),len(o)))
