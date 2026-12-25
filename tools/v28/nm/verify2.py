# 그림에 적히는 번호와 풀이 글이 맞는지
import json
from rdkit import Chem
from chk import check
D=json.load(open('nm.json'));E=[];n=0;c=0;no=[]
for k in D:
    for x in D[k]:
        if not x[4]:
            if any('번' in s for s in x[3]) and k not in('het','bi','bio'):no.append(x[1])
            continue
        o,e=check(Chem.MolFromSmiles(x[0]),{i:int(z) for i,z in enumerate(x[4].split(',')) if z},x[3]);n+=o;c+=1;E+=[(x[1],*z) for z in e]
print('번호 있는 그림',c,'맞춰 본 문장',n,'틀림',len(E),E[:20]);print('번호가 없는 그림',len(no),no[:60])
