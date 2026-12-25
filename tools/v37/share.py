# 공유: 첫 화면(보통, 카카오톡 안, 아이폰 X 안)과 나 화면의 공유 줄. 이 저장소의 파일을 그대로 띄워서 봄
import asyncio,io,os,threading,http.server,functools
from playwright.async_api import async_playwright
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{sv.server_port}/'
A='Mozilla/5.0 (Linux; Android 15) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36';I='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();IM=[]
    for ua,W,H in((A,360,640),(A+' KAKAOTALK 11.0',360,640),(I+' Twitter for iPhone',360,640),(A,390,844)):
      c=await b.new_context(viewport={'width':W,'height':H},is_mobile=True,has_touch=True,user_agent=ua);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));await pg.goto(U);await pg.wait_for_timeout(1500)
      IM.append(Image.open(io.BytesIO(await pg.screenshot())));print(ua[-18:],await pg.evaluate("(m=>m.scrollHeight-m.clientHeight)(document.querySelector('.mid'))"),[await x.inner_text() for x in await pg.locator('.nav button').all()])
      if 'KAKAO' in ua or 'Twitter' in ua:continue
      await pg.locator('.nav button').first.click();await pg.locator('button:has-text("처음이에요")').click();await pg.wait_for_timeout(400);await pg.locator('button:has-text("추천")').first.click();await pg.wait_for_timeout(500);await pg.locator('nav.foot button').last.click();await pg.wait_for_timeout(400)
      print('나',await pg.evaluate("(m=>m.scrollHeight-m.clientHeight)(document.querySelector('.mid'))"));await pg.evaluate("navigator.share=d=>{window.D=d;return Promise.resolve()}");await pg.locator('button:has-text("친구에게 공유")').click();await pg.wait_for_timeout(200);print(await pg.evaluate('window.D'),E);IM.append(Image.open(io.BytesIO(await pg.screenshot())))
    Z=Image.new('RGB',(sum(x.width+8 for x in IM),844),'#888');x=0
    for i in IM:Z.paste(i,(x,0));x+=i.width+8
    Z.save('/tmp/sh.png')
asyncio.run(main())
