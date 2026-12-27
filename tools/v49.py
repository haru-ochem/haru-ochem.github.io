# 버전 49 검사: 풀이의 용어를 누르면 뜻이 뜨는지, ^가 그대로 보이지 않는지, 용어와 이름이 한결같은지
import sys,os,subprocess;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.environ.setdefault('OCHEM_APP',R);sys.path.insert(0,R+'/tools/v15');W,H=360,640;OUT=sys.argv[1] if len(sys.argv)>1 else None;sys.argv=['x']
from h8 import *
async def main():
  for t in('terms.py','names.py'):assert subprocess.run([sys.executable,R+'/tools/'+t,os.environ['OCHEM_APP']]).returncode==0,t
  async with async_playwright() as p:
    b,pg=await open_(p,W,H);ev=pg.evaluate
    n=await ev("""async()=>{const bad=[];let n=0;for(let t=0;t<55;t++)for(const o of await __.getQb(t)){for(const x of[o.q,o.ko,...(o.e||[]),...(o.o||[]).flat()])if(typeof x==='string'&&/\\^/.test(x)){n++;const e=document.createElement('p');richC(e,x);if(e.textContent.includes('^'))bad.push([o.id,x.slice(0,60),e.textContent.slice(0,60)])}}return[n,bad]}""");print('지수',n[0],n[1][:20]);assert not n[1]
    # 문제를 틀리고 풀이의 용어를 눌러 봄
    r=await ev("""async()=>{const L=(await __.getQb(13)).find(o=>o.id==='14-67');__.G.ob=1;__.startAt(20,[]);__.S=__.fresh('review',{title:'x',kind:'drill',queue:[{topic:13,q:{...__.toQ(13,L),step:0}}]});__.load();return 1}""");await pg.wait_for_timeout(300)
    await pg.locator('.opts button').first.click();await pg.wait_for_timeout(400);await pg.locator('button:has-text("자세한 풀이")').click();await pg.wait_for_timeout(600)
    k=pg.locator('.cm.tm:visible');c=await k.count();assert c,'용어 없음';await k.first.click();await pg.wait_for_timeout(350);q=await ev("(()=>{const p=document.querySelector('.pop').getBoundingClientRect();return[document.querySelector('.pop').innerText,p.left>=0&&p.right<=innerWidth&&p.top>=0&&p.bottom<=innerHeight]})()");print('용어',c,q);assert q[1]
    if OUT:await pg.screenshot(path=OUT)
    assert not pg.errs,pg.errs;await b.close()
asyncio.run(main())
