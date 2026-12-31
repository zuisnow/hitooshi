# 続編と新作の練習ループ。続編は元の曲を速く・高くする
import songs9, sequels
_n0,_r0=Song.note,None
def _up(tr):
    def f(s,k,ins,beat,m,*a,**kw): return _n0(s,k,ins,beat,m+tr,*a,**kw)
    return f
for _n,(_f,_bar,_mx,_l,_s) in {k:v for k,v in dict(kaba=(p_kaba,4,mixkaba,LK,SK),maki=(p_maki,4,mixmaki,LM,SM),kappa=(lambda s,b:kappa(s,b,4,'A',lvl=1),4,mix7,L7,S7),ashika=(p_ashika,4,mixsamba,LS,SS),yagi=(p_yagi,4,mixyagi,LG,SG),dango=(lambda s,b:dango(s,b,4,'A',lvl=1),4,mix7,L7,S7),panda=(p_panda,4,mixpanda,LP,SP),jizo=(p_jizo,8,mixjizo,LJ,SJ),yuki=(p_yuki,4,mixyuki,LY,SY),tokoro=(p_tokoro,4,mixtokoro,LO,SO),mochi=(p_mochi,4,mixmochi,dict(kick=1.1,snare=.8,bass=1.2,hat=.35,taiko=.6,kane=.2,sham=.6,koto=.4,str=.4),dict(kick=.02,bass=0,taiko=.2))).items() if k in sequels.USE}.items():
    _b0,_b1,_tr=sequels.SEQ[_n]; Song.note=_up(_tr); L['p_'+_n+'2']=loop(_f,_b1,4,_bar,'p_'+_n+'2',_mx,_l,_s); Song.note=_n0; CP['p_'+_n+'2']=[[q[0],[m+_tr for m in q[1]]] for q in CP['p_'+_n+'2']]
NEWS='roket ahiru rakko kani ninja hanko hebi daruma kitsu shishi fugu bou mogu hamu yaki kame tanuki flam tsuri fune awao yado kitsu2 shiso bossa bossa2 oumu hata zou yomaw rinsho'.split()
_bp=lambda n: songs9.SONG[n]['bpm'] if n!='hamu' else 122
for _n in NEWS: L['p_'+_n]=loop(songs9.p_loop(_n),_bp(_n),4,3 if _n in('kame','bou') else 4,'p_'+_n,lambda s:None,dict(kick=1.2,snare=.9,bass=1.25,hat=.35,comp=.45,key=.6,str=.35,perc=.35,clap=.4,fx=.2),dict(kick=.01,bass=0,snare=.12,key=.16,str=.3))
import songm
for _n in('swan','raku','kang','hachi'): L['p_'+_n]=loop(songm.p_loop(_n),songm.SONG[_n]['bpm'],songm.SONG[_n]['L'],4,'p_'+_n,lambda s:None,dict(kick=1.2,snare=.8,bass=1.25,hat=.35,comp=.5,key=.6,str=.35,perc=.35,clap=.4,low=.5),dict(kick=.01,bass=0,snare=.12,key=.16,str=.3))
_YB=__import__('render3').YB_
BP2={**{k+'2':(v[1],4) for k,v in sequels.SEQ.items() if k in sequels.USE},**{k:(songs9.SONG[k]['bpm'],4) for k in NEWS+['mix6','mix7','mix8','mix9','mix10','mix12','mix14']}};
BP2.update({n:(songm.SONG[n]['bpm'],4) for n in('swan','raku','kang','mix11','mix13','hachi','mix15')})
import songj
W17=('samba','bar','dj','tala','disco','tako2','flame','kagami','takkyu','hanabi','roka')
for _n in('yubi','tango','kiss','fan')+W17: L['p_'+_n]=loop(songj.p_loop(_n),songj.SONG[_n]['bpm'],songj.SONG[_n].get('bl',4),4,'p_'+_n,lambda s:None,dict(kick=1.05,snare=.75,bass=1.3,bass2=.75,sub=.4,hat=.3,ride=.4,brush=.3,comp=.5,sp=.35,key=.6,gtr=.4,str=.35,perc=.3,fx=.2),dict(kick=.02,bass=0,bass2=0,sub=0,snare=.15,key=.2,str=.3))
BP2.update({n:(songj.SONG[n]['bpm'],4) for n in('yubi','tango','kiss','fan','mix16')+W17+('mix17','mix18','mix19')})
