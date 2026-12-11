const sl=ms=>new Promise(r=>setTimeout(r,ms));await sl(1200);
const u=new URL(location.href);const ss=u.searchParams.get('ss'),nf=u.searchParams.get('nflt')||'';const kind=/mealplan/.test(nf)?'hb':'apt';
const cards=[...document.querySelectorAll('[data-testid=property-card]')].slice(0,8).map(c=>{const q=s=>c.querySelector('[data-testid='+s+']');const pt=(q('price-and-discounted-price')||{}).innerText||'';const nums=(pt.match(/[\d,]+/g)||[]).map(x=>+x.replace(/,/g,''));const t=c.innerText;const lift=(t.match(/([\d.,]+\s?(?:ק''מ|מ'|km|m)) ממעלית/)||[])[1]||'';const sc=+(((q('review-score')||{}).innerText||'').match(/\d+(\.\d)?/)||[0])[0];const a=q('title-link');return{n:(q('title')||{}).innerText,p:nums.length?nums[nums.length-1]:0,sc,lift,url:a?a.href.split('?')[0]:''}}).filter(x=>x.p);
const total=(document.body.innerText.match(/נמצאו ([\d,]+) מקומות/)||[])[1]||'';
const tn=+String(total).replace(/,/g,'')||99;cards.splice(Math.min(cards.length,tn));
const ps=cards.map(c=>c.p).sort((a,b)=>a-b);const med=ps.length?ps[Math.floor(Math.min(ps.length,5)/2)]:0;
const res={ss,kind,total,med,cards,at:new Date().toISOString()};localStorage.setItem('__bk_'+ss+'_'+kind,JSON.stringify(res));
return JSON.stringify({ss,kind,total,n:cards.length,min:ps[0]||0,med});
