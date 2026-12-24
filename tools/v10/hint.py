# 두루뭉술하거나 빈 힌트를 문제마다 맞는 힌트로. 답은 말하지 않음
import json,re,collections
from rdkit import Chem,RDLogger;RDLogger.DisableLog('rdApp.*')
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
def cnt(s):
    m=Chem.AddHs(Chem.MolFromSmiles(s));return collections.Counter(a.GetSymbol() for a in m.GetAtoms())
def cc(s,p):return len(Chem.MolFromSmiles(s).GetSubstructMatches(Chem.MolFromSmarts(p)))
def hint(a,b):
    A,B=cnt(a),cnt(b);d={k:B[k]-A[k] for k in set(A)|set(B) if B[k]!=A[k]};X=next((k for k in('Br','Cl','I') if k in d),None);K=lambda **q:d=={k:v for k,v in q.items()}
    if X and d=={X:-1,'H':-1}:return f'H와 {X}이 빠지고 이중결합이 생겼어요. 새 이중결합에 가지가 많은지 적은지 보세요.'
    if X and d=={X:-1,'C':1,'N':1}:return f'{X}이 있던 자리에 탄소와 질소가 하나씩 들어왔어요. 뼈대가 한 칸 길어졌어요.'
    if X and d=={X:1,'H':1}:return f'H와 {X}이 하나씩 붙었어요. {X}이 가지가 많은 탄소에 있는지 적은 탄소에 있는지 보세요.'
    if X and d=={X:2}:return f'{X}이 둘 붙었어요. 둘이 같은 쪽인지 반대쪽인지 쐐기를 보세요.'
    if X and d=={X:1,'H':-1}:return f'H 하나가 {X}으로 바뀌었어요. 그 H가 어떤 탄소에 있었는지 보세요.'
    if X and d=={X:1,'O':-1,'H':-1}:return f'OH가 {X}으로 바뀌었어요. 1차인지 2차인지, 쐐기가 뒤집혔는지 보세요.'
    if d=={'H':-2,'O':-1}:return '물이 빠지고 이중결합이 생겼어요. 탄소 뼈대가 그대로인지 보세요.'
    if d=={'H':2,'O':1}:
        return '산소와 H 둘이 늘었어요. C=O가 생겼는지 OH가 생겼는지, 산소가 어느 탄소에 있는지 보세요.' if cc(a,'C#C') else 'H와 OH가 붙었어요. OH가 붙은 탄소에 가지가 많은지, 뼈대가 바뀌었는지 보세요.'
    if d=={'O':1}:return '산소 하나만 늘고 C=C 하나가 사라졌어요. 어느 이중결합이 바뀌었는지 보세요.'
    if d=={'O':2}:return 'C=C가 끊기고 두 탄소에 C=O가 생겼어요. H가 달린 쪽이 aldehyde로 남았는지 보세요.'
    if d=={'H':-2} or d=={'H':-4}:return 'H가 줄었으니 산화예요. aldehyde에서 멈췄는지 끝까지 갔는지 보세요.'
    if 'H' in d and d['H']<0 and d.get('O',0)>0 and len(d)<=3:return 'H가 줄고 O가 늘었으니 산화예요. 어느 탄소가 어디까지 산화됐는지 보세요.'
    if d=={'H':2} or d=={'H':4}:return 'H가 늘었으니 환원이에요. 어느 결합이 바뀌었는지, 이중결합이 남았다면 cis인지 trans인지 보세요.' if cc(a,'C#C') else 'H가 늘었으니 환원이에요. 바뀐 자리와 그대로 남은 자리를 견주세요.'
    if d=={'H':2,'O':-1}:return 'C=O의 산소가 사라지고 H 둘이 들어왔어요.'
    if d.get('C',0)==0 and 'O' not in d and 'N' in d:return '질소가 들어왔어요. 질소에 가지가 몇 개 붙었는지 보세요.'
    c=d.get('C',0);t=[]
    if c>0:t.append(f'탄소가 {c}개 늘었어요. 새로 생긴 C–C 결합을 찾으세요' if c<4 else '탄소 덩어리가 새로 붙었어요. 붙은 조각이 어떤 시약에서 왔는지 보세요')
    if c<0:t.append(f'탄소가 {-c}개 줄었어요. 떨어져 나간 조각을 찾으세요')
    if not c:t.append('탄소 수는 그대로예요. 작용기가 무엇에서 무엇으로 바뀌었는지 보세요')
    return '. '.join(t)+'.'
