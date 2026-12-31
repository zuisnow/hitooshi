# ワールド16「大人の夜」：スイング・タンゴ・12/8のブルース・スロージャム。和音は9thまで重ね、リズム隊はブラシとウッドベース
import sys,re,json; import songs8; from songs8 import *
QL={'m9':(3,7,10,14),'maj9':(4,7,11,14),'9':(4,7,10,14),'7b9':(4,7,10,13),'m6':(3,7,9,14)}
STOP=[0]; OPEN=()
def cj(x):
    m=re.match(r'([A-G])([#b]?)(maj9|m9|m6|7b9|9)$',x); r=(dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[m[1]]+{'#':1,'b':-1,'':0}[m[2]])%12; pc=[(r+q)%12 for q in QL[m[3]]]
    v=sorted(n for n in range(54,68) if n%12 in pc)[:5]; return r,[r]+pc,v
SONG=dict(
 yubi=dict(bpm=104,f='swing',lead=('vib','tp'),key='piano',riff='vib',A='Cm9 Abmaj9 Cm9 G7b9 Fm9 Cm6 Ab9 G7b9',B='Fm9 Bb9 Ebmaj9 Cm9 Fm9 D7b9 G7b9 G7b9',C='Cm9 Fm9 Bb9 Ebmaj9 Abmaj9 D7b9 G7b9 Cm6',end='Dm6',
  mA='0,72 1.5,75 2,74 2.5,72 3.5,67|1,68 1.5,72 2.5,75|0,74 1.5,72 2,70 2.5,67|.5,68 1.5,71 2,74 3,77',mB='0,80 1.5,79 2,77 3,75|0,77 2,74|0,79 1.5,77 2,75 3,70|0,75 2,72',
  mC='0,79 1.5,77 2,75 3,72|0,80 1.5,79 2.5,77|0,77 1.5,75 2,74 3,70|0,79 2.5,74|0,75 .5,77 1,79 2.5,82|0,81 1.5,78 3,74|0,77 .5,79 1,80 2,83 3,79|0,84 2,79'),
 tango=dict(bpm=120,f='tango',lead=('solo','acc'),key='piano',riff='nyl',A='Dm6 Dm6 Gm6 A7b9 Dm6 Bb9 A7b9 Dm6',B='Gm9 C9 Fmaj9 Dm6 Gm6 E7b9 A7b9 A7b9',C='Dm6 Gm6 C9 Fmaj9 Bbmaj9 Gm6 A7b9 Dm6',end='Em6',
  mA='0,69 .5,74 1,77 2,76 2.5,74 3,73|0,74 1.5,69 2,65 3,69|0,70 .5,74 1,79 2,77 2.5,76 3,74|0,76 1.5,73 2,69',mB='0,82 2,79|0,79 1.5,76 3,72|0,77 1,81 2,84|0,81 3,77',
  mC='0,81 .75,82 1.5,81 2,77 3,74|0,79 .75,81 1.5,79 2,74|0,79 .75,81 1.5,82 2,84 3,79|0,81 1.5,77 3,72|0,82 .75,81 1.5,79 2,77 3,74|0,79 .75,77 1.5,76 2,74 3,70|0,73 .5,76 1,79 2,82 3,81|0,86 2,81'),
 bar=dict(bpm=96,f='blues',lead=('sax','vib'),key='rhodes',riff='cel',A='Gm9 Gm9 Cm9 D7b9 Gm9 Ebmaj9 D7b9 Gm6',B='Ebmaj9 Dm9 Cm9 Gm9 Ebmaj9 F9 Bbmaj9 D7b9',C='Cm9 F9 Bbmaj9 Ebmaj9 A7b9 D7b9 Gm9 G9',end='Am6',
  mA='0,74 1.667,72 2,70 3,67|.667,70 1,72 1.667,73 2,74|0,75 1.667,74 2,72 3,67|0,72 1,69 2,66',mB='0,79 1.667,77 2,75 3,74|0,77 2,74|0,75 1,79 2,82|0,81 1.667,79 2,74',
  mC='0,79 .667,75 1,79 2,82 3,79|0,81 1.667,79 2,77 3,72|0,77 .667,74 1,77 2,81 3,77|0,79 2,74|0,76 .667,73 1,76 2,79 3,85|0,84 1.667,81 2,78 3,75|0,74 .667,77 1,79 2,82 3,81|0,83 2,79'),
 fan=dict(bpm=100,f='slow',lead=('sax','fl'),key='rhodes',riff='harp',A='Fmaj9 E7b9 Am9 C9 Fmaj9 E7b9 Am9 Am6',B='Dm9 G9 Cmaj9 Am9 Dm9 E7b9 Am9 E7b9',C='Fmaj9 E7b9 Am9 Gm9 Fmaj9 E7b9 Am9 C9',end='Bm6',
  mA='.5,76 1,77 1.5,79 2.5,76|0,74 .5,76 1.5,71 2.5,68|0,72 1,71 1.5,69 2.5,64|.5,67 1,70 1.5,72 2.5,76',mB='0,81 1.5,79 2,77 3,76|0,77 1.5,74 2.5,71|0,79 1.5,76 2,74 3,71|0,72 2,76',
  mC='0,84 .75,83 1.5,81 2.5,79|0,80 .75,79 1.5,76 2.5,74|0,76 .75,79 1.5,84 2.5,83|0,82 1.5,79 2.5,74|0,81 .75,83 1.5,84 2.5,88|0,86 .75,83 1.5,80 2.5,76|0,79 .75,81 1.5,84 2.5,83|0,82 1.5,84 2.5,88'),
 kiss=dict(bpm=100,f='rap',lead=('sax','vib'),key='rhodes',riff='cel',A='Abmaj9 Gm9 Cm9 Bb9 Abmaj9 Gm9 Cm9 Cm6',B='Fm9 Gm9 Abmaj9 Bb9 Fm9 Gm9 Abmaj9 G7b9',C='Abmaj9 Bb9 Gm9 Cm9 Fm9 Bb9 Ebmaj9 G7b9',end='Dm6',
  mA='.5,75 .75,77 1.5,79 2.5,77 3.25,75|0,74 .75,70 1.5,74 2.5,77|.5,75 .75,74 1.5,72 2.5,67|0,70 .75,72 1.5,74 2.5,77 3.25,79',mB='0,80 1.5,79 2.25,77 3,75|0,77 1.5,74 2.5,70|0,79 1.5,82 2.5,80|0,77 1.5,79 2.5,82',
  mC='0,84 .75,82 1.5,84 2.25,79 3,82|0,80 .75,79 1.5,77 2.5,74|0,82 .75,79 1.5,82 2.25,86 3,82|0,79 1.5,75 2.5,72|0,80 .75,82 1.5,84 2.25,80 3,84|0,82 .75,80 1.5,77 2.5,82|0,79 .75,82 1.5,87 2.5,86|0,83 1.5,80 2.5,79'),
 samba=dict(bpm=126,f='samba',lead=('fl','tp'),key='piano',riff='vib',A='Fmaj9 D7b9 Gm9 C9 Fmaj9 Dm9 Gm9 C9',B='Bbmaj9 C9 Am9 Dm9 Gm9 A7b9 Dm9 C9',C='Fmaj9 Am9 Bbmaj9 C9 Dm9 Gm9 C9 Fmaj9',end='Fmaj9',
  mA='0,81 .75,79 1.5,77 2.5,76 3.5,74|1,78 1.75,79 2.5,81|0,82 .75,81 1.5,79 2.5,77 3.5,76|1,74 2,76 3,79',mB='0,82 1.5,81 2.5,79|0,76 1.5,79 2.5,84|0,84 1.5,83 2.5,79|0,77 2,81',
  mC='0,84 .75,84 1.5,81 2.5,84 3.5,86|0,84 1.5,81 2.5,79|0,82 .75,82 1.5,81 2.5,79 3.5,77|0,79 1.5,81 2.5,79|0,81 .75,81 1.5,82 2.5,84 3.5,86|0,82 1.5,81 2.5,79|0,84 .75,82 1.5,79 2.5,76 3.5,79|0,81 1.5,84 3,89'),
 dj=dict(bpm=102,f='rap',lead=('tp','vib'),key='rhodes',riff='cel',A='Dm9 Dm9 Gm9 A7b9 Bbmaj9 Gm9 A7b9 Dm6',B='Gm9 C9 Fmaj9 Bbmaj9 Gm9 E7b9 A7b9 A7b9',C='Bbmaj9 C9 Am9 Dm9 Gm9 C9 Fmaj9 A7b9',end='Em6',
  mA='.5,74 .75,77 1.5,81 2.5,79 3.25,77|0,76 1.5,74 2.5,69|.5,70 .75,74 1.5,79 2.5,77 3.25,74|0,73 1.5,76 2.5,79',mB='0,82 1.5,79 2.5,77|0,76 1.5,79 2.5,84|0,81 1.5,77 2.5,76|0,74 2,77',
  mC='0,86 .75,84 1.5,82 2.5,81 3.25,82|0,84 1.5,79 2.5,76|0,84 .75,83 1.5,81 2.5,79 3.25,81|0,77 1.5,81 2.5,86|0,82 .75,81 1.5,79 2.5,77 3.25,79|0,84 .75,82 1.5,81 2.5,79|0,81 1.5,84 2.5,89|0,88 1.5,85 2.5,81'),
 tala=dict(bpm=196,f='tala',bl=7,E=308,lead=('koto','fl'),key='gtr',riff='mar',A='D7b9 D7b9 Gm9 D7b9 Ebmaj9 D7b9 Cm9 D7b9',B='Gm9 Cm9 F9 Bbmaj9 Ebmaj9 Cm9 D7b9 D7b9',C='Gm9 F9 Ebmaj9 D7b9 Gm9 Cm9 D7b9 Gm6',end='D7b9',
  mA='0,74 3,75 5,78|0,79 3,78 5,75|0,74 2,75 3,79 5,82|0,81 3,78 5,74',mB='0,79 3,82 5,81|0,79 3,75 5,72|0,77 3,81 5,84|0,82 5,77',
  mC='0,86 3,82 5,79|0,81 2,79 3,77 5,72|0,79 3,82 5,87|0,86 2,84 3,81 5,78|0,79 3,82 5,86|0,87 3,84 5,79|0,81 2,82 3,84 5,87|0,86 3,82'),
 mix17=dict(bpm=126,f='samba',lead=('vln','vib'),key='piano',riff='vib',E=194,fin=128,A='Dm9 Gm9 C9 Fmaj9 Bbmaj9 Gm9 A7b9 Dm6',B='Gm9 C9 Fmaj9 Bbmaj9 Gm9 E7b9 A7b9 A7b9',C='Bbmaj9 C9 Am9 Dm9 Gm9 C9 Fmaj9 A7b9',T='D7b9 D7b9 Gm9 D7b9 Ebmaj9 D7b9 Cm9 D7b9',end='Em6',
  mA='0,81 .75,82 1.5,81 2.5,77 3.5,76|0,74 1.5,77 2.5,82|0,81 .75,79 1.5,76 2.5,79 3.5,84|0,81 1.5,79 2.5,77',mB='0,82 1.5,79 2.5,77|0,76 1.5,79 2.5,84|0,81 1.5,77 2.5,76|0,74 2,77',
  mC='0,86 .75,84 1.5,82 2.5,81 3.5,82|0,84 1.5,79 2.5,76|0,84 .75,83 1.5,81 2.5,79 3.5,81|0,77 1.5,81 2.5,86|0,82 .75,81 1.5,79 2.5,77 3.5,79|0,84 .75,82 1.5,81 2.5,79|0,81 1.5,84 2.5,89|0,88 1.5,85 2.5,81',mT='0,74 3,75 5,78|0,79 3,78 5,75|0,74 2,75 3,79 5,82|0,81 3,78 5,74'),
 disco=dict(bpm=124,f='disco',lead=('vln','tp'),key='rhodes',riff='vib',A='Am9 Dm9 G9 Cmaj9 Fmaj9 Dm9 E7b9 Am9',B='Fmaj9 G9 Am9 Am9 Fmaj9 G9 E7b9 E7b9',C='Am9 D9 Gmaj9 Cmaj9 Fmaj9 Dm9 E7b9 Am9',end='Bm6',
  mA='0,76 .5,76 1.5,74 2,72 3,69|0,77 .5,76 1.5,74 2.5,69|0,74 .5,74 1.5,71 2,69 3,67|0,67 1.5,71 2.5,76',mB='0,81 1.5,79 2.5,77|0,79 1.5,77 2.5,74|0,76 1,72 2,76 3,81|0,84 2,81',
  mC='0,84 .5,84 1,83 1.5,81 2.5,79 3,76|0,78 1.5,81 2.5,84|0,83 .5,83 1,81 1.5,79 2.5,78 3,74|0,76 1.5,79 2.5,83|0,81 .5,81 1,79 1.5,77 2.5,76 3,72|0,74 1.5,77 2.5,81|0,80 1,83 2,86 3,88|0,84 2,81'),
 tako2=dict(bpm=176,f='swing',lead=('tph','vib'),key='piano',riff='vib',A='Gm9 Cm9 F9 Bbmaj9 Ebmaj9 Cm9 D7b9 Gm6',B='Cm9 F9 Bbmaj9 Gm9 Cm9 A7b9 D7b9 D7b9',C='Gm9 C9 F9 Bbmaj9 Ebmaj9 A7b9 D7b9 Gm6',end='Am6',
  mA='0,74 .5,77 1.5,79 2.5,82|0,79 1,75 1.5,74 2.5,72|0,72 .5,75 1.5,77 2.5,81|0,77 1.5,74 3,70',mB='0,79 1.5,77 2.5,75|0,81 1.5,79 2.5,75|0,77 1,74 2,77 3,82|0,79 2,74',
  mC='0,86 .5,82 1.5,79 2.5,82 3,86|0,84 1.5,82 2.5,79|0,84 .5,81 1.5,77 2.5,81 3,84|0,82 1.5,77 2.5,74|0,79 .5,82 1.5,87 2.5,86 3,82|0,85 1.5,81 2.5,79|0,78 .5,81 1.5,84 2.5,87|0,86 2,79'),
 flame=dict(bpm=205,f='flame',bl=6,E=312,lead=('nyl','solo'),key='gtr',riff='mar',A='Am9 G9 Fmaj9 E7b9 Am9 G9 Fmaj9 E7b9',B='Dm9 G9 Cmaj9 Fmaj9 Dm9 Am9 Fmaj9 E7b9',C='Am9 G9 Fmaj9 E7b9 Dm9 Cmaj9 Fmaj9 E7b9',end='Am6',
  mA='0,76 2,77 3,76 5,74|0,74 3,71 5,74|0,72 2,74 3,72 5,69|0,68 3,71 5,74',mB='0,81 3,77 5,76|0,79 3,77 5,74|0,76 3,79 5,84|0,81 3,77',
  mC='0,88 3,84 5,83|0,83 2,81 3,79 5,83|0,84 2,83 3,81 5,77|0,80 3,83 5,86|0,89 3,86 5,84|0,83 2,81 3,79 5,76|0,77 2,79 3,81 5,84|0,83 3,80'),
 kagami=dict(bpm=104,f='slow',lead=('cel','fl'),key='rhodes',riff='harp',A='Bm9 Gmaj9 Em9 F#7b9 Bm9 C#m9 F#7b9 Bm6',B='Em9 A9 Dmaj9 Gmaj9 Em9 C#m9 F#7b9 F#7b9',C='Gmaj9 A9 Bm9 F#7b9 Gmaj9 Em9 F#7b9 Bm9',end='Bm6',
  mA='0,78 1,81 2,81 3,78|0,83 1,79 2,79 3,83|0,79 1,76 2,76 3,79|0,78 1.5,82 2.5,78',mB='0,83 2,79|0,81 2,76|0,78 1,81 2,86 3,81|0,79 2,74',
  mC='0,86 1,83 2,83 3,86|0,88 1,85 2,85 3,88|0,86 1,83 2,83 3,86|0,85 1.5,82 2.5,85|0,86 1,83 2,83 3,86|0,83 1,79 2,79 3,83|0,82 1,85 2,85 3,82|0,83 2,78'),
 mix18=dict(bpm=128,f='disco',lead=('vln','vib'),key='piano',riff='vib',E=200,fin=999,A='Bm9 Em9 A9 Dmaj9 Gmaj9 Em9 F#7b9 Bm9',B='Gmaj9 A9 Bm9 Bm9 Gmaj9 A9 F#7b9 F#7b9',C='Bm9 E9 Amaj9 Dmaj9 Gmaj9 Em9 F#7b9 Bm9',T='Bm9 A9 Gmaj9 F#7b9 Bm9 A9 Gmaj9 F#7b9',end='Bm6',
  mA='0,78 .5,78 1.5,76 2,74 3,71|0,79 .5,78 1.5,76 2.5,71|0,76 .5,76 1.5,73 2,71 3,69|0,69 1.5,73 2.5,78',mB='0,83 1.5,81 2.5,79|0,81 1.5,79 2.5,76|0,78 1,74 2,78 3,83|0,86 2,83',
  mC='0,86 .5,86 1,85 1.5,83 2.5,81 3,78|0,80 1.5,83 2.5,86|0,85 .5,85 1,83 1.5,81 2.5,80 3,76|0,78 1.5,81 2.5,85|0,83 .5,83 1,81 1.5,79 2.5,78 3,74|0,76 1.5,79 2.5,83|0,82 1,85 2,88 3,90|0,86 2,83',mT='0,90 3,86 5,85|0,85 2,83 3,81 5,85|0,86 2,85 3,83 5,79|0,82 3,85 5,88'),
 takkyu=dict(bpm=138,f='ska',lead=('tp','vib'),key='piano',riff='mar',A='Dmaj9 Bm9 Em9 A9 Dmaj9 Bm9 Em9 A9',B='Gmaj9 A9 F#m9 Bm9 Em9 E9 A9 A9',C='Gmaj9 A9 F#m9 Bm9 Em9 A9 Dmaj9 D9',end='Emaj9',
  mA='0,78 .5,81 1,78 1.5,74 2.5,76 3.5,78|0,74 1.5,73 2.5,71|0,76 .5,79 1,76 1.5,71 2.5,74 3.5,76|0,73 1.5,76 2.5,81',mB='0,83 1.5,81 2.5,79|0,81 1.5,76 2.5,73|0,78 1,81 2,85 3,81|0,83 2,78',
  mC='0,86 .5,86 1.5,83 2.5,86 3.5,88|0,85 1.5,81 2.5,76|0,85 .5,85 1.5,81 2.5,78 3.5,81|0,83 1.5,78 2.5,74|0,83 .5,83 1.5,79 2.5,83 3.5,86|0,85 1.5,83 2.5,81|0,86 .5,85 1.5,81 2.5,78 3.5,81|0,84 1.5,86 2.5,90'),
 hanabi=dict(bpm=116,f='wa',lead=('shaku','koto'),key='koto',riff='koto',A='Dm9 Fmaj9 Gm9 Am9 Dm9 Bbmaj9 Am9 Dm6',B='Bbmaj9 C9 Am9 Dm9 Gm9 Am9 Bbmaj9 A9',C='Bbmaj9 C9 Dm9 Dm9 Gm9 C9 Fmaj9 A7b9',end='Em6',
  mA='0,74 1,77 1.5,79 2.5,81|0,79 1.5,77 2.5,74|0,72 1,74 1.5,77 2.5,79|0,76 1.5,74 2.5,69',mB='0,82 1.5,81 2.5,77|0,79 2,84|0,81 1,79 2,76 3,72|0,74 2,77',
  mC='0,86 1.5,84 2.5,82|0,84 1.5,79 2.5,76|0,81 .5,82 1,81 2,77 3,81|0,86 2,81|0,82 1.5,81 2.5,79|0,79 1.5,84 2.5,86|0,88 1,86 2,84 3,81|0,85 1.5,88 2.5,85'),
 roka=dict(bpm=112,f='tango',lead=('cel','solo'),key='harp',riff='cel',A='C#m6 F#m6 C#m6 G#7b9 C#m6 Amaj9 G#7b9 C#m6',B='F#m9 B9 Emaj9 Amaj9 F#m6 D#7b9 G#7b9 G#7b9',C='C#m6 Amaj9 F#m6 G#7b9 C#m9 F#m9 G#7b9 C#m6',end='D#m6',
  mA='0,73 .5,76 1,80 2,79 3,76|0,78 1.5,75 2.5,73|0,76 .5,80 1,85 2,84 3,80|0,80 1.5,78 2.5,75',mB='0,81 1.5,80 2.5,78|0,83 1.5,81 2.5,78|0,80 1,83 2,88 3,83|0,85 2,81',
  mC='0,85 .5,84 1,85 2,80 3,76|0,81 1.5,80 2.5,76|0,81 .5,80 1,81 2,78 3,75|0,84 1.5,80 2.5,78|0,85 .5,84 1,85 2,88 3,85|0,81 1.5,85 2.5,90|0,87 .5,84 1,81 2,80 3,78|0,85 2,80'),
 mix19=dict(bpm=126,f='ska',lead=('vln','vib'),key='piano',riff='vib',E=200,fin=999,A='C#m9 Amaj9 F#m9 G#7b9 C#m9 Amaj9 B9 G#7b9',B='F#m9 B9 Emaj9 Amaj9 F#m9 D#7b9 G#7b9 G#7b9',C='Amaj9 B9 G#m9 C#m9 F#m9 B9 Emaj9 G#7b9',end='C#m6',
  mA='0,80 .5,83 1.5,85 2.5,83 3.5,80|0,81 1.5,80 2.5,76|0,78 .5,81 1.5,85 2.5,81 3.5,78|0,80 1.5,84 2.5,87',mB='0,81 1.5,85 2.5,88|0,87 1.5,83 2.5,78|0,80 1,83 2,88 3,83|0,85 2,81',
  mC='0,88 .5,88 1.5,85 2.5,88 3.5,90|0,87 1.5,83 2.5,78|0,87 .5,87 1.5,83 2.5,80 3.5,83|0,85 1.5,80 2.5,76|0,85 .5,85 1.5,81 2.5,85 3.5,88|0,87 1.5,85 2.5,83|0,88 .5,87 1.5,83 2.5,80 3.5,83|0,84 1.5,87 2.5,90'),
 mix16=dict(bpm=116,f='swing',lead=('vln','vib'),key='piano',riff='vib',E=200,fin=164,A='Cm9 Abmaj9 Cm9 G7b9 Fm9 Cm6 Ab9 G7b9',B='Fm9 Bb9 Ebmaj9 Cm9 Fm9 D7b9 G7b9 G7b9',C='Cm9 Fm9 Bb9 Ebmaj9 Abmaj9 D7b9 G7b9 Cm6',end='Dm6',
  mA='0,72 .5,75 1.5,79 2,77 3,75|0,75 1.5,72 2.5,68|0,74 .5,75 1.5,79 2,82 3,79|0,80 1.5,77 2.5,74',mB='0,80 1.5,79 2,77 3,75|0,77 2,74|0,79 1.5,82 2.5,86|0,84 2,79',
  mC='0,84 1.5,82 2,79 3,75|0,80 .5,79 1.5,77 2.5,72|0,82 1.5,80 2,77 3,74|0,79 1.5,82 2.5,86|0,84 1.5,82 2,79 3,75|0,81 1.5,78 2.5,74|0,77 .5,79 1.5,83 2,86 3,83|0,84 2,87'))
