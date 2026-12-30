# Taso 12: lisätyö vähenee asteittain erikoislääkärin päivien mukaan (K12.5-K12.7). Lasketaan erikseen ja verrataan peliin.
import json
from esim import SET,P,V1
R=[]
def t(n,ok,*a):
    R.append(ok)
    if not ok:print('ERO',n,*a)
jr=lambda x:int(x+.5)
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 g=b.new_context(viewport={'width':390,'height':860}).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*google*/**',lambda r:r.abort())
 g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri());g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET)
 for pop in(1000,5000,20000,60000):
  D=json.loads(ev("(()=>{S.vae.pop=%d;johda();const o=[];for(let y=0;y<=16;y++)for(const a of[0,1,2,5]){S.mpt.mpy=y;S.mpt.mpa=a;o.push([y,a,mpU(),mpO()])}return JSON.stringify(o)})()"%pop))
  n=max(1,jr(pop*.037));v=max(1,jr(n*.2));A={}
  for y,a,u,o in D:
   w=.8*(1-min(1,y*264/(v*.8*4)))+.2*(1-min(1,a*264/(v*.2*4)))
   t('osuus',abs(u-w)<1e-9,pop,y,a,u,w);t('työ',abs(o-(n*20+v*60*w)/88000)<1e-9,pop,y,a);A[y,a]=u
  t('ei ketään',abs(A[0,0]-1)<1e-9);t('riittää',A[16,5]<1e-9,A[16,5])
  for a in(0,1,2,5):
   for y in range(16):t('vähenee',A[y+1,a]<A[y,a]-1e-9 or (y*264>=v*.8*4 and abs(A[y+1,a]-A[y,a])<1e-9),pop,y,a)
  print(pop,'as., tarve',round(v*.8*4/264,2),'pv/vko; lisätyön osuus psykiatrin päivillä 0-8:',[round(A[y,0],2) for y in range(9)])
 ev("S.vae.pop=20000;johda()")
 print(ev("""(()=>{S.mpt.mpa=0;return[0,1,2].map(y=>{S.mpt.mpy=y;return y+' pv: '+pyK11().replace(/<[^>]+>/g,' ')+' || '+aiK11().replace(/<[^>]+>/g,' ')}).join('\\n')})()"""))
 print(len(R),'tarkistusta,',R.count(False),'eroa',er)
