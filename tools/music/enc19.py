# 効果音・練習ループ・曲のうち、指定したステージだけを書き出す: python3 enc16.py（ワールド16）
NS=['takkyu','hanabi','roka']; MX=['mix19']
L_=open('/home/claude/mus/sfx.py',encoding='utf8').read().split('\n'); at=lambda a:next(i for i,l in enumerate(L_) if l.startswith(a))
i0=at("enc(np.concatenate(buf),'sfx'"); exec('\n'.join(L_[:i0+3])); k=at('def loop('); e=next(i for i in range(k+1,len(L_)) if L_[i] and not L_[i].startswith((' ','\t')))
CP={}; exec('\n'.join(L_[k:e])); L={}; import songj; W17=()
for l in open('/home/claude/mus/loops2.py',encoding='utf8'):
    if l.startswith("for _n in('yubi'"): exec(l.replace("('yubi','tango','kiss','fan')+W17",str(tuple(NS))))
import songs9; NEWS=['bossa2']; _l2=open('/home/claude/mus/loops2.py',encoding='utf8').read().split('\n'); exec('\n'.join(l for l in _l2 if l.startswith(('_bp','def _bp','for _n in NEWS'))))
exec('\n'.join(L_[at('def lean('):at('META={}')])); B2=1; HT=json.load(open('/home/claude/mus/hits.json')); BP={n:(songj.SONG[n]['bpm'],songj.SONG[n].get('bl',4)) for n in NS+MX}
p='/home/claude/game/audio/map.json'; m=json.load(open(p)); m['sfx']=pos; m['loops'].update(L); C=json.load(open('/home/claude/mus/ch.json'))
BP['bossa2']=(150,4)
for n in NS+MX+['bossa2']: x,_=sf.read(f'/home/claude/mus/{n}.wav',dtype='float32'); x=lean(n,x); enc(lead(x),n,['-q:a','2']); m['len'][n]=len(x)/SR; m['ch'][n]=C[n]
m['ch'].update(CP); json.dump(m,open(p,'w')); print(L,list(CP),len(pos))
