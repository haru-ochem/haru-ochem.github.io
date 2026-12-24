from h8 import *
async def main():
  async with async_playwright() as p:
    b,pg=await open_(p,390,844,dpr=1.6);f=[]
    async def shot(n):
      await pg.wait_for_timeout(250);await pg.screenshot(path=f'/tmp/s/w{len(f)}.png');f.append(f'/tmp/s/w{len(f)}.png')
    async def tap(t):
      ok=await pg.evaluate("t=>{const b=[...document.querySelectorAll('button')].reverse().find(b=>!b.disabled&&b.textContent.trim().startsWith(t));if(b)b.click();return!!b}",t);await pg.wait_for_timeout(350);
      if(not ok):print('없는 단추',t,await pg.evaluate("[document.querySelector('.mid').innerText.slice(0,200),__.S&&__.S.stage]"))
    wrong="(()=>{const q=__.S.q;if(q.options)__.grade(q.options.findIndex(o=>!o.ok));else __.grade(-1)})()";right="(()=>{const q=__.S.q;if(q.options)__.grade(q.options.findIndex(o=>o.ok));else if(q.type==='number')__.grade(q.answer);else __.grade([],1)})()"
    await pg.evaluate("__.G.topic=20;__.G.ob=1;__.G.tip=9;for(let i=0;i<20;i++)__.G.done[i]='0'")
    await pg.evaluate("__.climb(13)");await pg.wait_for_timeout(600);await shot(1);await pg.evaluate(wrong);await shot(2)
    n0=await pg.evaluate("[__.S.i,__.S.queue.length,__.S.q.question]");await tap('변형 4개');await shot(3);print('변형',await pg.evaluate("[__.S.kind,__.S.queue.map(x=>x.q.vk+':'+x.q.type+':'+x.q.question.slice(0,40))]"))
    for i in range(4):
      await pg.evaluate(right if i!=1 else wrong);await pg.wait_for_timeout(200);await tap('결과 보기' if i==3 else '다음 문제')
    await shot(4);await tap('4개 더');await shot(5);await pg.evaluate("__.leave()");await shot(6);print('돌아옴',await pg.evaluate("[__.S&&__.S.kind,__.S&&__.S.q&&__.S.q.question]"),n0)
    await tap('다음 문제');print('다음',await pg.evaluate("[__.S.i,__.S.q.vk||'은행']"));await pg.evaluate("__.leave()");await pg.wait_for_timeout(200)
    print('vr',await pg.evaluate("JSON.stringify(__.G.vr)"))
    # 수업에서 틀리면 변형
    await pg.evaluate("__.S=null;__.lesson(13,1);__.toChecks()");await pg.wait_for_timeout(1500);L=await pg.evaluate("[__.S.stage,__.S.queue?.length]");print('수업',L);await shot(7)
    for i in range(16):
      st=await pg.evaluate("[__.S?.stage,__.S?.i,__.S?.queue?.length,__.S?.q?.vk||'',!!__.S?.slot?.re]")
      if st[0]!='quiz':break
      print(st);await pg.evaluate(wrong if i<2 else right);await pg.wait_for_timeout(150);await tap('다음 문제') if await pg.evaluate("[...document.querySelectorAll('button')].some(b=>b.textContent==='다음 문제')") else await tap('수업 끝내기')
    await shot(8)
    # 숫자 음수
    await pg.evaluate("__.S=null;__.famRun(Object.keys(VF).find(k=>k==='fc'),5)");await pg.wait_for_timeout(500)
    for i in range(10):
      if await pg.evaluate("__.S.q.type==='number'&&__.S.q.answer<0"):break
      await pg.evaluate("__.S.i++;__.load()")
    await pg.evaluate("document.querySelector('.pm')?.click()");await pg.fill('input','-1') if await pg.query_selector('.mid input') else 0;await shot(9);await tap('확인');await shot(10)
    print(pg.errs[:5]);await b.close();import os;os.system('python3 /home/claude/test/sheet.py /tmp/o.png '+' '.join(f))
asyncio.run(main())
