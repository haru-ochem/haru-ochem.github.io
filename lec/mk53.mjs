// 풀이 덧붙임: lec/53-*.txt(문제 번호|덧붙일 문장)를 qb의 풀이 끝에 더함. 이미 더한 것은 건너뜀. 쓰기: node lec/mk53.mjs <앱 폴더>
import fs from 'fs';const D=new URL('.',import.meta.url).pathname,A=(process.argv[2]||'/home/claude/app').replace(/\/$/,'')+'/qb/';const M={};
for(const f of fs.readdirSync(D).filter(f=>/^53-\d+\.txt$/.test(f)))for(const l of fs.readFileSync(D+f,'utf8').split('\n')){const i=l.indexOf('|');if(i<0)continue;const k=l.slice(0,i);if(M[k])console.log('두 번',k);M[k]=l.slice(i+1).trim()}
let n=0;const left=new Set(Object.keys(M));for(let u=1;u<=55;u++){const s=fs.readFileSync(A+u+'.js','utf8'),i=s.indexOf(']=')+2,e=s.lastIndexOf(']')+1,L=JSON.parse(s.slice(i,e));let ch=0;for(const o of L){const x=M[o.id];if(!x)continue;left.delete(o.id);if(o.e.includes(x))continue;o.e.push(x);ch++;n++}if(ch)fs.writeFileSync(A+u+'.js',s.slice(0,i)+JSON.stringify(L)+s.slice(e))}
console.log('덧붙임',n,'못 찾음',[...left].join(' '));
