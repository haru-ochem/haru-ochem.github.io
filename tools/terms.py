# 문제와 풀이의 용어를 수업에서 가르친 말로 맞춤. 조사도 함께 고침. 쓰기: python3 tools/terms.py <원본 폴더> [fix]
# fix가 없으면 어긋난 말이 남은 곳만 셈(검사용)
import re,sys,glob
A=sys.argv[1].rstrip('/')+'/';FIX='fix' in sys.argv
V=[('이에요','예요'),('이예요','예요'),('이었','였'),('이라','라'),('이며','며'),('이면','면'),('이고','고'),('이므로','므로'),('이나','나'),('이지','지'),('이여','여'),('이어','여'),('이기','기'),('이든','든'),('으로','로'),('을','를'),('은','는'),('과','와')]
def off(s):   # 받침 있던 말 자리에 받침 없는 말
    for a,b in V:
        if s.startswith(a):return b+s[len(a):]
    return re.sub(r'^이(?=[\s),.]|$)','가',s)
def on(s):    # 받침 없던 말 자리에 받침 있는 말
    for a,b in [('예요','이에요'),('였','이었'),('라 ','이라 '),('라서','이라서'),('며','이며'),('면','이면'),('나 ','이나 '),('로 ','으로 '),('로서','으로서'),('를','을'),('는','은'),('와','과')]:
        if s.startswith(a):return b+s[len(a):]
    return re.sub(r'^가(?=[\s),.])','이',s)
