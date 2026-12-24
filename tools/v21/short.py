import sys,re
sys.path.insert(0,'/home/claude/v15')
from lib import loadq,saveq
R='''27-17|From the CH3 end|CH3가 있는 끝에서
26-29|No, R and S depend on group priorities|아니요, R과 S는 가지의 순위에 달렸어요
26-30|The atom directly attached|바로 붙은 원자
25-18|Both ends become CH2OH, so they overlap|양 끝이 CH2OH가 돼 서로 겹쳐요
25-21|Diastereomers|C2만 다른 diastereomer
26-21|Four, as two enantiomer pairs|넷, 거울상 두 쌍
26-10|The S pushes out iodide by SN2|S가 SN2로 iodide를 밀어내요
27-8|Equatorial, to avoid 1,3-diaxial strain|equatorial, 1,3-diaxial 밀침을 피하려고
27-36|All three are axial and strained|셋이 모두 axial이라 불편해요
27-18|When the two end chains differ|양 끝 사슬이 서로 다를 때
25-17|When its two halves are mirror images|양쪽 절반이 서로 거울상일 때
25-19|A molecule with two mirror-image halves|양쪽 절반이 서로 거울상인 분자
25-20|Its two halves become mirror images|양쪽 절반이 서로 거울상이 돼요
27-26|NaNH2, then the alkyl halide|NaNH2, 그다음 alkyl halide
27-2|Straight chains pack more closely|곧은 사슬이 더 촘촘히 쌓여요
28-4|Hydrogen bonds|수소결합
29-41|Oxidation of an alcohol|alcohol의 산화
31-15|Each new alkoxide opens the next ring|새로 생긴 alkoxide가 다음 고리를 열어요
31-33b|Its nitrogens open the epoxides|질소가 epoxide를 열며 사슬끼리 묶어요
30-11|The ortho carbon has no H to lose|ortho 탄소에 내놓을 H가 없어요
30-28|Diels–Alder, then its reverse|Diels–Alder 반응, 그다음 거꾸로 된 Diels–Alder 반응
27-25|A triple bond at C9|C9의 삼중결합
26-35|It would form imines with amines|주변 amine과 imine을 만들어요
25-60|A cyanohydrin|cyanohydrin, OH와 CN이 한 탄소에 있는 것
25-49a|The CHO becomes CH2OH|CHO가 CH2OH로 바뀌어 alditol이 돼요
25-51|H adds to either face of the C=O|H가 C=O의 양쪽 면에서 붙어요
25-69b|An imine-type C=N|imine 같은 C=N
25-11|Its OH and C=O form a hemiacetal|제 OH와 C=O가 hemiacetal을 만들어요
25-55|The ring opens and closes again|고리가 열렸다가 다시 닫혀요
25-25b|Only the hemiacetal can open to CHO|hemiacetal만 열려서 CHO가 될 수 있어요
25-33|To protect those OH groups|그 OH들을 가려 두려고
25-61|Both are acetals|둘 다 acetal이에요
25-49b|A diacid with COOH at both ends|양 끝이 COOH인 이산
27-19|One acid and one alcohol|긴 사슬 산 하나와 긴 사슬 alcohol 하나
26-16|Nucleophilic acyl substitution|친핵성 acyl 치환
27-37|The axial OH is more crowded|축 자리의 OH가 더 붐벼요
27-4|Glycerol and fatty acid salts|glycerol과 지방산의 나트륨 염
26-50|Its amide N has no H to give|amide의 N에 내줄 H가 없어요
26-9|An amide bond|amide 결합
29-48|A stable carboxylate leaves|안정한 carboxylate가 떠나요
31-31|It has three OH groups|OH가 셋이라 사슬이 갈라져요
31-4|Its CCl2 carbons are not stereocenters|CCl2 탄소가 입체중심이 아니에요
28-16|NH3 adds, then the base leaves|NH3가 붙은 뒤 염기가 떠나요
26-17|So that only one amide can form|amide가 한 가지만 생기게 하려고
26-24b|β-Keto acid decarboxylation|β-keto acid의 decarboxylation
26-39|Formaldehyde|formaldehyde
26-6a|The carbon that carries the N|N을 이미 달고 있는 가운데 탄소
25-65|An enediol|enediol, α H가 떨어져 생긴 enol
26-37a|NH3 with NaBH3CN|NH3와 NaBH3CN
26-43|Its N-terminal NH2 is blocked|N 끝의 NH2가 막혀 있어요
26-51|Its cation is resonance stabilized|+가 질소 셋에 퍼져 안정해요
'''
D={l.split('|')[0]:l.split('|')[1:] for l in R.strip().split('\n')}
Q=loadq();n=0;done=set()
for t in Q:
    for q in Q[t]:
        k=q.get('bk')
        if k in D and '-B' in q['id'] and q['t']=='choice':
            o=q['o'][q['a']];o[0],o[1]=D[k];n+=1;done.add(k)
            if k=='26-37a':
                for x in q['o']:print(x)
print(n,set(D)-done);saveq(Q)
