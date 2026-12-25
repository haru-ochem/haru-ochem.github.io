# 오답에만 몰린 always, never, only, cannot을 덜어 냄. 뜻이 맞아지거나 헷갈리는 것은 그대로 둠
import re
KEEP={'12-92#2','20-13#0','20-13#3','13-T001#0','13-T001#1','29-34#2','10-T002#0','10-T002#1','51-B27-18#3','15-B11-24#2'}
# 정답에 사실대로 넣는 말
OK={'09-13':('Always the side with the WEAKER acid','언제나 더 약한 산이 있는 쪽'),'13-81':('Total net charge is always conserved','전체 전하는 언제나 그대로예요'),'13-89':('Always the slowest step','언제나 가장 느린 단계'),'17-29':('Always the slowest step','언제나 가장 느린 단계'),'17-85':('The TS always lies above the products','전이상태가 언제나 생성물보다 위에 있어서'),
'17-61':('Always the species closest in energy','언제나 에너지가 가장 가까운 쪽'),'34-04':('Odd M+ always means an odd number of N atoms','M+가 홀수면 질소도 언제나 홀수 개'),'35-07':('Chemically equivalent protons never split each other','화학적으로 똑같은 H끼리는 서로 가르지 않아서'),'17-10':('Always, at any temperature','언제나, 어떤 온도에서도'),'30-06':('It is always optically inactive overall','전체로는 언제나 광학 비활성이에요'),
'43-08':('It can never lose an alpha hydrogen; it has none','떼어 낼 α 수소가 아예 없어서'),'20-64':('Small bicyclic rings can never hold a bridgehead C=C','작은 이중 고리의 다리목에는 C=C가 놓일 수 없음'),'P30-18':('The –OH proton always destroys PhMgBr first','–OH의 H⁺가 언제나 PhMgBr을 먼저 없애서')}
pl=lambda w:w.lower() in('they','these','both','we') or (w.endswith('s') and not w.endswith(('ss','us','is')))
def en(k,x,ans):
    y=x
    if k in KEEP or re.search(r'IR cannot tell|told apart|cannot be decided|purchased|cannot adopt$|^Esters with 1|^F2 and I2 cannot|nuclei cannot|E/Z never|adds only one|binds? only .* exclusively|only one flaw|^Only one flaw|bind only Li',x):return x
    y=re.sub(r'\b[Aa]lways (?=at|the|a|an|\d|zero|chemically|on|choose|call|gives?|number|protonated|enantiomers|loses?|strictly|exactly|causes?|forms?|first|both|not|an)','',y) if re.search(r'^\W*[Aa]lways|\(always',y) else y
    y=re.sub(r'\balways ','',y,flags=re.I);y=re.sub(r',? always$','',y,flags=re.I)
    def nv(m):
        s=m[1];return f"{s} {'do' if pl(s) else 'does'} not "
    y=re.sub(r'\bcan never be\b','cannot be',y);y=re.sub(r'\bcan never\b','cannot',y);y=re.sub(r'\bare never\b','are not',y);y=re.sub(r'\bis never\b','is not',y);y=re.sub(r'\bwas never\b','was not',y)
    if not re.search(r'(growth|coenzyme is) never|cofactor never',y):y=re.sub(r"\b(\w+) never (?=form|act|react|contain|split|undergo|form|have|agree)",nv,y)
    y=re.sub(r'\b(\w+)(\)?) cannot be\b',lambda m:f"{m[1]}{m[2]} {'are' if pl(m[1]) else 'is'} not",y);y=re.sub(r'\b(\w+)(\)?) cannot (?=[a-z])',lambda m:f"{m[1]}{m[2]} {'do' if pl(m[1]) else 'does'} not ",y)
    z=re.sub(r',? only(?=$|\)| \()','',y)
    if z!=y and not(set(re.findall(r'\w+',z.lower()))<=set(re.findall(r'\w+',ans.lower()))):y=z
    y=re.sub(r'\b(has|have|is|are|with|There are|There is|uses|adds|gives) only (?=\w)',lambda m:m[1]+' ',y) if re.search(r'\b(has|have|There are|There is) only',y) else y
    y=re.sub(r'\b(reacts?|works?|adds|attacks?|attacking|leaves|dissolves?|occurs?|happens?|operates|rotates|couples?|absorbs|goes|binds?) only\b',r'\1 mainly',y);y=re.sub(r'\bonly (?=(reacts?|works?|adds|attacks?|leaves|dissolves?|occurs?|happen|operates|absorbs|influences?|reduces|couples?)\b)','mainly ',y)
    y=re.sub(r'\bAbsorbs only\b','Absorbs mainly',y)
    if y==x:return x
    y=y.strip();return y[0].upper()+y[1:] if x[0].isupper() else y
J=lambda w,a,b:a if (('가'<=w[-1]<='힣' and (ord(w[-1])-44032)%28) or re.search(r'([nlmNLM]e?|[136780])\)?$',w)) else b
def ko(x0,y0,k):
    k0=k
    if re.search('always',x0,re.I) and not re.search('always',y0,re.I):k=re.sub(r'(항상|언제나|무조건|늘) (정확히 )?',lambda m:m[2] or '',k)
    if re.search(r'\bonly\b',x0,re.I) and not re.search(r'\bonly\b',y0,re.I):
        k=re.sub(r'(오직|단지|오로지) ','',k);W=k.split(' ')
        for n,w in enumerate(W):
            m=re.match(r'^(.*[^지하천])만([).,]*)$',w)
            if not m or w in('동안만',):continue
            a,t=m[1],m[2];last=n==len(W)-1
            if not re.search(r'(에서|에|으로|로|과|와|하고|에게)$',a) and not last and '가'<=W[n+1][0]<='힣':
                a+=J(a,'과','와') if W[n+1].startswith('반응해') else J(a,'을','를') if re.search(r'^(하|해|한|비교|처리|일으|맞바|재생|쳐|치|공격|흡수|붙여|환원|제거|써|쓰|사용|떼|떨|필요로|만들)',W[n+1]) else J(a,'이','가')
            W[n]=a+t
            if 'mainly' in y0:
                p=next((q+1 for q in range(n) if re.search(r'(은|는|이|가)$',W[q])),0);W.insert(p,'주로')
            break
        k=' '.join(W)
    return re.sub(r'\s+',' ',k).strip() or k0
