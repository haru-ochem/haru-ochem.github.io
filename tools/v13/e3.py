p='/home/claude/app/app.js';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# 부 목록: 한 줄에 이름, 값, 막대. 잠긴 줄은 자물쇠
r("return h('button.item'+(o.now?'.now':''),{disabled:!o.on,on:o.on},h('span',null,h('b',null,uName(u)),h('span.small',null,o.sub)),o.p!=null&&meter(o.p))}));","return h('button.item'+(o.now?'.now':''),{disabled:!o.on,on:o.on},h('span',null,h('b',null,uName(u))),h('span.small.nw',null,o.sub),o.on?o.p!=null&&meter(o.p):LOCK())})),LOCK=()=>h('i.lock',{html:ICO('M6 11h12v9H6zM8 11V8a4 4 0 0 1 8 0v3')});")
r("sub:on?`유형 ${F.length}개`:`${u[2]+1}단원부터 열려요`","sub:on?`${vDone(F)} / ${F.length}`:`${u[2]+1}단원부터`")
r("sub:on?`개념 ${m}개 중 ${c}개`:`${u[2]+1}단원을 끝내면 열려요`","sub:on?`${c} / ${m}`:`${u[2]+1}단원 뒤에`")
r("h('span',null,h('b',null,'준비 과정'),h('span.small',null,'구조식 읽는 법')),meter(","h('span',null,h('b',null,'준비 과정')),h('span.small.nw',null,'구조식 읽는 법'),meter(")
r("h('span.small.nw',null,!L?'배우면 열려요':`${known(k)} / ${L}`))","L?h('span.small.nw',null,`${known(k)} / ${L}`):LOCK())")
r("h('span.small',null,on?`${VF[k][3]}문제 중 ${n}개 풀어 봄`:'수업에서 배우면 열려요')),r>=3?","h('span.small',null,on?`${n} / ${VF[k][3]}문제`:'수업에서 배우면 열려요')),!on?LOCK():r>=3?")
# 유형별, 손으로 풀기: 설명은 짧게 두고 잠긴 줄은 언제 열리는지만
r("m?`${m}문제`:`${f}단원 뒤에`","m?`${m}문제`:`${f}단원부터`");r("n?`${n}문제`:`${f[k]+1}단원 뒤에`","n?`${n}문제`:`${f[k]+1}단원부터`");r("n?`${n}문제`:'12단원 뒤에'","n?`${n}문제`:'12단원부터'")
# 설정: 이름은 왼쪽, 지금 상태는 오른쪽 한 줄
r("const line=(t,d,on)=>h('button.item',{on},h('span',null,h('b',null,t),h('span.small.cut',null,d)));","const line=(t,d,on)=>h('button.item',{on},h('span',null,h('b',null,t)),h('span.small.rv',null,d));")
r("h('b',null,'새 문제 저절로 채우기'),h('span.small',null,G.auto?'준비된 문제를 거의 다 풀면 저절로 채워요':'꺼짐. 준비된 문제만 나와요')","h('b',null,'새 문제 저절로 채우기')")
r("h('b',null,'효과음'),h('span.small',null,G.snd!==false?'맞거나 틀릴 때, 수업을 마칠 때 나요':'꺼짐')","h('b',null,'효과음')")
r("'넣으면 설명과 답이 책을 따라요'","'넣지 않음'");r("G.plan?'학교 진도에 맞췄어요':'시험 범위를 학교에 맞춰요'","G.plan?'맞춤':'맞추지 않음'")
r("line('시작 위치 다시 정하기','단원을 직접 고르거나 문제로 찾기'","line('시작 위치 다시 정하기',''")
r(":'다가오는 시험이 없어요',sub('date'))",":'없음',sub('date'))")
r("line('앱으로 설치','홈 화면 아이콘으로 열기'","line('앱으로 설치','홈 화면에 두기'");r("line('기록 백업','파일로 저장하고 다시 불러오기'","line('기록 백업','저장, 불러오기'")
r("V.up||`버전 ${window.VER||''}, 눌러서 새 버전 확인`","V.up||`버전 ${window.VER||''}, 눌러서 확인`");r("line('진짜 앱으로 쓰기','Claude를 거치지 않고 여는 앱으로 옮기기'","line('진짜 앱으로 쓰기',''")
r("V.sh||'앱 주소만 보내요. 내 기록은 가지 않아요'","V.sh||'주소만 보내요'");r("V.out||'한 장 요약, 메모, 단어장을 인쇄용 파일로'","V.out||'인쇄용 파일'")
r("'문제를 꾹 눌러 번역하거나, 개념 카드의 파란 영어 용어를 누르면 여기에 담겨요.'","'문제의 낱말을 꾹 누르거나, 설명의 파란 용어를 누르면 여기에 담겨요.'")
open(p,'w').write(s)
import re
f='/home/claude/app/lec.js';t=open(f).read();a='문제의 밑줄 친 용어를 누르면 뜻과 구조가 떠요. 문장을 꾹 누르면 통째로 우리말이 돼요.'
if a in t:t=t.replace(a,'문제를 톡 누르면 통째로 우리말이 돼요. 화학 낱말을 꾹 누르면 뜻과 구조가 떠요.');open(f,'w').write(t)
s=open(p).read()
# 제목이 두 번 나오던 화면
r("h('div.grp',null,h('h2',null,'시험 날짜'),h('p.small',null,'첫 화면에 가장 가까운 시험까지 남은 날을 보여 줘요.'),","h('div.grp',null,h('p.small',null,'가장 가까운 시험까지 남은 날을 오늘 화면에 보여 줘요.'),")
r("h('div.grp',null,h('h2',null,'영어 원서 PDF'),h('p.small'","h('div.grp',null,h('p.small'")
r("h('div.grp',null,h('h2',null,'학교 강의계획서'),h('p.small'","h('div.grp',null,h('p.small'")
r("[h('h2',null,'가장 헷갈린 것'),","[h('div.sech',null,h('h2',null,'가장 헷갈린 것')),")
open(p,'w').write(s)
# 음수의 빼기표(짧은 줄이 아니라 −), 온도 단위
s=open(p).read()
r("if(act){sec.classList.add('hand');act(sec,q,g)}","if(act){if(q.type!=='rank'&&q.type!=='match')sec.classList.add('hand');act(sec,q,g)}")
r("function tapText(el,text){const long","function tapText(el,text){text=chg(text);const long")
open(p,'w').write(s)
# 음수의 빼기표, 온도 단위, 전하와 결합 표기 (버전 12 원본에서 다시 만듦)
import shutil;B='/home/claude/app_v12_backup/'
d='/home/claude/app/draw.js';shutil.copy(B+'draw.js',d);t=open(d).read();a="function rich(el,t){t=String(t).replace(";assert a in t
i=t.index('const FORM=');t=t[:i]+open('/home/claude/v13/chg.js').read()+t[i:]
t=t.replace(a,"// 음수의 빼기표는 붙임표가 아니라 −\n"+a.replace("String(t)","chg(t).replace(/(^|[\\s(=:~,<>])-(?=\\d)/g,'$1−').replace(/(\\d\\)?) - (?=[\\d(])/g,'$1 − ').replace(/(−\\d+) C(?=[;,.)\\s]|$)/g,'$1 °C')"),1);open(d,'w').write(t)
d='/home/claude/app/figs.js';shutil.copy(B+'figs.js',d);t=open(d).read();a="function chemParts(t){t=String(t);";assert a in t;t=t.replace(a,"function chemParts(t){t=chg(t);");open(d,'w').write(t)
# 굽은 화살표: 전자쌍 점에서 출발하고, 도착점은 점을 덮지 않게
d='/home/claude/app/draw.js';t=open(d).read()
def q(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
q("  if(st.lp)A.forEach(([t,x,y],i)=>{let n=LP[t];","  const DT=[];if(st.lp)A.forEach(([t,x,y],i)=>{let n=LP[t];")
q("for(const[a,dx,dy]of side.slice(0,n)){const v=Math.abs(dy)>1;","for(const[a,dx,dy]of side.slice(0,n)){const v=Math.abs(dy)>1;DT.push([i,x+dx,y+dy]);")
q("for(const[f,t,b,tone='var(--no)']of st.R||[]){const p=at(f),q=at(t),L=Math.hypot(q[0]-p[0],q[1]-p[1])||1,c=[(p[0]+q[0])/2-(q[1]-p[1])/L*b,(p[1]+q[1])/2+(q[0]-p[0])/L*b],",
"for(const[f,t,b0,tone='var(--no)']of st.R||[]){const p=at(f),q=at(t),L=Math.hypot(q[0]-p[0],q[1]-p[1])||1,mid=b=>[(p[0]+q[0])/2-(q[1]-p[1])/L*b,(p[1]+q[1])/2+(q[0]-p[0])/L*b],"
"\n      // 글자 위를 지나지 않는 휨을 고름(되도록 원래 휨)\n      hit=c=>{const P0=Array.isArray(f)?p:(DT.filter(d=>d[0]===f).sort((a,b)=>Math.hypot(a[1]-c[0],a[2]-c[1])-Math.hypot(b[1]-c[0],b[2]-c[1]))[0]||[0,...p]).slice(-2);let n=0;for(let u=.1;u<.8;u+=.05){const x=(1-u)**2*P0[0]+2*u*(1-u)*c[0]+u*u*q[0],y=(1-u)**2*P0[1]+2*u*(1-u)*c[1]+u*u*q[1];for(const a of A)if(Math.abs(x-a[1])<w(A.indexOf(a))-1&&Math.abs(y-a[2])<9)n+=1;for(const d of DT)if(Math.hypot(d[1]-x,d[2]-y)<5&&d[0]!==f)n+=.5}return n},"
"\n      b=[1,1.35,1.7,-1,-1.35,-1.7].map((k,i)=>[hit(mid(b0*k))*2+i*.9,b0*k]).sort((x,y)=>x[0]-y[0])[0][1],c=mid(b),")
q("s=cut(p,Array.isArray(f)?4:13),e=cut(q,Array.isArray(t)?6:13),","own=Array.isArray(f)?null:DT.filter(d=>d[0]===f).sort((a,b)=>Math.hypot(a[1]-c[0],a[2]-c[1])-Math.hypot(b[1]-c[0],b[2]-c[1]))[0],s=own?cut([own[1],own[2]],6):cut(p,Array.isArray(f)?4:13),e=(()=>{let k=Array.isArray(t)?6:13,z=cut(q,k);while(k<26&&DT.some(d=>Math.hypot(d[1]-z[0],d[2]-z[1])<8))z=cut(q,++k);return z})(),")
open(d,'w').write(t)
# 단원은 어디서나 '단원'으로 부름
import re
for f in ['lec.js','les.js']:
    d='/home/claude/app/'+f;t=open(d).read() if f=='lec.js' else open(B+f).read();n0=t
    t=re.sub(r'(\d{1,2})번과 (\d{1,2})번 주제',r'\1, \2단원',t);t=re.sub(r'(\d{1,2})번 주제',r'\1단원',t)
    for a,b in [('16번에서 배워요','16단원에서 배워요'),('19번에서 자세히','19단원에서 자세히'),('15번의 제거는','15단원의 제거는'),('21번과 22번에서','21단원과 22단원에서'),('"16번"]','"16단원"]'),('"21, 22번"]','"21, 22단원"]'),('12번에서 배운 순위','12단원에서 배운 순위'),('7번의 공명','7단원의 공명'),('9번의 O에','9단원의 O에'),('17번의 Hammond','17단원의 Hammond'),('34번에서 배우는','34단원에서 배우는'),('37번에서 자세히','37단원에서 자세히'),('41번에서 배워요','41단원에서 배워요'),('38번과 39번을 한 표로','38단원과 39단원을 한 표로'),('36번에서 배운','36단원에서 배운'),('14번에서는 친핵체','14단원에서는 친핵체'),('분자식을 알면 3번에서 배운','분자식을 알면 20단원에서 배운')]:t=t.replace(a,b)
    t=t.replace('이 주제','이 단원').replace('다음 주제','다음 단원').replace('앞 주제','앞 단원')
    open(d,'w').write(t)
# 물음 안의 R2N⁻, ArN2⁺ 같은 식이 조각나지 않게
d='/home/claude/app/lexicon.js';t=open(B+'lexicon.js').read()
q("      const y=SYM.find(x=>x[0].test(r));if(y){","      const y=SYM.find(x=>x[0].test(r)),rf=(r.match(RF)||[''])[0];if(/[\\d⁺⁻]/.test(rf)&&!/^SN[12]/.test(rf)&&!/^[A-Za-z]/.test(r.slice(rf.length))&&!(y&&r.match(y[0])[1].length>=rf.length)){push(rf,null);i+=rf.length;continue}if(y){")
q("function pieces(s){","const RF=/^(?:(?:Ar|Ph|Et|Me|Bu|Ts|Ac|Cl|Br|Na|Li|Mg|Al|Fe|Cu|Zn|Hg|Os|Cr|Mn|Pd|Pt|Si|R'?|[CHNOSPFIKB])\\d{0,2}[)\\]]?\\d?){2,}[²³]?[⁺⁻]?/;\nfunction pieces(s){")
open(d,'w').write(t)
d='/home/claude/app/draw.js';t=open(d).read()
q("(?:(?:\\(?(?:Cl|Br|Na|","(?:(?:\\(?(?:Ar|Cl|Br|Na|")
open(d,'w').write(t)
s=open(p).read()
r("/^이 주제에서 할 일/","/^이 (주제|단원)에서 할 일/");s=s.replace("'이 주제는 수소까지","'이 단원은 수소까지");open(p,'w').write(s)
d='/home/claude/app/lec.js';t=open(d).read().replace('해당 주제','해당 단원').replace('이 단원는','이 단원은').replace('이 단원의','이 단원의').replace('이 단원예요','이 단원이에요');open(d,'w').write(t)
s=open(p).read()
r("'틀린 문제는 며칠 뒤에 다시 나와요':'수업을 마쳤어요'","t<0?'헷갈린 낱말은 아래에서 눌러 다시 보세요':'틀린 문제는 내일부터 다시 나와요':'수업을 마쳤어요'")
r("'수업을 하나 끝내면 열려요'","'1단원 첫 수업을 끝내면 열려요'")
open(p,'w').write(s)
d='/home/claude/app/draw.js';t=open(d).read()
q(".replace(/(\\d\\)?) - (?=[\\d(])/g,'$1 − ')",".replace(/(\\d\\)?) - (?=[\\d(])/g,'$1 − ').replace(/(?<![\\w,.-])(\\d+(?:-\\d+)+) ?= ?(?=[+−-]?\\d)/g,(m,a)=>a.replace(/-/g,' − ')+' = ')")
open(d,'w').write(t)
d='/home/claude/app/lec.js';t=open(d).read()
q('["TsO⁻","약 −3","잘"]','["TsO⁻","약 −3","아주 잘"]')
open(d,'w').write(t)
for f in ['full2.js','lessons.js','steps.js']:
    import os
    open('/home/claude/app/'+f,'w').write(open(B+f).read().replace('*orbital*(orbital)','*orbital*'))
d='/home/claude/app/lec.js';t=open(d).read().replace('*orbital*(orbital)','*orbital*');open(d,'w').write(t)
d='/home/claude/app/qb/30.js';t=open(B+'qb/30.js').read().replace('diaxial(diaxial)','diaxial');open(d,'w').write(t)
import glob
for g in glob.glob(B+'qb/*.js'):
    f='/home/claude/app/qb/'+os.path.basename(g);s0=open(f).read()
    s1=s0.replace('di적도(diequatorial)','diequatorial').replace('di적도','diequatorial').replace('trans-diaxial(trans-diaxial)','trans-diaxial').replace('(축, 축)','(axial, axial)')
    if s1!=s0:open(f,'w').write(s1);print('고침',f[-6:])
