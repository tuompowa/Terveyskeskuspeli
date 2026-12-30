# hoitosuhteet omalääkäriin ja muihin sekä omalääkärin tuntemus: summat täsmäävät, konsultaatio ei kerrytä suhdetta, kiirevastaanotto kerryttää kuten muu käynti
exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[];g=b.new_context(viewport={'width':390,'height':860},device_scale_factor=2).new_page();g.on('pageerror',lambda e:er.append(str(e.stack)[:900]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V)
 print(ev("""(()=>{const o=[],s=a=>a.reduce((x,y)=>x+y,0);S.lkr.lkv=0;let vir=0;for(const v of[0,1,2])for(const raj of[4,8]){S.jat.raj=raj;S.vot=v?{vki:1,vkr:v,vke:v*20,vkn:1,vor:.5,voe:20}:{vki:2,vkn:1,vor:.5,voe:20};S.sim={tva:30,sie:11,mu:[],hil:{kii:1,kon:1,kiiV:1,konV:1}};const r=smC(),A=r.as;let t=0,kay=0,kon=0;for(let q=0;q<A.nP;q++){if(!A.el[q])continue;for(let k=q*4;k<q*4+4;k++){t+=A.rC[k];if(A.rC[k]%4)vir++}kon+=A.kN?A.kN[q]:0}const rv={};if(r.hsO){if(r.hsE+s(r.hsO.flat())!==r.elo)vir++;if(s(r.tun.j)!==r.tun.n||s(r.tun.L.map(z=>z.n))!==r.tun.n)vir++;if(r.tun.n+r.il!==r.elo)o.push('  väki '+[r.tun.n,r.il,r.elo]);if(r.x.Ko>r.x.K)vir++}
 o.push(['kiire',v,'raja',raj,'tuttu',(r.HS.t/(r.HS.t+r.HS.v)*100).toFixed(1),'oma%',(r.oms*100).toFixed(1),'Ko/K',r.x.Ko+'/'+r.x.K,'j',r.hsJ.j.join('/'),'hsO',JSON.stringify(r.hsO),'molemmat',r.hsM,'tun',r.tun&&r.tun.j.join('/'),'pa',r.paA.toFixed(3),'med',r.med.toFixed(1)].join(' '))}o.push('virheitä '+vir);return o.join('\\n')})()"""),er)
 if ev("typeof smTu==='function'"):
  ev("S.sis='sim';S.sim.a1=1;S.bst=3;$('sis').hidden=false;piirraK()");g.wait_for_timeout(300)
  g.locator('#sisa details').first.evaluate("e=>e.open=true")
  for i,t in enumerate(['Syntyikö hoitosuhteita?','Kuinka hyvin omalääkärit']):
   g.locator('h3',has_text=t).first.evaluate("e=>e.scrollIntoView({block:'start'})");g.wait_for_timeout(200);g.screenshot(path=f'hs{i}.png')
