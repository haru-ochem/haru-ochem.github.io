import sys,json,glob,re,os
sys.argv=['x']
import eng
from eng import *
for f in sorted(glob.glob('bk/*.txt')):
    for ln,l in enumerate(open(f)):
        l=l.strip()
        if l:
            try:line(l)
            except Exception as e:print('!!',f,ln,e)
json.dump(OUTQ,open('/tmp/out.json','w'),ensure_ascii=False)
print(len(OUTQ),'문제')
import collections
print(collections.Counter(q['t'] for q in OUTQ))
print(collections.Counter(int(q['id'][:2]) for q in OUTQ))
