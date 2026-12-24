from vlib import *
V,X=loadv();F={k:V[t][k] for t in V for k in V[t]}
def sw(o,mp):
    s=json.dumps(o,ensure_ascii=False)
    for a,b in mp:s=s.replace(json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1])
    n=json.loads(s);o.clear();o.update(n)
for i in range(72,84):sw(F['synanti'][i],[('C1=CC=C(/C=C\\C2=CC=CC=C2)C=C1','C1=CC=C(/C=C/C2=CC=CC=C2)C=C1')])
for i in range(40,44):sw(F['e2h'][i],[('CCC1(OC(C)(C)C)CCCCC1','CC(C)CC(C)(C)OC(C)(C)C'),('CCC1(Br)CCCCC1','CC(C)CC(C)(C)Br'),('CCC1(O)CCCCC1','CC(C)CC(C)(C)O'),('CCC1=CCCCC1','CC(C)=CC(C)C'),('CC=C1CCCCC1','C=C(C)CC(C)C')])
o=F['e2h'][42];o['o']=[["§CC(C)CCC(C)Br"]*2+["탄소 수는 같지만 반응하면 다른 이성질체가 돼요."],["§CC(C)CC(C)(C)Br"]*2+[""],["§CCC(C)(C)Br"]*2+["탄소가 5개라 생성물의 탄소 수와 맞지 않아요."],["§CC(C)C(Br)C(C)C"]*2+["탄소 수는 같지만 반응하면 다른 이성질체가 돼요."]];o['a']=1
for i in(12,13):sw(F['ring'][i],[('CCOC(=O)CCC(C)CC(=O)OCC','CCOC(=O)CCC(C)CCC(=O)OCC'),('CC(CCC(=O)O)CC(=O)O','CC(CCC(=O)O)CCC(=O)O'),('CC1CCC(=O)C1','CC1CCC(=O)CC1'),('CCOC(=O)C1C(C)CCC1O','CCOC(=O)C1CC(C)CCC1O'),('CCOC(=O)C1C(=O)CCC1C','CCOC(=O)C1CC(C)CCC1=O'),('5각','6각'),('5개예요','6개예요')])
F['ring'][13]['a']=6
for i in range(18,22):sw(F['sne'][i],[('CCOCC(C)C','CCCCCOCC'),('CC(C)CBr','CCCCCBr'),('CC(C)CO','CCCCCO'),('C=C(C)C','C=CCCC'),('CC(C)C','CCCCC')])
sw(F['noshift'][10],[('C[CH+]CC(C)C','CC[CH+]CC')])
for k in('acideq','ario'):
    for o in F[k]:
        t=json.dumps(o,ensure_ascii=False)
        if re.search(r'(?<![\d.])38(?![\d.])',t):
            n=json.loads(re.sub(r'(?<![\d.])38(?![\d.])','36',t).replace('36이에요','36이에요').replace('36과 ','36과 '));o.clear();o.update(n)
        if k=='acideq' and o['t']=='number' and ('NH2⁻' in o['q'].split('⇌')[0] or 'NH3 + CH3⁻' in o['q']):
            d=-2 if 'NH2⁻ ⇌' in o['q'] or 'NH2⁻' in o['q'].split('⇌')[0] else 2
            old=o['a'];o['a']=round(old+d,1);f=lambda x:f'{x:g}'
            o['e']=[re.sub(r'= [\d.]+(이에요|예요)',lambda m:f"= {f(o['a'])}"+('이에요' if f(o['a'])[-1] in '136780' else '예요'),x) for x in o['e']]
def tx(k,a,b):
    n=0
    for o in F[k]:
        t=json.dumps(o,ensure_ascii=False);u=re.sub(a,b,t)
        if u!=t:o_=json.loads(u);o.clear();o.update(o_);n+=1
    return n
