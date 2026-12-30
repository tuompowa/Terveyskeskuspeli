from playwright.sync_api import sync_playwright as P
from PIL import Image
src=open('index.html',encoding='utf-8').read().replace('/* TESTI */','window.EV=c=>eval(c);');open('tmp.html','w',encoding='utf-8').write(src)
V1='{"v":1,"me":"Hanna","o":{"sk":1,"h":1,"hc":2,"pv":4,"gl":1,"pa":0},"tk":"Kettukallio","x":10,"y":26,"d":"u","on":1,"tar":1,"nah":{},"vok":1,"vst":8,"vyh":1,"sis":0,"zm":1,"mit":{"1":1,"2":1},"sok":1,"syh":1,"sst":7,"sai":{"ind":117,"tup":1,"lih":2,"vai":9,"d0":117,"d1":150,"d2":117,"d3":117,"d4":117,"d5":117,"raj":8,"r1":1,"r2":1,"r3":1,"se":{"0":1}},"vae":{"nimi":"Kuusivaara","typ":3,"pop":10000,"arv":14,"ika":33.1,"suk":49,"syn":1.3,"kuo":1,"muu":-5,"yks":0,"kou":1,"tyo":2,"kie":1}}'
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 for w,h,m in((390,900,1),(1100,800,0)):
  c=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m));g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:er.append(str(e.stack)[:500]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();F=[]
  def sh(k,y=None):
   if y is not None:g.evaluate("y=>sis.scrollTop=y",y)
   g.wait_for_timeout(250);q=f'{w}_{k}.png';g.screenshot(path=q);F.append(q)
   if g.evaluate("/NaN|undefined|null/.test(document.body.innerText)"):print('!!',k)
   o=g.evaluate("[sis.scrollWidth-sis.clientWidth,[...document.querySelectorAll('#sis button,#dlg button,.osa,.rivi,.vuosi div,.rei p')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,20))]")
   if o!=[0,[]]:print('yli',k,o)
  nx=lambda:g.click('#sisa [data-a=seu]')
  print(g.inner_text('#tav').replace('\n',' '));g.evaluate("EV('sisaan(\"ami\")')");print('Amina:',g.inner_text('#sisa h2'));g.click('[data-a=ulos]')
  g.click('#menu');g.click('#dlg [data-pa=aune]');g.wait_for_selector('#sis:not([hidden])');sh('moi');nx();print(g.inner_text('#sisa h2'),g.inner_text('#n_raj'));nx();sh('suh',300);nx()
  sh('vas');g.click('#van');g.wait_for_timeout(9000);sh('vas1',200);g.click('#van');sh('vas2',500);nx();sh('tut');g.click('#tun');g.wait_for_timeout(2600);sh('tut1',200 if m else 150);g.wait_for_selector('text=10 vuotta kului');sh('tut2',0);sh('tut3',330);nx()
  sh('reit');g.click('[data-a=rei][data-v="1"]');g.wait_for_timeout(2000);sh('reit1',200);g.click('[data-a=rei][data-v="2"]');g.wait_for_timeout(2000);sh('reit2',200);nx();sh('maat');sh('maat1',400);g.click('[data-a=maa][data-v="2"]');sh('maat2',250);nx();sh('tav');g.click('[data-k=tav][data-v="2.2"]');sh('tav1',250);nx();sh('yht',200);nx();sh('mit');g.click('#men');g.wait_for_selector('#tkn');sh('tyo');g.click('#jat');sh('pilari');g.click('#yht');sh('taulu');g.click('#jat');print(g.inner_text('#tav').replace('\n',' '))
  s=(240,554) if m else (396,288);n=8 if m else 5;o=Image.new('RGB',(n*(s[0]+4),((len(F)+n-1)//n)*(s[1]+4)))
  for i,q in enumerate(F):o.paste(Image.open(q).convert('RGB').resize(s,Image.LANCZOS),(i%n*(s[0]+4),i//n*(s[1]+4)))
  o.save(f'm{m}.png')
 print('väki',g.evaluate("EV('[.9,1.5,2.2,3,4].map(x=>x+JSON.stringify(lasku(vaki(10,x*.75)))).join()+\" ka \"+(VK.P.reduce((t,p)=>t+p.w,0)/240).toFixed(2)+\" perheitä \"+VK.F.length')"),er)
