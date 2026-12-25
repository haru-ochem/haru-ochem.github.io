# 버전 38 문제은행: 앞 버전 것에서 다시 만듦. 겹친 문제 빼기, 보기 다듬기, 새 문제 더하기
import sys,re,json,random,glob,os
sys.path[:0]=['/tmp','/home/claude/v38']
import abs as AB
from rdkit import Chem
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
B='/home/claude/app_v37_backup/qb/';A='/home/claude/app/qb/'
DUP={'15-B17-32b':'15-B11-27a','15-B8-48d':'15-B17-32a','16-B7-58a':'16-B7-16d','21-B7-59c':'21-B7-16c','33-B19-30b':'33-B16-24a','46-B24-57e':'40-B24-53d','41-B21-52a':'40-B20-43a'}
new={};cnt={}
def add(u,c,s,o,tag):
    cnt[(u,tag)]=n=cnt.get((u,tag),0)+1
    new.setdefault(u,[]).append({'s':s,**o,'id':f'{u:02d}-{tag}-{n}','c':c,'v':[],'k':''})
def opts(q,L):
    r=random.Random(q);a=L.pop(0);r.shuffle(L);k=r.randrange(len(L)+1);L.insert(k,a);return L,k
for f in('q38a.txt','q38b.txt','q38c.txt'):
    for l in open('/home/claude/v38/'+f).read().strip().split('\n'):
        x=l.split('|')
        if x[3]=='#':
            u,c,s,_,q,ko,v,un,h,e=x;v=float(v);add(int(u),int(c),int(s),{'t':'number','q':q,'ko':ko,'a':int(v) if v==int(v) else v,'u':un,'h':h,'e':e.split(';')},'N38')
        else:
            u,c,s,q,ko=x[:5];O=[y.split('~') for y in x[5:9]];h,e=x[9],x[10];assert len(x)==11 and len(O[0])==2 and all(len(y)==3 for y in O[1:]),l
            L,k=opts(q,[O[0]+['']]+O[1:]);add(int(u),int(c),int(s),{'t':'choice','q':q,'ko':ko,'o':L,'a':k,'h':h,'e':e.split(';')},'N38')
for l in open('/home/claude/v38/ster.txt').read().strip().split('\n'):
    u,c,s,q,ko,g,al,lab,h,e=l.split('|');o={'t':'draw','q':q,'ko':ko,'x':'','f':'','g':g,'p':[],'h':h,'e':e.split(';')}
    if al:o['al']=[al]
    add(int(u),int(c),int(s),o,'S38')
for l in open('/home/claude/v38/spec.txt').read().strip().split('\n'):
    u,c,g,ir,H,C,D,h,e=l.split('|');sp={'f':CalcMolFormula(Chem.MolFromSmiles(g)),'h':[[float(a),int(b),k] for a,b,k in (x.split(',') for x in H.split(';'))]}
    if ir:sp['i']=ir
    sp['c']=[int(x) for x in C.split(',')];o={'sp':sp,'h':h,'e':e.split(';')}
    if D:
        L=[['§'+g,'§'+g,'']]
        for d in D.split(';'):
            for i in [m.start() for m in re.finditer('=',d)]:
                a,b=d[:i],d[i+1:]
                if re.match(r'(C=C|C=O|C≡N|OCH|CHO|CH3|N–H|ester|amide|alkene|[0-9가-힣])',b) and Chem.MolFromSmiles(a) and not b.startswith('C=C=C'):L.append(['§'+a,'§'+a,b]);break
        assert len(L)==4,(l,L);assert all(CalcMolFormula(Chem.MolFromSmiles(x[0][1:]))==sp['f'] for x in L),l;L,k=opts(g,L);o.update(t='choice',q='Which structure fits these data?',ko='이 자료에 맞는 구조는 무엇일까요?',o=L,a=k);s=4
    else:o.update(t='draw',q='Draw the structure that fits these data.',ko='이 자료에 맞는 구조를 그리세요.',x='',f='',g=g,p=[]);s=3 if int(c)==4 else 4
    add(int(u),int(c),s,o,'P38')
