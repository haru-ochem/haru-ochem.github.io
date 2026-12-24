# 진짜 크롬 창에서 뒤로 가기(Alt+왼쪽)를 눌러 봄. 화면 없이 돌리려면 xvfb-run으로. 쓰기: back.py 사이트폴더
import asyncio,http.server,threading,sys,os
from playwright.async_api import async_playwright
from Xlib import X,display,XK
from Xlib.ext import xtest
R=sys.argv[1];XX=';for(const[k,g,w]of[["G",()=>G,x=>G=x],["S",()=>S,x=>S=x],["V",()=>V,x=>V=x]])Object.defineProperty(window,k,{get:g,set:w,configurable:true});Object.assign(window,{render,save});'
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=R,**k)
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path.startswith('/app.js'):
            d=open(R+'/app.js').read().rstrip();d=(d[:-1]+XX+'}').encode();s.send_response(200);s.send_header('content-type','text/javascript');s.end_headers();s.wfile.write(d)
        elif s.path.startswith('/sw.js'):s.send_error(404)
        elif s.path.startswith('/start'):s.send_response(200);s.send_header('content-type','text/html');s.end_headers();s.wfile.write(b'<title>OUT</title><a href=/ id=a style="font-size:60px">go</a>')
        else:super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
D=display.Display()
def back():
    def f(w):
        try:
            for c in w.query_tree().children:
                a=c.get_attributes()
                if a.map_state==X.IsViewable and c.get_geometry().width>300:c.set_input_focus(X.RevertToParent,X.CurrentTime);D.sync();return
        except Exception:pass
    f(D.screen().root);k=lambda s:D.keysym_to_keycode(XK.string_to_keysym(s))
    for t,c in((X.KeyPress,'Alt_L'),(X.KeyPress,'Left'),(X.KeyRelease,'Left'),(X.KeyRelease,'Alt_L')):xtest.fake_input(D,t,k(c));D.sync()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(headless=False,args=['--window-size=600,900']);c=await b.new_context(viewport=None);pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
    where=lambda:pg.evaluate("document.title==='OUT'?'나감':window.S?'S:'+S.stage+(S.pg!=null?S.pg:'')+(S.i!=null&&S.stage==='tq'?S.i:''):JSON.stringify(V)")
    async def bk(n=1):
        r=[]
        for _ in range(n):back();await pg.wait_for_timeout(700);r.append(await where()+(' [한 번 더]' if await pg.evaluate("(document.querySelector('#note')||{}).hidden===false") else ''))
        return r
    async def start():
        await pg.goto(U+'start');await pg.click('#a');await pg.wait_for_timeout(1500);await pg.evaluate("G.ob='2026-12-24';G.goal=20;G.tip=9;G.topic=3;G.skipPre=1;for(let i=0;i<3;i++)G.done[i]='2026-12-20';S=null;V={tab:'home'};render()");await pg.wait_for_timeout(300)
    T=lambda t:pg.locator(f'text="{t}"').first.click()
    async def go(name,taps,n):
        await start()
        for t in taps:
            if t.startswith('#'):await pg.locator(t[1:]).first.click()
            else:await T(t)
            await pg.wait_for_timeout(450)
        a=await where();print(name,'|',a,'→',' → '.join(await bk(n)))
    await go('탭 하나',['자료'],3)
    await go('표 셋째 화면',['자료','#.hub .item:nth-child(1)','#.list .item:nth-child(5)'],5)
    await go('표 외우기 중',['자료','#.hub .item:nth-child(1)','#.list .item:nth-child(5)','#.stkb .go'],6)
    await go('나 → 기록과 앱',['나','기록과 앱'],4)
    await go('문제 → 전공책 → 장',['문제','전공책 문제','#.list .item:nth-child(1)'],5)
    await go('나 → 부별 진도 → 단원',['나','자세한 기록','#.pbars button:nth-child(2)'],5)
    await start();await pg.locator('.herob button').click();await pg.wait_for_timeout(500);print('수업',await where(),'→',' → '.join(await bk(3)))
    print('오류',er);await b.close()
asyncio.run(main())
