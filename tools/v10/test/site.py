import asyncio,http.server,threading,json,sys
from playwright.async_api import async_playwright
R='/home/claude/haru-ochem.github.io'
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=R,**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://localhost:{srv.server_port}/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));pg.on('console',lambda m:m.type=='error' and E.append(m.text))
    async def tap(t):
        l=pg.locator('button:visible',has_text=t).first
        try:await l.click(timeout=4000)
        except Exception as x:print('없는 단추',t,(await pg.inner_text('#app'))[:200].replace('\n',' / '))
        await pg.wait_for_timeout(350)
    T=lambda:pg.inner_text('.mid')
    await pg.goto(U);await pg.wait_for_timeout(900);print('첫 화면:',(await T())[:60].replace('\n',' / '))
    await tap('시작하기');await tap('처음이에요');print('집:',(await T())[:80].replace('\n',' / '))
    await tap('시작');
    for i in range(12):
        if await pg.locator('button:visible',has_text='끝내기').count():break
        await tap('다음')
    await tap('끝내기');print('수업 끝:',(await T())[:80].replace('\n',' / '))
    n=0
    for i in range(60):
        n=(await pg.evaluate("OFFLINE.count()"))
        if n[0]>=n[1]>0:break
        await pg.wait_for_timeout(1000)
    print('받아 둔 자료',n)
    await c.set_offline(True);srv.shutdown();await pg.reload();await pg.wait_for_timeout(1200);print('인터넷 없이:',(await T())[:60].replace('\n',' / '))
    await tap('나');await tap('설정');print('설정:',(await T()).replace('\n',' / ')[:420]);await pg.screenshot(path='/tmp/s/set.png')
    await tap('개발자 모드');await tap('변형 문제');await pg.wait_for_timeout(900);print('변형:',(await T())[:80].replace('\n',' / '))
    await pg.locator('.devb .rng').evaluate("e=>{e.value=5000;e.oninput({target:e});e.onchange({target:e})}");await pg.wait_for_timeout(900);print('5000번:',(await T())[:80].replace('\n',' / '))
    if await pg.locator('.ask button',has_text='입체').count():
        await pg.locator('.ask button',has_text='입체').click();await pg.wait_for_timeout(900);print('입체 캔버스',await pg.locator('.v3s canvas').count());await pg.go_back();await pg.wait_for_timeout(500);print('뒤로 뒤 창',await pg.locator('.sheet').count())
    await tap('목록');await tap('끝내기');print('나온 뒤:',(await T())[:50].replace('\n',' / '),await pg.evaluate("Object.keys(JSON.parse(localStorage['ochem:state']).vr||{}).length"))
    print('오류',E[:6]);await b.close()
asyncio.run(main())
