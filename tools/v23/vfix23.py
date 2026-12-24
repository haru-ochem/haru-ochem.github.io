# 버전 23: 변형의 오답 해설을 문제마다 구체적으로. 답은 바꾸지 않음
import json,os,re
from rdkit import Chem
A='/home/claude/app/vb/';M=Chem.MolFromSmiles;S=Chem.MolFromSmarts;n={}
def hit(k):n[k]=n.get(k,0)+1
IRG=[('C(=O)[OX2H]','carboxylic acid','2500–3300의 아주 넓은 신호와 1710'),('C(=O)Cl','acid chloride','1800'),('C(=O)N','amide','1650–1690과 N–H'),('C(=O)O[#6]','ester','1735–1745'),('[CX3H1](=O)[#6,#1]','aldehyde','1725와 2720, 2820'),('[#6]C(=O)[#6]','ketone','1715'),('C#N','nitrile','2250'),('[CX2H1]#C','끝 alkyne','3300과 2120'),('C#C','안쪽 alkyne','2100–2260의 약한 신호'),('[NX3H2]','1차 amine','3300–3500의 두 줄'),('[NX3H1]','2차 amine','3300 근처의 한 줄'),('[NX3]','3차 amine','C–N만 있고 N–H 신호는 없음'),('c[OX2H]','phenol','3200–3600의 넓은 신호'),('[OX2H]','alcohol','3200–3600의 넓은 신호'),('[#6][OX2][#6]','ether','1050–1150의 C–O'),('C=C','alkene','1640–1680'),('c','방향족','1500과 1600'),('[#6]','alkane','C–H 신호뿐')]
def irwhy(s):
    m=M(s)
    for p,nm,w in IRG:
        if m.HasSubstructMatch(S(p)):
            e='이에요' if nm[-1] in'닌l족' or nm in('amine','1차 amine','2차 amine','3차 amine','ketone','alkane') else '예요'
            if nm in('ester','ether','aldehyde','amide','acid chloride','carboxylic acid','nitrile','끝 alkyne','안쪽 alkyne','alkene'):e='예요' if nm not in('nitrile','끝 alkyne','안쪽 alkyne','alkene') else '이에요'
            if nm=='방향족':return'benzene 고리만 있어요. 1500과 1600 근처에 나와요.'
            if nm=='alkane':return'alkane이에요. 3000 바로 아래 C–H 신호뿐이에요.'
            if nm=='3차 amine':return'3차 amine이에요. N–H가 없어 3300 근처에 신호가 없어요.'
            return f'{nm}{e}. {w}'+(' 신호예요.' if not re.search(r'신호|N–H|두 줄|한 줄|C–O$',w) else '를 보여요.' if re.search(r'신호$|H$|O$',w) and w[-1]!='줄' else '을 보여요.')
def nsig(s):
    m=Chem.AddHs(M(s));r=list(Chem.CanonicalRankAtoms(m,breakTies=False))
    return len({r[a.GetNeighbors()[0].GetIdx()] for a in m.GetAtoms() if a.GetAtomicNum()==1})
def conj(L,k):
    d={}
    for o in L:
        for pat,kind in((r'conjugate base of (.+)\?$','b'),(r'conjugate acid of (.+)\?$','a')):
            x=re.search(pat,o['q'])
            if x:d[(kind,o['o'][o['a']][0])]=x[1]
    return d
