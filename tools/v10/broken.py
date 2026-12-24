# 반쯤 바뀐 낱말(프로π니드, 2-ene알 …)을 바른 영어 이름으로. 자료를 다시 만들면 krfix 앞에서 돌림
import glob,re
R=[('chloro설π트','chlorosulfite'),('bromo포스π트','bromophosphite '),('프로π니드','propynide'),('스π로','spiro'),('-ene알','-enal'),('propane이산','propanedioic acid'),('propanetri올','propanetriol'),('propanethio에이트','propanethioate'),('cyclohexadiene온','cyclohexadienone'),('diene친화체','dienophile'),('alkyl리덴','alkylidene '),('acetyl륨','acylium'),('cyano젠','cyanogen'),('dial콕시','dialkoxy'),('cyclo부테논','cyclobutenone'),('cyclo헵테논','cycloheptenone'),('bromo포름','bromoform'),('산 촉매 methanol화','산과 CH3OH로 고리 열기'),('di축','diaxial'),('yne접','이웃'),('1,2-이웃 관계','1,2-(ortho) 관계'),('(propanedioic acid, propanedio','(propanedio')]
def jo(m):
    w,j=m[1],m[2];b=bool(re.search(r'(l|m|n|ne|me|ng|b|c|k|p|t(?!e)|al|ol|ide(?!)|acid|d)$',w)) and not re.search(r'(phile|ide|ite|ate|one|ene)$',w)
    b=b or bool(re.search(r'(phile|enone|one|ene)$',w))
    if w.endswith(('ide','ite','ate','spiro','oxy')):b=False
    P={'은':('은','는'),'는':('은','는'),'이':('이','가'),'가':('이','가'),'을':('을','를'),'를':('을','를'),'과':('과','와'),'와':('과','와'),'으로':('으로','로'),'로':('으로','로'),'이에요':('이에요','예요'),'예요':('이에요','예요'),'이라':('이라','라'),'라':('이라','라')}
    r=P[j][0 if b else 1]
    if j in('으로','로') and re.search(r'(l|phile|al|ol)$',w):r='로'
    return w+r
n=0
for f in glob.glob('/home/claude/app/qb/*.js')+glob.glob('/home/claude/app/*.js'):
    if 'pdf' in f or 'smiles' in f:continue
    t=o=open(f).read()
    for a,b in R:
        n+=t.count(a);t=t.replace(a,b)
    if t!=o or '/qb/' in f:
        t=re.sub(r'(chlorosulfite|bromophosphite|propynide|spiro|[a-z0-9-]+-enal|propanedioic acid|propanetriol|propanethioate|cyclohexadienone|dienophile|alkylidene|cyanogen|dialkoxy|cyclobutenone|cycloheptenone|bromoform) ?(은|는|이|가|을|를|과|와|으로|로|이에요|예요|이라|라)(?![가-힣])',jo,t)
    if t!=o:open(f,'w').write(t)
print(n)
