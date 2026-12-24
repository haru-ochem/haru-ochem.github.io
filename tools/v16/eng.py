# 원서 문제 만들기 도구. bk/NN.txt 한 줄이 문제 하나. 답은 RDKit과 OPSIN으로 확인
import sys,re,json,os,collections,random,glob
sys.path[:0]=['/home/claude/v16/var','/home/claude/v15','/home/claude/v10']
_o=sys.stdout;sys.stdout=open(os.devnull,'w')
import x2,vlib
from vlib import *
import r1,r2,r3,r4
sys.stdout=_o
from py2opsin import py2opsin
_P='/home/claude/v16/ops.json';OP=json.load(open(_P)) if os.path.exists(_P) else {}
def ops(L):
    L=[n for n in dict.fromkeys(L) if n and n not in OP]
    if L:
        fd=os.dup(2);dn=os.open(os.devnull,1);os.dup2(dn,2)
        try:r=py2opsin(L)
        finally:os.dup2(fd,2)
        r=r if isinstance(r,list) else [r]
        for n,s in zip(L,r):OP[n]=s
        json.dump(OP,open(_P,'w'))
STM=['','meth','eth','prop','but','pent','hex','hept','oct','non','dec','undec','dodec'];SN='|'.join(sorted(STM[1:],key=len,reverse=True))
END='ene|yne|adiene|atriene|adiyne|en|yn'
def mod(n):
    """2-methyl-1-pentene → 2-methylpent-1-ene 꼴로"""
    n=re.sub(r'[A-Z](?=[a-z])',lambda m:m[0].lower(),n)
    n=re.sub(rf'-?\b(\d+(?:,\d+)*)-(cyclo)?({SN})(ene|yne|adiene|atriene|adiyne)\b',lambda m:('-' if 0 else '')+(m[2] or '')+m[3]+('a' if m[4][0]=='a' else '')+'-'+m[1]+'-'+m[4].lstrip('a') if m[4][0]=='a' else (m[2] or '')+m[3]+'-'+m[1]+'-'+m[4],n)
    n=re.sub(rf'-?\b(\d+)-(cyclo)?({SN})(anol|anone|anamine)\b',lambda m:(m[2] or '')+m[3]+'an-'+m[1]+'-'+m[4][2:],n)
    n=re.sub(rf'-?\b(\d+(?:,\d+)*)-(cyclo)?({SN})(anediol|anedione)\b',lambda m:(m[2] or '')+m[3]+'ane-'+m[1]+'-'+m[4][3:],n)
    return n
MUL={'di':2,'tri':3,'tetra':4,'penta':5,'hexa':6};KN={2:'둘',3:'셋',4:'넷',5:'다섯'}
def parse(n):
    """(가지 목록[(번호들,이름)], 고리?, 줄기, 끝 글자, 끝 번호) 아니면 None"""
    m=re.match(rf'^(.*?)(cyclo)?({SN})(ane|an(?:e)?-([\d,]+)-(ol|one|amine|diol|dione)|a?-([\d,]+)-(ene|yne|diene|triene|diyne)|ene|yne|anal|anoic acid|anol|anone|anamine|anenitrile|anamide)$',n)
    if not m:return None
    pre=m[1].rstrip('-');S=[]
    if pre:
        p=re.findall(r'(?:^|-)((?:\d+,)*\d+)-(di|tri|tetra|penta|hexa)?((?:\([^)]*\))|[a-z]+(?:-[a-z]+)?|(?:sec|tert)-butyl)',pre)
        if '-'.join(f"{a}-{b}{c}" for a,b,c in p)!=pre:
            if re.fullmatch('[a-z-]+',pre) and m[2]:p=[('1','',pre)]
            else:return None
        S=[([int(x) for x in a.split(',')],c) for a,b,c in p]
    return S,bool(m[2]),m[3],re.sub(r'[\d,-]','',m[4]),(m[5] or m[7] or '')
def expl(n,back=True):
    p=parse(n)
    if not p:return None
    S,ring,st,en,lo=p;k=STM.index(st);L=[]
    L.append(f"{'cyclo' if ring else ''}{st}: 탄소 {k}개로 된 {'고리' if ring else '사슬'}예요.".replace('사슬예요','사슬이에요'))
    if lo and en!='ane':L.append({'ene':'C=C가','yne':'C≡C가','ol':'OH가','one':'C=O가','amine':'NH2가','diol':'OH가','dione':'C=O가','diene':'C=C가','triene':'C=C가','diyne':'C≡C가'}.get(re.sub('^(ane?|a)','',en) or en,'작용기가')+f" {lo.replace(',','번과 ')}번에서 시작해요." if 'ene' in en or 'yne' in en else f"{'OH' if 'ol' in en else 'NH2' if 'amine' in en else 'C=O'}는 {lo.replace(',','번과 ')}번에 있어요.")
    if S:L.append('가지: '+', '.join((f"{a[0]}번에 {b} {KN[len(a)]}" if len(set(a))==1 and len(a)>1 else f"{', '.join(map(str,a[:-1]))}{'번과 ' if len(a)==2 else ', ' if len(a)>2 else ''}{a[-1]}번에 {b}") for a,b in S)+'.')
    return L
