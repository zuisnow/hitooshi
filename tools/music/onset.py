# 曲と合図音の「立ち上がり」が拍から何msずれているかを、MP3にした後のファイルで測る
import subprocess,numpy as np,json
from scipy.signal import butter,sosfiltfilt
SR=44100
def rd(n):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',f'/home/claude/game/audio/{n}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32)
def flux(x):
    h=44; out=0
    for lo,hi in((30,150),(150,800),(800,3000),(3000,10000)):
        y=np.abs(sosfiltfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)); y=y[:len(y)//h*h].reshape(-1,h).mean(1); y=np.convolve(y,np.hanning(7)/3,'same'); l=np.log(y+y.mean()*.1); out=out+np.maximum(0,l[3:]-l[:-3])
    return out,h/SR*1000
for n,b in dict(kai=116,mochi=128,whale=108,hyaku=86,mix=132,p_kai=116,p_mochi=128,p_whale=108,p_hyaku=86,tako=152,ashika=116,clock=264,jizo=164,mix2=132,p_tako=152,p_ashika=116,p_clock=264,p_jizo=164,sento=84,tokoro=124,bijutsu=104,mix3=128,p_sento=84,p_tokoro=124,p_yuki=116,kaba=132,maki=112,yagi=124,p_kaba=132,p_maki=112,p_yagi=124,panda=136,p_panda=136,mix4=128,dango=120,kingyo=126,hiyoko=132,tapza=108,mix5=116,p_dango=120,p_kingyo=126,p_hiyoko=132,p_tapza=108,kappa=118,p_kappa=118,kaba2=148,p_kaba2=148,ashika2=130,p_ashika2=130,dango2=134,p_dango2=134,tokoro2=136,p_tokoro2=136,mochi2=142,p_mochi2=142,roket=126,p_roket=126,ahiru=120,p_ahiru=120,rakko=118,p_rakko=118,kani=116,p_kani=116,ninja=134,p_ninja=134,hebi=124,p_hebi=124,daruma=128,p_daruma=128,yaki=120,p_yaki=120,shishi=132,p_shishi=132,kame=138,p_kame=138,fugu=126,p_fugu=126,bou=124,p_bou=124,tanuki=112,p_tanuki=112,p_hamu=122,mix6=138,mix7=130,mix8=134,mix9=144,mix10=138).items():
    x=rd(n); z=np.argmax(np.abs(x[:int(.3*SR)])); f,ms=flux(x[z+int(.4*SR):]); P=60/b*1000; W=int(min(60,P/ms*.4)); acc=np.zeros(2*W)
    for k in range(4,int(len(f)*ms/P)-4):
        i=int(round(k*P/ms))-1; 
        if i-W>=0 and i+W<len(f): acc+=np.minimum(f[i-W:i+W],3)
    j=np.argmax(acc); print(f'{n:8s} pulse {z/SR*1000:.1f}ms  onset vs beat {(j-W+1.5)*ms:+.0f} ms')
m=json.load(open('/home/claude/game/audio/map.json'))['sfx']; x=rd('sfx'); z=np.argmax(np.abs(x[:int(.3*SR)]))
for k,(o,d) in m.items():
    y=np.abs(x[z+int(o*SR):z+int((o+min(d,.4))*SR)]); print(k,'%.0f'%(np.argmax(y>.4*y.max())/SR*1000),end='  ')
