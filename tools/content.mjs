// 내용 검사: 앞 버전과 견주어 문제가 빠지거나 정답이 바뀌면 멈춤.
// 쓰기: node tools/content.mjs [견줄 커밋]   견줄 커밋을 안 적으면 지금보다 버전 숫자가 작은 가장 가까운 커밋.
// 일부러 바꿨으면 tools/content-ok.json에 버전, 까닭, 개수를 적음. 개수가 정확히 같아야 통과함.
// 못 찾는 것: 처음부터 틀린 정답. 앞 버전과 달라졌는지만 봄.
import fs from 'fs';import path from 'path';import vm from 'vm';import {execFileSync} from 'child_process';
const R=path.resolve(import.meta.dirname,'..');
const git=(...a)=>execFileSync('git',['-C',R,...a],{maxBuffer:1<<28,encoding:'utf8',stdio:['ignore','pipe','ignore']});
const stop=m=>{console.log(m);process.exit(1)};
const now=f=>fs.readFileSync(path.join(R,f),'utf8'),at=c=>f=>git('show',`${c}:${f}`);
const ver=read=>JSON.parse(read('version.json')).v;

// 정답만 뽑음. 보기는 순서를 섞어도 같은 문제이므로 자리 번호가 아니라 맞는 보기의 글로 견줌
const pick=(o,a)=>Array.isArray(a)?a.map(i=>o[i]?.[0]).sort():o[a]?.[0];
const ANS={choice:q=>pick(q.o,q.a),number:q=>[q.a,q.u],tap:q=>[q.m,q.w,q.n],draw:q=>[q.f,q.g,q.al],rank:q=>q.o,charge:q=>[q.m,q.w],essay:q=>q.r,order:q=>[q.f,q.g,q.w,q.al],match:q=>q.l.map((l,i)=>[l,q.r[q.a[i]]]).sort()};
function load(read,list){
  const w={};w.window=w;const c=vm.createContext(w),M=new Map,bad=[];
  for(const f of list)vm.runInContext(read(f),c,{filename:f});
  const add=(kind,where,q)=>{
    const id=`${kind} ${q.id}`;let key=`${kind} ${where} ${q.id}`;
    if(!q.id)bad.push(`${where}: 번호 없는 문제`);
    if(M.has(key)){bad.push(`${id}: 같은 번호가 둘`);let i=2;while(M.has(`${key} #${i}`))i++;key+=` #${i}`}
    if(!ANS[q.t])return bad.push(`${id}: 모르는 종류 ${q.t}`);
    let a;try{a=JSON.stringify(ANS[q.t](q))}catch{a=undefined}
    if(a===undefined||a==='[]'||a==='null')bad.push(`${id}: 정답이 비었음`);
    if(q.t==='choice'&&q.o.some((o,i)=>i!==q.a&&o[0]===q.o[q.a]?.[0]))bad.push(`${id}: 정답과 같은 보기가 또 있음`);
    M.set(key,{a:q.t+a,q:JSON.stringify([q.q,q.ko,q.x,q.m,q.m2,q.rx]),e:JSON.stringify([q.e,q.h,q.k,q.y,q.p,q.o&&q.o.map(o=>JSON.stringify(o)).sort()])})};
  for(const u in w.QBD||{})for(const q of w.QBD[u])add('문제',+u+1,q);
  for(const u in w.VBD||{})for(const f in w.VBD[u])for(const q of w.VBD[u][f])add('변형',`${+u+1}/${f}`,q);
  return{M,bad}}
const isQ=f=>/^(qb|vb)\/\d+\.js$/.test(f);

const v=ver(now);let base=process.argv[2];
if(!base)for(const c of git('log','--format=%H','--','version.json').split('\n').filter(Boolean))if(ver(at(c))<v){base=c;break}
if(!base)stop('견줄 앞 버전이 없음(기록을 얕게 받았으면 git fetch --unshallow)');
const files=['qb','vb'].flatMap(d=>fs.readdirSync(path.join(R,d)).map(f=>`${d}/${f}`)).filter(isQ);
const B=load(at(base),git('ls-tree','-r','--name-only',base).split('\n').filter(isQ)),N=load(now,files);
const gone=[],ans=[],text=[];let more=0,why=0;
for(const[k,b]of B.M){const n=N.M.get(k);if(!n)gone.push(k);else if(n.a!==b.a)ans.push(k);else if(n.q!==b.q)text.push(k);if(n&&n.e!==b.e)why++}
for(const k of N.M.keys())if(!B.M.has(k))more++;
const got={빠짐:gone.length,정답:ans.length,물음:text.length};
console.log(`버전 ${ver(at(base))} → ${v}: 문제 ${B.M.size} → ${N.M.size}개. 빠짐 ${gone.length}, 정답 바뀜 ${ans.length}, 물음 바뀜 ${text.length}, 새로 넣음 ${more}. 풀이·힌트·틀린 보기 바뀜 ${why}(세기만 함)`);
const show=(t,l)=>l.length&&console.log(`  ${t}: ${l.slice(0,8).join(', ')}${l.length>8?` 밖에 ${l.length-8}개`:''}`);
show('빠진 문제',gone);show('정답이 바뀐 문제',ans);show('물음이 바뀐 문제',text);
const old=new Set(B.bad),fresh=N.bad.filter(x=>!old.has(x)),left=N.bad.filter(x=>old.has(x));
show('전부터 있던 결점(막지는 않음)',left);
if(fresh.length){show('새로 고장 난 문제',fresh);stop('멈춤: 고장 난 문제는 까닭을 적어도 통과하지 않음')}
if(gone.length+ans.length+text.length){
  const ok=JSON.parse(now('tools/content-ok.json')).find(o=>o.버전===v);
  if(!ok)stop(`멈춤: 일부러 바꾼 것이면 tools/content-ok.json에 {"버전":${v},"까닭":"…",${JSON.stringify(got).slice(1)} 을 더하세요`);
  if(!ok.까닭||Object.keys(got).some(k=>ok[k]!==got[k]))stop('멈춤: 적어 둔 개수와 실제로 바뀐 개수가 다르거나 까닭이 비었음');
  console.log('적어 둔 까닭: '+ok.까닭)}
console.log('내용 검사 통과');