def autowrong(n):
    p=parse(n);W=[]
    if not p:return W
    S,ring,st,en,lo=p;k=STM.index(st)
    def build(S2,st2=st,lo2=lo,al=True,nomul=False):
        T=sorted(S2,key=lambda x:x[1]) if al is True else S2
        t='-'.join(f"{','.join(map(str,sorted(a)))}-{'' if nomul or len(a)==1 else [k for k,v in MUL.items() if v==len(a)][0]}{b}" for a,b in T)
        core=re.search(rf'(cyclo)?{st}.*$',n)[0];core=core.replace(st,st2,1)
        if lo:core=core.replace(lo,lo2,1)
        return t+('' if not t else '')+core
    simple=en in('ane','ene','yne','anol','anone','anamine') or not ring
    if not ring and (S or lo):
        S2=[([k+1-x for x in a],b) for a,b in S];d_=0 if 'ene' in en or 'yne' in en else 1;lo2=','.join(map(str,sorted(k+d_-int(x) for x in lo.split(',')))) if lo else ''
        x=build(S2,lo2=lo2)
        if x!=n and '0' not in lo2.split(','):W.append((x,'번호를 반대쪽 끝에서 매겼어요. '+('작용기' if lo else '가지')+'의 번호가 더 커져요.'))
    if ring and not lo and sum(len(a) for a,_ in S)>1:
        if len(S)==2 and len(S[0][0])==len(S[1][0])==1:
            x=build([(S[1][0],S[0][1]),(S[0][0],S[1][1])]);W.append((x,'가지의 번호가 뒤바뀌었어요. 알파벳이 앞선 가지가 1번이에요.'))
        S2=[([1 if x==1 else k+2-x for x in a],b) for a,b in S]
        x=build(S2);W.append((x,'먼 길로 돌아 번호를 매겼어요. 번호가 더 작은 쪽으로 돌아야 해요.'))
    if len(S)>1 and len({b[0] for _,b in S})>1:
        x=build(sorted(S,key=lambda x:x[1])[::-1],al=False)
        if x!=n:W.append((x,'가지 이름이 알파벳 차례가 아니에요.'))
    if any(len(a)>1 for a,_ in S):W.append((build(S,nomul=True),'같은 가지가 몇 개인지(di, tri) 적지 않았어요.'))
    if k<12:W.append((build(S,st2=STM[k+1]),f"{'고리' if ring else '주사슬'}의 탄소를 하나 많게 셌어요."))
    if k>4:W.append((build(S,st2=STM[k-1]),f"{'고리' if ring else '주사슬'}의 탄소를 하나 적게 셌어요."))
    return [w for w in W if w[0]!=n]
VFN=json.JSONDecoder().raw_decode((lambda s:s[s.index('{'):])(open('/home/claude/app/vbn.js').read()))[0]
BOOK={x['n']:x for x in json.load(open('/home/claude/os/book.json'))}
OUTQ=[];ERR=[];COV=collections.defaultdict(list)
def tcv(k):
    """유형 이름 또는 '단원.개념' 또는 둘 다(ez@20.1)"""
    f,_,p=k.partition('@')
    if re.match(r'^\d+\.\d+$',f):p=f;f=None
    if f and f not in VFN:raise ValueError('유형 없음 '+f)
    t,c=map(int,p.split('.')) if p else VFN[f][2][0]
    return t,c,[f] if f else []
def stage(no,k):
    sec=(BOOK[no]['sec'] or '') if no in BOOK else ''
    return 6 if re.search('Additional|Visual|Mechanism|General|Problems',sec) else k
def put(ref,t,c,v,q):
    no=re.match(r'\d+-\d+',ref)[0]
    if no not in BOOK:raise ValueError('없는 번호')
    q['id']=f"{t:02}-B{ref}";q['bk']=ref;q['c']=c;q['v']=v;q.setdefault('k','');q.setdefault('s',stage(no,4))
    for k in('ko','h'):q[k]=josa(q.get(k,''))
    if not q['h'] and q.get('m'):q['h']=josa(f"조건을 먼저 읽어요: {q['m']}")
    if not q['h'] and q['t']=='choice':q['h']='보기를 하나씩 지워 가며 남는 것을 고르세요.'
    q['e']=[josa(x) for x in q['e'] if x]
    if q['t']=='choice':
        for o in q['o']:o[1:]=[josa(x) for x in o[1:]]
    if q.get('y'):q['y']={a:josa(b) for a,b in q['y'].items()}
    if q.get('p'):q['p']=[[a,josa(b)] for a,b in q['p']]
    if q['id'] in {x['id'] for x in OUTQ}:raise ValueError('번호 겹침')
    OUTQ.append(q);COV[no].append(ref)
