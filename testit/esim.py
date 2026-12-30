import json
exec(open("pohja_t26.py",encoding="utf-8").read().split("\nwith P() as p:")[0])
SET=r"""(()=>{S={...uusi(),me:'Esimerkki',on:1,o:S.o};
S.vae={nimi:'Esimerkkilä',typ:0,pop:20000,arv:24,ika:23.8,suk:50.4,syn:1.3,kuo:1,muu:0,yks:1,kou:1,tyo:1,kie:1};
S.sai={ind:100,tup:1,lih:1,vai:9};TAU.forEach((_,j)=>S.sai['d'+j]=100);
S.jat={raj:8,r1:1,r2:1,r3:1,va1:1,va2:1,vas:1,tut:1,p1:1,p2:1,maa:.9,kaik:3,oso:74};johda();
S.vei={k1:1,k2:1,pot:13,osa:100,koko:1300,sim:1};
S.neu={tar:4,saa:90,thp:4,pit:30,var:20,m1:1,m2:1,m3:1,mal:1};
S.kou={tar:4,saa:90,thp:5,pit:30,var:20,vso:6,vta:2,m1:1,m2:1,m3:1,ala:1,yla:1};
S.asu={yks:6,mto:.65,shy:1,k1:1,k2:1,esu:1,kie:2,kpv:1,kon:90,m1:1,m2:1,m3:1,laa:1};
S.kot={kvi:7,kpi:21,shs:42,t1:1,t2:2,t3:3,t4:4,kko:120,kty:1,vva:1.5,m1:1,m2:1,m3:1,laa:1};
S.sra={sva:1,svp:2.5};
S.osk={on:1,pka:23,hmi:.8,sho:65,ptl:18,vuo:1,hoa:13,k1:1,k2:1,kta:1};
S.kts={on:1,kam:1,kil:1,kyo:2,laa:1,kla:10,k1:1,k2:1,knt:1,kta:1};
S.mpt={msh:4.5,mps:2,mpy:0,mpa:0,k1:1,k2:1,kse:2,yta:20};
S.yhp={yho:3,tuo:3,kuv:1,ovi:2,kes:12,shn:9};
S.vpv={alk:10,por:10,kii:30};
S.lkr={lkk:10,lkh:100,lkw:1,lke:8,lpv:1,lpm:2.5};lkTee('es',1);S.lkr.lkv=15;S.lkr.lky=1;
S.tyj={};tjTee('ehk',0);tjTee('pva',2);tjTee('ohe',0);S.tyj.es=[esiP()[0].id];
S.vot={a0:1,a1:1,a2:1,a3:1,vki:1,vkr:2,vke:40,vkn:1,vor:.5,voe:20};
for(const k of['v','s','j','e','n','k','p','h','u','r','i','m','y','d','l','t','w'])S[k+'ok']=1;S.kv=3;tall();return 1})()"""
OUT=r"""(()=>{const d=lkC(),t=tjC(),p=voP(),z0=voL(0,0,0,0),z=voN(),A=ik7(),V=x=>+x.toFixed(4);const o={ika:ikaO(23.8).map(V),ik7:A.map(V),naiset:V(naiset()),synt:V(synt()),kuol:V(kuol()),muutos:V(muutos()),kymm:kymm(),moni:V(moni()),sair:TAU.map((x,j)=>[x[0],V(taY(j))]),rask:V(rask()),tav:S.jat.tav,hs:lasku(vaki(10,S.jat.tav)),vast:vast(),riit:riit(),lkm:lkm(),kaynt:V(kaynt()),muK:V(muK()),muL:V(muL()),mah0:mahtuu(0),tut10:V(tutO(10)),mah10:mahtuu(tutO(10)),raskN:V(raskN()),lapN:V(lapN()),thV:V(thV()),laV:V(laV()),thN:V(thN()),thS:V(thS()),laP:laP(),laK:V(laK()),laD:V(laD()),laF:V(laF()),laS:V(laS()),ikl:V(ikl()),kTh:[V(kTh(0)),V(kTh(1))],kThS:V(kThS()),kP:kP(),kDt:[V(kDt(0)),V(kDt(1))],kVn:V(kVn()),kDv:V(kDv()),kD:[V(kD(0)),V(kD(1))],kF:V(kF()),kFS:V(kFS()),asN:asN(),asR:V(asR()),asLh:asLh(),asSh:asSh(),asD:V(asD()),asF:V(asF()),asT:V(asT()),koN:koN(),koLh:koLh(),koSh:koSh(),koDk:V(koDk()),koDt:V(koDt()),koDv:V(koDv()),koF:V(koF()),osN:osN(),oSh:oSh(),oLh:oLh(),oF:V(oF()),oPv:V(oPv()),iPv:iPv(20000),iKe:V(iKe()),iSh:iSh(),iF:V(iF()),mpA:mpA(),mpK:mpK(),mpH:mpH(),mpP:mpP(),mpV:mpV(),mpU:V(mpU()),mpM:V(mpM()),mpO:V(mpO()),yCo:V(yCo(3)),yKy:V(yKy(3)),yRy:yRy(3),yPu:V(yPu(3)),yCo9:V(yCo(.9)),yRy9:yRy(.9),yKo:yKo(),yNe:V(yNe()),kpv:[0,1,2,3].map(kpv),suo:lkSuo(),tavn:lkTav(),
lk:Object.fromEntries(['n','osa_','ly','sa','f','pv','ko','oj','es','et','mu','va','c','co','ta','p','po','pa','vaj','no','nv','e'].map(k=>[k,V(d[k])])),G:d.G.map(g=>({l:g.l,rl:g.rl,nm:lnim(g),f:V(g.f),ko:V(g.ko),oj:V(g.oj),pv:V(g.pv),x:V(g.x),v:V(g.v),c:V(g.c)})),M:d.M.map(x=>[x[0],V(x[1])]),HTV:V(HTV()),
tj:{c:V(t.c),co:V(t.co),va:V(t.va),p:V(t.p),po:V(t.po)},R:t.R.map(x=>({nm:lnim(x),l:x.l,rl:x.rl,pv:V(x.pv),oo:V(x.oo),og:V(x.og),hs:V(x.hs),mu:V(x.mu),va:V(x.va),sk:Object.fromEntries(Object.entries(x.sk).map(([k,q])=>[k,V(q)]))})),oh:S.tyj.oh,s:S.tyj.s,pvl:S.tyj.pv,
vo:Object.fromEntries(Object.entries(p).map(([k,x])=>[k,V(x)])),z0:Object.fromEntries(Object.entries(z0).map(([k,x])=>[k,V(x)])),z:Object.fromEntries(Object.entries(z).map(([k,x])=>[k,V(x)]))};return JSON.stringify(o)})()"""
OUT18=r"""(()=>{S.hvo={nsu:1,nke:1,nai:45,nso:1,nos:40,fso:1,fos:50,fmu:.2,nsh:10.5,nft:4.5,opo:18,opt:80};S.fok=1;tall();const t=hvT(),q=hvS(),z=voN(),V=x=>+x.toFixed(4);return JSON.stringify({q:[V(q.h),V(q.s)],m:[1,2,3].map(i=>hvK(i).map(V)),sk:V(t.sk),ak:V(t.ak),mk:V(t.mk),n:V(t.n),fs:V(t.fs),fm:V(t.fm),f:V(t.f),v:V((t.kn+t.ka+t.km)*voHo().kh/S.vae.pop),kh:V(voHo().kh),kf:V(voHo().kf),z:Object.fromEntries(Object.entries(z).map(([k,x])=>[k,V(x)])),R:hvR().map(x=>[x.n,V(x.t),hvN(x)])})})()"""
if __name__=='__main__':
 with P() as p:
  b=p.chromium.launch(channel='chrome')
  g=b.new_context(viewport={'width':390,'height':860},device_scale_factor=2).new_page();g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(400);g.click('#tkys .go')
  g.evaluate("c=>EV(c)",SET);o=json.loads(g.evaluate("c=>EV(c)",OUT));o['h']=json.loads(g.evaluate("c=>EV(c)",OUT18));json.dump(o,open('../dok/esim.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
  for k,v in o.items():
   if k not in('G','R'):print(k,json.dumps(v,ensure_ascii=False))
  for r in o['G']:print(r)
  for r in o['R']:print(r)
