# 30 vuotta peräkkäin satunnaisilla valinnoilla: ketju, lääkärien id:t ja talossaolovuodet, historia, tallennuksen koko, avaus uudella laitteella ja paluu vuosi kerrallaan.
# python3 kolmekymmenta.py [siemen] [vuosia] [väestö]
import sys
exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
S0=int(sys.argv[1]) if len(sys.argv)>1 else 1;Y=int(sys.argv[2]) if len(sys.argv)>2 else 30;VA=int(sys.argv[3]) if len(sys.argv)>3 else 12000
AP="""window.KM={er:[],o:[]};window.E=(t,n,x)=>{if(!t)KM.er.push(n+' '+JSON.stringify(x)?.slice(0,300))};window.sum=r=>[r.med,r.oms,r.x.pa,r.elo,r.la].join()"""
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[];c=b.new_context(viewport={'width':390,'height':860});g=c.new_page();g.set_default_timeout(0);g.on('pageerror',lambda e:er.append(str(e.stack)[:700]));g.route('**/*google*/**',lambda r:r.abort());U=__import__('pathlib').Path('tmp.html').resolve().as_uri();g.goto(U);g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V);ev(AP)
 ev("""(()=>{const rr=vuR(%d*7919);window.RR=n=>Math.floor(rr()*n);S.vae.pop=%d;johda();S.vah={vk1:75,vk2:100,vk3:75,vms:1};S.gok=1;S.lkr.lkv=25;S.sim={tva:30,sie:%d}})()"""%(S0,VA,S0))
 VUOSI="""(()=>{const R=RR,t0=performance.now(),n=vN();if(n>1){for(const z of vLaa().pa){const c={tee:[1,1,1,2,3][R(5)]};if(c.tee<3)c.kk=[12,0,0][R(3)];if(c.tee===2){c.l=R(4);c.vi=R(6)}S.vaih.c[z.g.id]=c}vSov();S.sis='vuo';S.cst=1;
  if(R(4)===0){const L=lkL().filter(g=>g.l>1);if(L.length)v2Tee('mer_'+L[0].id,1)}let z=0;const M=()=>lkL().filter(g=>!lkR(g));while(M().length&&z++<400){const g=M()[0],O=sjO(g);if(erO(g)&&!g.vu)v2Tee('mvu_'+g.id,1+R(5));else if(erO(g)&&g.te==null)v2Tee('mte_'+g.id,[0,3,6,9,12][R(5)]);else if(g.sj==null&&O.length>1)v2Tee('msj_'+g.id,O[R(O.length)]);else v2Tee('msa_'+g.id,R(3))}E(z<400,'tiedot '+n,0);
  /* pidä lääkärimäärä: palkkaa lisää kuten Henkilöstöhuoneessa */while(lkL().length<window.LN0){S.lkr.L.push(uusiL({l:R(4),ty:1,os:100,rl:1,...(0)}));const g=S.lkr.L.at(-1);if(g.l===1){g.vu=1;g.te=0;g.sj=0}smOh(0);smTay(0)}
  S.sis='vuo';S.cst=1;piirraK();v2Tee('sam',0,{dataset:{}});S.sis=0;S.vaih.tap=1+R(4);S.vaih.tas=1+R(3);E(v2Vh().includes('tas21')||n===2||!smOl().length,'tas21 puuttuu '+n,v2Vh())}else window.LN0=lkL().length;
 S.sim.tva=30;S.cok=1;S.sis='sim';smBk();S.sis=0;let z=0;while(z++<40){const r=smC(),e=r.ev[0];if(!e)break;smP.v0=e.ty==='k'?{lis:99}:{tee:e.ty==='s'?1+R(3):2+R(2),l:R(4),kk:[12,0][R(2)],os:100,sek:1,vj:1+R(2)};smP.sek=e.i!=null?smNyt(()=>smSek(e.id,e.e-1)):[];const m=smMod(e);if(!m){E(0,'ei mod',e);break}S.sim.mu=[...(S.sim.mu||[]),m]}
 S.sim.a1=1;S.bok=1;S.sis='sim';smBk();S.sis=0;const r=smC(),W=r.W,A=vAl();
 /* tase, id:t ja talossaolo */E(SMO.reduce((a,[k])=>a+r.x[k],0)===r.N0.uusi+r.N0.lis+r.N0.siir,'tase '+n,0);
 const nyt=r.D.map(x=>x.id),K=window.KID=window.KID||{};E(new Set(nyt).size===nyt.length,'sama id '+n,nyt);for(const x of r.D){const k=K[x.id];if(!k)K[x.id]={e:n,v:n,tv:vTv(x)},E(vTv(x)===0,'uuden tv '+n,[x.id,vTv(x)]);else{E(k.v===n-1||k.v===n,'id palasi käyttöön '+n,[x.id,k.v]);const d=vTv(x)-k.tv;E(k.v===n||d>0&&d<=1.001,'tv ei kasva '+n,[x.id,k.tv,vTv(x)]);k.v=n;k.tv=vTv(x)}}
 if(n===1){const J=jaU();if(J.U.length)S.vah.ja={k:jaK(),tap:3,tas:2,ker:{}}}
 for(const s of['vuo','vhl','sim'])if(n<4||n%%9===0||n===30){S.sis=s;const X=cur().X;for(let i=0;i<X.length;i++){S[cur().st]=i;piirraK();const t=$('sisa').innerText;E(!/NaN|undefined|Infinity/.test(t),'sivu '+s+X[i]+n,t.match(/.{30}(NaN|undefined|Infinity).{20}/s)?.[0]);if(n>2)E(!/oinen vuosi|oisen vuoden|oisena vuonna/.test(t),'vuoden nimi '+s+X[i]+n,t.match(/.{40}ois?[a-z]+ vuo.{20}/s)?.[0])}S.sis=0}
 const mo=[0,0,0,0,0,0,0],N=[0,0,0,0,0,0,0];for(let p=0;p<r.as.nP;p++)if(r.as.el[p]){N[r.as.ry[p]]++;mo[r.as.ry[p]]+=r.as.mo[p]}
 window.KMV=window.KMV||[];KMV.push(sum(r));return[n,Math.round(performance.now()-t0)+'ms','as',r.elo,'lääk',r.D.length,'ikä%%',N.map(x=>Math.round(x/r.elo*100)).join('/'),'monis',(mo.reduce((a,b)=>a+b)/r.elo*100).toFixed(0),'la',r.la.toFixed(2),'oms',(r.oms*100).toFixed(0),'tuttu',(r.HS.t/(r.HS.t+r.HS.v)*100).toFixed(0),'hs',r.hsO[2][0],'med',r.med.toFixed(1),'jono',r.pv.q[259],'päiv',r.paA.toFixed(2),(JSON.stringify(S).length/1024|0)+'kt'].join(' ')})()"""%()
 for n in range(1,Y+1):
  print(ev(VUOSI),flush=True)
  if n<Y:
   t=ev("(()=>{const t=performance.now();v2Al();S.sis=0;return [vN(),performance.now()-t]})()")
   if t[0]!=n+1:print('EI ALKANUT',t);break
 print('hitain:',ev("(()=>{const t=performance.now();SMC.clear();smC();return Math.round(performance.now()-t)+' ms / vuosi'})()"))
 print('avaus samalla laitteella',ev("[JSON.stringify(S).length/1024|0,S.hist.length,Object.keys(S.v1).length].join()"))
 js=ev("tall(),JSON.stringify(S)");open("tallennus.json","w").write(js);pk=g.evaluate("async()=>EV('(async()=>{const j=JSON.stringify(S),q=await paku(j),j2=j+j,q2=await paku(j2);return[JSON.stringify(q).length/1024|0,!!q.g,await pura(q)===j,JSON.stringify(q2).length/1024|0,!!q2.g,await pura(q2)===j2]})()')");print('pilveen kt, pakattu, sama, ja sama kaksi kertaa pidemmällä:',pk)
 K="""async uusi=>{const t=performance.now();const ok=await EV("vKet()");return[ok,Math.round(performance.now()-t),EV("[S.sis=0,smC(),sum(smC())][2]")===window.VIIM]}"""
 v=ev("KMV.at(-1)");HV=ev("KMV")
 g.wait_for_timeout(500);g.reload();g.wait_for_timeout(300);ev(AP);g.evaluate("v=>window.VIIM=v",v);print('sama laite [ok, ms, sama tulos]',g.evaluate(K,0))
 c2=b.new_context(viewport={'width':390,'height':860});g=c2.new_page();g.set_default_timeout(0);g.on('pageerror',lambda e:er.append(str(e.stack)[:700]));g.route('**/*google*/**',lambda r:r.abort());g.goto(U);g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",js);import time;g.reload();t0=time.time();g.wait_for_timeout(250);g.screenshot(path=f'km_lasketaan{S0}.png');g.wait_for_function("()=>document.getElementById('lask').hidden");print('uudella laitteella laskenta s',round(time.time()-t0,1));ev=lambda c:g.evaluate("c=>EV(c)",c);ev(AP);g.evaluate("v=>window.VIIM=v",v);print('uusi laite [ok, ms, sama tulos]',g.evaluate(K,1))
 # paluu vuosi kerrallaan
 n=Y;ok=0
 while n>max(1,Y-6):
  ev("v2Pal({dataset:{s:1}})");g.wait_for_function("()=>EV('!S.v1||vM.has(S.v1)')");n-=1;r=ev("(S.sis=0,smBk(),[vN(),S.sim.a1,S.hist?S.hist.length:0,sum(smC())])")
  if r[0]!=n or not r[1] or r[2]!=n-1 or r[3]!=HV[n-1]:print('PALUU',n,r,HV[n-1])
  else:ok+=1
 print('paluu ok',ok);print('KM virheet',ev("KM.er"));g.close()
 print(er)