def skel(S):
    out=[]
    for f in S.split('.'):
        m=Chem.RWMol(M(f));Chem.Kekulize(m,clearAromaticFlags=True)
        for b in m.GetBonds():b.SetBondType(Chem.BondType.SINGLE);b.SetStereo(Chem.BondStereo.STEREONONE)
        for a in sorted([a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()!='C'],reverse=True):m.RemoveAtom(a)
        for a in m.GetAtoms():a.SetFormalCharge(0);a.SetNoImplicit(False);a.SetNumExplicitHs(0);a.SetChiralTag(Chem.ChiralType.CHI_UNSPECIFIED);a.SetNumRadicalElectrons(0)
        out+=Chem.MolToSmiles(m).split('.')
    return sorted(x for x in out if x)
SKW=[]
def shuf(ref,O):
    a=O[0];random.Random(ref).shuffle(O);return O,O.index(a)
def opts(ref,F):
    O=[]
    for i,x in enumerate(F):
        z=[y.strip() for y in x.split(';;' if ';;' in x else ';')]
        T=z[0].lstrip('*');s=T.startswith('§')
        if s:T='§'+kek(T[1:])
        if i==0:O.append([T,z[1] if len(z)>1 and z[1] else T,''])
        elif len(z)==2:O.append([T,T,z[1]])
        elif len(z)==3:O.append([T,z[1] or T,z[2]])
        else:raise ValueError('보기 꼴 '+x)
        if i and not O[-1][2]:raise ValueError('까닭 없음 '+x)
    if len(O)!=4:raise ValueError(f'보기 {len(O)}개')
    ks=['§'+can(o[0][1:]) if o[0][0]=='§' else o[0].lower() for o in O]
    if len(set(ks))<4:raise ValueError('같은 보기')
    return shuf(ref,O)
RN={}
for m_ in(r1,r2,r3,r4):
    for k,v in vars(m_).items():pass
