# 예전에 보낸 공유 주소(뒤에 아무것도 없는 것)로, 옛 버전이 남은 폰이 들어왔을 때. 쓰기: old.py <옛 버전 폴더>...
import asyncio,os,sys,threading,http.server,urllib.parse
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));V=int(open(R+'/version.json').read().split(':')[1].strip(' }\n'));D=[R]
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a):pass
  def translate_path(s,p):return D[0]+'/'+(urllib.parse.unquote(p.split('?')[0]).lstrip('/') or 'index.html')
  def end_headers(s):s.send_header('Cache-Control','max-age=600');super().end_headers()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{sv.server_port}/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();bad=0
    for d in sys.argv[1:]:
      for touch in(0,1):
        D[0]=d;c=await b.new_context(viewport={'width':390,'height':844});pg=await c.new_page();await pg.goto(U);await pg.evaluate("navigator.serviceWorker.ready.then(()=>new Promise(r=>setTimeout(r,2500)))");o=await pg.evaluate("VER")
        D[0]=R;await pg.goto(U);
        if touch:
          try:await pg.locator('.nav button').first.click(timeout=1500);
          except Exception:pass
        await pg.wait_for_timeout(9000);n=await pg.evaluate("[VER,document.querySelectorAll('#app button').length]");print(o,'→',n,'만진 뒤' if touch else '');bad+=n[0]!=V or not n[1];await c.close()
    sys.exit(bool(bad))
asyncio.run(main())
