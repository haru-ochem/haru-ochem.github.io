# 풀이가 한 줄뿐인 문제에는 외울 규칙을 둘째 줄로 붙임. 틀리거나 어색한 규칙은 고침
import json,re
K={'12-95':'고리 탄소도 두 갈래 길이 다르면 서로 다른 가지로 세요.','25-80':'HCl은 ROOR를 넣어도 radical 길로 가지 않아요. Markovnikov 방향 그대로예요.','24-06':'말단에 sp C–H가 있어야 acetylide를 만들 수 있어요.','P12-34':'cyclohexane의 1,3-자리에 서로 다른 치환기가 있으면 두 탄소 모두 chiral center예요.','07-21':'산이 carbonyl에 H⁺를 붙이면 탄소가 +를 더 많이 띠어 친핵체를 잘 받아요.','07-57':'histidine 곁사슬의 imidazole이 몸속에서 산과 염기 노릇을 모두 하는 것도 이 때문이에요.','07-06':'sp³ 탄소는 공명이 지나가지 못하는 벽이에요.','08-60':'황 작용기 넷: cysteine은 thiol, methionine은 sulfide, cystine은 disulfide, acetyl-CoA는 thioester예요.','08-21':'C–N이면 amine, C=N이면 imine, C≡N이면 nitrile이에요.','08-58':'caffeine의 C=O는 양쪽이 N이라 ketone이 아니에요.','25-97':'가장 약한 C–H는 고리 옆 3차 자리예요.','P30-03':'말단 alkyne에는 NaOH(15.7)로 모자라요. NaNH2(36)나 NaH(35)를 써요.','P12-24':None}
bi=lambda s:{s[i:i+2] for i in range(len(s)-1)};nz=lambda s:re.sub(r'[\s.,()→=:+]|예요|이에요','',s);n=m=0
for i in range(1,47):
    p=f'/home/claude/app/qb/{i}.js';t=open(p).read().replace('cis틴','cystine').replace('β-lactam(β-lactam)','β-lactam')
    j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
    for o in D:
        if o['id']=='P30-03':o=D[D.index(o)]=json.loads(json.dumps(o,ensure_ascii=False).replace('pKa 38','pKa 36').replace('NH3(38)','NH3(36)').replace('NaNH2(38)','NaNH2(36)').replace('10^13','10^11'))if False else o
        if K.get(o['id']):o['k']=K[o['id']];m+=1
        if o['id']=='P30-03':
            x=json.loads(json.dumps(o,ensure_ascii=False).replace('pKa 38','pKa 36').replace('(38)','(36)').replace('10^13','10^11'));o.clear();o.update(x)
        if o.get('e') and len(o['e'])==1 and o.get('k'):
            a,b=bi(nz(o['e'][0])),bi(nz(o['k']))
            if b and len(a&b)/len(b)<.62:o['e'].append(o['k']);n+=1
    open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
print(n,m)
