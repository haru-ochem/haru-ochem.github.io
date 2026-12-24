import {all} from '/tmp/q.mjs';
const st={};for(const[u,q]of all){if(!Array.isArray(q.o)||q.t!=='choice'||q.o.length<3)continue;const L=q.o.map(o=>String(o[0]).length),m=L[q.a],r=Math.max(...L.filter((_,i)=>i!==q.a));const g=u>45?'new':'old';const s=st[g]??={n:0,l:0,s:0,big:[]};s.n++;if(m>r)s.l++;if(m<Math.min(...L.filter((_,i)=>i!==q.a)))s.s++;if(m>r*1.6&&m-r>12)s.big.push(q.id)}
for(const g in st)console.log(g,st[g].n,'longest',(st[g].l/st[g].n).toFixed(2),'shortest',(st[g].s/st[g].n).toFixed(2),'big',st[g].big.length,st[g].big.slice(0,60).join(' '));