class Cap:pass
def line(L):
    F=[x.strip() for x in L.split(' | ')];ref,kind,*r=F[0].split(None,2);r=r[0] if r else '';ex={}
    if not re.match(r'^\d+-\d+[a-z]*\d*$',ref):raise ValueError('번호 꼴')
    while len(F)>1 and re.match(r'^(m|rx|s|m2|sp|x|U|os)=',F[-1]):k,_,v=F.pop().partition('=');ex[k]=v
    q={}
    if 'm' in ex:q['m']=ex['m'] if '~' in ex['m'] else kek(ex['m']) if kind!='T' else ex['m']
    if 'm2' in ex:q['m2']=[kek(x) for x in ex['m2'].split('>>')]
    if 'rx' in ex:
        z=[y.strip() for y in ex['rx'].split('>>')];q['rx']=[(kek(y) if y!='?' and i%2==0 else y) for i,y in enumerate(z)]
    if 's' in ex:q['s']=int(ex['s'])
    if 'U' in ex:q['U']=int(ex['U'])
    if kind=='=':COV[re.match(r'\d+-\d+',ref)[0]].append('='+r);return
    if kind in 'DN' or kind=='P':
        n=mod(F[1]);ops([n]);S=OP[n]
        if not S:raise ValueError('이름 못읽음 '+n)
        t,c,v=tcv(r)
        if kind=='D':
            p=parse(n);e=expl(n) or [x for x in F[2].split(' / ')];g=kek(S)
            st_='' 
            if p and STM.index(p[2])>=6 and p[0]:
                k=STM.index(p[2]);st_=('C1'+'C'*(k-1)+'1') if p[1] else 'C'*k
            W=[]
            for w,why in autowrong(n):
                if '알파벳' in why or 'di,' in why:continue
                ops([w]);x=OP[w]
                if x and can(x)!=can(S):W.append([kek(x),why.replace('셌어요','그렸어요')])
            q.update(t='draw',q=f'Draw the structure of {n}.',ko=f'{ul(n)} 그려 보세요.',x='',f=kek(st_) if st_ else '',g=g,p=W[:3],h='이름의 끝부분에서 주사슬이나 고리의 탄소 수를 먼저 읽으세요.' if p else F[3] if len(F)>3 else '이름을 끝에서부터 읽으세요.',e=e)
            if '@' in S or '/' in S:raise ValueError('입체 이름은 P로 '+n)
        elif kind=='N':
            m=q.get('m') or kek(S)
            if can(m)!=can(S):raise ValueError(f'이름과 그림이 다름 {can(S)}')
            W=[[y.strip() for y in x.split(';',1)] for x in F[2:] if ';' in x];e=next((x.split(' / ') for x in F[2:] if ';' not in x),None) or expl(n)
            for w in autowrong(n):
                if len(W)>=3:break
                if w[0] not in[x[0] for x in W]:W.append(list(w))
            if not e:raise ValueError('풀이 없음 '+n)
            O,a=opts(ref,[n]+[f'{x};{y}' for x,y in W[:3]]);q.update(t='choice',q='What is the IUPAC name of this compound?',ko='이 화합물의 IUPAC 이름은 무엇일까요?',o=O,a=a,h='주사슬이나 고리의 탄소부터 세고 번호를 매기세요.',e=e+([f'그래서 {n}이에요.'] if parse(n) else []),m=m)
        else:
            W=[];e=None
            for x in F[2:]:
                if x[0]=='§':W.append(x)
                elif x[0]=='=':
                    w,why=[y.strip() for y in x[1:].split(';',1)];ops([mod(w)])
                    if not OP[mod(w)]:raise ValueError('함정 이름 '+w)
                    W.append(f'§{OP[mod(w)]};{why}')
                else:e=x.split(' / ')
            e=e or expl(n)
            O,a=opts(ref,['§'+S]+W);q.update(t='choice',q=f'Which structure is {n}?',ko=f'{n}의 구조는 어느 것일까요?',o=O,a=a,h='이름의 끝부분부터 읽고, 번호대로 가지를 달아 보세요.',e=e)
        put(ref,t,c,v,q);return
    if kind=='R':
        fam,S=r.split('@')[0],F[1];f=vlib.FAM[fam];C=can(S);z=[x for x in f.L if x.get('rx') and '?' not in x['rx'] and x['rx'][0] and can(x['rx'][0])==C or x['t']=='draw' and can(x['f'])==C]
        d=next((x for x in z if x['t']=='draw'),None) or next(iter(z),None)
        if not d:
            d=make(fam,S)
        d=json.loads(json.dumps(d));d.pop('fam',None);d['k']='';d.pop('s',None);d.update({k:v for k,v in q.items() if k=='s'})
        t,c,v=tcv(r);v=[fam]
        if d['t']=='draw':d['q']=f"Draw the major organic product.";
        put(ref,t,c,v,d)
        if len(F)>2 and can(F[2])!=can(d['g'] if d['t']=='draw' else d['o'][d['a']][0][1:]):raise ValueError('생성물이 다름 '+str(d.get('g') or d['o'][d['a']][0]))
        return
    if kind in AUTO:
        t,c,v=tcv(r or AUTO[kind][1]);q.update(AUTO[kind][0](ref,F));put(ref,t,c,v,q);return
    t,c,v=tcv(r)
    if kind in('X','Xc'):
        z=[y.strip() for y in F[1].split('>>')];e=F[2].split(' / ');W=F[3:]
        if len(z)!=3:raise ValueError('반응 꼴')
        h=next((x[2:] for x in W if x.startswith('h:')),'없어지는 결합과 새로 생기는 결합을 찾으세요.');qq=next((x[2:] for x in W if x.startswith('q:')),None);W=[x for x in W if x[:2] not in('h:','q:')]
        a_,b_=skel(z[0]),skel(z[2])
        if a_!=b_:SKW.append((ref,z,a_,b_))
        big=M(z[2]).GetNumAtoms()>15 or '@' in z[2] or '/' in z[2]
        if kind=='Xc' or big:
            O,a=opts(ref,['§'+z[2]]+[w if w[0]=='§' else '§'+w for w in W]);q.update(t='choice',q='What is the major organic product?',ko='주생성물은 무엇일까요?',o=O,a=a,h=h,e=e,rx=[kek(z[0]),z[1]])
        else:
            P=[]
            for w in W:
                x,why=w.split(';',1);P.append([kek(x.strip().lstrip('§')),why.strip()])
                if can(P[-1][0])==can(z[2]):raise ValueError('함정=답')
            q.update(t='draw',q='Draw the major organic product.',ko='주생성물을 그려 보세요.',x=z[1],f=kek(z[0]),g=kek(z[2]),p=P,h=h,e=e)
        if qq:q['q'],q['ko']=[y.strip() for y in qq.split('::')]
        put(ref,t,c,v,q);return
    if kind=='G':  # 그리기: 물음 | 우리말 | 답 | 도움 | 풀이 | 함정…
        P=[]
        for w in F[6:]:
            x,why=w.split(';',1);P.append([kek(x.strip().lstrip('§')),why.strip()])
        g,_,f=F[3].partition('<<');g,*al=[x.strip() for x in g.split('||')];q.update({'al':[kek(x) for x in al]} if al else {});q.update(t='draw',q=F[1],ko=F[2],x='',f=kek(f.strip()) if f.strip() else '',g=kek(g.strip()),p=P,h=F[4],e=F[5].split(' / '))
        if '@' in g or '/' in g or '\\' in g:raise ValueError('그리기에 입체')
        put(ref,t,c,v,q);return
    if kind=='C':
        O,a=opts(ref,F[3:7]);q.update(t='choice',q=F[1],ko=F[2],o=O,a=a,h=F[7],e=F[8].split(' / '));put(ref,t,c,v,q);return
    if kind=='#':
        m=re.match(r'^([−+-]?[\d.]+)\s*(?:±([\d.]+))?\s*(.*)$',F[3]);a=float(m[1].replace('−','-'));a=int(a) if a==int(a) else a
        q.update(t='number',q=F[1],ko=F[2],a=a,u=m[3] or '',h=F[4],e=F[5].split(' / '))
        if m[2]:q['l']=float(m[2])
        put(ref,t,c,v,q);return
    if kind=='T':  # 물음|우리말|지도 붙은 SMILES|any/all|기본 까닭|도움|풀이
        s=F[3];at=re.findall(r'\[[^\]]+\]|Br|Cl|[BCNOFPSIcnos]',s);w=[i for i,x in enumerate(at) if re.search(r':\d+\]',x)]
        m=re.sub(r'\[([A-Z][a-z]?)(?:H\d?)?:\d+\]',r'\1',s);m=re.sub(r':\d+\]',']',m);M(m)
        assert w,'누를 원자 없음';q.update(t='tap',q=F[1],ko=F[2],m=m,w=w,n=F[4],y={'*':F[5]},h=F[6],e=F[7].split(' / '));put(ref,t,c,v,q);return
    if kind=='K':
        o=[x.strip() for x in F[3].split('>>')];o=['§'+kek(x[1:]) if x[0]=='§' else x for x in o]
        q.update(t='rank',q=F[1],ko=F[2],o=o,hl=[x.strip() for x in F[4].split(',')],h=F[5],e=F[6].split(' / '));put(ref,t,c,v,q);return
    if kind=='Q':  # 전하 적기: 물음|우리말|SMILES|도움|풀이
        s=F[3];mm=M(s);w={str(a.GetIdx()):a.GetFormalCharge() for a in mm.GetAtoms() if a.GetFormalCharge()}
        q.update(t='charge',q=F[1],ko=F[2],m=s,w=w,h=F[4],e=F[5].split(' / '),N=mm.GetNumAtoms());put(ref,t,c,v,q);return
    if kind=='O':  # 시약 차례: 출발>>목표|시약1 ;; 시약2|남는 시약 ;; |도움|풀이
        a,b=[kek(x.strip()) for x in F[1].split('>>')];q.update(t='order',q='Put the reagents in the right order to carry out this synthesis.',ko='이 합성을 하려면 시약을 어떤 순서로 써야 할까요?',f=a,g=b,w=[x.strip() for x in F[2].split(';;')],x=[x.strip() for x in F[3].split(';;')],h=F[4],e=F[5].split(' / '))
        if 'os' in ex:
            q['al']=[[y.strip() for y in x.split(';;')] for x in ex['os'].split('||')]
            assert all(sorted(x)==sorted(q['w']) and x!=q['w'] for x in q['al'])
        put(ref,t,c,v,q);return
    raise ValueError('모르는 종류 '+kind)
