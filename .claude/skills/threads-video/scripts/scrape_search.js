const DR=/^(\d+ (giờ|ngày|phút)|\d{2}\/\d{2}\/\d{4})$/;
const num=s=>{s=s.replace(/,/g,'.');let m=1;if(/K$/.test(s)){m=1e3;s=s.slice(0,-1)}else if(/M$/.test(s)){m=1e6;s=s.slice(0,-1)}return Math.round(parseFloat(s)*m)};
const recent=d=>{if(/giờ|phút/.test(d))return true;let m=d.match(/^(\d+) ngày/);if(m)return +m[1]<=14;m=d.match(/^(\d{2})\/(\d{2})\/2026$/);return !!m&&m[2]==='11'&&+m[1]>=11};
const res={};
for(let k=0;k<9;k++){const L=document.body.innerText.split('\n');
 for(let i=1;i<L.length;i++){if(!DR.test(L[i]))continue;
  let u=null;for(let b=1;b<=3;b++){const c=L[i-b];if(c&&/^[\w.]+$/.test(c)&&c.length>2){u=c;break}} if(!u)continue;
  let j=i+1,t=[];while(j<L.length&&L[j]!=='Dịch'&&t.length<40){t.push(L[j]);j++}if(L[j]!=='Dịch')continue;
  const nums=[];for(let m=j+1;m<j+14&&nums.length<4;m++){const x=L[m];if(/^[\d.,]+[KM]?$/.test(x)){if(L[m+1]==='/')continue;nums.push(x)}else if(x==='/'){continue}else if(nums.length)break}
  if(nums.length<2)continue;res[u+L[i]]={d:L[i],u,likes:num(nums[0]),rep:num(nums[1]),t:t.join(' ').slice(0,90)}}
 window.scrollBy(0,2500);await new Promise(r=>setTimeout(r,1400))}
Object.values(res).filter(o=>recent(o.d)&&o.likes>=1500).sort((a,b)=>b.rep-a.rep).map(o=>`${o.d} L${o.likes} R${o.rep} @${o.u} ${o.t}`)
