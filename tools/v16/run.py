import sys
from eng import *
bad=0
for n in sys.argv[1:]:
    p=f'/home/claude/v16/bk/{int(n):02}.txt';k0=len(OUTQ)
    for L in open(p).read().split('\n'):
        if not L.strip() or L[0]=='#':continue
        try:line(L)
        except Exception as e:bad+=1;print('!!',L[:90],'→',type(e).__name__,str(e)[:150])
    nos=[x for x in BOOK if x.startswith(f'{int(n)}-')];ms=[x for x in nos if not COV[x]]
    print(n,'새 문제',len(OUTQ)-k0,'책 문제',len(nos),'빠짐',' '.join(ms))
print('오류',bad)
if '-s' in __import__('os').environ.get('SK',''):[print('뼈대',*x) for x in SKW]
