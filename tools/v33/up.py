# 쓰던 기록에 새 버전을 씌웠을 때: 틀린 문제에 섞인 이름과 구조가 옮겨지고, 배우기는 한 번만 나오고, 뒤로 가기가 되는지
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,360,740,False,dpr=1);ev=pg.evaluate
    print(await ev("""(()=>{const G=__.G;G.tip=9;G.ob=1;__.startAt(3,[]);__.S=null;const g=__.G;delete g.nf;const D=__.NMD[0][7];for(let i=0;i<4;i++)g.miss.push({topic:0,q:__.pure(__.nmQ(0,i,2).q),box:0,due:__.day(1)});g.miss.push({topic:0,q:{question:'a',ko:'가',options:[{text:'1'},{text:'2'}],answer:0,type:'choice',card:0},box:0,due:__.day()});__.tidy();__.V={tab:'ex',p:'nm'};__.render();return JSON.stringify([g.miss.length,g.nr])})()"""))
    await ev("__.nmRun(1,2,0)");print('첫 묶음',await ev("JSON.stringify(__.V.lr&&__.V.lr.P)"));
    while await ev("!!__.V.lr"):await pg.locator('.lrn .go').click();await pg.wait_for_timeout(100)
    print('푸는 중',await ev("__.S&&__.S.queue.length"),'V',await ev("JSON.stringify(__.V)"))
    await ev("(()=>{__.S=null;__.render();__.nmRun(3,2,0)})()");print('둘째 묶음',await ev("JSON.stringify(__.V.lr&&__.V.lr.P)"))
    await pg.locator('.back').click();await pg.wait_for_timeout(200);print('뒤로',await ev("JSON.stringify(__.V)"))
    await ev("__.nmRun(3,2,0)")
    while await ev("!!__.V.lr"):await pg.locator('.lrn .go').click();await pg.wait_for_timeout(100)
    await ev("(()=>{__.S=null;__.render();__.nmRun(3,2,0)})()");print('다시 열면 바로 문제',await ev("!!__.S&&!__.V.lr"))
    # 모든 단계, 모든 묶음에서 문제 전에 필요한 조각이 빠짐없이 나오는지
    print('안 배우고 나온 조각',await ev("""(()=>{const g=__.G;g.nf={};g.nm={};let bad=0,n=0,mx=0;__.NMD.forEach((D,k)=>{for(let a=0;a<D[7].length;a+=10){const L=D[7].slice(a,a+10).map((x,i)=>[k,a+i,2]),P=__.nmNew(L);mx=Math.max(mx,P.length);for(const[t,d]of P)for(const c of t==='r'?['r'+d]:t==='c'?d:d.map(w=>'w'+__.NMD[w.split('|')[0]][7][w.split('|')[1]][1]))g.nf[c]=1;for(const[kk,i]of L){n++;const x=D[7][i];if(!x[9]?0:x[9].split(' ').some(c=>c==='w'?!g.nf['w'+x[1]]:!g.nf[c]))bad++}}});return[n,bad,'가장 많은 쪽 '+mx]})()"""))
    # 배우기 카드가 모두 그려지고 좁은 화면에서 넘치지 않는지
    bad=[]
    for k in range(23):
        await ev(f"(()=>{{__.S=null;__.V={{tab:'ex',p:'nm',k:{k},seg:0,cd:1}};__.render()}})()");await pg.wait_for_timeout(120);r=await ev("[document.querySelectorAll('.ncd').length,document.querySelectorAll('.ncd .mol svg').length,Math.max(0,...[...document.querySelectorAll('.ncd')].map(e=>e.scrollWidth-e.clientWidth))]")
        if r[0]!=r[1] or r[2]>1:bad.append((k,r))
    print('카드 그림',bad,pg.errs)
asyncio.run(main())
