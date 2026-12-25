# 사이트와 클로드 화면(아티팩트)의 어긋남 막기. 원본(app)에서 아티팩트에 올릴 파일과, 마지막에 올린 뒤 바뀐 파일을 알려 줌
# 쓰기: python3 tools/art.py <원본 폴더> [ok]   ok를 붙이면 지금 상태를 "올렸음"으로 적음(tools/art.json)
import sys,os,json,hashlib
A=sys.argv[1].rstrip('/')+'/';J=os.path.dirname(os.path.abspath(__file__))+'/art.json';F=[]
for r,d,f in os.walk(A):
    q=os.path.relpath(r,A);d[:]=[x for x in d if x not in('src','.git','__pycache__')]
    F+=[os.path.normpath(os.path.join(q,x)) for x in f if x.endswith(('.js','.html','.css','.woff2'))]
now={f:hashlib.sha256(open(A+f,'rb').read()).hexdigest()[:12] for f in sorted(F)};old=json.load(open(J)) if os.path.exists(J) else {}
ch=[f for f in now if old.get(f)!=now[f]];gone=[f for f in old if f not in now]
if 'ok' in sys.argv:json.dump(now,open(J,'w'),indent=0);print('적음',len(now))
else:print('모두',len(now),'바뀜',len(ch),'없어짐',gone);print('\n'.join(ch))
