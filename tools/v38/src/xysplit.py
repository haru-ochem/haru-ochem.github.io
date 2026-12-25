# 구조식 좌표를 둘로 나눔: xy.js 수업과 문제에 나오는 것(먼저 받음), xy2.js 변형에만 나오는 것(그다음에 받음)
import re,json,glob,os
A=os.environ.get('OCHEM_SRC','/home/claude/app')+'/'
def rd(f):
    if not os.path.exists(A+f):return{}
    s=open(A+f).read();i=s.index('Object.assign(XY,')+17;return json.JSONDecoder().raw_decode(s[i:])[0]
XY={**rd('xy2.js'),**rd('xy.js')};no={'xy.js','xy2.js','app.js','smiles-drawer.min.js','pdf.min.js','pdf.worker.min.js','m3d.js'}
T='\n'.join(open(f).read() for f in [*glob.glob(A+'*.js'),*glob.glob(A+'src/*.js'),*glob.glob(A+'qb/*.js')] if os.path.basename(f) not in no)
a={k:v for k,v in XY.items() if k in T or k.replace('\\','\\\\') in T};b={k:v for k,v in XY.items() if k not in a};J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
open(A+'xy.js','w').write("'use strict';\n// 구조식 그림 좌표(수업과 문제). 원자|좌표|결합, 결합 길이 30. 첫 화면이 뜬 뒤에 app.js가 불러옴\nObject.assign(XY,"+J(a)+");\nwindow.XYON=1;\n")
open(A+'xy2.js','w').write("'use strict';\n// 구조식 그림 좌표(변형 문제). xy.js 다음에 불러옴\nObject.assign(XY,"+J(b)+");\n")
print('먼저',len(a),os.path.getsize(A+'xy.js')//1024,'KB, 나중',len(b),os.path.getsize(A+'xy2.js')//1024,'KB')
