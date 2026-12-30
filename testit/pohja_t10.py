exec(open("pohja_t8.py",encoding="utf-8").read().split("with P() as p:")[0])
V1=V1.replace('"sai":{','"jok":1,"jyh":1,"jst":8,"jat":{"raj":8,"r1":1,"r2":1,"r3":1,"vas":1,"tut":1,"p1":1,"p2":1,"maa":2,"tav":2.2},"sai":{').replace('"mit":{"1":1,"2":1}','"mit":{"1":1,"2":1,"3":1}').replace('"raj":8,"r1":1,"r2":1,"r3":1,"se"','"se"')
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 for w,h,m in((390,860,1),(1100,800,0)):
  g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m)).new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:er.append(str(e.stack)[:500]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();F=[]
  def sh(k,y=None):
   if y is not None:g.evaluate("y=>sis.scrollTop=y",y)
   g.wait_for_timeout(250);q=f'{w}_{k}.png';g.screenshot(path=q);F.append(q)
   if g.evaluate("/NaN|undefined|Infinity/.test(document.body.innerText)"):print('!!',k)
   o=g.evaluate("[sis.scrollWidth-sis.clientWidth,[...document.querySelectorAll('#sis button,#dlg button,.osa,.vuosi div')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,20))]")
   if o!=[0,[]]:print('yli',k,o)
  nx=lambda:g.click('#sisa [data-a=seu]')
  print(g.inner_text('#tav').replace('\n',' '));g.click('#menu');g.click('#dlg [data-pa=vei]');g.wait_for_selector('#sis:not([hidden])');sh('moi');nx();sh('pai');g.click('[data-a=pva] >> nth=2');sh('pai1',150)
  g.evaluate("()=>{const l=li_pot;l.value=26;l.dispatchEvent(new Event('input',{bubbles:true}));l.dispatchEvent(new Event('change',{bubbles:true}))}");g.evaluate("()=>{const l=li_len;l.value=20;l.dispatchEvent(new Event('input',{bubbles:true}));l.dispatchEvent(new Event('change',{bubbles:true}))}");sh('yli',300);print(g.inner_text('[data-a=seu]'));g.click('[data-a=pva] >> nth=1');nx();sh('vuo');g.click('[data-k=osa][data-v="80"]');sh('vuo1',100);nx();sh('koko');g.click('[data-k=koko] >> nth=1');sh('koko1',150);sh('koko2',520);g.click('[data-k=koko] >> nth=2');sh('koko3',150);g.click('[data-k=koko] >> nth=1');nx();sh('yht',100);print(g.inner_text('#sisa dl').replace('\n',' '));nx();sh('mit');g.click('#jat');sh('kartta');g.click('#yht');sh('taulu');g.click('#jat')
  s=(240,529) if m else (396,288);n=8 if m else 5;o=Image.new('RGB',(n*(s[0]+4),((len(F)+n-1)//n)*(s[1]+4)))
  for i,q in enumerate(F):o.paste(Image.open(q).convert('RGB').resize(s,Image.LANCZOS),(i%n*(s[0]+4),i//n*(s[1]+4)))
  o.save(f'm{m}.png')
 print('reitit',g.evaluate("EV('PAIKAT.map(p=>!!etsi(...ovella(p))).join()')"),er)
