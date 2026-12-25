import json,sys,re,os,types
sys.argv=['x']
from names import S
from rules import R,G,NOTE
D=json.load(open('nm.json'));[x[3].append(NOTE[x[1]]) for k in D for x in D[k] if x[1] in NOTE];FX=json.load(open('fixl.json'));[x.__setitem__(3,FX[x[1]]) for k in D for x in D[k] if x[1] in FX];no=set(json.load(open('nodraw.json'))) if os.path.exists('nodraw.json') else set()
src=open('/home/claude/haru-ochem.github.io/tools/v10/mk2d.py').read();a=src.index('src=open');b=src.index('def rot');m=types.ModuleType('mk');exec(src[:a]+src[b:],m.__dict__)
XY=open('/home/claude/app/xy.js').read()
keys=[y for y in [x[0] for k in D for x in D[k]]+[v[0] for v in json.load(open('flip.json')).values()] if '"'+y.replace('\\','\\\\')+'":"' not in XY]
from cards import C,need
from ess import E
# R(별표)는 나머지 분자
keys+=[c[1] for c in C.values() if '"'+c[1].replace('\\','\\\\')+'":"' not in XY]
OUT=m.run(sorted(set(keys)));print('새 그림',len(OUT),'못 만듦',m.bad)
rows=[]
def ND(k,x):
    o,w,b=need(k,x);assert not b,(k,x[1],b);return ' '.join(o+(['w'] if w else []))
FL=json.load(open('flip.json'))
from rdkit import Chem
import collections
D0=json.load(open('nm0.json'));N0={x[1] for k in D0 for x in D0[k]};BK={n for k,v in json.load(open('new2.json')).items() for n,al,s_,q in v if q}
def split(x):
    """그림의 원자를 셋으로: 주사슬(번호 있음), 접미사 f, 앞가지 s"""
    smi,name,al,st,nums=x[:5]
    if not nums:return ''
    m=Chem.MolFromSmiles(smi);v=nums.split(',');n=m.GetNumAtoms()
    if len(v)!=n:return ''
    num={i:int(z) for i,z in enumerate(v) if z};oth=set(range(n))-set(num);F=set();S=set()
    nm=name if not al or re.search(r'\d',name) or not re.match(r'^\d',al[0]) else name
    q=re.search(r'-([\d,]+)-(?:di|tri)?(ol|one|amine|thiol)$',nm);h={'ol':'O','one':'O','amine':'N','thiol':'S'}
    end=max(num.values())
    if q:sl={int(z) for z in q.group(1).split(',')};el=h[q.group(2)]
    elif re.search(r'(al|oic acid|amide|nitrile|chloride|bromide|oate)$',nm) and not re.search('carb|benz',nm):sl={1,end} if re.search(r'di(al|oic acid|amide|nitrile|oyl|oate)',nm) else {1};el='NO*'
    elif re.search(r'(ol|one|amine|thiol)$',nm):sl={1} if not re.search('propanone$|^butanone$|chloropropanone',nm) else {2};el=h[re.search(r'(ol|one|amine|thiol)$',nm).group(1)]
    elif re.search(r'(toluene|phenol|aniline|anisole|benzoic acid|benzaldehyde|benzonitrile|carb\w+|carboxylic acid|acetophenone|benzamide|benzoyl \w+|benzoate|carboxylate)$',nm):sl={1};el='*'
    else:sl=set();el=''
    seen=set()
    for a in oth:
        if a in seen:continue
        c={a};st_=[a]
        while st_:
            for y in m.GetAtomWithIdx(st_.pop()).GetNeighbors():
                if y.GetIdx() in oth and y.GetIdx() not in c:c.add(y.GetIdx());st_.append(y.GetIdx())
        seen|=c;ro=[(i,y.GetIdx()) for i in c for y in m.GetAtomWithIdx(i).GetNeighbors() if y.GetIdx() in num]
        if not ro:S|=c;continue
        i,p=ro[0];sy=m.GetAtomWithIdx(i).GetSymbol()
        if num[p] in sl and (el=='*' or sy in el or el=='NO*' and sy in('N','O','Cl','Br')):
            # 접미사에 바로 든 원자와 그 밖(ester의 O 쪽, N에 붙은 것)을 나눔
            if el=='*':
                core=c if len(c)<=3 else c
                F|=core
                if re.search('oate|carboxylate',nm):
                    for z in list(c):
                        zz=m.GetAtomWithIdx(z)
                        if zz.GetSymbol()=='C' and not any(b.GetBondTypeAsDouble()==2 and b.GetOtherAtom(zz).GetSymbol()=='O' for b in zz.GetBonds()):F.discard(z);S.add(z)
            else:
                F.add(i);S|=c-{i}
        else:S|=c
    f=lambda A:','.join(map(str,sorted(A)))
    return f(F)+';'+f(S) if F or S else ''
