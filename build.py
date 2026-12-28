# 앱 원본 폴더에서 사이트를 만듦: python3 build.py <원본 폴더> <글꼴.woff2> <seed.json> <버전>
import sys,re,json,shutil,os,hashlib
src,font,seed,v=sys.argv[1:5];o=os.path.dirname(os.path.abspath(__file__))+'/'
# 화면 코드는 src/*.js를 이름 차례로 이어 붙여 app.js로 만듦
P=sorted(x for x in os.listdir(src+'/src') if x.endswith('.js'));open(src+'/app.js','w').write(''.join(open(src+'/src/'+x).read() for x in P))
if os.path.abspath(src)+'/'!=o: M=open(o+'src/MAP.md').read() if os.path.exists(o+'src/MAP.md') else '';shutil.rmtree(o+'src',ignore_errors=True);shutil.copytree(src+'/src',o+'src');open(o+'src/MAP.md','w').write(M)
H=open(src+'/index.html').read()
H=re.sub(r'<meta name="claude:search"[^>]*>\n?','',H)
H=re.sub(r'<link rel="stylesheet" href="https://cdn[^>]*>','<meta name="robots" content="noindex"><meta name="description" content="유기화학을 처음부터, 하루 20분씩 배우는 앱">\n<meta name="theme-color" media="(prefers-color-scheme:light)" content="#fbfcfe"><meta name="theme-color" media="(prefers-color-scheme:dark)" content="#16181d">\n<meta property="og:title" content="유기화학"><meta property="og:description" content="원자 하나부터 전공책 문제까지, 하루 20분씩 배우는 무료 앱"><meta property="og:type" content="website"><meta property="og:site_name" content="유기화학"><meta property="og:locale" content="ko_KR"><meta property="og:image" content="https://haru-ochem.github.io/card.png?v='+v+'"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="유기화학 앱 소개 그림. 원자 하나부터 전공책 문제까지"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="유기화학"><meta name="twitter:description" content="원자 하나부터 전공책 문제까지, 하루 20분씩 배우는 무료 앱"><meta name="twitter:image" content="https://haru-ochem.github.io/card.png?v='+v+'">\n<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-180.png">',H)
H=H.replace('<style>','<style>\n@font-face{font-family:"Pretendard Variable";src:url(font.woff2) format("woff2");font-weight:45 920;font-display:swap}\nbody{overscroll-behavior:none;user-select:none;-webkit-user-select:none}input,textarea{user-select:text;-webkit-user-select:text}#app{padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}',1)
H=H.replace('initial-scale=1"','initial-scale=1,viewport-fit=cover"',1)
js=re.findall(r'<script src="([^"]+)"></script>',H)+['xy.js','xy2.js'] # xy.js와 xy2.js는 첫 화면 뒤에 app.js가 불러옴
H=H.replace('<script src="smiles','<script src="own.js"></script><script src="smiles',1)
open(o+'index.html','w').write(H)
for f in js: shutil.copy(src+'/'+f,o+f)
if os.path.abspath(font)!=o+'font.woff2': shutil.copy(font,o+'font.woff2')
# 두 번 이어서 첫 화면을 못 띄우면 세 번째에는 폰에 남아 있는 앞 버전으로 돌아감(sw.js의 bad)
BOOT=";(function(){try{var k='ochem-boot',b=JSON.parse(localStorage.getItem(k)||'{}'),w=navigator.serviceWorker;if(b.v!==VER)b={v:VER,n:0};b.n++;window.BOOTED=function(){window.BOOTED=null;localStorage.setItem(k,'{\"v\":'+VER+',\"n\":0}')};if(b.n>2&&w&&w.controller){b.n=0;w.controller.postMessage('bad');setTimeout(function(){location.reload()},900)}localStorage.setItem(k,JSON.stringify(b))}catch(e){}})()"
open(o+'seed.js','w').write('window.SEED='+open(seed).read()+';\n');
F=['./','manifest.webmanifest','privacy.html','icon-192.png','icon-512.png','icon-180.png','font.woff2','own.js','seed.js']+js
# 지난번 오늘 화면을 바로 칠함. 주소에 덧붙은 것이 없고 같은 버전일 때만
SN="<script>(function(){try{if(location.search||location.hash)return;var s=JSON.parse(localStorage.getItem('ochem-snap')||'null');if(!s||s.v!=="+v+")return;var a=document.getElementById('app');if(s.l)document.documentElement.setAttribute('data-look',s.l);a.className=s.c;a.innerHTML=s.h;a.inert=true;window.SNAP=1}catch(e){}})()</script>"
H=open(o+'index.html').read().replace('<script src="own.js">',SN+'<script>window.VER='+v+BOOT+'</script><script src="seed.js"></script><script src="own.js">');open(o+'index.html','w').write(H)
# 문제(qb), 변형(vb), 입체 좌표(s3): 앱 본체와 따로 담아, 바뀐 묶음만 다시 받게 함
D={}
for d in('qb','vb','s3','pp'):
    shutil.rmtree(o+d,ignore_errors=True);shutil.copytree(src+'/'+d,o+d);L=sorted(os.listdir(o+d),key=lambda x:int(x[:-3]))
    D[d]=['ochem'+d+'-'+hashlib.sha256(b''.join(open(o+d+'/'+f,'rb').read() for f in L)).hexdigest()[:10],[d+'/'+f for f in L]]
