# 아무 데나 눌러 보기: python3 monkey.py 씨앗 걸음수 시작단원 너비 높이
import sys;A=[int(x) for x in sys.argv[1:]];sys.argv=['x']
from h8 import *
import random
async def main():
  seed,N,start,W,H=A;R=random.Random(seed)
  async with async_playwright() as p:
    b,pg=await open_(p,W,H,seed%2==1,dpr=1);ev=pg.evaluate;bad=0;log=[];seen={}
    pg.on('dialog',lambda d:asyncio.ensure_future(d.dismiss()))
    await ev("t=>{const G=__.G;G.goal=20;__.startAt(t,t>4?[3]:[]);G.tip=R=9;}".replace('R=',''),start)
    for n in range(N):
      try:
        await ev("()=>{for(const a of document.querySelectorAll('a[href]'))a.removeAttribute('href');window.open=()=>null}")
        x=R.random()
        if x<.04:await ev("__.goBack()");act='뒤로'
        elif x<.06:await ev("__.V.tab");await pg.set_viewport_size({'width':W,'height':H-260});await pg.wait_for_timeout(40);await pg.set_viewport_size({'width':W,'height':H});act='자판'
        else:
          L=await ev("""()=>[...document.querySelectorAll('button,[role=button],input,textarea,.qt')].filter(e=>{if(e.disabled||e.closest('[inert]')||e.type==='file')return false;const q=e.getBoundingClientRect();if(q.width<4||q.height<4||q.bottom<0||q.top>innerHeight)return false;const x=q.x+q.width/2,y=q.y+q.height/2,t=document.elementFromPoint(x,y);return t&&(e===t||e.contains(t)||t.contains(e))&&!/지우기|처음부터|개발자|예 지|내려받|복사|공유|알림|캘린더|발음/.test((e.textContent||'')+(e.getAttribute('aria-label')||''))}).map(e=>{const q=e.getBoundingClientRect();return[q.x+q.width/2,q.y+q.height/2,e.tagName,(e.textContent||e.getAttribute('aria-label')||'').slice(0,24)]})""")
          if not L:
            await pg.wait_for_timeout(500);st=await ev("[__.S&&__.S.stage,JSON.stringify(__.V),document.querySelector('#app').innerText.slice(0,80)]")
            seen['빈']=seen.get('빈',0)+1
            if seen['빈']<6:print('누를 것 없음',n,st,log[-3:],flush=True)
            continue
          c=R.choice(L);act=c[3]
          if c[2] in('INPUT','TEXTAREA'):
            await pg.mouse.click(c[0],c[1]);await pg.keyboard.type(R.choice(['3','-1','abc','SN2','109.5','가나다']));
            if R.random()<.7:await pg.keyboard.press('Enter')
          elif R.random()<.08:
            await pg.mouse.move(c[0],c[1]);await pg.mouse.down();await pg.mouse.move(c[0]+R.randint(-90,90),c[1]+R.randint(-60,60),steps=4);await pg.mouse.up();act='끌기 '+act
          elif R.random()<.05:
            await pg.mouse.move(c[0],c[1]);await pg.mouse.down();await pg.wait_for_timeout(500);await pg.mouse.up();act='꾹 '+act
          else:
            await pg.mouse.click(c[0],c[1])
            if R.random()<.1:await pg.mouse.click(c[0],c[1])
        log.append(act);await pg.wait_for_timeout(25)
        tx=await ev("document.querySelector('#app').innerText")
        if '열지 못했어요' in tx or pg.errs:
          print('오류',n,log[-5:],await ev("[__.S&&__.S.stage,__.S&&__.S.kind,JSON.stringify(__.V)]"),pg.errs[:2],flush=True);pg.errs.clear();bad+=1
          await ev("__.S=null;__.V={tab:'home'};__.render()")
        r=await ev("""()=>{const a=document.querySelector('#app'),m=a.querySelector('.mid');if(!m)return null;const o={};if(m.scrollWidth-m.clientWidth>1)o.x=m.scrollWidth-m.clientWidth;if(document.documentElement.scrollHeight>innerHeight+1)o.doc=1;if(/undefined|NaN(?![H₃3₂])|\\[object|null/.test(a.innerText))o.t=a.innerText.match(/.{0,20}(undefined|NaN(?![H₃3₂])|\\[object|null).{0,20}/)[0];return Object.keys(o).length?o:null}""")
        if r:
          k=str(r)+str(await ev("[__.S&&__.S.stage,JSON.stringify(__.V)]"))
          if k not in seen:seen[k]=1;print('모양',n,log[-3:],k[:300],flush=True)
      except Exception as e:print('실패',n,str(e)[:200],log[-3:],flush=True);await pg.wait_for_timeout(300)
    st=await ev("({done:Object.keys(__.G.done).length,les:Object.keys(__.G.les).length,q:Object.values(__.G.days)})");print('끝',seed,N,'오류',bad,json.dumps(st)[:300]);await b.close()
asyncio.run(main())
