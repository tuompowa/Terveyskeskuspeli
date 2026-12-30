exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[];g=b.new_context(viewport={'width':390,'height':860},has_touch=True,is_mobile=True,device_scale_factor=2).new_page();g.on('pageerror',lambda e:er.append(str(e.stack)[:900]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V)
 ev("S.lkr.lkv=0;S.jat.kaik=1;johda();S.vot={vki:1,vkr:3,vke:60,vkn:1,vor:1,voe:40};S.sim={tva:30,sie:5,mu:[],hil:{}};S.bst=0;sisaan('sim')")
 print(ev("JSON.stringify(smC().ev.map(e=>[e.k,e.va,e.kc,e.d,e.q]))"))
 g.click('#sisa [data-a=seu]');g.click('#sisa [data-a=seu]');g.click('[data-k=kay]');n=0;im=[]
 def sh():
  q=f'z{len(im)}.png';g.wait_for_timeout(200);g.screenshot(path=q);im.append(q)
 for z in range(25):
  g.wait_for_function("EV('S.sim.a1')===1||document.querySelector('.tp20 [data-k=hyv]')",timeout=90000)
  if ev('S.sim.a1'):break
  n+=1;va=ev('smSe().va');ty=ev('smSe().ty')
  if n<4:sh()
  if ty=='k':
   g.locator('.tp20 [data-k=p_lis]').nth(2 if n<3 else 0).click()
  else:
   for k in('tee','l','kk','os','sek'):
    q=g.locator(f'.tp20 [data-k=p_{k}]')
    if q.count():q.first.click()
  if n<4:g.evaluate("document.querySelector('.tp20 [data-k=hyv]').scrollIntoView({block:'end'})");sh()
  g.click('.tp20 [data-k=hyv]');g.wait_for_timeout(300)
  if g.locator('#nap20 [data-k=ohi]').is_visible():g.click('#nap20 [data-k=ohi]')
 sh();g.click('#sisa [data-a=seu]');g.wait_for_timeout(300);print(g.inner_text('.kn20'));H1=g.evaluate("sis.scrollHeight")
 g.evaluate("[...document.querySelectorAll('#sis h3')].find(e=>/hoitosuhteita/.test(e.innerText)).scrollIntoView()");sh();g.evaluate("sis.scrollBy(0,640)");sh();print(g.evaluate("[sis.scrollWidth,sis.clientWidth,/NaN|undefined/.test(document.body.innerText)]"),er)
 from PIL import Image
 o=Image.new('RGB',(5*394,((len(im)+4)//5)*864))
 for i,q in enumerate(im):o.paste(Image.open(q).convert('RGB').resize((390,860)),(i%5*394,i//5*864))
 o.save('z.png')
