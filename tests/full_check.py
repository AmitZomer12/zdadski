import asyncio,json,re,sys
from playwright.async_api import async_playwright
src=open('/home/claude/ski/index.html').read()
a="/* ---------- STATE ---------- */"
src=src.replace(a,"window.__X={cost:(...a)=>cost(...a),R:()=>R,readQ:()=>readQ(),evalAll:(q)=>evalAll(q)};\n"+a,1)
open('/home/claude/ski/_t.html','w').write(src)
CC=['BG','GE','FR','AT','IT','AD','CH','RO','PL','SK','RS','ES','DE']
SC={
 'A 2ad זולה ינואר':dict(dep='2027-01-17',ret='2027-01-24',ad='2',kd='0',pr='0'),
 'B 1ad מלון':dict(dep='2027-01-24',ret='2027-01-31',ad='1',kd='0',pr='2'),
 'C 2+2 ילדים פברואר':dict(dep='2027-02-14',ret='2027-02-21',ad='2',kd='2',pr='1'),
 'D 5ad 4 לילות מרץ':dict(dep='2027-03-04',ret='2027-03-08',ad='5',kd='0',pr='0'),
 'E סנובורד ציוד משלי בלי מזוודה':dict(dep='2027-01-10',ret='2027-01-17',ad='2',kd='0',pr='1',sp='sb',gear='own',bag=False),
 'F תקציב 3000':dict(dep='2027-01-17',ret='2027-01-24',ad='2',kd='0',pr='0',bd='3000'),
 'G קצה עונה אפריל':dict(dep='2027-04-18',ret='2027-04-25',ad='2',kd='0',pr='0'),
 'H דצמבר מוקדם':dict(dep='2026-12-06',ret='2026-12-13',ad='2',kd='0',pr='0'),
 'I עם עצירה':dict(dep='2027-01-16',ret='2027-01-23',ad='2',kd='0',pr='0',conn=True),
}
issues=[];hosts=set();summary=[]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1280,'height':900})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/_t.html');await pg.wait_for_timeout(300)
    for c in CC:
      for sn,st in SC.items():
        s=dict(lv='int',sp='ski',gear='rent',fx='0',days=None,bd='')
        s.update(st);s['cc2']=[c];s['added']=CC[7:]
        bag=s.pop('bag',True);s['bag']=bag
        if s['days'] is None: s.pop('days')
        await pg.evaluate("s=>localStorage.setItem('skiFinder.v1',JSON.stringify(s))",s)
        await pg.reload();await pg.wait_for_timeout(1100)
        r=await pg.evaluate("""()=>{const out={txtBad:null,cards:[]};const T=document.body.innerText;const m=T.match(/.{0,40}(NaN|undefined|Infinity|\\bnull\\b|\\[object).{0,40}/);if(m)out.txtBad=m[0];
          const q=window.__X.readQ();out.q={ad:q.ad,kd:q.kd,n:q.n,dep:new Date(q.dep.getTime()-q.dep.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
          const list=window.__X.evalAll(q).slice?window.__X.evalAll(q):[];
          const cards=[...document.querySelectorAll('.card')].slice(0,2);
          for(const cd of cards){const id=cd.querySelector('details')?.dataset.id;const r=window.__X.R().find(x=>x.id==id);
            const res={id,checks:[]};const P=q.ad+q.kd;
            for(let t=0;t<4;t++){const c=window.__X.cost(r,q,q.dep,t);const sum=c.parts.reduce((a,b)=>a+b,0);
              if(Math.abs(sum-c.tot)>1)res.checks.push('sum!=tot t'+t);if(!(c.pp>0)||!isFinite(c.pp))res.checks.push('bad pp t'+t+' '+c.pp);
              if(c.parts.some(v=>!isFinite(v)||v<0))res.checks.push('bad part t'+t+' '+c.parts.map(Math.round));
              if(!isFinite(c.ag))res.checks.push('bad ag');res['t'+t]=Math.round(c.pp);res['ag'+t]=Math.round(c.agpp)}
            cd.querySelector('details').open=true;
            res.links=[...cd.querySelectorAll('a')].map(a=>a.href);
            res.gw=window.__X.cost(r,q,q.dep,0).gw.code;
            out.cards.push(res)}
          out.tips=[...document.querySelectorAll('.ti')].map(e=>e.innerText.split('\\n')[0]);
          out.ncards=document.querySelectorAll('.card').length;out.over=document.querySelectorAll('.card.over').length;
          return out}""")
        if r['txtBad']: issues.append((c,sn,'text: '+r['txtBad']))
        q=r['q']
        for cd in r['cards']:
          for ch in cd['checks']: issues.append((c,sn,cd['id'],ch))
          for u in cd['links']:
            hosts.add(re.sub(r'^https?://([^/]+).*',r'\1',u))
            if 'booking.com/searchresults' in u:
              if f"checkin={q['dep']}" not in u: issues.append((c,sn,cd['id'],'booking date mismatch',u[:120]))
              if f"group_adults={q['ad']}" not in u: issues.append((c,sn,cd['id'],'booking adults',u[:140]))
              if q['kd'] and 'age=' not in u: issues.append((c,sn,cd['id'],'booking kids without age',u[:160]))
            if 'airbnb' in u and '/s/' in u:
              if f"adults={q['ad']}" not in u: issues.append((c,sn,cd['id'],'airbnb adults',u[:140]))
              if f"checkin={q['dep']}" not in u: issues.append((c,sn,cd['id'],'airbnb date',u[:140]))
            if 'travel/flights' in u and q['dep'] not in u: issues.append((c,sn,cd['id'],'flight date',u[:160]))
        summary.append((c,sn,r['ncards'],r['over'],[(cd['id'],cd['gw'],cd['t0'],cd['t1'],cd['t2'],cd['t3'],cd['ag1']) for cd in r['cards']],r['tips'][:3]))
    print('JS errors:',errs[:5])
  json.dump({'issues':issues,'hosts':sorted(hosts),'summary':summary},open('/tmp/t/out.json','w'),ensure_ascii=False,indent=0)
asyncio.run(main())
