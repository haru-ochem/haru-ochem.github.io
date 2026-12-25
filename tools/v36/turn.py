# 정답 그림 돌리기와 뒤집기: 단추, 끌기, 입체가 있는 분자, 한 장 맞춰 보기
import sys,os;R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W,H=int(sys.argv[1]),int(sys.argv[2]);sys.path.insert(0,R+'/tools/v15');sys.argv=['x']
from h8 import *
from PIL import Image
import io
async def main():
  async with async_playwright() as p:
    IM=[];b,pg=await open_(p,W,H,dpr=1);ev=pg.evaluate;pg.set_default_timeout(3000)
    async def s():
      await pg.wait_for_timeout(300);IM.append(Image.open(io.BytesIO(await pg.screenshot())));c=await ev(CHK);c and print(len(IM),c)
    await ev("(()=>{__.G.ob=1;__.startAt(54,[]);__.G.paper=true;__.S=null;__.V={tab:'ex',p:'nm'};__.nmGo('그리기',[[1,12,1],[6,3,1]],{k:1,b:1,j:0})})()")
    while await ev("!!__.V.lr"):await pg.locator('.lrn .go').click();await pg.wait_for_timeout(80)
    n=await ev("(__.S.q.target.match(/C/g)||[]).length");await pg.locator(f'.nav button:has-text("{n}개")').click();await s()
    T=lambda:ev("JSON.stringify(__.S.q.tn)")
    for t in('돌리기','돌리기','좌우','상하'):await pg.locator(f'.trb button:has-text("{t}")').click();await pg.wait_for_timeout(280);print(t,await T());await s()
    r=await pg.locator('.trm').bounding_box();cx,cy=r['x']+r['width']/2,r['y']+r['height']/2;a=json.loads(await T())['0']['r'];await pg.mouse.move(cx+60,cy);await pg.mouse.down();await pg.mouse.move(cx+42,cy+42,steps=5);await pg.mouse.move(cx,cy+60,steps=5);await pg.mouse.up();print('90도 끌기',round(json.loads(await T())['0']['r']-a));await s()
    # 뒤집어도 같은 분자인지: 쐐기가 있는 그림을 돌리고 뒤집은 뒤 원자 배치로 R/S 부호를 다시 셈
    print('입체 보존',await ev("""(()=>{let n=0,bad=0;for(const k in XY){if(!/\\d[\\^v]\\d/.test(XY[k])||k.includes('.'))continue;const sg=t=>{const g=graph(k);t&&turnG(g,t);const o=[];g.P.forEach((p,i)=>{const N=g.E.filter(e=>e.a===i||e.b===i),w=N.find(e=>e.w&&e.a===i);if(!w||N.length<3)return;const L=N.map(e=>e.a===i?e.b:e.a).sort((a,b)=>a-b).slice(0,3).map(j=>[g.P[j].x-p.x,g.P[j].y-p.y]);const wi=w.b;const z=(w.w==='^'?1:-1),ids=N.map(e=>e.a===i?e.b:e.a).sort((a,b)=>a-b).slice(0,3),V=ids.map((j,m)=>[...L[m],j===wi?z*20:0]);const[a,b,c]=V;if(!ids.includes(wi))return;{const D=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);o.push(Math.abs(D)<1e-6?0:Math.sign(D))}});return o.join()};const a=sg();for(const t of[{r:77},{r:0,m:true},{r:210,m:true}]){n++;if(sg(t)!==a)bad++}if(n>6000)break}return[n,bad]})()"""))
    await ev("__.step?.()");await ev("(()=>{__.S=null;__.ppGo(1,0)})()")
    while await ev("!!__.V.lr"):await pg.locator('.lrn .go').click();await pg.wait_for_timeout(80)
    await pg.locator('button:has-text("정답과 맞춰 보기")').click();await pg.locator('.trl').nth(1).click();await s();await pg.locator('.trb button').first.click();await pg.wait_for_timeout(300);await pg.locator('.ppr .segc').nth(1).locator('button').nth(1).click();await s();await pg.locator('.trl').nth(1).click();await s()
    # 다른 정답이 함께 있는 문제와 출발 물질이 있는 문제
    for t,c in((0,'alt'),(0,'start')):
      await ev("async()=>{for(let t=0;t<55;t++)await new Promise(r=>{if(window.QBD?.[t])return r();const e=document.createElement('script');e.src=`qb/${t+1}.js`;e.onload=r;document.head.append(e)})}")
      ok=await ev("c=>{for(let t=15;t<55;t++)for(const o of window.QBD[t]){if(o.t!=='draw')continue;const u=__.toQ(t,o);if(c==='alt'?u.alt?.length:c==='start'?u.start:/@/.test(u.target)){__.setS(__.fresh('review',{title:'그리기',kind:'drill',act:'draw',queue:[{topic:t,q:{...u,step:2}}]}));__.load();__.S.q.pp=1;__.render();return o.id}}return 0}",c);print(c,ok);await s()
    print(pg.errs);Z=Image.new('RGB',(len(IM)*(W+8),H),'#888');[Z.paste(x,(i*(W+8),0)) for i,x in enumerate(IM)];Z.save(f'/tmp/t{W}.png')
asyncio.run(main())
