# 버전 54 검사: 업데이트할 때 바뀐 파일만 받는지, 받은 것이 어긋나면 앞 버전이 그대로 남는지, 자료를 다 못 받은 채 인터넷이 끊겨도 열리는지
# 쓰기: python3 tools/v54.py [앞 버전 사이트 폴더]. 폴더를 주지 않으면 지금 것에서 버전만 하나 낮춘 것을 앞 버전으로 씀
import sys,os,re,asyncio,threading,http.server,functools,hashlib,json,shutil,tempfile
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));V=int(json.load(open(R+'/version.json'))['v'])
OLD=sys.argv[1] if len(sys.argv)>1 else None
if not OLD:
    OLD=tempfile.mkdtemp()+'/o';shutil.copytree(R,OLD,ignore=shutil.ignore_patterns('.git','tools','docs','lec','orgo-v7'));o=V-1
    t=open(OLD+'/index.html').read();t=t.replace(f'window.VER={V};',f'window.VER={o};').replace(f's.v!=={V})',f's.v!=={o})');t=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',t);open(OLD+'/index.html','w').write(t)
    open(OLD+'/version.json','w').write('{"v":%d}'%o);q=OLD+'/qb/3.js';open(q,'a').write('\n// 앞 버전\n')
    h=lambda f:hashlib.sha256(open(OLD+'/'+f,'rb').read()).hexdigest()[:16];s=open(OLD+'/sw.js').read()
    s=s.replace(f"'ochem-v{V}'",f"'ochem-v{o}'").replace(re.search(r'ochemqb-\w+',s)[0],'ochemqb-0000000000');s=re.sub(r'"\./": "\w+"','"./": "%s"'%h('index.html'),s);s=re.sub(r'"qb/3\.js": "\w+"','"qb/3.js": "%s"'%h('qb/3.js'),s);open(OLD+'/sw.js','w').write(s)
class S:dir=OLD;log=[];bad=None;off=False
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):s.directory=S.dir;return super().translate_path(p)
    def do_GET(s):
        f=s.path.split('?')[0].lstrip('/') or './'
        if S.off:s.connection.close();return
        S.log.append(f);del s.headers['If-Modified-Since'] # 두 폴더의 파일 날짜가 뒤바뀌어 '안 바뀜'으로 답하지 않게
        if f==S.bad:b=b'// \xeb\x8b\xa4\xeb\xa5\xb8 \xed\x8c\x8c\xec\x9d\xbc';s.send_response(200);s.send_header('Content-Type','text/javascript');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
        try:super().do_GET()
        except (BrokenPipeError,ConnectionResetError):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{sv.server_port}/'
CK="async()=>{const o={};for(const k of await caches.keys())o[k]=(await(await caches.open(k)).keys()).length;return o}"
sz=lambda L:sum(os.path.getsize(S.dir+'/'+('index.html' if f=='./' else f)) for f in L if os.path.exists(S.dir+'/'+('index.html' if f=='./' else f)))
async def until(pg,f,n=60):
    for _ in range(n*4):
        try:
            if await pg.evaluate(f):return True
        except Exception:pass
        await pg.wait_for_timeout(250)
    return False
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));c.on('serviceworker',lambda w:0)
    full="async()=>{let n=0;for(const k of await caches.keys())if(/^ochem(qb|vb|s3|pp)-/.test(k))n+=(await(await caches.open(k)).keys()).length;return n===window.NDATA}"
    await pg.goto(U);await until(pg,"()=>!!navigator.serviceWorker.controller");await pg.reload();assert await until(pg,full),await pg.evaluate(CK)
    v0=await pg.evaluate('VER');print('앞 버전',v0,await pg.evaluate(CK));await pg.evaluate("localStorage.setItem('ochem:state',JSON.stringify({...JSON.parse(localStorage.getItem('ochem:state')||'{}'),test:1}))")
    # 1) 새 버전의 파일 하나가 옛것으로 옴 → 바꾸지 않고 앞 버전을 그대로 씀
    S.dir=R;S.bad='./';S.log=[];await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update()).catch(()=>{})");await pg.wait_for_timeout(5000)
    assert await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>!r.waiting&&!r.installing&&!!r.active)");S.off=True;await pg.reload();await pg.wait_for_timeout(800);assert await pg.evaluate('VER')==v0;S.off=False;print('어긋난 파일이 오면 앞 버전 그대로: 괜찮음')
    # 2) 제대로 옴 → 바뀐 것만 받음
    S.bad=None;await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update()).catch(()=>{})");ok=await until(pg,f"()=>window.VER==={V}",40)
    if not ok:await pg.reload();ok=await until(pg,f"()=>window.VER==={V}",10)
    assert ok,[await pg.evaluate('VER'),await pg.evaluate(CK),await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>[r.installing?.state,r.waiting?.state,r.active?.state])"),S.log[-12:]]
    main_=[f for f in dict.fromkeys(S.log) if f not in('sw.js','version.json')];print('업데이트에 받은 파일',len(main_),round(sz(main_)/1e6,2),'MB',main_[:12])
    # 3) 자료를 채우는 중에 인터넷이 끊겨도 단원 문제가 열림
    S.off=True;r=await pg.evaluate("async()=>{const o=[];for(const f of['qb/3.js','qb/40.js','vb/3.js','s3/1.js'])o.push((await fetch(f)).ok);return o}");print('끊겼을 때 자료',r);assert all(r);S.off=False
    await pg.reload();S.log=S.log[:];assert await until(pg,full),await pg.evaluate(CK);k=await pg.evaluate(CK);print('새 버전',k);assert len([x for x in k if re.match('ochem(qb|vb|s3|pp)-',x)])==4,k
    al=[f for f in dict.fromkeys(S.log) if f not in('sw.js','version.json')];print('모두',len(al),round(sz(al)/1e6,2),'MB');assert await pg.evaluate("JSON.parse(localStorage.getItem('ochem:state')).test===1")
    # 4) 인터넷 없이 다시 열기
    S.off=True;await pg.reload();await pg.wait_for_timeout(1500);assert await pg.evaluate("VER")==V and await pg.locator('nav.foot button,.nav button').count()>0;assert not E,E;print('버전 54 통과');await b.close()
asyncio.run(main())
