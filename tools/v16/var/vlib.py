# 변형 문제 만들기: 공통 도구. 모든 정답은 RDKit으로 계산하거나 적어 둔 값에서 나옴
import random,re,json,itertools,collections
from rdkit import Chem,RDLogger
from rdkit.Chem import AllChem,rdMolDescriptors as D,Descriptors
RDLogger.DisableLog('rdApp.*')
OUT=[];FAM={}
def M(s):
    m=Chem.MolFromSmiles(s)
    assert m is not None,s
    return m
def can(s,iso=True):return Chem.MolToSmiles(M(s),isomericSmiles=iso)
def kek(s):
    m=M(s);Chem.Kekulize(m,clearAromaticFlags=True);return Chem.MolToSmiles(m,kekuleSmiles=True)
def nC(s):return sum(a.GetSymbol()=='C' for a in M(s).GetAtoms())
def form(s):return D.CalcMolFormula(M(s))
def hasc(s,sm):return M(s).HasSubstructMatch(Chem.MolFromSmarts(sm))
_rx={}
def rx(sma,*s):
    r=_rx.get(sma) or _rx.setdefault(sma,AllChem.ReactionFromSmarts(sma));o=[]
    for ps in r.RunReactants(tuple(M(x) for x in s)):
        try:
            z=[]
            for p in ps:Chem.SanitizeMol(p);z.append(Chem.MolToSmiles(p))
            o.append('.'.join(sorted(z)))
        except Exception:pass
    return sorted(set(can(x) for x in o))
def rx1(sma,*s):
    r=rx(sma,*s);assert len(r)==1,(sma,s,r);return r[0]
def rxo(sma,*s):
    r=rx(sma,*s);return r[0] if r else None
# 받침에 맞는 조사
def jo(w,a,b):
    c=re.sub(r'[^가-힣A-Za-z0-9]','',w)[-1:] or 'a'
    if '가'<=c<='힣':x=(ord(c)-0xac00)%28;return w+(a if x else b)
    if w.endswith('Br'):return w+a
    if c.isdigit():return w+(a if c in '013678' and not re.search('[A-Za-z]',w) else b)
    return w+(a if re.search('(l|m|n|ng|ne|le|me)$',w.lower()) else b)
def en(w):return jo(w,'은','는')
def ii(w):return jo(w,'이','가')
def ul(w):return jo(w,'을','를')
def wa(w):return jo(w,'과','와')
def ro(w):
    c=re.sub(r'[^가-힣A-Za-z0-9]','',w)[-1:]
    if '가'<=c<='힣':x=(ord(c)-0xac00)%28;return w+('으로' if x and x!=8 else '로')
    return w+('으로' if re.search('(m|n|ng|ne|me)$',w.lower()) or c in '036' else '로')
class F:
    """유형 하나. tc=[(단원,개념),…] 단원은 1부터"""
    def __init__(s,id,ko,tc):
        assert id not in FAM,id
        s.id=id;s.ko=ko;s.tc=tc;s.L=[];FAM[id]=s;s.r=random.Random(id);s.seen=set()
    def _add(s,d,key):
        k=json.dumps(key,ensure_ascii=False)
        if k in s.seen:return
        s.seen.add(k);d['fam']=s.id;d['e']=[x for x in d['e'] if x];d['k']=' '.join(d['e']);s.L.append(d)
    def ch(s,q,ko,o,e,lv=3,h='',m=None,rxn=None,pair=None,spec=None,os=None,key=None,keep=False):
        """o의 첫 칸이 정답. 칸=(글,우리말 또는 None,까닭)"""
        O=[];ks=set()
        for x in o:
            if x is None or x[0] is None:continue
            t=x[0];c='§'+can(t[1:]) if t[0]=='§' else t
            if c in ks:continue
            ks.add(c);O.append([('§'+kek(t[1:])) if t[0]=='§' else t,(x[1] if len(x)>1 and x[1] else (('§'+kek(t[1:])) if t[0]=='§' else t)),x[2] if len(x)>2 else ''])
        O=O[:1]+O[1:4]
        if len(O)<3 and not keep:return
        O[0][2]='';a=O[0];s.r.shuffle(O)
        d=dict(s=lv,t='choice',q=q,ko=ko,o=O,a=O.index(a),h=h,e=list(e))
        if m:d['m']=kek(m) if '~' not in m else m
        if rxn:d['rx']=[kek(z) if z and z!='?' and i%2==0 else z for i,z in enumerate(rxn)]
        if pair:d['m2']=pair
        if spec:d['sp']=spec
        s._add(d,key or [q,d.get('m'),d.get('rx'),pair,spec,a[0]])
    def yn(s,*a,**k):s.ch(*a,keep=True,**k)
    def num(s,q,ko,a,u,e,lv=3,h='',m=None,tol=0,key=None):
        d=dict(s=lv,t='number',q=q,ko=ko,a=a,u=u,l=tol,h=h,e=list(e))
        if m:d['m']=kek(m)
        s._add(d,key or [q,d.get('m')])
    def tap(s,q,ko,m,w,y,e,lv=3,h='',need='any'):
        d=dict(s=lv,t='tap',q=q,ko=ko,m=m,w=list(w),n=need,y=y,h=h,e=list(e));s._add(d,[q,m])
    def rank(s,q,ko,o,hl,e,lv=4,h=''):
        d=dict(s=lv,t='rank',q=q,ko=ko,o=list(o),hl=list(hl),h=h,e=list(e));s._add(d,[q,sorted(o)])
    def draw(s,q,ko,f,g,x,p,e,lv=4,h=''):
        d=dict(s=lv,t='draw',q=q,ko=ko,x=x,f=kek(f),g=kek(g),p=[[kek(a),b] for a,b in p if a and can(a)!=can(g)],h=h,e=list(e));s._add(d,[q,d['f'],d['g'],x])
