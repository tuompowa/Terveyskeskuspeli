# uusi peli alusta loppuun: pelaa jokaisen tason pelkillä painikkeilla
exec(open("pohja_t26.py",encoding="utf-8").read().split("with P() as p:")[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 g=b.new_context(viewport={'width':390,'height':860},has_touch=True,is_mobile=True,reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:er.append(str(e.stack)[:600]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.wait_for_timeout(300)
 g.fill('#nimi','Testi');g.click('#alku');g.wait_for_timeout(300)
 for _ in range(12):
  if g.locator('#dlg #jat').is_visible():g.click('#dlg #jat');g.wait_for_timeout(80)
 g.evaluate("EV('zoom(.1)')");g.wait_for_timeout(900);g.screenshot(path='al0.png')
 jono=[]
 for t in range(24):
  m=g.evaluate("EV('maali()')")
  if m in('','tk'):break
  jono.append(m);print(m,'|',g.inner_text('#tav').replace('\n',' '))
  g.evaluate("m=>EV('mene(PAIKAT.find(p=>p.id===\"'+m+'\"))')",m);g.wait_for_selector('#sis:not([hidden]), #vus',timeout=30000);g.locator('#vus').is_visible() and g.click('#vus')
  for k in range(160):
   if g.locator('#sis').is_hidden():break
   if g.evaluate("/NaN|undefined|Infinity/.test(sisa.innerText)"):print('!!',m,k)
   n=g.locator('#sisa [data-a=seu]')
   if 'odota' not in (n.get_attribute('class')or''):n.click();g.wait_for_timeout(30);continue
   ok=g.evaluate("""()=>{const v=e=>e&&!e.disabled&&e.offsetParent;const w=[...document.querySelectorAll('#sisa button.pun')].find(v);if(w){w.click();return w.innerText}
    const o9=document.querySelector('#ohi19');if(o9&&!o9.hidden){o9.click();return 'oh'}const q9=document.querySelector('[data-k=ohi]');if(q9&&!document.querySelector('#nap20').hidden){q9.click();return 'ohi'}const h9=document.querySelector('.tp20 .go:not(.odota)');if(h9){h9.click();return 'hyv'}const j9=document.querySelector('[data-k=jno]');if(j9){j9.click();return 'jno'}const p9=document.querySelector('.tp20 .osa:not(.ok) button');if(p9){p9.click();return 'p'}const g9=document.querySelector('.ani19.go');if(g9){g9.click();return 'an9'}const an=document.querySelector('#anio');if(an&&!an.hidden){an.click();return 'an'}const te=document.querySelector('[data-k=ehk],[data-k=ohe]');if(te){te.click();return 'ehd'}if(EV('S.sis')==='lka'&&document.querySelector('[data-k=es]')){document.querySelector('[data-k=es]').click();return 'es'}
    const n=document.querySelector('#sisa [data-a=ehd]');if(n){n.click();return'ehd'}
    const o=[...document.querySelectorAll('#sisa .osa:not(.ok)')].map(x=>x.querySelector('button')).find(v);if(o){o.click();return o.innerText}
    const a=[...document.querySelectorAll('#sisa button')].filter(e=>v(e)&&!['seu','tak','hyp','ulos'].includes(e.dataset.a)&&e.getAttribute('aria-pressed')!=='true');if(a.length){const x=a[window.__i=((window.__i||0)+1)%a.length];x.click();return x.innerText}return null}""")
   if ok is None:print('jumi',m,k,n.inner_text(),g.inner_text('#sisa h2'));break
   g.wait_for_timeout(30)
  else:print('JUMI',m,g.inner_text('#sisa h2'),g.inner_text('#sisa [data-a=seu]'));break
  for _ in range(8):
   if g.locator('#dlg #jat').is_visible():
    if _==0:print('   ',g.inner_text('#dlg p >> nth=-1')[:150])
    g.click('#dlg #jat');g.wait_for_timeout(80)
  if m in('hok','sair','osk','yht'):pass
  if m=='kot':g.wait_for_timeout(600);g.screenshot(path='al1.png')
  if m=='osk':g.evaluate("EV('zoom(1)')");g.wait_for_timeout(1500);g.screenshot(path='al2.png')
 print(jono,g.inner_text('#tav'),g.evaluate("EV('JSON.stringify(S.mit)')"),er)