# 유형에 새 출발 물질을 넣어 만들기: 유형을 만든 인수를 다시 씀
def fstr(C,H,R):return ''.join(f'{e}{n if n>1 else ""}' for e,n in [('C',C),('H',H)]+R if n)
def a_form(ref,F):
    S,n=F[1],F[2];m=M(S);c=collections.Counter(a.GetSymbol() for a in m.GetAtoms());C=c.pop('C');H=sum(a.GetTotalNumHs() for a in m.GetAtoms());R=sorted(c.items());f=form(S)
    assert sorted(re.findall(r'[A-Z][a-z]?\d*',fstr(C,H,R)))==sorted(re.findall(r'[A-Z][a-z]?\d*',f)),(fstr(C,H,R),f)
    K=collections.Counter(a.GetTotalNumHs() for a in m.GetAtoms() if a.GetSymbol()=='C');het=[a.GetTotalNumHs() for a in m.GetAtoms() if a.GetSymbol()!='C' and a.GetTotalNumHs()]
    w=[(C,H+2,'수소를 2개 많게 셌어요. 이중결합이나 고리가 있으면 수소가 줄어요.'),(C,H-2,'수소를 2개 적게 셌어요. CH2와 CH3를 다시 세어 보세요.'),(C-1,H-2,'탄소를 하나 빠뜨렸어요. 꼭짓점과 끝이 모두 탄소예요.')]
    O,a=opts(ref,[f]+[f'{fstr(x,y,R)};{z}' for x,y,z in w])
    e=[f'꼭짓점과 끝을 세면 탄소가 {C}개예요.','탄소에 붙은 H는 '+' + '.join(f'{k} × {K[k]}' for k in sorted(K,reverse=True) if k)+f' = {sum(k*v for k,v in K.items())}개예요.',(f'O나 N에 붙은 H {sum(het)}개를 더하면 ' if het else '')+f'분자식은 {f}이에요.']
    return dict(t='choice',q=f'What is the molecular formula of {n}?',ko=f'{n}의 분자식은 무엇일까요?',o=O,a=a,h='탄소마다 손이 4개가 되도록 숨은 수소를 채우세요.',e=e,m=kek(S))
