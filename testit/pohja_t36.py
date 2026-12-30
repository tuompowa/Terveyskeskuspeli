exec(open("pohja_t34.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
J="""(()=>{const L=S.lkr.L;S.jat.kaik=1.3;johda();Object.assign(L[10],{kk:6,al:0});Object.assign(L[13],{kk:4,al:2});S.lkr.lkv=40;for(const k in S.tyj.s)for(const i in S.tyj.s[k])if(+i===11&&S.tyj.s[k][i]===4095){S.tyj.s[k][11]=63;S.tyj.s[k][12]=4032}S.sim={tva:30,sie:3};S.vuo={...S.vuo,a1:1,a2:1};return JSON.stringify(S.tyj.s)})()"""
if __name__=='__main__':
 with P() as p:
  b=p.chromium.launch(channel='chrome');er=[];g=b.new_page();g.on('pageerror',lambda e:er.append(str(e.stack)[:900]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V);print(ev(J))
  print(ev("""(()=>{const o=[];let z=0;
  while(z++<25){const r=smC(),e=r.ev[0];if(!e)break;S.sim.a1=0;smP.v0=e.ty==='k'?{lis:z%2?(e.va?0:(smKal().v.vot[e.vk==='kii'?'vkr':'vor']||0)+.5):99}:e.ty==='s'?{tee:z%3?1:2,kk:3,l:0,os:80,sek:1}:{tee:z%2+2,l:z%4,kk:z%2?0:6,os:100,sek:1};smP.sek=e.i!=null?smNyt(()=>smSek(e.id,e.e-1)):[];const m=smMod(e);if(!m){o.push('EI MOD '+JSON.stringify([e,smP.v0]));break}
  S.sim.mu=[...(S.sim.mu||[]),m];const t0=performance.now(),q=smC(),dt=performance.now()-t0;let ero=0;for(const k of['Q','E','jo'])q[k].forEach((a,i)=>{for(let t=0;t<m.t;t++)if(a[t]!==r[k][i][t])ero++});for(const k of['pa','K','ho','yh'])for(let t=0;t<m.t;t++)if(q.pv[k][t]!==r.pv[k][t])ero++;r.D.forEach((_,i)=>{for(let s=0;s<m.t*2;s++)if(r.C.R[i][s]!==q.C.R[i][s])ero++});const s=SMO.reduce((a,[k])=>a+q.x[k],0)-q.N0.uusi-q.N0.lis;
  // katetaanko palvelut
  const pu=smSw(JSON.parse(JSON.stringify(smKal().v.st)),()=>SEK().filter(x=>x.y==='v'&&puuM(x)).map(x=>x.k+puuM(x)).join());let vik=0;q.D.forEach((x,i)=>{for(let u=m.t*2;u<520;u++){const on=x.pm>>VUP[u>>1].m&1;if(!on&&q.C.R[i][u]!==0)vik++}});
  o.push([VUP[m.t].d+'.'+(VUP[m.t].m+1),e.ty,e.vk||'',e.syy||'',JSON.stringify(smP.v0),'|',smTx(m),'| menneisyys ero',ero,'tase',s,'puuttuu',pu,'vika',vik,'n',q.D.length,'pa',q.x.pa,Math.round(dt)+'ms'].join(' '))}
  return o.join('\\n')})()"""));print(er)
