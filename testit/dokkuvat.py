from esim import *
with P() as p:
 b=p.chromium.launch(channel='chrome')
 c=b.new_context(viewport={'width':1000,'height':1260},device_scale_factor=1.6);g=c.new_page();g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(400);g.click('#tkys .go')
 ev=lambda x:g.evaluate("c=>EV(c)",x)
 ev(SET);ev("S.tk='Esimerkkilä';for(let i=1;i<21;i++)S.mit[i]=1;S.fok=1;S.cok=1;S.bok=1;S.x=14;S.y=30;P={x:14,y:30,fx:14,fy:30,t:1};tavoite()")
 g.add_style_tag(content="#hud,#zoo,#ohj,#act,#pad{display:none!important}");ev("zoom(.1)");g.wait_for_timeout(1800);g.screenshot(path='../dok/kartta.png')
 print(ev("""(()=>{const o={};for(const k in LI){const z=LI[k];try{o[k]=[z.a,z.b,z.s,z.l]}catch(e){o[k]=''+e}}return JSON.stringify(o)})()"""))
 print(ev("JSON.stringify(SUOMI)+JSON.stringify(TYY5.map(x=>[x.n,x.i]))+JSON.stringify(MAAT)"))
 c2=b.new_context(viewport={'width':430,'height':900},device_scale_factor=2);g=c2.new_page();g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(400);g.click('#tkys .go');ev=lambda x:g.evaluate("c=>EV(c)",x);ev(SET)
 def ota(id,k,nimi,sel):
  ev(f"sisaan('{id}');S[cur().st]=cur().X.indexOf('{k}');piirraK()");g.wait_for_timeout(300);g.locator(sel).first.scroll_into_view_if_needed();g.locator(sel).first.screenshot(path=f'../dok/{nimi}.png')
 ev("sisaan('kii');S.wst=1;aniM=1;piirraK()");g.wait_for_timeout(200);ev("aniM=1;aniKu()");g.locator('#anis').screenshot(path='../dok/ani.png')
 for id,k,n in(('lka','pal14','palkkaus'),('kii','tas17','tasapaino'),('tyj','yht','viikot'),('vei','pai','paiva'),('yht','sim12','tarve')):
  ev(f"sisaan('{id}');S[cur().st]=cur().X.indexOf('{k}');piirraK();sis.scrollTop=0");g.add_style_tag(content=".nav,.pist,.mt14{position:static!important}");g.wait_for_timeout(300);g.locator('#sisa').screenshot(path=f'../dok/{n}.png')

 ev("S.hvo={nsu:1,nke:1,nai:45,nso:1,nos:40,fso:1,fos:50,fmu:.2,nsh:10.5,nft:4.5,opo:18,opt:80};S.fok=1;sisaan('hvo');S.fst=6;piirraK();sis.scrollTop=0");g.wait_for_timeout(300);g.locator('#sisa').screenshot(path='../dok/vaki.png')

 ev("S.vuo={sai:1,spm:5,sie:1,arv:1,lom:1,a1:1,a2:1,vkv:10};sisaan('vuo');S.cst=5;piirraK();sis.scrollTop=0");g.wait_for_timeout(300);g.locator('#kal').screenshot(path='../dok/kal_r.png')
 import json
 json.dump(json.loads(ev("""(()=>{const C=vuC(),V=C.lk(16),P=S.vae.pop;return JSON.stringify({p1:C.p1/2,p2:C.p2/2,sa:C.st.sa/2,si:C.st.si/2,tu:(C.p1-C.p2-C.st.sa-C.st.si)/2,sai:C.sai.reduce((a,b)=>a+b,0)/2,kon:C.D.reduce((t,x,i)=>t+V[i]/2*kpv(x.l),0)/P,g:C.G0.length/2})})()""")),open('../dok/esim19.json','w',encoding='utf-8'))

 ev("S.vuo.a1=S.vuo.a2=1;S.cok=1;S.jat.kaik=3;johda();S.sim={tva:30,sie:1,a1:1};sisaan('sim');S.bst=2;piirraK();smKu(110)");g.wait_for_timeout(300);g.locator('#s20').screenshot(path='../dok/sim_r.png')
 json.dump(json.loads(ev("""(()=>{const o={};for(const q of[14,30,90]){const r=smC(q);o[q]={x:r.x,la:r.la,oms:r.oms,med:r.med,p90:r.p90,pa:r.paA,uusi:r.N0.uusi,lis:r.N0.lis,uud:r.N0.uud}}return JSON.stringify(o)})()""")),open('../dok/esim20.json','w',encoding='utf-8'))

from PIL import Image
a=Image.open('../dok/kartta.png').convert('RGB').crop((130,0,1470,2016));a.resize((1050,round(2016*1050/1340))).save('../dok/kartta_r.png')
Image.open('../dok/vaki.png').convert('RGB').crop((0,275,860,1180)).save('../dok/vaki_r.png')