DEG=['CH3','1차','2차','3차']
def degC(m,i):return sum(n.GetSymbol()=='C' for n in m.GetAtomWithIdx(i).GetNeighbors())

_B='013678'
def josa(t):
    """숫자와 원자 기호 뒤의 조사, 이에요/예요를 읽는 소리에 맞춤"""
    if not isinstance(t,str) or not re.search('[가-힣]',t):return t
    T=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹','0123456789')
    def num(x):
        d=x[1][-1].translate(T);b=d in _B;j=x[2]
        return x[1]+{'이에요':'이에요' if b else '예요','예요':'이에요' if b else '예요','은':'은' if b else '는','는':'은' if b else '는','이':'이' if b else '가','가':'이' if b else '가','을':'을' if b else '를','를':'을' if b else '를','과':'과' if b else '와','와':'과' if b else '와','으로':'으로' if d in '036' else '로','로':'으로' if d in '036' else '로'}[j]
    t=re.sub(r'((?<![A-Za-z0-9)\]])[−+]?\d[\d.,]*|(?<=[spd])[¹²³⁴⁵⁶])(이에요|예요|은|는|이|가|을|를|과|와|으로|로)(?![가-힣])',num,t)
    def sym(x):
        b=x[1] in('N','M','L','Cl','Br');j=x[2]
        return x[1]+{'은':'은' if b else '는','는':'은' if b else '는','이':'이' if b else '가','가':'이' if b else '가','을':'을' if b else '를','를':'을' if b else '를','이에요':'이에요' if b else '예요','예요':'이에요' if b else '예요'}[j]
    t=re.sub(r'(?<![A-Za-z0-9⁻⁺])(Cl|Br|N|O|C|H|S|F|I|P|B|R)(이에요|예요|은|는|이|가|을|를)(?![가-힣])',sym,t)
    def eng(x):
        w=x[1];j=x[2]
        if re.search('(l|m|n|ne|me|le|c|p|k|ng|b|let)$',w):b=1
        elif re.search('(a|i|o|u|y|r|d|t|s|x|e)$',w):b=0
        else:return x[0]
        l=re.search('l$|le$',w)
        return w+{'은':'은는','는':'은는','이':'이가','가':'이가','을':'을를','를':'을를','과':'과와','와':'과와','이에요':('이에요','예요'),'예요':('이에요','예요'),'이라':('이라','라'),'으로':('으로','로'),'로':('으로','로')}[j][1 if (not b or (l and j in('으로','로'))) else 0]
    t=re.sub(r'([A-Za-z]*[a-z]{3})(이에요|예요|이라|은|는|이|가|을|를|과|와|으로|로)(?![가-힣])',eng,t)
    def fm_(x):
        b=x[2] in '17';j=x[3]
        return x[1]+x[2]+{'은':'은는','는':'은는','이':'이가','가':'이가','을':'을를','를':'을를','과':'과와','와':'과와','이에요':('이에요','예요'),'예요':('이에요','예요'),'으로':('으로','로'),'로':('으로','로')}[j][0 if b else 1]
    t=re.sub(r'([A-Za-z)])(\d)(이에요|예요|은|는|이|가|을|를|과|와|으로|로)(?![가-힣])',fm_,t)
    t=re.sub(r'(kJ/mol|mol)예요',r'\1이에요',t)
    return t