F0=[(0,16,'I'),(16,48,'A'),(48,80,'C'),(80,112,'A'),(112,144,'B'),(144,176,'C')]
FORM={n:[(a,b,p,SONG[n]['f']) for a,b,p in F0] for n in('yubi','tango','kiss','bar','fan')}
for n in('samba','dj'): FORM[n]=[(a,b,p,SONG[n]['f']) for a,b,p in F0]
FORM['tala']=[(a,b,p,'tala') for a,b,p in((0,14,'I'),(14,70,'A'),(70,126,'C'),(126,182,'A'),(182,238,'B'),(238,308,'C'))]
for n in('disco','tako2','kagami'): FORM[n]=[(a,b,p,SONG[n]['f']) for a,b,p in F0]
FORM['flame']=[(a,b,p,'flame') for a,b,p in((0,12,'I'),(12,60,'A'),(60,108,'C'),(108,156,'A'),(156,204,'B'),(204,252,'C'),(252,300,'B'),(300,312,'C'))]
for n in('takkyu','hanabi','roka'): FORM[n]=[(a,b,p,SONG[n]['f']) for a,b,p in F0]
FORM['mix19']=[(4,36,'A','ska'),(36,68,'C','samba'),(68,100,'A','wa'),(100,132,'B','tango'),(132,148,'C','ska'),(148,164,'C','samba'),(164,180,'C','wa'),(180,196,'C','tango'),(196,200,'C','ska')]
FORM['mix18']=[(4,36,'A','disco'),(36,68,'C','swing'),(68,100,'T','flame'),(100,132,'B','slow'),(132,148,'C','disco'),(148,164,'C','swing'),(164,180,'T','flame'),(180,196,'C','slow'),(196,200,'C','disco')]
FORM['mix17']=[(4,36,'A','samba'),(36,68,'C','blues'),(68,100,'A','rap'),(100,128,'T','tala'),(128,144,'C','samba'),(144,160,'B','blues'),(160,176,'C','rap'),(176,190,'T','tala'),(190,194,'C','samba')]
FORM['mix16']=[(4,36,'A','swing'),(36,68,'C','tango'),(68,100,'A','rap'),(100,132,'B','slow'),(132,148,'C','swing'),(148,164,'C','tango'),(164,180,'C','rap'),(180,196,'C','slow'),(196,200,'C','swing')]
SW={'.5':2/3,'.75':2/3,'.25':1/3}
def sw(t,f):
    if f not in('swing','blues'): return t
    b=int(t+1e-6); q=round(t-b,3); return b+{.5:2/3,.75:2/3,.25:1/3}.get(q,q)
