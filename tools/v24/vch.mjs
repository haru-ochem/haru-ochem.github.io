// 변형 유형마다 전공책의 어느 장 문제에서 나왔는지 (장 끝 문제가 가리키는 유형과 개념을 셈)
import fs from'fs';import vm from'vm';const w={};w.window=w;vm.createContext(w);const A='/home/claude/app/',V0=fs.readFileSync(A+'vbn.js','utf8').replace(/\n?\/\/ 유형마다 장[\s\S]*$/,'');vm.runInContext(V0+';this.VF=VF',w);for(let i=1;i<=55;i++)vm.runInContext(fs.readFileSync(A+'qb/'+i+'.js','utf8'),w);
const V=w.VF,vote={},at=(t,c)=>Object.keys(V).filter(k=>V[k][2].some(x=>x[0]===+t+1&&x[1]===c)),add=(k,c,n)=>{(vote[k]??={})[c]=(vote[k][c]||0)+n};
for(const t in w.QBD)for(const q of w.QBD[t])if(q.bk){const c=+q.bk.split('-')[0];for(const k of(q.v||[]).slice(0,3))V[k]&&add(k,c,3);for(const k of at(t,q.c))add(k,c,1)}
const fix={sigpi:1,fcwhich:2,piface:1,rxok:9,combi:21,hrms:12,enzkin:26,repl:28},R={};for(const k in V){const c=fix[k]??+Object.entries(vote[k]).sort((a,b)=>b[1]-a[1])[0][0];(R[c]??=[]).push(k)}
fs.writeFileSync(A+'vbn.js',V0.trimEnd()+'\n// 유형마다 장: 전공책 장 → 변형 유형. tools/v24/vch.mjs가 만듦\nconst VCH='+JSON.stringify(R)+';\n');console.log(Object.keys(R).length,Object.values(R).flat().length,V.combi)
