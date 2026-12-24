import json,random,collections
random.seed(11)
exec(open('/tmp/ext.py').read().split("print(sum")[0])

def ak(q):
    o=q.get('o');return json.dumps([q['t'],q.get('rx'),q.get('f'),q.get('x') if q['t']=='draw' else None,q.get('g'),q.get('m'),(o[q['a']][0] if q['t']=='choice' else None)],ensure_ascii=False)
qs=collections.defaultdict(set)
for k in B:
    for q in B[k]:qs[k].add(q['q'])
R0=json.load(open('/tmp/extra2.json'));R={}
for k,L in R0.items():
    h={ak(q) for q in B[k]};o=[]
    for q in L:
        if not(q.get('rx') or q['t']=='draw') or ak(q) in h or k in('snar0','snar1','snar2','synanti','sne'):continue
        h.add(ak(q));o.append(q)
        if q['q'] not in qs[k]:print('다른 말투',k,q['q']) if len(o)<2 else 0
    if o:R[k]=o
print({k:len(v) for k,v in R.items()});T={};n=0
def main(q):
    x=q.get('rx')
    if x:return x[2] if x[0]=='?' or len(x)>2 and x[2]!='?' else x[0]
    return q.get('g') or q.get('m') or q['q']
for k,L in R.items():
    cap=len(B.get(k,[]));random.shuffle(L);have=collections.Counter(main(q) for q in B.get(k,[]));out=[]
    kinds=collections.Counter()
    while L and len(out)<cap:
        i=min(range(len(L)),key=lambda i:(have[main(L[i])],kinds[(L[i]['t'],str(L[i].get('rx'))[:4])],i));q=L.pop(i);have[main(q)]+=1;kinds[(q['t'],str(q.get('rx'))[:4])]+=1;out.append(q)
    T[k]=out;n+=len(out)
print(n);json.dump(T,open('/tmp/extra3.json','w'),ensure_ascii=False)
def ln(k,q):
    t=q['t'];o=q.get('o')
    a='*'+o[q['a']][0]+' ['+';'.join(x[0] for j,x in enumerate(o) if j!=q['a'])+']' if t=='choice' else ' > '.join(x if isinstance(x,str) else x[0] for x in o) if t=='rank' else f"={q['a']}{q.get('u','')}" if t=='number' else f"→{q['g']}" if t=='draw' else json.dumps({x:q[x] for x in q if x in 'wnlr'},ensure_ascii=False)[:150]
    return f"{k} {q['q'][:190]} {q.get('m') or ''} {' >> '.join(q.get('rx') or [])} {q.get('f','') if t=='draw' else ''} {('('+str(q['x'])+')') if q.get('x') else ''} {' vs '.join(q.get('m2') or [])} {a}"
S=[ln(k,q) for k in T for q in T[k] if not q.get('rx') and q['t']!='draw']
open('/tmp/x_nr.txt','w').write('\n'.join(S));print(len(S))
S=[ln(k,q) for k in T for q in random.sample([z for z in T[k] if z.get('rx') or z['t']=='draw'],min(3,len([z for z in T[k] if z.get('rx') or z['t']=='draw'])))]
open('/tmp/x_rx.txt','w').write('\n'.join(S));print(len(S))
