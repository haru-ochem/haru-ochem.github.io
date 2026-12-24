'use strict';
// ───────── 물질 이름과 식 → 구조 그림. 자료는 db.js ─────────
// xy.js의 한 줄 → 원자와 결합. 원자 글자 뒤 숫자는 수소, +/-는 전하
function xyOf(s){if(!Object.hasOwn(XY,s))return null;const[a,c,b]=XY[s].split('|'),n=c.split(',').map(Number);
  return{P:a.split(' ').map((t,k)=>{const m=t.match(/^([A-Z][a-z]?|\*)(\d*)([+-]?)/);return{e:m[1],h:+m[2]||0,c:m[3]==='+'?1:m[3]==='-'?-1:0,x:n[2*k],y:n[2*k+1],nb:[]}}),B:b?b.split(' ').map(t=>{const m=t.match(/^(\d+)(.)(\d+)$/);return[+m[1],+m[3],m[2]]}):[]}}
// 글에서 물질을 찾음. [글자, 구조 또는 null]…
const flatten=s=>s.replace(/[₀-₉]/g,c=>'₀₁₂₃₄₅₆₇₈₉'.indexOf(c)).replace(/[–−⁻]/g,'-').replace(/⁺/g,'+');
const nameOf=t=>{const f=flatten(t);let i=NAMEX[f];if(i==null&&/^[A-Z][a-z]/.test(f))i=NAMEX[f[0].toLowerCase()+f.slice(1)];return i==null?null:XYK[i]};
const chemMemo=new Map;
function chemParts(t){t=String(t);if(chemMemo.has(t))return chemMemo.get(t);const out=[];let at=0;const re=/(?<![A-Za-z\d])[([]?[A-Za-z\d][\w,'()[\]=≡#+₀-₉⁺⁻–−-]*/g;let m;
  while(m=re.exec(t)){let x=m[0],two=t.slice(m.index).match(/^[\w,'()[\]–−-]+ [\w,'()[\]–−-]+/)?.[0],hit=null;
    for(let y of[two,x]){if(!y)continue;for(let n=0;n<3&&y;n++){const s=nameOf(y);if(s){hit=[y,s];break}const z=y.replace(/[.,'\-–−+=]$|\)$|\]$/,'');if(z===y)break;y=z}if(!hit&&/^[([]/.test(y||'')){const y2=y.slice(1).replace(/[)\]].*$/,'');}if(hit)break}
    if(hit&&m.index>=at){if(m.index>at)out.push([t.slice(at,m.index),null]);out.push(hit);at=m.index+hit[0].length;re.lastIndex=at}}
  if(at<t.length)out.push([t.slice(at),null]);if(chemMemo.size>400)chemMemo.clear();chemMemo.set(t,out);return out}
// 글 속 물질을 누르면 구조가 뜨게 함
function richC(el,t){el.textContent='';let k=0;for(const[x0,s]of chemParts(t)){const x=(k++&&/^[가-힣]/.test(x0)?'\u2060':'')+x0,e=document.createElement('span');rich(e,x);if(s){e.className='cm';e.setAttribute('role','button');e.tabIndex=0;e.onclick=ev=>{ev.stopPropagation();popMol(e,x,s)}}el.append(e)}}
function boldC(el,t){el.textContent='';String(t).split('*').forEach((x,i)=>{if(!x)return;const n=document.createElement(i%2?'b':'span');if(i%2)rich(n,x);else richC(n,x);el.append(n)})}
const molsIn=(t,n=3)=>{const L=[];for(const[x,s]of chemParts(String(t).replaceAll('*','')))if(s&&s.length>1&&!L.some(y=>y[1]===s)&&xyOf(s).P.length>1)L.push([x,s]);return L.slice(0,n)};
// 누른 낱말 곁에 뜨는 작은 창: 이름, 뜻, 구조
let popEl=null;function closePop(){const p=popEl;if(!p)return;popEl=null;p.on?.classList.remove('on');p.remove()}
function popMol(on,name,s,mean){closePop();const p=document.createElement('div');p.className='pop';p.setAttribute('role','dialog');p.setAttribute('aria-label',name);const b=document.createElement('b');rich(b,name);p.append(b);
  if(mean){const q=document.createElement('span');rich(q,mean);p.append(q)}const L=Array.isArray(s)?s:s?[[name,s]]:[];if(L.length){const r=document.createElement('div');r.className='popm';p.append(r);for(const[n,k]of L){const f=document.createElement('figure'),d=document.createElement('div');f.append(d);if(L.length>1){const c=document.createElement('figcaption');rich(c,n);f.append(c)}r.append(f);if(!drawXY(d,k,L.length>1?72:104,{w:L.length>1?120:230,z:1.7}))fig(d,k,L.length>1?72:120,{big:true})}}
  document.body.append(p);p.on=on;on.classList.add('on');popEl=p;const r=on.getBoundingClientRect(),w=p.offsetWidth,hh=p.offsetHeight,x=Math.min(innerWidth-w-8,Math.max(8,r.left+r.width/2-w/2)),up=r.top-hh-8>8;p.style.left=x+'px';p.style.top=(up?r.top-hh-8:Math.min(innerHeight-hh-8,r.bottom+8))+'px';p.style.transformOrigin=`${r.left+r.width/2-x}px ${up?'100%':'0'}`;
  p.animate?.(calmQ.matches?[{opacity:0},{opacity:1}]:[{opacity:0,transform:'scale(.92)'},{opacity:1,transform:'none'}],{duration:calmQ.matches?100:260,easing:SPRING})}
addEventListener('pointerdown',e=>{if(popEl&&!popEl.contains(e.target)&&e.target!==popEl.on&&!popEl.on.contains(e.target))closePop()},true);
