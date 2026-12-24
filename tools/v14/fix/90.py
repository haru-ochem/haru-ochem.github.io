# 짧게 줄이다 뜻이 빠진 영어 정답 보기
def EN(i,t):EN_.append((i,t))
EN_=[]
for i,t in {'05-25':'s is spherical; p has two lobes and a node','P05-15':'Same formula and degree of unsaturation, but different hybridization','P05-29':'N shares its lone pair with C=O, so C–N is partly a double bond','06-57':'FC is 0 in both, but OS is −4 and +4','07-52':'It is next to the π system of the ring','08-25':'The kind of carbon bonded to –OH','P09-05':'Aspirin = -1; acetaminophen = 0','P09-16':'IHD = 5: arene (4) plus one C=O','09-33':'CH3NH3+ gives neutral CH3NH2, not an anion','11-65':'It is linear and slips past the axial H atoms','11-85':'tert-Butyl equatorial, methyl axial','11-28':None,'12-04':'-CH2- has two identical H; an sp2 carbon has only three groups','12-66':'Different, so they can be separated','P12-19':'Isopropyl equatorial, cyano axial','P12-14':'trans-1,4 has a mirror plane through C1 and C4','14-28':'Sulfur is larger and less tightly solvated','14-87':None,'15-83':'Step 2: the carbanion expels the leaving group','16-50':'F2 reacts explosively, and I2 addition is unfavorable','P16-03':'It is backwards; it must start at the lone pair','16-72':'H2O is the solvent, so there is far more of it'}.items():
    if t:EN(i,t)
def _go(Q):
    I=idx(Q);b=[]
    for i,t in EN_:
        o=I.get(i)
        if o:o['o'][o['a']][0]=t
        else:b.append(i)
    return b
