import json,sys,re,os,types
sys.argv=['x']
from names import S
from rules import R,G
D=json.load(open('nm.json'));no=set(json.load(open('nodraw.json'))) if os.path.exists('nodraw.json') else set()
src=open('/home/claude/haru-ochem.github.io/tools/v10/mk2d.py').read();a=src.index('src=open');b=src.index('def rot');m=types.ModuleType('mk');exec(src[:a]+src[b:],m.__dict__)
XY=open('/home/claude/app/xy.js').read()
keys=[y for y in [x[0] for k in D for x in D[k]]+[v[0] for v in json.load(open('flip.json')).values()] if '"'+y.replace('\\','\\\\')+'":"' not in XY]
OUT=m.run(sorted(set(keys)));print('새 그림',len(OUT),'못 만듦',m.bad)
rows=[]
FL=json.load(open('flip.json'))
for k,t,d,tp,_ in S:
    ru,ex,hint=R[k];names=[x[1] for x in D[k]];assert all(e in names for e in ex),(k,ex)
    rows.append([k,t,d,tp,hint,ru,[names.index(e) for e in ex],[[x[0],x[1],x[2],x[3],x[4],1 if x[1] in no else 0]+([FL[x[1]]] if k=='ez' else []) for x in D[k]]])
js="'use strict';\n// ───────── 이름과 구조: 단계마다 규칙과 분자. tools/v27이 만듦(이름은 OPSIN으로 구조와 맞춰 봄) ─────────\n// [열쇠, 제목, 한 줄, 단원, 힌트, 규칙, 보기, [구조, 이름, 또 맞는 이름, 풀이, 탄소 번호, 그리기 제외]]\nconst NMD="+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+";\nconst NMG="+json.dumps(G,ensure_ascii=False,separators=(',',':'))+";\nObject.assign(XY,"+json.dumps(OUT,separators=(',',':'))+");\n"
open('/home/claude/app/nm.js','w').write(js);print(len(js)//1024,'KB')
