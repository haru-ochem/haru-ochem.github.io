# 앞 단원에 더하는 수업(add/les.txt) → lec/14-add.txt 와 앱의 add22.js
import re,json
from rdkit import Chem
def kk(l):
    def f(m):
        x=m[0]
        if not re.search('c1',x):return x
        try:
            z=Chem.MolFromSmiles(x);Chem.Kekulize(z,clearAromaticFlags=True);return Chem.MolToSmiles(z,kekuleSmiles=True)
        except Exception:return x
    return re.sub(r'[A-Za-z0-9@+\-\[\]()=#/\\\\]+',f,l) if l[0] in 'fXW' else l
t=None;out=[];L=[];cur=None
for l in open('/home/claude/v22/add/les.txt').read().split('\n'):
    l=kk(l) if l.strip() else l
    if not l.strip():continue
    k,_,v=l.partition(' ')
    if k=='##':t=int(v);cur=None;out.append(l);continue
    if k=='=':cur={'h':v.split('|')[0].strip()};L.append([t-1,cur]);out.append(l)
    elif k=='Y':cur['y']=v
    elif k=='q':
        b,sol=v.split(' :: ');p=b.split(' ; ');o=[[p[1].strip(),'']]
        for w in p[2:]:
            a,_,y=w.partition('~');assert y,l;o.append([a.strip(),y.strip()])
        cur.setdefault('q',[]).append([p[0].strip(),o,sol.strip()])
    elif k=='K':a,b=v.split(' :: ');cur['w']=[a,b]
    elif k=='X':
        g=[[y.strip() for y in x.split(' ; ')] for x in v.split('&&')]
        for x in g:
            for i in(0,2):assert Chem.MolFromSmiles(x[i]),x
        out.append(l)
    else:
        if k=='f':
            for x in v.split('&&'):
                z=x.split('::')[0].strip()
                if z[0]!='@':assert Chem.MolFromSmiles(z),z
        if k=='W' and v.split('|')[-1].strip():assert Chem.MolFromSmiles(v.split('|')[-1].strip()),v
        if k=='t':l=l.replace('*','')
        out.append(l)
for _,c in L:assert c.get('y') and len(c['q'])==2 and c['w'],c
J=json.dumps(L,ensure_ascii=False,separators=(',',':'))
open('/home/claude/app/add22.js','w').write("'use strict';\n// 앞 단원에 더한 수업. 원고는 tools/v22/add/les.txt. 말 모음 수업 바로 앞에 넣음\nfor(const[t,l]of "+J+"){const c=C[t].findIndex(x=>x.h===l.h),k=LES[t].findIndex(x=>C[t][x.c].h==='문제에 나오는 말');delete l.h;l.c=c;LES[t].splice(k<0?LES[t].length:k,0,l);BANK[t].push(...l.q.map((q,n)=>({type:'choice',g:t+'y'+c+n,card:c,question:q[0],ko:q[0],terms:[],hint:'수업에서 본 그림을 떠올려 보세요.',solution:q[2],smiles:'',page:'',options:q[1].map(([a,why],i)=>({text:a,ko:a,why,ok:i===0}))})))}\n")
open('/home/claude/haru-ochem.github.io/lec/14-add.txt','w').write('\n'.join(out)+'\n');print('더한 수업',len(L))