HY={Chem.HybridizationType.SP:'sp',Chem.HybridizationType.SP2:'sp2',Chem.HybridizationType.SP3:'sp3'}
def a_hyb(ref,F):
    S,n,w=F[1:4];m=M(S);k=collections.Counter(HY[a.GetHybridization()] for a in m.GetAtoms() if a.GetSymbol()=='C');v=k[w];assert v
    ww={'sp':'삼중결합이 있거나 이중결합이 둘인','sp2':'이중결합이 하나 있는','sp3':'단일결합만 있는'}[w]
    return dict(t='number',q=f'How many {w}-hybridized carbon atoms are in {n}?',ko=f'{n}에는 {w} 탄소가 몇 개 있을까요?',a=v,u='개',l=0,h=f'{ww} 탄소를 세세요.',e=[f'{ww} 탄소가 {w}예요.'+(' benzene 고리의 탄소도 모두 sp2예요.' if w=='sp2' and any(a.GetIsAromatic() for a in m.GetAtoms()) else ''),'탄소 '+str(sum(k.values()))+'개는 '+', '.join(f'{x} {k[x]}개' for x in('sp3','sp2','sp') if k[x])+'예요.'],m=kek(S))
def a_lone(ref,F):
    S,n=F[1],F[2];m=M(S);Chem.Kekulize(m,clearAromaticFlags=True);val={'O':6,'N':5,'S':6,'F':7,'Cl':7,'Br':7,'I':7,'P':5};L=collections.Counter()
    for a in m.GetAtoms():
        y=a.GetSymbol();b=int(sum(z.GetBondTypeAsDouble() for z in a.GetBonds()))+a.GetTotalNumHs()
        if y in val:L[y]+=(val[y]-a.GetFormalCharge()-b)//2
        elif y=='C' and a.GetFormalCharge()==-1:L[y]+=1
    v=sum(L.values())
    return dict(t='number',q=f'How many lone pairs of electrons are in {n}?',ko=f'{n}에는 비공유 전자쌍이 모두 몇 쌍 있을까요?',a=v,u='쌍',l=0,h='중성이면 O와 S는 2쌍, N은 1쌍, halogen은 3쌍이에요.',e=['C와 H에는 비공유 전자쌍이 없어요.' if 'C' not in L else 'C⁻에는 비공유 전자쌍이 1쌍 있어요.','원자마다 모으면 '+', '.join(f'{x} {L[x]}쌍' for x in L if L[x])+(f', 모두 {v}쌍이에요.' if len(L)>1 else '이에요.')],m=kek(S))
def a_ihd(ref,F):
    f=F[1];D_={k:int(x or 1) for k,x in re.findall(r'(Cl|Br|[CHNOFIS])(\d*)',f)};X=sum(D_.get(z,0) for z in('F','Cl','Br','I'));mx=2*D_['C']+2+D_.get('N',0)-X;v=(mx-D_['H'])/2;assert v==int(v);v=int(v)
    return dict(t='number',q=f'What is the degree of unsaturation of {f}?',ko=f'{f}의 불포화도는 얼마일까요?',a=v,u='',l=0,h='수소가 가장 많을 때와 견주세요. N은 H를 하나 더하고, halogen은 H 하나로 세고, O는 세지 않아요.',e=[f'탄소가 {D_["C"]}개일 때 수소는 많아야 {mx}개예요'+(f'(N {D_["N"]}개를 더한 수).' if 'N' in D_ else '(halogen을 뺀 수).' if X else '.'),f'({mx} − {D_["H"]}) ÷ 2 = {v}이에요.','고리 하나나 π 결합 하나가 1이에요.'])
