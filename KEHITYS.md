# Pelin kehittäminen

## Työn kulku

1. Muokkaa vain kansion `osat/` tiedostoja. `index.html` syntyy niistä, joten sitä ei muokata suoraan.
2. `python koonti.py` kokoaa pelin ja tarkistaa koodin. `python verkkosivu.py` tekee siitä julkaistavan sivun kansioon `sivusto/`.
3. Aja testit kansiossa `testit/`.
4. Päivitä dokumentti jokaisen pelimuutoksen yhteydessä: `dok/tee.js`, versionumero (etusivu ja alatunniste), kaavat ja muutosloki (Liite C). Nykyinen versio on 1.17. Rakennus: `node dok/tee.js` (tarvitsee paketin docx).

Kun muutos hyväksytään main-haaraan, GitHub kokoaa pelin ja päivittää sivun.

## Osat

| Tiedosto | Sisältö |
|---|---|
| 00 | Sivun runko ja kaikki tyylit |
| 01–02 | Apufunktiot, hahmot, kartta, talot ja huoneet (`PAIKAT`, kuvakkeet) |
| 03–05 | Tila `S`, tallennus (laite ja pilvi), hahmon luonti, liikkuminen |
| 06 | Keskustelumoottori: `osa`, `liuku`, `nap3`, liukusäätimet `LI`, tavoiteteksti, mitalit |
| 11–18, 20–30 | Tasot 1–19, yksi tiedosto tasoa kohden (taso 9 on tiedostossa 25) |
| 31 | Taso 21, vuoden simulaatio: tarpeen kertoimet ja lähteet |
| 32 | Kesken vuoden muutokset ja kalenteriversiot `smKal`, `smAp` |
| 32b | Rekrytoinnin viive: hakuajan jakauma ja kertoimet (`rkVi`), kesken oleva haku (`rkKe`), vertailu ilman tyhjiä kuukausia (`rkEi`) |
| 32c | Jatkuvuuden hyöty (`JKP`, `JKS`, `jkF`, tulossivun `jkSi`) ja lähdön todennäköisyys talossaolovuosien mukaan (`lahW`, `lahY`, `lahL`) |
| 33 | Simulaatiomoottori `smC0`: asukkaat, hoitosuhteet, jonot, väestön muutos |
| 34 | Vuoden näkymä, päätöspaneeli `smTp`, tulossivut |
| 35 | Taso 20, Väestönhallinta (`S.vah`): väestöt ennen vuotta, jako ja tasoitus vuoden jälkeen (`smJk`, `smVas`). Lähtijän väestö jaetaan osassa 33 |
| 36 | Vuodet 2–30 (`S.v1`, `S.vaih`, `S.hist`): vuosiketju, lopputilojen välimuisti, vuosihistoria, vuodenvaihde, lääkärien sopimukset, väestöt vuoden alussa (`vJak`), vertailu (`v2Ve`) |
| 37 | Jatkuvuusindeksi: käynnit asukkaittain (`ccKo`, palvelujen käynnit `ccPal`), vuoden tiivistelmä `ccTi` (tallentuu kenttään `S.hist[i].c`), tulosnäkymä `ccSi1`, valinnat `S.coc` |
| 38 | Tallennus tiedostoon ja avaus tiedostosta (`tpTal`, `tpAvaa`, tarkistus `tpLue`) |
| 90 | Tasojen luettelo `TK`, napit, käynnistys |

Osat liitetään peräkkäin samaan ohjelmaan. Ne eivät ole itsenäisiä: muuttujien nimet ovat yhteisiä, ja `const`-lista voi jatkua osasta toiseen. Nimitörmäyksen huomaa `koonti.py`.

Tasot riippuvat toisistaan: 1–2 väestö → 3 tavoite → 5–13 palvelut → 14 vastaanottopäivä → 15 lääkärit → 16 työnjako → 17–18 kiirevastaanotto ja hoitajat → 19 kalenteri → 20 väestönhallinta → 21 simulaatio.

Tilan avaimet tasoittain: vae, sai, jat, vei, neu, kou, asu, kot, sra, osk, kts, mpt, yhp, vpv, lkr, tyj, vot, hvo, vuo, vah, sim. Tallennus on avaimessa `tkmanageri1`. Vanhojen tallennusten pitää avautua aina. Jos vuoden laskenta muuttuu, vaihda `smBk`:n etuliite (`v2Ve4()` osassa 36, nyt `v7`), jolloin kesken oleva vuosi alkaa alusta.

Vuodet 2–30: `S.v1` on kopio edellisen vuoden kaikista valinnoista, ja `S.v1.v1` on sitä edellinen. `vN()` on vuoden numero. Vanhemmista vuosista tallentuu vain se, mikä poikkeaa seuraavasta (`vOh`, `vTay`). `v1Sw(f)` ajaa funktion edellisen vuoden tilassa. Edellisen vuoden lopputila `vAl()` lasketaan kopiosta (`v1M`, `smC().loppu`), eikä sitä tallenneta peliin. Laitteella on välimuisti viidestä viimeisestä (IndexedDB). Jos lopputilan sisältö muuttuu, vaihda `vTf` osassa 36: silloin vuodet lasketaan uudelleen.

