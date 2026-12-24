import {all} from '/tmp/q.mjs';
// 끝소리 받침 없는 영어 꼬리
const V=/(hyde|ide|ate|ite|ure|ether|ester|acid|ase|ose|ene ?oxide|epoxide|radical ?x|enolate|polymer|isomer|isomers|flip|carbene|diene)$/i;
const noB=/(hyde|ide|ate|ite|ture|ether|ester|acid|ase|ose|polymer|omers?|zyme ?x)$/i; // 받침 없음
const yesB=/(ane|ene|yne|one|ine|ol|al|yl|ion|ium|gen|on|an|orbital|mechanism|amine|enol|thiol|phenol|ketone|alkane|alkene|alkyne)$/i; // 받침 있음
const seen={};
function scan(id,s){ if(typeof s!=='string')return;
 for(const m of s.matchAll(/([A-Za-z]+)(\([^()가-힣]*(?:\([^()]*\)[^()]*)*\))?(이에요|예요|이라|으로|이|가|은|는|을|를|과|와|로)(?=[\s.,)]|$)/g)){
  const w=m[1],j=m[3];
  const need= noB.test(w)?0: yesB.test(w)?1:-1; if(need<0)continue;
  const has={이에요:1,으로:1,이:1,은:1,을:1,과:1,예요:0,가:0,는:0,를:0,와:0}[j]; if(has===undefined)continue;
  if(j==='으로'&&/[lL]$/.test(w)&&need){} 
  if(has!==need) (seen[w+'|'+j]??=[]).push(id+': '+s.slice(Math.max(0,m.index-15),m.index+m[0].length+10));
 }}
for(const [u,q] of all){ scan(q.id,q.ko);scan(q.id,q.h);(q.e||[]).forEach(x=>scan(q.id,x));(q.o||[]).flat(3).forEach(x=>scan(q.id,x));}
for(const k in seen)console.log(k,seen[k].length,seen[k].slice(0,2).join(' // '));
