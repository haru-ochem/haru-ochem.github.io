from sweep import *
run();Q=loadq('/home/claude/app_v13_backup');M=apply(Q);print('빠짐',M);print(sweep(Q));print("kek",kek(Q))
import pickle;pickle.dump(Q,open('/tmp/Q.pkl','wb'))
nk=lambda s:sorted(re.findall(r'\d+|[A-Z][a-z]?\d|[A-Za-z]{5,}',s.lower()))
tot=0
for t in Q:
    L=[]
    for o in sorted(Q[t],key=lambda o:(o['s'],o['id'])):
        g=''
        for k,p in(('m',' «%s»'),('m2',' &«%s»')):
            if o.get(k) and o['t'] not in('essay',):g+=p%o[k]
        if o.get('rx'):g+=' 식 '+' >> '.join(o['rx'])
        if o.get('sp'):g+=' 자료'+json.dumps(o['sp'],ensure_ascii=False)
        x=[f"[{o['id']}·{o['t'][:2]}] {o['q']}{g}",' '+o['ko']];ty=o['t']
        if ty=='choice':
            for i,p in enumerate(o['o']):
                s=('*' if i==o['a'] else '-')+p[0]
                if i==o['a'] and p[1] and not p[0].startswith('§') and len(p[1])>1.2*len(p[0]) or p[1] and p[1]!=p[0] and set(re.findall(r'\d+',p[0]))^set(re.findall(r'\d+',p[1])) or not re.search('[A-Za-z]',p[1]) and p[1]!=p[0]:s+=' / '+p[1]
                if o.get('os') and o['os'][i]:s+=f" «{o['os'][i]}»"
                if len(p)>2 and p[2]:s+=' ← '+p[2]
                x.append(s)
        elif ty=='rank':x.append(' 순서 '+' > '.join(o['o'])+f" ({o['hl']})")
        elif ty=='match':x.append(' 짝 '+' ; '.join(f"{l} => {o['r'][a]}" for l,a in zip(o['l'],o['a']))+' ; 남음 '+str([r for i,r in enumerate(o['r']) if i not in o['a']]))
        elif ty=='order':x.append(f" {o['f']} → {o['g']} 답 {o['w']} 덤 {o['x']}")
        elif ty=='number':x.append(f" 답 {o['a']} {o['u']} ±{o.get('l',0)}")
        elif ty in('tap','charge'):x.append(f" 답 {o['w']} {o.get('n')} {json.dumps(o.get('y'),ensure_ascii=False)}")
        elif ty=='draw':x.append(f" {o.get('f')} +{o.get('x')} → {o['g']} 함정 "+' ; '.join(a+': '+b for a,b in o['p']))
        elif ty=='essay':x+=[' 채점 '+' | '.join(o['r']),' 모범 '+o['m']]
        if o.get('h'):x.append('h '+o['h'])
        e=o.get('e') or ([o['k']] if o.get('k') else [])
        x.append('e '+' ⏎ '.join(e));L.append('\n'.join(x))
    s='\n'.join(L);open(f'/home/claude/v14/read/{t+1:02d}.txt','w').write(s);tot+=len(s);print(t+1,len(Q[t]),len(s),end=' | ')
print(tot)

print(JLOG.most_common(230))
