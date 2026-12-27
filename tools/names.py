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
def fx(s):return RX.sub(one,s)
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
        if n!=s:
            tot+=1
            if 'fix' in sys.argv:open(p,'w').write(n)
    print('파일',tot,'곳',sum(C.values()));print(C.most_common(400) if '-v' in sys.argv else '')
    if tot and 'fix' not in sys.argv:sys.exit(1)