def polish():
    for f in FAM.values():
        for q in f.L:
            for k in('ko','h','k'):q[k]=josa(q[k])
            q['e']=[josa(x) for x in q['e']]
            for o in q.get('o') or []:
                if isinstance(o,list):o[1:]=[josa(x) for x in o[1:]]
            if q.get('y'):q['y']={a:josa(b) for a,b in q['y'].items()}
            if q.get('p'):q['p']=[[a,josa(b)] for a,b in q['p']]

PO={'rx':'CCCCCCBr CC(C)CCCBr BrCC1CCCC1 COCCCBr FC1=CC=C(CBr)C=C1 CC1=CC=C(CBr)C=C1 C=CCCBr CCCCI CC(C)CI CCCCl CCCCCBr'.split(),
'al1':'C=CCCCC C=C(C)CCC C=C(CC)CC C=C1CCCC1 CC1=CCCCCC1 C=C(C)C1=CC=CC=C1 C=CCCC(C)C CC(C)=CCC CCC1=CCCCC1 C=CCC1CCCCC1 C=CCCC1=CC=CC=C1'.split(),
'al3':'C=C(C)CCC C=C(CC)CC C=C1CCCC1 CC1=CCCCCC1 C=C(C)C1=CC=CC=C1 CC(C)=CCC CCC1=CCCCC1 CC1=CCCCC1 CCC1=CCCC1'.split(),
'als':'C1=CCCCCC1 CC=CC CCC=CCC C1=CC2=CC=CC=C2C1 C=CCC1=CC=CC=C1'.split(),
'o1':'CCCCCO CC(C)CCCO OCC1CCCC1 OCCC1=CC=CC=C1 CC1=CC=C(CO)C=C1 COCCCO ClC1=CC=C(CO)C=C1 CCCCCCO OCC1CCC1'.split(),
'o2':'CCCC(O)CC OC1CCCCCC1 CC(O)CC(C)C CC(O)C1CCCCC1 CCC(O)C1=CC=CC=C1 CCCCC(C)O OC(C1=CC=CC=C1)C1=CC=CC=C1'.split(),
'k':'CCCC(C)=O O=C1CCCCCC1 CC(=O)C1CCCCC1 CC(=O)C1=CC=C(C)C=C1 O=CC1=CC=C(Cl)C=C1 CC(C)CC=O CCCCC=O O=CC1CCCCC1 CCC(=O)C1=CC=CC=C1 CC(=O)CC1=CC=CC=C1'.split(),
'es':'CCCCC(=O)OC COC(=O)C1=CC=C(C)C=C1 CCOC(=O)C1=CC=CC=C1 CC(C)CC(=O)OC COC(=O)C1CCCC1 CCOC(=O)C(C)C COC(=O)CCC1=CC=CC=C1 CC(C)(C)C(=O)OC'.split(),
'ac':'CCCCC(=O)O CC(C)CC(=O)O O=C(O)C1CCCC1 CC(C)(C)C(=O)O O=C(O)CCC1=CC=CC=C1 O=C(O)C1=CC=C(Cl)C=C1 COC1=CC=C(C(=O)O)C=C1 CCC(C)C(=O)O'.split(),
'cl':'CC(C)CC(=O)Cl O=C(Cl)CC1=CC=CC=C1 CC(C)(C)C(=O)Cl CC1=CC=C(C(=O)Cl)C=C1 O=C(Cl)C1CCCC1 CCCCC(=O)Cl'.split(),
'cn':'CCCCC#N CC(C)CC#N CC1=CC=C(C#N)C=C1 N#CC1CCCC1 COC1=CC=C(C#N)C=C1 N#CCCC1=CC=CC=C1'.split(),
'ty':'CCCCCC#C CC(C)CCC#C C#CC1CCCC1 C#CC1=CC=C(C)C=C1 C#CCCC1=CC=CC=C1 CC(C)(C)C#C COCC#C'.split(),
'iy':'CCCC#CCC CCC#CC(C)C CC#CC1CCCCC1 CCC#CC1=CC=CC=C1 CCCCC#CC'.split(),
'ar':'CCCC1=CC=CC=C1 CC(C)C1=CC=CC=C1 CCOC1=CC=CC=C1 BrC1=CC=CC=C1 FC1=CC=CC=C1'.split(),
'arm':'CCC(=O)C1=CC=CC=C1 CCOC(=O)C1=CC=CC=C1 O=S(=O)(O)C1=CC=CC=C1 O=C(C1=CC=CC=C1)C(F)(F)F'.split(),
'tb':'CCC(C)(CC)Br CC(C)C(C)(C)Br CC1(Cl)CCCCC1 CCCC(C)(C)Br CC1(Br)CCCCCC1 CCC1(Br)CCCCC1'.split(),
'am':'CCCC(N)=O CCC(=O)N(C)C NC(=O)C1CCCCC1 CCNC(C)=O CC(C)CC(N)=O O=C1CCCN1'.split(),
'an':'CC1=CC(C)=CC(N)=C1 NC1=CC=C(Cl)C=C1 CCC1=CC=C(N)C=C1 NC1=CC=CC(Cl)=C1 NC1=CC=C(F)C=C1'.split(),
'ox':'CCCC1CO1 CC(C)C1CO1 C1OC1C1CCCCC1 CCC1(C)CO1 CCCCC1CO1'.split(),'ox3':'CCC1(CC)CO1 CC12CCCC1O2 CCCC1(C)CO1 C1CCC2(C1)CO2'.split()}
EX={}
for ids,ps in (('sn2cn sn2oh sn2n3 sn2s','rx'),('sn1','tb'),('hbr hbrr h2 br2 halohy hydb epox','al1'),('oxym','al1'),('hyd alkoxy','al3'),('diol simm epox h2','als'),('pcc cr6','o1'),('pbr3 socl2 tscl will','o1'),('pbr3 will','o2'),('ox2','o2'),('nabh cyan grig1 grig2 grig11 redam wit0 wit1 imine0 imine1 acetal wk','k'),('lahe dibal esgr sap','es'),('fis acsoc aclah','ac'),('clam cles','cl'),('nihyd nilah nigr','cn'),('hgalk hbalk hbr2 acetme acetet acetbn','ty'),('lind dissm','iy'),('easp0 easp1 easp2','ar'),('easm0 easm1','arm'),('amlah','am'),('sand0 sand1 sand2 sand3 sand4 sand5','an'),('gab cnam azam','rx'),('acgr','rx'),('epob','ox'),('epoa','ox3')):
    for i in ids.split():EX.setdefault(i,[]).extend(PO[ps])
