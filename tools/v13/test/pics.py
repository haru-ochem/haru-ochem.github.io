from h8 import *
from PIL import Image,ImageDraw,ImageFont
E="__.S=null;__.V="
G=[('1_화면',[('오늘',E+"{tab:'home'};__.render()"),('단원',E+"{tab:'unit',t:13};__.render()"),('단원의 문제',E+"{tab:'unit',t:13,sg:1};__.render()"),('연습',E+"{tab:'ex'};__.render()"),('자료',E+"{tab:'ref'};__.render()"),('공부 기록',E+"{tab:'me'};__.render()")]),
('2_수업',[('단원 고르기',E+"{tab:'unit',toc:1,u:null};__.render()"),('수업',"__.lesson(13,3)"),('화살표',"__.lesson(14,1)"),('표',"__.lesson(13,1)"),('왜 그럴까',"__.lesson(4,1);__.S.pg=__.S.pages.findIndex(p=>p.y);__.setPg();__.render()"),('수업 끝',"__.lesson(13,1);for(let i=0;i<3;i++)__.S.log.push({ok:true});__.S.n0=3;__.S.ok1=3;__.lesEnd()")]),
('3_문제와_풀이',[('문제',"Q('14-T001')"),('톡 누르면 번역',"document.querySelector('.qt').click()"),('틀렸을 때',"document.querySelector('.qt').click();__.grade(__.S.q.options.findIndex(o=>!o.ok))"),('자세한 풀이',"[...document.querySelectorAll('.res button')].find(b=>/풀이/.test(b.textContent)).click()"),('풀이가 바로',"FV('arrow',3);setTimeout(()=>__.grade(__.S.q.options.findIndex(o=>!o.ok)),500)"),('순서 맞추기',"Q('12-T001')")]),
('4_입체와_그리기',[('문제에서 입체로',"__.S=null;V5('hydb',4)"),('입체로 맞히기',"__.S=null;__.solidDrill()"),('두 분자 견주기',"__.S.i=__.S.queue.findIndex(x=>x.q.pair);if(__.S.i<0)__.S.i=1;__.load()"),('입체 모형',E+"{tab:'ref',tool:'model',m:10};__.render()"),('손으로 그리기',"Q('28-59')"),('짝 맞추기',"TY('match')")]),
('5_연습과_자료',[('변형 훈련',E+"{tab:'ex',p:'var'};__.render()"),('외우기',E+"{tab:'ex',p:'mem'};__.render()"),('모의시험',E+"{tab:'ex',p:'exam'};__.render()"),('찾기',E+"{tab:'ref',f:'SN2'};__.render()"),('표',E+"{tab:'ref',tool:'tab',k:4};__.render()"),('반응 지도',E+"{tab:'ref',tool:'road',r:2};__.render()")]),
('6_설정과_어두운_화면',[('설정',E+"{tab:'me',sub:'set'};__.render()"),('개발자 모드',"__.devOn()"),('어두운 오늘',"__.devOff();document.documentElement.dataset.theme='dark';"+E+"{tab:'home'};__.render()"),('어두운 단원',E+"{tab:'unit',t:13};__.render()"),('어두운 문제',"Q('14-T001')"),('어두운 풀이',"__.grade(__.S.q.options.findIndex(o=>!o.ok))")])]
async def main():
  async with async_playwright() as p:
    F=ImageFont.truetype('/tmp/pt.ttf',30)
    for name,L in G:
      b,pg=await open_(p,390,844,dpr=2);await pg.evaluate("""(()=>{__.G.ob=1;__.G.tip=9;__.G.topic=13;for(let i=0;i<13;i++){__.G.done[i]='0'}for(let i=0;i<3;i++)__.G.les[__.lesKey(13,i)]='2026-12-23';const d=new Date();for(let i=0;i<5;i++){const x=new Date(d-i*864e5).toISOString().slice(0,10);__.G.days[x]={q:18,ok:15,s:1300,g:0}}__.G.stats[12]={n:140,ok:118};__.G.at=13;
        window.Q=async id=>{const t=Object.keys(QBNi=QBN).length&&(+id.match(/\\d+/)[0]-1),o=(await __.getQb(t)).find(o=>o.id===id);__.S=__.fresh('review',{title:'x',kind:'drill',queue:[{topic:t,q:{...__.mix(__.toQ(t,o)),step:o.s-1}},{},{},{}]});__.load()};let QBNi;
        window.FV=async(k,i)=>{await __.famLoad([k]);__.S=__.fresh('review',{title:'x',kind:'drill',queue:[__.toV(k,i,-9),{},{},{}]});__.load()};window.TY=async ty=>{for(const t of [27,31,37,40])for(const o of await __.getQb(t))if(o.t===ty)return Q(o.id)};window.V5=async(k,i)=>{await __.famLoad([k]);__.S=__.fresh('review',{title:'x',kind:'drill',queue:[__.toV(k,i,-9),{},{}]});__.load();await new Promise(r=>setTimeout(r,200));[...document.querySelectorAll('.ask button')].find(b=>/입체/.test(b.textContent)).click()};
        const f=Object.keys(VF).filter(k=>VF[k][2].some(x=>x[0]===14));f.forEach((k,i)=>{__.G.vr[k]=[9-i,8-i,Math.max(0,3-i%4),[...Array(Math.max(1,12-2*i)).keys()].join()]})})()""")
      I=[]
      for i,(t,x) in enumerate(L):
        try:await pg.evaluate(x)
        except Exception as e:print(name,t,str(e)[:200])
        await pg.wait_for_timeout(1100);await pg.screenshot(path='/tmp/s/p.png');I.append((t,Image.open('/tmp/s/p.png').convert('RGB').copy()))
      if pg.errs:print(name,pg.errs[:3])
      await b.close();W,H=I[0][1].size;W2,H2=600,int(H*600/W);g=28;S=Image.new('RGB',(3*W2+4*g,2*(H2+60)+g),(214,218,228));d=ImageDraw.Draw(S)
      for i,(t,im) in enumerate(I):
        x=g+(i%3)*(W2+g);y=(i//3)*(H2+60);d.text((x+4,y+14),t,fill=(42,46,57),font=F);S.paste(im.resize((W2,H2),Image.LANCZOS),(x,y+58))
      S.save(f'/tmp/s/{name}.png')
asyncio.run(main())