SD={'CuCl':'Cl','CuBr':'Br','KI':'I','H3PO2':'H','CuCN':'CN','H2O':'OH'}
def fix(k,L):
    if k=='ir':
        for o in L:
            for i,z in enumerate(o.get('o',[])):
                if i!=o['a'] and z[2].startswith('이 신호를 낼'):z[2]=irwhy(z[0][1:]);hit(k)
    if k=='unk':
        for o in L:
            if not o.get('o') or o['o'][0][0][0]!='§':continue
            g=nsig(o['o'][o['a']][0][1:]);shown=len(re.findall(r'\(\d+H',o['q']))
            for i,z in enumerate(o['o']):
                if i!=o['a'] and '신호의 수' in z[2]:
                    x=nsig(z[0][1:]);z[2]=(f'¹H 신호가 {x}가지 나와요. 단서에는 {shown}가지예요.' if x!=g and shown==g else '신호가 나오는 자리나 갈라진 모양이 단서와 달라요.');hit(k)
    if k=='conj':
        d=conj(L,k)
        for o in L:
            kind='b' if 'conjugate base of' in o['q'] else 'a'
            for i,z in enumerate(o['o']):
                if i!=o['a'] and '다른' in z[2]:
                    p=d.get((kind,z[0]))
                    if p:z[2]=f'{p}의 {"짝염기" if kind=="b" else "짝산"}예요.' if kind=='b' else f'{p}의 짝산이에요.';hit(k)
    if k.startswith('sand'):
        for o in L:
            for i,z in enumerate(o.get('o',[])):
                if i!=o['a'] and z[2]=='다른 기가 들어와요.':
                    g=next(v for q,v in SD.items() if '2) '+q in z[0]);z[2]=f'{g}가 들어와요.' if g[-1] in'IH' and g!='OH' else f'{g}이 들어와요.';z[2]=z[2].replace('H가','H가').replace('OH이','OH가').replace('I가','I가');hit(k)
            o['e']=[re.sub(r'^(CuCl|CuBr|KI|CuCN|H2O)[이가] 그 자리에 새 기를 넣어요\.$',lambda m:{'CuCl':'CuCl의 Cl이','CuBr':'CuBr의 Br이','KI':'KI의 I가','CuCN':'CuCN의 CN이','H2O':'물의 OH가'}[m[1]]+' 그 자리에 들어가요.',x) for x in o['e']]
    if k=='chx':
        for o in L:
            q=o['q'];o['q']=q.replace('Tap one C carbon.','Tap one carbon that bears no H.').replace('How many C carbons (bearing no H) are there?','How many carbons bear no H?')
            if q!=o['q']:hit(k)
    if k=='isocnt':
        for o in L:
            q=o['q'];o['q']=re.sub(r' \(constitutional isomers, rings included\)\?','? Count rings too.',q);o['q']=re.sub(r' \(alcohols only\)\?','? Count alcohols only.',o['q'])
            if q!=o['q']:hit(k)
    if k=='polyc':
        for o in L:
            for z in o.get('o',[]):
                if z[2].startswith('C–C only'):z[2]='C=C끼리 이어진 고분자에서만 그래요.';hit(k)
    if k=='order14':
        for o in L:
            if 'reacts faster by SN1' in o['q'] and all(z[0][:3] in('CH3',) and '(CH3)' not in z[0] and 'CH(' not in z[0] for z in o['o']):o['e'].append('다만 methyl과 1차는 실제로 SN1을 거의 하지 않아요.');hit(k)
    if k=='acname':
        for o in L:
            a=o['o'][o['a']][0] if 'o' in o else ''
            for i,z in enumerate(o.get('o',[])):
                if i==o['a'] or z[2]!='탄소 수나 가지의 자리가 달라요.':continue
                ha=re.search(r'(chloro|bromo|fluoro|iodo|hydroxy|methyl|oxo|phenyl|amino)',a);hz=re.search(r'(chloro|bromo|fluoro|iodo|hydroxy|methyl|oxo|phenyl|amino)',z[0]);N={'chloro':'Cl','bromo':'Br','fluoro':'F','iodo':'I','hydroxy':'OH','methyl':'CH3','oxo':'C=O','phenyl':'benzene 고리','amino':'NH2'}
                if hz and (not ha or ha[1]!=hz[1]):z[2]=f'이 분자에는 {N[hz[1]]}{"가" if N[hz[1]] in("OH","C=O","benzene 고리","I","NH2") else "이"} 가지로 붙어 있지 않아요.';hit(k)
    if k=='piface':
        T={'C sp3 + H 1s':[('C sp2 + H 1s','C에 이중결합이 있을 때예요.'),('C sp + H 1s','C에 삼중결합이 있을 때예요.'),('C 2p + H 1s','섞지 않은 p로는 네 결합이 똑같아지지 않아요.')],
           'C sp2 + H 1s':[('C sp3 + H 1s','C가 단일결합만 가질 때예요.'),('C sp + H 1s','C에 삼중결합이 있을 때예요.'),('C 2p + H 1s','p는 π 결합에 쓰여요.')],
           'C sp + H 1s':[('C sp3 + H 1s','C가 단일결합만 가질 때예요.'),('C sp2 + H 1s','C에 이중결합이 하나 있을 때예요.'),('C 2p + H 1s','p 둘은 π 결합에 쓰여요.')]}
        for o in L:
            if not o.get('o') or not any('혼성을 다시' in z[2] for z in o['o']):continue
            R=o['o'][o['a']];r=R[0];side='side by side' in r;m=re.match(r'^(\w+) (\w+) \+ (\w+) (\w+)$',r)
            if r in T:W=T[r]
            elif side:
                e=re.findall(r'(\w+) 2p',r);W=[(f'{e[0]} sp2 + {e[1]} sp2 (head-on)','마주 보고 겹치면 σ 결합이에요.'),(f'{e[0]} sp3 + {e[1]} sp3 (head-on)','단일결합뿐일 때의 σ예요.'),(f'{e[0]} 2s + {e[1]} 2s','s는 옆으로 겹치지 못해요.')]
            elif m:
                a,h1,b,h2=m.groups();C=[];H=['sp3','sp2','sp'];w={'sp3':'둘레의 전자 묶음이 넷일 때예요.','sp2':'둘레의 전자 묶음이 셋일 때예요.','sp':'둘레의 전자 묶음이 둘일 때예요.'}
                for x in H:
                    for y in H:
                        if (x,y)!=(h1,h2) and (x==h1 or y==h2) and not(a==b and (y,x)==(h1,h2)):C.append((f'{a} {x} + {b} {y}',(f'{a}의 {x}는 ' if x!=h1 else f'{b}의 {y}는 ')+w[x if x!=h1 else y]))
                if a==b:
                    s=set();C=[c for c in C if not((k2:=frozenset([tuple(re.findall(r'sp\d?',c[0]))[0]+'x',tuple(re.findall(r'sp\d?',c[0]))[1]+'x'])) in s or s.add(k2))]
                W=C[:2]+[(f'{a} 2p + {b} 2p (side by side)','옆으로 겹치면 π 결합이에요.')]
            else:continue
            KO=lambda x:x.replace(' (side by side)',' (나란히)').replace(' (head-on)',' (마주 보고)')
            new=[[x,KO(x),y] for x,y in W if x!=r][:3];i=o['a'];new.insert(i,R) if i<=len(new) else new.append(R);o['o']=new;o['a']=new.index(R);hit(k)
        for o in L:o['e']=[x.replace('1/4예요','4분의 1이에요').replace('1/3예요','3분의 1이에요').replace('1/2예요','2분의 1이에요') for x in o.get('e',[])]
for f in sorted(os.listdir(A),key=lambda x:int(x[:-3])):
    t=open(A+f).read();out='';pos=0;ch=False
    for m in re.finditer(r'VBD\?\?=\{\}\)\[\d+\]=',t):
        s=m.end();V,e=json.JSONDecoder().raw_decode(t[s:]);old=json.dumps(V)
        for k in V:fix(k,V[k])
        out+=t[pos:s]+json.dumps(V,ensure_ascii=False,separators=(',',':'));pos=s+e;ch|=json.dumps(V)!=old
    if ch:open(A+f,'w').write(out+t[pos:])
print(n)
