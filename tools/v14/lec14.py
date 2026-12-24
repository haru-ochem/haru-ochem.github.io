import difflib,glob,re,subprocess
rd=lambda f:open(f).read()
A,B=[rd(f).split('"') for f in('/tmp/lec0.js','/home/claude/app/lec.js')]
F={f:rd(f) for f in sorted(glob.glob('/home/claude/lec/*.txt'))}
for x,y in zip(A,B):
    if x!=y:
        n=0
        for f in F:
            if y in F[f] and len(y)>9:F[f]=F[f].replace(y,x);n+=1
        if not n:print('손으로',y[:80],'→',x[:80])
for f in F:open(f,'w').write(F[f])
R=[('H⁺를 가진 모습','H⁺가 있는 모습'),('전자쌍을 가진 H','전자쌍이 있는 H'),('p 오비탈','p orbital'),('s 오비탈','s orbital'),('분자 오비탈','분자 orbital'),('알킬기를 붙이다','alkyl group을 붙이다'),('산화시키다','산화하다'),
('유발 효과','유도 효과'),('공명, 유발,','공명, 유도,'),('공유 결합','공유결합'),('형식 전하','형식전하'),('탄소 음이온','탄소음이온'),('탄소 양이온','탄소양이온'),('전이 상태','전이상태'),('수소 결합','수소결합'),('산 무수물','acid anhydride'),('이 단원예요','이 단원이에요'),('이 단원는','이 단원은'),('pm이에요','pm예요'),('kJ예요','kJ이에요'),('alpha 탄소','α-탄소'),('beta 탄소','β-탄소'),('alpha 수소','α-수소'),('beta 수소','β-수소'),('alpha H','α-H'),('beta H','β-H'),('beta-keto ester','β-keto ester'),('beta-hydroxy','β-hydroxy'),('alpha와 beta','α와 β'),('M⁺예요','M⁺이에요')]
for f in F:
    s=rd(f);o=s
    for a,b in R:
        if f.endswith('90-words.txt') or f.endswith('95-lexicon.txt'):
            # 앞쪽(찾는 낱말)은 두고 뜻만 고침
            if a.startswith(('alpha','beta')):continue
        s=s.replace(a,b)
    if s!=o:open(f,'w').write(s);print(f[-14:],sum(x!=y for x,y in zip(o.split('\n'),s.split('\n'))))
