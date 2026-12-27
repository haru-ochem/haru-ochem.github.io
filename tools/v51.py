# 버전 51 검사: 구조 모아서 세기로 모든 답에 닿는지, 틀린 구조가 섞이지 않는지, 판이 화면을 넘지 않는지, 계산기 값
import sys,os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);sys.path.insert(0,R+'/tools/v15');W=int(sys.argv[1]) if len(sys.argv)>1 else 360;H=int(sys.argv[2]) if len(sys.argv)>2 else 640;sys.argv=['x']
from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,W,H);ev=pg.evaluate
    if os.environ.get('WIDE'):await pg.add_style_tag(content='#app *{letter-spacing:'+os.environ['WIDE']+'}')
    r=await ev("""()=>{const bad=[];let n=0;for(const id in ISO){const D=ISO[id];if(D.m){n++;continue}const M=D.a.map(molG),hit=new Set();for(const[s,bag,ar]of D.s){const seen=new Set(),go=(g,B)=>{const key=B.map(x=>x[1]).join()+'|'+g.e.join('')+g.b.map(x=>x.join('.')).sort().join();if(seen.has(key))return;seen.add(key);if(seen.size>2500)return;const L=B.filter(x=>x[1]>0);const near=Math.min(99,...g.p.flatMap((p,i)=>g.p.slice(i+1).map(q=>Math.hypot(p[0]-q[0],p[1]-q[1]))));if(near<14)bad.push([id,'겹침',near.toFixed(1),g.e.join('')+g.b.join(';')]);if(!L.length){const h=M.flatMap((m,k)=>same(g,m)?[k]:[]);if(!h.length&&!D.n)bad.push([id,'없는 구조',g.e.join('')+JSON.stringify(g.b)]);h.forEach(k=>hit.add(k));return}
      for(const[k]of L){const t=__.isoAt(g,k,ar&&__.isoArom(g),bag.some(x=>/^[ON]$/.test(x[0]))),nb=B.map(x=>x[0]===k?[k,x[1]-1]:x);for(const i of t.A)go(__.isoPut(g,k,'a',i),nb);for(const i of t.B)go(__.isoPut(g,k,'b',i),nb)}};go(__.isoNew(s),bag)}
      if(hit.size!==D.a.length)bad.push([id,'못 닿음',D.a.filter((_,k)=>!hit.has(k))]);n++}return[n,bad.length,bad.slice(0,30)]}""");print('모으기',r);assert not r[1],r
    c=await ev("""()=>[['60000÷1000',60],['0.80×0.90×0.75',.54],['(30÷40)×100',75],['10^(1.3−7.3)',1e-6],['7.6−0.8',6.8],['−log(3.2)',-Math.log10(3.2)],['√(16)+2^3',12],['1.20×10^−4÷(3.00×10^−7)',400],['2(3+4)',14],['3÷',NaN]].filter(([t,v])=>{const x=__.calcV(t);return Number.isNaN(v)?!Number.isNaN(x):!(Math.abs(x-v)<1e-9*Math.max(1,Math.abs(v)))}).map(([t])=>[t,__.calcV(t)])""");print('계산기 어긋남',c);assert not c
    a=await ev("""async()=>{const o={};for(let t=0;t<T.length;t++)for(const q of await __.getQb(t)){if(!['number','choice'].includes(q.t))continue;const k=__.aidOf(__.toQ(t,q));if(k)(o[k]??=[]).push([t,q.id])}return o}""");print({k:len(v) for k,v in a.items()})
    # 모든 문제의 판이 화면 안에 들어오는지
    B=[]
    ids=a['iso']+a['tally']
    for t,i in ids:
      m=await ev("""async([t,i])=>{const o=(await __.getQb(t)).find(x=>x.id===i),q=__.toQ(t,o),k=__.aidOf(q);if(k==='iso'){const D=__.isoOf(q);__.isoPad(q);const st=q.iso;st.got=D.m?[...new Set(D.k)]:D.a.map((_,k)=>k);document.querySelector('.padok').click();__.isoPad(q)}else __.tallyPad(q);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const P=document.querySelector('.aidp').getBoundingClientRect(),w=document.querySelector('.isow'),v=w.querySelector('svg').getBoundingClientRect(),W=w.getBoundingClientRect(),f=document.querySelector('.isof').getBoundingClientRect(),b=document.querySelector('.isob'),bad=[];if(b.scrollHeight>b.clientHeight+1)bad.push('세로 '+(b.scrollHeight-b.clientHeight));if(v.width>W.width+1||v.height>W.height+1)bad.push('그림');if(f.bottom>innerHeight+1)bad.push('단추');for(const x of document.querySelectorAll('.isoc svg')){const a=x.getBoundingClientRect(),c=x.parentNode.getBoundingClientRect();if(a.right>c.right+1||a.bottom>c.bottom+1)bad.push('작은 그림')}for(const e of document.querySelectorAll('.isof button,.isog button'))if(e.scrollWidth>e.clientWidth+1)bad.push('글자 '+e.textContent);document.querySelector('.padok').click();return bad.length?[i,W.height|0,[...new Set(bad)]]:0}""",[t,i])
      if m:B.append(m)
    print('판',len(ids),'어긋남',len(B),B[:20]);assert not B
    # 손으로 눌러 C4H9Cl을 끝까지: 겹치는 것을 알려 주고, 답하면 채점됨
    await ev("""async()=>{const t=2,o=(await __.getQb(t)).find(x=>x.id==='03-73');__.S=__.fresh('review',{title:'x',kind:'drill',queue:[{topic:t,q:__.toQ(t,o)}]});__.load()}""");await pg.wait_for_timeout(500)
    await pg.screenshot(path='/tmp/v51a.png');await pg.click('.aid');await pg.wait_for_timeout(300)
    async def tap(n,w=1500):await pg.locator(f'.spt[data-n="{n}"]').dispatch_event('click',{'bubbles':True}) if 0 else await pg.locator(f'.spt[data-n="{n}"]').first.click();await pg.wait_for_timeout(w)
    await tap(0,200);await pg.screenshot(path='/tmp/v51b.png');await pg.wait_for_timeout(1400);await tap(1);await tap(2,200);t=await ev("document.querySelector('.isom').textContent");print(t);assert '2번과 같은' in t;await pg.wait_for_timeout(1400)
    await pg.locator('.isog button').nth(1).click();await pg.wait_for_timeout(200);await tap(1,200);await tap(0);await tap(1);await pg.screenshot(path='/tmp/v51c.png')
    x=await ev("document.querySelector('.isof .go').textContent");print(x);assert x=='4개로 답하기';await pg.click('.isof .go');await pg.wait_for_timeout(500);assert await ev("__.S.graded.ok");await pg.screenshot(path='/tmp/v51d.png');await pg.click('.isol');await pg.wait_for_timeout(500);await pg.screenshot(path='/tmp/v51e.png')
    assert not pg.errs,pg.errs;print('버전 51 통과');await b.close()
asyncio.run(main())
