# 전보처럼 줄인 옛 해설(= 와 느낌표, 구호)을 문장으로 풀어 씀
import sys,re;sys.path.insert(0,'/tmp')
from ql import *
def core(w):
    w=w.rstrip(' .!?"\'”’')
    while w.endswith((')',']')):
        i=max(w.rfind('('),w.rfind('['))
        if i<=0:break
        w=w[:i].rstrip()
    return w
def fin(w):
    w=core(w)
    if not w:return False
    c=w[-1]
    if '가'<=c<='힣':return (ord(c)-0xac00)%28>0
    if c.isdigit():return c in'013678'
    m=re.search(r'[A-Za-z]+$',w)
    if m:
        x=m[0]
        if len(x)==1 or x.isupper():return x[-1].upper() in 'LMNR'
        return bool(re.search(r'(l|m|n|ng|le|ol|al|ne(?<=ane)|ne(?<=ene)|ne(?<=yne)|ine|one|ide$^|ism|k|p|t(?<=[aeiou]t)|ck)$',x)) and not re.search(r'(gle)$',x) or bool(re.search(r'(ane|ene|yne|ine|one|ole|ule)$',x))
    return c in '°%'and False
yo=lambda w:'이에요' if fin(w) else '예요'
nun=lambda w:'은' if fin(w) else '는'
END=re.compile(r'(요|다|죠|까|시오|세요|음|함|됨|임)$')
def one(x):
    a=x;x=x.strip()
    x=re.sub(r'^(?:[가-힣A-Za-z0-9() +·,-]{0,24})?(?:핵심|치트키|비법|꿀팁|황금 [가-힣 ]*규칙|원리|공식)\s*:\s*','',x)
    for u,v in(('무조건 ',''),('황금 ',''),('3대장 염기','대표 염기 셋'),('의 합작품',' 때문'),(' 승리',' 쪽이 높음'),('즉시 achiral 확정','achiral'),('엄격한 ',''),('압도해요','이겨요'),('완벽 ',''),('완벽히 ','')):x=x.replace(u,v)
    bang=x.endswith('!');x=x.rstrip('!. ').strip()
    m=re.match(r'^([^=≠→|<>:]{2,70}?) = ([^=≠|<>]+)$',x)
    if m and m[1].count('(')==m[1].count(')') and m[1].count('[')==m[1].count(']') and re.search('[가-힣A-Za-z]{2}',m[1]) and not re.search(r' [+×] |k\(|[\d)] ?[-+×/−] ?[\d(]|^[\d(]|pKa|ΔG|Keq|log|%|^C\d|IHD',m[1]) and re.search('[가-힣A-Za-z]{2}',m[2]):
        l,r=m[1].strip(),m[2].strip()
        if re.search(r'(예요|이에요|요)$',r):x=f'{l}{nun(l)} {r}'
        else:x=f'{l}{nun(l)} {r}{"" if END.search(core(r)) and not r.endswith(")") else yo(r)}'
    elif bang and re.search('[가-힣]',x) and not re.search(r'(요|다|죠|까|금지)$',core(x)):x+=yo(x)
    x=re.sub(r'(함|됨|임)$',lambda m:{'함':'해요','됨':'돼요','임':'이에요'}[m[0]],x)
    x=re.sub(r'가능(이에요)?$','가능해요',x);x=re.sub(r'불가(예요)?$','안 돼요',x);x=re.sub(r' ?금지$','하면 안 돼요',x)
    if x and x[-1] not in '.?':x+='.'
    return x if a.strip()!=x.rstrip('.') else a
def f(s):
    if not re.search('[가-힣]',s) or not re.search(r'!| = |핵심|치트키|황금|무조건|승리',s):return s
    P=re.split(r'(?<=[^\d][.!?])\s+(?=[^\s)])',s);y=' '.join(one(p) for p in P if p.strip());return y.replace('  ',' ').replace('예요예요','예요').replace('요요.','요.')
if __name__=='__main__':
    import random
    ch=[];x=open('/home/claude/app/ex.js').read()
    y=re.sub(r'"((?:[^"\\]|\\.)*)"',lambda m:'"'+f(m[1])+'"' if re.search('[가-힣]',m[1]) and '|' not in m[1] else m[0],x)
    if 'go' in sys.argv:open('/home/claude/app/ex.js','w').write(y)
    for t in range(1,47):
        h,L=load(t)
        for o in L:
            if o['t']=='essay':continue
            def g(v):
                w=f(v);ch.append((o['id'],v,w)) if w!=v else 0;return w
            o['k']=g(o['k']);o['e']=[g(z) for z in o['e']]
            if o['t']=='choice':
                for z in o['o']:
                    if z[2]:z[2]=g(z[2])
        if 'go' in sys.argv:save(t,h,L)
    print(len(ch));random.seed(int(sys.argv[1]));[print(a,'\n -',b[:170],'\n +',c[:170]) for a,b,c in random.sample(ch,min(45,len(ch)))]
