# 새 단원 문제(q/47~55.txt)와 옮겨 오는 원서 문제 → qb/47~55.js
import sys,re,json,glob,os
sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/v16')
from ld import load
os.chdir('/home/claude/v16')
import eng
from eng import line,OUTQ
VF=1
N=json.load(open('/home/claude/v22/names.json'));bad=0
MOVE='''08-B25-36 47.0;08-B25-37 47.0;12-B25-3 47.1;12-B25-2b 47.1;12-B25-2c 47.1;12-B25-41a 47.1;12-B25-42a 47.1;12-B25-39 47.2;12-B25-7 47.2;12-B25-8a 47.2;12-B25-6b 47.3;12-B25-9 47.3;12-B25-50 47.3;19-B25-38 47.2;12-B25-15 47.4;39-B25-11 47.4;39-B25-44 47.4;39-B25-47 47.4;39-B25-55 47.5;19-B25-55b 47.5;18-B25-13 47.6
12-B25-18 48.2;12-B25-21 48.4;12-B25-23 48.4;19-B25-17 48.2;19-B25-20 48.2;31-B25-16a 48.0;38-B25-49a 48.2;38-B25-51 48.2;39-B25-49d 48.1;39-B25-25a 48.5;39-B25-25b 48.3;39-B25-61 48.3;39-B25-64 48.3;40-B25-49b 48.2;40-B25-49c 48.2;41-B25-49f 48.0;41-B25-16b 48.0;41-B25-25c 48.5;43-B25-65 48.3
09-B26-32 49.2;09-B26-33 49.2;09-B26-4 49.2;09-B26-40c 49.2;12-B26-2 49.0;12-B26-29 49.0;12-B26-31 49.0;12-B26-3a 49.0;12-B26-3b 49.0;12-B26-21 49.0;12-B26-30 49.0;29-B26-48 49.6;33-B26-1a 49.1;39-B26-11 49.5;42-B26-45 49.5;42-B26-50 49.6;42-B26-9 49.4;42-B26-9b 49.4;42-B26-8 49.4;42-B26-34b 49.4;42-B26-12 49.5;42-B26-46a 49.5;42-B26-15a 49.5;42-B26-54 49.5;43-B26-5a 49.3;43-B26-39 49.3;43-B26-6a 49.3;43-B26-6b 49.3;43-B26-6c 49.3;46-B26-37a 49.3;46-B26-37b 49.3;46-B26-5b 49.3;46-B26-43 49.5;46-B26-51 49.1;43-B26-24b 49.5;35-B26-52 49.6
42-B26-17 50.0;41-B26-16 50.0;41-B26-40b 50.0;41-B26-40a 50.0;42-B26-58a 50.0
10-B27-17 51.0;16-B27-13 51.0;19-B27-18 51.0;20-B27-17 51.0;22-B27-20b 51.0;22-B27-21b 51.0;22-B27-20a 51.0;29-B27-2 51.0;41-B27-19 51.0;41-B27-1 51.0;41-B27-21a 51.0;42-B27-4 51.1;42-B27-20c 51.1;42-B27-20e 51.0;42-B27-24 51.2;12-B27-5 51.3;20-B27-45 51.4;18-B27-36 51.4;18-B27-8 51.5;18-B27-35 51.5;31-B27-40 51.5;41-B27-37 51.5
29-B28-23 52.1;29-B28-3 52.1;29-B28-4 52.1;29-B28-5 52.3;36-B28-13 52.0;14-B28-11 52.6;15-B28-12 52.6;42-B28-16 52.6
22-B29-43a 53.1;39-B29-43b 53.1;30-B29-1 53.0;31-B29-41 53.4;44-B29-4 53.1;44-B25-34 53.3;45-B29-27 53.1;45-B29-3a 53.1;45-B29-3b 53.1;45-B29-5 53.2;45-B27-47 53.2;46-B29-17 53.7;46-B26-60 53.7;12-B29-18 53.5;42-B29-48 53.3;42-B25-71 53.0
31-B30-10 54.5;31-B30-11 54.5;31-B30-45a 54.5;32-B30-13 54.5;32-B30-8 54.5;32-B30-1 54.1;32-B30-28 54.4;32-B30-5b 54.4;43-B30-31 54.5;35-B30-16b 54.3
19-B31-5 55.1;25-B31-11 55.0;25-B31-20b 55.0;25-B31-27 55.5;31-B31-15 55.0;31-B31-33b 55.5;36-B31-12 55.5;39-B31-29 55.3;42-B31-1 55.0;42-B31-2 55.0;42-B31-28 55.0;42-B31-3 55.0;42-B31-30 55.3;42-B31-31 55.3;42-B31-4 55.1;42-B31-9 55.3;42-B31-22 55.3;42-B31-24 55.3;42-B31-25 55.3'''
MV=dict(x.split() for l in MOVE.split('\n') for x in l.split(';'))
for f in sorted(glob.glob('/home/claude/v22/q/*.txt')):
    for L in open(f).read().split('\n'):
        if not L.strip():continue
        L=re.sub(r'§\{([^}]+)\}',lambda m:'§'+N[m[1]],L)
        r=re.match(r'(\d+)-(\d+)',L);b=f'{r[1]}-{r[2]}'
        if int(r[2])>900:eng.BOOK.setdefault(b,{'sec':'','n':b})
        try:line(L)
        except Exception as e:bad+=1;print('!!',L[:80],'→',type(e).__name__,str(e)[:140])
