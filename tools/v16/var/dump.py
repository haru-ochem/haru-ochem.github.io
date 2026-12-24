import sys,importlib;sys.path.insert(0,'.')
from vlib import FAM
a,b=sys.argv[1:3];importlib.import_module(a);old=set(FAM);importlib.import_module(b)
for k,f in FAM.items():
    if k in old:continue
    print('##',k,len(f.L))
    for q in f.L:
        if q['t']=='choice' and q.get('rx') and '?' not in q['rx']:print(' ',q['rx'],'→',q['o'][q['a']][0],'  X:',' , '.join(o[0] for i,o in enumerate(q['o']) if i!=q['a']))
