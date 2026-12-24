# 입체 자료가 빠진 구조를 더함: python3 add3.py SMILES…
import sys,json,mks3
for s in sys.argv[1:]:
    s,r=mks3.one(s);f=f'/home/claude/app/s3/{mks3.hsh(s)}.js';t=open(f).read();a='Object.assign(window.S3??={},';d=json.loads(t[len(a):-3])
    if r:d[s]=r;open(f,'w').write(a+json.dumps(dict(sorted(d.items())),separators=(',',':'))+');\n');print('추가',s)
    else:print('못 만듦',s)
