# 변형 유형마다 바탕이 된 전공책 문제(장-번호). 문제가 없으면 '§절'(그 내용을 다루는 절), 책에 없으면 ''
# 'm:'로 시작하는 조각은 문제의 분자(또는 출발 물질)의 SMILES에서 찾음
# 고른 방법: 책 문제의 글과 유형의 문제를 직접 견줌. O는 같은 유형 안에서 묻는 것이 달라 따로 고른 것 [글 조각(정규식), 문제]
M={}
def a(s):
    for x in s.split():k,v=x.split('=');M[k]=v
a('''sn2cn=11-47 sn2oh=11-4 sn2n3=24-10 sn2s=11-47 sn1=11-8 e2z=11-15 e2h=§11.7 dehyd=17-13 hbr=7-16 hbrr=6-28 hyd=7-57 oxym=8-7 hydb=8-9 alkoxy=8-31 halohy=8-5 br2=8-26
h2=8-12 epox=8-28 diol=8-14 simm=8-17 ozone=8-15 kmno4=8-15 hgalk=9-4 hbalk=9-6 lind=9-32 dissm=9-32 hbr2=9-3 acetme=9-31 acetet=9-10 acetbn=9-24 nbs=16-20 radbr=10-44
pbr3=17-46 socl2=17-46 tscl=11-72 pcc=17-15 cr6=17-15 ox2=17-15 will=18-3 epob=18-14 epoa=18-12 hbreth=18-7 grig1=17-9 grig2=17-10 grig11=19-59 mgx=10-10 coup=10-46
easp0=16-9 easm0=16-9 easp1=16-9 easm1=16-47 easp2=16-9 easm2=16-50 easp3=16-51 easm3=16-51 fca0=16-7 fca1=16-7 fca2=16-7 bzox=16-18 no2red=24-55 clem=16-21 snar0=16-16 snar1=16-16 snar2=16-16
da=14-10 d1214=14-5 nabh=17-7 lahe=21-18 dibal=21-17 esgr=21-19 acgr=20-10 nihyd=20-10 nilah=24-8 nigr=20-13 cyan=19-5 hydra=19-7 acetal=19-57 deac=19-32 imine0=19-10 imine1=19-10 enam=19-12 redam=24-12 wk=19-37 wit0=19-16 wit1=19-16
gil=19-22 meli=§19.13 fis=21-7 acsoc=21-53 aclah=21-52 clam=21-12 cles=21-9 sap=21-33 amlah=24-8 hofr=24-13 abr=22-21 halof=22-42 lda=22-16 malo=22-10 aldol0=23-1 aldol1=23-3 caldol=23-8 claisen=23-11 ring=23-51 mich=23-17
gab=24-10 cnam=24-53 azam=24-10 sand0=24-18 sand1=24-18 sand2=24-59 sand3=24-18 sand4=24-18 sand5=24-61 syn2=10-21 syn2p=10-21 arsyn=16-22 shift=7-58 noshift=7-60 inv=11-2 synanti=8-69 sne=11-20
val=1-5 hcount=1-15 ccount=1-15 form=1-29 chx=1-15 lone=1-6 config=1-23 ionic=§2.1 isorel=1-52 isocnt=3-28 ihd=7-34 sigpi=§1.8 bondlen=§1.9 cistr=7-9 hyb=1-12 fc=2-7 fcwhich=§2.3 name=3-20 nameback=3-35 namef=7-4 namer=4-1 subname=3-13 fg=3-1 drug=3-1
degree=24-26 reso=2-10 resop=2-9 acideq=2-64 conj=2-11 pkrank=2-44 ario=17-4 acidH=22-7 ph=20-5 lewis=2-17 confE=3-18 chair=4-18 ringst=§4.3 cip=5-8 rs=5-10 center=5-4 stcount=5-71 rel=5-21 meso=5-16 rot=5-6 ez=7-13 alkst=7-15
dG=6-42 bde=§6.8 ediag=6-13 rtype=6-1 nuel=6-31 arrow=6-6 rate=11-43 order14=11-41 cat=7-54 monoc=10-3 poly1=8-18 imf=2-65 pol=2-6 huck=§15.3 dir=16-46 third=16-14 nmrn=13-34 split=13-9 shift1=13-7 ir=12-7 ms=12-3 unk=13-44 light=14-15 dept=13-48
acylr=§21.2 coreact=19-6 base=24-4 enol=22-2 polyc=21-61 prep=10-38 conjd=14-52 acetH=9-56 piface=1-46 allene=7-61 newm=3-42 fisch=25-2 sep=5-20 ringdb=7-50 antip=11-19 oxlev=10-13 rxok=9-10 carb=8-17 bio=§21.8 jval=13-15 bzname=15-2 acname=20-1 retro=23-23 robin=23-21 bv= test=22-47
sgname=25-10 sgdl=25-6 sgcnt=25-9 sgcls=25-1 sgmeso=25-17 sgkw=25-21 aaname=26-19 aapi=§26.2 pepread=26-46 fatn=27-2 terp=§27.5 dnapair=28-3 rnacode=28-26 betaox=29-3 atpc=§29.1 transam=29-47 perel=30-20 percy=30-12 homo=30-1 polydp=§31.1 polykind=31-1 polylink=31-13 rcm=§31.6
combi=§16.10 photon=12-6 hrms=12-15 sgring=25-11 mutar=25-55 sgax=25-13 sgoac=25-16 sgred=25-61 sglink=§25.8 aasyn=26-36 protlv=§26.9 pepsyn=26-17 merr=26-44 enzcl=26-18 coenz=§26.10 enzkin=§26.10 phos=§27.3 prost=§27.4 stero=§27.6 nucl=§28.1 repl=§28.3 pcrq=§28.8 mcount=29-45 mstep=29-8 pericl=30-6 sigord=30-7 tact=31-4 copol=31-7 polyu=§31.7''')
O={'namef':[('m:C#C|C#','9-1'),('m:O','17-1')],'namer':[('bicyclic','§4.9')],'name':[('m:Cl|Br|F|I','10-1')],'nameback':[('chloro|bromo|fluoro|iodo','10-2')],
'subname':[('m:^C1=CC=C','§15.1'),('m:^C=C','§7.3')],
'syn2':[('m:C#','9-38'),('m:=O','19-61'),('m:Br','20-44'),('m:O','17-47')],'syn2p':[('m:C#','9-38'),('m:=O','19-61'),('m:Br','20-44'),('m:O','17-47')],
'ph':[('conjugate acid of','24-7')],'unk':[('degree of unsaturation','7-34')],'imf':[('dissolves','2-19')],'poly1':[('repeat units of mass','§8.10')],
'config':[('unpaired','1-1'),('valence|outermost','1-22')],
'malo':[('CC\\(C\\)=O|CC\\(=O\\)CC\\(=O\\)O','22-13')],'ring':[('Dieckmann','23-15'),('m:OC\\(=O\\)|C\\(=O\\)O','23-15')],
'isocnt':[('alcohol|C\\d+H\\d+O','3-6')],'degree':[('alcohol','17-1'),('halide','10-1')],
'da':[('diene and dienophile','14-40')],'conjd':[('Diels','14-9')],
'light':[('ε','14-14'),('energ','14-13')],'nmrn':[('¹³C','13-17')],
'ms':[('ratio|equal in height','12-21'),('odd','12-17')],
'cat':[('radical','10-30')],'monoc':[('percent|relative','10-4')],'acylr':[('faster','21-4')],
'enol':[('enol','22-1')],'pol':[('Rank','2-3'),('carries','2-2')],
'bzname':[('relationship|related','15-1')],'acname':[('ester|amide|chloride|anhydride','21-1')],
'jval':[('MHz|ppm','13-4')],'ringst':[('decalin','4-20')],'chair':[],
'sgmeso':[('HNO3','25-19')],'sgkw':[('Wohl','25-23')],'aasyn':[('keto acid','26-37')],
'rnacode':[('Translate','28-9'),('coding','28-33')],'dnapair':[('percent','28-23')],
'pcrq':[('palindrome|[Rr]estriction','28-25')],'repl':[('template strand reads','28-3')],
'rate':[('SN1|E1','11-44')],'dG':[('What is K\\?','§6.7')],
'pepread':[('peptide bonds','26-9'),('terminal','§26.4'),('charge','§26.2')],'test':[('chromic|Tollens','§19.3'),('Br2|Br₂','8-64'),('NaHCO','§20.2'),('DNP','§19.8')],
'carb':[('O3|KMnO4','§9.6')],'bio':[('fatty acid synthesis|Claisen|aldolase','§23.13'),('delivers H','§17.4'),('CH3I','§11.6'),('single enantiomer','§19.12')],
'percy':[],'photon':[('compare|higher energy','12-5')],'sgring':[]}
