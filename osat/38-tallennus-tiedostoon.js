/* ---------- tallennus tiedostoon ----------
Pelin voi viedä tiedostoon ja avata toisella laitteella tai toisessa osoitteessa. Tiedosto: {peli, versio, S}.
Osa lisää omat nappinsa valikkoon ja hahmon luontiin, joten osia 00-06 ei tarvitse muuttaa.
Tiedosto voi tulla keneltä tahansa: merkit, joilla tekstistä voisi tulla sivun koodia, poistetaan ennen avaamista. */
const TPN='terveyskeskuspeli',TPM=5e6;let tpLa=null;
Promise.resolve(window.claude?.use?.('downloads')).then(d=>tpLa=d||null).catch(()=>{});
const tpVie=()=>JSON.stringify({peli:TPN,versio:1,S}),
tpPuh=(x,n=0)=>{if(n>40)throw Error('syvä');if(typeof x==='string')return x.replace(/[<>"`&]/g,'');if(Array.isArray(x))return x.map(y=>tpPuh(y,n+1));if(x&&typeof x==='object')return Object.fromEntries(Object.entries(x).filter(([k])=>/^[\w.-]{1,40}$/.test(k)&&k!=='__proto__').map(([k,y])=>[k,tpPuh(y,n+1)]));return x},
/* jokaisen kentän pitää olla samaa tyyppiä kuin uudessa pelissä */
tpTyy=z=>Object.entries(uusi()).every(([k,u])=>z[k]==null||typeof z[k]===typeof u&&Array.isArray(z[k])===Array.isArray(u))&&(!z.lkr?.L||Array.isArray(z.lkr.L)),
tpLue=t=>{try{const d=JSON.parse(t);if(!d||d.peli!==TPN)return null;const z=tpPuh(d.S);return z&&tpTyy(z)&&kelpo(z)&&z.on&&z.me?z:null}catch{return null}},
tpNimi=()=>{const d=new Date(),p=x=>String(x).padStart(2,'0');return`${TPN}-${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}.json`},
tpTal=async()=>{tall();const f=tpNimi(),b=new Blob([tpVie()],{type:'application/json'});if(window.claude?.use){if(!tpLa)return'Tiedostoon tallennus ei onnistu tässä näkymässä.';try{await tpLa.save({filename:f,data:b});return'Peli on tallennettu tiedostoon.'}catch{return'Tiedostoa ei tallennettu.'}}
const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),6e4);return'Tiedosto '+f+' on tallennettu laitteen latauksiin.'},
tpOta=z=>{const e=JSON.stringify(S),oli=S.on&&S.me;try{ota(z);S.ts=Date.now();muisti='';pilviJ='';if(!yk)tilaT='virhe';tall();if(S.sis)jatka()}catch{if(oli)ota(JSON.parse(e));else{S=uusi();$('peli').hidden=true;luo()}tkIk('<h2 id="tkh">Tiedostoa ei voitu avata</h2><p>Pelisi on ennallaan.</p>',[['Selvä',()=>{},1]])}},
tpAvaa=()=>{const i=document.createElement('input');i.type='file';i.accept='.json,application/json';i.onchange=async()=>{const f=i.files[0];if(!f)return;const z=f.size<TPM?tpLue(await f.text()):null;
if(!z){tkIk('<h2 id="tkh">Tiedostoa ei voitu avata</h2><p>Valitse tiedosto, jonka tallensit tästä pelistä.</p>',[['Selvä',()=>{},1]]);return}
tkIk(`<h2 id="tkh">Avataanko tämä peli?</h2><p><b>${esc(z.me)}.</b> ${missa(z)}</p>${S.on&&S.me?'<p>Nykyinen peli tällä laitteella poistuu.</p>':''}`,[['Avaa peli',()=>{tkIkK();tpOta(z);return 0},1],['Peru',()=>{}]])};i.click()};
{const vm=$('menu').onclick;$('menu').onclick=()=>{vm();$('tals').insertAdjacentHTML('afterend','<button id="tpt">Tallenna tiedostoon</button><button id="tpa">Avaa tiedostosta</button><p id="tpv" role="status" style="margin:0;font-size:14px;color:var(--mut)">Tiedostolla voit siirtää pelin toiselle laitteelle.</p>');$('tpt').onclick=async()=>{const t=await tpTal();if($('tpv'))$('tpv').textContent=t};$('tpa').onclick=tpAvaa};
const u=document.createElement('button');u.id='tpu';u.textContent='Avaa tallennettu peli tiedostosta';u.onclick=tpAvaa;u.style.cssText='width:100%;margin-top:8px';$('alku').parentElement.after(u)}

