# 옛 문제(원서 말고)를 한 줄씩 뽑아 다시 읽기 위한 목록
import sys,json
sys.path.insert(0,'/home/claude/v15')
from lib import loadq
Q=loadq();L=[]
for t in Q:
    for q in Q[t]:
        if '-B' in q['id'] or q['t']=='essay':continue
        k=q['t'];o=q.get('o');m=('{'+q['m']+'}') if q.get('m') else ''
        if k=='choice':a='*'+o[q['a']][0]+' ['+';'.join(x[0] for j,x in enumerate(o) if j!=q['a'])+']'
        elif k=='rank':a=' > '.join(o)+' ('+'/'.join(q.get('hl',[]))+')'
        elif k=='number':a=f"={q['a']}{q.get('u','')}"
        elif k=='draw':a=f"→{q['g']}"
        elif k=='order':a=f"{q['f']}>>{q['g']}: "+' ; '.join(q['w'])+' |x '+' ; '.join(q['x'])
        else:a=json.dumps({x:v for x,v in q.items() if x in('w','n','l','r','g','L','R','p')},ensure_ascii=False)[:260]
        L.append(f"{q['id']} {q['q']} {m}{' >> '.join(q['rx']) if q.get('rx') else ''}{' ('+str(q['x'])+')' if isinstance(q.get('x'),str) and q.get('x') else ''}{' vs '.join(q.get('m2',[]))} {a}")
print(len(L),sum(map(len,L)));open('/tmp/old.txt','w').write('\n'.join(L))
