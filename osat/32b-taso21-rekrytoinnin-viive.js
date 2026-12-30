/* ---------- rekrytoinnin viive ----------
Perusjakauma: Pulse 2014 (Englanti, 180 terveysasemaa, jotka olivat saaneet uuden yleislääkäriosakkaan vuoden aikana): alle 1 kk 18 %, 1–2 kk 15 %, 2–3 kk 20 %, 3–6 kk 22 %, 6–12 kk 15 %, yli 12 kk 10 %.
Suomesta ei löytynyt lukua täyttöajasta. Järkevyystarkistus: lähtöjä 15 % vuodessa (Ellegård 2025) x keskimäärin noin 4,5 tyhjää kuukautta / 12 = 5,6 %; KT 1.10.2025: perusterveydenhuollon lääkärivaje 6,8 %.
Kertoimet ovat pelin arvioita. Viive arvotaan kerran lähtöä kohden: pelaajan valinta venyttää tai lyhentää samaa arvontaa.
Lähdöstä tiedetään kuukautta ennen, joten alle kuukauden haku ei jätä tyhjää kuukautta: tyhjät kuukaudet = kokonaisluku(hakuaika).
Päätös 'hak' {l,tyy,kk,os,sek,vi} jättää paikan auki. Kun lääkäri löytyy, vuosi pysähtyy (tapahtuma 'u') ja päätös 'uus' tuo hänet töihin. Vanhoissa tallennuksissa 'uus' on ilman hakua. Haun aikana lähteneen omalääkärin asukkaat odottavat uutta lääkäriä eikä heitä jaeta muille. Ilman hakua heidät jaetaan (vj, osa 33).
Vuodenvaihde: kesken oleva haku jatkuu (vLaa().ha, osa 36), ja vuodenvaihteessa päättyvän sopimuksen tilalle haettu lääkäri voi aloittaa kesken toisen vuoden (S.vaih.c[id].vi). */
RKJ=[[0,0],[1,.18],[2,.33],[3,.53],[6,.75],[12,.9],[24,1]],
rkQ=u=>{let j=1;while(j<RKJ.length-1&&u>RKJ[j][1])j++;const[a,p]=RKJ[j-1],[b,q]=RKJ[j];return a+(b-a)*(u-p)/(q-p)},
rkF=x=>{if(x>=24)return 1;let j=1;while(x>RKJ[j][0])j++;const[a,p]=RKJ[j-1],[b,q]=RKJ[j];return p+(q-p)*(x-a)/(b-a)},
/* tekijät: [nimi, kerroin] */
rkT=(l,rk)=>{const v=S.lkr,k=v.lkk??10,h=v.lkh??100;return[['Erikoislääkäri,Erikoistuva,YEK-lääkäri,Erikoistumaton'.split(',')[l],[1.25,1,.9,.75][l]],[TYY5[S.vae.typ??0].n,[.9,1,1.15,1.3,1.5][S.vae.typ??0]],['Koulutus ja ohjaus',(h<100?1.2:h>100?.9:1)*(k<10?1.1:k>10?.95:1)],['Pitkä jono',rk?1.2:1]]},
rkK=(l,rk)=>rkT(l,rk).reduce((t,x)=>t*x[1],1),
rkVi=(e,l,sie=S.sim.sie)=>Math.floor(rkQ(vuR((sie||1)*7919+e.t*131+e.id*17+11)())*rkK(l,e.rk)),
/* paikka on tyhjä kuukautena m */
rkTy=(x,m)=>x.lp!=null?m>=x.lp:x.ty===2&&m>=(x.al||0)+ikk14(x),
rkHa=id=>(S.sim.mu||[]).find(m=>m.ty==='hak'&&m.id===id),
/* haku, joka on vielä kesken vuoden lopussa */
rkKe=(id,mu=S.sim.mu||[])=>mu.find(m=>m.ty==='hak'&&m.id===id&&!mu.some(u=>u.k==='u|'+m.k)),
rkUu=(h,o)=>({ty:'uus',id:h.id,l:h.l,tyy:h.tyy,kk:h.kk,os:h.os,sek:h.sek,m0:h.e-1,...o}),
rkKk=n=>n===1?'kuukauden':n+' kuukautta',
/* arvio ennen päätöstä */
rkAr=(l,rk)=>{const k=rkK(l,rk),P=[1,4,7].map(x=>Math.round(rkF(x/k)*100)),L=[['Ei tyhjää kuukautta',P[0]],['Tyhjä 1–3 kk',P[1]-P[0]],['Tyhjä 4–6 kk',P[2]-P[1]],['Tyhjä yli 6 kk',100-P[2]]];return`<h3 style="margin-top:14px">Kuinka kauan paikka voi olla tyhjä?</h3><div class="lasku">${L.map(([n,x])=>`<div><span>${n}</span><b>${x} %</b></div>`).join('')}</div><p ${mut}>${rkT(l,rk).filter(x=>Math.abs(x[1]-1)>.001).map(([n,x])=>`${n} ${x>1?'pidentää':'lyhentää'} hakua noin ${Math.round(Math.abs(x-1)*100)} %.`).join(' ')} Lähtökohta on Englannista, ja vaikutukset ovat pelin arvioita.</p>`},
/* sama vuosi, jos haetut paikat olisivat täyttyneet heti */
rkEi=()=>{const mu=S.sim.mu||[],M=[];mu.forEach((m,i)=>{if(m.ty==='hak'){const u=mu.find(x=>x.ty==='uus'&&x.k==='u|'+m.k);M.push({...m,vi:0},rkUu(m,{k:'u|'+m.k,t:m.t,uid:u?u.uid:900+i,e:m.e,kk:m.kk&&m.kk+m.vi}))}else if(!(m.ty==='uus'&&m.k.startsWith('u|')))M.push(m)});S.sim.mu=M;try{return smC()}finally{S.sim.mu=mu}},
rkYh=r=>{const H=(S.sim.mu||[]).filter(m=>m.ty==='hak');if(!H.length)return'';const T=H.map(m=>[m,Math.min(m.vi,12-m.e)]),n=T.reduce((a,x)=>a+x[1],0),e=n?rkEi():null,D=smKal().C.D;return`<h3 style="margin-top:18px">Kuinka kauan paikat olivat tyhjinä?</h3><div class="lasku">${T.map(([m,k])=>`<div><span>${lnim(D.find(x=>x.id===m.id))} lopetti<small>${m.e+m.vi>11?'uutta ei löytynyt vuoden aikana':'uusi aloitti '+KKN[m.e+m.vi]+'kuussa'}</small></span><b>${k} kk</b></div>`).join('')}</div>${e?`<h3 style="margin-top:14px">Mitä tyhjä paikka maksoi?</h3><div class="ik20"><span></span><b>Vuotesi</b><b>Ilman tyhjiä kuukausia</b>${[['Käyntejä omalääkärillä',q=>N(q.x.vo)],['Omalääkärin osuus',q=>Math.round(q.oms*100)+' %'],['Odotus jonossa',q=>f1(q.med)+' vrk'],['Joka kymmenes odotti yli',q=>f1(q.p90)+' vrk'],['Ei saanut aikaa, päivystykseen',q=>N(q.x.pa)],['Luopui',q=>N(q.x.lu)]].map(([n,f])=>`<span>${n}</span><b>${f(r)}</b><b>${f(e)}</b>`).join('')}</div><p ${mut}>Oikealla on sama vuosi samoilla päätöksillä, jos uusi lääkäri olisi aloittanut heti. Odotus voi näyttää lyhyemmältä, kun osa ei mahdu jonoon lainkaan. Pieni ero voi olla sattumaa.</p>`:''}`},
