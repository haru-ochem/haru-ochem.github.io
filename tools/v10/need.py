# 문제가 아직 안 배운 말을 쓰는지: n = 먼저 배워야 할 뒤 단원, l = 같은 단원에서 먼저 배워야 할 수업
import sys,re,json,collections;sys.path.insert(0,'/tmp')
from ql import *
G=json.load(open('/tmp/gloss.json'));s=open('/home/claude/app/les.js').read();LES=json.loads(re.search(r'const LES=(\[.*\]);',s,re.S)[1])
PL=set('''polar|nonpolar|light|species|excess|equivalent|frequency|boiling point|melting point|major product|bonding|acid|base|proton|perpendicular|solvent|tertiary|primary|secondary|quaternary|single bond|double bond|triple bond|molecular formula|orbital|p orbital|s orbital|alcohol|amide|ether|ester|ketone|aldehyde|amine|para|ortho|meta|intermediate|bicyclic|thf|phenyl|benzyl|fragment|spectrum|quantitatively|reversible|benzene|phenol|pyridine|benzaldehyde|pyrrole|cyclohexane|styrene|cyclopropane|benzoic acid|imidazole|butane|propane|naphthalene|decalin|toluene|aniline|trimethylamine|acetophenone|cyclooctatetraene|thiol|sulfide|disulfide|imine|carboxylate|terminal alkyne|diene|carbocation|leaving group|terminal|internal|neutral|stable|signal|membered|ring|chain|isomer|configuration|transition state|allyl|vinyl|neopentyl|lactone|acid chloride|acid anhydride|epoxide|thioester|nitrile|enol|acetone|ethanol|methanol|water|reagent|product|reactant|substituent|nitro group|halide|alkyl halide|carboxylic acid|formula|deuterium|catalyst|yield|quaternary carbon|methylene|methyl|ethyl|acetylacetone|piperidine|glycerol|cholesterol|aspirin|furan|indole|anisole|styrene|cation|anion|ion|ozone|bond length|electron configuration|resonance|resonance structure'''.split('|'))
LO={t:{} for t in range(46)}
for t,L in enumerate(LES):
    for i,x in enumerate(L):
        for c in[x['c'],*x.get('x',[])]:LO[t][c]=max(i,LO[t].get(c,0))
P=[(re.compile(r'(?<![A-Za-z-])'+re.escape(g[0].lower())+r'(?:s|es)?(?![A-Za-z])'),g) for g in G if g[0].lower() not in PL]
nn=nl=0;C=collections.Counter()
for t in range(1,47):
    h,L=load(t)
    for o in L:
        o.pop('N',None);o.pop('U',None)
        if o['t']=='essay':continue
        x=' | '.join([o['q'],*[str(y[0]) for y in o.get('o',[]) if isinstance(y,list)],*(o['rx'][1:2] if o.get('rx') else []),*[str(z) for z in (o['l'] if o['t']=='match' else [])]]).lower()
        M=[g for r,g in P if r.search(x)];M=[g for g in M if not any(h is not g and g[0].lower() in h[0].lower() and h[0].lower()!=g[0].lower() for h in M)]
        late=[g for g in M if g[2]>t-1]
        if late:o['N']=max(g[2] for g in late);nn+=1;C.update((g[0]) for g in late)
        same=[LO[t-1].get(g[3],0) for g in M if g[2]==t-1];b=LO[t-1].get(min(o['c'],max(LO[t-1])),0)
        if same and max(same)>b:o['U']=max(same);nl+=1
    save(t,h,L)
print(nn,nl,C.most_common(60))
