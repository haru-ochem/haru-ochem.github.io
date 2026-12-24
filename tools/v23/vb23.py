src=open('/home/claude/v22/vb22.py').read()
i=src.index("fam('sgname'");j=src.index('# 받침에 맞는 조사')
head=src[:i].replace('R=random.Random(22)','R=random.Random(23)');tail=src[j:]
# 이미 있는 묶음에 더함
tail=tail.replace("key=(o['q'],str(o.get('m')),str(o.get('m2')))","key=(o['q'],str(o.get('m')),str(o.get('m2')),str(sorted(z[0] for z in o.get('o',[]))))")
tail=tail.replace("    if u<47:\n","    if 1:\n").replace("json.dump(F,open('/home/claude/v22/vb22.json','w')","json.dump(F,open('/home/claude/v22/vb23.json','w')")
tail=tail.replace("b=open(f).read();a=","b=open(f).read() if __import__('os').path.exists(f) else f'(window.VBD??={{}})[{u-1}]={{}};\\n';a=")
tail=tail.replace("    c=w[-1]\n","    w=w.split('-')[-1];c=w[-1]\n    if w=='Ile':return 2\n    if w.endswith('p') and len(w)>3:return 1\n",1).replace("z[2]=jo(z[2])","z[2]=jo(z[2]);z[1]=jo(z[1])")
assert "w=='Ile'" in tail
exec(head+open('/home/claude/v22/vb23a.py').read()+open('/home/claude/v22/vb23b.py').read()+tail)
