# 단원별로 문제를 읽기 좋게 적음
import json,subprocess,sys
A=sys.argv[1] if len(sys.argv)>1 else '/home/claude/app'
js="global.window={};const fs=require('fs');for(let i=1;i<=46;i++)eval(fs.readFileSync('%s/qb/'+i+'.js','utf8'));process.stdout.write(JSON.stringify(window.QBD))"%A
Q=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout);tot=0
def j(e):return ' '.join(e or [])
for t in Q:
    L=[]
    for o in sorted(Q[t],key=lambda o:(o['s'],o['id'])):
        x=[f"[{o['id']} s{o['s']} {o['t']} c{o['c']}] {o['q']}",' ko '+o['ko']]
        if o.get('m') and o['t']!='essay':x[0]+=f" «{o['m']}»"
        if o.get('m2'):x[0]+=f" 쌍{o['m2']}"
        if o.get('rx'):x[0]+=f" 식{' >> '.join(o['rx'])}"
        if o.get('sp'):x[0]+=' 자료'+json.dumps(o['sp'],ensure_ascii=False)
        ty=o['t']
        if ty=='choice':
            for i,p in enumerate(o['o']):
                s=('*' if i==o['a'] else '-')+p[0]
                if p[1] and p[1]!=p[0]:s+=' / '+p[1]
                if o.get('os') and o['os'][i]:s+=f" «{o['os'][i]}»"
                if len(p)>2 and p[2]:s+=' ← '+p[2]
                x.append(' '+s)
        elif ty=='rank':x.append(' 순서 '+' > '.join(o['o'])+f" ({o['hl']})")
        elif ty=='match':x.append(' 짝 '+' ; '.join(f"{l} => {o['r'][a]}" for l,a in zip(o['l'],o['a']))+' ; 남음 '+str([r for i,r in enumerate(o['r']) if i not in o['a']]))
        elif ty=='order':x.append(f" {o['f']} → {o['g']} 답 {o['w']} 덤 {o['x']}")
        elif ty=='number':x.append(f" 답 {o['a']} {o['u']} ±{o.get('l',0)}")
        elif ty=='tap':x.append(f" 답 {o['w']} need={o['n']} {json.dumps(o['y'],ensure_ascii=False)}")
        elif ty=='draw':x.append(f" 시작 {o.get('f')} 시약 {o.get('x')} 답 {o['g']} 함정 {json.dumps(o['p'],ensure_ascii=False)}")
        elif ty=='essay':x+=[' 채점 '+' | '.join(o['r']),' 모범 '+o['m']]
        if o.get('h'):x.append(' h '+o['h'])
        e=j(o.get('e'));k=o.get('k') or ''
        if k and not e:x.append(' k '+k)
        if e:x.append(' e '+e)
        L.append('\n'.join(x))
    s='\n'.join(L);open(f'/home/claude/v14/read/{int(t)+1:02d}.txt','w').write(s);tot+=len(s);print(int(t)+1,len(Q[t]),len(s),end=' | ')
print(tot)
