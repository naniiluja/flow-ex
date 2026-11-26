for(let k=0;k<14;k++){window.scrollBy(0,3000);await new Promise(r=>setTimeout(r,1000))}
const DR=/^(\d+ (giờ|ngày|phút|tuần)|\d{2}\/\d{2}\/\d{4})$/;
const num=s=>{s=s.replace(/,/g,'.');let m=1;if(/K$/.test(s)){m=1e3;s=s.slice(0,-1)}else if(/M$/.test(s)){m=1e6;s=s.slice(0,-1)}return Math.round(parseFloat(s)*m)};
const L=document.body.innerText.split('\n');const P=[];L.forEach((x,i)=>{if(DR.test(x)&&/^[\w.]+$/.test(L[i-1]||''))P.push(i)});
const out=[];P.forEach((p,n)=>{const end=n+1<P.length?P[n+1]-1:L.length;let blk=L.slice(p+1,end);
 let nums=[];while(blk.length&&/^[\d.,]+[KM]?$/.test(blk[blk.length-1])){nums.unshift(blk.pop())}
 out.push({u:L[p-1],d:L[p],likes:nums.length?num(nums[0]):0,text:blk.join(' ').replace(/\s+/g,' ').slice(0,230)})});
out.slice(0,1).concat(out.slice(1).sort((a,b)=>b.likes-a.likes).slice(0,14)).map(o=>`L${o.likes} @${o.u} ${o.d}: ${o.text}`)
