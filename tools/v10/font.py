# 앱에 나오는 글자만 담은 글꼴. 한글은 자주 쓰는 완성형 2,350자를 모두 넣어 새 글이 생겨도 빠지지 않게 함
import glob,subprocess,os
src=next(iter(glob.glob('/home/claude/lib/node_modules/pretendard/dist/public/variable/PretendardVariable.ttf')+glob.glob('/home/claude/lib/node_modules/pretendard/dist/web/variable/woff2/PretendardVariable.woff2')))
ch=set(chr(i) for i in range(32,127))
for f in glob.glob('/home/claude/app/*.js')+glob.glob('/home/claude/app/qb/*.js')+glob.glob('/home/claude/app/vb/*.js')+['/home/claude/app/index.html']:
    if 'pdf' in f or 'smiles' in f:continue
    ch|=set(open(f).read())
for a in range(0xb0,0xc9):
    for b in range(0xa1,0xff):
        try:ch.add(bytes([a,b]).decode('euc-kr'))
        except:pass
ch={c for c in ch if ord(c)>=32}
open('/tmp/chars.txt','w').write(''.join(sorted(ch)))
subprocess.run(['pyftsubset',src,'--text-file=/tmp/chars.txt','--flavor=woff2','--layout-features=*','--output-file=/home/claude/conv/font.woff2'],check=True)
from fontTools.ttLib import TTFont
have=set(TTFont('/home/claude/conv/font.woff2').getBestCmap());print(len(ch),os.path.getsize('/home/claude/conv/font.woff2')//1024,'KB 없는 글자',''.join(sorted(c for c in ch if ord(c) not in have)))
