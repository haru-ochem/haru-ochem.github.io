// 전하는 위 첨자(Br⁻, H⁺, Mg²⁺), 결합은 긴 줄(C–H, –CH2–)로 바꿔 적음. 문제 자료에는 자판 글자(-, +)로 적혀 있음
const CEL='Ar|Cl|Br|Na|Li|Mg|Al|Fe|Os|Hg|Cr|Mn|Zn|Pd|Pt|Cu|Sn|Ce|Ag|Cs|Si|Ti|Ca|Ph|Et|Me|Bu|Ac|Ts|Ms|Tf|Cp|Nu|Pr|LG|NAD|R\'?|[CHNOSPFIKBDAXEM]',
  CT0=new RegExp(`(?<![\\w\\u2080-\\u2089.'])((?:[tni]-|tert-)?(?:[(\\[]?:?(?:${CEL})\\d{0,2}:?[)\\]]?\\d{0,2}[=≡:]?)+)([-−+])(?=[\\s,.;:)\\]?!"'/>|가-힣→⇌↔←⟶≫≪]|$)`,'g'),
  CNAME=/^( ?(말단|선택|공격|첨가|acyl|alkyl|성격|방향|값|치환|양성자화|당|계열|으로 적|를 쓰|를 붙|접두|또는 N)|\)?(이성질|거울상))/,CBOND=/^( ?(결합|다리|치환기|bond|linkage|group|기를 뜻))/,
  CBB=/(?<![\w)'–\-\u2060])([CHNOSPFIB]|Br|Cl|Mg|Li|Si|Cu)((?:-(?:[CHNOSPFIB]|Br|Cl|Mg|Li|Si|Cu))+)(?![\w(\-−+⁺⁻=≡'])/g;
const chgM=new Map(),chg=t0=>{let t=String(t0);if(!/[-–−+]/.test(t))return t;const c=chgM.get(t);if(c!=null)return c;
  t=t.replace(CT0,(m,x,s,at)=>{const pre=t.slice(0,at),b=pre.at(-1)||'',atom=/[\w)\]:'][-–−]$/.test(pre),af=t.slice(at+m.length);
    if(/^\([RSEZ]\)$|^[RSEZ]\)$|^C\d$/.test(x)&&!/^ ?(가|나|이온)/.test(af)||s!=='+'&&/^[CNOSDA]$/.test(x)&&CNAME.test(af)||/^[CNOS]$/.test(x)&&/^(,| 및|와|과| ?\/)? ?(and |or |또는 )?[CNOS]-/.test(af))return m;
    if(s==='-'){const open=x.split('(').length>x.split(')').length,ox=/(^|[^C])(O|S|OH|OR|O:\]|S:\]|C≡C:|AlH3|N=N)$/.test(x),salt=/(COO|CO2|SO3)$/.test(x);let bond;
      if(/[-–−]/.test(b)&&!/[+⁺][-–−]$/.test(pre))bond=!(salt||x==='OH'||ox&&atom&&!CBOND.test(af)||open);
      else if(/[≡=]/.test(b))bond=!/[+⁺]\)?[=≡]$/.test(pre)&&!open;
      else bond=/=CH$/.test(x)||CBOND.test(af);
      if(bond)return x+'–'}
    const e=s==='+'?'⁺':'⁻',v=x.match(/^([(\[]?)(Mg|Hg|Ca|Fe|Cu|Zn|Al|Pd|Pt|Cr|Ti|Mn|Sn|Ce|O|S)([234])$/);
    return v&&(s==='+'||/^[OS]$/.test(v[2]))?v[1]+v[2]+'²³⁴'[v[3]-2]+e:x+e})
   .replace(/([NPOSC])\+(?=[=≡]|R\d|\((?:C|M|R|O|H)|[-–−]O)/g,'$1⁺').replace(/\^([2-4])([-−+])(?!\d)/g,(m,n,s)=>'²³⁴'[n-2]+(s==='+'?'⁺':'⁻')).replace(/\(M\+(\d)\)\+/g,'(M+$1)⁺').replace(/(?<![A-Za-z])e-(?=[\s,.;)]|$)/g,'e⁻').replace(/δ([-−+])(?!\d)/g,(m,s)=>s==='+'?'δ⁺':'δ⁻')
   .replace(/–(?=[A-Z(])/g,'–\u2060')
   .replace(CBB,(m,a,r)=>a+r.replace(/-/g,'–\u2060'));
  if(chgM.size>4000)chgM.clear();chgM.set(t0,t);return t};
