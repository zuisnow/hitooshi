# public の中身を直したあとに必ず動かす: python3 tools/build.py
# 版の番号と sw.js（全ファイルの指紋）を作り直す。これを忘れると、入れてあるアプリに更新が届かない
import hashlib,json,os,re,datetime
here=os.path.dirname(os.path.abspath(__file__)); pub=os.path.join(here,'..','public')
ver=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y.%m.%d.%H%M')
p=f'{pub}/index.html'; h=open(p,encoding='utf8').read(); h,n=re.subn(r'<span id="ver">[^<]*</span>',f'<span id="ver">{ver}</span>',h); assert n==1; open(p,'w',encoding='utf8').write(h)
F={}
for r,_,fs in os.walk(pub):
    for f in fs:
        q=os.path.relpath(os.path.join(r,f),pub).replace(os.sep,'/')
        if q not in('sw.js','_headers'): F[q]=hashlib.sha256(open(os.path.join(r,f),'rb').read()).hexdigest()[:16]
open(f'{pub}/sw.js','w',encoding='utf8').write(open(f'{here}/sw.tpl.js',encoding='utf8').read().replace('__FILES__',json.dumps(dict(sorted(F.items())),ensure_ascii=False,indent=0))); print(ver,len(F),'files')
