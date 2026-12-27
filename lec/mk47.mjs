// 버전 47의 개념 고침: lec/47*.txt → lec47.js. 쓰기: node lec/mk47.mjs [app 폴더]
//  ## 단원.개념번호   그 개념을 고침
//  = 새 제목 | 새 핵심 질문 | 새 답      x 첫머리  그 쪽을 뺌      s 옛 글 => 새 글
//  + 첫머리  그 쪽 뒤에 다음 쪽들을 넣음(+ 0 맨 앞, + $ 예제 앞의 맨 끝)
//  - 제목 :: 글, 이어서 f 그림 / t 표 / F 차례 / X 반응 / Q 물음(첫 보기가 정답)
//  t 첫머리 | 표,  f 첫머리 | 그림,  Q 첫머리 | 물음   있던 쪽의 표, 그림, 물음을 바꿈(+ 밖에서만)
//  q 첫머리 => 개념번호  수업의 확인 문제를 다른 개념의 수업으로 옮김
//  ! 새 정리, Y 새 까닭,  R 단원.개념 옛시작 새시작   나눠 놓은 수업의 첫 쪽을 옮김
import fs from 'fs';const D=new URL('.',import.meta.url).pathname,A=(process.argv[2]||'/home/claude/app').replace(/\/$/,'')+'/';
const row=s=>s.split(' // ').map(r=>r.split('|').map(x=>x.trim())),figs=s=>s.split('&&').map(x=>{const[a,b='']=x.split('::');return[a.trim(),b.trim()]});
const O=[],R=[];let c=null,at=null,pg=null,err=0,np=0;const bad=(f,i,m)=>{err++;console.log(f+':'+(i+1),m)};
for(const f of fs.readdirSync(D).filter(f=>/^47\w\.txt$/.test(f)).sort())fs.readFileSync(D+f,'utf8').split('\n').forEach((l,i)=>{if(!l.trim()||l.startsWith('//'))return;let m;
  if(m=l.match(/^## (\d+)\.(\d+)$/)){c={t:+m[1]-1,c:+m[2],o:[]};O.push(c);at=pg=null;return}
  const k=l[0],v=l.slice(2);
  if(k==='R'){const a=v.split(' ');const[t,x]=a[0].split('.');R.push([+t-1,+x,+a[1],+a[2]]);return}
  if(k==='='){const p=v.split('|').map(x=>x.trim());if(p.length!==1&&p.length!==3)bad(f,i,'= 칸');c.o.push(['=',...p]);at=pg=null;return}
  if(k==='x'){c.o.push(['x',v.trim()]);at=pg=null;return}
  if(k==='s'){const j=v.indexOf(' => ');if(j<0)return bad(f,i,'=> 없음');{const e=x=>/ ::$/.test(x)?x+' ':x;c.o.push(['s',e(v.slice(0,j)),e(v.slice(j+4))])};at=pg=null;return}
  if(k==='q'){const[a,b]=v.split(' => ');c.o.push(['q',a.trim(),+b]);at=pg=null;return}
  if(k==='!'||k==='Y'){c.o.push([k,v.trim()]);at=pg=null;return}
  if(k==='+'){at=['+',v.trim(),[]];c.o.push(at);pg=null;return}
  if(k==='-'){const j=v.indexOf(' :: ');if(j<0||!at)return bad(f,i,'쪽 자리');pg={h:v.slice(0,j).trim(),p:v.slice(j+4).trim()};at[2].push(pg);np++;return}
  const val=x=>{if(k==='f')return['f',figs(x)];if(k==='t'){const r=row(x);if(r.some(y=>y.length!==r[0].length))bad(f,i,'표 칸 '+r.map(y=>y.length));return['t',r]}if(k==='F')return['F',x.split(' > ').map(y=>y.trim())];if(k==='X')return['X',x.split('&&').map(y=>y.trim().split(' ; ').map(z=>z.trim()))];if(k==='Q'){const a=x.split(' ; ').map(y=>y.trim());if(a.length!==4)bad(f,i,'보기 '+a.length);return['ask',a]}};
  if(!'ftFXQ'.includes(k))return bad(f,i,'모르는 줄 '+l.slice(0,30));
  if(pg){const[a,b]=val(v);if(pg[a])bad(f,i,'두 번 '+a);pg[a]=b;return}
  const j=v.indexOf(' | ');c.o.push(['v',v.slice(0,j).trim(),...val(v.slice(j+3))])});
fs.writeFileSync(A+'lec47.js',`'use strict';
// 버전 47: 겹치는 쪽을 걷어 내고 활용과 예시를 더함. lec/47*.txt를 lec/mk47.mjs가 바꾼 것이라 직접 고치지 않음
const L47=[];{const miss=x=>L47.push(x);
${fs.readFileSync(D+'47new.js','utf8').trim()}
for(const{t,c,o}of ${JSON.stringify(O)}){const x=C[t][c],k=x.st?'st':'s',ls=LES[t].filter(l=>l.c===c),P=x[k],fst=ls.map(l=>l.r&&[P[l.r[0]],P[l.r[1]]]),find=s=>P.findIndex(p=>(p.h||'').startsWith(s)||(p.p||'').startsWith(s)||(p.h&&(p.h+' ::').startsWith(s)));
  const all=f=>{for(const p of P){for(const a of['h','p'])if(p[a])p[a]=f(p[a]);if(p.f)p.f=p.f.map(([a,b])=>[a,f(b||'')])}if(x.p)x.p=f(x.p);for(const l of ls){if(l.y)l.y=f(l.y)}};
  for(const[a,s,u,w]of o){
    if(a==='='){x.h=s;for(const l of ls){if(l.h)l.h=s;if(u)l.w=[u,w]}}
    else if(a==='!')x.p=s;else if(a==='Y'){for(const l of ls)l.y=s}
    else if(a==='q'){const l=ls.find(l=>l.q?.some(q=>q[0].startsWith(s))),i=l?.q.findIndex(q=>q[0].startsWith(s)),d=LES[t].find(l=>l.c===u);if(l&&d)(d.q??=[]).push(...l.q.splice(i,1));else miss([t+1,c,a,s])}
    else if(a==='s'){let n=0;if(s.includes(' :: ')){const[h,p]=s.split(' :: '),[h2,p2]=u.split(' :: ');for(const q of P)if((h===''||(q.h||'')===h)&&(q.p||'').includes(p)){q.h=h2;q.p=q.p.replace(p,p2);n++}}else all(z=>{if(z.includes(s)){n++;return z.replace(s,u)}return z});if(!n)miss([t+1,c,'s',s.slice(0,40)])}
    else{let i=s==='0'?-1:s==='$'?(j=>j<0?P.length-1:j-1)(P.findIndex(p=>p.E)):find(s);if(i<0&&s!=='0'){miss([t+1,c,a,s]);continue}
      if(a==='x')P.splice(i,1);else if(a==='v')P[i][u]=w;else P.splice(i+1,0,...u.map(p=>({...p,n47:1})))}}
  ls.forEach((l,i)=>{if(l.r&&fst[i]){const a=P.indexOf(fst[i][0]);l.k0??=l.r[0];if(a>=0)l.r=[a,l.r[1]>50?99:P.indexOf(fst[i][1])]}})}
for(const[t,c,a,b]of ${JSON.stringify(R)})for(const l of LES[t])if(l.c===c&&l.r?.[0]===a){l.k0??=a;l.r=[b,l.r[1]]}}
`);console.log('개념',O.length,'새 쪽',np,'오류',err);
