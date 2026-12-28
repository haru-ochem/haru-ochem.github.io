# 만든 사이트를 진짜처럼 열어 저장(두 벌), 두 창, 오프라인, CSP, 새 버전 바꿔 끼우기를 시험
import asyncio,http.server,threading,json,sys,os,re
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));NEW={'on':0};XX=';for(const[k,g,w]of[["G",()=>G,x=>G=x],["S",()=>S,x=>S=x],["V",()=>V,x=>V=x]])Object.defineProperty(window,k,{get:g,set:w,configurable:true});Object.assign(window,{render,save,getQb});'
def alt(f):
    # 검사하려고 고쳐서 내보내는 글. sw.js가 파일마다 내용 표식을 보므로 고친 파일의 표식도 새로 적어 줌
    import hashlib,base64
    d=open(R+f).read()
    if f=='/app.js':d=d.rstrip();return d[:-1]+XX+'}'
    if NEW['on']:
        v=json.load(open(R+'/version.json'))['v'];d=d.replace(f'ochem-v{v}',f'ochem-v{v+1}').replace('{"v":%d}'%v,'{"v":%d}'%(v+1)).replace(f'window.VER={v}',f'window.VER={v+1}')
        if f=='/index.html':
            H=' '.join("'sha256-"+base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()+"'" for x in re.findall(r'<script>(.*?)</script>',d,re.S));d=re.sub(r"script-src 'self' [^;]*;","script-src 'self' "+H+';',d)
    if f=='/sw.js':
        for g,k in(('/app.js','app.js'),('/index.html','./')):d=re.sub('"'+re.escape(k)+r'": "\w{16}"','"%s": "%s"'%(k,hashlib.sha256(alt(g).encode()).hexdigest()[:16]),d)
    return d
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=R,**k)
    def log_message(s,*a):pass
    def do_GET(s):
        f=s.path.split('?')[0];f='/index.html' if f=='/' else f
        if f in('/app.js','/sw.js') or NEW['on'] and f in('/version.json','/index.html'):
            d=alt(f).encode();s.send_response(200);s.send_header('content-type','text/javascript' if f.endswith('js') else 'text/html' if f.endswith('html') else 'application/json');s.end_headers();s.wfile.write(d)
        else:super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);er=[]
    def hook(pg):pg.on('pageerror',lambda e:er.append('오류 '+str(e)[:200]));pg.on('console',lambda m:m.type in('error','warning') and er.append(m.text[:220]))
    pg=await c.new_page();hook(pg);await pg.goto(U);await pg.wait_for_timeout(2500);print('제목',await pg.title(),'첫 화면',(await pg.inner_text('#app'))[:80].replace('\n',' | '))
    await pg.evaluate("G.ob='2026-12-24';G.topic=2;G.days={'2026-12-24':1};S=null;V={tab:'home'};render();save()");await pg.wait_for_timeout(2500)
    g=lambda q:q.evaluate("()=>({ls:JSON.parse(localStorage['ochem:state']||'null')?.topic,t:G.topic,v:window.VER})")
    print('저장',await g(pg))
    await pg.evaluate("localStorage.removeItem('ochem:state')");await pg.reload();await pg.wait_for_timeout(2500);print('한 벌이 지워진 뒤 되살림',await g(pg))
    p2=await c.new_page();hook(p2);await p2.goto(U);await p2.wait_for_timeout(2000);await p2.evaluate("G.les['2-0']='2026-12-24';save()");await p2.wait_for_timeout(2500)
    await pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))");await pg.wait_for_timeout(1500);print('다른 창의 수업이 보이나',await pg.evaluate("G.les['2-0']"))
    await pg.evaluate("G.les['3-0']='2026-12-24';save()");await pg.wait_for_timeout(2500);await p2.wait_for_timeout(500);print('둘 다 남았나',await pg.evaluate("Object.keys(JSON.parse(localStorage['ochem:state']).les)"),await p2.evaluate("Object.keys(G.les)"));await p2.close()
    for i in range(60):
        n=await pg.evaluate("OFFLINE.count()")
        if n[0]>=n[1]:break
        await pg.wait_for_timeout(1000)
    print('폰에 받은 자료',n);await c.set_offline(True)
    for u in('','index.html','?x=1','#home'):
        try:await pg.goto(U+u);await pg.wait_for_timeout(1200);print('오프라인',u or '/',await pg.title(),len(await pg.inner_text('#app')))
        except Exception as e:print('오프라인 실패',u,str(e)[:100])
    print('오프라인 문제',await pg.evaluate("getQb(54).then(x=>x.length)"),await pg.evaluate("getS3?1:0"));await c.set_offline(False)
    NEW['on']=1;await pg.goto(U);await pg.wait_for_timeout(9000);print('새 버전 뒤',await g(pg))
    print('막히거나 난 오류',er[:8]);await b.close()
asyncio.run(main())
