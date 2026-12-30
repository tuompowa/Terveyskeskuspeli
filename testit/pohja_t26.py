T=open("pohja_t10.py",encoding="utf-8").read().split("\n");exec("\n".join(T[:2]))
V1=V1.replace('"mit":{','"vei":{"k1":1,"k2":1,"pot":13,"osa":80,"koko":1040,"sim":1},"est":8,"eok":1,"eyh":1,"neu":{"thp":1.9,"tar":5,"saa":90,"pit":30,"var":20,"m1":1,"m2":1,"m3":1,"mal":3},"nst":9,"kou":{"thp":2.6,"tar":4,"saa":120,"pit":30,"var":20,"vso":6,"vta":2,"m1":1,"m2":1,"m3":1,"ala":3,"yla":1},"kst":9,"kok":1,"kyh":1,"asu":{"yks":4,"mto":0.65,"shy":1,"k1":1,"k2":1,"esu":1,"kie":2,"kpv":2,"kon":90,"m1":1,"m2":1,"m3":1,"laa":1},"pst":9,"pok":1,"pyh":1,"kot":{"kvi":7,"kpi":21,"shs":42,"t1":1,"t2":1,"t3":1,"t4":1,"kko":120,"kty":1,"vva":1.5,"m1":1,"m2":1,"m3":1,"laa":3},"hst":9,"hok":1,"hyh":1,"osk":{"on":2,"pka":26,"hmi":0.8,"sho":65,"ptl":18,"vuo":1,"hoa":13,"k1":1,"k2":1,"kta":1},"rst":6,"rok":1,"ryh":1,"kts":{"on":3,"k1":1,"k2":1,"knt":1,"kta":1},"ist":5,"iok":1,"iyh":1,"mpt":{"msh":2,"mps":1,"mpy":1,"mpa":0,"k1":1,"k2":1,"kse":2,"yta":20},"mst":6,"mok":1,"myh":1,"yhp":{"tuo":3,"yho":3,"kuv":1,"ovi":2,"kes":12,"shn":4.5},"yst":6,"yok":1,"yyh":1,"nok":1,"nyh":1,"mie":1,"mit":{"4":1,"5":1,"6":1,"7":1,"8":1,"9":1,"10":1,"11":1,"12":1,',1).replace('"vas":1','"vas":1,"va1":1,"va2":1')
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 for w,h,m in((390,860,1),(1100,800,0)):
  g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m)).new_page();g.set_default_timeout(12000);g.on('pageerror',lambda e:er.append(str(e.stack)[:500]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);F=[]
  def sh(k,y=None):
   if y is not None:g.evaluate("y=>sis.scrollTop=y",y)
   g.wait_for_timeout(300);q=f'{w}n_{k}.png';g.screenshot(path=q);F.append(q)
   if g.evaluate("/NaN|undefined|Infinity/.test(document.body.innerText)"):print('!!',k)
   o=g.evaluate("[sis.scrollWidth-sis.clientWidth,[...document.querySelectorAll('#sis button,#dlg button,.osa,.vuosi div,.kayt span')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,40))]")
   if o!=[0,[]]:print('yli',k,o)
  nx=lambda:g.click('#sisa [data-a=seu]')
  g.click('#tkys .go');print(g.inner_text('#tav').replace('\n',' '));g.evaluate("EV('S.jat.kaik=3;S.jat.oso=74;tavoite()')");sh('kart0');print(g.inner_text('#tav').replace('\n',' '));g.click('#menu');g.click('#dlg >> #dlg [data-pa=vas]');g.wait_for_selector('#sis:not([hidden])');sh('moi');nx();sh('pai0');g.click('[data-k=alk] >> nth=0');sh('pai1',150);sh('pai1b',600);g.click('[data-k=alk] >> nth=2');sh('pai2',150);sh('pai2b',600);nx();sh('tas',100);nx();g.click('[data-k=por] >> nth=2');sh('por',150);nx();g.click('[data-k=kii] >> nth=1');sh('kii',100);nx();sh('yht',100);print(g.inner_text('#sisa .tau').replace('\n',' '));nx();sh('mit');g.click('#jat');print(g.inner_text('#tav').replace('\n',' '));sh('kartta')
  g.click('#yht');sh('taulu');g.click('#dlg [data-pa=vas]');g.wait_for_selector('#sis:not([hidden])');print(g.inner_text('#sisa h2'))
  s=(300,662) if m else (396,288);n=8 if m else 5;o=Image.new('RGB',(n*(s[0]+4),((len(F)+n-1)//n)*(s[1]+4)))
  for i,q in enumerate(F):o.paste(Image.open(q).convert('RGB').resize(s,Image.LANCZOS),(i%n*(s[0]+4),i//n*(s[1]+4)))
  o.save(f'd{m}.png')
 print('reitit',g.evaluate("EV('PAIKAT.map(p=>!!etsi(...ovella(p))).join()')"),er)
 print(g.evaluate("""EV("(()=>{const o=[];for(const pot of[7,10,11,13,15,20])for(const po of[0,10,20])for(const al of[null,5,mahtuu(0),pot]){S.vei.pot=pot;S.vpv={por:po,alk:al,kii:30};sisaan('vas');for(let i=0;i<DPX.length;i++){S.dst=i;piirraK();if(/NaN|undefined|Infinity/.test(sisa.innerHTML)||al!=null&&/null/.test(sisa.innerHTML))o.push('BAD'+i)}if(al)o.push([pot,po,al,KTA.map((_,l)=>kpv(l)).join('/'),'yli',paiva(al,0).yli].join(' '))}return o.join('\\\\n')})()")"""))
