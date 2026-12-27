# 분자 이름의 번호 자리를 McMurry 10판(2013 IUPAC 권고) 방식으로 맞춤: 2-butene → but-2-ene. 쓰기: python3 tools/names.py <원본> [fix]
import re,sys,collections
ST='prop|but|pent|hex|hept|oct|non|dec'
RX=re.compile(r"(?<![\w,.′'-])(?P<p>(?:[A-Za-z0-9,()′'\[\].αβ]+-)*?)(?P<l>\d(?:,\d)*)-(?P<s>(?:[Cc]yclo)?(?:(?i:%s)))(?P<x>a(?:di|tri|tetra)ene|a(?:di|tri)yne|ene|yne|an(?:ol|one|al|amine|ethiol)|anedi(?:ol|one|al|amine|thiol)|(?:en|yn)(?:one|al|oic acid|oate|amide|enitrile)|(?:en|yn)-\d-(?:ol|one|amine)|adien-\d-(?:ol|one)|anetriol)(?![a-z])"%ST)
def one(m):
    p,l,s,x=m['p'],m['l'],m['s'],m['x']
    if x.startswith('an') and x!='anedial':
        n=l.count(',')+1
        k={'diol':2,'dione':2,'diamine':2,'dithiol':2,'triol':3}
        t=x[3:] if x.startswith('ane') else x[2:]
        if n!=k.get(t,1):return m[0]
        new=(s+'ane' if x.startswith('ane') else s+'an')+'-'+l+'-'+t
    elif x[0]=='a':new=s+'a-'+l+'-'+x[1:]
    else:
        if ',' in l:return m[0]
        new=s+'-'+l+'-'+x
    if p and p[-1]=='-':
        last=p[:-1].split('-')[-1]
        if re.search(r'(?:yl|oxy|bromo|chloro|fluoro|iodo|nitro|amino|deuterio|hydroxy|cyano|azido|oxo|ylidene|ethynyl|vinyl|yl\)|phenoxy|sulfanyl|acetyl)$',last):p=p[:-1]
        elif not re.search(r'^(?:cis|trans|meso|Meso|racemic|[αβ]|\(.*\))$',last):return m[0]
    return p+new
# 둘째 단계: 2013 권고(3판, 2023-12)의 자리 번호 규칙 P-14.3.3, P-14.3.4. 번호가 하나라도 필요하면 모두 적음
#   1-methylcyclohexene → 1-methylcyclohex-1-ene, 2-chloroethanol → 2-chloroethan-1-ol, cyclohex-2-enone → cyclohex-2-en-1-one
#   치환기가 하나뿐인 cyclohexanol, bromobenzene과 propene, ethanol은 1을 적지 않음(P-14.3.4.2)
CY='prop|but|pent|hex|hept|oct|non|dec'
END=r"(?:yl|oxy|bromo|chloro|fluoro|iodo|nitro|amino|hydroxy|cyano|azido|oxo|ylidene|sulfanyl|deuterio|\)|\])"
W=r"(?<![\w,.′'-])"
R1=re.compile(W+r"((?=[^\s가-힣]*?\d)[\w,()′'\[\]-]*?"+END+r")(cyclo(?:%s))(ene|yne|anol|anone|anamine|anethiol)(?![a-z])"%CY)
R2=re.compile(W+r"((?=[^\s가-힣]*?\d)[\w,()′'\[\]-]*?"+END+r")(prop(?=ene|yne)|eth(?=anol|anamine|anone|anethiol))(ene|yne|anol|anamine|anone|anethiol)(?![a-z])")
R3=re.compile(r"((?i:cyclo)(?:%s))-(\d)-enone(?![a-z])"%CY);R4=re.compile(r"((?i:cyclo)(?:%s)a)-(\d,\d)-dienone(?![a-z])"%CY)
PAR='phenol|aniline|toluene|anisole|benzaldehyde|benzonitrile|benzoic acid|benzoate|benzoyl chloride|acetophenone|propiophenone|styrene|benzenesulfonic acid|benzyl bromide|benzyl alcohol|benzyl chloride|benzamide|acetanilide'
SB='bromo|chloro|fluoro|iodo|nitro|cyano|amino|hydroxy|methoxy|ethoxy|methyl|ethyl|propyl|butyl|tert-butyl|isopropyl|allyl|cyclopropyl|formyl|acetyl|vinyl|carboxy'
NO=dict(o=2,m=3,p=4)
R5=re.compile(W+r"(?<!\()([omp])-((?:%s)(?:%s))(?![a-z])"%(SB,PAR));R6=re.compile(W+r"(?<!\()([omp])-(di(?:%s)benzene|xylene)(?![a-z])"%SB)
R7=re.compile(W+r"(?<!\()([omp])-(%s)((?:%s)benzene)(?![a-z])"%(SB,SB));R8=re.compile(W+r"(?<!\()([omp])-(cresol|toluidine|anisidine|toluic acid|toluate|tolualdehyde|tolunitrile|cymene)(?![a-z])")
T8={'cresol':'methylphenol','toluidine':'methylaniline','anisidine':'methoxyaniline','toluic acid':'methylbenzoic acid','toluate':'methylbenzoate','tolualdehyde':'methylbenzaldehyde','tolunitrile':'methylbenzonitrile'}
def sfx(x):return '-1-'+x if x in('ene','yne') else 'an-1-'+x[2:] if x!='anethiol' else 'ane-1-thiol'
def okp(p):   # 자리 번호가 있고(N-만 있으면 아님) 괄호가 맞는 이름만
    if p.count('(')!=p.count(')') or p.count('[')!=p.count(']'):return False
    q=re.sub(r'^(?:(?:\([\dRSEZrs,]+\)|cis|trans|meso)-)+','',p);return bool(re.search(r"(?:^|[^\w])\d",q)) and not re.match(r"^\(.*\)$",q)
