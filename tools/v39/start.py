# 켜자마자 지난번 오늘 화면이 보이는지, 새 버전 띠와 바뀐 뒤의 알림, 꺼져 있을 때의 업데이트 알림
import asyncio,os,threading,http.server,functools,io,urllib.parse
from playwright.async_api import async_playwright
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));NEW=[0];SLOW=[0];V=open(R+'/version.json').read().split(':')[1].strip(' }\n')
def alt(f):
  v=str(int(V)+1);t=open(R+'/'+f).read().replace(f"ochem-v{V}'",f"ochem-v{v}'").replace(f'window.VER={V};',f'window.VER={v};').replace(f'"v":{V}',f'"v":{v}').replace(f's.v!=={V})',f's.v!=={v})')
  if f=='index.html':t=__import__('re').sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',t)
  return t
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a):pass
  def do_GET(s):
    f=urllib.parse.unquote(s.path.split('?')[0]).lstrip('/') or 'index.html'
    if NEW[0] and f in('sw.js','index.html','version.json'):
      t=alt(f)
      # sw.js가 파일마다 내용 표식을 보므로, 바꾼 파일의 표식도 새로 적어 줌
      if f=='sw.js':
        import re,hashlib
        for g in ('index.html',):t=re.sub('"'+re.escape('./' if g=='index.html' else g)+r'": "\w{16}"','"%s": "%s"'%('./' if g=='index.html' else g,hashlib.sha256(alt(g).encode()).hexdigest()[:16]),t)
      b=t.encode();s.send_response(200);s.send_header('Content-Type',{'l':'text/html','s':'text/javascript','n':'application/json'}[f[-1]]);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
    if SLOW[0] and f[:3] in('qb/','vb/','s3/','pp/'):__import__('time').sleep(.4)
    super().do_GET()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{sv.server_port}/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();IM=[]
    for W,HH in((390,844),(360,640)):
      # 서비스 워커 없이 app.js를 늦춰, 준비되기 전에 무엇이 보이는지
      c=await b.new_context(viewport={'width':W,'height':HH},service_workers='block',is_mobile=True,has_touch=True);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));shot=lambda:pg.screenshot()
      async def s():IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').resize((W,HH)))
      await pg.goto(U);await pg.locator('.nav button').first.click();await pg.locator('button:has-text("처음이에요")').click();await pg.wait_for_timeout(300);assert not await pg.evaluate("localStorage.getItem('ochem-snap')");await pg.locator('button:has-text("추천")').first.click();await pg.wait_for_timeout(1600)
      if await pg.evaluate("document.querySelectorAll('nav.foot button').length")<5:await pg.keyboard.press('Escape');await pg.wait_for_timeout(1600)
      await s();a=await pg.evaluate("document.querySelector('#app').innerText")
      async def slow(r):await asyncio.sleep(1.2);await r.continue_()
      await pg.route('**/app.js',slow);await pg.goto(U,wait_until='commit');await pg.wait_for_timeout(700);r=await pg.evaluate("[window.SNAP,document.querySelector('#app').innerText,document.querySelector('#app').inert]");await s();print('준비되기 전',r[0],r[1]==a,r[2]);assert r[0]==1 and r[1]==a and r[2]
      await pg.wait_for_timeout(2200);r=await pg.evaluate("[window.SNAP,document.querySelector('#app').inert]");assert r==[0,False],r
      await pg.locator('nav.foot button').nth(1).click();await pg.wait_for_timeout(300);await pg.evaluate("ONNEW()");await pg.wait_for_timeout(300);await s();assert await pg.locator('.upd button').count()==1;assert not E,E
    b2=await p.chromium.launch(headless=False);c=await b2.new_context(viewport={'width':390,'height':844});await c.grant_permissions(['notifications'],origin=U.rstrip('/'));pg=await c.new_page();await pg.goto(U);await pg.evaluate("navigator.serviceWorker.ready.then(()=>new Promise(r=>setTimeout(r,2500)))")
    await pg.locator('.nav button').first.click();await pg.locator('button:has-text("처음이에요")').click();await pg.wait_for_timeout(300);await pg.locator('button:has-text("추천")').first.click();await pg.wait_for_timeout(800)
    # 꺼져 있을 때 깨어난 것을 흉내 냄
    s0=await c.new_cdp_session(pg);reg=[];s0.on('ServiceWorker.workerRegistrationUpdated',lambda e:reg.extend(x['registrationId'] for x in e['registrations']));await s0.send('ServiceWorker.enable');await pg.wait_for_timeout(300)
    ev=lambda:s0.send('ServiceWorker.dispatchPeriodicSyncEvent',{'origin':U.rstrip('/'),'registrationId':reg[0],'tag':'ver'});nt=lambda:pg.evaluate("navigator.serviceWorker.ready.then(r=>r.getNotifications()).then(L=>L.map(n=>n.title+' / '+n.body))")
    await ev();await pg.wait_for_timeout(700);n0=await nt();NEW[0]=1;await ev();await pg.wait_for_timeout(3000);n1=await nt();print('알림',n0,n1);assert not n0 and len(n1)==1
    await pg.wait_for_timeout(3000);await pg.goto(U);await pg.wait_for_timeout(1300);t=await pg.evaluate("[window.VER,document.querySelector('.upd.ok')?.textContent]");print('바뀐 뒤',t);IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'));assert t[0]==int(V)+1 and '마쳤어요' in (t[1] or '')
    # 옛 버전이 남은 폰이 공유 주소로 들어오면 새 버전부터. 처음 정하는 화면에서도 저절로 바뀜
    for q in('?v=%d'%(int(V)+1),''):
      NEW[0]=0;c=await b2.new_context(viewport={'width':390,'height':844});pg=await c.new_page();await pg.goto(U);await pg.evaluate("navigator.serviceWorker.ready.then(()=>new Promise(r=>setTimeout(r,2500)))")
      NEW[0]=1;await pg.goto(U+q);w=await pg.locator('#want').count();await pg.wait_for_timeout(300)
      if q:IM.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'))
      else:await pg.locator('.nav button').first.click()
      await pg.wait_for_timeout(7000);t=await pg.evaluate("[window.VER,location.search,document.querySelector('#app').innerText.slice(0,20),document.querySelectorAll('#want').length]");print('공유 주소' if q else '처음 화면에서',w,t);assert t[0]==int(V)+1 and t[1]=='' and not t[3]
    # 느린 인터넷에서 문제 자료를 받는 동안 새 버전이 나와도 기다리지 않고 바뀌는지
    NEW[0]=0;SLOW[0]=1;c=await b2.new_context(viewport={'width':390,'height':844});pg=await c.new_page();await pg.goto(U);await pg.evaluate("navigator.serviceWorker.ready.then(()=>new Promise(r=>setTimeout(r,7000)))")
    NEW[0]=1;await pg.goto(U);await pg.wait_for_timeout(6000);t=await pg.evaluate('window.VER');print('자료를 받는 중에',t);assert t==int(V)+1
    Z=Image.new('RGB',(len(IM)*398,844),'#888');[Z.paste(x,(i*398,0)) for i,x in enumerate(IM)];Z.save('/tmp/start.png')
asyncio.run(main())
