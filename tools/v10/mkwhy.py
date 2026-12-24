# 수업 구성과 까닭, 바로 확인 문제: why/*.txt → app/les.js
import json,re,glob
con={t['t']-1:{r['i']:r for r in t['row']} for t in json.load(open('/tmp/con.json'))}
L={};err=0;t=None;cur=None;Q=0
def bad(*a):
    global err;err+=1;print(*a)
for f in sorted(glob.glob('/home/claude/v10/why/*.txt')):
    for n,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if not l.strip():continue
        k=l[0];v=l[2:].strip()
        if k=='#':t=int(v)-1;L[t]=[];continue
        if k=='=':
            m=re.match(r'^(\d+)(?::(\d+)-(\d*))?((?:\+\d+)*)(?: \| (.+))?$',v)
            if not m:bad(f,n,v);continue
            cur={'c':int(m[1])}
            if m[2] is not None:cur['r']=[int(m[2]),int(m[3]) if m[3] else 99]
            if m[4]:cur['x']=[int(x) for x in m[4].split('+') if x]
            if m[5]:cur['h']=m[5]
            L[t].append(cur);continue
        if k=='y':cur['y']=v
        elif k=='3':cur['m']=v
        elif k=='q':
            a=[x.strip() for x in v.split(' ; ')];ex=''
            if a[-1].startswith('! '):ex=a.pop()[2:]
            if len(a)<3:bad(f,n,'보기 부족',v)
            o=[[a[1],'']]+[[x.split(' > ')[0],(x.split(' > ')+[''])[1]] for x in a[2:]]
            if len({x[0] for x in o})<len(o):bad(f,n,'같은 보기')
            if any(not x[1] for x in o[1:]) or not ex:bad(f,n,'설명 없음',v[:50])
            cur.setdefault('q',[]).append([a[0],o,ex]);Q+=1
        elif k=='o':
            a=[x.strip() for x in v.split(' ; ')];cur.setdefault('q',[]).append([a[0],[['맞다',''],['아니다','']] if a[1]=='O' else [['아니다',''],['맞다','']],a[2]]);Q+=1
        else:bad(f,n,l)
for t in range(46):
    if t not in L:bad('없음',t+1);continue
    used=[];[used.extend([x['c'],*x.get('x',[])]) for x in L[t]]
    miss=set(con[t])-set(used);dup={x for x in used if used.count(x)>1}-{4 if t==0 else -1}
    if miss or dup or set(used)-set(con[t]):bad(t+1,'빠진 개념',miss,'겹침',dup,'없는 것',set(used)-set(con[t]))
js="'use strict';\n// 수업 구성: 개념 c(+x는 다른 말로 한 번 더), 까닭 y, 바로 확인 q[질문, 보기, 풀이], 입체 모형 m. 원고는 tools/v10/why\nconst LES="+json.dumps([L[t] for t in range(46)],ensure_ascii=False,separators=(',',':'))+';\n'
open('/home/claude/app/les.js','w').write(js);print('수업',sum(len(x) for x in L.values()),'까닭',sum('y' in x for v in L.values() for x in v),'확인',Q,'오류',err,len(js)//1024,'KB',[len(L[t]) for t in range(46)])
print('까닭 없는 수업',[(t+1,x['c'],con[t][x['c']]['h']) for t in range(46) for x in L[t] if 'y' not in x and '말' not in con[t][x['c']]['h'] and '한 걸음' not in con[t][x['c']]['h']])