BLF=dict(tala=7,flame=6); UM=dict(tala=.5,flame=2/3) # 1小節の拍数と、リミックスの中での1拍の長さ
def bandj(s,n,g,b,p,f,i,tr,first,last,big,H,M,lite=False,u=1):
    BL=BLF.get(f,4)*u
    C=[cj(x) for x in g['A' if p=='I' else p].split()]; r,pc,v=C[i%8]; nr=(C[(i+1)%8][0]+tr)%12; r=(r+tr)%12; pc=[(x+tr)%12 for x in pc]; v=[x+tr for x in v]; H[b]=(pc,v); reg(b,v)
    lo=r+36 if r<8 else r+24; full=p=='C' and not lite; K=I(g['key']); fi=lo+7 if (lo+7)%12 in pc else lo+6; na=nr+36 if nr<8 else nr+24
    cb=lambda t,m,d,vl=.95:(s.note('bass',I('cbp'),b+t,m,d,vl),s.note('bass2',I('bass'),b+t,m,d*.9,vl*.8))
    if first: crash(s,b,.45 if full else .3,'cr1')
    if f=='swing':
        w=[lo,lo+(3 if (r+3)%12 in pc else 4),fi,na+(1 if na<=lo+7 else -1)]; w=[x if x>=31 else x+12 for x in w]
        for t,m in enumerate(w): cb(t,m,.85,.95 if t%2==0 else .85)
        if last: cb(3+2/3,w[0]+7,.25,.7)
        for t in(0,1,1+2/3,2,3,3+2/3): s.hit('ride',O('rd1'),b+t,.62 if t in(1,3) else .45,hum=2)
        for t in(1,3): s.hit('hat',O('hc1'),b+t,.6,hum=1); s.hit('snare',O('s1' if full else 'ss1'),b+t,.8 if full else .55,hum=1)
        for t in(0,2): s.hit('kick',O('k1'),b+t,.9 if full else .6,hum=1)
        for t in range(4): s.hit('brush',O('shk'),b+t,.4); s.hit('brush',O('shu'),b+t+2/3,.3)
        for t,d in(((0,.5),(1+2/3,.9)) if i%2==0 else ((2/3,.4),(2+2/3,1.))):
            for q,m in enumerate(v): s.note('key',K,b+t,m,d,.62,ms=q*4)
        if full and i%2==1:
            for t in(1+2/3,3): [s.note('brass',I('tpst'),b+t,m+12 if m<60 else m,.18,.85) for m in v[-3:]]; s.note('brass',I('tbst'),b+t,lo+12,.2,.85)
    elif f=='tango':
        for t,m in((0,lo),(1.5,lo+12),(2,fi),(3,lo)): cb(t,m,.45)
        for t in(range(4) if i%2==0 else (0,.5,1.5,2,3)):
            for q,m in enumerate(v): s.note('comp',I('acc'),b+t,m,.2,.85 if t in(0,2) else .6,ms=q*3)
            for m in v[-3:]: s.note('sp',I('vlcsp'),b+t,m-12 if m-12>=40 else m,.2,.8 if t in(0,2) else .5)
        for t in(0,2): s.hit('kick',O('k1'),b+t,.9 if full else .7,hum=1)
        for t,vl in((0,.5),(.75,.4),(1.5,.7),(2,.45),(3,.75),(3.25,.35),(3.5,.45),(3.75,.55)): s.hit('snare',O('s1' if full or t>=3 else 'ss1'),b+t,vl*.8,hum=1)
        for t in(0,1,2,3): s.hit('hat',O('tamb'),b+t+.5,.35,hum=1)
        for t in(0,1.5,3): s.note('key',K,b+t,lo+12,.5,.6); s.note('key',K,b+t,lo+24,.5,.55)
        if last or i%4==3:
            for q in range(4): s.note('comp',I('acc'),b+3+q*.25,na+24-4+q,.2,.55+.1*q)
    elif f=='blues':
        for t,m in((0,lo),(1+2/3,lo),(2,fi),(3,lo+12 if lo<40 else lo),(3+2/3,na+1 if na<lo+8 else na-1)): cb(t,m,.6 if t%1<.1 else .28,.95 if t in(0,2) else .75)
        for t in range(12): s.hit('hat',O('hc1'),b+t/3,.5 if t%3==0 else .27,hum=2)
        for t,vl in((0,.9),(1+2/3,.55),(2,.8)): s.hit('kick',O('k1'),b+t,vl,hum=1)
        for t in(1,3): s.hit('snare',O('s1' if full else 'ss1'),b+t,.85 if full else .7,hum=1)
        for t in range(12):
            for q,m in enumerate(v[-3:] if t%3 else v): s.note('key',K,b+t/3,m,.3,.6 if t%3==0 else .36,ms=q*2)
        s.hit('brush',O('cab'),b+2,.3)
    elif f=='ska': # 裏で刻むギターとピアノ、走るベース、ラッパの合いの手
        for t,m in enumerate((lo,(lo+(4 if (r+4)%12 in pc else 3)),fi,fi+(2 if (fi+2)%12 in pc else 1),lo+12,fi,(lo+(4 if (r+4)%12 in pc else 3)),na+(1 if na<=lo+7 else -1))): s.note('bass2',I('bass'),b+t*.5,m if m>=31 else m+12,.42,.92 if t%2==0 else .8); (cb(t*.5,m,.4,.5) if t%2==0 else 0)
        for t in(0,2): s.hit('kick',O('k1'),b+t,.95,hum=1)
        s.hit('kick',O('k1'),b+2.75,.55,hum=1)
        for t in(1,3): s.hit('snare',O('s1'),b+t,.92,hum=1)
        for t in range(8): s.hit('hat',O('hc1'),b+t*.5,.5 if t%2 else .3,hum=1)
        for t in(.5,1.5,2.5,3.5):
            for q,m in enumerate(v): s.note('comp',I('gst'),b+t,m,.16,.75,ms=q*3); s.note('key',K,b+t,m,.18,.6)
        for t in((1.5,3.5) if i%2 else (0,.75,3)): 
            if full or p=='A': [s.note('brass',I('tpst'),b+t,m if m>=58 else m+12,.18,.85 if full else .55) for m in v[-3:]]; s.note('brass',I('tbst'),b+t,lo+12,.2,.8 if full else .5)
    elif f=='wa': # 祭りの大太鼓、鉦、つまびく琴
        for t,vl in((0,.98),(1.5,.6),(2,.85),(3,.55),(3.5,.7)): s.hit('kick',O('taiko'),b+t,vl,hum=1)
        s.hit('kick',O('k2'),b,.8,hum=0); s.hit('kick',O('k1'),b+2,.7,hum=0)
        for t,vl in((.5,.4),(1,.7),(2.5,.45),(2.75,.35),(3,.75)): s.hit('snare',O('ss2'),b+t,vl,hum=1)
        for t in range(8): s.hit('hat',O('tri') if t%4==2 else O('shk'),b+t*.5,.42 if t%2==0 else .28,hum=1)
        cb(0,lo,1.3); cb(1.5,lo+12,.4,.7); cb(2,fi,.9); cb(3.5,na+(1 if na<=lo+7 else -1),.4,.8)
        a=[x+12 for x in v]+[v[0]+24]
        for k,t in enumerate((0,.5,.75,1.5,2,2.5,2.75,3.25)): s.note('key',K,b+t,a[(k*2)%len(a)],.6,.7 if t in(0,2) else .5)
        for t in(0,1.5,3): [s.note('comp',I('gst'),b+t,m,.2,.55) for m in v[-3:]]
        if full: [s.note('brass',I('tb'),b,m,1.8,.55,atk=.04) for m in v[:3]]; s.hit('perc',O('tamb'),b+3.5,.5)
    elif f=='disco': # 四つ打ち、裏で開くハット、オクターブで跳ねるベース、弦の駆け上がり
        for t in range(4): s.hit('kick',O('k1'),b+t,.97,hum=0); s.hit('hat',O('hho') if 'hho' in OPEN else O('tamb'),b+t+.5,.75,hum=1)
        for t in range(16): s.hit('hat',O('hc1'),b+t*.25,(.45,.2,0,.24)[t%4] or .1,hum=1)
        for t in(1,3): s.hit('snare',O('s1'),b+t,.9,hum=1); s.hit('clap',CLAP,b+t,.75,hum=0)
        w=[lo,lo+12]*4; w[6]=fi; w[7]=na+(1 if na<=lo+7 else -1)
        for t,m in enumerate(w): s.note('bass2',I('bass'),b+t*.5,m if m>=31 else m+12,.4 if t%2==0 else .24,.95 if t%2==0 else .85)
        cb(0,lo,.9,.6); cb(2,lo,.9,.6)
        for t in(.25,.75,1.5,1.75,2.25,2.75,3.5,3.75): [s.note('comp',I('gst'),b+t,m,.1,.62) for m in v[-3:]]
        for t,d in((0,.6),(1.5,.4),(2.5,.9)): [s.note('key',K,b+t,m,d,.55,ms=q*3) for q,m in enumerate(v)]
        if full or p=='B':
            for t in(.5,1.5,3): [s.note('sp',I('vlcsp'),b+t,m,.2,.85) for m in v[-3:]]
            if i%2: [s.note('str',I('vln'),b+3+k*.25,x+12,.22,.7) for k,x in enumerate(v[-4:])]
        if full: [s.note('brass',I('tpst'),b+t,m if m>=58 else m+12,.16,.8) for t in(1.5,3.5) for m in v[-3:]]
    elif f=='flame': # 6拍ひとまとまり。箱太鼓、かき鳴らすギター、手拍子に似た音は使わない
        for t,m,d in((0,lo,2.4),(3,fi,1.4),(5,na+(1 if na<=lo+7 else -1),.8)): cb(t*u,m,d*u)
        for t,o_,vl in((0,'k2',.95),(2,'conl',.45),(3,'k1',.7),(4,'conh',.5),(5,'conl',.6),(5.5,'conh',.35)): s.hit('kick' if o_[0]=='k' else 'perc',O(o_),b+t*u,vl,hum=1)
        for t in range(6): s.hit('hat',O('shk'),b+t*u,.45 if t in(0,3) else .28,hum=1)
        for t,d,vl in((0,1.6,.85),(2,.7,.55),(3,1.6,.8),(4.5,.4,.45),(5,.8,.65)):
            for q,m in enumerate(v): s.note('gtr',I('nyl'),b+t*u,m,d*u,vl,ms=q*9 if t in(0,3) else q*4); s.note('gtr',I('gst'),b+t*u,m,d*u*.8,vl*.5,ms=q*9)
        if full or p=='T':
            for t in(0,3): s.hit('snare',O('taiko'),b+t*u,.5,hum=1); [s.note('comp',I('acc'),b+t*u,m,1.2*u,.45) for m in v[-3:]]
            [s.note('gtr',I('nyl'),b+(4+k/3)*u,v[k%len(v)]+12,.3*u,.6) for k in range(6)] if i%2 else None
    elif f=='samba': # 2拍目と4拍目に沈む大太鼓、16分のシェイカー、アゴゴ
        for t,m,d,vl in((0,lo,.6,.9),(.75,fi,.2,.7),(1,fi,.7,.95),(1.75,lo,.2,.7),(2,lo,.6,.9),(2.75,fi,.2,.7),(3,fi,.7,.95),(3.75,na+(1 if na<=lo+7 else -1),.2,.75)): cb(t,m,d,vl)
        for t,vl in((0,.6),(.75,.4),(1,.97),(1.75,.4),(2,.6),(2.75,.4),(3,.97),(3.75,.4)): s.hit('kick',O('k1' if vl<.9 else 'k2'),b+t,vl,hum=1)
        for t in range(16): s.hit('hat',O('shk' if t%4!=2 else 'shu'),b+t*.25,(.7,.38,.5,.6)[t%4],hum=2); s.hit('snare',O('s1' if full and t%4==3 else 'ss1'),b+t*.25,(.2,.25,.3,.5)[t%4]*(.9 if t in(3,6,10,13) else .5),hum=2)
        for t,o_ in((0,'agh'),(.5,'agh'),(1.25,'agl'),(1.75,'agl'),(2.5,'agh'),(3,'agl'),(3.5,'agl')) if i%2 else ((0,'agl'),(.75,'agh'),(1.5,'agh'),(2,'agl'),(2.75,'agh'),(3.25,'agh')): s.hit('perc',O(o_),b+t,.55,hum=1)
        for t in(0,.75,1.5,2.25,3,3.5): [s.note('gtr',I('nyl'),b+t,m,.3,.75 if t in(0,1.5,3) else .55,ms=q*4) for q,m in enumerate(v)]
        for t,d in((0,.7),(1.5,.5),(2.75,.9)): [s.note('key',K,b+t,m,d,.5) for m in v]
        if full:
            for t in(.75,1.5,2.75): [s.note('brass',I('tpst'),b+t,m if m>=58 else m+12,.16,.85) for m in v[-3:]]; s.note('brass',I('tbst'),b+t,lo+12,.18,.85)
    elif f=='tala': # 7つ：3・2・2。低い弦のうなり、手太鼓、つまびく弦
        for t,m in((0,lo),(3,fi),(5,lo+12 if lo<40 else lo)): cb(t*u,m,(3 if t==0 else 2)*u*.9)
        for t,m in((0,lo+24),(1,lo+31),(2,lo+24),(3,lo+31),(4,lo+24),(5,lo+31),(6,lo+36)): s.note('gtr',I('gtr'),b+t*u,m if m%12 in pc else lo+24,1.6*u,.5,hum=2)
        for t,o_,vl in((0,'conl',.9),(1,'bgh',.45),(2,'bgh',.55),(3,'conl',.75),(4,'bgl',.5),(5,'conh',.75),(6,'bgh',.5),(6.5,'bgl',.4)): s.hit('perc',O(o_),b+t*u,vl,hum=1)
        for t,vl in((0,.95),(3,.6),(5,.7)): s.hit('kick',O('k1'),b+t*u,vl,hum=1)
        for t in range(7): s.hit('hat',O('tamb' if t in(0,3,5) else 'shk'),b+t*u,.5 if t in(0,3,5) else .35,hum=1)
        if full or p=='T': [s.hit('snare',O('s1'),b+t*u,vl,hum=1) for t,vl in((3,.6),(5,.75))]
        for t in(0,3,5): [s.note('comp',I('acc'),b+t*u,m,.8*u,.5) for m in v[-3:]]
    elif f=='rap': # はねる16分。スラップ気味のベースと、ワウのギター
        z=lambda t:t+(.06 if round(t*4)%2 else 0)
        for t,m,d,vl in((0,lo,.6,.97),(.75,lo+12,.18,.8),(1.5,lo,.3,.85),(1.75,fi,.2,.7),(2.5,lo+12,.3,.9),(2.75,lo+10 if (r+10)%12 in pc else fi,.2,.7),(3.25,fi,.2,.75),(3.5,na+(1 if na<=lo+7 else -1),.4,.8)): s.note('bass2',I('bass'),b+z(t),m if m>=31 else m+12,d,vl)
        s.note('sub',FAT,b,lo if lo>=33 else lo+12,1.2,.8,g=.5,rel=.08); s.note('bass',I('cbp'),b,lo,.6,.6)
        for t,vl in((0,.97),(.75,.6),(1.75,.55),(2.5,.92)): s.hit('kick',O('k1'),b+z(t),vl,hum=1)
        for t in(1,3): s.hit('snare',O('s1'),b+t,.9,hum=1); s.hit('clap',CLAP,b+t,.75 if full else .5,hum=0)
        for t in(.25,2.25,3.75): s.hit('snare',O('ss1'),b+z(t),.32,hum=1)
        for t in range(16): s.hit('hat',O('hc1'),b+z(t*.25),(.55,.24,.42,.28)[t%4],hum=1)
        for t,d in((0,.9),(1.5,.45),(2.25,1.2)):
            for q,m in enumerate(v): s.note('key',K,b+z(t),m,d,.62 if t==0 else .5,ms=q*5)
        for t in(.5,1.25,2,2.75,3.5): [s.note('comp',I('gst'),b+z(t),m,.14,.7) for m in v[-3:]]
        for t in(.5,1.5,2.5,3.5): s.hit('perc',O('conh'),b+t,.45,hum=2); s.hit('perc',O('conl'),b+z(t+.25),.35,hum=2)
        if full: [s.note('brass',I('tpst'),b+z(t),m if m>=58 else m+12,.16,.7) for t in(.75,2.5) for m in v[-3:]] if i%2 else None
    else:
        s.note('sub',FAT,b,lo if lo>=33 else lo+12,1.4,.85,g=.6,rel=.1); s.note('sub',FAT,b+2.5,lo if lo>=33 else lo+12,1.2,.8,g=.55,rel=.1); cb(0,lo,1.4); cb(1.75,fi,.3,.7); cb(2.5,lo+12,.9,.8)
        for t,vl in((0,.97),(1.75,.6),(2.5,.85)): s.hit('kick',O('k1'),b+t,vl,hum=1)
        for t in(1,3): s.hit('snare',O('ss1' if not full else 's1'),b+t,.85,hum=1); (s.hit('clap',CLAP,b+t,.6,hum=0) if full else 0)
        for t in range(16): s.hit('hat',O('hc1'),b+t*.25,(.5,.2,.36,.24)[t%4],hum=2)
        for t,d in((0,1.4),(1.5,1.),(2.75,1.1)):
            for q,m in enumerate(v): s.note('key',K,b+t,m,d,.6 if t==0 else .48,ms=q*7)
        a=v[-4:]+[v[-3]+12]; [s.note('gtr',I('gtr'),b+t,a[k%len(a)],.5,.6) for k,t in enumerate((.5,1,1.25,2,2.5,3.25,3.5))]
        for t in range(8): s.hit('perc',O('conh' if t%4==3 else 'conl'),b+t*.5+(.25 if t%4==1 else 0),.4,hum=2)
    for m in v[-3:]: s.note('str',I('vln'),b,m+12,BL-.05,.5 if not full else .75,atk=.12)
    if full or p=='B': s.note('str',I('vlc'),b,lo+12,BL-.05,.7,atk=.08); s.note('str',I('vla'),b,v[1],BL-.05,.6,atk=.1)
    if last and not lite and f not in BLF: [s.hit('snare',O('s1'),b+3+k/3,.35+.12*k) for k in range(3)] if f in('swing','blues') else [s.hit('snare',O('s1'),b+3+k*.25,.3+.12*k) for k in range(4)]
    if p=='I' or lite: return
    ms,L=M[p]; W=BLF.get(f,4); o=i*W%L; L0,L1=I(g['lead'][0]),I(g['lead'][1])
    if n[:3]=='mix' and f=='tala': L0,L1=I('koto'),I('fl')
    if n[:3]=='mix' and f=='flame': L0,L1=I('nyl'),I('solo')
    if n=='mix16' and f=='tango': L0,L1=I('solo'),I('acc')
    if n=='mix16' and f=='slow': L0,L1=I('rhodes'),I('fl')
    for t,d,m in ms:
        if not o<=t<o+W: continue
        T_=b+sw(t-o,f)*u; d=d*u; m+=tr; mt=m if m<=82 else m-12
        s.note('lead',L0,T_,m,d,.92,atk=.02)
        if p=='A': s.note('lead',L1,T_,m if g['lead'][1]!='tp' else mt,d,.5)
        elif p=='B': s.note('lead',I('vln'),T_,m,d,.8,atk=.04); s.note('lead',L1,T_,mt,d,.6)
        else: s.note('lead',I('vln'),T_,m,d,.85,atk=.03); s.note('lead',I('tp' if d>.45 else 'tpst'),T_,mt,d,.8); s.note('lead',I('tb'),T_,mt-12,d,.75); s.note('lead',L1,T_,mt,d,.6)