H=open(o+'index.html').read().replace('window.VER='+v+';','window.VER='+v+';window.NDATA='+str(sum(len(x[1]) for x in D.values()))+';');open(o+'index.html','w').write(H)
# 이 사이트의 파일만 돌게 함(CSP). 글 속에 쓴 스크립트는 내용 표식으로만 허락
import base64
H=open(o+'index.html').read();HS=' '.join("'sha256-"+base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()+"'" for x in re.findall(r'<script>(.*?)</script>',H,re.S))
H=H.replace('<meta name="robots"','<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' '+HS+'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data: blob:; font-src \'self\'; connect-src \'self\' https://ehcvmmtolsvdgwbfptkk.supabase.co; worker-src \'self\'; object-src \'none\'; base-uri \'none\'; form-action \'none\'"><meta name="robots"',1);assert 'Content-Security-Policy' in H;open(o+'index.html','w').write(H)
# 이제 쓰지 않는 옛 파일 치우기
for f in os.listdir(o):
    if f.endswith('.js') and f not in js+['own.js','seed.js','sw.js']: os.remove(o+f);print('지움',f)
# 이사 주소 바꾸기는 내용 표식을 만들기 전에 해야 함
for f in ['index.html']+js:
    t=open(o+f,encoding='utf-8').read();n=t.replace('uosmk.github.io/ochem/','haru-ochem.github.io/')
    if n!=t: open(o+f,'w',encoding='utf-8').write(n);print('옛 주소를 새 주소로 바꿈:',f)