for k in('acideq','ario'):tx(k,r'(?<![\d.])36로','36으로')
F['jval'][3].update(q='On a 400 MHz instrument, the lines of a doublet are at 5.812 and 5.772 ppm. J in Hz?',ko='400 MHz 기계에서 이중선의 두 줄이 5.812와 5.772 ppm에 있어요. J는 몇 Hz일까요?',a=16.0,e=['J(Hz) = 두 줄의 ppm 차이 × 기계의 MHz예요.','0.040 × 400 = 16 Hz예요.'])
F['jval'][5].update(a=6.9,e=['J(Hz) = 두 줄의 ppm 차이 × 기계의 MHz예요.','0.023 × 300 = 6.9 Hz예요.'])
F['acidH'][12].update(m='CC(=O)OCCO',w=[6])
F['bondlen'][13].update(o=[['C–F','C–F',''],['C–Cl','C–Cl','CH3Cl의 C–Cl은 350 kJ/mol이에요.']],a=0,e=['C–F 460 kJ/mol, C–Cl 350 kJ/mol이에요.','F가 작아서 C에 가까이 붙어요. 짧은 결합이 더 세요.'])
tx('fcwhich','a carbocation ion','a carbocation')
tx('config',r'does an? (\w+) atom have',r'does an atom of \1 have')
tx('pol',r'Which atom of an? (\S+) bond',r'Which atom of the \1 bond')
tx('poly1','repeat units of mass 62\\.','repeat units of mass 62.5.');tx('poly1','질량 62인','질량 62.5인');tx('poly1','62 × 500 = 31000','62.5 × 500 = 31250')
F['poly1'][8]['a']=31250
tx('bondlen','154 pm','153 pm')
# 생성물이 둘인 그리기: 둘 다 그리라고 물음. 똑같은 둘이면 하나만
for _k in F:
    for _o in F[_k]:
        if _o['t']=='draw' and '.' in _o['g']:
            _p=_o['g'].split('.')
            if len(set(_p))==1:_o['g']=_p[0]
            else:_o['q']='Draw both organic products.';_o['ko']='생기는 유기 생성물 두 가지를 모두 그려 보세요.'
# 물음이 조각말이던 것을 온전한 문장으로
_R=[(r'^(Strain energy of .*)\?$',r'What is the s\1?'),(r'^(Energy barrier from .*)\?$',r'What is the e\1?'),(r'^Energy difference between (.*)\? \((.*)\)$',r'What is the energy difference between \1? (\2)'),
(r'^ΔH for (.*)\? \((.*)\)$',r'What is ΔH for \1? (\2)'),(r'^ΔH of (.*)\? \((.*)\)$',r'What is ΔH of \1? (\2)'),(r'\. ΔG° at (\d+ K)\?$',r'. What is ΔG° at \1?'),
(r'^log K for: (.*)$',r'What is log K for \1?'),(r'^Interior angle of (.*)\?$',r'What is the interior angle of \1?'),(r'^Energy of (\d+ nm) light in kJ/mol\? ',r'What is the energy of \1 light in kJ/mol? '),
(r'\. Concentration in (.*)\?$',r'. What is the concentration in units of \1?'),(r'\. J in Hz\?$',r'. What is J in Hz?'),(r'\. Maximum number of lines\?$',r'. What is the maximum number of lines?'),
(r'^Can these be separated by ordinary distillation or crystallization\? (.*)$',lambda m:'Can '+m[1][0].lower()*(m[1][0].isupper() and m[1][:2] in('A ','Tw'))+m[1][1 if m[1][:2] in('A ','Tw') else 0:]+' be separated by ordinary distillation or crystallization?'),
(r'^Do these have the same boiling point\? (.*)$',lambda m:'Do '+('the members of a pair of'+m[1][9:] if m[1].startswith('A pair of') else 't'+m[1][1:] if m[1][:2]=='Tw' else m[1])+' have the same boiling point?'),
(r'^(\S+): what is the degree of unsaturation\?$',r'What is the degree of unsaturation of \1?'),(r'\b1 nonbonding electrons\b','1 nonbonding electron')]
_n=0
for _k in F:
    for _o in F[_k]:
        for _a,_b in _R:
            _q=re.sub(_a,_b,_o['q'])
            if _q!=_o['q']:
                _q=_q.replace('What is the sStrain','What is the strain').replace('What is the eEnergy','What is the energy');_o['q']=_q;_n+=1
        _m=re.match(r'^((?:보통의|둘의 끓는점).*\?) (.+)$',_o['ko'])
        if _m and _k=='sep':_o['ko']=('다음 둘을 ' if _m[1][0]=='보' else '다음 ')+_m[1]+' ('+_m[2]+')'
        if _o.get('u')=='lines':_o['u']='줄'
print('조각말',_n)
if __name__=='__main__':savev(V,X)
