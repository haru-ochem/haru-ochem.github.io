# 문제와 변형 유형 짝 바로잡기 2차: 시약과 글의 닮음으로 어긋난 것을 추려 눈으로 정함. "유형+유형: 문제들"
import json,re,sys
M='''
lone: 01-13 P05-06 P05-22 07-54 07-56
config: 01-57 01-58 01-97 05-25
lone+config: 22-51
sigpi+piface: 04-76 P05-33 04-87
conjd+chx: 
piface: 05-13
cistr: P05-09
isocnt+isorel: P05-32 19-107
fcwhich+fc: 06-68
hyb+reso: 07-58 07-99 40-14
hyb+lone: 07-55
drug+fg: 08-55
fg: 10-109 41-11 41-13 
conj+acideq: 09-16 09-T005
conj+hyb: 09-41
ph: 09-50 09-60 P42-01
base+conj: P09-02
ihd: P09-16
acideq+prep: 
fg+drug: P09-34
nameback: 10-48 10-T008 31-T025 33-T007 33-T008 38-T014 38-T015 46-T019
chair: 11-83 P12-05 P12-19 18-24 18-25 30-73 P20-19 P30-07
confE: 12-90 P12-21
newm: P12-01 P12-12
name: P12-15
rtype: 13-04
nuel+lewis: 13-28
ediag: 13-89 13-90 14-12 17-32
inv+sn2s: 14-10
order14+sn2cn: 14-11 14-41 14-31 14-T013 14-T016 27-54
order14: P16-08 14-T014 17-68
sn1: 14-79 14-80 P28-14
shift+sn1: 14-83 P28-16 14-T011 14-T012
sn2cn: 14-T002 14-T005 14-T020 P16-33 27-59 P28-37
sn2cn+nuel: 14-T019
rate+sn2cn: 14-09
sne+sn2cn: 14-84 27-34 27-49 27-92 P16-02
inv+sn2cn: 14-93 P16-10
inv+sn2s: P16-17
reso+cat: 14-94
dehyd: 15-102
e2h+antip: 15-T019
e2h: P16-09 P16-34 P28-36
e2h+sne: P16-19 30-68 14-30 15-T020
shift+hbr: 16-22 P16-38
br2: 16-51
hbrr: 16-85 16-96 23-27
cat+hbr: 16-T019
sne+rate: P16-01
alkoxy+halohy: 16-T018 22-46 30-53 P35-03
dG: 17-02 P20-03 P20-21
ediag+rate: 17-T001
meso+chair: 19-54 P20-07 P20-23
center+allene: 19-62 P20-09
ez: 20-05 20-13 20-17 20-20 20-30 20-32 20-84 20-87 20-92
alkst+cistr: 20-48
rel+ediag: P20-12
chair+ediag: P20-05
hbr: P20-35
hyd: 21-08 21-T001 21-T002 21-T003 21-T004
hyd+shift: 
hydb+center: 21-57
hydb+stcount: 21-95
hydb+hyd: 21-83
oxym+hyd+shift: 21-99
oxym+alkoxy: 21-85 21-T007
hydb: 21-86 28-T002 30-07 30-89 37-101
epox: 22-23 22-52 22-91 22-T006 31-31 31-59 30-08 30-51 P35-33 P35-39
epox+synanti: 22-26 31-70
h2: 22-80
h2+alkst: 22-73
h2+ozone: 22-T016
nabh+ozone: 
ozone: 28-04 28-13 32-T010
br2+hbr2: 23-08 23-65
carb: 23-13 23-14 23-30 23-31 23-45 23-79 23-81 23-T014 23-T015 P25-16
acetH+rxok: 23-02 23-53
hbalk: 23-78 28-80
hbrr+h2: 23-83
hbr2+acetH: 23-89
acetme: 24-22 24-92 24-T002
acetbn+h2: 24-34
lind+synanti: 24-41
hgalk+acetbn: 24-49 24-79
acetbn+carb: 24-50 24-71 24-72
lind+acetme: 24-61 24-69 24-T004
acetet+acetme: 24-77
hbalk+acetbn: 24-80
simm+lind: 24-86
hgalk: 24-98
hyb+cat: 25-02
monoc: 25-29 25-56
radbr+e2z: 25-41 25-T009
bde+cat: 25-T010
dissm: P25-15 P25-37
acetme+acetet: P25-19 24-05
oxym: P25-35 P30-38
ozone+carb: P25-36
acetet: P25-38
order14+shift: 26-06 26-13
tscl+inv: 26-11 30-84
sn2cn+tscl: 28-14
oxlev: 26-111
degree: 26-16
prep+mgx: 26-84
coup+gil: 
mgx+prep: 26-T002
sne+order14: 27-23 27-24 27-53
sn2n3: 27-06
e2h+order14: 27-55
acetet+rxok: 27-75
rxok+sne: 27-89 28-82
rxok: 28-75 P28-26
hbrr+hbr: 28-T001 28-81
hbalk+acetet+syn2: 28-T003
kmno4+ozone: 28-T004
acetbn+syn2: 28-05
hgalk+syn2: 28-09
dissm+lind: 28-11 28-91
lind+dissm: 28-12
acetet+rxok+syn2: 28-15 
radbr+nbs: 28-16
e2h+hbrr+syn2: 28-21 28-40
hbr+e2z+syn2: 28-25
e2h+hbr+syn2: 28-34 28-97
e2h+br2+syn2: 28-36
radbr+e2h+syn2: 28-42 28-98 P28-23
br2+acetH+syn2: 28-43 28-44 28-84 P28-38
lind+br2+syn2: 28-46
epox+radbr+syn2: 28-49
radbr: 28-59
lind+acetet+syn2: 28-67 28-73
hgalk+acetbn+syn2: 28-68
acetet+h2+syn2: 28-71
acetet: 28-79
sn2oh+br2+syn2: 28-83
pbr3+acetet+syn2: 28-85
hgalk+acetet+syn2: 28-88
pbr3+mgx+syn2: 28-90
halohy+radbr+syn2: 28-92
dehyd+br2+syn2: 28-93
dissm+acetet+syn2: 28-V60-C08
pbr3+inv: P28-01
prep: P28-02 39-59
coup: P28-03 P28-04 P28-07 26-94 26-95
mgx: P28-05 37-21
pbr3: P28-06 P28-35 31-26 31-60 31-71 
dissm+acetme+syn2: P28-19
lind+diol+syn2: P28-21
hbalk+pbr3+syn2: P28-24
ozone+radbr+syn2: P28-25
synanti+rel: 30-10
synanti+br2: 30-T001
inv+pbr3+azam: 30-T002
rel: 30-T004 30-T005
simm: 30-09
diol: 30-23 30-92
acetH: 30-71
socl2: 30-88 31-27 31-85
acetH+acideq: P30-03
reso: P30-02
imf: P30-04 46-05 46-06
pcc: P30-17 
ihd+h2: P30-25
socl2+pbr3: 31-100
nabh+lahe: 31-33
will+sn2oh: 31-104 31-98
grig2+esgr: 
shift+dehyd: 31-52
oxym+alkoxy: 31-49
halohy+epob: 31-65
epob: 31-90 31-96 31-T015
will: 31-T010
hbreth: 31-T012
conjd+bondlen: 32-05
nbs: 32-66 36-60
da: 32-63 32-T008 36-82
da+ez: 32-48
cat+huck: 33-T001
pol+huck: 33-33
ms: 34-03 34-21 34-62 34-72 34-88 34-95 34-98 34-T003 37-112 46-106 46-108 35-69
unk+nmrn: 34-82 34-97 34-44 34-87 35-68 35-79 35-84
ir+unk: 34-80
unk+shift1: 34-58
shift1: 34-T002
pbr3+inv: P35-01
pcc+ir: P35-02 P35-40
huck: P35-11 P35-13 P35-20
cr6: P35-19
fca0+fca1: 36-33
lewis+easp0: 36-02
dir+easm0: 36-37 36-44
dir: 36-53
third+dir: 36-57 36-66
bzox: 36-59 36-64 36-71 36-T008 36-T009 36-T010 36-T011 40-62 40-63 P42-19
clem: 36-72
clem+h2: 36-62
arsyn+bzox: 36-89 36-90 36-96 P39-13
arsyn+clem: 36-91
piface: 36-78
easm2+dir: 36-T002
order14+snar0: 36-T017
sn2oh+will: 37-87
aclah+grig2: 
esgr: 37-T018
carb+nuel: 37-81
bzname+ario: 37-100
nabh+rel: 38-23 38-60
test: 38-25 38-26 38-56 38-59 38-99
hydra: 38-35
nilah+cyan: 38-41
nabh+mgx: 38-61
cyan+coreact: 38-65
gil+meli: 38-74 38-76 38-77 38-78 38-79 38-81 38-82 38-84 38-86 38-87 38-T005
gil+nabh: 38-91
gil+wk: P39-14
gil+lda: 45-49
meli+gil: 38-T006
wk+clem: 38-V52-02
imf: 38-12
reso: 38-83
nabh+acetal: 39-96 P39-12
bv+inv: 39-77
ario+pkrank: P39-07
test+ph: 40-25 40-30 40-T006
nihyd: 40-67 40-78 42-59 42-45
nihyd+acgr: 40-65 40-66 40-80
dibal: 40-86
nigr: 40-98 40-99 40-T004
bondlen+reso: 40-24
cr6+pcc: 40-39
ir+shift1: 40-100
shift1: 40-92
esgr+grig2: 41-46 
acsoc: 41-41 P42-07 P42-34
gil+acylr: 41-58 41-T003 42-28
fis: 41-T002
clam: 41-49 41-62 41-78 41-81 41-91
acylr: 41-V60-C11 41-T006
acylr+cles: 41-40 41-99 41-86
cles: P42-05 41-61
acname: 41-T010 42-20
nabh+lahe: 42-22 42-29 P42-08 P46-34 44-80
grig2+esgr: 42-25
esgr: P42-11
ir: 42-66
unk+shift1: 42-T010
imf+acname: P42-20
hofr+clam: P42-36
acideq+malo: 43-26
lda+sn2cn: 43-61
lda: 43-67 P46-03
enol+center: 43-92 43-100
enol: 43-93
abr: 43-T005 P46-08
lda+caldol: 44-03 44-44 44-45 44-46 44-94 44-97
caldol+coreact: 44-42 44-99
ozone+ring: 44-68
aldol1+pcc: 44-84
mich: 45-55 45-50
mich+lda: 45-95
claisen: 45-T009 45-10
imf+degree: 
pkrank+base: 46-T008
snar0+base: 46-79
malo: P46-04 P46-33
ring: P46-12
robin+mich: P46-15
claisen+caldol: P46-16
gab: P46-22
enam+robin: P46-35
bv: 39-T013 39-T014 39-T015 39-T016 39-11 39-81 39-86
ozone: 22-50
coup: 26-88
'''
if __name__=='__main__':
    VF=json.load(open('/tmp/vf.json'));P={};dup=[]
    for l in M.strip().split('\n'):
        f,_,ids=l.partition(':');f=f.split('+')
        for i in ids.split():
            if i in P:dup.append(i)
            P[i]=f
    print('겹침',dup,'없는 유형',{k for f in P.values() for k in f if k not in VF})
    n=0;seen=set()
    for i in range(1,47):
        p=f'/home/claude/app/qb/{i}.js';t=open(p).read();j=t.index('=[')+1;D,e=json.JSONDecoder().raw_decode(t[j:])
        for o in D:
            if o['id'] in P:
                seen.add(o['id']);f=[k for k in P[o['id']] if min(x[0] for x in VF[k][2])<=i+1]
                if len(f)<len(P[o['id']]):print('아직 안 배운 유형',o['id'],P[o['id']],o['q'][:60])
                if f and o.get('v')!=f:o['v']=f;n+=1
        if len(sys.argv)>1:open(p,'w').write(t[:j]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j+e:])
    print('바꿈',n,'못 찾음',set(P)-seen)
    json.dump(sorted(P),open('/tmp/fixed.json','w'))
