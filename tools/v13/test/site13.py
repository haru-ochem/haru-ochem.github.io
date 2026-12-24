# 만들어 올릴 사이트를 처음 쓰는 사람처럼 손으로 눌러 봄: site13.py [주소]
import asyncio,http.server,threading,sys
from playwright.async_api import async_playwright
R='/home/claude/haru-ochem.github.io'
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=R,**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://localhost:{srv.server_port}/'
def ok(c,*m):print('ok  ' if c else 'BAD ',*[str(x).replace('\n',' / ')[:150] for x in m])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));pg.on('console',lambda m:m.type=='error' and E.append(m.text))
    T=lambda:pg.inner_text('#app');W=pg.wait_for_timeout;has=lambda t:pg.locator('button:visible',has_text=t).count()
    async def tap(t):
        try:await pg.locator('button:visible',has_text=t).last.tap(timeout=4000)
        except Exception:ok(0,'없는 단추',t,await T())
        await W(380)
    async def opt(right=True):  # 보기를 진짜로 누름: 틀리면 풀이가 뜸
        n=await pg.locator('.opts button').count();await pg.locator('.opts button').nth(0 if right else n-1).tap();await W(500)
    await pg.goto(U);await W(900);ok('유기화학1' in await T(),'첫 화면');await tap('시작하기');await tap('처음이에요');ok(await has('수업 시작'),'오늘 화면')
    lessons=0;checks=0
    for L in range(4):
        await tap('수업 시작') if L==0 else await tap('다음:')
        for i in range(60):
            t=await T()
            if await pg.locator('.tri').count():break
            if await pg.locator('.quiz').count():
                if await pg.locator('.quiz .res').count():checks+=1;await pg.locator('.res .go').last.tap();await W(380);continue
                await opt();continue
            if await pg.locator('.card .opts button:not([aria-disabled])').count() and await pg.locator('.card .nav .alt:not(.pv0)').count() and not await pg.locator('.card .nav .go').count():await pg.locator('.card .opts button').first.tap();await W(500)
            await pg.locator('.nav button').last.tap();await W(350)
        ok(await pg.locator('.tri').count(),'수업 끝',(await T())[:90]);lessons+=1
    print('    확인 문제',checks)
    await tap('그만하기');ok('수업 시작' in await T(),'오늘로 돌아옴',await T())
    # 연습 → 외우기 등: 준비 과정만 한 사람에게 어떻게 보이나
    await pg.locator('nav.foot button').nth(2).tap();await W(400);print('    연습:',(await T()).replace('\n',' / ')[:200])
    await pg.locator('nav.foot button').nth(1).tap();await W(400);print('    단원:',(await T()).replace('\n',' / ')[:200])
    # 1단원으로 가서 문제: 톡 누르면 번역, 꾹 누르면 낱말
    await pg.evaluate("0");await pg.locator('nav.foot button').nth(3).tap();await W(400);await pg.fill('input[type=search]','공명');await W(400);ok(await pg.locator('.item').count()>1,'찾기',await pg.locator('.item').first.inner_text());await pg.fill('input[type=search]','');
    await pg.locator('nav.foot button').nth(0).tap();await W(300);await pg.locator('.bar button').last.tap();await W(400);ok('공부 기록' in await T(),'공부 기록');await pg.locator('.bar button').last.tap();await W(400);ok('업데이트' in await T(),'설정',await T())
    n=[0,1]
    for i in range(60):
        n=await pg.evaluate("OFFLINE.count()")
        if n[0]>=n[1]>0:break
        await W(1000)
    ok(n[0]==n[1],'받아 둔 자료',n);await c.set_offline(True);await pg.reload();await W(1200);ok(await has('수업 시작'),'인터넷 없이 열림')
    await pg.locator('.bar button').last.tap();await W(300);await pg.locator('.bar button').last.tap();await W(300);await tap('개발자 모드');await tap('문제은행 전부');await W(900);await pg.locator('.devb .rng').evaluate("e=>{e.value=400;e.oninput({target:e});e.onchange({target:e})}");await W(900)
    q=pg.locator('.qt');en=await q.inner_text();bx=await q.bounding_box();await pg.touchscreen.tap(bx['x']+bx['width']/2,bx['y']+12);await W(300);ko=await q.inner_text();ok(any('가'<=x<='힣' for x in ko) and ko!=en,'톡 누르면 번역',en,'→',ko)
    await pg.touchscreen.tap(bx['x']+bx['width']/2,bx['y']+12);await W(300);ok(await q.inner_text()==en,'다시 누르면 영어')
    w=pg.locator('.qt .tw').first;wb=await w.bounding_box();cd=await c.new_cdp_session(pg);P=[{'x':wb['x']+wb['width']/2,'y':wb['y']+wb['height']/2}]
    await cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':P});await W(700);await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await W(300);ok(await pg.locator('.popm').count()==1 and await q.inner_text()==en,'꾹 누르면 낱말 뜻',await pg.locator('.popm').inner_text() if await pg.locator('.popm').count() else '')
    await pg.touchscreen.tap(195,60);await W(300);await opt();ok(await pg.locator('.res').count()==1,'채점',await pg.locator('.res').inner_text())
    await pg.locator('.vrow .link').tap() if await pg.locator('.vrow .link').count() else None;await W(500);print('    풀이 창',await pg.locator('.sheet').count());await pg.go_back();await W(400);ok(await pg.locator('.sheet').count()==0 and await pg.locator('.quiz').count()==1,'뒤로 가면 창만 닫힘')
    ok(not E,'오류',E[:4]);await b.close()
asyncio.run(main())
