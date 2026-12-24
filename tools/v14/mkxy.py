# 새로 생긴 구조식의 그림 좌표(xy.js)와 입체(s3)를 더함
import sys,json,re,glob,os
sys.path.insert(0,'/home/claude/v10');sys.argv=['x']
os.chdir('/home/claude/v10')
import importlib.util
src=open('/home/claude/v10/mk2d.py').read()
src='import json,re,math,sys\n'+src[src.index('from rdkit import'):src.index("src=open(")]+src[src.index('def rot('):src.index("if __name__==")]
ns={};exec(src,ns)
from mks3 import one,hsh
sys.path.insert(0,"/home/claude/v14")
from lib import loadq
sys.path.insert(0,'/home/claude/v14')
A='/home/claude/app'
def smi(Q):
    S=set()
    def add(x):
        if isinstance(x,str) and x:
            for y in x.split('.'):
                y=y.strip()
                if y:S.add(re.sub(r'^[~+]+','',y).split('!')[0])
    for t in Q:
        for o in Q[t]:
            if o['t']=='choice':
                for x in o['o']:
                    if x[0].startswith('§'):add(x[0][1:])
            if o['t'] in('rank',):
                for x in o['o']:
                    if x.startswith('§'):add(x[1:])
            if o['t']=='match':
                for x in o['l']+o['r']:
                    x=x[0] if isinstance(x,list) else x
                    if x.startswith('§'):add(x[1:])
            if o['t'] in('draw','order'):add(o.get('f'));add(o['g'])
            if o['t']=='draw':[add(p[0]) for p in o.get('p') or []]
            if o['t']!='essay':
                m=o.get('m');[add(x) for x in (m if isinstance(m,list) else [m])]
            [add(x) for x in o.get('m2') or []];[add(x) for x in o.get('os') or []]
            rx=o.get('rx') or []
            for x in rx[:1]+rx[2:]:add(x)
    return S-{'?',''}
if __name__=='__main__':
    s=open(A+'/xy.js').read();XY=json.loads(re.search(r'const XY=(\{.*?\});',s).group(1))
    vx={}
    for f in glob.glob(A+'/vb/*.js'):
        for m in re.finditer(r'XYV\?\?=\[\]\)\.push\((\{.*?\})\)',open(f).read()):vx.update(json.loads(m.group(1)))
    from vlib import loadv
    S=smi(loadq())|smi({f"{t}/{k}":L for t,v in loadv()[0].items() for k,L in v.items()});XY.update({k:v for k,v in {}.items()});
    S={x for x in S if x not in vx or x in XY}|{x for x in S if False};new=[x for x in sorted(S) if x not in XY]
    out=ns['run'](new);print('좌표 없던 것',len(new),'만듦',len(out),'못 만듦',[x for x in new if x not in out][:20])
    XY.update(out);open(A+'/xy.js','w').write(re.sub(r'const XY=\{.*?\};',lambda m:'const XY='+json.dumps(XY,separators=(',',':'))+';',s,flags=re.S))
    H=lambda x:'[H]' in x
    B={};n=0
    for i in range(40):
        t=open(f'{A}/s3/{i}.js').read();B[i]=json.loads(re.search(r'\?\?=\{\},(\{.*\})\)',t,re.S).group(1))
    ad=set()
    for x in sorted(S):
        if x not in B[hsh(x)] and not H(x):
            r=one(x)[1]
            if r:B[hsh(x)][x]=r;ad.add(hsh(x));n+=1
            else:print('입체 못 만듦',x)
    for i in ad:open(f'{A}/s3/{i}.js','w').write('Object.assign(window.S3??={},'+json.dumps(dict(sorted(B[i].items())),separators=(',',':'))+');\n')
    print('입체 더함',n,'파일',len(ad))
