import json,re,glob,random
random.seed(3)
S='/home/claude/app/vb/'
N=json.JSONDecoder().raw_decode((lambda s:s[s.index('{'):])(open('/home/claude/app/vbn.js').read()))[0]
L=[];tot=0;seen={}
for i in range(1,47):
    s=open(f'{S}{i}.js').read();d,_=json.JSONDecoder().raw_decode(s[s.index(']=')+2:])
    for k,v in d.items():seen.setdefault(k,[]).extend(v);tot+=len(v)
for k,v in seen.items():
    for q in random.sample(v,min(2,len(v))):
        t=q['t'];o=q.get('o');m=('{'+str(q['m'])+'}') if q.get('m') else ''
        a='*'+o[q['a']][0]+' ['+';'.join(x[0] for j,x in enumerate(o) if j!=q['a'])+']' if t=='choice' else ' > '.join(o) if t=='rank' else f"={q['a']}{q.get('u','')}" if t=='number' else f"→{q['g']}" if t=='draw' else json.dumps({x:q[x] for x in q if x in 'wnlrgLR'},ensure_ascii=False)[:200]
        L.append(f"{k} {q['q'][:200]} {m}{' >> '.join(q['rx']) if q.get('rx') else ''}{' ('+str(q['x'])+')' if isinstance(q.get('x'),str) and q.get('x') else ''}{' vs '.join(q.get('m2',[]))} {a}")
print(tot,len(seen),len(L),sum(map(len,L)));open('/tmp/smp.txt','w').write('\n'.join(L))