def two(m):return m[1]+m[2]+sfx(m[3]) if okp(m[1]) else m[0]
R9=re.compile(W+r"([234])-(%s)(aceto|propio)phenone(?![a-z])"%SB)
def pin(s):
    s=R3.sub(r'\1-\2-en-1-one',s);s=R4.sub(r'\1-\2-dien-1-one',s);s=R1.sub(two,s);s=R2.sub(two,s)
    s=R5.sub(lambda m:f'{NO[m[1]]}-{m[2]}',s);s=R6.sub(lambda m:f'1,{NO[m[1]]}-{m[2]}',s);s=R7.sub(lambda m:f'1-{m[2]}-{NO[m[1]]}-{m[3]}',s)
    s=R9.sub(lambda m:f'1-({m[1]}-{m[2]}phenyl)'+('ethan' if m[3]=='aceto' else 'propan')+'-1-one',s)
    return R8.sub(lambda m:f'{NO[m[1]]}-{T8[m[2]]}' if m[2] in T8 else m[0],s)
def fx(s):return pin(RX.sub(one,s))
if __name__=='__main__':
    import glob
    A=sys.argv[1].rstrip('/')+'/';F=sorted(glob.glob(A+'qb/*.js')+glob.glob(A+'vb/*.js'))+[A+x+'.js' for x in 'ex act syn vsrc vbn lec lec47 les ref ref23 apply cards courses dx explain story steps extra full full2 add22 bio1 bio2 content lessons more bank'.split()]
    C=collections.Counter();tot=0
    for p in F:
        s=open(p).read();k=0
        def f(m):
            global tot
            r=one(m)
            if r!=m[0]:C[m[0]+' → '+r]+=1
            return r
        n=RX.sub(f,s)
        for a in set(re.findall(r"[A-Za-z0-9(][\w,()′'\[\]-]*(?: acid| chloride| bromide| alcohol)?",n)):
            b=pin(a)
            if b!=a:C[a+' → '+b]+=len(re.findall(re.escape(a),n))
        n=pin(n)
        if n!=s:
            tot+=1
            if 'fix' in sys.argv:open(p,'w').write(n)
    print('파일',tot,'곳',sum(C.values()));print(C.most_common(400) if '-v' in sys.argv else '')
    if tot and 'fix' not in sys.argv:sys.exit(1)
