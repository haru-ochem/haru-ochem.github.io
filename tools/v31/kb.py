# 자판이 올라와도 그림이 제자리에 있고 입력칸이 자판 위에 보이는지. 자판은 보이는 높이를 줄여 흉내 냄
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
from PIL import Image
FAKE="(()=>{const v=new EventTarget;v.height=innerHeight;v.offsetTop=0;v.scale=1;Object.defineProperty(window,'visualViewport',{value:v,configurable:true});window.__kb=(h,o=0)=>{v.height=innerHeight-h;v.offsetTop=o;v.dispatchEvent(new Event('resize'))}})()"
R="(()=>{const f=e=>{e=document.querySelector(e);if(!e)return null;const r=e.getBoundingClientRect();return[Math.round(r.top),Math.round(r.bottom)]};return{pic:f('.stem .mol svg, .stem .fig svg'),qt:f('.qt'),inp:f('.kbx form'),kbx:f('.kbx')}})()"
async def main():
  async with async_playwright() as p:
    F=[];bad=0;n=0
    for W,H,K in((360,640,280),(360,740,300),(390,844,336),(412,915,340)):
      b,pg=await open_(p,W,H,False,dpr=1);ev=pg.evaluate;await ev(FAKE);await ev("window.visualViewport.addEventListener('resize',()=>__.kbSync())")
      await pg.evaluate(NOL)
      async def one(tag,shot):
        nonlocal bad,n
        await pg.wait_for_timeout(250);a=await ev(R);i='#nmi' if await pg.locator('#nmi').count() else '#num';await ev(f"document.querySelector('{i}').focus()");await ev(f"__kb({K})");await pg.wait_for_timeout(150);c=await ev(R);n+=1
        err=[]
        if a['pic'] and a['pic']!=c['pic']:err.append('그림이 움직임')
        if await ev("(()=>{const t=document.querySelector('.kb>.hintbox:not([hidden])');return!!t&&t.getBoundingClientRect().bottom>document.querySelector('.kbx').getBoundingClientRect().top+2})()"):err.append('도움말이 가림')
        if a['qt']!=c['qt']:err.append('물음이 움직임')
        if c['inp'][1]>H-K+1:err.append('입력칸이 가림')
        if c['pic'] and c['pic'][1]>c['kbx'][0]+2:err.append(f"그림이 입력칸에 가림 {c['pic'][1]-c['kbx'][0]}")
        if err:bad+=1;bad<25 and print(W,H,tag,err,a,c)
        if shot:
          f=f'/tmp/kb{len(F)}.png';await pg.screenshot(path=f);F.append((f,H-K))
        await ev("document.activeElement.blur()");await ev("__kb(0)");await pg.wait_for_timeout(120)
        d=await ev(R)
        if a!=d:bad+=1;bad<25 and print(W,H,tag,'닫은 뒤 달라짐',a,d)
      await ev("(()=>{const G=__.G;G.tip=9;G.ob=1;__.startAt(54,[])})()")
      for k in range(0,23,1 if W==360 and H==640 else 5):
        for j in(0,1):
          if await ev(f"!NMD[{k}][7][{j}*10+3]"):continue
          await ev(f"__.S=null;__.V={{tab:'ex',p:'nm'}};__.nmOne({k},{j}*10+3,2)");await one(f'이름 {k}-{j}',k in(2,21) and j==0)
      # 한 번 틀린 뒤
      await ev("__.S=null;__.nmOne(2,4,2)");await pg.wait_for_timeout(200);await pg.fill('#nmi','butane');await pg.locator('text="확인"').last.click();await one('틀린 뒤',True)
      # 숫자로 답하는 문제: 변형 유형마다 하나
      L=await ev("Object.keys(__.VF)")
      for t in L[::1 if W==360 else 6]:
        ok=await ev("async k=>{const{getVb,VBL,toV,VF,fresh,load,setS}=__;await getVb(VF[k][1]-1);const L=VBL[VF[k][1]-1][k],i=L.findIndex(o=>o.t==='number');if(i<0)return 0;setS(fresh('review',{title:'x',kind:'drill',queue:[toV(k,i,VF[k][1]-1)]}));load();return 1}",t)
        if ok:await one('숫자 '+t,t in('sigpi','ihd','rot'))
      if pg.errs:print(pg.errs)
      await b.close()
    print('본 것',n,'문제',bad)
    J=[(Image.open(f).convert('RGB'),v) for f,v in F][:16];w=max(j.width for j,_ in J)+8;h=max(j.height for j,_ in J)+8;c=Image.new('RGB',(w*8,h*-(-len(J)//8)),(200,205,220))
    for i,(j,v) in enumerate(J):
      j.paste((120,120,125),(0,v,j.width,j.height));c.paste(j,(w*(i%8),h*(i//8)))
    c.save('/tmp/kb.png')
asyncio.run(main())
