# 버전 33 새 화면: 먼저 배우기, 덩어리 섞어 풀기, 종이, 틀린 것 고르기. 쓰기: scr.py W H
import sys;A=sys.argv[:];sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
from PIL import Image
import io
W,H=int(A[1]),int(A[2]);IM=[];BAD=[]
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,False,dpr=1);pg.set_default_timeout(4000);ev=pg.evaluate
    async def shot(n):
        await pg.wait_for_timeout(250);c=await ev(CHK);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c={k:v for k,v in (c or {}).items() if k!='y'}
        if c:BAD.append((n,c))
    async def tap(t):await pg.locator(f'button:has-text("{t}")').last.click();await pg.wait_for_timeout(200)
    await ev("(()=>{const G=__.G;G.tip=9;G.ob=1;__.startAt(3,[]);__.S=null;for(let i=0;i<9;i++)G.nm[__.NMD[0][7][i][1]]=2;for(let i=0;i<4;i++)G.nr[__.NMD[0][7][i][1]+'|2']=[0,__.day()];__.V={tab:'ex',p:'nm'};__.render()})()")
    await shot('이름과 구조');await tap('기본 뼈대');await shot('덩어리 펼침')
    await pg.locator('.nmgx button').first.click();await shot('먼저1')
    k=0
    while await ev("!!__.V.lr") and k<12:
        await pg.locator('.lrn .go').click();k+=1
        if k<5:await shot(f'먼저{k+1}')
    print('먼저 배우기 쪽',k,'문제',await ev("[__.S.queue.length,[...new Set(__.S.queue.map(u=>u.q.nm))]]"));await shot('문제')
    await ev("(()=>{__.S=null;__.V={tab:'ex',p:'nm',k:1,seg:0,cd:1};__.render()})()");await shot('규칙')
    await ev("(()=>{__.V={tab:'ex',p:'nm',k:1,seg:1};__.render()})()");await shot('접힌 묶음')
    await ev("(()=>{const D=__.NMD[1][7];for(const i of[3,7])__.G.nr[D[i][1]+'|2']=[0,__.day()];__.V={tab:'ex',p:'nm',k:1,seg:1,st:0};__.render()})()");await shot('틀린 것 위로')
    print('위 둘',await ev("[...document.querySelectorAll('.nmg>button')].slice(0,3).map(b=>b.className)"))
    await ev("__.nmGo('x',[[22,0,2],[22,1,2],[22,2,2],[22,3,2],[22,4,2]],{one:1})");await shot('통째1')
    await ev("(()=>{__.V={tab:'ex',p:'nm',k:9,seg:0,cd:1};__.render()})()");await shot('ether 조각')
    await ev("(()=>{for(const c in __.NMC)(__.G.nf??={})[c]=1;for(let k=0;k<23;k++)__.G.nf['r'+k]=1;__.G.paper=true;__.V={tab:'ex',p:'nm',k:1,seg:2};__.nmGo('그리기',[[1,5,1],[5,2,1]],{k:1,b:1,j:0})})()");await shot('종이 문제')
    n=await pg.evaluate("(__.S.q.target.replace(/Cl/g,'').match(/[Cc]/g)||[]).length");await pg.locator('.nav.same button').filter(has_text=f'{n}개').first.click();await shot('종이 정답');await tap('다르게 그렸어요');await shot('종이 채점')
    print('종이 기록',await ev("JSON.stringify(__.G.nr[__.NMD[1][7][5][1]+'|1'])"))
    await ev("(()=>{__.S=null;__.ppGo(1,0)})()");await shot('종이 한 장');await tap('정답과 맞춰 보기');await shot('맞춰 보기')
    for i in range(await ev("__.V.pp.L.length")):await pg.locator('.ppr .segc').nth(i).locator('button').nth(0 if i<2 else 1).click()
    await shot('표시함');await tap('기록하기');await shot('종이 결과')
    await ev("(()=>{__.G.paper=false;__.V={tab:'ex',p:'nm',w:1};for(let i=0;i<40;i++)__.G.nr[__.NMD[4][7][i][1]+'|2']=[0,__.day(-(i%9))];__.render()})()");await shot('틀린 이름')
    await ev("(async()=>{const q=(t,i)=>({topic:t,q:{question:'q'+t+i,ko:`틀린 문제 보기 ${t}단원 ${i}번이에요. 몇 개일까요?`,type:'choice',card:i%3,options:[{text:'a',ok:true},{text:'b',why:'z'}],answer:0,terms:[]},box:i%3,due:__.day(-(i%7)),f:i%5});__.G.miss=[];for(let t=0;t<4;t++)for(let i=0;i<9;i++)__.G.miss.push(q(t,i));__.V={tab:'ex',p:'miss'};__.render()})()");await shot('틀린 문제')
    print('쌓인 문제',await ev("[__.capQ(),__.capN(),__.dueNow().map(m=>[m.topic,m.q.card,m.box,m.due])]"))
    await ev("(()=>{const d=__.G.days[__.day()];d.mq=20;__.render()})()");await shot('오늘 몫 끝')
    await ev("(()=>{__.V={tab:'ex'};__.render()})()");await shot('문제 탭')
    print('어긋남',BAD);print(pg.errs)
    n=8;R=(len(IM)+n-1)//n;Z=Image.new('RGB',(n*(W+8),R*(H+8)),'#888')
    for i,x in enumerate(IM):Z.paste(x,(i%n*(W+8),i//n*(H+8)))
    for r in range(R):Z.crop((0,r*(H+8),n*(W+8),(r+1)*(H+8))).save(f'/tmp/s{W}_{r}.png')
asyncio.run(main())
