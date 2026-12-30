# kartta: rakennuksesta pääsee ulos vain pääovesta, ja jokaiselle ovelle pääsee
exec(open("pohja_t36.py",encoding="utf-8").read().rsplit("if __name__",1)[0])
with P() as p:
 b=p.chromium.launch(channel='chrome');g=b.new_context(viewport={'width':900,'height':900}).new_page();g.route('**/*google*/**',lambda r:r.abort());g.goto(__import__('pathlib').Path('tmp.html').resolve().as_uri());g.evaluate("s=>localStorage.setItem('tkmanageri1',s)",V1);g.reload();g.wait_for_timeout(300);g.click('#tkys .go');ev=lambda c:g.evaluate("c=>EV(c)",c);ev(SET);ev(H);ev(V)
 print(ev("""(()=>{const vuo=[],V=(x,y)=>!este[y][x];for(let y=0;y<H-1;y++)for(let x=0;x<W-1;x++)if(V(x,y))for(const[a,b]of[[x+1,y],[x,y+1]])if(V(a,b)&&(maa[y][x]===3)!==(maa[b][a]===3))vuo.push([x,y,a,b].join());S.x=14;S.y=30;const ei=PAIKAT.filter(p=>!etsi(...ovella(p))).map(p=>p.id);const h=(vuo.join(' ')==='14,24,14,25 15,24,15,25')?'OK':'VIRHE';return h+' ulosmenot '+vuo.join(' ')+' | ei reittiä '+ei.join()})()"""))
 ev("sulje();S.x=22;S.y=15;P={x:22,y:15,fx:22,fy:15,t:1};S.zm=1;zoom(1)");g.wait_for_timeout(900);g.screenshot(path='seinat.png')
