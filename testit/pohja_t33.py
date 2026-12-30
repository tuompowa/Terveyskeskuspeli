exec(open("pohja_t26.py",encoding="utf-8").read().split("with P() as p:")[0])
from esim import SET,OUT18
import sys
H="S.hvo={nsu:1,nke:1,nai:45,nso:1,nos:40,fso:1,fos:50,fmu:.2,nsh:10.5,nft:4.5,opo:18,opt:80};S.fok=1;S.vuo={};for(let i=1;i<19;i++)S.mit[i]=1;S.tk='';tavoite()"
TAR=r"""(()=>{const o=[];const C=vuC();o.push('os '+JSON.stringify(C.G0.filter(g=>g.k===7&&g.i<0).length));const su=a=>a.reduce((x,y)=>x+y,0);
 C.D.forEach((x,i)=>{const c=k=>C.SU[i].reduce((a,q)=>a+(q===k),0)/2,T=k=>Object.entries(x.skm).filter(([q])=>VUSE[q]===k).reduce((a,[,m])=>a+su(m),0)*220;o.push(lnim(x)+' l'+x.l+' loma '+c(1)+' pyhä '+c(2)+' vast '+c(16)+'/'+(x.va*220).toFixed(0)+' (k'+c(14)+' c'+c(15)+') neu '+c(3)+'/'+T(3).toFixed(0)+' kou '+c(4)+'/'+T(4).toFixed(0)+' asu '+c(5)+'/'+T(5).toFixed(0)+' kot '+c(6)+'/'+T(6).toFixed(0)+' osk '+c(7)+'/'+T(7).toFixed(0)+' kts '+c(8)+'/'+T(8).toFixed(0)+' mt '+c(9)+'/'+T(9).toFixed(0)+' ko '+c(10)+'/'+(x.ko*220).toFixed(0)+' oh '+c(11)+'/'+((x.oo+x.og)*220).toFixed(1)+' ha '+c(12)+'/'+(x.hs*220).toFixed(0)+' va '+c(13)+'/'+(x.pv*220).toFixed(0)+' sai '+C.sai[i]/2+' yl '+C.ylj[i].toFixed(1)+' tuur '+C.cnt[i])});
 o.push(JSON.stringify([C.p0/2,C.p1/2,C.p2/2,C.st,C.G0.length,voN().V*250/ (voP().vp)]));
 // kiire joka arkipäivä?
 let pu=0;for(let s=0;s<520;s++){if(VUP[s>>1].p)continue;const n=C.R.filter(x=>x[s]===14).length;if(n<S.vot.vkr)pu++}o.push('kiire vajaa puolipäiviä '+pu+' osasto ilman '+Array.from({length:260},(_,t)=>!VUP[t].p&&!C.R.some(x=>x[t*2]===7||x[t*2+1]===7)).filter(Boolean).length+' suunn (aukot pois) '+Array.from({length:260},(_,t)=>!VUP[t].p&&!C.SU.some(x=>x[t*2]===7||x[t*2+1]===7)).filter(Boolean).length);
 return o.join('\n')})()"""
if __name__=='__main__':
 with P() as p:
  b=p.chromium.launch(channel='chrome');er=[]
  for w,h,m in((390,860,1),(1100,800,0)):
   g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m)).new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e.stack)[:700]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);F=[]
   def sh(k,y=None):
    if y is not None:g.evaluate("y=>sis.scrollTop=y",y)
    g.wait_for_timeout(250);q=f'{w}v_{k}.png';g.screenshot(path=q);F.append(q)
    if g.evaluate("/NaN|undefined|Infinity/.test(document.body.innerText)"):print('!!',k)
    o=g.evaluate("[sis.scrollWidth-sis.clientWidth,[...document.querySelectorAll('#sis button,#dlg button,.osa,.vuosi div')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,40))]")
    if o!=[0,[]]:print('yli',k,o)
   nx=lambda:g.click('#sisa [data-a=seu]');v=lambda k,i,a='':g.click(f'#sisa [data-k={k}]{a} >> nth={i}');ev=lambda c:g.evaluate("c=>EV(c)",c)
   g.click('#tkys .go');ev(SET);ev(H);print(g.inner_text('#tav').replace('\n',' '));sh('kart0')
   ev("sisaan('hvo');S.fst=6;piirraK()");sh('vaki',60);g.click('[data-a=ulos]')
   ev('mene(PAIKAT.find(p=>p.id==="vuo"))');g.wait_for_selector('#sis:not([hidden])',timeout=30000);sh('moi',0);nx();v('sai',0);v('spm',1);sh('sai',60);nx();sh('lom0',60);v('lom',0);sh('lom',60);nx();sh('arv0',60);v('arv',1);sh('arv',60);nx();sh('kal0',100)
   if m:print(ev(TAR))
   v('an',0);g.wait_for_timeout(2500);sh('kal1');g.wait_for_timeout(700);g.click('#ohi19');sh('kal2',100);sh('kal3',900);nx();sh('jar0',100);v('an',0);g.wait_for_timeout(3000);sh('jar1');g.wait_for_function("document.querySelector('#ohi19').hidden",timeout=15000);sh('jar2',100);sh('jar3',900);nx();sh('yht',60);sh('yht2',760);g.click('[data-k=av] >> nth=0');g.evaluate("kiso.scrollIntoView()");sh('yht3');nx();sh('mit');print(g.inner_text('#dlg'));g.click('#jat');sh('kart1');g.click('#yht');sh('taulu');g.click('#dlg #jat')
   s=(300,662) if m else (396,288);n=8;o=Image.new('RGB',(n*(s[0]+4),((len(F)+n-1)//n)*(s[1]+4)))
   for i,q in enumerate(F):o.paste(Image.open(q).convert('RGB').resize(s,Image.LANCZOS),(i%n*(s[0]+4),i//n*(s[1]+4)))
   o.save(f'd{m}.png')
  print(er)
