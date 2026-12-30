/* ---------- tila ---------- */
const KEY='tkmanageri1',uusi=()=>({v:1,kv:5,me:'',o:arvo(),tk:'',x:14,y:30,d:'u',on:0,nah:{},zm:1,vae:{},vst:0,vok:0,sai:{},sst:0,sok:0,mit:{},jat:{},jst:0,jok:0,vei:{},est:0,eok:0,neu:{},nst:0,nok:0,kou:{},kst:0,kok:0,asu:{},pst:0,pok:0,kot:{},hst:0,hok:0,osk:{},rst:0,rok:0,kts:{},ist:0,iok:0,mpt:{},mst:0,mok:0,yhp:{},yst:0,yok:0,vpv:{},dst:0,dok:0,lkr:{},lst:0,lok:0,sra:{},ust:0,uyh:0,uok:0,tyj:{},tst:0,tyh:0,tok:0,vot:{},wst:0,wyh:0,wok:0,hvo:{},fst:0,fyh:0,fok:0,vuo:{},cst:0,cyh:0,cok:0,vah:{},gst:0,gyh:0,gok:0,sim:{},bst:0,byh:0,bok:0});
let S=uusi();
/* Tallennus: laitteen muisti heti, käyttäjän oma yksityinen dokumentti (db) pienellä viiveellä. Pilveen ei kirjoiteta ennen kuin se on luettu. */
const SES=Math.random().toString(36).slice(2),sisus=z=>JSON.stringify({...z,ts:0});let muisti='',paikOk=false,yk=null,luettu=0,tunnettu=0,ajas=0,kesken=0,vanha=0,kysyy=0,tilaT='haku',pilviJ='',klT=0,yrit=0;
const tall=()=>{const j=sisus(S);if(j!==muisti){muisti=j;S.ts=Date.now()}try{localStorage.setItem(KEY,JSON.stringify(S));paikOk=true}catch{paikOk=false}pilveen()};
/* pilven dokumentti saa olla enintään 256 kt. Pitkän pelin tallennus pakataan (gzip, base64), kun se on yli PAK merkkiä. */
const PAK=9e4,paku=async j=>{if(j.length<PAK||!window.CompressionStream)return{j};try{const b=new Uint8Array(await new Response(new Blob([j]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());let s='';for(let i=0;i<b.length;i+=8192)s+=String.fromCharCode(...b.subarray(i,i+8192));return{g:btoa(s)}}catch{return{j}}},
pura=async d=>{if(!d.g)return d.j;const s=atob(d.g),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).text()};
const pilveen=(w=2000)=>{if(!yk||!luettu||kysyy||!S.on||!S.me||sisus(S)===pilviJ){talTila();return}clearTimeout(ajas);ajas=setTimeout(kirjoita,w)},
kirjoita=async()=>{clearTimeout(ajas);if(!yk||!luettu||kysyy||!S.on||!S.me)return;if(kesken){vanha=1;return}const j=sisus(S);if(j===pilviJ)return;kesken=1;talTila();const ts=S.ts||Date.now();
try{await yk.set({...await paku(JSON.stringify(S)),ts,ses:SES});pilviJ=j;tunnettu=Math.max(tunnettu,ts);tilaT='ok';klT=Date.now();yrit=0}catch(e){tilaT='virhe';if(e&&e.code==='unavailable'&&yrit++<4)ajas=setTimeout(kirjoita,4000*yrit+Math.random()*1500)}
kesken=0;talTila();if(vanha){vanha=0;pilveen(600)}},
kello=t=>{const d=new Date(t),p=x=>String(x).padStart(2,'0'),n=new Date();return(d.toDateString()===n.toDateString()?'tänään':d.getDate()+'.'+(d.getMonth()+1)+'.')+' klo '+d.getHours()+'.'+p(d.getMinutes())},
talTila=()=>{const E=$('tals');if(!E)return;E.textContent=kesken?'Tallennetaan…':tilaT==='ok'&&sisus(S)===pilviJ?'Tallennettu '+kello(klT||S.ts)+'. Voit jatkaa millä laitteella tahansa.':tilaT==='ok'?'Tallennetaan…':tilaT==='haku'?'Yhdistetään tallennukseen…':paikOk?'Tallennettu vain tälle laitteelle.':'Tallennus ei onnistu juuri nyt. Peli jatkuu, kunnes suljet sen.'};
const kelpo=z=>z&&z.v===1&&z.o&&z.nah&&z.x>=0&&z.x<W&&z.y>=0&&z.y<H&&((z.kv!==5||este[z.y|0][z.x|0])&&(z.x=14,z.y=30),1);

