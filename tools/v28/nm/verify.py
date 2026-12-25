# 만든 이름을 다른 방법으로 한 번 더 확인: 뒤집어 센 번호, 가장 긴 사슬, 겹치는 이름과 분자
import json,re,collections
from rdkit import Chem
D=json.load(open('nm.json'));fl=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s),isomericSmiles=False)
nn=lambda s:re.sub(r"[\s\-,.()\[\]'’]",'',s.lower())
seen={};own={};err=[];n=0;chk=0
STEM={'meth':1,'eth':2,'prop':3,'but':4,'pent':5,'hex':6,'hept':7,'oct':8,'non':9,'undec':11,'dodec':12,'dec':10}
def lab(l,N):return sorted(N+1-x for x in l)
for k in D:
    for x in D[k]:
        n+=1;f=fl(x[0]) if k!='ez' else x[0]
        if f in seen:err.append(('같은 분자',seen[f],k,x[1]))
        seen[f]=(k,x[1])
        for a in[x[1],*x[2]]:
            z=nn(a)
            if z in own and own[z]!=x[1]:err.append(('같은 이름',a,own[z],x[1]))
            own[z]=x[1]
        if not x[3]:err.append(('풀이 없음',x[1]))
        m=Chem.MolFromSmiles(x[0]);nm=re.sub(r'^\([EZ]\)-','',x[1])
        if m.GetRingInfo().NumRings() or re.search(r' (ether|sulfide|disulfide)|N-|N,| [a-z]+ate|amine$(?<!an-\d-amine)',nm):continue
        # 이름을 조각냄: 앞가지, 어간, 이중/삼중결합, 접미사
        g=re.match(r'^(.*?)(undec|dodec|meth|eth|prop|but|pent|hex|hept|oct|non|dec)(an|a)?(?:-([\d,]+)-(?:di|tri|tetra)?(en|yn))?(?:-([\d,]+)-(?:di|tri)?(yn))?(?:e)?(?:-([\d,]+)-(?:di|tri)?(ol|one|amine|thiol)|(al|dial|oic acid|dioic acid|amide|nitrile|dinitrile|oyl chloride|oyl bromide|e|dioyl dichloride))?$',nm)
        while g and re.match(r'(?:an|a)?-?yl|oxy',nm[g.end(2):]):g=None
        if not g:continue
        N=STEM[g.group(2)];U=[int(z) for q in(g.group(4),g.group(6)) if q for z in q.split(',')];P=[int(z) for z in (g.group(8) or '').split(',') if z];S=[int(z) for z in re.findall(r'\d+',re.sub(r'\([^)]*\)','X',g.group(1)))]
        chk+=1
        if not g.group(10) or g.group(10) in('e','dial','dioic acid','dinitrile','dioyl dichloride'):
            a=(sorted(P),sorted(U),sorted(S));b=(lab(P,N),sorted(N-u for u in U),lab(S,N))
            if b<a:err.append(('뒤집으면 더 작음',x[1],a,b))
        C=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C'];adj={i:[q.GetIdx() for q in m.GetAtomWithIdx(i).GetNeighbors() if q.GetSymbol()=='C'] for i in C};best=0
        def go(i,p,l):
            global best
            best=max(best,l)
            for j in adj[i]:
                if j!=p:go(j,i,l+1)
        for i in C:go(i,-1,1)
        if N!=best and not P and not g.group(10) and not U:err.append(('가장 긴 사슬이 아님',x[1],N,best))
        elif N<best:own.setdefault('_s',[]).append(x[1]) if False else SH.append((x[1],N,best)) if 'SH' in globals() else globals().__setitem__('SH',[(x[1],N,best)])
print(n,'개, 뒤집어 세기',chk);print(err[:60],len(err));print('사슬이 더 긴 쪽이 있는 것(작용기 때문이어야 함)',SH if 'SH' in globals() else [])
