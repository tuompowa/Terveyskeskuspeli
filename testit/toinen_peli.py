# toinen vuosi pelataan painikkeilla alusta loppuun: puhelin ja tietokone. Kuvat t2_*.png
exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 for w,h,m in((390,860,1),(1100,800,0)):
  g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m),reduced_motion='reduce' if m else 'no-preference').new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:er.append(str(e.stack)[:700]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V);ev("S.tk='Esimerkkilä';S.vah={vk1:75,vk2:100,vk3:75,vms:1};S.gok=1;S.sim={tva:30,sie:3};for(const g of S.lkr.L.filter(g=>g.rl===1).slice(0,2))Object.assign(g,{ty:2,kk:12,al:0});S.lkr.lkv=30;S.bst=3;sisaan('sim')")
  F=[]
  def sh(k):
   g.wait_for_timeout(120);q=f't2_{w}_{len(F):02d}_{k}.png';g.screenshot(path=q);F.append(q)
   if g.evaluate("/NaN|undefined|Infinity/.test(document.body.innerText)"):print('!!',k)
   o=g.evaluate("[sis.scrollWidth-sis.clientWidth,[...document.querySelectorAll('#sis button,#dlg button,.osa,.vuosi div,.ik20 b,.ik20 span')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,40))]")
   if o!=[0,[]]:print('yli',k,o)
  def kulje(nim):
   """vastaa kaikkeen, mitä sivulla puuttuu, ja etene viimeiselle sivulle; palauttaa sivut"""
   L=[];ed=None
   for z in range(400):
    if g.locator('#sis').is_hidden():return L
    k=ev("cur().X[S[cur().st]]")
    if k!=ed:L.append(k);ed=k;sh(nim+k)
    n=g.locator('#sisa [data-a=seu]')
    if 'odota' not in (n.get_attribute('class')or''):
     if k in('laa21','vae21','vae21','tas21','vae20','jako20','tas20') and nim!='v1'and z:sh(nim+k+'_ok')
     n.click();g.wait_for_timeout(30);continue
    ok=g.evaluate("""()=>{const v=e=>e&&!e.disabled&&e.offsetParent,q=s=>[...document.querySelectorAll(s)].find(v);for(const s of['#ohi19:not([hidden])','#nap20:not([hidden]) [data-k=ohi]','.tp20 .go:not(.odota)','[data-k=jno]'])if(q(s)){q(s).click();return s}const t=[...document.querySelectorAll('.tp20 .osa:not(.ok) button')].find(v);if(t){t.click();return 't'}const a=q('.ani19.go');if(a){a.click();return 'a'}for(const o of document.querySelectorAll('#sisa .osa:not(.ok)')){const L=[...o.querySelectorAll('button')].filter(v);const x=L.filter(e=>!L.some(y=>y.parentNode===e.parentNode&&y.getAttribute('aria-pressed')==='true'));if(x.length){x[Math.min(window.VAL||1,x.length-1)].click();return 'o'}}return null}""")
    if not ok:g.wait_for_timeout(60)
   print('JUMI',nim,ed,g.inner_text('#sisa')[:300]);return L
  def kulje_loppuun():
   ev("S.gst=cur().X.length-1;piirraK()");g.evaluate("sis.scrollTop=1e6")
  print('vuosi 1',kulje('v1'));g.wait_for_selector('#dlg #men');sh('mitali1');ev("sulje();sisaan('vhl')");print('vhl 1',kulje('h'));print(g.inner_text('#tav').replace('\n',' '));ev("sisaan('vhl')");kulje_loppuun();sh('nappi');g.click('[data-a=v2][data-k=alu]');g.wait_for_timeout(200)
  print('siirtymä',ev("[!!S.v1,S.sis,vN()].join()"));g.evaluate('window.VAL='+('2' if m else '1'));print('suunnittelu',kulje('a'));g.wait_for_selector('#dlg #men');sh('mitali19');print(g.inner_text('#tav').replace('\n',' '))
  # lataa sivu kesken kaiken
  g.click('#dlg #jat');ev("sisaan('vhl')");print('vhl 2',kulje('c'));g.wait_for_selector('#dlg #men');sh('mitali20');g.click('#dlg #men');g.wait_for_timeout(200);g.reload();g.wait_for_timeout(300);sh('paluu');g.click('#tkys .go');g.wait_for_timeout(200);print('latauksen jälkeen',ev("[!!S.v1,S.sis].join()"))
  if ev("S.sis")!='sim':ev("sisaan('sim')")
  print('vuosi 2',kulje('b'));g.wait_for_selector('#dlg .mit');sh('mitali2');g.click('#dlg #jat');g.wait_for_timeout(100);print(g.inner_text('#tav').replace('\n',' '),'| maali',repr(ev('maali()')))
  ev("sisaan('sim')");g.wait_for_timeout(100);print(g.inner_text('.v2t').replace('\n',' | '));print(g.inner_text('#kup'));
  for y in range(4):g.evaluate("y=>sis.scrollTop=y",60+y*h*.8);sh(f'tulos{y}')
  g.click('[data-a=ulos]');g.click('#yht');sh('taulu');g.click('#dlg #jat');ev("sisaan('ker')");sh('kerttu');g.click('#dlg #jat');ev("vuOv()");sh('vuov');g.click('#dlg #jat');ev("sisaan('vhl')");sh('vhl3');g.click('[data-a=ulos]');ev('vuOv()')
  # kolmas vuosi: aloitus Vuosikellosta, samat lomat kuin viime vuonna, tulosten käyrä, uudelleen lataus ja paluu
  g.click('#v2a');g.wait_for_timeout(300);print('vuosi',ev("[vN(),S.sis].join()"));sh('v3_moi');g.click('#sisa [data-a=seu]')
  if ev("vLaa().pa.length"):
   while g.evaluate("[...document.querySelectorAll('#sisa .osa:not(.ok)')].length"):
    g.evaluate("(()=>{const o=document.querySelector('#sisa .osa:not(.ok)'),L=[...o.querySelectorAll('button[aria-pressed]')];const x=L.find(e=>![...e.parentNode.children].some(y=>y.getAttribute('aria-pressed')==='true'));x.click()})()")
  g.click('[data-a=v2][data-k=sam]');sh('v3_laa');print('kolmas suunnittelu',kulje('d'));g.wait_for_selector('#dlg #men');sh('v3_mit');g.click('#dlg #jat');ev("sisaan('vhl')");print('vhl 3',kulje('e'));g.wait_for_selector('#dlg #men');g.click('#dlg #men');g.wait_for_timeout(200);print('vuosi 3',kulje('f'));g.wait_for_selector('#dlg .mit');sh('v3_loppu');g.click('#dlg #jat');print(g.inner_text('#tav').replace('\n',' '))
  ev("sisaan('sim')");g.wait_for_timeout(100);g.locator('[data-k=kay]').first.scroll_into_view_if_needed();g.click('[data-k=kay][data-v=hs]');sh('v3_kayra');g.reload();g.wait_for_timeout(500);sh('v3_paluu');g.click('#tkys .go');g.wait_for_timeout(300);print('lataus',ev("[vN(),S.sis,S.sim.a1].join()"));g.click('[data-a=ulos]');ev('vuOv()');sh('v3_vuov');g.click('#v2p');g.click('#v2p');g.wait_for_timeout(500);print('paluu vuoteen 2',ev("[vN(),S.sis,S.sim.a1,S.bok].join()"),g.inner_text('#sisa h2'));g.click('[data-a=ulos]');ev('vuOv()')
  g.click('#v2p');g.click('#v2p');g.wait_for_timeout(200);print('paluu vuoteen 1',ev("[!!S.v1,S.sis,S.sim.a1,S.bok].join()"),g.inner_text('#sisa h2'))
  s=(300,662) if m else (396,288);n=8;o=Image.new('RGB',(n*(s[0]+4),((len(F)+n-1)//n)*(s[1]+4)))
  for i,q in enumerate(F):o.paste(Image.open(q).convert('RGB').resize(s,Image.LANCZOS),(i%n*(s[0]+4),i//n*(s[1]+4)))
  o.save(f't2_koonti{m}.png');print(len(F),'kuvaa')
 print(er)
