# 한글 문장 다듬기: 번역체와 부풀린 말을 줄이고 띄어쓰기와 끝맺음을 맞춤. 사실은 바꾸지 않음
import json,re,sys,collections
sys.path.append('/home/claude/v10/var');from vlib import josa
N=collections.Counter()
def b(ch):  # 받침 번호
    return (ord(ch)-0xAC00)%28 if '가'<=ch<='힣' else None
def nom(t): # 반말 끝 -다 → 명사형
    m=re.search(r'([가-힣])다\.?$',t)
    if not m or re.search(r'(이다|아니다)\.?$',t) is None and b(m[1]) is None:return t
    p=t[:m.start()];c=m[1]
    if t.rstrip('.').endswith('갖는다'):return re.sub('갖는다\\.?$','가짐',t)
    if c=='는':return p[:-1]+p[-1]+'음' if p and b(p[-1]) else p+'음'
    k=b(c)
    if k==4 and not t.rstrip('.').endswith(('안다','신다')):return p+chr(ord(c)-4+16)   # 한다→함
    if k==0:return p+chr(ord(c)+16)                                   # 이다→임
    if k==8:return p+chr(ord(c)-8+10) if c not in '길' else p+'긺'
    return p+c+'음'
R=[(r'매우 매우','아주'),(r'매우','아주'),(r'만약 ',''),(r'핵심 열쇠','열쇠'),(r'완벽히|완벽하게','완전히'),(r'완벽한 (?=방향족|평면|겹침|대칭|s-cis|엇갈)','완전한 '),(r'강력한 (?=친핵|산화|환원|염기|산(?!소)|전자|유도|o/p|LiAl|hydride|ortho|끌|활성|이탈|루이스|Lewis|Michael)','센 '),(r'강력하게|강력히','강하게'),(r'극도로','아주'),
 (r'(환원|산화|탈수|축합|치환|가열|제거|활성화|양성자화|가수분해|수소화|전환|변환|분해|중화|이성질화|고리화|안정화|할로젠화|아실화)시켜','\\1해'),(r'(환원|산화|탈수|축합|치환|가열|제거|활성화|양성자화|가수분해|수소화|전환|변환|분해|중화|이성질화|고리화|안정화)시키','\\1하'),(r'(환원|산화|탈수|축합|치환|가열|제거|활성화|양성자화|가수분해|수소화|전환|변환|분해|중화|이성질화|고리화|안정화)시킨','\\1한'),(r'(환원|산화|탈수|축합|치환|가열|제거|활성화|양성자화|가수분해|수소화|전환|변환|분해|중화|이성질화|고리화|안정화)시킬','\\1할'),(r'(환원|산화|탈수|축합|치환|가열|제거|활성화|양성자화|가수분해|수소화|전환|변환|분해|중화|이성질화|고리화|안정화)시킴','\\1함'),
 (r'(으)?로부터(?! ?보호|의)','에서'),(r'거울상이성질체','거울상 이성질체'),(r'부분입체이성질체','부분입체 이성질체'),(r'구조이성질체','구조 이성질체'),(r'입체이성질체','입체 이성질체'),
 (r'노르보르넨','norbornene'),(r'β-π넨','β-pinene'),(r'α-π넨','α-pinene'),(r'퀜칭','quench'),
 (r'존재예요','있어요'),(r'(?<=[요다]) ?\(([^()]*(?:\([^()]*\)[^()]*)*)\)예요\.?',None),(r'^그것은 ',''),(r'(?<=[.] )그것은 ',''),
 (r'(?<=[가-힣)])!','.'),(r'대칭적인','대칭인'),(r'일반적으로','보통'),(r'기본적으로','원래'),(r'결과적으로','그 결과'),(r'궁극적으로','결국'),(r'효과적으로','잘'),(r'효율적으로','잘'),(r'독점적으로','오로지')]
def have(t): # ~를 가진 → ~가 있는. 같은 마디에 주어가 이미 있으면 그대로 둠
    def f(m):
        pre=t[max(0,m.start()-40):m.start()];cl=re.split(r'[,.?(]|고 |며 |면 |서 ',pre)[-1]
        if re.search(r'[가-힣A-Za-z0-9)⁻⁺]+(이|가) ',cl):return m[0]
        v=m[2];r={'진 ':'는 ','지고 있':'','져요':'','지므로':'으므로','지면':'으면','지며':'으며','진다':'다','지는 ':'는 ','짐':'음'}
        if v not in r:return m[0]
        p={'을':'이','를':'가'}[m[1]]
        if v=='지고 있':return p+' 있'
        if v=='져요':return p+' 있어요'
        return p+' 있'+r[v]
    return re.sub(r'(?<=[가-힣A-Za-z0-9)⁻⁺²³*])([을를]) 가(진 |지고 있|져요|지므로|지면|지며|진다|지는 |짐)',f,t)
