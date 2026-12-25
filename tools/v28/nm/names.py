# 단계: [열쇠, 제목, 한 줄, 단원, 이름들]. 이름|또 맞는 이름들
S=[
('chain','곧은 사슬 alkane','탄소 수를 세어 이름 붙이기',9,'''methane
ethane
propane
butane
pentane
hexane
heptane
octane
nonane
decane'''),
('branch1','치환기가 하나인 alkane','주사슬, 번호, 치환기',9,'''2-methylpropane|isobutane
2-methylbutane|isopentane
2-methylpentane
3-methylpentane
2-methylhexane
3-methylhexane
3-ethylpentane
2-methylheptane
3-methylheptane
4-methylheptane
3-ethylhexane
4-ethylheptane
2-methyloctane
3-methyloctane
4-methyloctane
3-ethylheptane
4-propylheptane
5-methylnonane
4-ethyloctane
4-(propan-2-yl)heptane|4-isopropylheptane'''),
('branch2','치환기가 여럿인 alkane','di, tri와 알파벳 순서',9,'''2,2-dimethylpropane|neopentane
2,2-dimethylbutane
2,3-dimethylbutane
2,2-dimethylpentane
2,3-dimethylpentane
2,4-dimethylpentane
3,3-dimethylpentane
2,2,3-trimethylbutane
2,2-dimethylhexane
2,3-dimethylhexane
2,4-dimethylhexane
2,5-dimethylhexane
3,3-dimethylhexane
3,4-dimethylhexane
2,2,4-trimethylpentane
2,3,4-trimethylpentane
2,2,3-trimethylpentane
2,3,3-trimethylpentane
2,2,3,3-tetramethylbutane
3-ethyl-2-methylpentane
3-ethyl-3-methylpentane
3-ethyl-2-methylhexane
3-ethyl-4-methylhexane
4-ethyl-2-methylhexane
3-ethyl-5-methylheptane
4-ethyl-3-methylheptane
3,3-diethylpentane
4-ethyl-2,2-dimethylhexane
3-ethyl-2,2-dimethylpentane
2,2,5-trimethylhexane'''),
('ring','고리 alkane','cyclo와 고리의 번호',9,'''cyclopropane
cyclobutane
cyclopentane
cyclohexane
cycloheptane
methylcyclopropane
methylcyclobutane
methylcyclopentane
methylcyclohexane
ethylcyclopropane
ethylcyclobutane
ethylcyclopentane
ethylcyclohexane
propylcyclohexane
propylcyclopentane
(propan-2-yl)cyclohexane|isopropylcyclohexane
tert-butylcyclohexane
1,1-dimethylcyclopropane
1,1-dimethylcyclobutane
1,1-dimethylcyclopentane
1,1-dimethylcyclohexane
1,2-dimethylcyclohexane
1,3-dimethylcyclohexane
1,4-dimethylcyclohexane
1,2-dimethylcyclopentane
1,3-dimethylcyclopentane
1,3-dimethylcyclobutane
1-ethyl-2-methylcyclopentane
1-ethyl-3-methylcyclohexane
1-ethyl-4-methylcyclohexane'''),
('halide','alkyl halide','halogen은 언제나 치환기',9,'''chloromethane|methyl chloride
bromomethane|methyl bromide
iodomethane|methyl iodide
dichloromethane|methylene chloride
trichloromethane|chloroform
tetrachloromethane|carbon tetrachloride
chloroethane|ethyl chloride
bromoethane|ethyl bromide
iodoethane|ethyl iodide
1-chloropropane|propyl chloride
2-chloropropane|isopropyl chloride
1-bromopropane|propyl bromide
2-bromopropane|isopropyl bromide
1-chlorobutane|butyl chloride
2-chlorobutane|sec-butyl chloride
1-bromobutane|butyl bromide
2-bromobutane|sec-butyl bromide
2-iodobutane
1-chloro-2-methylpropane|isobutyl chloride
1-bromo-2-methylpropane|isobutyl bromide
2-chloro-2-methylpropane|tert-butyl chloride
2-bromo-2-methylpropane|tert-butyl bromide
2-bromopentane
3-bromopentane
2-bromo-3-methylbutane
2-bromo-2-methylbutane
1-bromo-3-methylbutane
2-chloro-3-methylpentane
3-chloro-3-methylpentane
1,2-dichloroethane
1,1-dichloroethane
1,2-dibromoethane
1,2-dibromopropane
2,3-dibromobutane
1-bromo-2-chloroethane
fluorocyclohexane|cyclohexyl fluoride
chlorocyclohexane|cyclohexyl chloride
bromocyclohexane|cyclohexyl bromide
bromocyclopentane|cyclopentyl bromide
1-bromo-1-methylcyclohexane
1-bromo-2-methylcyclohexane'''),
('alkene','alkene','접미사 -ene과 이중결합의 번호',9,'''ethene|ethylene
propene|propylene|prop-1-ene
but-1-ene
but-2-ene
pent-1-ene
pent-2-ene
hex-1-ene
hex-2-ene
hex-3-ene
2-methylpropene|isobutylene|2-methylprop-1-ene
2-methylbut-1-ene
3-methylbut-1-ene
2-methylbut-2-ene
2,3-dimethylbut-2-ene
2,3-dimethylbut-1-ene
3,3-dimethylbut-1-ene
2-methylpent-1-ene
3-methylpent-1-ene
4-methylpent-1-ene
2-methylpent-2-ene
3-methylpent-2-ene
4-methylpent-2-ene
buta-1,3-diene
2-methylbuta-1,3-diene|isoprene
penta-1,3-diene
penta-1,4-diene
hexa-1,5-diene
hexa-1,3,5-triene
cyclopropene
cyclobutene
cyclopentene
cyclohexene
1-methylcyclohexene|1-methylcyclohex-1-ene
3-methylcyclohexene|3-methylcyclohex-1-ene
4-methylcyclohexene|4-methylcyclohex-1-ene
1-methylcyclopentene|1-methylcyclopent-1-ene
3-methylcyclopentene|3-methylcyclopent-1-ene
cyclohexa-1,3-diene
cyclohexa-1,4-diene
cyclopenta-1,3-diene
chloroethene|vinyl chloride
3-bromopropene|allyl bromide|3-bromoprop-1-ene'''),
('ez','E와 Z','그림의 방향을 이름에 담기',19,'''(E)-but-2-ene|trans-but-2-ene
(Z)-but-2-ene|cis-but-2-ene
(E)-pent-2-ene|trans-pent-2-ene
(Z)-pent-2-ene|cis-pent-2-ene
(E)-hex-3-ene|trans-hex-3-ene
(Z)-hex-3-ene|cis-hex-3-ene
(E)-hex-2-ene|trans-hex-2-ene
(Z)-hex-2-ene|cis-hex-2-ene
(E)-3-methylpent-2-ene
(Z)-3-methylpent-2-ene
(E)-4-methylpent-2-ene|trans-4-methylpent-2-ene
(Z)-4-methylpent-2-ene|cis-4-methylpent-2-ene
(E)-1-chloropropene|trans-1-chloropropene|(E)-1-chloroprop-1-ene
(Z)-1-chloropropene|cis-1-chloropropene|(Z)-1-chloroprop-1-ene
(E)-1,2-dichloroethene|trans-1,2-dichloroethene
(Z)-1,2-dichloroethene|cis-1,2-dichloroethene
(E)-2-bromobut-2-ene
(Z)-2-bromobut-2-ene
(E)-2-chlorobut-2-ene
(Z)-2-chlorobut-2-ene
(E)-but-2-enoic acid|trans-but-2-enoic acid
(E)-but-2-enal|trans-but-2-enal'''),
('alkyne','alkyne','접미사 -yne',9,'''ethyne|acetylene
propyne|prop-1-yne
but-1-yne
but-2-yne
pent-1-yne
pent-2-yne
hex-1-yne
hex-2-yne
hex-3-yne
3-methylbut-1-yne
3,3-dimethylbut-1-yne
4-methylpent-1-yne
4-methylpent-2-yne
3-methylpent-1-yne
hept-1-yne
hept-2-yne
hept-3-yne
oct-1-yne
oct-4-yne
5-methylhex-2-yne
2-methylhex-3-yne
2,5-dimethylhex-3-yne
hexa-1,5-diyne
3-bromopropyne|propargyl bromide|3-bromoprop-1-yne'''),
('alcohol','alcohol','접미사 -ol과 OH의 번호',9,'''methanol|methyl alcohol
ethanol|ethyl alcohol
propan-1-ol|propyl alcohol
propan-2-ol|isopropyl alcohol
butan-1-ol|butyl alcohol
butan-2-ol|sec-butyl alcohol
2-methylpropan-1-ol|isobutyl alcohol
2-methylpropan-2-ol|tert-butyl alcohol
pentan-1-ol
pentan-2-ol
pentan-3-ol
2-methylbutan-1-ol
2-methylbutan-2-ol
3-methylbutan-1-ol
3-methylbutan-2-ol
2,2-dimethylpropan-1-ol|neopentyl alcohol
hexan-1-ol
hexan-2-ol
hexan-3-ol
2-methylpentan-2-ol
3-methylpentan-2-ol
3-methylpentan-3-ol
4-methylpentan-2-ol
3,3-dimethylbutan-2-ol
2,3-dimethylbutan-2-ol
cyclopentanol
cyclohexanol|cyclohexyl alcohol
1-methylcyclohexanol|1-methylcyclohexan-1-ol
2-methylcyclohexanol|2-methylcyclohexan-1-ol
3-methylcyclohexanol|3-methylcyclohexan-1-ol
4-methylcyclohexanol|4-methylcyclohexan-1-ol
1-methylcyclopentanol|1-methylcyclopentan-1-ol
2-methylcyclopentanol|2-methylcyclopentan-1-ol
ethane-1,2-diol|ethylene glycol
propane-1,2-diol|propylene glycol
propane-1,3-diol
butane-1,4-diol
butane-2,3-diol
propane-1,2,3-triol|glycerol
cyclohexane-1,2-diol
prop-2-en-1-ol|allyl alcohol
2-chloroethanol|2-chloroethan-1-ol
2-phenylethanol|2-phenylethan-1-ol
phenylmethanol|benzyl alcohol'''),
('ether','ether, epoxide, thiol','산소 양쪽의 이름',30,'''dimethyl ether|methoxymethane
diethyl ether|ethoxyethane
ethyl methyl ether|methoxyethane|methyl ethyl ether
methyl propyl ether|1-methoxypropane
isopropyl methyl ether|2-methoxypropane|methyl propan-2-yl ether|methyl isopropyl ether
tert-butyl methyl ether|2-methoxy-2-methylpropane|methyl tert-butyl ether
diisopropyl ether|2-(propan-2-yloxy)propane
dipropyl ether|1-propoxypropane
ethyl propyl ether|1-ethoxypropane
butyl methyl ether|1-methoxybutane
cyclohexyl methyl ether|methoxycyclohexane
ethyl phenyl ether|ethoxybenzene
diphenyl ether|phenoxybenzene
divinyl ether
2-methoxybutane
2-ethoxypropane|ethyl isopropyl ether
1,2-dimethoxyethane
2-methoxyethanol|2-methoxyethan-1-ol
oxirane|ethylene oxide|1,2-epoxyethane
2-methyloxirane|propylene oxide|1,2-epoxypropane
2,2-dimethyloxirane
2,3-dimethyloxirane
tetrahydrofuran|oxolane
1,4-dioxane
methanethiol
ethanethiol
propane-1-thiol
propane-2-thiol
butane-1-thiol
cyclohexanethiol
dimethyl sulfide
diethyl sulfide
ethyl methyl sulfide'''),
('amine','amine','N에 붙은 이름',45,'''methylamine|methanamine
ethylamine|ethanamine
propylamine|propan-1-amine
isopropylamine|propan-2-amine
butylamine|butan-1-amine
sec-butylamine|butan-2-amine
tert-butylamine|2-methylpropan-2-amine
dimethylamine|N-methylmethanamine
trimethylamine|N,N-dimethylmethanamine
diethylamine|N-ethylethanamine
triethylamine|N,N-diethylethanamine
N-methylethanamine|ethylmethylamine
N-methylpropan-1-amine
N-ethylpropan-1-amine
N,N-dimethylethanamine
N,N-dimethylpropan-1-amine
pentan-2-amine
pentan-3-amine
2-methylpropan-1-amine|isobutylamine
3-methylbutan-1-amine
cyclopentylamine|cyclopentanamine
cyclohexylamine|cyclohexanamine
N-methylcyclohexanamine
N-methylaniline
N,N-dimethylaniline
benzylamine|phenylmethanamine
ethane-1,2-diamine|ethylenediamine
butane-1,4-diamine|putrescine
hexane-1,6-diamine|hexamethylenediamine
2-aminoethanol|2-aminoethan-1-ol|ethanolamine
prop-2-en-1-amine|allylamine
pyrrolidine
piperidine
morpholine'''),
('ald','aldehyde','접미사 -al, 언제나 1번',36,'''methanal|formaldehyde
ethanal|acetaldehyde
propanal|propionaldehyde
butanal|butyraldehyde
pentanal
hexanal
2-methylpropanal|isobutyraldehyde
2-methylbutanal
3-methylbutanal
2,2-dimethylpropanal|pivaldehyde
2-methylpentanal
3-methylpentanal
4-methylpentanal
2-ethylbutanal
prop-2-enal|acrolein|propenal
but-2-enal|crotonaldehyde
but-3-enal
2-chloropropanal
3-chlorobutanal
trichloroethanal|chloral|trichloroacetaldehyde|2,2,2-trichloroethanal
3-hydroxybutanal
2-hydroxypropanal
butanedial
pentanedial|glutaraldehyde
cyclohexanecarbaldehyde
cyclopentanecarbaldehyde
phenylethanal|phenylacetaldehyde|2-phenylacetaldehyde|2-phenylethanal
4-methylbenzaldehyde|p-methylbenzaldehyde|p-tolualdehyde
3-phenylprop-2-enal|cinnamaldehyde'''),
('ket','ketone','접미사 -one과 C=O의 번호',36,'''propanone|acetone|propan-2-one|dimethyl ketone
butanone|butan-2-one|ethyl methyl ketone|methyl ethyl ketone
pentan-2-one|methyl propyl ketone
pentan-3-one|diethyl ketone
hexan-2-one
hexan-3-one
heptan-4-one|dipropyl ketone
3-methylbutan-2-one|isopropyl methyl ketone
3,3-dimethylbutan-2-one|tert-butyl methyl ketone
2-methylpentan-3-one
3-methylpentan-2-one
4-methylpentan-2-one|isobutyl methyl ketone
2,4-dimethylpentan-3-one|diisopropyl ketone
but-3-en-2-one|methyl vinyl ketone
4-methylpent-3-en-2-one|mesityl oxide
pent-3-en-2-one
butane-2,3-dione|diacetyl
pentane-2,4-dione|acetylacetone
hexane-2,5-dione
cyclobutanone
cyclopentanone
cyclohexanone
cycloheptanone
2-methylcyclohexanone|2-methylcyclohexan-1-one
3-methylcyclohexanone|3-methylcyclohexan-1-one
4-methylcyclohexanone|4-methylcyclohexan-1-one
2-methylcyclopentanone|2-methylcyclopentan-1-one
cyclohex-2-en-1-one|cyclohex-2-enone
cyclopent-2-en-1-one|cyclopent-2-enone
cyclohexane-1,3-dione
4-hydroxybutan-2-one
chloropropanone|chloroacetone|1-chloropropan-2-one
propiophenone|1-phenylpropan-1-one|ethyl phenyl ketone
benzophenone|diphenyl ketone|diphenylmethanone'''),
('acid','carboxylic acid','접미사 -oic acid, 언제나 1번',39,'''methanoic acid|formic acid
ethanoic acid|acetic acid
propanoic acid|propionic acid
butanoic acid|butyric acid
pentanoic acid|valeric acid
hexanoic acid|caproic acid
2-methylpropanoic acid|isobutyric acid
2-methylbutanoic acid
3-methylbutanoic acid|isovaleric acid
2,2-dimethylpropanoic acid|pivalic acid
3-methylpentanoic acid
4-methylpentanoic acid
propenoic acid|acrylic acid|prop-2-enoic acid
2-methylpropenoic acid|methacrylic acid|2-methylprop-2-enoic acid
but-2-enoic acid|crotonic acid
but-3-enoic acid
chloroethanoic acid|chloroacetic acid|2-chloroacetic acid|2-chloroethanoic acid
trichloroethanoic acid|trichloroacetic acid|2,2,2-trichloroacetic acid
trifluoroethanoic acid|trifluoroacetic acid|2,2,2-trifluoroacetic acid
2-chlorobutanoic acid
3-chlorobutanoic acid
4-chlorobutanoic acid
2-hydroxypropanoic acid|lactic acid
2-oxopropanoic acid|pyruvic acid
3-oxobutanoic acid|acetoacetic acid
2-aminopropanoic acid|alanine
aminoethanoic acid|glycine|aminoacetic acid|2-aminoacetic acid
ethanedioic acid|oxalic acid
propanedioic acid|malonic acid
butanedioic acid|succinic acid
pentanedioic acid|glutaric acid
hexanedioic acid|adipic acid
cyclohexanecarboxylic acid
cyclopentanecarboxylic acid
phenylacetic acid|2-phenylacetic acid|phenylethanoic acid
4-methylbenzoic acid|p-toluic acid|p-methylbenzoic acid
2-hydroxybenzoic acid|salicylic acid|o-hydroxybenzoic acid'''),
('ester','ester','O 쪽 이름을 먼저, C=O 쪽을 나중에',40,'''methyl methanoate|methyl formate
ethyl methanoate|ethyl formate
methyl ethanoate|methyl acetate
ethyl ethanoate|ethyl acetate
propyl ethanoate|propyl acetate
propan-2-yl ethanoate|isopropyl acetate|isopropyl ethanoate
butyl ethanoate|butyl acetate
tert-butyl ethanoate|tert-butyl acetate
methyl propanoate|methyl propionate
ethyl propanoate|ethyl propionate
propyl propanoate
methyl butanoate|methyl butyrate
ethyl butanoate|ethyl butyrate
propyl butanoate
methyl pentanoate
ethyl pentanoate
methyl 2-methylpropanoate|methyl isobutyrate
ethyl 2-methylpropanoate
ethyl 3-methylbutanoate
methyl propenoate|methyl acrylate|methyl prop-2-enoate
methyl 2-methylpropenoate|methyl methacrylate|methyl 2-methylprop-2-enoate
vinyl acetate|ethenyl acetate|ethenyl ethanoate
phenyl acetate|phenyl ethanoate
benzyl acetate|benzyl ethanoate
methyl benzoate
ethyl benzoate
phenyl benzoate
cyclohexyl acetate|cyclohexyl ethanoate
ethyl 3-oxobutanoate|ethyl acetoacetate
diethyl propanedioate|diethyl malonate
methyl 2-hydroxybenzoate|methyl salicylate
methyl cyclohexanecarboxylate'''),
('amide','amide와 nitrile','접미사 -amide, -nitrile',40,'''methanamide|formamide
ethanamide|acetamide
propanamide|propionamide
butanamide|butyramide
pentanamide
2-methylpropanamide|isobutyramide
3-methylbutanamide
N-methylethanamide|N-methylacetamide
N,N-dimethylmethanamide|N,N-dimethylformamide|dimethylformamide
N,N-dimethylethanamide|N,N-dimethylacetamide
N-methylpropanamide
N-ethylethanamide|N-ethylacetamide
N,N-diethylethanamide|N,N-diethylacetamide
N-phenylethanamide|acetanilide|N-phenylacetamide
benzamide
N-methylbenzamide
N,N-dimethylbenzamide
propenamide|acrylamide|prop-2-enamide
pyrrolidin-2-one
piperidin-2-one
urea
ethanenitrile|acetonitrile
propanenitrile|propionitrile
butanenitrile|butyronitrile
pentanenitrile
hexanenitrile
2-methylpropanenitrile|isobutyronitrile
3-methylbutanenitrile
propenenitrile|acrylonitrile|prop-2-enenitrile
hexanedinitrile|adiponitrile
cyclohexanecarbonitrile
phenylacetonitrile|benzyl cyanide|2-phenylacetonitrile
2-hydroxypropanenitrile
2-hydroxy-2-methylpropanenitrile|acetone cyanohydrin'''),
('acyl','acid chloride와 anhydride','접미사 -oyl chloride, anhydride',40,'''ethanoyl chloride|acetyl chloride
propanoyl chloride|propionyl chloride
butanoyl chloride|butyryl chloride
pentanoyl chloride
2-methylpropanoyl chloride|isobutyryl chloride
3-methylbutanoyl chloride
2,2-dimethylpropanoyl chloride|pivaloyl chloride
propenoyl chloride|acryloyl chloride|prop-2-enoyl chloride
ethanedioyl dichloride|oxalyl chloride
hexanedioyl dichloride|adipoyl chloride
cyclohexanecarbonyl chloride
benzoyl chloride
4-methylbenzoyl chloride|p-methylbenzoyl chloride
4-nitrobenzoyl chloride|p-nitrobenzoyl chloride
ethanoyl bromide|acetyl bromide
ethanoic anhydride|acetic anhydride
propanoic anhydride|propionic anhydride
butanoic anhydride|butyric anhydride
benzoic anhydride
butanedioic anhydride|succinic anhydride
pentanedioic anhydride|glutaric anhydride
acetic benzoic anhydride|benzoic acetic anhydride'''),
('benz1','치환기가 하나인 benzene','꼭 외울 관용명',35,'''benzene
toluene|methylbenzene
ethylbenzene
propylbenzene
cumene|isopropylbenzene|(propan-2-yl)benzene
tert-butylbenzene
styrene|vinylbenzene|ethenylbenzene
phenylacetylene|ethynylbenzene
chlorobenzene
bromobenzene
fluorobenzene
iodobenzene
nitrobenzene
phenol|hydroxybenzene
anisole|methoxybenzene|methyl phenyl ether
aniline|aminobenzene|phenylamine|benzenamine
benzaldehyde
acetophenone|1-phenylethanone|methyl phenyl ketone|1-phenylethan-1-one
benzoic acid
benzonitrile
benzenesulfonic acid
thiophenol|benzenethiol
benzyl chloride|(chloromethyl)benzene
benzyl bromide|(bromomethyl)benzene
biphenyl
diphenylmethane|benzylbenzene
cyclohexylbenzene|phenylcyclohexane'''),
('benz2','치환기가 둘 이상인 benzene','ortho, meta, para와 번호',35,'''o-xylene|1,2-dimethylbenzene
m-xylene|1,3-dimethylbenzene
p-xylene|1,4-dimethylbenzene
mesitylene|1,3,5-trimethylbenzene
o-dichlorobenzene|1,2-dichlorobenzene
m-dichlorobenzene|1,3-dichlorobenzene
p-dichlorobenzene|1,4-dichlorobenzene
o-bromotoluene|2-bromotoluene|1-bromo-2-methylbenzene
m-bromotoluene|3-bromotoluene|1-bromo-3-methylbenzene
p-bromotoluene|4-bromotoluene|1-bromo-4-methylbenzene
p-chlorotoluene|4-chlorotoluene|1-chloro-4-methylbenzene
o-nitrotoluene|2-nitrotoluene|1-methyl-2-nitrobenzene
p-nitrotoluene|4-nitrotoluene|1-methyl-4-nitrobenzene
2,4-dinitrotoluene|1-methyl-2,4-dinitrobenzene
2,4,6-trinitrotoluene|TNT|2-methyl-1,3,5-trinitrobenzene
o-cresol|2-methylphenol|o-methylphenol
m-cresol|3-methylphenol|m-methylphenol
p-cresol|4-methylphenol|p-methylphenol
o-nitrophenol|2-nitrophenol
p-nitrophenol|4-nitrophenol
p-chlorophenol|4-chlorophenol
2,4,6-tribromophenol
2,4-dichlorophenol
catechol|benzene-1,2-diol
resorcinol|benzene-1,3-diol
hydroquinone|benzene-1,4-diol
p-methylaniline|4-methylaniline|p-toluidine
p-nitroaniline|4-nitroaniline
m-nitroaniline|3-nitroaniline
p-bromoaniline|4-bromoaniline
2,4,6-tribromoaniline
p-methoxybenzaldehyde|4-methoxybenzaldehyde|p-anisaldehyde
m-chlorobenzaldehyde|3-chlorobenzaldehyde
p-chlorobenzoic acid|4-chlorobenzoic acid
m-nitrobenzoic acid|3-nitrobenzoic acid
p-aminobenzoic acid|4-aminobenzoic acid|PABA
phthalic acid|benzene-1,2-dicarboxylic acid
terephthalic acid|benzene-1,4-dicarboxylic acid
m-dinitrobenzene|1,3-dinitrobenzene
p-bromonitrobenzene|1-bromo-4-nitrobenzene|4-bromonitrobenzene
1-chloro-2,4-dinitrobenzene|2,4-dinitrochlorobenzene
4-bromo-2-chlorophenol
2-chloro-4-nitrophenol'''),
('multi','작용기가 둘 이상인 분자','가장 높은 것이 접미사',9,'''5-hydroxypentan-2-one
4-hydroxypentan-2-one
3-hydroxybutan-2-one|acetoin
4-hydroxy-4-methylpentan-2-one|diacetone alcohol
3-hydroxypropanoic acid
4-hydroxybutanoic acid
3-hydroxybutanoic acid
4-oxopentanoic acid|levulinic acid
5-oxohexanoic acid
4-oxobutanoic acid
3-aminopropanoic acid
4-aminobutanoic acid|GABA
2-amino-3-methylbutanoic acid|valine
2-amino-4-methylpentanoic acid|leucine
2-amino-3-phenylpropanoic acid|phenylalanine
2-amino-3-hydroxypropanoic acid|serine
2-hydroxybutanedioic acid|malic acid
4-aminobutan-2-ol
3-aminopropan-1-ol
4-aminophenol|p-aminophenol
2-aminophenol|o-aminophenol
3-chloropropan-1-ol
4-bromobutan-1-ol
2-bromobutanoic acid
4-chlorobutan-2-one
3-methoxypropan-1-ol
4-methoxyphenol|p-methoxyphenol
4-hydroxybenzaldehyde|p-hydroxybenzaldehyde
4-hydroxy-3-methoxybenzaldehyde|vanillin
4-hydroxybenzoic acid|p-hydroxybenzoic acid
2-hydroxycyclohexanone|2-hydroxycyclohexan-1-one
3-hydroxycyclopentanone|3-hydroxycyclopentan-1-one
2-acetoxybenzoic acid|acetylsalicylic acid|aspirin
N-(4-hydroxyphenyl)acetamide|acetaminophen|paracetamol|N-(4-hydroxyphenyl)ethanamide
but-3-en-1-ol
but-3-en-2-ol
but-3-yn-1-ol
prop-2-yn-1-ol|propargyl alcohol
4-hydroxybut-2-ynoic acid
methyl 3-hydroxybutanoate
ethyl 4-oxopentanoate
ethyl 2-hydroxypropanoate|ethyl lactate'''),
('het','고리에 N, O, S가 든 분자','이름을 통째로 외울 고리',45,'''pyridine
pyrrole|1H-pyrrole
furan
thiophene
imidazole|1H-imidazole
pyrimidine
pyrazine
indole|1H-indole
quinoline
isoquinoline
naphthalene
anthracene
phenanthrene
2-methylpyridine
3-methylpyridine
4-methylpyridine
3-nitropyridine
2-chloropyridine
2-methylfuran
furan-2-carbaldehyde|furfural
pyridine-3-carboxylic acid|nicotinic acid|niacin
1-naphthol|naphthalen-1-ol
2-naphthol|naphthalen-2-ol
1-bromonaphthalene
2-methylnaphthalene
1-methylimidazole|1-methyl-1H-imidazole
thiazole|1,3-thiazole
oxazole|1,3-oxazole
piperazine'''),
]
S+=[('bi','고리가 둘 이상인 분자','bicyclo와 spiro',18,''),('bio','원서 속 유명한 분자','아미노산, 당, terpene, 염기',46,'')]