for i in('gab','cnam','azam','acgr'):EX[i]=[x for x in EX[i] if x.endswith('Br') or 'CBr)' in x]
for i in('nabh',):EX[i]=[x for x in EX[i]]
EX['hofr']='CCCCC(N)=O CC(C)CC(N)=O NC(=O)C1CCCC1 CC1=CC=C(C(N)=O)C=C1 CC(C)(C)C(N)=O'.split()
EX['nbs']='CCCC1=CC=CC=C1 CCC1=CC=C(Cl)C=C1 CC1=CC=C(Br)C=C1 CC1=CC=C(F)C=C1 C1CCC2=CC=CC=C2C1'.split()
EX['bzox']='CCCC1=CC=CC=C1 CC1=CC=C(Cl)C=C1 CC1=CC=C(F)C=C1 CC1=CC=C(C(C)(C)C)C=C1 CCC1=CC=C([N+](=O)[O-])C=C1'.split()
EX['radbr']='CC(C)CCC CCC(C)CC CC1CCCCCC1 CC(C)CC1=CC=CC=C1'.split()[:3]
EX['dehyd']='CCCC(C)(C)O CC1(O)CCCCCC1 CCC1(O)CCCCC1 CC(C)(O)C1=CC=CC=C1'.split()
EX['e2z']=EX['e2h']='CCCC(C)(C)Br CC1(Br)CCCCCC1 CCC1(Br)CCCCC1 CC1CCCC1Br CC(C)CC(C)Br CCC1CCCCC1Br'.split()
EX['ozone']=EX['kmno4']='CCC(C)=CC C1=CCCCCC1 CCC1=CCCCC1 CC(C)=CCC CC(=CC)C1=CC=CC=C1 CCC=CCC CC1=CCCCCC1'.split()
EX['enam']='O=C1CCCCCC1 CCCC=O CC(=O)C1=CC=C(C)C=C1 CC(C)CC=O CCCC(=O)CCC O=CCC1=CC=CC=C1'.split()
EX['gil']=EX['meli']='CC1=CC(=O)CCC1 CC(=O)C=CC1=CC=CC=C1 C=CC(=O)CC CCC=CC(C)=O CC(C)C=CC(C)=O'.split()
EX['no2red']='CC1=CC=CC=C1[N+](=O)[O-] CCC1=CC=C([N+](=O)[O-])C=C1 O=[N+]([O-])C1=CC=C(F)C=C1 CC(=O)C1=CC=CC([N+](=O)[O-])=C1 O=[N+]([O-])C1=CC=C(Br)C=C1'.split()
EX['clem']='CC(=O)C1=CC=C(Cl)C=C1 CCC(=O)C1=CC=C(C)C=C1 CC(C)C(=O)C1=CC=CC=C1 O=C1CCCC2=CC=CC=C21 O=C1CCC2=CC=CC=C21'.split()
EX['coup']='CC(C)(C)C1=CC=C(Br)C=C1 CC1=CC=CC(Br)=C1 FC1=CC=C(Br)C=C1 O=CC1=CC=C(Br)C=C1 CC1=CC=C(I)C=C1 BrC1=CSC=C1'.split()
EX['mgx']='CCCCCBr BrC1CCCC1 COC1=CC=C(Br)C=C1 CC1=CC=CC(Br)=C1 CC(C)CCBr BrCC1CCCCC1'.split()
EX['deac']='CCCC1(C)OCCO1 C1CCCC2(CC1)OCCO2 CCC1OCCO1 COC(C)(C)OC COC(OC)C1CCCCC1 CC(C)CC1OCCO1'.split()
EX['abr']='CC(=O)C1=CC=C(C)C=C1 CC(=O)C1=CC=C(Cl)C=C1 O=C1CCCCCC1 CCC(=O)C1=CC=CC=C1 CCCC(=O)CCC CC(=O)C1=CC=C(OC)C=C1'.split()
EX['halof']='CC(=O)C1=CC=C(C)C=C1 CC(=O)C1=CC=C(Cl)C=C1 CC(=O)CC(C)C CC(=O)C1CCCC1 CCCCC(C)=O CC(=O)CC1=CC=CC=C1'.split()
EX['lda']='CCCC(=O)OC O=C1CCCCCC1 CCC(=O)CC COC(=O)CC1=CC=CC=C1 CCCC#N CC(C)CC(=O)OC COC(=O)C1CCCCC1 CC(=O)C(C)(C)C'.split()
EX['aldol0']=EX['aldol1']='CCCCC=O CC(C)CCC=O O=CCC1CCCCC1 CCCCCC=O O=CCCC1=CC=CC=C1 CC(C)(C)CC=O'.split()
EX['caldol']='CC(=O)C1=CC=C(C)C=C1 CC(=O)C1=CC=C(Br)C=C1 CC(=O)C1=CC=C([N+](=O)[O-])C=C1 CC(=O)C1=CC=CS1 O=C1CCCC2=CC=CC=C21 CC(=O)C1=CC=NC=C1 CC(=O)C1=CC=C(F)C=C1'.split()
EX['claisen']='CCOC(=O)CC(C)C CCOC(=O)CCC1=CC=CC=C1 CCOC(=O)CCCCC CCOC(=O)CC1CCCCC1'.split()
EX['hydra']='CCCC=O CC(C)C=O ClCC=O O=CC=O'.split()[:3]
EX['hbreth']='CCOC(C)C CCOC1=CC=C(C)C=C1 COCC(C)C COC1CCCCC1 CCCOCCC COC1=CC=C(Cl)C=C1'.split()
EX['snar0']=EX['snar1']=EX['snar2']='N#CC1=CC=C(Cl)C=C1 O=[N+]([O-])C1=CC=CC=C1F CC1=CC([N+](=O)[O-])=CC=C1F O=[N+]([O-])C1=CC=C(Cl)C(Cl)=C1'.split()[:3]
EX['fca0']=EX['fca1']=EX['fca2']='CCC1=CC=CC=C1 CC(C)C1=CC=CC=C1 BrC1=CC=CC=C1 CCOC1=CC=CC=C1 FC1=CC=CC=C1'.split()
EX['easp3']='CCC1=CC=CC=C1 CC(C)C1=CC=CC=C1 CCCC1=CC=CC=C1'.split()
# ex2: 2026-12-24에 더한 새 출발 물질(grow.py가 고르고 반응 함수로 확인함)
import os as _os,json as _json
_p=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'ex2.json')
if _os.path.exists(_p) and not _os.environ.get('NOEX2'):
    for _k,_v in _json.load(open(_p)).items():
        _h={can(x) for x in EX.get(_k,[])}
        EX.setdefault(_k,[]).extend(x for x in _v if can(x) not in _h)
