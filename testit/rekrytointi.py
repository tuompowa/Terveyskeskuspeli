# rekrytoinnin viive: jakauma, tekijät, tyhjän paikan vaikutus jonoihin ja omalääkärikäynteihin, uuden aloitus
exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[];g=b.new_page();g.on('pageerror',lambda e:er.append(str(e.stack)[:900]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V)
 print(ev("""(()=>{const o=[];let vir=0;const ok=(b,n)=>{if(!b)vir++;return n+' '+(b?'OK':'VIRHE')};
 // 1) arvottu jakauma vastaa näytettyä arviota
 for(const[l,rk,typ]of[[1,0,1],[0,0,0],[0,1,4],[3,0,0]]){S.vae.typ=typ;const c=[0,0,0,0],M=20000;let s=0;for(let i=1;i<=M;i++){const v=rkVi({id:i%30+1,t:(i%11)*21,rk},l,i*13);s+=Math.min(v,24);c[v<1?0:v<4?1:v<7?2:3]++}const k=rkK(l,rk),F=[1,4,7].map(x=>rkF(x/k)),w=[F[0],F[1]-F[0],F[2]-F[1],1-F[2]];o.push(ok(w.every((x,i)=>Math.abs(x-c[i]/M)<.015),['jakauma',ryhT(l),TYY5[typ].n,'kerroin',k.toFixed(2),'| arvottu',c.map(x=>(x/M*100).toFixed(0)).join('/'),'laskettu',w.map(x=>(x*100).toFixed(0)).join('/'),'| keskiarvo',(s/M).toFixed(1),'kk'].join(' ')))}
 S.vae.typ=0;
 // 2) tyhjä paikka: sama lähtö, eri viiveet
 S.lkr.lkv=95;for(const kaik of[1,3]){S.jat.kaik=kaik;johda();let kpl=0;const su={0:[],3:[],8:[]};
 for(let sie=1;sie<400&&kpl<12;sie++){S.sim={tva:30,sie,mu:[],hil:{kii:1,kon:1,kiiV:1,konV:1}};const r=smC(),e=r.ev[0];if(!e||e.ty!=='l'||r.D[e.i].rl!==1||e.e>3)continue;kpl++;const q=r.O.find(q=>r.ow(q,e.t)===e.i);
 for(const vi of[0,3,8]){S.sim.mu=[];smP.v0={tee:2,l:0,kk:0,os:100,sek:1};smP.sek=smNyt(()=>smSek(e.id,e.e-1));const h={...smMod(e),vi};S.sim.mu=[h];const u=smC().ev.find(x=>x.ty==='u');if(!u||u.e!==e.e+vi||VUP[u.t].m!==e.e+vi-1){vir++;o.push('VIRHE aloitus '+[vi,u&&u.e]);continue}const m=smMod(u);S.sim.mu=[h,m];if(/undefined|NaN/.test(smTx(h)+smTx(m)))vir++;const a=smC(),i0=a.D.findIndex(x=>x.id===h.id),i1=a.D.findIndex(x=>x.id===m.uid);
  for(let s=0;s<520;s++){const k=VUP[s>>1].m;if(k>=e.e&&a.C.R[i0][s]!==0||k<e.e+vi&&a.C.R[i1][s]!==0){vir++;o.push('VIRHE vuoroja tyhjänä aikana');break}}
  let om=0;for(let t=0;t<260;t++)if(VUP[t].m>=e.e&&VUP[t].m<e.e+vi)om+=a.jo[q][t]+a.sy[q][t];if(om){vir++;o.push('VIRHE tyhjään jonoon tuli potilaita '+om)}
  const pu=smSw(JSON.parse(JSON.stringify(smKal().v.st)),()=>SEK().filter(x=>x.y==='v'&&puuM(x)).length);if(pu){vir++;o.push('VIRHE palvelu ilman tekijää')}
  const ta=SMO.reduce((x,[k])=>x+a.x[k],0)-a.N0.uusi-a.N0.lis;if(ta){vir++;o.push('VIRHE tase')}
  let jo=0,n=0;for(let t=0;t<260;t++)if(VUP[t].m>=e.e&&VUP[t].m<e.e+8)for(const k of a.O)if(k!==q&&!VUP[t].p){jo+=a.E[k][t];n++}su[vi].push([a.x.vo+a.x.Ko,a.oms*100,jo/n,a.med,a.x.pa+a.x.lu]);
  if(vi===8){const w=rkEi();S.sim.mu=[{...h,vi:0},rkUu(h,{k:'u|'+h.k,t:h.t,uid:m.uid,e:h.e})];const z=smC();if(w.x.vo!==z.x.vo||w.med!==z.med){vir++;o.push('VIRHE vertailu')}}}}
 const ka=v=>[0,1,2,3,4].map(j=>su[v].reduce((a,x)=>a+x[j],0)/su[v].length),K={0:ka(0),3:ka(3),8:ka(8)};for(const v of[0,3,8])o.push('tavoite '+kaik+', tyhjänä '+v+' kk ('+kpl+' vuotta): käyntejä omalääkärillä '+K[v][0].toFixed(0)+', osuus '+K[v][1].toFixed(1)+' %, muiden jono '+K[v][2].toFixed(1)+' vrk, odotus '+K[v][3].toFixed(1)+' vrk, ei aikaa '+K[v][4].toFixed(0));
 o.push(ok(K[0][0]>K[3][0]&&K[3][0]>K[8][0]&&K[8][2]>K[0][2],'vaikutus kasvaa viiveen mukana'))}
 // 3) haku, joka ei pääty vuoden aikana: asukkaat odottavat, eikä heitä jaeta
 S.sim.mu=[];const e=smC().ev[0];if(e.ty==='l'){smP.v0={tee:2,l:0,kk:0,os:100,sek:1};smP.sek=[];S.sim.mu=[{...smMod(e),vi:12}];let z=0;while(z++<30){const x=smC().ev[0];if(!x)break;smP.v0={tee:3,vj:1};smP.vj=0;S.sim.mu=[...S.sim.mu,x.ty==='u'?smMod(x):{k:x.k,t:x.t,ty:x.ty==='l'?'lop':'ei',id:x.id,e:x.e}]}const u=jaU(),r=smC();o.push(ok(!r.ev.length&&(r.D[e.i].rl!==1||u.wa>0),'haku kesken vuoden lopussa, odottaa '+u.wa))}
 o.push('virheitä '+vir);return o.join('\\n')})()"""),er)
