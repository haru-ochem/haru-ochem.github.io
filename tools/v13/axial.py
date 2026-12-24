# 문제은행의 '축, 적도'를 수업과 같은 말(axial, equatorial)로 맞춤
import re,glob,os,sys
B='/home/claude/app_v12_backup/';A='/home/claude/app/'
JE=[('예요','이에요'),('이에요','이에요'),('에서','자리에서'),('에는','자리에는'),('에','자리에'),('가 ','이 '),('는 ','은 '),('를 ','을 '),('와 ','과 '),('라서','이라서'),('라','이라'),('든','이든'),('형이라서','이라서'),('형이','이')]
def eq(m):
    r=m.group(2)
    for a,b in JE:
        if r.startswith(a):return m.group(1)+(' ' if b.startswith('자리') else '')+b+r[len(a):]
    return m.group(1)+r
def one(s,n=0):
    if re.search(r'Fischer|Newman|C2-C3 축|C=O 결합 축|C=O 축|축 chiral|삼중결합 축|핵간 축|IR 파수|대칭면|거울면|정사면체 축',s) and not re.search('의자|equatorial|axial',s):return s
    if not re.search(r'적도|축|수평',s):return s
    s=re.sub(r'(?<![가-힣])이축형?(\((?:1,3|trans)-diaxial\))?',lambda m:'diaxial',s)
    s=re.sub(r'이적도형?','적도',s) if 'x' in s and False else s.replace('이적도형','diequatorial').replace('이적도','diequatorial')
    s=re.sub(r'diequatorial라','diequatorial이라',s)
    s=re.sub(r'적도 ?(방향|위치)',lambda m:'적도' if m.group(1)=='방향' else '적도 자리',s)
    s=re.sub(r'(적도)(?!면)(?:\((?:equatorial|eq|e)\))?([가-힣]*[ .,]?)',lambda m:eq(re.match(r'(.{10})(.*)','equatorial'+m.group(2),re.S)),s)
    s=s.replace('수평 적도면','적도면')
    ring=n in(11,12,15,18,19,27,30) or re.search(r'equatorial|axial|의자|cyclohex|decal|고리|A값|1,[234]|kJ|H를|수소|Br|축, |methyl|치환',s)
    if ring:
        s=re.sub(r'(?<![가-힣])(?<!결합 )(?<!핵간 )(?<!대칭 )(?<!회전 )(?<!C2-C3 )(?<!C\d–C\d )(?<!orbital )축(?![합약퇴적소도])( ?방향| ?위치)?(?:\((?:axial|ax|a)\))?((?:예요|이에요|에서|에는|에|으로)?)',lambda m:'axial'+(' 자리' if (m.group(1) or '').strip()=='위치' or m.group(2) in('에서','에는','에') else '')+{'예요':'이에요','으로':'로'}.get(m.group(2),m.group(2)),s)
        s=re.sub(r'한쪽이 적도면','한쪽이 equatorial이면',s)
        if '평면에 수평' not in s:s=re.sub(r'수평(?: ?(방향|위치))?(?:\((?:equatorial|eq|e)\))?((?:형)?(?:이에요|예요|에|이|과|을|은|)?)',lambda m:'equatorial'+(' 자리' if m.group(1)=='위치' or m.group(2)=='에' else '')+m.group(2),s)
    s=s.replace('자리이에요','자리예요').replace('고리 axial 자리에 수직','고리 평면에 수직').replace('equatorial위 -OH','equatorial -OH').replace('axial 위(axial up)이','위쪽 axial이').replace('axial 아래(axial down)','아래쪽 axial').replace('equatorial)예요','equatorial)이에요').replace('ial예요','ial이에요').replace('ial으로','ial로').replace('equatorial형(equatorial)','equatorial형').replace('equatorial 쪽으로 비스듬히','바깥쪽으로 비스듬히').replace('trans-diaxial(trans-diaxial)','trans-diaxial').replace('equatorial(diequatorial)','diequatorial').replace('자리 자리','자리')
    return s
if __name__=='__main__':
    show=len(sys.argv)>1;S={}
    for g in sorted(glob.glob(A+'qb/*.js')+glob.glob(B+'vb/*.js')):
        rel='/'.join(g.split('/')[-2:]);t=open(g).read()
        def f(m):
            x=m.group(0)
            if not re.search('[가-힣]',x):return x
            y=one(x,int(rel.split('/')[1][:-3]))
            if y!=x:S.setdefault((x,y),rel)
            return y
        u=re.sub(r'"(?:[^"\\]|\\.)*"',f,t)
        if u!=t and not show:open(A+rel,'w').write(u)
    print('바꾼 문장',len(S))
    if show:
        import random;random.seed(int(sys.argv[1]));L=list(S.items());random.shuffle(L)
        for (x,y),r in L[:int(sys.argv[2])]:print(r,'|',x[:110],'\n    →',y[:130])
    # 예제와 유형 이름
    t=open(B+'ex.js').read();P=re.split(r'(?="\d+-\d+":\{)',t);out=[]
    for x in P:
        k=re.match(r'"(\d+)-',x);n=int(k.group(1))+1 if k else 0
        out.append(re.sub(r'"(?:[^"\\]|\\.)*"',lambda m:one(m.group(0),n) if re.search('[가-힣]',m.group(0)) else m.group(0),x) if n in(11,12,15,18,19,30) else x)
    open(A+'ex.js','w').write(''.join(out))
    t=open(B+'vbn.js').read().replace('의자형: 축과 적도','의자형: axial과 equatorial').replace('E2의 자리: 반대편 축','E2의 자리: 반대편 axial H');open(A+'vbn.js','w').write(t)
    t=open(B+'full.js').read().replace('축·적도는','axial·equatorial은').replace('축·적도','axial·equatorial');open(A+'full.js','w').write(t)
