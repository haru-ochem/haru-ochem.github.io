import fs from 'fs';import {all} from '/tmp/q.mjs';
const M=new Map(fs.readFileSync('/tmp/short.txt','utf8').trim().split('\n').map(l=>{const p=l.split('|');return[p[0],[p[1],p[2]]]}));
let n=0;const W=process.argv[2]==='-w';
for(let u=1;u<=55;u++){const f=`/home/claude/app/qb/${u}.js`;let t=fs.readFileSync(f,'utf8'),i=t.indexOf(']=')+2,L=JSON.parse(t.slice(i).replace(/;\s*$/,'')),ch=0;
 for(const q of L){const m=M.get(q.id);if(!m)continue;M.delete(q.id);const o=q.o[q.a];if(q.o.some((x,k)=>k!==q.a&&x[0]===m[0]))console.log('겹침',q.id);if(process.argv[2]==='-s')console.log(q.id,'|',o[1],'|',(q.e||[]).join(' '));o[0]=m[0];o[1]=m[1];ch=1;n++}
 if(ch&&W)fs.writeFileSync(f,t.slice(0,i)+JSON.stringify(L)+';\n')}
console.log(n,'남음',[...M.keys()].join(' '));
