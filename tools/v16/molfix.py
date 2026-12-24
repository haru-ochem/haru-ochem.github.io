import re,json
A='/home/claude/app/'
def load(p,k):
    s=open(p).read();i=s.index('const '+k+'=')+len(k)+7;o,e=json.JSONDecoder().raw_decode(s[i:]);return s,i,e,o
o0=load('/home/claude/app_v18_backup/db.js','NAMEX')[3]
s,i,e,N=load(A+'db.js','NAMEX');bad=[]
for n in list(N):
    if n in o0:continue
    l=n.lower()
    if re.fullmatch(r'(\w|-)+yl (ketone|ether|sulfide|cuprate|disulfide|phosphate)',l) and not l.startswith(('di','tert-butyl m')) or re.search(r'thioacetate|thiolate|ethanethiol$|silyl ether|bromopropylbenzene',l) and ' ' in l or l in('p-bromopropylbenzene','cyclohexylmagnesium bromide'):bad.append(n);continue
    if not re.search(r'\d',n) and not re.match(r'(o|m|p|ortho|meta|para)-',l) and re.search(r'(nitro|bromo|chloro|iodo|hydroxy|amino|methoxy|methyl|ethyl|di|tri|tetra).*(benzene|phenol|aniline|toluene|benzoic|cyclohex|pyridine|naphth|cyclopent|cyclobut)',l) and len(re.findall(r'nitro|bromo|chloro|iodo|fluoro|hydroxy|amino|methoxy|methyl|ethyl|(?<!cyclo)propyl|butyl|phenol|aniline|toluene|benzoic|diol|dione|one\b|ol\b|di|tri',l))>=2 and not re.search(r'\(\w+\)benzene|hexachloro|n,n-|n-',l):bad.append(n)
for n in bad:del N[n]
open(A+'db.js','w').write(s[:i]+json.dumps(N,ensure_ascii=False,separators=(',',':'))+s[i+e:])
K=load(A+'db.js','XYK')[3];print('뺌',len(bad),bad)
R=[n for n in N if n not in o0 and not re.search(r'\d',n)];print(len(R));print(' ; '.join(f'{n}={K[N[n]]}' for n in R[215:])[:9000])
