# 効果音だけを書き出し直す（曲と練習ループはそのまま）
s=open('/home/claude/mus/sfx.py',encoding='utf8').read(); i=s.index("enc(np.concatenate(buf),'sfx'"); exec(s[:s.index('\n',i)])
p='/home/claude/game/audio/map.json'; m=json.load(open(p)); old=m['sfx']; m['sfx']=pos; json.dump(m,open(p,'w')); print('長さが変わった音',[k for k in pos if abs(old.get(k,[0,-1])[1]-pos[k][1])>1e-4])
for k in('geroA','geroY'):
    x=S[k].mean(1); X=np.abs(np.fft.rfft(x,SR))**2; f=np.arange(len(X)); print(k,'長さ%.2f 重心%dHz'%(len(x)/SR,(X*f).sum()/X.sum()),'帯域',[round(float(X[a:b].sum()/X.sum()),2) for a,b in((0,300),(300,1000),(1000,2000),(2000,8000))],'立ち上がり%dms'%(np.argmax(np.abs(x)>.5*np.abs(x).max())/SR*1000))
