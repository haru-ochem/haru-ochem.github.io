from vp import F
from vrx import *
def al(x):return lambda s:addHX(s,x)
ST={'PBr3':RXN['pbr3'],'Ph3P=CH2':RXN['wit0'],'BH3, THF → H2O2, NaOH':RXN['hydb'],'HBr, ROOR':RXN['hbrr'],'H2, Lindlar catalyst':lambda s:rep('[C:1]#[C:2]>>[C:1]=[C:2]',s),'HBr':RXN['hbr'],'Hg(OAc)2, H2O → NaBH4':RXN['oxym'],'t-BuOK, t-BuOH, heat':RXN['e2h'],'PCC, CH2Cl2':RXN['pcc'],'Mg, ether → CO2 → H3O+':RXN['acgr'],'CH3MgBr, ether → H3O+':RXN['grig1'],'NaCN, DMSO':RXN['sn2cn'],'Na2Cr2O7, H2SO4':RXN['cr6'],'NaN3, DMF':RXN['sn2n3'],'mCPBA':RXN['epox'],'NaBH4, CH3OH':RXN['nabh'],'H2O, H2SO4, HgSO4':RXN['hgalk'],'NaNH2 → CH3CH2Br':acetyl('CC'),'NaOEt, EtOH, heat':RXN['e2z'],'NaNH2 → CH3Br':acetyl('C'),'R2BH → H2O2, NaOH':RXN['hbalk'],'Na, NH3':lambda s:rep('[C:1]#[C:2]>>[C:1]=[C:2]',s),'CH3OH, H2SO4':RXN['fis'],'O3 → Zn, H3O+':RXN['ozone'],'H3O+, heat':RXN['nihyd'],'LiAlH4, ether → H2O':RXN['nilah']}
def path(s,r):
    S={cn(s)}
    for x in re.split(r'; (?=\d\))',r):
        f=ST[re.sub(r'^\d\) ','',x)];n=set()
        for y in S:n|=(f(y) or {y})
        S=n
    return S
b=0
for k in('syn2','syn2p'):
    for o in F[k]:
        rx=o['rx']
        if k=='syn2':
            t=cn(rx[2]);G=[t in path(rx[0],x[0]) for x in o['o']];ok=G[o['a']] and sum(G)==1
        else:
            Y=path(rx[0],rx[1]);G=[cn(x[0][1:]) in Y for x in o['o']];ok=G[o['a']] and sum(G)==1
        if not ok:
            b+=1
            if b<25:print(o['id'],rx,G,o['a'],[x[0] for x in o['o']] if k=='syn2' else (o['o'][o['a']][0],Y))
print('두 단계',len(F['syn2'])+len(F['syn2p']),'어긋남',b)
