// 표 이름과 칸 이름이 바뀐 것: 새것 → 옛것 (외운 기록을 잇기 위함)
const fs=require('fs');const L=d=>{const R=f=>fs.readFileSync(d+f,'utf8').replace(/^'use strict';/,'');const m=(R('ref.js')).match(/const TABLES=\[[\s\S]*?\];\n/)[0],n=R('ref23.js').match(/TABLES\.push\([\s\S]*?\}\);/)[0];return new Function(m+n+'return TABLES')()};
const A=L('/home/claude/app_v26_backup/'),B=L('/home/claude/app/');const O={};
B.forEach((x,k)=>{const o=A[k],m={};x.h.forEach((v,i)=>v!==o.h[i]&&(m[v]=o.h[i]));x.r.forEach((r,i)=>r.forEach((v,j)=>v!==o.r[i][j]&&(m[v]=o.r[i][j])));if(x.n!==o.n||Object.keys(m).length)O[x.n]=[o.n,m]});
let s=fs.readFileSync('/home/claude/app/ref23.js','utf8');s=s.replace(/\n\/\/ 옛 표 이름[\s\S]*$/,'').trimEnd()+'\n// 옛 표 이름과 칸: 외운 기록을 이음\nconst OLDT='+JSON.stringify(O)+';\n';fs.writeFileSync('/home/claude/app/ref23.js',s);console.log(Object.keys(O).length);
