# 새 단원 원고(u/47~55.txt) → 앱 파일(bio1.js, bio2.js)과 강의 원고(lec/13-bio.txt)
import re,json,glob,os,sys
sys.path.insert(0,'/home/claude/v16')
from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
from py2opsin import py2opsin
CF='/home/claude/v22/names.json';N=json.load(open(CF)) if os.path.exists(CF) else {}
MAN={'lanosterol':'C[C@H](CCC=C(C)C)[C@H]1CC[C@@]2([C@@]1(CCC3=C2CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)C)C','L-alanyl-L-serine':'C[C@H](N)C(=O)N[C@@H](CO)C(=O)O','L-seryl-L-alanine':'OC[C@H](N)C(=O)N[C@@H](C)C(=O)O'}
F=sorted(glob.glob('/home/claude/v22/u/*.txt'));S={f:open(f).read() for f in F}
need={x for s in S.values() for x in re.findall(r'\{([^}]+)\}',s)}-set(N)
if need:
    L=sorted(need);r=py2opsin(L);r=r if isinstance(r,list) else [r]
    AL={'maltose':'alpha-D-glucopyranosyl-(1->4)-beta-D-glucopyranose','cellobiose':'beta-D-glucopyranosyl-(1->4)-beta-D-glucopyranose','sucrose':'beta-D-fructofuranosyl alpha-D-glucopyranoside','testosterone':'17beta-hydroxyandrost-4-en-3-one','estradiol':'estra-1,3,5(10)-triene-3,17beta-diol','prostaglandin E2':'(5Z,11alpha,13E,15S)-11,15-dihydroxy-9-oxoprosta-5,13-dien-1-oic acid'}
    for k in AL:
        if k in L:MAN[k]=py2opsin(AL[k])
    for a,b in zip(L,r):N[a]=MAN.get(a) or b
bad=[k for k,v in N.items() if not v]
if bad:print('이름 못 읽음',bad);sys.exit()
def kek(s):
    m=Chem.MolFromSmiles(s);assert m,s
    m2=Chem.Mol(m);Chem.Kekulize(m2,clearAromaticFlags=True);return Chem.MolToSmiles(m2,kekuleSmiles=True)
for k in N:N[k]=kek(N[k])
json.dump(N,open(CF,'w'),ensure_ascii=False,indent=0)
T1=[];T2=[];LX=[]
for f,s in S.items():
    n=int(os.path.basename(f)[:2]);s=re.sub(r'\{([^}]+)\}',lambda m:N[m[1]],s);u={'m':[],'k':[],'les':[],'kq':{}};out=[f'## {n}'];c=-1;cur=None
    for l in s.split('\n'):
        if not l.strip():continue
        k,_,v=l.partition(' ');sp=lambda x,d='|':[y.strip() for y in x.split(d)]
        if k=='T':u['t']=sp(v)
        elif k in('pic','goal','life','a','ch'):u[k]=v
        elif k=='pre':u['pre']=[int(x) for x in v.split(',')]
        elif k=='x':u['m'].append(sp(v))
        elif k=='k':u['k'].append(v)
        elif k=='es':
            q,ko,r,m=sp(v);u['es']={'q':q,'ko':ko,'rubric':sp(r,';'),'model':m}
        elif k=='=':
            c+=1;cur={'c':c};u['les'].append(cur);out.append(l)
        elif k=='Y':cur['y']=v
        elif k=='q':
            b,sol=v.split(' :: ');p=sp(b,' ; ');o=[[p[1],'']]
            for w in p[2:]:
                a,_,y=w.partition('~');assert y,(n,w);o.append([a.strip(),y.strip()])
            assert len(o)>1,(n,l);cur.setdefault('q',[]).append([p[0],o,sol.strip()])
        elif k=='K':
            a,b=v.split(' :: ');cur['w']=[a,b]
        elif k=='X':
            g=[[y.strip() for y in x.split(' ; ')] for x in v.split('&&')]
            for x in g:
                for i in(0,2):
                    x[i]=re.sub(r' \+ ','+',x[i])
                    for m in re.split(r'\+(?![^\[]*\])',x[i]):
                        assert Chem.MolFromSmiles(m),(n,m)
            out.append('X '+' && '.join(' ; '.join(x) for x in g))
        elif k in '-ftFQ!Wr':
            if k=='f':
                for x in v.split('&&'):
                    z=x.split('::')[0].strip().split('!')[0]
                    if z[0]!='@':assert Chem.MolFromSmiles(z.lstrip('~')),(n,z)
            if k=='t':l=l.replace('*','')
            out.append(l)
        else:raise ValueError((n,l))
    LX.append('\n'.join(out))
    for i,z in enumerate(u['les']):
        if i<len(u['les'])-1:assert z.get('y') and z.get('q') and z.get('w'),(n,i)
    T1.append({'t':u['t'],'pic':u['pic'],'goal':u['goal'],'life':u['life'],'pre':u['pre'],'ch':u['ch'],'k':u['k'],'es':u['es']});T2.append({'les':u['les'],'a':u['a'],'m':u['m']})
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
open('/home/claude/app/bio1.js','w').write("'use strict';\n// 47단원부터의 단원 정보. 원고는 tools/v22/u, 만드는 것은 tools/v22/mk22.py\nconst BIO="+J(T1)+';\n')
open('/home/claude/app/bio2.js','w').write("'use strict';\n// 47단원부터의 수업 짜임, 까닭, 확인 문제. 원고는 tools/v22/u\n{const X="+J(T2)+",b0=T.length-X.length;X.forEach((x,i)=>{const t=b0+i;LES[t]=x.les;STORY[t]={a:x.a,m:x.m};BANK[t].push(...x.les.flatMap((l,j)=>(l.q||[]).map((q,k)=>({type:'choice',g:t+'x'+j+k,card:l.c,question:q[0],ko:q[0],terms:[],hint:'수업에서 본 그림을 떠올려 보세요.',solution:q[2],smiles:'',page:'',options:q[1].map(([a,why],n)=>({text:a,ko:a,why,ok:n===0}))}))))})}\n")
open('/home/claude/haru-ochem.github.io/lec/13-bio.txt','w').write('\n'.join(LX)+'\n')
print('단원',len(F),'수업',sum(len(x['les']) for x in T2),'확인 문제',sum(len(l.get('q',[])) for x in T2 for l in x['les']))
