import sys,importlib
from vlib import FAM
for m in sys.argv[1].split(','):importlib.import_module(m)
import vlib;vlib.polish()
only=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else None;n=int(sys.argv[3]) if len(sys.argv)>3 else 0
print(sum(len(f.L) for f in FAM.values()),{k:len(f.L) for k,f in FAM.items()})
for k,f in FAM.items():
    if only and k not in only:continue
    for q in f.L[::max(1,len(f.L)//n)][:n] if n else []:
        print('\n#',k,q['t'],q['s'],'|',q['q'],'|',q['ko'],'|',q.get('rx') or q.get('m') or q.get('f') or '',q.get('m2') or '',q.get('sp') or '')
        if q['t']=='choice':
            for i,o in enumerate(q['o']):print('  *' if i==q['a'] else '   ',o[0],'|',o[1] if o[1]!=o[0] else '','|',o[2])
        else:print('  =',q.get('a'),q.get('u'),q.get('w'),q.get('g'),q.get('p'),q.get('o'),q.get('y'))
        print('  >',' / '.join(q['e']))