T=lambda r,n,f=None:(re.compile(r),n,f)
R=[T(r'lone pair\(비공유 ?전자쌍\)','lone pair'),T(r'비공유 ?전자쌍\(lone pair\)','lone pair',off),T(r'비공유 ?전자쌍','lone pair',off),T(r'비공유 (?=\d쌍)','lone pair '),T(r'비공유쌍|비공유 쌍','lone pair',off),T(r'비공유 ?전자\(홀전자\)','홀전자'),T(r'비공유 ?전자(?!쌍)','lone pair 전자'),T(r'비공유 한 쌍','lone pair 하나'),T(r'비공유 (?=쌍)','lone '),T(r'결합·비공유 패턴','결합과 lone pair의 모습'),T(r'비공유(?= ?\d|\)|,| 패턴)','lone pair'),
T(r'탄소 ?양이온\(carbocation\)|carbocation\(탄소 ?양이온\)','carbocation'),T(r'탄소양이온','carbocation'),T(r'탄소음이온\(carbanion\)|carbanion\(탄소음이온\)','carbanion'),T(r'탄소음이온','carbanion'),
T(r'부분입체 ?(?:이성질체)?\(diastereomers?\)|diastereomer\(부분입체 ?(?:이성질체)?\)','diastereomer'),T(r'부분입체 ?이성질체','diastereomer'),T(r'부분입체','diastereomer'),
T(r'거울상 ?이성질체\(enantiomers?\)|enantiomer\(거울상 ?이성질체\)','enantiomer'),T(r'거울상 ?이성질체','enantiomer'),
T(r'불포화도\((?:IHD|DoU)\)|IHD\(불포화도\)','불포화도'),T(r'불포화도\(IHD, ?','불포화도('),T(r'(?<![A-Za-z])IHD(?![A-Za-z])(?=[^"]*[가-힣])','불포화도'),
T(r'극성 비양성자성','polar aprotic'),T(r'극성 양성자성','polar protic'),T(r'비양성자성\(aprotic\)','aprotic'),T(r'비양성자성','aprotic'),T(r'양성자성\(protic\)','protic'),T(r'(?<!비)양성자성','protic'),
T(r'라세미\(racemic\)','racemic',on),T(r'라세미화','racemic으로 섞임'),T(r'라세미','racemic',on),
T(r'반방향족성','antiaromatic'),T(r'비방향족성','nonaromatic'),T(r'반방향족\(antiaromatic\)','antiaromatic'),T(r'반방향족','antiaromatic'),T(r'비방향족\(nonaromatic\)','nonaromatic'),T(r'비방향족','nonaromatic'),
T(r'공액\(conjugated\)','conjugated'),T(r'공액된 ','conjugated '),T(r'(?<!초)공액 (?=[A-Za-z0-9α-ω])','conjugated '),T(r'고립된 (?=[A-Za-z0-9])','isolated '),T(r'고립 (?=[A-Za-z0-9])','isolated '),
T(r'위치선택성\(regioselectivity\)','regioselectivity',off),T(r'위치선택성','regioselectivity',off),
T(r'저자장\(?downfield\)?|저자장 downfield','downfield',off),T(r'저자장','downfield',off),T(r'고자장\(upfield\)|고자장 upfield','upfield',off),T(r'고자장','upfield',off),
T(r'오존분해\(ozonolysis\)|ozonolysis\(오존분해\)','ozonolysis'),T(r'오존분해','ozonolysis'),T(r'단위체','monomer'),T(r'가용매분해\(solvolysis\)','solvolysis'),T(r'가용매분해','solvolysis'),
T(r'반의자형 ?\(half-chair','half-chair('),T(r'반의자형','half-chair',off),T(r'(?:꼬인|비틀린|뒤틀린) ?배형 ?\(twist-?boat\)','twist-boat',off),T(r'(?:꼬인|비틀린|뒤틀린) ?배형','twist-boat',off),T(r'배형 ?\(boat\)','boat',off),T(r'(?<![가-힣])배형','boat',off),
T(r'피크','봉우리'),T(r'전이 상태','전이상태'),T(r'입체 중심','입체중심'),T(r'알짜전하','알짜 전하'),T(r'출발물질','출발 물질'),T(r'카이랄','chiral'),T(r'토토머','tautomer'),
T(r'비conjugated ','conjugated가 아닌 '),T(r'극(?=upfield|downfield)','아주 '),T(r'(isolated|conjugated) diene\(\1 diene\)',r'\1 diene'),T(r'twist-boat \(twist-boat, ?','twist-boat ('),
# 괄호 뒤의 조사
T(r'(?<=lone pair)(\([^()가-힣]*\))(?=이 |을 |은 |이에요|이며|으로 )',r'\1',off),T(r'((?:half-chair|boat|upfield|downfield)\((?:[^()가-힣]|작은|큰|이상)*\))(?=이 |을 |은 |이에요|이며|으로 )',r'\1',off),
# 같은 말이 겹친 괄호
T(r'\b(lone pair|carbocation|carbanion|diastereomer|enantiomer|racemic|antiaromatic|nonaromatic|conjugated|isolated|regioselectivity|downfield|upfield|ozonolysis|monomer|solvolysis|boat|twist-boat|half-chair)\(\1s?\)',r'\1'),T(r'half-chair\(, ?','half-chair('),T(r'half-chair\(\)','half-chair',off)]
def fx(s):
    n=0
    for r,new,f in R:
        i=0;o='';
        for m in r.finditer(s):
            o+=s[i:m.start()]+m.expand(new);i=m.end();n+=1
            if f:
                t=s[i:i+4];u=f(t)
                if u!=t:
                    k=next(k for k in range(5) if u.endswith(t[k:]) );o+=u[:len(u)-len(t[k:])] ;i+=k
        s=o+s[i:]
    return s,n
F=sorted(glob.glob(A+'qb/*.js')+glob.glob(A+'vb/*.js'))+[A+x for x in('ex.js','act.js','syn.js','vbn.js','vsrc.js')]
if __name__=='__main__':
    tot=0
    for p in F:
        s=open(p).read();n2,n=fx(s);tot+=n
        if n and FIX:open(p,'w').write(n2)
        elif n:print(p[len(A):],n)
    print('고침' if FIX else '어긋난 말',tot)
    if tot and not FIX:sys.exit(1)
