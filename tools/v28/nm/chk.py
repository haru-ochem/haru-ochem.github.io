import re
import namer as N
from rdkit import Chem
G={'CH3':'methyl','CH2CH3':'ethyl','CH2CH2CH3':'propyl','CH(CH3)2':'(propan-2-yl)','C(CH3)3':'tert-butyl','Cl':'chloro','Br':'bromo','I':'iodo','F':'fluoro','OH':'hydroxy','NH2':'amino','OCH3':'methoxy','OCH2CH3':'ethoxy','OCH2CH2CH3':'propoxy','NO2':'nitro','=O':'oxo','benzene 고리(C6H5)':'phenyl','CH2CH2CH2CH3':'butyl','육각 고리':'cyclohexyl','오각 고리':'cyclopentyl'}
HET={'SH':'S','N':'N','C≡N':'C','COOH':'C','CHO':'C'}
def check(m,num,steps):
    """num: {원자: 번호}. 풀이 줄과 구조가 어긋난 것들"""
    inv={z:i for i,z in num.items()};err=[];ok=0
    nb=lambda a:[y for y in m.GetAtomWithIdx(a).GetNeighbors() if y.GetIdx() not in num]
    for l in steps:
        for a,b,t in re.findall(r'(\d+)번과 (\d+)번(?: 탄소)? 사이가 (이중|삼중)결합',l):
            ok+=1
            if int(a) not in inv or int(b) not in inv:err.append((l,'번호 없음'));continue
            x=m.GetBondBetweenAtoms(inv[int(a)],inv[int(b)])
            if x is None or x.GetBondTypeAsDouble()!=(2 if t=='이중' else 3):err.append((l,'다중결합'))
        q=re.search(r': ((?:\d+번(?:, )?)+)에서 시작하는 (이중|삼중)결합',l)
        if q:
            for z in map(int,re.findall(r'\d+',q.group(1))):
                ok+=1;n=len(inv);w=z+1 if z+1 in inv else 1
                x=m.GetBondBetweenAtoms(inv[z],inv[w]) if z in inv else None
                if x is None or x.GetBondTypeAsDouble()!=(2 if q.group(2)=='이중' else 3):err.append((l,'다중결합'))
        key,_,t=l.partition(': ')
        q=re.match(r'^(\d+)번 탄소가 (C=O|CHO|COOH|C≡N|C\(=O\)N|ester의 C=O|C\(=O\)Cl|C\(=O\)Br)',t)
        if q:
            ok+=1;a=int(q.group(1))
            if a not in inv or not any(m.GetBondBetweenAtoms(inv[a],y.GetIdx()).GetBondTypeAsDouble()>=2 and y.GetSymbol() in 'ON' for y in nb(inv[a])):err.append((l,'C=O 자리'))
        q=re.match(r'^((?:\d+번(?:, )?)+) 탄소가 모두 C=O',t)
        if q:
            for a in map(int,re.findall(r'\d+',q.group(1))):
                ok+=1
                if a not in inv or not any(m.GetBondBetweenAtoms(inv[a],y.GetIdx()).GetBondTypeAsDouble()==2 and y.GetSymbol()=='O' for y in nb(inv[a])):err.append((l,'C=O 자리'))
        for part in [t]:
            q=re.match(r'^((?:\d+번(?:, )?)+) 탄소에 (.+?)(이|가) (하나씩 있어요|있어요|하나씩, 모두 .*|둘이에요|셋이에요|모두 .*)\.$',part)
            if not q or q.group(2) not in G:
                # 2번 탄소에 CH3가 둘, 4번 탄소에 CH3가 하나예요
                for z,g,c in re.findall(r'(\d+)번 탄소에 (\S+?)[이가] (둘|셋|하나)',part) if '탄소에' in part and ', ' in part else []:
                    if g not in G:continue
                    ok+=1;z=int(z);c={'하나':1,'둘':2,'셋':3}[c]
                    f=sum(N.frag(m,inv[z],y.GetIdx())[0]==G[g] for y in nb(inv[z])) if z in inv else -1
                    if f!=c:err.append((l,f,c))
                continue
            c={'둘이에요':2,'셋이에요':3}.get(q.group(4),1)
            for z in map(int,re.findall(r'\d+',q.group(1))):
                ok+=1
                f=sum(N.frag(m,inv[z],y.GetIdx())[0]==G[q.group(2)] for y in nb(inv[z])) if z in inv else -1
                if f!=c:err.append((l,f,c))
        # 자리를 적지 않은 -ol 따위는 1번
        q=re.match(r'^-(ol|amine|thiol): (고리의 1번|탄소에)',l)
        if q:
            ok+=1;e={'ol':'O','amine':'N','thiol':'S'}[q.group(1)]
            if 1 not in inv or not any(y.GetSymbol()==e for y in nb(inv[1])):err.append((l,'1번'))
    return ok,err
