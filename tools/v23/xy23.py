# 새 단원의 구조식 그림 좌표와 입체 좌표를 더함
import sys,json,re,os
src=open('/home/claude/haru-ochem.github.io/tools/v14/mkxy.py').read().split("if __name__=='__main__'")[0]
sys.argv=['x'];exec(src)
sys.path.insert(0,'/tmp')
from ld import load
S=smi(load())|smi(json.load(open('/home/claude/v22/vb22.json')))|smi(json.load(open('/home/claude/v22/vb23.json')))
S={x for x in S if x[0]!='@'}
L=set()
for a,b in re.findall(r"\d+,'([^']+)','([^']+)'\]",open('/home/claude/app/ref23.js').read()):L|={a.replace('\\\\','\\'),b.replace('\\\\','\\')}
def ad(x):
    for y in x.split('+') if '[' not in x or '].' in x else re.split(r'\+(?![^\[]*\])',x):
        y=re.sub(r'^[~+]+','',y.strip()).split('!')[0]
        if y and y[0]!='@':L.add(y)
for l in open('/home/claude/haru-ochem.github.io/lec/13-bio.txt').read().split('\n')+open('/home/claude/haru-ochem.github.io/lec/14-add.txt').read().split('\n'):
    k,_,v=l.strip().partition(' ')
    if k in 'fm' and k:[ad(x.split('::')[0]) for x in v.split('&&')]
    if k=='X':[ad(y) for x in v.split('&&') for i,y in enumerate(x.split(' ; ')) if i in(0,2)]
    if k=='W':
        z=[y.strip() for y in v.split('|')]
        if len(z)>3 and z[3]:ad('|'.join(z[3:]))
import json as J
for b in J.loads(re.search(r'BIO=(\[.*\]);',open(A+'/bio1.js').read()).group(1)):ad(b['pic'])
from rdkit import Chem
L={x for x in L if Chem.MolFromSmiles(x)};S|=L
s=open(A+'/xy.js').read();XY=json.loads(re.search(r'const XY=(\{.*?\});',s).group(1));new=[x for x in sorted(S) if x not in XY]
out=ns['run'](new) if new else {};print('좌표 없던 것',len(new),'만듦',len(out),[x for x in new if x not in out][:10])
XY.update(out);open(A+'/xy.js','w').write(re.sub(r'const XY=\{.*?\};',lambda m:'const XY='+json.dumps(XY,separators=(',',':'))+';',s,flags=re.S))
B={i:json.loads(re.search(r'\?\?=\{\},(\{.*\})\)',open(f'{A}/s3/{i}.js').read(),re.S).group(1)) for i in range(40)};cg=set();n=0
for x in sorted(S):
    if x not in B[hsh(x)] and '[H]' not in x:
        r=one(x)[1]
        if r:B[hsh(x)][x]=r;cg.add(hsh(x));n+=1
        else:print('입체 못 만듦',x)
for i in cg:
    t=open(f'{A}/s3/{i}.js').read();a=t[:t.index('{},')+3];z=');\n' if t.endswith(');\n') else t[t.rindex('})')+1:]
    open(f'{A}/s3/{i}.js','w').write(a+json.dumps(dict(sorted(B[i].items())),separators=(',',':'))+z)
print('입체 더함',n)
