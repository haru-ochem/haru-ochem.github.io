'use strict';
// 설치한 앱에서 쓰는 저장소. 기록은 이 폰 안에만 있고 어디로도 보내지 않음
window.OWN=true;
{const KEY=p=>'ochem:'+p.split('/').pop(),read=k=>{try{return JSON.parse(localStorage.getItem(k)||'null')}catch{return null}},snap=d=>({exists:!!d,data:()=>d||undefined,metadata:{fromCache:false,hasPendingWrites:false}});
// 주소 뒤에 담겨 온 기록을 꺼냄(#r=압축한 기록)
const bring=async()=>{const m=location.hash.match(/^#r=([\w-]+)$/);if(!m)return;history.replaceState(history.state,'',location.pathname);
  try{const b=Uint8Array.from(atob(m[1].replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0)),d=JSON.parse(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
    if(!d||!Number.isInteger(d.topic)||!d.stats||!Array.isArray(d.words))throw 0;const old=read('ochem:state');
    if(old&&Object.keys(old.days||{}).length&&old.rev!==d.rev&&!confirm('이 폰에 공부 기록이 이미 있어요. 가져온 기록으로 바꿀까요?'))return;
    if(old)localStorage.setItem('ochem:state-old',JSON.stringify(old));localStorage.setItem('ochem:state',JSON.stringify({...d,rev:Date.now()}));localStorage.removeItem('ochem-unsynced')
  }catch{alert('주소에 담긴 기록을 읽지 못했어요. 주소를 다시 복사해서 열어 주세요.')}};
const ready=bring();
// 기록을 한 벌 더 둠(IndexedDB). 한쪽이 망가지거나 지워져도 더 새것을 씀
const idb=new Promise((ok,no)=>{try{const q=indexedDB.open('ochem',1);q.onupgradeneeded=()=>q.result.createObjectStore('r');q.onsuccess=()=>ok(q.result);q.onerror=()=>no(q.error)}catch(e){no(e)}});idb.catch(()=>{});
const put2=(k,d)=>idb.then(b=>new Promise((ok,no)=>{const t=b.transaction('r','readwrite');t.objectStore('r').put(d,k);t.oncomplete=ok;t.onerror=t.onabort=()=>no(t.error)})),
  get2=k=>Promise.race([idb.then(b=>new Promise((ok,no)=>{const q=b.transaction('r').objectStore('r').get(k);q.onsuccess=()=>ok(q.result||null);q.onerror=()=>no(q.error)})),new Promise(ok=>setTimeout(()=>ok(null),1500))]).catch(()=>null);
const doc=p=>{const k=KEY(p),main=k==='ochem:state';return{async get(){return snap(read(k)||window.SEED?.[k.slice(6)])},
  async set(d){if(!main)return localStorage.setItem(k,JSON.stringify(d));let one=true;try{localStorage.setItem(k,JSON.stringify(d))}catch{one=false}try{await put2(k,d)}catch(e){if(!one)throw e}},
  async delete(){localStorage.removeItem(k)},
  // 처음 한 번은 두 벌 가운데 새것을, 그 뒤로는 다른 창에서 공부하고 돌아왔을 때 다시 읽어 줌
  onSnapshot(f){ready.then(async()=>{const a=read(k),b=main?await get2(k):null;f(snap(b&&(b.rev||0)>(a?.rev||0)?b:a));const again=()=>{const d=!document.hidden&&read(k);if(d)f(snap(d))};addEventListener('storage',e=>{if(e.key===k)again()});addEventListener('visibilitychange',again)});return()=>{}}}};
const tools={db:{doc},user:{id:async()=>'me'},downloads:{async save({filename,data}){const a=document.createElement('a');a.href=URL.createObjectURL(data);a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4)}}};
window.claude={use:async n=>tools[n]||null};
addEventListener('hashchange',()=>{if(location.hash.startsWith('#r='))location.reload()});
addEventListener('beforeinstallprompt',e=>{e.preventDefault();window.ASK=e});
navigator.storage?.persist?.().catch(()=>{});
// 설정의 업데이트 단추: 새 파일을 모두 받아 바꿔 끼울 때까지 기다림
window.UPDATE=async()=>{const sw=navigator.serviceWorker;if(!sw)return true;const r=await sw.getRegistration();if(!r)return true;return new Promise(ok=>{const t=setTimeout(()=>ok(false),60000),done=()=>{clearTimeout(t);ok(true)};sw.addEventListener('controllerchange',done,{once:true});r.update().then(()=>{if(!r.installing&&!r.waiting)done()}).catch(()=>{clearTimeout(t);ok(false)})})};
// 링크로 들어온 사람은 늘 최신 버전부터. 주소의 v가 새것이거나(새 공유 주소), v가 없으면 사이트에 물어봄(예전에 보낸 주소). 25초가 지나면 있는 것으로 엶
{const newer=v=>{if(!(v>window.VER)||window.WANT||history.state?.g||!navigator.serviceWorker?.controller)return;try{if(sessionStorage.getItem('ochem-want')===String(v))return;sessionStorage.setItem('ochem-want',v)}catch{return}
    window.WANT=v;const e=document.createElement('div');e.id='want';e.setAttribute('role','status');e.textContent='최신 버전을 받고 있어요';document.body.append(e);const off=()=>{window.WANT=0;e.remove()};setTimeout(off,25000);UPDATE().then(ok=>ok?setTimeout(()=>window.WANT&&location.reload(),300):off())},
  q=new URLSearchParams(location.search),v=+q.get('v'),app=matchMedia('(display-mode: standalone)').matches||navigator.standalone;if(v){q.delete('v');const r=String(q).replace(/%2C/gi,',');history.replaceState(history.state,'',location.pathname+(r&&'?'+r)+location.hash)}
  addEventListener('DOMContentLoaded',()=>{newer(v);fetch('version.json?t='+Date.now(),{cache:'no-store'}).then(r=>r.json()).then(d=>{window.LATEST=+d.v;if(!app)newer(+d.v)}).catch(()=>{})})}
// 새 버전을 받으면, 막 연 참이고 아직 아무것도 누르지 않았을 때만 바로 바꿔 보여 줌
if('serviceWorker'in navigator){const had=!!navigator.serviceWorker.controller;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(!had)return;if(window.WANT||!history.state?.g||window.FIRST?.())return location.reload();fresh2=true;window.ONNEW?.()});
  // 쓰는 중에 새 버전이 왔으면, 수업 밖에서 앱을 내려놓았다가 다시 열 때 바꿔 보여 줌
  let fresh2=false;addEventListener('visibilitychange',()=>{if(fresh2&&!document.hidden&&window.IDLE?.())location.reload()});let seen=Date.now();const look=()=>{if(document.hidden||Date.now()-seen<6e5)return;seen=Date.now();navigator.serviceWorker.getRegistration().then(r=>r?.update()).catch(()=>{})};addEventListener('visibilitychange',look);setInterval(look,18e5);navigator.serviceWorker.register('sw.js').then(r=>r.update()).catch(()=>{});navigator.serviceWorker.ready.then(r=>setTimeout(()=>r.active?.postMessage(navigator.connection?.saveData?'qb':'all'),4000))}
// 문제(qb), 변형(vb), 입체(s3)를 폰에 받아 둔 수. 데이터 절약 모드에서는 문제만 저절로 받고, 나머지는 눌러서 받음
window.OFFLINE={async count(){if(!window.caches||!navigator.serviceWorker?.controller)return[0,0];let n=0;for(const k of await caches.keys())if(/^ochem(qb|vb|s3|pp)-/.test(k))n+=(await(await caches.open(k)).keys()).length;return[n,window.NDATA||132]},get(){navigator.serviceWorker?.ready.then(r=>r.active?.postMessage('all'))}}}
