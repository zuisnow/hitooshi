# 指定した曲だけを書き出し直す（譜面の打つ場所を変えたあと。4拍子の曲用）: python3 enc1.py roket mix6
import sys; names=sys.argv[1:]
L_=open('/home/claude/mus/sfx.py',encoding='utf8').read().split('\n'); at=lambda a:next(i for i,l in enumerate(L_) if l.startswith(a))
exec(L_[0]); import songs9, inst
inst.OLD[0]=False
exec('\n'.join(L_[at('def enc('):at('enc(np.concatenate(buf)')])); exec('\n'.join(L_[at('def lean('):at('META={}')]))
HT=json.load(open('/home/claude/mus/hits.json')); BP={n:(songs9.SONG[n]['bpm'],4) for n in names}
for n in names:
    x,_=sf.read(f'/home/claude/mus/{n}.wav',dtype='float32'); enc(lead(lean(n,x)),n,['-q:a','2']); print(n,BP[n],len(HT[n]))
