import json
exec(open("pohja_t26.py",encoding="utf-8").read().split("with P() as p:")[0])
from esim import SET
with P() as p:
 b=p.chromium.launch(channel='chrome');er=[]
 g=b.new_context(viewport={'width':390,'height':860}).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*google*/**',lambda r:r.abort())
 g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'');g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');g.evaluate("c=>EV(c)",SET)
 s=json.loads(g.evaluate("EV('JSON.stringify(S)')"));s.update(kv=3,x=6,y=34);[s.pop(k,None) for k in('hvo','fst','fok','fyh')]
 g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri()+'?a');g.evaluate("s=>{localStorage.setItem('tkmanageri1',s);window.onbeforeunload=null}",json.dumps(s));g.reload();g.wait_for_timeout(400);g.click('#tkys .go');g.wait_for_timeout(300)
 print(g.evaluate("EV('JSON.stringify([S.kv,S.x,S.y,P.x,P.y,maali(),S.vot,S.lkr.L.length,S.hvo])')"),er)
