exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 for w,h,m in((390,860,1),(1100,800,0)):
  g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m),device_scale_factor=2 if m else 1).new_page();g.set_default_timeout(9000);g.on('pageerror',lambda e:er.append(str(e.stack)[:700]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);F=[]
  def sh(k,y=None):
   if y is not None:g.evaluate("y=>sis.scrollTop=y",y)
   g.wait_for_timeout(150);q=f'{w}m_{k}.png';g.screenshot(path=q);F.append(q)
   if g.evaluate("/NaN|undefined|Infinity/.test(document.body.innerText)"):print('!!',k)
   o=g.evaluate("[sis.scrollWidth-sis.clientWidth,[...document.querySelectorAll('#sis button,#dlg button,.osa,.vuosi div,.jr20,.lo20>div,.ht20')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,40))]")
   if o!=[0,[]]:print('yli',k,o)
  ev=lambda c:g.evaluate("c=>EV(c)",c);g.click('#tkys .go');ev(SET);ev(H);ev(V);ev(J);ev("S.sim.tva=30;sisaan('vhl')");sh('vm',0);g.click('#sisa [data-a=seu]');sh('v0',0);[q.nth(1).click() for q in [g.locator(f'#sisa [data-k={k}]') for k in('vk1','vk2','vk3','vms')] if q.count()];sh('v1',0);sh('v2',600);g.click('#sisa [data-a=seu]');g.wait_for_timeout(200);sh('v3');g.click('#dlg #jat');ev("S.bst=0;sisaan('sim')")
  if m:print(ev("""(()=>{let n=0,a=[0,0,0,0,0,0];const h=1-(.85)**(1/11);for(let s=1;s<4000;s++){let c=0;for(let id=1;id<=8;id++)for(let k=0;k<11;k++)if(vuR(s*9176+id*613+k*37)()<h){c++;break}n+=c;a[Math.min(5,c)]++}return 'lähtijöitä/vuosi '+(n/3999).toFixed(2)+' odotus 1.2 jakauma '+a.map(x=>(x/39.99).toFixed(0)+'%')})()"""))
  sh('moi',500);g.evaluate("sis.scrollTop=0");g.click('#sisa [data-a=seu]');g.click('#sisa [data-a=seu]');sh('k0',60);g.click('[data-k=kay]');n=0
  for z in range(40):
   g.wait_for_function("EV('S.sim.a1')===1||document.querySelector('.tp20 [data-k=hyv]')",timeout=90000)
   if ev('S.sim.a1'):break
   n+=1;t=g.inner_text('.tp20 h2');ty=ev('smSe().ty');sh(f'e{n}')if n<9 else 0
   def pk(k,i):
    q=g.locator(f'.tp20 [data-k=p_{k}]');q.nth(i).click() if q.count()>i else 0
   if ty=='k':pk('lis',2 if n%2 else 0)
   else:
    pk('tee',0 if n%3 else 2);pk('vj',1);pk('l',1);pk('kk',1);pk('os',0);pk('sek',0)
   if n<9:sh(f'f{n}');g.evaluate("document.querySelector('.tp20 [data-k=hyv]').scrollIntoView({block:'end'})");sh(f'g{n}')
   g.click('.tp20 [data-k=hyv]')
   if n<4:g.wait_for_timeout(1300);sh(f'h{n}')
   if g.locator('[data-k=jno]').count() and n>2:g.click('[data-k=jno]')
   if n==2:
    g.wait_for_timeout(2600)
    # poistu kesken ja palaa
    if ev('smP.r')and not g.locator('.tp20').count():ev('ulosK()');g.wait_for_timeout(200);ev("sisaan('sim')");print('jatko',ev('S.sim.t0'),g.inner_text('#aik20'),g.inner_text('[data-k=kay]'));g.click('[data-k=kay]')
   if n>1 and g.locator('#nap20').is_visible():g.click('#nap20 [data-k=ohi]')
  sh('loppu',60);g.click('#sisa [data-a=seu]');sh('y0',60);sh('y1',500);print(n,g.inner_text('.kn20'))
  g.click('#sisa [data-a=seu]');g.wait_for_timeout(200);sh('m21');g.click('#dlg #jat');print(g.inner_text('#tav').replace('\n',' '));ev("sisaan('vhl')");sh('t0',0);sh('t1',500);g.click('#sisa [data-a=seu]');sh('j0',0);g.click('[data-k=jta] >> nth=3');sh('j1',0);sh('j2',700);g.click('[data-k^=jl_][data-v="0"] >> nth=0');g.click('#sisa [data-a=seu]');sh('s0',0);g.click('[data-k=tas] >> nth=2');sh('s1',0);sh('s2',700);print('jako',ev('JSON.stringify(S.vah)'));g.click('#sisa [data-a=seu]');g.wait_for_timeout(200);print(g.inner_text('#tav').replace('\n',' '),ev('S.sis'));g.click('#yht');sh('yv');g.click('#dlg #jat');ev("sisaan('sim');S.bst=2;piirraK()");g.click('[data-k=alu]');print('alusta',ev('JSON.stringify(S.sim)'))
  s=(300,662) if m else (396,288);k=8;o=Image.new('RGB',(k*(s[0]+4),((len(F)+k-1)//k)*(s[1]+4)))
  for i,q in enumerate(F):o.paste(Image.open(q).convert('RGB').resize(s,Image.LANCZOS),(i%k*(s[0]+4),i//k*(s[1]+4)))
  o.save(f'd{m}.png')
 print(er)