def kinds(st):
    """풀이 줄마다: m 주사슬, f 접미사, s 앞가지"""
    o='';first=True
    for i,l in enumerate(st):
        k=l.split(': ')[0] if ': ' in l else ''
        if not k or '통째로 외우는' in l or re.match(r'^(다른 이름|고리|작용기|\[)',k):o+='-'
        elif first:o+='m';first=False
        elif k.startswith('-'):o+='m' if re.match(r'^-(?:[\d,]+-)?(?:di|tri|tetra)?(ane|ene|yne|en|yn)$',k) else 'f'
        elif re.match(r'^\([EZ]\)$|^다른|^고리|^작용기|^\[',k):o+='-'
        else:o+='s'
    return o
sc=lambda x:Chem.MolFromSmiles(x[0]).GetNumHeavyAtoms()+1.5*len(re.findall(r'\d',x[1]))+.1*len(x[1])-(4 if x[1] in N0 else 0)
TP={'chain':9,'ring':17,'ald':37,'ket':37,'ester':41,'amide':41,'benz1':32,'bi':17,'bio':48}
for k,t,d,tp,_ in S:
    tp=TP.get(k,tp)
    ru,ex,hint=R[k];L=D[k][:]
    if k!='bio':L=sorted(L,key=(lambda x:(not re.match('bicyclo|spiro',x[1]),sc(x))) if k=='bi' else sc) if k!='ez' else L
    if k=='ez':
        pr={};
        for i,x in enumerate(L):pr.setdefault(min(x[1],FL.get(x[1],['',x[1]])[1]),i)
        L=sorted(L,key=lambda x:(round(sc(x)-pr[min(x[1],FL.get(x[1],['',x[1]])[1])]*0,1)//3,pr[min(x[1],FL.get(x[1],['',x[1]])[1])]))
    if k=='chain':L=sorted(D[k],key=lambda x:Chem.MolFromSmiles(x[0]).GetNumHeavyAtoms())
    if k in E:
        nn=[x[1] for x in L];miss=[e for e in E[k] if e not in nn];assert not miss and len(set(E[k]))==len(E[k])and len(E[k])%10==0,(k,miss,len(E[k]))
        L=[x for x in L if x[1] in E[k]]+[x for x in L if x[1] not in E[k]]
    names=[x[1] for x in L];assert all(e in names for e in ex),(k,ex)
    rows.append([k,t,d,tp,hint,ru,[names.index(e) for e in ex],[[x[0],x[1],[a for a in dict.fromkeys(re.sub(r'(\)|(?:yl|oxy|thio))(?=\d)',r'\1-',a) for a in x[2]) if a!=x[1]],x[3],x[4],1 if x[1] in no else 0,FL.get(x[1],0) if k=='ez' else 0,split(x),kinds(x[3]),ND(len(rows)+1,x)] for x in L]])
js="'use strict';\n// ───────── 이름과 구조: 단계마다 규칙과 분자. tools/v28이 만듦(이름은 OPSIN으로 구조와 맞춰 봄) ─────────\n// [열쇠, 제목, 한 줄, 단원, 힌트, 규칙, 보기, [구조, 이름, 또 맞는 이름, 풀이, 탄소 번호, 그리기 제외, E/Z 짝, 접미사 원자;앞가지 원자, 풀이 줄의 갈래]]\nconst NMD="+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+";\nconst NMG="+json.dumps(G,ensure_ascii=False,separators=(',',':'))+";\nObject.assign(XY,"+json.dumps(OUT,separators=(',',':'))+");\n"
OUT={k:(re.sub(r'(^| )\*(?=[ |])',r'\1R',v) if '*' in k else v) for k,v in OUT.items()}
js=re.sub(r'Object\.assign\(XY,.*\);\n',lambda m:'Object.assign(XY,'+json.dumps(OUT,separators=(',',':'))+');\n',js)
js+='// 단계마다 앞의 몇 개가 필수인지(ess.py)\nconst NME='+json.dumps([len(E.get(r[0],r[7])) for r in rows])+';\n'
js+='// 문제 전에 먼저 배우는 이름 조각(cards.py): 열쇠: [이름, 그림, 다른 이름, 설명]. 분자마다 열 번째 칸에 필요한 열쇠, w는 이름을 통째로 외우는 분자\nconst NMC='+json.dumps({k:list(v) for k,v in C.items()},ensure_ascii=False,separators=(',',':'))+';\n'
open('/home/claude/app/nm.js','w').write(js);print(len(js)//1024,'KB',sum(len(r[7]) for r in rows))