C={'21-T008':'OCH3가 붙었어요. 붙은 탄소에 가지가 많은지, 뼈대가 그대로인지 보세요.','39-T006':'C=O의 산소가 사라지고 그 자리에 C=C가 생겼어요.','39-T008':'C=O의 산소가 사라지고 그 자리에 C=C가 생겼어요. 붙은 조각도 보세요.','39-T012':'C=O가 있던 탄소에 N이 붙고 H가 하나 늘었어요.','39-T014':'산소 하나가 C=O 바로 옆에 끼어들었어요. 어느 가지가 산소로 옮겼는지 보세요.','39-T016':'산소 하나가 C=O 바로 옆에 끼어들었어요. 어느 가지가 산소로 옮겼는지 보세요.','37-T006':'ketone만이 아니라 ester까지 alcohol이 됐어요.','42-T002':'OCH2CH3가 사라지고 aldehyde에서 멈췄어요.','42-T008':'OCH2CH3가 OH로 바뀌었어요.','42-T006':'C=O 탄소가 통째로 사라지고 NH2만 남았어요.','46-T002':'고리의 NH2가 CN으로 바뀌었어요. N을 이탈기로 바꾸는 방법을 떠올려 보세요.','24-58':'삼중결합의 어느 쪽을 잘라야 1차 halide가 나오는지 보세요.','01-57':'주기율표의 족 번호 끝자리를 보세요.','01-58':'주기율표의 족 번호 끝자리를 보세요.','01-84':'두 원자의 전기음성도를 견주세요.','06-90':'원자가 전자에서 홀전자와 결합 수를 빼세요.','07-69':'이중결합을 한 칸씩 밀며 + 자리를 따라가 보세요.','07-70':'산소의 전자쌍을 고리 안으로 밀어 넣어 보세요.','07-71':'고리의 이중결합을 CH2 쪽으로 하나씩 밀어 보세요.','07-74':'전자쌍 옆에 바로 π 결합이 있는지, 사이에 sp³ 탄소가 끼었는지 보세요.','08-31':'C=O에 OH가 바로 붙어 있어요.','08-35':'lactone은 고리 ester예요. 고리 amide의 이름도 비슷한 꼴이에요.','08-71':'두 C=O 사이에 끼어 있는 산소를 찾으세요.','08-75':'탄소 하나와만 이어진 N을 찾으세요.','09-40':'두 음이온의 전자쌍이 어떤 혼성 orbital에 있는지 보세요.','09-72':'C=O 바로 옆 탄소를 찾으세요.','P09-26':'N 바로 옆에 C=O가 있는지 보세요.','P09-28':'O의 전자쌍을 고리 안으로 밀면 두 칸마다 −가 놓여요.','P09-32':'pH 7.4보다 pKa가 낮은 산은 H를 잃고, 높은 것은 H를 지니고 있어요.','25-93':'고리에 바로 붙은 탄소를 찾으세요.','25-94':'서로 다른 네 가지가 붙은 탄소를 찾으세요.','04-78':'두 결합의 전자가 어디에 드러나 있는지 떠올려 보세요.','03-30':'다른 탄소 하나와만 이어진 탄소를 세요.','19-32':'위아래가 같은 분자라 meso가 하나 있을 수 있어요.','18-62':'접합부의 두 결합이 (e,e)일 때와 (a,a)일 때를 견주세요.','29-61':'수소결합을 두 군데에서 하는 분자가 있어요.','P35-36':'대칭면을 찾아 같은 탄소끼리 묶어 보세요.','15-27':'두 CH3가 멀리 놓이는 쪽을 찾으세요.','P20-12':'평면인 양이온의 윗면과 아랫면을 떠올려 보세요.','05-72':'π 결합이 하나 있는 탄소를 찾으세요.','05-69':'π 결합이 둘 있는 탄소를 찾으세요.','05-44':'C=C를 이루는 탄소만 세요.','P12-30':'서로 다른 네 가지가 붙은 탄소를 하나씩 확인해 보세요.','12-95':'OH, Br, CH3가 붙은 탄소를 하나씩 확인해 보세요.'}
if __name__=='__main__':
    n=0;S=[]
    for i in range(1,47):
        p=f'/home/claude/app/qb/{i}.js';t=open(p).read();j=t.index(']=')+2;D,e=json.JSONDecoder().raw_decode(t[j:])
        for o in D:
            if o['t']=='essay':continue
            h=o.get('h') or ''
            if h and not re.search('조건에 맞는 원자의 위치와 결합 상태를 다시|출발 물질과 생성물에서 달라진 곳부터',h) and o['id'] not in C:continue
            if o['id'] in C:x=C[o['id']]
            elif o.get('rx'):
                try:x=hint(o['rx'][0],o['rx'][2])
                except Exception as z:x='';print('못 만듦',o['id'],o['rx'])
            elif o.get('e') and len(o['e'])>1:x=o['e'][0]
            else:x='';print('빈 힌트',o['id'],o['t'],o['q'][:60])
            if x:o['h']=x;n+=1;S.append((o['id'],x))
        open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
    print(n)
    for s in S:print(*s)
