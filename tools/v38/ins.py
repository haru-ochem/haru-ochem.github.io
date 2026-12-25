# 링크로 들어온 첫 화면의 설치 단추: 안드로이드, 아이폰, 카카오톡 안, 그리고 앱으로 열었을 때
import sys;sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../v15'));sys.argv=['x']
from h8 import *
from PIL import Image
import io
UA={'and':None,'ipIn':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 KAKAOTALK 11.0','ip':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1','aIn':'Mozilla/5.0 (Linux; Android 15; SM-S921N) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/130.0 Mobile Safari/537.36 KAKAOTALK 11.0'}
import http.server,threading,functools
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8931),functools.partial(H,directory=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../..')));threading.Thread(target=sv.serve_forever,daemon=True).start()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();IM=[]
    for W,HH in((390,844),(360,640)):
     for k,ua in UA.items():
      c=await b.new_context(viewport={'width':W,'height':HH},user_agent=ua or UA['aIn'].replace(' KAKAOTALK 11.0','').replace('Version/4.0 ',''),has_touch=True,is_mobile=True)
      pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));await pg.goto('http://127.0.0.1:8931/');await pg.wait_for_timeout(1500)
      IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').resize((W,HH)));T=await pg.evaluate("[...document.querySelectorAll('#app button')].map(b=>b.textContent)")
      print(W,k,T,E);assert not E and T[-1]=={'and':'앱으로 설치','ip':'앱으로 설치','ipIn':'Safari로 열기','aIn':'Chrome으로 열기'}[k]
      if k=='and':
        await pg.evaluate("(()=>{const e=new Event('beforeinstallprompt');e.prompt=()=>{window.PR=1;return Promise.resolve({outcome:'accepted'})};e.userChoice=new Promise(r=>setTimeout(()=>r({outcome:'accepted'}),300));dispatchEvent(e)})()");await pg.wait_for_timeout(400)
        IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').resize((W,HH)));await pg.locator('#app .nav .go').first.click();await pg.wait_for_timeout(900);print('누름',await pg.evaluate("window.PR"));IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').resize((W,HH)))
        await pg.evaluate("dispatchEvent(new Event('appinstalled'))");await pg.wait_for_timeout(500);IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').resize((W,HH)))
      if k in('ip','and'):
        t=[x for x in T if '홈 화면' in x or '설치' in x]
        if k=='ip' and t:await pg.locator('#app .nav .go').first.click();await pg.wait_for_timeout(500);IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').resize((W,HH)))
    n=len(IM);Z=Image.new('RGB',(n//2*398,852*2));[Z.paste(x,(i%(n//2)*398,i//(n//2)*852)) for i,x in enumerate(IM)];Z.save('/tmp/ins.png')
    # 앱으로 처음 열었을 때(standalone): 설치 화면을 건너뛰고 다음으로
    c=await b.new_context(viewport={'width':390,'height':844});await c.add_init_script("const m=matchMedia;window.matchMedia=q=>/standalone/.test(q)?{matches:true,addEventListener(){},addListener(){}}:m(q)");pg=await c.new_page();await pg.goto('http://127.0.0.1:8931/');await pg.wait_for_timeout(1500);t=await pg.evaluate("document.querySelector('#app').textContent");print('앱으로 열기',t[:60]);assert '배워 본 적이' in t
asyncio.run(main())