def fix(t,opt=False):
    if not re.search('[가-힣]',t):return t
    o=t
    for p,r in R:
        if r is None:t=re.sub(p,lambda m:' ('+m[1]+').',t)
        else:t=re.sub(p,r,t)
    t=have(t)
    t=re.sub(r'(원리|규칙|법칙)에 의해서? ','\\1에 따라 ',t)
    def eui(m):
        w=m[1];nx=t[m.end():m.end()+14]
        if '로 ' in nx or not (re.search(r'(공명|가열|산|염기|효소|환원|산화|첨가|빛|열)$',w) or re.search(r'[A-Za-z0-9)⁻⁺]$',w) and not re.search(r'(group|J)$',w)):return m[0]
        k=b(w[-1]);return w+('로 ' if k in(0,8) else '으로 ') if k is not None else josa(w+'로')+' '
    t=re.sub(r'(\S+)에 의해서? ',eui,t)
    t=t.replace('CN로 ','CN으로 ');t=re.sub(r'(?<=[요다]) — (?=\S)','. ',t);t=re.sub(r'(?<=[가-힣)]) — (?=\S)',', ',t);t=re.sub(r'\s{2,}',' ',t)
    if opt:t=nom(t)
    if t!=o:N['고침']+=1
    return t
def walk(x,opt=False,key=None):
    if isinstance(x,str):return fix(x,opt)
    if isinstance(x,list):return [walk(y,key=='o' and i==1 and not isinstance(y,list),key) for i,y in enumerate(x)]
    if isinstance(x,dict):return {k:(v if k in('q','id','v','u','T','hl') else walk(v,False,k)) for k,v in x.items()}
    return x
if __name__=='__main__':
    log=open('/tmp/krlog.txt','w')
    for i in range(1,47):
        for d in('qb','vb'):
            p=f'/home/claude/app/{d}/{i}.js';t=open(p).read();j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
            if d=='qb':
                E=[]
                for o in D:
                    n={k:(o[k] if k in('q','id','v','u') else [[y if a!=1 else fix(y,True) if isinstance(y,str) else y for a,y in enumerate(x)] if a0>=0 and isinstance(x,list) and False else x for a0,x in enumerate(o[k])] if False else walk(o[k],False,k)) for k in o}
                    if isinstance(n.get('o'),list):n['o']=[[x[0],nom(x[1]) if isinstance(x[1],str) else x[1],*x[2:]] if isinstance(x,list) and len(x)>1 else x for x in n['o']]
                    if n!=o:
                        a,c=json.dumps(o,ensure_ascii=False),json.dumps(n,ensure_ascii=False)
                        A,B=re.findall(r'"([^"]*[가-힣][^"]*)"',a),re.findall(r'"([^"]*[가-힣][^"]*)"',c)
                        for x,y in zip(A,B):
                            if x!=y:log.write(o['id']+'\n  - '+x+'\n  + '+y+'\n')
                    E.append(n)
                D=E
            else:D={k:[{a:(c if a in('q','id') else walk(c,False,a)) for a,c in o.items()} for o in L] for k,L in D.items()}
            open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
    print(N)

    # 수업과 그 밖의 글
    import glob
    lg=open('/tmp/krlog2.txt','w');SAFE=[x for x in R if x[0]!=r'(?<=[가-힣)])!']
    for f in ['les','lec','ex','more','extra','apply','act','courses','steps','lessons','bank','explain','content','full','full2','ref','build']:
        p=f'/home/claude/app/{f}.js';t=open(p).read();R[:]=SAFE+[(r'(?<=[요다])!','.')]
        def g(m):
            a=m[0];c=fix(a)
            if c!=a:lg.write(f+'\n  - '+a+'\n  + '+c+'\n')
            return c
        n=re.sub(r"[^'\"`{}<>\\|~\n\[\]]*[가-힣][^'\"`{}<>\\|~\n\[\]]*",g,t);open(p,'w').write(n)
