# 버전 53 검사: 풀이의 자료가 모든 문제에서 나오는지, 표가 넘치지 않는지, 점 사이 거리, 겹침을 스스로 찾기, 스펙트럼 그림
import sys,os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);sys.path.insert(0,R+'/tools/v15');W=int(sys.argv[1]) if len(sys.argv)>1 else 360;H=int(sys.argv[2]) if len(sys.argv)>2 else 640;sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H);ev=pg.evaluate
    if os.environ.get('WIDE'):await pg.add_style_tag(content='#app *{letter-spacing:'+os.environ['WIDE']+'}')
    r=await ev("""async()=>{const bad=[];let n=0,m=0,no=0;for(let t=0;t<55;t++)for(const x of await __.getQb(t)){n++;try{const L=__.matOf(__.toQ(t,x),t);if(L.length)m++;else no++;for(const[,e]of L)if(/undefined|\\bNaN\\b|\\[object/.test(e.textContent||''))bad.push(x.id)}catch(e){bad.push(x.id+' '+e.message)}}return[n,m,no,bad.slice(0,20)]}""");print('풀이 자료',r);assert not r[3] and r[2]<40,r
    # 자료가 붙은 풀이 창이 가로로 넘치지 않는지: 단원마다 고르게
    B=await ev("""async()=>{const bad=[];for(let t=0;t<55;t++){const L=await __.getQb(t);for(let i=0;i<L.length;i+=Math.ceil(L.length/8)){const q=__.toQ(t,L[i]);if(q.type==='essay')continue;__.S=__.fresh('review',{title:'x',kind:'drill',queue:[{topic:t,q}]});__.load();__.solve(q,t);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const s=document.querySelector('.sheet');if(!s){bad.push(L[i].id+' 없음');continue}for(const e of[s,...s.querySelectorAll('table,.fig,.isoa,.flow')])if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).overflowX!=='auto'||e.getBoundingClientRect().right>innerWidth+1){bad.push(L[i].id+' '+e.className+' '+e.scrollWidth+'>'+e.clientWidth);break}}}return bad}""");print('풀이 창 넘침',len(B),B[:15]);assert not B
    # 구조 모으기: 보이는 점끼리 손끝 하나(40) 넘게 떨어졌는지
    D=await ev("""async()=>{const o=[];for(const id in ISO){const D=ISO[id],t=+id.replace(/^(P|V\\w+-)/,'').split('-')[0]-1,q={question:'x',type:'number',qid:id,answer:1};__.isoPad(q);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const go=()=>{const P=[...document.querySelectorAll('.isow .spt')].map(e=>{const b=e.getBoundingClientRect();return[b.x+b.width/2,b.y+b.height/2]});let m=99;P.forEach((a,i)=>P.slice(i+1).forEach(c=>m=Math.min(m,Math.hypot(a[0]-c[0],a[1]-c[1]))));return m};let m=go();const z=[...document.querySelectorAll('.isog.tl button')].find(b=>/사이/.test(b.textContent));if(z){z.click();m=Math.min(m,go())}o.push([Math.round(m),id]);document.querySelector('.aidp .padok').click()}return o.sort((a,b)=>a[0]-b[0])}""");print('점 사이',D[:6]);assert D[0][0]>=28,D[:6]
    # 겹치는 것을 스스로 찾기
    await ev("""async()=>{const t=2,o=(await __.getQb(t)).find(x=>x.id==='03-73');__.S=__.fresh('review',{title:'x',kind:'drill',queue:[{topic:t,q:__.toQ(t,o)}]});__.load()}""");await pg.wait_for_timeout(400);await pg.click('.aid');await pg.wait_for_timeout(300);await pg.click('.isos');await pg.wait_for_timeout(200);await pg.screenshot(path='/tmp/v53a.png')
    for n in(0,3):await pg.locator(f'.spt[data-n="{n}"]').first.click();await pg.wait_for_timeout(1500)
    n=await ev("document.querySelectorAll('.isoc').length");assert n==2,n;await pg.screenshot(path='/tmp/v53b.png');await pg.locator('button.isoc').nth(1).click();await pg.wait_for_timeout(200);assert await ev("document.querySelectorAll('.isoc').length")==1;await ev("__.G.isoS=0;document.querySelector('.aidp .padok').click()")
    # 변형 문제에도 단추
    v=await ev("""async()=>{await __.getVb(2);const o=[];for(let i=0;i<13;i++){const q=__.toV('isocnt',i).q;o.push(__.aidOf(q))}return o}""");print('변형',v);assert all(x=='iso' for x in v)
    # 글로 적힌 스펙트럼의 그림
    n=await ev("""async()=>{let n=0;for(const t of[33,34,41])for(const x of await __.getQb(t))if(x.sx){n++;if(x.sx.h.some(z=>z.length!==3||!(z[0]>=0&&z[0]<13)))return x.id}return n}""");print('스펙트럼 그림',n);assert n==74
    assert not pg.errs,pg.errs;print('버전 53 통과');await b.close()
asyncio.run(main())