# 짧은 정답도 섞이도록 덧붙인 까닭을 덜어 낸 정답 (까닭은 해설에 있음)
CUT={'14-B11-7':('They slow it','느려지게 해요'),'21-33':('It is lost','사라져요'),'22-34':('It stays intact','그대로 남아요'),'22-68':('Almost nothing','거의 아무 일도 없어요'),'24-04':('Almost no acetylide forms','acetylide가 거의 생기지 않아요'),'24-83':('No; two ketones form','아니요. ketone이 둘 섞여 나와요'),'17-T005':('like the carbocation','탄소양이온을 닮아요'),'15-53':('Yes, slowly','네, 느리게나마 일어나요'),
'28-N38-4':('Route A','A 길'),'29-N38-5':('Water','물'),'33-B15-26':('Phenanthrene','phenanthrene'),'33-B16-11':('slower','더 느려요'),'39-B19-28':('Water','물'),'41-B21-6':('CH3O⁻','CH3O⁻'),'41-B26-40d':('The NH2','NH2'),'44-96':('Stays as it is','그대로 남아요'),'P35-12':('The ring N','고리의 N'),'P35-22':('CH2=CH–OH⁺•','CH2=CH–OH⁺•'),'47-B25-42a':('On the right','오른쪽'),'49-N38-4':('Lysine','lysine'),'50-N35-20':('Its CH3 carbon','CH3 탄소'),'53-N38-5':('Malonyl ACP','malonyl ACP'),'54-N35-3':('All at once','모두 한꺼번에'),'27-B11-21c':('An alkene','alkene'),
'04-82':('No, C≡C requires 180° linear geometry','아니요. 삼중결합은 180° 직선이어야 해요'),'22-T004':('mCPBA','mCPBA'),'28-T001':('Add a peroxide','과산화물을 넣기'),'32-67':('Two fused or bridged rings','두 개의 접합 또는 다리 고리'),'33-22':('3 bonding MOs','3개의 결합성 MO'),'37-43':('Three combinations','세 가지 조합'),'41-34':('Ethyl acetate','ethyl acetate'),'42-B24-65':('An amide','amide'),'44-12':('Mostly unreacted acetone','대부분 미반응 acetone')}
st={'짧게':0,'뺌':0,'오답':0,'정답':0}
if __name__=='__main__':
    for t in range(1,56):
        s=open(f'{B}{t}.js').read();i=s.index('[{');j=s.rindex('}]')+2;L=json.loads(s[i:j]);by={o['id']:o for o in L}
        for d,k in DUP.items():
            if d in by:
                st['뺌']+=1;L.remove(by[d])
                if k in by and by[d].get('bk'):by[k]['bk2']=by[d]['bk']
        for o in L:
            if o['t']!='choice' or isinstance(o['o'][0],str):continue
            if o['id'] in AB.OK:o['o'][o['a']][:2]=AB.OK[o['id']];st['정답']+=1
            for n,x in enumerate(o['o']):
                if n==o['a'] or x[0][0] in'§~':continue
                y=AB.en(f"{o['id']}#{n}",x[0],o['o'][o['a']][0])
                if y!=x[0] and y.lower() not in [z[0].lower() for z in o['o']]:x[1]=AB.ko(x[0],y,x[1]);x[0]=y;st['오답']+=1
        for o in L+new.get(t,[]):
            if o['id'] in CUT:
                a=o['o'][o['a']];e,k=CUT[o['id']];w=[x[0].lower() for i,x in enumerate(o['o']) if i!=o['a']]
                if any(x.startswith(e.lower()) for x in w):print('겹쳐서 그대로',o['id'],a[0],w);continue
                a[:2]=[e,k];st['짧게']+=1
        L+=new.get(t,[]);open(f'{A}{t}.js','w').write(s[:i]+json.dumps(L,ensure_ascii=False,separators=(',',':'))+s[j:])
    print(st,'새 문제',sum(map(len,new.values())),{k:sum(v for (u,g),v in cnt.items() if g==k) for k in('N38','S38','P38')})
