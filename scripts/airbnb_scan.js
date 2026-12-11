// Airbnb scanner. Stored in the built-in browser's localStorage on he.airbnb.com as __abScan.
// Run on a search page: https://he.airbnb.com/s/{Resort}/homes?checkin=YYYY-MM-DD&checkout=YYYY-MM-DD&adults=2&currency=ILS
// with: await (new (Object.getPrototypeOf(async function(){}).constructor)(localStorage.__abScan))()
const sl=ms=>new Promise(r=>setTimeout(r,ms));
for(let k=0;k<16;k++){await sl(500);if([...document.querySelectorAll('[itemprop=itemListElement]')].some(c=>/סה"כ/.test(c.innerText)))break}await sl(600);
const u=new URL(location.href);const ss=decodeURIComponent(u.pathname.split('/')[2]||'').replace(/-/g,' ');
const seen=new Set(),out=[];
for(const c of document.querySelectorAll('[itemprop=itemListElement]')){const a=c.querySelector('a[href*="/rooms/"]');const m=a&&a.href.match(/rooms\/(\d+)/);if(!m||seen.has(m[1]))continue;seen.add(m[1]);
 const t=c.innerText;const pm=t.match(/([\d,]+)[^\d\n]{0,6}₪[^\n]{0,4}סה"כ/);if(!pm)continue;const price=+pm[1].replace(/,/g,'');
 const rm=t.match(/דירוג ממוצע של ([\d.]+)/);const rating=rm?+rm[1]:0;const nm=(c.querySelector('meta[itemprop=name]')||{}).content||'';
 const lines=t.split('\n').map(x=>x.trim()).filter(Boolean);const ti=lines.findIndex(x=>/^\d\.\d+ \(\d+\)$|^חדש$/.test(x));const title=(ti>=0?lines[ti+1]:nm)||nm;
 out.push({id:m[1],n:String(title).slice(0,50),p:price,sc:rating})}
const good=out.filter(x=>x.sc>=4.7||x.sc==0).sort((a,b)=>a.p-b.p);const ps=good.map(x=>x.p);
const res={ss,n:out.length,med:ps.length?ps[Math.floor(Math.min(ps.length,5)/2)]:0,c:good.slice(0,3),at:new Date().toISOString()};
localStorage.setItem('__ab_'+ss,JSON.stringify(res));
return JSON.stringify({ss,n:out.length,good:good.length,min:ps[0]||0,med:res.med,c0:good[0]&&good[0].n});