new={}
for q in OUTQ:
    if int(re.search(r'-(\d+)',q['bk'])[1])>900:q['id']=q['id'][:2]+'-N'+q['bk'];del q['bk']
    if '-B' in q['id'] and re.search(r'^(.)\1$','') :pass
    new.setdefault(int(q['id'][:2]),[]).append(q)
Q=load();SRC=json.load(open('/home/claude/v22/moved.json')) if os.path.exists('/home/claude/v22/moved.json') else {}
if not SRC:
    for t in Q:
        for o in Q[t]:
            if o['id'] in MV:SRC[o['id']]=o
    print('찾은 옮길 문제',len(SRC),'/',len(MV),[k for k in MV if k not in SRC])
    json.dump(SRC,open('/home/claude/v22/moved.json','w'),ensure_ascii=False)
S3=json.load(open('/home/claude/v22/mvstep.json')) if os.path.exists('/home/claude/v22/mvstep.json') else {}
for k,p in MV.items():
    if k not in SRC:continue
    o=dict(SRC[k]);t,c=map(int,p.split('.'));o['c']=c;o['id']=f'{t}-B'+k.split('-B')[1]
    while o['id'] in {x['id'] for x in new.get(t,[])}:o['id']+='x'
    o.pop('N',None);o.pop('U',None);o['s']=S3.get(k,6 if o['s']==6 else 4);new.setdefault(t,[]).append(o)
# 서술형: 원고의 es 줄
for f in sorted(glob.glob('/home/claude/v22/u/*.txt')):
    t=int(os.path.basename(f)[:2]);z=re.search(r'^es (.*)$',open(f).read(),re.M)[1].split(' | ')
    new[t].append({'id':f'{t}-N99','s':5,'t':'essay','q':z[0].strip(),'ko':z[1].strip(),'r':[x.strip() for x in z[2].split(';')],'m':z[3].strip(),'h':'','k':'','c':0,'v':[],'e':[x.strip()+'.' for x in z[3].strip().rstrip('.').split('. ')]})
# 아직 안 배운 말이 든 문제는 배울 때까지 미룸: N 뒤 단원, U 같은 단원의 뒤 수업
if os.path.exists('/home/claude/v22/gu.json'):
    G=json.load(open('/home/claude/v22/gu.json'));W=re.compile(r"[A-Za-z][A-Za-z'\u2019\-–]*(?: [a-z]+)?")
    for t,L in new.items():
        for q in L:
            if q['t']=='essay':continue
            tx=' '.join([q['q'],q.get('h','')]+[x[0]+' '+x[1] for x in q.get('o',[]) if x[0][0]!='§']+q.get('w',[])*(q['t']=='order'));n=u=-1;why=[]
            for k,(a,c) in G.items():
                if a<t-1 and True:continue
                if a==t-1 and c<=q['c']:continue
                if re.search(r'(?<![A-Za-z])'+re.escape(k)+r's?(?![A-Za-z])',tx,re.I):
                    why.append((k,a+1,c))
                    if a>t-1:n=max(n,a)
                    else:u=max(u,c)
            if n>=0:q['N']=n
            if u>=0:q['U']=u
            if why:print('늦은 말',q['id'],'c',q['c'],why)
if '-w' in sys.argv and not bad:
    for t in Q:
        if t<47:
            nw=new.get(t,[]);ni={o['id'] for o in nw};L=[o for o in Q[t] if o['id'] not in MV and o['id'] not in ni]+nw;L.sort(key=lambda o:o['t']=='essay')
            if L!=Q[t]:open(f'/home/claude/app/qb/{t}.js','w').write(f'(window.QBD??={{}})[{t-1}]='+json.dumps(L,ensure_ascii=False,separators=(',',':'))+';\n')
    for t,L in new.items():
        if t<47:continue
        ids=[o['id'] for o in L];assert len(ids)==len(set(ids)),[x for x in ids if ids.count(x)>1]
        L.sort(key=lambda o:(o['s'],o['c'],o['id']));open(f'/home/claude/app/qb/{t}.js','w').write(f'(window.QBD??={{}})[{t-1}]='+json.dumps(L,ensure_ascii=False,separators=(',',':'))+';\n')
print('오류',bad,{t:[len(L)]+[sum(o['s']==s for o in L) for s in range(1,7)] for t,L in sorted(new.items())})
