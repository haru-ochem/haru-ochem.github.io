# 앱 문제의 번호가 책의 그 번호와 같은 문제인지, 낱말이 겹치는 정도로 견줌
import json,re,math,collections,sys
sys.argv=['x'];exec(open('pages.py').read().split("json.dump(R")[0].replace("print(","(lambda *a:0)("))
T={}
for c,(a,b) in rng.items():
    cur=None
    pos={(R[c][k]+O,k) for k in R[c]}
    for i in range(a,b+1):
        for l in P[i].split('\n'):
            m=re.match(r'^\s{0,14}(?:(PROBLEM)\s+)?'+str(c)+r'-(\d{1,3})(?=\s|$)',l)
            if l.startswith('PROBLEM') and not m:cur=('n',l);continue
            if m and (i,int(m[2])) in pos:
                k=int(m[2]);T[(c,k)]=(cur[1] if cur and cur[0]=='n' else '')+' '+l;cur=(c,k);continue
            if cur and cur[0]!='n':T[cur]=(T[cur]+' '+l)[:1500]
S=set('the of a an in is are to and or for with what which how from by on does do at this that each following it as be draw structure structures show you would have has its one two compound compounds molecule molecules can'.split())
tok=lambda s:set(w for w in re.findall(r'[a-z]{3,}|\d+(?:\.\d+)?|[A-Z][A-Za-z0-9]+',re.sub('[₀-₉]',lambda m:str(ord(m[0])-0x2080),s)) if w.lower() not in S)
low=lambda s:set(w.lower() for w in tok(s))
D={k:low(v) for k,v in T.items()};df=collections.defaultdict(lambda:collections.Counter())
for (c,k),v in D.items():df[c].update(v)
Q=json.load(open('/tmp/bk.json'));no=[];bad=[];good=0;rk=collections.Counter()
for q in Q:
    m=re.match(r'(\d+)-(\d+)',q['bk']);c,k=int(m[1]),int(m[2])
    if k not in R.get(c,{}):no.append((q['id'],q['bk']));continue
    ow=q.get('o') or [];w=low(q['q']+' '+' '.join(x if isinstance(x,str) else str(x[0]) for x in ow))
    n=len(R[c]);sc=lambda key:sum(math.log((n+1)/df[c][x]) for x in w&D[key])/(1+.02*len(D[key]))
    r=sorted(((sc((c,j)),j) for j in R[c]),reverse=True);me=sc((c,k));ran=[j for _,j in r].index(k)+1
    rk[min(ran,10)]+=1
    if ran>1:bad.append((round(r[0][0]-me,1),q['id'],q['bk'],ran,r[0][1],round(me,1),round(r[0][0],1),q['q'][:90]))
json.dump({f'{a}-{b}':v for (a,b),v in T.items()},open('/tmp/bt.json','w'))
bad.sort(reverse=True);print('책에 없는 번호',no);print('순위',sorted(rk.items()),len(bad))
for b in bad[:60]:print(*b)
json.dump(bad,open('/tmp/bad.json','w'))
