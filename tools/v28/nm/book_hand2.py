from book_hand import H
def a(k,s):H[k]=H[k]+'\n'+s.strip()
a('alkene','''vinylcyclohexane|ethenylcyclohexane
vinylcyclobutane|ethenylcyclobutane
vinylcyclopropane|ethenylcyclopropane
isopropenylcyclohexane|(prop-1-en-2-yl)cyclohexane
1-isopropenyl-1-methylcyclopentane|1-methyl-1-(prop-1-en-2-yl)cyclopentane
1,2-divinylcyclohexane|1,2-diethenylcyclohexane
1-methyl-2-methylidenecyclohexane|1-methyl-2-methylenecyclohexane
(bromomethylidene)cyclopentane|(bromomethylene)cyclopentane
benzylidenecyclopentane
1-cyclopentylcyclopentene
propadiene|propa-1,2-diene|allene
buta-1,2-diene
penta-2,3-diene
hexa-2,3-diene
4-methylpenta-1,2-diene
octa-1,3,5,7-tetraene
cyclobuta-1,3-diene|cyclobutadiene
cycloocta-1,3,5,7-tetraene|cyclooctatetraene
3-butylhept-2-ene
2,3-di-tert-butylbuta-1,3-diene
2-ethyl-3-methylbut-1-ene
2,4-dimethyl-3-methylidenehexane|x
2,3-dimethyl-5-methylidenehexane|x
1,1-diphenylethene|1,1-diphenylethylene''')
a('alkyne','''3-(butan-2-yl)hept-1-yne|3-sec-butylhept-1-yne
1-cyclohexylpropyne|(prop-1-yn-1-yl)cyclohexane
1-ethynylcyclohexene|x''')
a('halide','''4-(butan-2-yl)-2-chlorononane|4-sec-butyl-2-chlorononane
3-(bromomethyl)hexane|1-bromo-2-ethylpentane
(1-bromoethyl)cyclohexane
(2-chloroethyl)cyclohexane
(chloromethyl)cyclopentane
(1,1-dichloroethyl)cyclohexane
2-chloro-2-cyclohexylpropane|(2-chloropropan-2-yl)cyclohexane''')
a('ring','''cyclopentylcyclohexane
1-butyl-2-methylcyclopropane
1,4-di-tert-butylcyclohexane
3-cyclopentylpentane|(pentan-3-yl)cyclopentane
spiro[2.5]octane|x''')
a('ether','''cyclohexyl phenyl ether|(cyclohexyloxy)benzene
di(pentan-3-yl) ether|1-ethylpropyl ether
isobutyl tert-butyl ether|1-tert-butoxy-2-methylpropane
dineopentyl ether|neopentyl ether|x
2-ethyl-2,3-dimethyloxirane
2,3-dibutyloxirane
2,2-dimethyl-3-cyclohexyloxirane|x
2-(bromomethyl)tetrahydrofuran|2-(bromomethyl)oxolane
2-methyl-2-phenyl-1,3-dioxolane
2,2-diethyl-1,3-dioxolane
cyclopentanesulfonic acid|x
4-(ethylsulfanyl)cyclohexene|4-(ethylthio)cyclohexene
3-(ethylsulfanyl)cyclohexanone|3-(ethylthio)cyclohexanone|3-(ethylsulfanyl)cyclohexan-1-one
4-(ethylsulfanyl)cyclohexanone|4-(ethylthio)cyclohexanone|4-(ethylsulfanyl)cyclohexan-1-one
dicyclopentyl disulfide|cyclopentyl disulfide''')
a('alcohol','''1-cyclopentylcyclopentanol|1-cyclopentylcyclopentan-1-ol
benzene-1,4-dimethanol|1,4-bis(hydroxymethyl)benzene|(1,4-phenylene)dimethanol
cyclohexyl(phenyl)methanol|cyclohexylphenylmethanol
pentane-2,3,4-triol
butane-1,2,3,4-tetrol|butane-1,2,3,4-tetraol
terpineol|2-(4-methylcyclohex-3-en-1-yl)propan-2-ol|alpha-terpineol
carveol|2-methyl-5-(prop-1-en-2-yl)cyclohex-2-en-1-ol
2-phenylcyclohexanol|2-phenylcyclohexan-1-ol''')
a('amine','''N,N-diethylcyclopentanamine
N-phenylhexan-2-amine|N-(hexan-2-yl)aniline
1-(pyrrolidin-1-yl)cyclohexene|1-pyrrolidinocyclohexene
1-(pyrrolidin-1-yl)cyclopentene
N,N-dimethylcyclohex-1-en-1-amine|1-(dimethylamino)cyclohexene''')
a('ket','''1-cycloheptylethanone|cycloheptyl methyl ketone
2-(3-oxobutyl)cyclohexanone|2-(3-oxobutyl)cyclohexan-1-one
2-cyclopentylidenecyclopentanone|2-cyclopentylidenecyclopentan-1-one
2-cyclopentylcyclopentanone|2-cyclopentylcyclopentan-1-one
1-(4-methoxyphenyl)propan-2-one|4-methoxyphenylacetone
p-methoxypropiophenone|1-(4-methoxyphenyl)propan-1-one
1-(cyclopent-3-en-1-yl)ethanone|cyclopent-3-enyl methyl ketone
diphenylethanedione|benzil|1,2-diphenylethane-1,2-dione''')
a('amide','''2-(4-bromophenyl)acetamide|4-bromophenylacetamide
3-(2-oxocyclopentyl)propanenitrile
3-(2-oxocyclohexyl)propanenitrile|2-(2-cyanoethyl)cyclohexanone
m-chlorobenzonitrile|3-chlorobenzonitrile
hexanedinitrile|x
2-(4-isobutylphenyl)propanenitrile|2-[4-(2-methylpropyl)phenyl]propanenitrile
benzamide oxime|x''')
a('ester','''methyl 3-(2-oxocyclohexyl)propanoate
ethyl 2-(2-oxocyclohexyl)acetate|ethyl (2-oxocyclohexyl)acetate
ethyl cyclobut-2-enecarboxylate|ethyl cyclobut-2-ene-1-carboxylate
methyl 4-cyanophenylacetate|x
1-methylcyclohexyl acetate|1-methylcyclohexyl ethanoate
ethyl 4-methylcyclohex-3-enecarboxylate|ethyl 4-methylcyclohex-3-ene-1-carboxylate
ethyl carbamate|urethane
methyl N-methylcarbamate|methyl methylcarbamate
isopropyl benzenecarbothioate|x
S-propan-2-yl benzenecarbothioate|S-isopropyl benzenecarbothioate|S-isopropyl thiobenzoate''')
a('benz2','''p-ethyltoluene|4-ethyltoluene|1-ethyl-4-methylbenzene
o-diethylbenzene|1,2-diethylbenzene
m-diethylbenzene|1,3-diethylbenzene
p-bromoanisole|4-bromoanisole|1-bromo-4-methoxybenzene
p-iodoanisole|4-iodoanisole|1-iodo-4-methoxybenzene
p-nitroanisole|4-nitroanisole|1-methoxy-4-nitrobenzene
p-methylanisole|4-methylanisole|1-methoxy-4-methylbenzene
p-isopropylanisole|4-isopropylanisole|1-methoxy-4-(propan-2-yl)benzene
m-bromoaniline|3-bromoaniline
m-chloroaniline|3-chloroaniline
p-chloroaniline|4-chloroaniline
m-methylaniline|3-methylaniline|m-toluidine
p-ethylphenol|4-ethylphenol
p-fluorophenol|4-fluorophenol
o-nitrobenzoic acid|2-nitrobenzoic acid
o-bromobenzoic acid|2-bromobenzoic acid
p-methoxybenzoic acid|4-methoxybenzoic acid|p-anisic acid
m-bromochlorobenzene|1-bromo-3-chlorobenzene|3-bromochlorobenzene
p-bromochlorobenzene|1-bromo-4-chlorobenzene|4-bromochlorobenzene
m-chloronitrobenzene|1-chloro-3-nitrobenzene|3-chloronitrobenzene
p-fluoronitrobenzene|1-fluoro-4-nitrobenzene|4-fluoronitrobenzene
o-dinitrobenzene|1,2-dinitrobenzene
1-bromo-2,3-dimethylbenzene
4-fluoro-1,2-dinitrobenzene
2-fluoro-1,4-dinitrobenzene
2-ethyl-1,4-dinitrobenzene
1,2,4-trimethylbenzene|pseudocumene
2-bromo-3-nitrotoluene|2-bromo-1-methyl-3-nitrobenzene
2-bromo-5-nitrotoluene|1-bromo-2-methyl-4-nitrobenzene
3-bromo-4-cyanophenol|2-bromo-4-hydroxybenzonitrile
2-(2-hydroxyethyl)phenol
2-(1-hydroxyethyl)phenol
4-(methoxymethyl)phenol|p-(methoxymethyl)phenol
4-(fluoromethyl)aniline|p-(fluoromethyl)aniline
4-bromo-3-chlorobenzenesulfonic acid
4-bromo-2-chlorobenzenesulfonic acid
isoeugenol|2-methoxy-4-(prop-1-en-1-yl)phenol
1-(2-nitrophenyl)propan-1-one|o-nitropropiophenone
1-(4-methylphenyl)-2-methylpropan-1-ol|2-methyl-1-(4-methylphenyl)propan-1-ol''')
a('bi','''2-methylbicyclo[2.2.1]hept-2-ene
bicyclo[2.2.1]hept-1-ene|x
bicyclo[3.3.0]octan-2-one
bicyclo[4.4.0]dec-1-ene
bicyclo[4.4.0]dec-2-ene
1-(bicyclo[2.2.1]hept-5-en-2-yl)ethanone
spiro[2.4]heptane
spiro[4.4]nonane''')
a('bio','''cystine
isocitric acid|1-hydroxypropane-1,2,3-tricarboxylic acid
sorbitol|glucitol
xylitol|ribitol
glycerone|x
geranylacetone|6,10-dimethylundeca-5,9-dien-2-one
ephedrine|x
menthofuran|x''')
