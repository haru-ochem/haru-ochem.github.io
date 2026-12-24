# 문제와 변형 유형 짝을 손으로 바로잡음. out.py go 로 다시 만들면 이 파일도 다시 돌림
import json,re
M='''03-07 isocnt 03-35 isocnt 03-86 isocnt 03-87 isocnt 03-22 isocnt 05-04 piface 05-38 bondlen P05-05 ccount 06-27 fcwhich 07-38 fc 07-43 hyb 07-46 bondlen 08-T001 drug 08-42 fc 09-12 ario P09-04 pkrank P09-09 drug P09-17 fc P09-21 lone P09-25 fc P09-28 reso
10-74 name 10-75 name 10-82 subname 11-83 cistr 12-46 fisch 12-75 stcount 12-96 stcount P12-08 name P12-10 name P12-22 cistr P12-24 name P12-27 chair P12-29 chair 13-84 fc 14-22 order14 15-05 e2h 16-61 drug 18-09 ringst 18-59 confE 19-61 center 20-50 bondlen 20-88 ringst P20-27 chair 21-75 stcount 22-16 alkst 23-104 name 23-106 subname
26-16 name 26-102 name 26-105 degree 26-110 oxlev 29-83 ph 31-T017 pkrank 31-14 name 31-54 stcount 31-101 name 32-06 confE 33-34 bzname 34-45 unk 34-58 unk 34-78 unk 35-64 unk 35-81 unk 35-82 unk 35-87 unk P35-04 conjd P35-09 da P42-13 unk 38-02 subname 38-04 name 38-10 name 40-T005 pkrank 40-81 name 40-82 subname 40-07 subname 40-52 pkrank 41-08 name 44-01 drug 46-T008 base 46-29 base
12-86 rot 12-87 rot 12-93 rot 12-94 rot P12-31 rot 19-11 rot 19-81 rot 19-91 rot P20-18 rot P20-28 rot'''.split()
M=dict(zip(M[::2],M[1::2]));n=0;seen=set()
for i in range(1,47):
    p=f'/home/claude/app/qb/{i}.js';t=open(p).read();j=t.index('=[')+1;D,e=json.JSONDecoder().raw_decode(t[j:])
    for o in D:
        if o['id'] in M:
            k=M[o['id']];seen.add(o['id']);o['v']=[k]+[x for x in o.get('v',[]) if x!=k][:1];n+=1
    open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
print(n,'못 찾음',set(M)-seen)
