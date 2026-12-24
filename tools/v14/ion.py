import sys,re,glob
sys.path.insert(0,'/home/claude/v14')
from sweep import fin
P={'은':'은는','는':'은는','이':'이가','가':'이가','을':'을를','를':'을를','과':'과와','와':'과와'}
def ion(s):
    def g(m):
        f=fin(m[1])
        if f is None:return m[0]
        j=m[3]
        n=P[j][0 if f else 1] if j in P else ('이에요' if f else '예요') if j in('이에요','예요') else ('으로' if f==1 else '로')
        return m[1]+m[2]+n
    return re.sub(r'([A-Za-z][A-Za-z0-9]*)([⁻⁺])(이에요|예요|으로|로|[은는이가을를과와])(?![가-힣])',g,s)
c=0
for f in glob.glob('app/*.js')+glob.glob('lec/*.txt'):
    if 'min.js' in f or f.endswith('/lec.js') or f.endswith('ex.js'):continue
    s=open(f).read();n=ion(s)
    if n!=s:
        d=sum(a!=b for a,b in zip(re.split(r'\s',s),re.split(r'\s',n)));c+=d;open(f,'w').write(n);print(f,d)
