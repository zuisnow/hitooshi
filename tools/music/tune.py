from inst import *
T=dict(piano=(28,96),rhodes=(50,80),bass=(26,57),gst=(60,84),fl=(66,90),vib=(66,90),tpst=(66,86),tbst=(48,72),tp=(60,82),tb=(48,65),hn=(48,66),vln=(58,90),vla=(52,72),vlc=(38,60),vlnsp=(58,84),vlcsp=(41,60),vlntr=(68,86),solo=(68,89),cbp=(28,50),harp=(50,90),sham=(50,72),koto=(55,90),cel=(70,95))
for n,(a,b) in T.items():
    i=I(n); bad=[]; at=[]
    for m in range(a,b+1,2):
        x=i.get(m,.7); h=f0(x); e=np.abs(x).max(1)[:SR]; at.append(np.argmax(e>.5*e.max())/SR*1000)
        d=69+12*np.log2(h/440)-m if h else 99
        if abs(d)>.25: bad.append((m,round(float(d),2)))
    print('  ',n,'attack ms med %.0f max %.0f'%(np.median(at),max(at)),'BAD',bad)
for n in 'k1 s1 hc1 k2 s2 rs2 hc2 taiko agh tub clv conh shk tamb cr2 ho1 gong anv cresc'.split():
    x=O(n).get(.8); e=np.abs(x).max(1); print(n,'%.0fms'%(np.argmax(e>.5*e.max())/SR*1000),end=' ')