Vuosi suljetaan funktiossa `v2Al`. Se kutsuu `vSul(smC())`, joka lisää yhteenvedon listaan `S.hist` (indeksi 0 = vuosi 1). Siinä kohdassa ovat käytettävissä päättyvän vuoden tulos ja edellinen lopputila. Vanhasta tallennuksesta puuttuvan vuoden 1 yhteenvedon laskee `vHk`. `vHis()` palauttaa kaikki pelatut vuodet. Pilven dokumentin raja on 256 kt, joten pidä yhteenveto pienenä.

Lääkärin vuodet talossa: `vTv(g)`, tallessa kentässä `g.tv`. Lääkärin id ei palaa käyttöön. Uusi tilan avain tulee kopioon automaattisesti `uusi()`-listasta. Jos uusi avain kuuluu vain yhteen vuoteen, tyhjennä se funktiossa `v2Al`.

### Uusi taso

Lisää: `PAIKAT` (myös `ry` ja `he`, pitkälle nimelle `LYH`), kuvake ja `avaa` (02), `uusi()`, `maali()`, `tavoite()`, mitali, `mitali`-lista, `missa`-lista, yhteenvedon osio (06; muutosnappi tulee ryhmästä itsestään), seuraavan napin teksti, oma tiedosto, `TK` (90), tyylit (00).

## Testit

Aja kansiossa `testit/`. Tarvitaan Python, paketit playwright ja pillow, ja Chrome. Windowsissa aseta ensin `PYTHONUTF8=1`.

- `alusta.py` pelaa uuden pelin tasolta 1 tasolle 21
- `vuosi.py` pelaa vuoden päätöksineen, puhelin ja tietokone
- `satunnaiset.py` 60 satunnaista terveyskeskusta; tase, menneisyys ja vika pitää olla 0
- `vaestojako.py` väestöjen koot, lähtijän väestön jako, vuoden jälkeinen jako ja tasoitus
- `seinat.py` rakennuksesta pääsee ulos vain pääovesta, ja jokaiselle ovelle on reitti
- `toinen_vuosi.py [määrä] [siemen]` satunnaiset terveyskeskukset kahden vuoden läpi: siirtyminen, tase, tallennus ja paluu
- `toinen_peli.py` kolme vuotta painikkeilla, puhelin ja tietokone
- `kolmekymmenta.py [siemen] [vuosia] [väestö]` 30 vuotta peräkkäin: tase, id:t, talossaolovuodet, historia, tallennuksen koko, avaus uudella laitteella ja paluu
- `psykiatri.py` psykiatrin ja päihdelääkärin kattavuus
- `tyhjat_ajat.py`, `lahdot.py`, `kiire_vaikutus.py` moottorin osat
- `esim.py` ja sitten `varmistus.py` laskevat dokumentin kaavat erikseen
- `hoitosuhde.py` hoitosuhteet omalääkäriin ja muihin, omalääkärin tuntemus
- `jatkuvuus.py` lähdöt talossaolovuosien mukaan ja hyödyn kasvu 17 vuodessa
- `jatkuvuusindeksi.py` jatkuvuusindeksi verrattuna suoraan laskettuun, käyntimäärät ja tulosnäkymä
- `rekrytointi.py` hakuajan jakauma, tyhjän paikan vaikutus ja uuden lääkärin aloitus
- `verkkosivu.py` julkaistava sivu: tallennus tiedostoon ja takaisin, vialliset ja haitalliset tiedostot, ei yhteyksiä muualle
- `vanha_tallennus.py` vanhan pelin avautuminen
- `dokkuvat.py` dokumentin kuvat ja esimerkkiluvut
- `pohja_*.py` ovat muiden testien yhteisiä osia

## Sovitut periaatteet

**Pelin kieli.** Selkeää ja yksinkertaista suomea. Aina **omalääkäri**. Ei sanoja "kuorma" tai "tarve/kapasiteetti". Alueesta käytetään sen omaa nimeä.

**Valinnat.** Mitään ei ole valittu valmiiksi, ja valitsematon on punainen. Kaikessa valmiit vaihtoehdot ja säädin. Vaihtoehtoja suosituksen ala- ja yläpuolella. Tavoite on pelaajan oma, ja peliä voi jatkaa, vaikka se ei täyttyisi. Koko pelin mukana kulkeva päätös merkitään (`.paa`). Paikan ryhmä on `PAIKAT`-listan `ry` (`RYH`: 1 koko peli, 2 vuosittain, 3 joka vuosi), ja se näkyy kyltissä, yhteenvedossa ja valikossa. Tasonumeroa ei näytetä pelaajalle.

**Ulkoasu.** Ensin puhelin. Vähän animaatioita, ne voi ohittaa, eikä niiden aikana tarvitse vierittää.

**Luvut.** Oikeat tutkimukset ja tilastot, kansalliset luvut. Ei alueellisia tavoitteita eikä pieniä paikallisia tutkimuksia vertailuksi. Jos lukua ei ole, arvio ja maininta siitä. Ei Yle-vertailua. Henkilöt ovat keksittyjä. Ei tunnistettavia potilastietoja.

**Sisältö.** Uudessa terveyskeskuksessa kaikki potilaat ovat aluksi vieraita. Ei vihjata, että joku ei käyttäisi perusterveydenhuoltoa työterveyden takia. Ei sanota, että jotkut hyötyvät hoitosuhteesta muita enemmän. Simulaatio keskittyy lääkäreihin. Omalääkärien osuus on työvoimaan perustuva arvio.