M=json.load(open(o+'manifest.webmanifest'));M.update(description='유기화학을 처음부터, 하루 20분씩',background_color='#ffffff',theme_color='#fbfcfe',categories=['education'],prefer_related_applications=False,related_applications=[dict(platform='webapp',url='https://haru-ochem.github.io/manifest.webmanifest')],screenshots=[dict(src=f'shot{i}.png',sizes='780x1688',type='image/png',form_factor='narrow',label=l) for i,l in((1,'원자 하나부터 전공책 문제까지'),(2,'개념 하나를 그림으로 배우기'),(3,'분자를 돌려 보며 풀기'))],shortcuts=[dict(name=n,url='./?go='+k,icons=[dict(src='icon-192.png',sizes='192x192',type='image/png')]) for n,k in(('이어서 배우기','next'),('오늘의 복습','rev'))]);open(o+'version.json','w').write('{"v":'+v+'}\n');json.dump(M,open(o+'manifest.webmanifest','w'),ensure_ascii=False)
HX={f:hashlib.sha256(open(o+('index.html' if f=='./' else f),'rb').read()).hexdigest()[:16] for f in F+[f for x in D.values() for f in x[1]]}
open(o+'sw.js','w').write(f"""// 앱 전체를 폰에 담아 두어 인터넷이 없어도 열리게 함. build.py가 만드는 파일
const N='ochem-v{v}',F={json.dumps(F)};
// 자료 묶음마다 이름에 내용 표식을 붙여, 바뀌지 않은 묶음은 다시 받지 않음
const D={json.dumps(D)},KEEP=[N,'ochem-meta',...Object.values(D).map(x=>x[0])];
// 파일마다 내용 표식(SHA-256 앞 16자). 폰에 있는 옛 파일과 같으면 받지 않고 그대로 옮겨 씀
const H={json.dumps(HX)};
const same=async(r,f)=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',await r.clone().arrayBuffer()))].slice(0,8).map(b=>b.toString(16).padStart(2,'0')).join('')===H[f];
const have=async(f,L)=>{{for(const n of L){{const r=await(await caches.open(n)).match(f);if(r&&await same(r,f))return r}}}};
// 앱 본체는 앞 버전 하나를 남겨 둠. 새 버전이 첫 화면을 못 띄우면 그것으로 돌아감
const vn=x=>+(/^ochem-v([0-9]+)$/.exec(x)||[])[1]||0,apps=async()=>(await caches.keys()).filter(vn).sort((a,b)=>vn(b)-vn(a)),old1=async()=>(await apps()).filter(x=>vn(x)<vn(N))[0];let USE=null;
const main=async()=>{{if(USE)return USE;const r=await(await caches.open('ochem-meta')).match('/bad'),p=r&&await r.text()===N&&await old1();return USE=p||N}};
// 새로 받은 것은 이 버전의 파일이 맞는지 표식으로 확인. 하나라도 어긋나면 앞 버전을 그대로 쓰고 다음에 다시 받음
const get1=async f=>{{const r=await fetch(new Request(f,{{cache:'reload'}}));if(!r.ok||!await same(r,f))throw Error('받지 못함 '+f);return r}};
addEventListener('install',e=>e.waitUntil((async()=>{{const L=await apps(),c=await caches.open(N);await Promise.all(F.map(async f=>c.put(f,await have(f,L)||await get1(f))));await skipWaiting()}})()));
// 옛 자료 묶음은 새 묶음을 다 채운 뒤에 fill이 지움. 받는 동안은 새 버전이 켜지지 못하므로, 새 버전이 기다리면 그만두고 새 버전이 이어서 받음
const kin=async k=>(await caches.keys()).filter(x=>x.startsWith('ochem'+k+'-')&&x!==D[k][0]);
addEventListener('activate',e=>e.waitUntil(Promise.all([caches.keys(),old1()]).then(async([k,p])=>{{await Promise.all(k.filter(x=>x.startsWith('ochem')&&!KEEP.includes(x)&&x!==p&&!Object.keys(D).some(d=>x.startsWith('ochem'+d+'-'))).map(x=>caches.delete(x)));return[k,p]}}).then(async([,p])=>{{await clients.claim();
  // 버전 40까지는 켜 둔 화면이 옛것으로 남을 수 있어, 한 번은 여기서 새 버전으로 다시 엶
  if(p&&vn(p)<41)for(const c of await clients.matchAll({{type:'window'}}))c.navigate(c.url).catch(()=>{{}})}})));
// 자료는 앱을 연 뒤 뒤에서 조용히 받아 둠. 실패해도 앱은 그대로 쓸 수 있고, 다음에 이어서 받음
const fill=async K=>{{for(const k of K){{const[n,L]=D[k],c=await caches.open(n),O=await kin(k);for(const f of L){{if(registration.waiting)return;if(!await c.match(f))await c.put(f,await have(f,O)||await get1(f));}}for(const x of O)await caches.delete(x)}}}};let filling;
addEventListener('message',e=>{{if(e.data==='bad'){{USE=null;return e.waitUntil(caches.open('ochem-meta').then(c=>c.put('/bad',new Response(N))))}}const K=e.data==='all'?['qb','pp','vb','s3']:e.data==='qb'?['qb']:null;if(K)e.waitUntil(filling=(filling||Promise.resolve()).then(()=>fill(K)).catch(()=>{{}}))}});
// 앱이 꺼져 있을 때 폰이 하루에 한두 번 깨워 줌. 새 버전이면 알림 하나를 띄움
addEventListener('periodicsync',e=>{{if(e.tag!=='ver')return;e.waitUntil((async()=>{{const n=+(await(await fetch('version.json?t='+Date.now(),{{cache:'no-store'}})).json()).v,c=await caches.open('ochem-meta'),o=await c.match('/told'),t=o?+await o.text():0;if(!(n>{v})||n<=t)return;await registration.showNotification('유기화학 새 버전이 나왔어요',{{body:'눌러서 열면 바로 업데이트돼요.',icon:'icon-192.png',tag:'ver'}});await c.put('/told',new Response(String(n)));registration.update()}})().catch(()=>{{}}))}});
addEventListener('notificationclick',e=>{{e.notification.close();e.waitUntil(clients.matchAll({{type:'window'}}).then(L=>L[0]?L[0].focus():clients.openWindow('./')))}});
addEventListener('fetch',e=>{{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.includes('version.json')||u.pathname.includes('/orgo-v7/'))return;const d=u.pathname.match(/\\/(qb|vb|s3|pp)\\/\\d+\\.js$/)?.[1];
  e.respondWith((d?Promise.resolve(D[d][0]):main()).then(n=>caches.open(n)).then(async c=>{{const r=await c.match(e.request.mode==='navigate'&&/^\\/(index\\.html)?$/.test(u.pathname)?'./':e.request,{{ignoreSearch:true}});if(r)return r;const f=u.pathname.slice(1);if(d){{const z=await have(f,await kin(d));if(z){{c.put(f,z.clone());return z}}}}const n=await fetch(e.request).catch(async x=>{{for(const o of d?await kin(d):[]){{const z=await(await caches.open(o)).match(f);if(z)return z}}throw x}});if(d&&n.ok&&await same(n,f))c.put(f,n.clone());return n}}))}});
""")
