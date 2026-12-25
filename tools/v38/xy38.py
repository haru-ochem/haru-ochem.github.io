# 새 문제, 합성, 다른 정답까지 구조식 그림 좌표와 입체 좌표를 더함
import sys,json,re
src=open('/home/claude/haru-ochem.github.io/tools/v14/mkxy.py').read().split("if __name__=='__main__'")[0]
sys.argv=['x'];exec(src);sys.path.insert(0,'/tmp')
from ld import load
from rdkit import Chem
Q=load();S={x for x in smi(Q) if x[0]!='@'}
for L in Q.values():
    for o in L:S|={x for x in o.get('al') or [] if isinstance(x,str)}
s=open(A+'/syn.js').read();s=s[s.index('`')+1:];s=s[:s.index("`.split")].replace('\\\\','\\')
for l in s.strip().split('\n'):
    x=l.split('|');S.add(x[1]);S|={y[y.rindex('>')+1:] for y in x[2].split(';')}
D=lambda t:json.JSONDecoder().raw_decode(t[t.index('Object.assign(XY,')+17:])[0]
t=open(A+'/xy.js').read();XY=D(t);XY.update(D(open(A+'/xy2.js').read()))
new=[x for x in sorted(S) if x not in XY];out=ns['run'](new) if new else {};print('좌표 없던 것',len(new),'만듦',len(out),[x for x in new if x not in out][:20])
XY.update(out);open(A+'/xy.js','w').write("Object.assign(XY,"+json.dumps(XY,separators=(',',':'))+");\n")
B={i:json.loads(re.search(r'\?\?=\{\},(\{.*\})\)',open(f'{A}/s3/{i}.js').read(),re.S).group(1)) for i in range(40)};cg=set();n=0
for x in sorted(S):
    if x not in B[hsh(x)] and '[H]' not in x:
        try:r=one(x)[1]
        except Exception as e:r=None
        if r:B[hsh(x)][x]=r;cg.add(hsh(x));n+=1
        else:print('입체 못 만듦',x)
for i in cg:
    t=open(f'{A}/s3/{i}.js').read();a=t[:t.index('{},')+3];z=');\n' if t.endswith(');\n') else t[t.rindex('})')+1:]
    open(f'{A}/s3/{i}.js','w').write(a+json.dumps(dict(sorted(B[i].items())),separators=(',',':'))+z)
print('입체 더함',n)