def a_ctr(ref,F):
    S,n=F[1],F[2];m=M(S);c=Chem.FindMolChiralCenters(m,includeUnassigned=True,useLegacyImplementation=False);v=len(c)
    return dict(t='number',q=f'How many chirality centers are in {n}?',ko=f'{n}에는 chiral center가 몇 개 있을까요?',a=v,u='개',l=0,h='서로 다른 네 가지가 달린 sp3 탄소를 찾으세요.',e=['이중결합 탄소와 CH2, CH3는 아니에요.',f'남은 탄소 가운데 네 가지가 모두 다른 것은 {v}개예요.' if v else '네 가지가 모두 다른 탄소가 없어요.']+([F[3]] if len(F)>3 else []),m=kek(S))
AUTO={'F':(a_form,'form'),'Y':(a_hyb,'hyb'),'L':(a_lone,'lone'),'I':(a_ihd,'ihd'),'M':(a_ctr,'center')}
def _deg(m,a):return sum(n.GetSymbol()=='C' for n in a.GetNeighbors())
_DN={1:('primary','1차'),2:('secondary','2차'),3:('tertiary','3차'),4:('quaternary','4차')}
def a_vdeg(ref,F):
    S,n,d=F[1],F[2],int(F[3]);m=M(S);w=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='C' and _deg(m,a)==d];assert w
    y={str(a.GetIdx()):f'다른 탄소 {_deg(m,a)}개와 붙어 있어 {_DN[_deg(m,a)][1]}예요.' for a in m.GetAtoms() if a.GetIdx() not in w and a.GetSymbol()=='C' and _deg(m,a)};y['*']='탄소가 아니에요.'
    k=collections.Counter(_deg(m,a) for a in m.GetAtoms() if a.GetSymbol()=='C')
    return dict(t='tap',q=f'Tap every {_DN[d][0]} carbon in {n}.',ko=f'{n}에서 {_DN[d][1]} 탄소를 모두 누르세요.',m=S,w=w,n='all',y=y,h='탄소마다 붙어 있는 다른 탄소의 수를 세세요.',e=[f'{_DN[d][1]} 탄소는 다른 탄소 {d}개와 붙은 탄소예요.','이 분자에는 '+', '.join(f'{_DN[x][1]} {k[x]}개' for x in sorted(k) if x)+'가 있어요.'])
def a_hdeg(ref,F):
    S,n,d=F[1],F[2],int(F[3]);m=M(S);L=[a.GetTotalNumHs() for a in m.GetAtoms() if a.GetSymbol()=='C' and _deg(m,a)==d];v=sum(L)
    return dict(t='number',q=f'How many {_DN[d][0]} hydrogens are in {n}?',ko=f'{n}에는 {_DN[d][1]} 수소가 몇 개 있을까요?',a=v,u='개',l=0,h=f'{_DN[d][1]} 수소는 {_DN[d][1]} 탄소에 붙은 수소예요.',e=[f'{_DN[d][1]} 탄소는 {len(L)}개예요.',f'그 탄소에 붙은 수소는 {" + ".join(map(str,L))} = {v}개예요.' if len(L)>1 else f'그 탄소에 수소가 {v}개 붙어 있어요.'],m=kek(S))
AUTO.update({'V':(a_vdeg,'degree'),'B':(a_hdeg,'degree')})
def a_rsl(ref,F):
    S,n,ex=F[1],F[2],F[3];m=M(S);mp={a.GetIdx():a.GetAtomMapNum() for a in m.GetAtoms() if a.GetAtomMapNum()}
    for a in m.GetAtoms():a.SetAtomMapNum(0)
    s0=Chem.MolToSmiles(m);od=list(m.GetPropsAsDict(True,True)['_smilesAtomOutputOrder']);z=M(s0)
    from rdkit.Chem import rdCIPLabeler;rdCIPLabeler.AssignCIPLabels(z);L={od[a.GetIdx()]:a.GetProp('_CIPCode') for a in z.GetAtoms() if a.HasProp('_CIPCode')}
    P=sorted((v,L[k]) for k,v in mp.items()) if mp else [(1,x) for x in L.values()];one=len(P)==1
    lab=lambda P:P[0][1] if one else '('+','.join(f'{a}{b}' for a,b in P)+')'
    got=lab(P)
    if got!=ex:raise ValueError(f'R/S 다름 {got}')
    fl={'R':'S','S':'R'}
    if one:O=[[got,got,''],[fl[got],fl[got],'돌아가는 방향이 반대예요. 4순위가 앞을 보면 뒤집어 읽어야 해요.'],
        ['achiral','achiral','네 자리가 모두 다른 탄소가 있으니 입체중심이 있어요.'],
        ['racemic (R and S)','racemic (R and S)','그림이 한 쪽 거울상만 나타내요. 섞인 것이 아니에요.']]
    else:
        W=[lab([(a,fl[b]) for a,b in P])]+[lab([(a,fl[b] if i==j else b) for i,(a,b) in enumerate(P)]) for j in range(len(P))];O=[[got,got,'']]+[[w,w,'모든 중심이 뒤집혔어요. 거울상이에요.' if i==0 else f'{P[i-1][0]}번 탄소를 다시 읽어 보세요.'] for i,w in enumerate(W[:3])]
    O,a=shuf(ref,O)
    return dict(t='choice',q=f'What is the configuration of {n}?' if one else f'What are the configurations of the marked carbons in {n}?'.replace('marked carbons','chirality centers'),ko=f'{n}의 중심은 R일까요, S일까요?' if one else f'{n}의 각 중심은 R일까요, S일까요?',o=O,a=a,h='H가 뒤(점선)에 있으면 보이는 대로, 앞(쐐기)에 있으면 반대로 읽어요.',e=F[4].split(' / '),m=kek(s0))
