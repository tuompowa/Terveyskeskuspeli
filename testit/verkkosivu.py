# julkaistava sivu: aja ensin python koonti.py ja python verkkosivu.py. Pelin tallennus luetaan tiedostosta tallennus.json, jonka kolmekymmenta.py tekee
import json,shutil,subprocess,tempfile,time,sys
from pathlib import Path
W=tempfile.mkdtemp();shutil.copytree(Path(__file__).resolve().parent.parent/'sivusto',W+'/terveyskeskuspeli')
from playwright.sync_api import sync_playwright as P
srv=subprocess.Popen([sys.executable,'-m','http.server','8123','-d',W],stderr=subprocess.DEVNULL);time.sleep(1)
U='http://localhost:8123/terveyskeskuspeli/';J=open('tallennus.json').read()
try:
 with P() as p:
  b=p.chromium.launch(channel='chrome');er=[];ul=[]
  def uusi(init=None,**k):
   c=b.new_context(accept_downloads=True,**(k or dict(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True)))
   if init:c.add_init_script(init)
   g=c.new_page();g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e.stack)[:300]));g.on('request',lambda r:None if r.url.startswith(('http://localhost:8123','blob:','data:')) else ul.append(r.url));g.goto(U);g.wait_for_timeout(500);return c,g
  def ulos(g):
   g.wait_for_timeout(300)
   if g.locator('#sis').is_visible():print('  sisällä:',g.inner_text('#sisa h2 >> nth=0'));g.evaluate("document.querySelector('#sis [data-a=ulos]')?.click()");g.wait_for_timeout(300)
   for _ in range(4):
    if not g.locator('#dlg').is_visible():break
    print('  ikkuna:',g.inner_text('#dlg')[:80].replace(chr(10),' | '));g.evaluate("(document.querySelector('#dlg #jat')||document.querySelector('#dlg .go'))?.click()");g.wait_for_timeout(300)
  def valikko(g):g.click('#menu');g.wait_for_selector('#tpt')
  def avaa(g,f,s='#tpu'):
   with g.expect_file_chooser() as fc:g.click(s)
   fc.value.set_files(f);g.wait_for_timeout(500)
  def tal(g):return g.evaluate("localStorage.getItem('tkmanageri1')")
  c,g=uusi();print('fontti',g.evaluate("document.fonts.ready.then(()=>[...document.fonts].map(f=>f.status).join())"))
  g.screenshot(path='s_alku.png');print('avausnappi näkyy alussa',g.locator('#tpu').is_visible())
  open('t1.json','w').write(json.dumps({'peli':'terveyskeskuspeli','versio':1,'S':json.loads(J)}))
  avaa(g,'t1.json');g.screenshot(path='s_vahvista.png');print(g.inner_text('#tkys').replace('\n',' | '))
  g.click('#tkys .go');g.wait_for_function("()=>document.getElementById('lask').hidden");g.wait_for_timeout(800);g.screenshot(path='s_peli.png')
  a,z=json.loads(J),json.loads(tal(g));print('erot avauksen jälkeen',[k for k in set(a)|set(z) if a.get(k)!=z.get(k)])
  ulos(g);valikko(g);g.wait_for_timeout(200)
  with g.expect_download() as d:g.click('#tpt')
  print('tiedosto',d.value.suggested_filename);d.value.save_as('t2.json');g.wait_for_timeout(200);print(g.inner_text('#tals'),'|',g.inner_text('#tpv'))
  g.evaluate("document.getElementById('tpt').scrollIntoView({block:'center'})");g.screenshot(path='s_valikko.png')
  print('vienti sama',json.load(open('t2.json'))['S']==json.loads(tal(g)))
  g.reload();g.wait_for_timeout(500);print('uudelleenlataus:',g.inner_text('#tkys').replace('\n',' | '));g.click('#tkys .go');g.wait_for_timeout(1500);ulos(g)
  ennen=tal(g)
  for n,t in{'roska':'xx','muu':'{"a":1}','tyhja':'{"peli":"terveyskeskuspeli","S":{}}'}.items():
   open('v.json','w').write(t);valikko(g);avaa(g,'v.json','#tpa');print(n,g.inner_text('#tkys h2'));g.click('#tkys .go');ulos(g)
  x=json.loads(J);x['lkr']='rikki';open('v.json','w').write(json.dumps({'peli':'terveyskeskuspeli','S':x}));valikko(g);avaa(g,'v.json','#tpa');print('rikki',g.inner_text('#tkys h2'));g.click('#tkys .go');ulos(g)
  e,n=json.loads(ennen),json.loads(tal(g));print('ennallaan',e['lkr']==n['lkr'],n['me'])
  c,g=uusi();x=json.loads(J);H='<img src=x onerror=window.HAK=1>'
  def m(o):
   if isinstance(o,dict):return {q:m(v) for q,v in o.items()}
   if isinstance(o,list):return [m(v) for v in o]
   return o+H if isinstance(o,str) else o
  x=m(x);x['me']='Testi'+H;x[H]=1;open('v.json','w').write(json.dumps({'peli':'terveyskeskuspeli','S':x}));avaa(g,'v.json')
  if g.locator('#tkys .go').is_visible():g.click('#tkys .go');g.wait_for_timeout(1500)
  print('hyökkäys onnistui:',g.evaluate("!!window.HAK"),'< tallennuksessa:','<' in (tal(g)or''))
  er_h=len(er)
  for dl in(1,0):
   c,g=uusi("window.TAL=[];window.claude={use:async n=>n==='downloads'&&%d?{save:async x=>{TAL.push([x.filename,await x.data.text()])}}:null}"%dl);avaa(g,'t1.json');g.click('#tkys .go');g.wait_for_timeout(1500);ulos(g)
   valikko(g);g.click('#tpt');g.wait_for_timeout(300);print('artefakti',dl,g.inner_text('#tpv'),g.evaluate("TAL.map(x=>[x[0],x[1].length])"))
  c,g=uusi(viewport={'width':1280,'height':800});g.screenshot(path='s_tietokone.png')
  print('virheet',len(er),er);print('ulkoiset pyynnöt',ul)
finally:srv.kill()
