import json,re,random,collections,sys
from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
s=open('/tmp/cap.py').read()
OK='sn2cn sn2oh sn2n3 sn2s pcc cr6 grig1 grig2 grig11 nabh lahe esgr cyan acetal imine0 imine1 enam wk wit0 wit1 acgr nihyd nilah nigr fis acsoc aclah clam cles dibal sap amlah redam hofr gab cnam azam pbr3 socl2 coup hbreth'.split()
C3=Chem.MolFromSmarts('[C;r3]')
exec(s.split("T={};n=0")[0].replace("print({k:len(v) for k,v in R.items()});",""))
def mols(q):
    S=[q.get('f'),q.get('g'),q.get('m')]+(q.get('rx') or [])+[o[0][1:] for o in q.get('o') or [] if o[0][0]=='§']
    return [m for x in S if x and x!='?' for m in [Chem.MolFromSmiles(x)] if m and m.GetNumAtoms()>1]
def norm(q):
    # 말투를 지금 앱의 것으로 맞춤
    return q
def main(q):
    x=q.get('rx')
    if x:return x[2] if x[0]=='?' or len(x)>2 and x[2]!='?' else x[0]
    return q['f']
T={};n=0;random.seed(5)
for k in OK:
    L=[q for q in R.get(k,[]) if not any(m.HasSubstructMatch(C3) for m in mols(q))];random.shuffle(L);cap=len(B[k])
    have=collections.Counter(main(q) for q in B[k]);kd=collections.Counter();out=[]
    while L and len(out)<cap:
        i=min(range(len(L)),key=lambda i:(have[main(L[i])],kd[(L[i]['t'],str((L[i].get('rx') or [''])[0])=='?')],i));q=L.pop(i)
        have[main(q)]+=1;kd[(q['t'],str((q.get('rx') or [''])[0])=='?')]+=1;out.append(q)
    T[k]=out;n+=len(out)
print(n,{k:len(v) for k,v in T.items()})
# 모양(칸)이 지금 앱의 변형과 같은지
for k in T:
    a={(q['t'],tuple(sorted(q))) for q in B[k]};b={(q['t'],tuple(sorted(q))) for q in T[k]}
    if b-a:print(k,list(b-a)[:2],'|',list(a)[:2])
    qa={q['q'] for q in B[k]}|{q.get('ko') for q in B[k]};qb={q['q'] for q in T[k]}|{q.get('ko') for q in T[k]}
    if qb-qa:print('말투',k,qb-qa)
json.dump(T,open('/tmp/add.json','w'),ensure_ascii=False)
S=collections.defaultdict(set)
for k in T:
    for q in T[k]:
        x=q.get('rx');a=(q['o'][q['a']][0][1:] if x and x[0]=='?' else x[0] if x else q['f']);S[k].add(a)
for k in ('sn2cn','pcc','grig1','lahe','acetal','nihyd','fis','clam','amlah','hofr','pbr3','coup','hbreth','enam'):print(k,' '.join(sorted(S[k],key=len)))
q=T['grig1'][0];print(json.dumps(q,ensure_ascii=False));print(json.dumps(B['grig1'][0],ensure_ascii=False))

# ── 넣기
XX=Chem.MolFromSmarts('[Br,I]')
def drop(k,q):
    x=q.get('rx');a=(q['o'][q['a']][0][1:] if x and x[0]=='?' else x[0] if x else q['f']);m=Chem.MolFromSmiles(a)
    if k=='pbr3' and m.HasSubstructMatch(Chem.MolFromSmarts('[CX4H0]([OH])')):return 1
    if k in('coup','acgr') and len(m.GetSubstructMatches(XX))>1:return 1
    if k=='hbreth' and m.HasSubstructMatch(Chem.MolFromSmarts('s')):return 1
A='/home/claude/app/';vs=open(A+'vbn.js').read();i=vs.index('{');VF,e=json.JSONDecoder().raw_decode(vs[i:]);files={};tot=0
if len(sys.argv)>1:
    for k in T:
        L=[q for q in T[k] if not drop(k,q)];f=VF[k][1]
        if f not in files:
            t=open(f'{A}vb/{f}.js').read();j=t.index(']=')+2;d,z=json.JSONDecoder().raw_decode(t[j:]);files[f]=[t[:j],d,t[j+z:]]
        d=files[f][1];assert len(d[k])==VF[k][3],(k,len(d[k]),VF[k])
        for q in L:
            q['id']=f'V{k}-{len(d[k])}';d[k].append(q)
        VF[k][3]=len(d[k]);tot+=len(L)
    for f,(a,d,z) in files.items():open(f'{A}vb/{f}.js','w').write(a+json.dumps(d,ensure_ascii=False,separators=(',',':'))+z)
    open(A+'vbn.js','w').write(vs[:i]+json.dumps(VF,ensure_ascii=False,separators=(',',':'))+vs[i+e:]);print('넣음',tot,'모두',sum(v[3] for v in VF.values()))
