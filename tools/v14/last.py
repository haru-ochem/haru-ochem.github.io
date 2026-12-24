# 맨 끝에 덮어쓰는 것: 문장으로 끝나지 않은 풀이, 값이 적혀 정답이 드러나던 보기, 화면에 안 쓰는 옛 한 줄 풀이(k)
import re
def OP(o,d):
    for i,(a,b) in d.items():o['o'][i][0]=a;o['o'][i][1]=b
S={'09-17':{0:('Pure water','순수한 물'),1:('Aqueous NaOH','NaOH 수용액'),2:('Aqueous HCl','HCl 수용액'),3:('Aqueous NaHCO3','NaHCO3 수용액')},
'09-24':{0:('Cl-','Cl-'),1:('CH3COO-','CH3COO-'),2:('HO-','HO-')},
'09-47':{1:('FCH2CH2OH','FCH2CH2OH'),2:('CH3CH2OH','CH3CH2OH'),3:('F2CHCH2OH','F2CHCH2OH')},
'P09-13':{0:('Acetone','acetone'),1:('Ethene','ethene'),2:('Ethane','ethane'),3:('Propyne','propyne')},
'P09-20':{0:('PhOH','PhOH'),1:('CH3COOH','CH3COOH'),2:('CH3CH2OH','CH3CH2OH')},
'15-10':{0:('cis-2-Butene','cis-2-butene'),1:('2-Methyl-2-butene','2-methyl-2-butene'),2:('1-Butene','1-butene')},
'25-88':{0:('H–Cl','H–Cl'),1:('C–H in methane','methane의 C–H'),2:('C–C in ethane','ethane의 C–C')},
'29-33':{0:('CCl4','CCl4'),1:('CH4','CH4'),2:('CO2','CO2')},
'29-71':{0:('2-Butanone','2-butanone'),1:('Diethyl ether','diethyl ether'),3:('Butanal','butanal')},
'33-31':{0:('Pyrrole','pyrrole'),1:('Cyclopentadiene','cyclopentadiene'),2:('Thiophene','thiophene'),3:('Furan','furan')},
'43-26':{0:('NaHCO3 in water','수용액의 NaHCO3'),1:('Sodium acetate','sodium acetate'),2:('NaOEt in ethanol','ethanol의 NaOEt'),3:('Pyridine','pyridine')}}
H={'16-98':'Draw the major product of 1-butene + HCl in the presence of ROOR.'}
def last(Q):
    I={o['id']:o for t in Q for o in Q[t]};bad=[]
    for l in open('/home/claude/v14/last.txt'):
        i,k,x=l.rstrip('\n').split(' ',2);o=I.get(i)
        if not o:bad.append(i);continue
        if k=='h':o['h']=x
        elif k[0]=='e':
            n=int(k[1:]);e=o['e']
            if n<len(e):e[n]=x
            else:bad.append(l)
        elif k[0]=='w':o['o'][int(k[1:])][2]=x
    for i,d in S.items():OP(I[i],d)
    for i,q in H.items():I[i]['q']=q
    n=0
    for o in I.values():
        if o.get('e') and o.get('k'):o['k']='';n+=1
        if o['ko'].endswith(' .'):o['ko']=o['ko'][:-2]+'.'
        o['ko']=o['ko'].replace(' .','.') if o['ko'].endswith(' .') else o['ko']
    print('마지막 손질',bad,'k',n)
_l0=last
def last(Q):
    _l0(Q);n=0;L=[]
    # 번역에만 붙은 괄호 설명은 답을 알려 주므로 뺌
    for t in Q:
        for o in Q[t]:
            if o['t']!='choice':continue
            for i,x in enumerate(o['o']):
                if x[0][:1]=='§' or '(' in x[0] or '(' not in x[1]:continue
                y=re.sub(r'\s*\([^()]*[가-힣][^()]*\)','',x[1]).strip()
                if y!=x[1] and len(y)>1:L.append((o['id'],i==o['a'],x[0],x[1],y));x[1]=y;n+=1
    m=0
    for t in Q:
        for o in Q[t]:
            if re.match(r'(What|Which|How|Why|Where|When|Who) [^.?]*\.$',o['q']):o['q']=o['q'][:-1]+'?';m+=1
            for x in o.get('o') or []:
                if o['t']=='choice':x[1]=x[1].replace('268 kJ/mol','350 kJ/mol')
            if o.get('e'):o['e']=[y.replace('268 kJ/mol','350 kJ/mol') for y in o['e']]
    print('물음표',m)
    print('번역 괄호',n);open('/tmp/par.txt','w').write('\n'.join(map(str,L)))
