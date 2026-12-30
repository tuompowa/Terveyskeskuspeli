# jatkuvuusindeksi: vertaa suoraan laskettuun Bice–Boxermaniin, tarkistaa käyntimäärät, kahden vuoden luvut ja sivun
exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 for w,h in((390,860),(1100,800)):
  g=b.new_context(viewport={'width':w,'height':h}).new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:er.append(str(e.stack)[:900]));g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V)
  TARK="""(()=>{const o=[],r=smC(),A=r.as,K0=S.v1?vAl().kon:null,t0=performance.now(),c=ccKo(r),t1=performance.now(),T=ccTi(r),t2=performance.now();let vir=0;
  const suora=(L,m)=>{let s=0,n=0;for(let p=0;p<A.nP;p++){if(!A.el[p])continue;const v=[];for(const k of L)if(p<k.a.length-1)for(let j=k.a[p];j<k.a[p+1];j++)if(m>>k.y[j]&1)v.push(k.d[j]);const N=v.length;if(N<3)continue;let x=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(i!==j&&v[i]===v[j])x++;s+=x/(N*(N-1));n++}return[n?s/n:null,n]};
  for(const m of[1,2,3,4,7,8,16,32,64,57,127])for(const w of K0?[1,2]:[1]){const[a,n]=suora(w===2?[K0,c]:[c],m),z=ccLu(T,w,m);if(z.n!==n||n&&Math.abs(z.c-a)>.00051){vir++;o.push('VIRHE '+[m,w,a,n,z.c,z.n])}if(m<128)o.push([S.v1?'v2':'v1','maski',m,'w',w,'coc',z.c,'n',z.n,(z.o*100).toFixed(1)+'%'].join(' '))}
  const y=Array(7).fill(0);for(const q of c.y)y[q]++;if(c.d.some(d=>d===undefined))vir++;
  o.push('käynnit '+y+' | sim varattu+saman '+r.x.vo+'+'+r.x.vm+' kiire '+r.x.K+' | odotus neuvola '+laK().toFixed(0)+' koulut '+(ikl()*4/(1-S.kou.var/100)+kVn()*2).toFixed(0)+' kotih '+(koN()*(S.kot.vva+S.kot.kty*.48)).toFixed(0)+' asu '+(asN()*52/asT()).toFixed(0)+' SEK '+SEK().map(q=>q.k+q.y));
  if(y[0]+y[1]>r.x.vo+r.x.vm||y[2]>r.x.K)vir++;o.push('ms käynnit '+(t1-t0).toFixed(0)+' indeksit '+(t2-t1).toFixed(0)+' merkkejä '+JSON.stringify(T).length+' virheitä '+vir);return o.join('\\n')})()"""
  ev("S.sim={tva:30,sie:11,mu:[],hil:{kii:1,kon:1,kiiV:1,konV:1}};S.lkr.lkv=0;S.sis='sim';smBk();S.sis=0;S.sim.a1=1");m0=ev("(()=>{const r=smC();return[r.med,r.oms,r.x.pa,r.elo].join()})()")
  if w==390:print(ev(TARK))
  def sivu(n):
   ev("S.sis='sim';S.sim.a1=1;S.bst=3;$('sis').hidden=false;piirraK()");g.wait_for_timeout(200);g.locator('#coc').evaluate("e=>e.scrollIntoView({block:'start'})");g.screenshot(path=f'coc{w}_{n}.png')
   for k,v in(('cc_m',127),('cc_y',3),('cc_y',6),('cc_m',1)):
    g.click(f'[data-k={k}][data-v="{v}"]')
    if g.evaluate("/NaN|undefined|Infinity|null/.test(document.getElementById('sisa').innerText)"):print('!!',n,k)
   if n=='v2':g.click('[data-k=cc_w][data-v="2"]');g.click('[data-k=cc_m][data-v="127"]');g.locator('#coc').evaluate("e=>e.scrollIntoView({block:'start'})");g.screenshot(path=f'coc{w}_v2b.png');g.click('[data-k=cc_w][data-v="1"]');g.locator('text=Indeksi vuosittain').evaluate("e=>e.scrollIntoView({block:'start'})");g.screenshot(path=f'coc{w}_kayra.png')
   o=g.evaluate("[sis.scrollWidth-sis.clientWidth,[...document.querySelectorAll('#sis button,.vuosi div')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,40))]")
   if o!=[0,[]]:print('yli',n,o)
  sivu('v1')
  ev("S.sis=0;S.bok=1;S.vah.vms=1;S.vah.ja={k:jaK(),tap:2,tas:1,ker:{}};v2Al();");print('v1 päällä',ev("!!S.v1"))
  ev("for(const z of vLaa().pa)S.vaih.c[z.g.id]={tee:1,kk:12};vSov();S.vaih.tap=2;S.vaih.tas=1;S.vuo={...S.vuo,sai:1,spm:5,arv:1,lom:1,a1:1,a2:1};S.sim={tva:30,sie:12,mu:[],hil:{kii:1,kon:1,kiiV:1,konV:1}};S.lkr.lkv=0;S.sis='sim';smBk();S.sis=0")
  if w==390:print(ev(TARK))
  sivu('v2');print('sama vuosi 1',ev("(()=>{const r=vR1();return[r.med,r.oms,r.x.pa,r.elo].join()})()")==m0)
 print(er)
