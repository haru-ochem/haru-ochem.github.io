# 실험 수업 3개를 lec.js(개념), add22.js(확인 문제)에 넣음. 앞 버전 파일에서 다시 만듦
import re,json
B='/home/claude/app_v37_backup/';A='/home/claude/app/'
row=lambda s:[[x.strip() for x in r.split('|')] for r in s.split(' // ')]
t=None;C=[];Q=[];W=[];GL=[];out=[];card=pg=cur=None
for l in open('les38.txt').read().split('\n'):
    if not l.strip():continue
    k,_,v=l.partition(' ')
    if k=='##':t=int(v);out.append(l);continue
    if k=='=':
        h,e,a=[x.strip() for x in v.split('|')];af=int(a.replace('after:',''))
        card={'h':h,'e':e,'st':[],'af':af if not any(x[0]==t-1 for x in C) else None};C.append([t-1,card]);cur={'h':h};Q.append([t-1,cur])
    elif k=='-':h,p=v.split(' :: ');pg={'h':h,'p':p};card['st'].append(pg)
    elif k=='t':
        pg['t']=row(v.replace('*',''));assert len({len(r) for r in pg['t']})==1,l
    elif k=='Q':pg['ask']=[x.strip() for x in v.split(';')]
    elif k=='!':card['p']=v
    elif k=='W':
        a,b,c,d=[x.strip() for x in v.split('|')];W.append([a.lower(),c,d]);GL.append([a,b,t-1,card])
    elif k=='Y':cur['y']=v
    elif k=='q':
        b,sol=v.split(' :: ');p=b.split(' ; ');o=[[p[1].strip(),'']]
        for w in p[2:]:x,_,y=w.partition('~');assert y,l;o.append([x.strip(),y.strip()])
        cur.setdefault('q',[]).append([p[0].strip(),o,sol.strip()])
    elif k=='K':cur['w']=v.split(' :: ')
    if k not in('Y','q','K'):out.append(l)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
s=open(B+'lec.js').read()
def sub(head,tail,f):
    global s
    i=s.index(head)+len(head);v,n=json.JSONDecoder().raw_decode(s[i:]);assert s[i+n:].startswith(tail),s[i+n:i+n+30];f(v);s=s[:i]+J(v)+s[i+n:]
idx={}
def fl(L):
    for a,c in C:
        for p in L.get(str(a),[]):assert p['h']!=c['h']
        L.setdefault(str(a),[]).append(c);idx[id(c)]=len(L[str(a)])-1
sub('\nconst LEC=',';',fl);sub('WD=Object.fromEntries(','.map',lambda v:v.extend(W));sub('\nfor(const[en,ko,t,c]of ',')',lambda v:v.extend([a,b,x,idx[id(c)]] for a,b,x,c in GL))
open(A+'lec.js','w').write(s)
s=open(B+'add22.js').read();sub('for(const[t,l]of ',')',lambda v:v.extend(Q));open(A+'add22.js','w').write(s)
p='/home/claude/haru-ochem.github.io/lec/14-add.txt';o=open(p).read();b='\n'.join(out)
if out[1] not in o:open(p,'w').write(o.rstrip('\n')+'\n'+b+'\n')
p='/home/claude/haru-ochem.github.io/tools/v22/add/les.txt';o=open(p).read()
if out[1] not in o:open(p,'w').write(o.rstrip('\n')+'\n'+open('les38.txt').read().replace('// alcohol','// alcohol'))
print('수업',len(C),'말',len(W))
