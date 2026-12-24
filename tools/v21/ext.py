import json,random,collections,sys
def lv(d):
    r={}
    for i in range(1,47):
        s=open(f'{d}/vb/{i}.js').read();x,_=json.JSONDecoder().raw_decode(s[s.index(']=')+2:])
        for k,v in x.items():r.setdefault(k,[]).extend(v)
    return r
A=lv('/tmp/v17');B=lv('/home/claude/app')
key=lambda q:json.dumps([q['t'],q['q'],q.get('m'),q.get('m2'),q.get('rx'),q.get('f'),q.get('x'),q.get('g') if q['t']=='draw' else sorted(x[0] if isinstance(x,list) else x for x in q.get('o',[]))],sort_keys=True)
E={}
for k in A:
    s={key(q) for q in B.get(k,[])}
    e=[q for q in A[k] if key(q) not in s]
    if e:E[k]=e
print(sum(map(len,A.values())),sum(map(len,B.values())),sum(map(len,E.values())),len(E))
print({k:(len(B.get(k,[])),len(E[k])) for k in E})
json.dump(E,open('/tmp/extra.json','w'),ensure_ascii=False)
random.seed(1)
S=collections.Counter()
for k in E:
    for q in E[k]:
        if q.get('rx') and '?' not in q['rx'][0]:S[q['rx'][0]]+=1
        elif q['t']=='draw' and q.get('f'):S[q['f']]+=1
L=sorted(S,key=len);print(len(L));print(' '.join(random.sample(L,170)))
