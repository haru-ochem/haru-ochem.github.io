# 고장 난 새 버전이 올라갔을 때 폰이 스스로 앞 버전으로 돌아가는지. 지금 앱을 앞 버전으로, app.js를 망가뜨린 것을 새 버전으로 흉내 냄
import asyncio,os,threading,http.server,functools,sys,urllib.parse
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));NEW=[0];V=open(R+'/version.json').read().strip().split(':')[1].rstrip('}')
def alt(f):
  t=open(R+'/'+f).read();v=str(int(V)+1)
  if f=='app.js':t="throw new Error('고장');"
  t=t.replace(f"ochem-v{V}'",f"ochem-v{v}'").replace(f'window.VER={V};',f'window.VER={v};').replace(f'"v":{V}',f'"v":{v}')
  if f=='index.html':t=__import__('re').sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',t)
  return t
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a):pass
  def do_GET(s):
    f=urllib.parse.unquote(s.path.split('?')[0]).lstrip('/') or 'index.html'
    if NEW[0] and f in('app.js','sw.js','index.html','version.json'):
      t=alt(f)
      # sw.js가 파일마다 내용 표식을 보므로, 바꾼 파일의 표식도 새로 적어 줌
      if f=='sw.js':
        import re,hashlib
        for g in ('app.js','index.html'):t=re.sub('"'+re.escape('./' if g=='index.html' else g)+r'": "\w{16}"','"%s": "%s"'%('./' if g=='index.html' else g,hashlib.sha256(alt(g).encode()).hexdigest()[:16]),t)
      b=t.encode();s.send_response(200);s.send_header('Content-Type',{'l':'text/html','s':'text/javascript','n':'application/json'}[f[-1]]);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
    super().do_GET()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{sv.server_port}/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});pg=await c.new_page()
    see=lambda:pg.evaluate("[window.VER,document.querySelectorAll('#app button').length]")
    await pg.goto(U);await pg.evaluate("navigator.serviceWorker.ready.then(()=>new Promise(r=>setTimeout(r,2500)))");await pg.reload();await pg.wait_for_timeout(1500);a=await see();print('앞 버전',a)
    NEW[0]=1;await pg.reload();await pg.wait_for_timeout(5000);L=[]
    for i in range(6):
      try:await pg.goto(U)
      except Exception:pass
      await pg.wait_for_timeout(2500);x=await see();L.append(x)
      if x[0]==a[0] and x[1]:break
    print('고장 난 버전을 받은 뒤',L);ok=any(x[1]==0 for x in L) and L[-1][0]==a[0] and L[-1][1]>0;print('스스로 돌아감' if ok else '돌아가지 못함');sys.exit(not ok)
asyncio.run(main())
