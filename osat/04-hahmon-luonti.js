/* ---------- hahmon luonti ---------- */
const OPT=[['sk','Ihonväri',IHO],['h','Hiukset',TYY],['hc','Hiusten väri',HV],['pv','Paidan väri',PV]];
const luoPiirra=()=>{$('kuva').innerHTML=kuva(S.o);
$('val').innerHTML=OPT.map(([k,l,A])=>`<div style="margin-top:12px"><b>${l}</b><div class="vr" role="group" aria-label="${l}">${A.map((a,i)=>k==='h'?`<button data-k="${k}" data-v="${i}" aria-pressed="${S.o[k]===i}">${a}</button>`:`<button class="c" data-k="${k}" data-v="${i}" aria-pressed="${S.o[k]===i}" aria-label="${l} ${i+1}" style="background:${a}"></button>`).join('')}</div></div>`).join('')+`<div class="vr" style="margin-top:14px"><button data-k="gl" aria-pressed="${!!S.o.gl}">Silmälasit</button><button data-k="pa" aria-pressed="${!!S.o.pa}">Parta</button></div>`};
$('val').onclick=e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;S.o[k]=b.dataset.v==null?+!S.o[k]:+b.dataset.v;tall();luoPiirra();$('val').querySelector(`[data-k=${k}]${b.dataset.v==null?'':`[data-v="${b.dataset.v}"]`}`).focus({preventScroll:true})};
$('arvo').onclick=()=>{S.o=arvo();tall();luoPiirra()};
$('nimi').oninput=e=>{S.me=e.target.value;$('nerr').textContent='';tall()};
$('nimi').onkeydown=e=>{if(e.key==='Enter')$('alku').click()};
$('alku').onclick=()=>{if(!S.me.trim()){$('nerr').textContent='Kirjoita ensin nimesi.';$('nimi').focus();return}S.me=S.me.trim();S.on=1;tall();nayta();tarina()};
const tarina=()=>{if(S.tar)return;puhe({n:'Tervetuloa, '+S.me,o:S.o},['Tältä alueelta ovat kadonneet perusterveydenhuollon palvelut. Kenelläkään ei ole omalääkäriä.','Sinun tehtäväksesi on annettu perustaa palvelut kokonaan uudelleen. Alueelle tulee terveyskeskus, joka toteuttaa omalääkärimallia ja palvelee väestöä mahdollisimman hyvin.','Olet uusi alueella. Ennen kuin terveyskeskusta voi rakentaa, sinun pitää perehtyä alueen väestöön ja sen tarpeisiin.','Aloita Kertusta. Hän teki uransa Tilastokeskuksessa ja tuntee alueen luvut. Hänen talossaan on oranssi katto.'],()=>{S.tar=1;tall()})};