AUTO.update({'W':(a_rsl,'rs')})
def a_ez(ref,F):
    S,n,ex=F[1],F[2],F[3];m=M(S);from rdkit.Chem import rdCIPLabeler;rdCIPLabeler.AssignCIPLabels(m)
    L=[b.GetProp('_CIPCode') for b in m.GetBonds() if b.HasProp('_CIPCode')]
    if L!=[ex]:raise ValueError(f'E/Z 다름 {L}')
    O=[[ex,ex,''],['E' if ex=='Z' else 'Z']*2+['높은 순위 둘이 '+('같은' if ex=='E' else '반대')+' 쪽에 있을 때예요.'],
        ['neither','neither','한쪽 탄소에 같은 기가 둘 붙어야 E/Z를 못 붙여요. 여기는 넷이 다 달라요.'],
        ['both E and Z','both E and Z','이중결합 하나는 E나 Z 가운데 하나예요. 섞여 있을 수 없어요.']];O,a=shuf(ref,O)
    return dict(t='choice',q=f'Is the double bond in {n} E or Z?',ko=f'{n}의 이중결합은 E일까요, Z일까요?',o=O,a=a,h='탄소마다 순위가 높은 쪽에 동그라미를 치세요.',e=F[4].split(' / ')+[f"높은 순위 둘이 {'반대' if ex=='E' else '같은'} 쪽이라 {ex}예요."],m=S)
AUTO.update({'Z':(a_ez,'ez')})
def _cls(S,h):
    m=M(S);rk=list(Chem.CanonicalRankAtoms(m,breakTies=False,includeChirality=True));return len({rk[a.GetIdx()] for a in m.GetAtoms() if (a.GetTotalNumHs()>0 if h else a.GetSymbol()=='C')})
def a_hn(ref,F):
    S,n=F[1],F[2];v=int(F[3]) if len(F)>3 and F[3].strip() else _cls(S,1);x=F[4].split(' / ') if len(F)>4 else []
    return dict(t='number',q=f'How many signals does the ¹H NMR spectrum of {n} show?',ko=f'{n}의 ¹H NMR에는 신호가 몇 개 있을까요?',a=v,u='개',l=0,h='서로 바꿔도 분자가 똑같은 H끼리는 한 신호예요.',e=(x or ['대칭으로 겹치는 H를 하나로 묶어요.'])+[f'서로 다른 H가 {v}종류라 신호가 {v}개예요.'],m=kek(S))
def a_cn(ref,F):
    S,n=F[1],F[2];v=int(F[3]) if len(F)>3 and F[3].strip() else _cls(S,0);x=F[4].split(' / ') if len(F)>4 else [];N=nC(S)
    return dict(t='number',q=f'How many signals does the ¹³C NMR spectrum of {n} show?',ko=f'{n}의 ¹³C NMR에는 신호가 몇 개 있을까요?',a=v,u='개',l=0,h='대칭으로 겹치는 탄소는 한 신호예요.',e=(x or ([f'탄소 {N}개 가운데 서로 겹치는 것을 하나로 묶어요.'] if v<N else [f'탄소 {N}개의 처지가 모두 달라요.']))+[f'서로 다른 탄소가 {v}종류예요.'],m=kek(S))
AUTO.update({'Hn':(a_hn,'nmrn'),'Cn':(a_cn,'nmrn@35.3')})
def make(fam,S):
    A=ARGS[fam];a=list(A[0]);k=dict(A[1]);tmp=vlib.FAM.pop(fam);ex=vlib.EX.pop(fam,None);a[5]=[S]
    try:r1.Rn(*a,**k);L=vlib.FAM[fam].L
    finally:
        vlib.FAM[fam]=tmp
        if ex:vlib.EX[fam]=ex
    d=next((x for x in L if x['t']=='draw'),None) or next((x for x in L if x.get('rx') and x['rx'][-1]!='?' and len(x['rx'])==2),None)
    if not d:raise ValueError('유형이 못 만듦')
    return d
ARGS=r1.RNA
