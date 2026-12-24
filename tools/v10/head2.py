import json,re,sys
go='go' in sys.argv
ST=re.compile(r"^(\d(?:C[=–\-(H]|CH|CuLi|O |CHC|CCH)|[-–](?!\d+[ ,.°]|\d+[(\s은는이]|[A-Z]?[A-Za-z]?\d? ?[=]|\d[ ,은(]|\d+\.\d|\d+ °C|NH|OH|O|C|N|S|H|tBu|I)[\da-z가-힣]|/\[|/\(|↔ \(S|(과|와|는|은|을|를|에서|의) )")
MAN={('01-','')}
FIX={ # 원문에서 확인해 손으로 채운 앞머리
 '09-89':[('/[HA]','[A⁻]')],'12-51':[('↔ (S)','(R) ')],'12-52':[('2R→','('),],'14-09':[('을 2배','[CH3Br]')],'16-17':[]}
MANUAL={('05-61','ko'):('에서 ',''),('11-65','ko'):('에서 ',''),('P05-13','e'):('-1-yne','3-methylpent-1-yne'),('08-39','e'):('3C','(CH3)3C'),('08-40','e'):('2CH','(CH3)2CH'),('08-48','e'):('3C','(CH3)3C'),('09-89','e'):('/[HA]','[A⁻]/[HA]'),('12-51','e'):('↔','(R) ↔'),('12-86','ko'):('-거울상','(R)-거울상'),('12-89','o2'):('과','(R)과'),('P12-31','ko'):('-이성','(R)-이성'),('14-09','e'):('을','[CH3Br]을'),('14-93','ko'):('-alc','(R)-alc'),('P16-17','h'):('에서','(R)에서'),('19-05','ko'):('/','(R)/'),('19-05','e'):('/','(R)/'),('19-60','h'):('-산','(R)-산'),('19-89','e'):('과','(R)과'),('20-20','o2'):('2C','(CH3)2C'),('20-84','o2'):('는','(E)는'),('22-29','e'):('2C','(CH3)2C'),('22-67','h'):('-','(E)-'),('22-67','k'):('-','(E)-'),('22-67','o2'):('-','(E)-'),('24-22','e'):('3C','(CH3)3C'),('26-83','h'):('에서','(S)에서'),('28-59','e'):('3CH','(CH3)3CH'),('30-70','o2'):('-','(E)-'),('33-32','e'):('-','[10]-'),('33-50','ko'):('-','[14]-'),('33-50','o2'):('-','[N]-'),('33-52','ko'):('-','[18]-'),('33-52','k'):('-','[18]-'),('39-73','o2'):('-','(E)-'),('41-62','e'):('2O','(RCO)2O'),('41-78','e'):('2O','(CH3CO)2O'),('41-98','e'):('2O','(CH3CO)2O'),('P42-12','h'):('는','(A)는'),('16-03','e'):('3C+','(CH3)3C+'),('19-65','e'):('이 나오면','(R)이 나오면')}
log=[];n=0
def pre(s,o,full):
    J=o['q']+' ‖ '+' ‖ '.join(x[0] for x in o.get('o',[]) if isinstance(x,list))+' ‖ '+json.dumps(o,ensure_ascii=False)
    m=re.match(r"[-–]?[A-Za-z0-9=\-,']{2,}",s)
    if m:
        f=m[0].rstrip('-,');c=[]
        while len(f)>=3 and not c:
            c=[x[1] for x in re.finditer(r"(\((?:[^()]{1,14}|[^()]*\([^()]*\)[^()]*)\))"+re.escape(f)+(r'(?![a-z])' if len(f)>4 else ''),J)]
            if c or len(f)<6 or not f.startswith('-'):break
            f=f[:-2]
        if c:
            used={x for x in set(c) if x+f in full}
            d=[x for x in c if x not in used] or c
            return d[0]
    return None
def fx(t,o,w):
    global n
    out=[]
    for s in re.split(r'(?<=[요다까]\. )',t):
        m=MANUAL.get((o['id'],w))
        if m and s.startswith(m[0]):s=m[1]+s[len(m[0]):];n+=1;log.append((o['id'],w,'손',s[:80],''))
        elif o['id']=='33-50' and w=='e' and s.startswith('-ann'):s=('[14]' if '14π' in s else '[12]')+s;n+=1;log.append((o['id'],w,'손',s[:60],''))
        elif ST.match(s):
            p=pre(s,o,t);log.append((o['id'],w,p,s[:80],o['q'][:90]))
            if p:s=p+s;n+=1
        out.append(s)
    return ''.join(out)
for i in range(1,47):
    p=f'/home/claude/app/qb/{i}.js';t=open(p).read();j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
    for o in D:
        for k in('ko','h','k'):
            if o.get(k):o[k]=fx(o[k],o,k)
        if o.get('e'):o['e']=[fx(x,o,'e') for x in o['e']]
        if isinstance(o.get('o'),list):
            for x in o['o']:
                if isinstance(x,list):
                    for a in(1,2):
                        if len(x)>a and isinstance(x[a],str):x[a]=fx(x[a],o,'o'+str(a))
        if isinstance(o.get('p'),list):
            for x in o['p']:
                if isinstance(x,list) and len(x)>1 and isinstance(x[1],str):x[1]=fx(x[1],o,'p')
    if go:open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
for l in log:
    if '-v' in sys.argv or not l[2]:print(*l,sep=' | ')
print(len(log),n)