def mj(t,W=4):
    B=t.split('|'); o=[(i*W+float(a),int(p)) for i,b in enumerate(B) for a,p in (q.split(',') for q in b.split())]; L=W*len(B); return [(a,min(2.6,(o[k+1][0] if k+1<len(o) else L)-a)*.94,p) for k,(a,p) in enumerate(o)],L
def song(n):
    g=SONG[n]; E=g.get('E',176); fin=g.get('fin',999); s=Song(g['bpm'],E//4+4,4,6); CHS.clear(); H={}; M={k:mj(g['m'+k],BLF[next(q[3] for q in FORM[n] if q[2]=='T')] if k=='T' else g.get('bl',4)) for k in 'ABCT' if 'm'+k in g}; F=FORM[n]
    if F[0][0]: # 出だしの1小節：ベースと指のような軽い打ち物
        r,_,v=cj(g['A'].split()[0]); [s.note('bass',I('cbp'),q,m,.8,.9) for q,m in enumerate((36,39,42,43))]; [s.hit('ride',O('rd1'),q,.5) for q in range(4)]; cres(s,F[0][0],.3)
    n_c=0
    for a,b,p,f in F:
        tr=2 if a>=fin else 0
        u=UM.get(f,1) if n[:3]=='mix' else 1; W=BLF.get(f,4)*u
        for k in range(round((b-a)/W)): bandj(s,n,g,a+k*W,p,f,(n_c if n[:3]=='mix' and p=='C' else 0)+k,tr,k==0,a+k*W+W>=b,a>=fin,H,M,u=u)
        if p=='C': n_c+=round((b-a)/4)
    ROK=[]
    for b,b2,_ in json.load(open('/home/claude/mus/hits.json')).get(n,[]):
        if _=='roka': # 足音のあいだは、曲がまるごと消える
            if ROK and b-ROK[-1][1]<1.6: ROK[-1][1]=b
            else: ROK.append([b,b])
            continue
        q=max((x for x in H if x<=b+.01),default=None)
        if q is None or b>=E: continue
        pc,v=H[q]; c=[x for x in range(72,86) if x%12 in pc]; m=min(c,key=lambda x:abs(x-79)); [s.note('riff',I(g['riff']),b,x,.3,.8,hum=0) for x in(m,m-12)]; s.hit('acc',O('k2'),b,.6,hum=0,g=.35)
    r,pc,v=cj(g['end'] if n[:3]=='mix' else g['A'].split()[0].replace('maj9','maj9')); rb=r+36 if r<8 else r+24; reg(E,v)
    if n!='mix16' and g['A'].split()[0][:2]=='Fm' : pass
    for k,x in enumerate([x for x in range(rb,86) if x%12 in pc][:12]): s.note('harp',I('harp'),E+k*.12,max(x,38),6,.7); 
    for x in v: s.note('end',I(g['key']),E,x,5,.7); s.note('end',I('vln'),E,x+12,5,.6,atk=.05,rel=1); s.note('end',I('tp'),E,x if x>=58 else x+12,2.6,.6,rel=.4)
    s.note('bass',I('cbp'),E,rb,4,.95); s.note('bass2',I('bass'),E,rb if rb>=31 else rb+12,4,.8); s.hit('kick',O('k2'),E,.9); crash(s,E,.6)
    if STOP[0]: raise RuntimeError('ここまで')
    s.tr('key'); s.t['bass']=comp(bq(s.t['bass'],'pk',85,1,3),-20,3); s.t['bass2']=bq(s.t['bass2'],'lp',900); s.t['key']=bq(s.t['key'],'hp',150); s.t['str']=bq(s.t['str'],'hp',230); widen(s,['str','key'])
    x=submix(s,dict(kick=1.05,snare=.75,bass=1.35,bass2=.75,sub=.42,hat=.3,ride=.4,brush=.3,clap=.35,perc=.38,comp=.62,sp=.45,key=.72,gtr=.5,str=.5,brass=.6,lead=1.,riff=.5,acc=.3,harp=.6,end=.9,fx=.4),dict(kick=.03,bass=.02,bass2=0,sub=0,snare=.2,ride=.16,hat=.08,brush=.1,key=.24,comp=.2,sp=.2,gtr=.3,str=.4,brass=.28,lead=.32,riff=.3,harp=.45,end=.4,fx=.35),2.1,duck=('kick',('bass2','sub','str'),1.6),pans=dict(comp=-.3,riff=.25,key=.12,gtr=-.35,ride=.3,brush=-.3,brass=.2))
    x=auto(x,s,[(0,-1.5)]+[(a,{'I':-1.5,'A':-1.,'B':-1.2,'C':.4,'T':.2}[p]) for a,b,p,f in F])
    x=x+.24*sat(bq(comp(x,-28,5,.004,.1)*2.2,'lp',7000),1.5)*np.sqrt((x**2).mean())/.3
    import render; y=master(x,-13.8,hs=1.,lowg=.8)
    for a,z in ROK:
        i0,i1=int(s.T(a-.3)*SR),int(s.T(z+.4)*SR); f_=int(.05*SR); y[i0:i0+f_]*=np.linspace(1,0,f_)[:,None]; y[i0+f_:i1]=0; y[i1:i1+f_]*=np.linspace(0,1,f_)[:,None]
    render.out(y,n)
def p_loop(n):
    g=SONG[n]
    def fn(s,b): H={}; [bandj(s,n,g,b+k*g.get('bl',4),'I',g['f'],k,0,False,False,False,H,{},lite=True) for k in range(4)]
    return fn
if __name__=='__main__':
    for n in sys.argv[1:]: song(n)
