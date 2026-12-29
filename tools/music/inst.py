from eng import *
_m={}
OLD=[False] # 押した音は、前からの楽器のまま
class Low: # 本物の音域より上は、1オクターブ下で吹く
    def __init__(s,i): s.i=i; s.rel=i.rel; s.top=i.ms[-1]+3
    def get(s,m,v=.8):
        while m>s.top: m-=12
        return s.i.get(m,v)
def G(p): return sorted(glob.glob(R+p))
def lay(rx,mp=None):
    def f(p):
        m=re.search(rx,os.path.basename(p)); return mp[m[1]] if mp else float(m[1])
    return f
NOTE=r'([A-G][#b]?-?\d)'
def I(n):
    if n in _m: return _m[n]
    if OLD[0] and n in('koto','vib','sax'): _m[n]=Inst(n,G(f"mjs/FluidR3_GM/{dict(koto='koto',vib='vibraphone',sax='alto_sax')[n]}-mp3/*.mp3"),r'^'+NOTE+r'\.',None,0,rel=dict(koto=.8,vib=.5,sax=.08)[n],tune=False); return _m[n]
    V='vsco/'
    D=dict(
     piano=lambda:Inst(n,G('sal/Samples/[A-G]*v*.flac'),r'^'+NOTE+'v',lay(r'v(\d+)\.'),0,rel=.25),
     rhodes=lambda:Inst(n,G('rho/jRhodes3d-st/*.flac'),r'__'+NOTE+'_',lay(r'_(\d)-ST'),0,rel=.12),
     bass=lambda:Inst(n,G('gbass/sustain/*.wav'),r'^([a-g]b?\d)',lay(r'_(pp|p|f|ff)_',dict(pp=0,p=1,f=2,ff=3)),None,rel=.05),
     bassst=lambda:Inst(n,G('gbass/staccato/*.wav'),r'([a-g]b?\d)_',None,None,rel=.05),
     gtr=lambda:Inst(n,G('bgg/Samples/green/ord/*.wav'),r'_([a-g]b?\d)_',lay(r'_(pp|p|mf|mp|f|ff)_',dict(pp=0,p=1,mp=2,mf=2,f=3,ff=4)),None,rel=.06),
     gst=lambda:Inst(n,G('bgg/Samples/green/stac/*.wav'),r'_([a-g]b?\d)_',None,None,rel=.04),
     harp=lambda:Inst(n,G(V+'Strings/Harp/*.wav'),r'_'+NOTE+'_',None,None,rel=.6),
     vln=lambda:Inst(n,G(V+'Strings/Violin Section/susVib/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.22),
     vlnsp=lambda:Inst(n,G(V+'Strings/Violin Section/Spic/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.1),
     vlnpz=lambda:Inst(n,G(V+'Strings/Violin Section/Pizz/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.3),
     vlntr=lambda:Inst(n,G(V+'Strings/Violin Section/Trem/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.2),
     vla=lambda:Inst(n,G(V+'Strings/Viola Section/susvib/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.25),
     vlc=lambda:Inst(n,G(V+'Strings/Cello Section/susvib/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.25),
     vlcsp=lambda:Inst(n,G(V+'Strings/Cello Section/spic/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.12),
     solo=lambda:Inst(n,G(V+'Strings/Solo Violin/Arco Vib/*.wav'),r'_'+NOTE+'_',lay(r'_(p|f)\.',dict(p=0,f=1)),None,rel=.15),
     cbp=lambda:Inst(n,G(V+'Strings/Solo Contrabass/Pizz/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.2),
     cbs=lambda:Inst(n,G(V+'Strings/Solo Contrabass/SusVib/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.25),
     tpst=lambda:Inst(n,G(V+'Brass/Trumpet/stac/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.08),
     tp=lambda:Inst(n,G(V+'Brass/Trumpet/susvib/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.1),
     tbst=lambda:Inst(n,G(V+'Brass/Tenor Trombone/stac/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.08),
     tb=lambda:Inst(n,G(V+'Brass/Tenor Trombone/sus/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.12),
     hnst=lambda:Inst(n,G(V+'Brass/F Horn/stac/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.1),
     tubaR=lambda:Inst(n,G(V+'Brass/Tuba/sus/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.15),
     tubast=lambda:Inst(n,G(V+'Brass/Tuba/stac/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.1),
     vib=lambda:Inst(n,glob.glob(R+'vcsl/Idiophones/Struck Idiophones/Vibraphone/**/Vibes_soft*.wav',recursive=True),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.6),
     koto=lambda:Inst(n,[f for f in sorted(glob.glob(R+'vcsl/Chordophones/Zithers/Dan Tranh/**/*.wav',recursive=True)) if re.search(r'#?\d_(mf|f|ff)_1',f)],r'^'+NOTE+'_',lay(r'\d_(mf|f|ff)_',dict(mf=0,f=1,ff=2)),None,rel=.7),
     bell=lambda:Inst(n,glob.glob(R+'vcsl/Idiophones/Struck Idiophones/Tubular Bells 1/**/*_f*.wav',recursive=True),r'_'+NOTE+'_',None,0,rel=1.5,tune=False),
     sax=lambda:Low(Inst(n,sorted(glob.glob(R+'vcsl/Aerophones/Reed Aerophones/Tenor Saxophone/**/*NV_Main*.wav',recursive=True)),r'_'+NOTE+'_',lay(r'_vl(\d)'),None,rel=.09)),
     hn=lambda:Inst(n,G(V+'Brass/F Horn/sus/*.wav'),r'_'+NOTE+'_',lay(r'_v(\d)'),None,rel=.25),
     fl=lambda:Inst(n,G(V+'Woodwinds/Flute/susvib/*.wav'),r'_'+NOTE+'_',None,None,rel=.1),
     flst=lambda:Inst(n,G(V+'Woodwinds/Flute/stac/*.wav'),r'_'+NOTE+'_',None,None,rel=.08),
     glock=lambda:Inst(n,G(V+'Percussion/Glock/*.wav'),r'_'+NOTE,None,None,rel=.8,tune=False),
     mar=lambda:Inst(n,G(V+'Percussion/Marimba/*.wav'),r'_'+NOTE+'_',None,None,rel=.5),
     **{k:(lambda q=q,rl=rl:Inst(n,G(f'mjs/FluidR3_GM/{q}-mp3/*.mp3'),r'^'+NOTE+r'\.',None,0,rel=rl,tune=False)) for k,q,rl in(
        ('sham','shamisen',.15),('shaku','shakuhachi',.12),('choir','choir_aahs',.35),('cel','celesta',.6),('kal','kalimba',.4),('mbox','music_box',.8))})
    _m[n]=D[n](); return _m[n]
def vk(a,b): return [(a,b),('mid_','%s_'%b)] 
def vd(sub,w):  # virtuosity kit: mid+oh+spot
    mk=lambda q:((('/mid/',f'/{q}/'),('/mid_',f'/{q}_')))
    return One([(f'vdr/Samples/mid/{sub}',w[0])]+[(mk(q),x) for q,x in zip(('oh','snaremic','kickmic'),w[1:]) if x])
def rd(sub,mics):
    a=mics[0][0]; return One([(f'rusty/Samples/{sub[0]}/{a}/{sub[1]}',mics[0][1])]+[(((f'/{a}/',f'/{q}/'),),w) for q,w in mics[1:]])
_o={}
def O(n):
    if n in _o: return _o[n]
    P='vdr/Samples/perc/mid/*/'
    D=dict(
     k1=lambda:vd('kick/*snon*',(.5,.15,0,1.2)), s1=lambda:vd('snare/*center*',(.5,.5,1.,0)), ss1=lambda:vd('snare/*crossstick*',(.5,.5,.8,0)), rs1=lambda:vd('snare/*rimshot*',(.5,.5,1,0)),
     hc1=lambda:vd('hh/*closed*',(.5,.9,0,0)), ho1=lambda:vd('hh/*open*',(.5,.9,0,0)), hh1=lambda:vd('hh/*half*',(.5,.9,0,0)), cr1=lambda:vd('crash/*crash_crash*',(.4,1,0,0)), rd1=lambda:vd('ride/*ride_ride*',(.6,.9,0,0)), rb1=lambda:vd('ride/*ride_bell*',(.6,.9,0,0)),
     k2=lambda:One([('rusty/Samples/kick_24/kick/kick/*',1.),((('/kick/k_','/oh/k_'),),.25)]), s2=lambda:rd(('snare_14/center','*'),[('top',1.),('btm',.5),('oh',.5)]), rs2=lambda:rd(('snare_14/rimshot','*'),[('top',1.),('btm',.4),('oh',.6)]), ss2=lambda:rd(('snare_14/sidestick','*'),[('top',1.),('oh',.5)]),
     hc2=lambda:rd(('hihat_14/tc','*'),[('cl',.7),('oh',.6)]), hl2=lambda:rd(('hihat_14/ho','*'),[('cl',.7),('oh',.6)]), ho2=lambda:rd(('hihat_14/open','*'),[('cl',.7),('oh',.6)]), cr2=lambda:rd(('crash_17/cr','*'),[('oh',1.),('cl',.4)]), rd2=lambda:rd(('ride_22/rd','*'),[('oh',1.),('cl',.5)]),
     t1=lambda:rd(('tom_18/mallet','*'),[('cl',1.),('oh',.6)]), t2=lambda:rd(('tom_22/mallet','*'),[('cl',1.),('oh',.6)]),
     shk=lambda:One([(P+'LShaker_Shake1D*',1)]), shu=lambda:One([(P+'LShaker_Shake1U*',1)]), tamb=lambda:One([(P+'Tamb1*',1)]), cow=lambda:One([(P+'Cowbell1*',1)]),
     conh=lambda:One([(P+'Conga_22*_101_*',1)]), conl=lambda:One([(P+'Tumba*_101_*',1)]), conm=lambda:One([(P+'Conga_17*_71_*',1)]), tri=lambda:One([(P+'Triangle1_Hit_*',1)]), trm=lambda:One([(P+'Triangle1_HitM*',1)]), clv=lambda:One([(P+'Claves*',1)]),
     slb=lambda:One([(P+'Sleigh*',1)]), agh=lambda:One([(P+'Agogo_High*',1)]), agl=lambda:One([(P+'Agogo_Low*',1)]), bgh=lambda:One([(P+'BongoH*',1)]), bgl=lambda:One([(P+'BongoL*',1)]), cab=lambda:One([(P+'Cabasa*',1)]), btree=lambda:One([(P+'BellTree*',1)]), vsl=lambda:One([(P+'Vibraslap*_71_*',1)]), whs=lambda:One([(P+'*Whistle_Short*',1)]),
     claps=lambda:One([('vcsl/Idiophones/Struck Idiophones/Claps/Clap_rr*',1)],rx=r'zz(\d)'), bd=lambda:One([('vcsl/Membranophones/Struck Membranophones/Bass Drum 1/*',1)],rx=r'_v(\d)'), clash=lambda:One([('vcsl/Idiophones/Struck Idiophones/Clash Cymbals 1/*ff*',1)],rx=r'zz(\d)'),
     taiko=lambda:One([('vsco/VSCO 1 Percussion/drums/other/ethnic/giant/mallet/*hit_ff*',1)],rx=r'zz(\d)'), tstk=lambda:One([('vsco/VSCO 1 Percussion/drums/other/ethnic/giant/sticks/*hit_f_*',1)],rx=r'zz(\d)'), trim=lambda:One([('vsco/VSCO 1 Percussion/drums/other/ethnic/giant/*rimshot*',1)],rx=r'zz(\d)'),
     gong=lambda:One([('vsco/VSCO 1 Percussion/varMetal/Gong/gong_hit_f.wav',1)]), cresc=lambda:One([('vsco/Percussion/susCymb1-cresc-M*',1)],rx=r'zz(\d)'), tub=lambda:One([('vsco/Percussion/TB_hit_C4*',1)],rx=r'zz(\d)'), anv=lambda:One([('vsco/Percussion/Anvil*',1)],rx=r'zz(\d)'))
    _o[n]=D[n](); return _o[n]
