# Riippumaton päättelyarvio: pommittajakuoriaisen tutkimusluonnos

Päivä: 5.12.2026. Tekijä: Codex-alagentti `beetle_reasoning_review`.
Malliversio: ei kirjattu; tarkkaa mallin nimeä ei ole tämän arvioijan käytettävissä.
Tarkastustaso: `report`. Tulos: `findings`.

## Tarkastettu aineisto ja rajat

Luettu neljä paikallista muistiota: alkuperäinen suunnitelma, alustava haku,
etenemissuunnitelma ja vertaileva itsevauriomuistio. Tarkastin niiden käsitteiden,
mallin määritelmien ja ehdotettujen johtopäätösten yhteensopivuutta. En avannut
alkuperäisartikkeleita, tehnyt uusia verkkohakuja, tarkistanut lainauksia tai
ajanut laskentakoodia. Alla oleva arvio koskee raportin päättelyä, ei lähteiden
oikeellisuuden riippumatonta vahvistamista.

Työpuun lähtö-HEAD: `93f68f289108b7abe307625f560b72f1a221a61c`.
Tarkastetut muistiot olivat paikallisia tiedostoja; HEAD ei yksin yksilöi niiden
sisältöä. SHA-256-tiivisteet tarkastushetkellä:

| Tiedosto | SHA-256 |
|---|---|
| `original-plan.md` | `03b48b37d797f74ee6ae564b73b91c19824b5a2fd4562afac4aade7a5b8e019c` |
| `preliminary-search-2026-10-05.md` | `bfc25bb6a9f594c2d21799861969553f4b4cb3857f308bb6ec9675d56999e410` |
| `research-roadmap-2026-10-05.md` | `3b5b851dc1f388dda56278c4c400a12a9a55d6dfaaa107783a44facc36ab82cd` |
| `comparative-self-damage-2026-10-05.md` | `91c80475a06eb5013c885d95949db2665870c030c376570dd611d299f95e7851` |

## BR1 — Kudoksen vaurio ja sen lisääntymiskustannus tarvitsevat eri muuttujat

**Kohde:** etenemissuunnitelman H1-taulukko sekä mallin `d`-määritelmä.
**Prioriteetti:** 1. **Tyyppi:** `reasoning`.

H1 edellyttää oman kudoksen vauriota, mutta laskentamallin `d` tarkoittaa vaurion
aiheuttamaa suhteellista lisääntymistappiota. Muistio erottaa nämä sanallisesti
oikein. Mallissa ei kuitenkaan ole erillistä kudosvaurion muuttujaa. Siksi
`d > 0` ei yksin osoita kudosvauriota: sama havaittu lisääntymistappio voisi
johtua esimerkiksi eritteen tuottamisesta tai käsittelyn rasituksesta.
Vastaavasti kudosvaurio voi esiintyä ilman mitattavaa lisääntymistappiota.

**Ehdotus:** kuvaa kudosvaurio erillisenä havaittavana suureena `I`, ja käsittele
`d` sen mahdollisena seurauksena, ei vaurion mittarina. Demon nykyinen lasku
osoittaa ehdollisen kustannus–hyötytuloksen. Sen ei tule yksin väittää osoittavan
itsevauriollista biologista välivaihetta. Tuotantokustannuksen, käsittelyrasituksen
ja kudosvaurion erottaminen tarvitsee muistiossa jo ehdotetut kontrollit.

## BR2 — Laukeava ja laukeamaton hyökkäys eivät välttämättä ole vertailukelpoisia

**Kohde:** mallin hyökkäyshaara `(1-a)e0 + a e1(1-d)`.
**Prioriteetti:** 2. **Tyyppi:** `sensitivity`.

Malli käyttää laukaisemattomien hyökkäysten selviytymiselle samaa `e0`:aa kuin
lähtöpuolustuksen kaikille hyökkäyksille. Tämä on mahdollinen havainnollistava
oletus, mutta laukaisu voi riippua hyökkäyksen vakavuudesta tai saalistajasta.
Silloin `a`:n muuttaminen ei ole pelkkä satunnainen laukaisujen vähentäminen:
myös hyökkäysten koostumus ja ehdollinen lähtöselviytyminen muuttuvat. Lisäksi
laukaisun jälkeen havaittua `e1`:tä ei voi suoraan verrata eri tilanteista
mitattuun `e0`:aan reaktion kausaalisen lisähyödyn arvioimiseksi.

**Ehdotus:** nimeä nykyinen lasku homogeenisten kohtaamisten malliksi. Ennen
aineistokalibrointia määrittele sama uhkatilanne molemmille vastavaihtoehdoille;
tarvittaessa käytä saalistaja- ja vakavuusluokille omia `p`, `a`, `e0` ja `e1`
-arvoja. Demon herkkyysmuutos `a=0.25` on parametrikoe tämän oletuksen sisällä,
ei empiirinen väite laukaisun harvinaistumisen vaikutuksesta.

## BR3 — Uskottavan kustannus–hyötyalueen löytyminen ei vielä erottele H1:tä vaihtoehdoista

**Kohde:** H1–H5-taulukko sekä vaiheiden C ja E valmistumiskriteerit.
**Prioriteetti:** 2. **Tyyppi:** `alternative`.

Muistio toteaa jo, että vaihtoehdot voivat esiintyä saman kehityshistorian eri
vaiheissa. Tästä seuraa tärkeä raja: hyödyllinen itsevauriollinen muutos tai
nykylajin mekanismikoe voi sopia samalla myös suojauksen aiempaan olemassaoloon,
ulkoiseen reaktioon tai annostelun tuottamaan hyötyyn. Yhden H1-yhteensopivan
parametrialueen löytyminen ei siksi anna sille suhteellista tukea H2–H4:ään
nähden. Suunnitelman vaatimus erottelevasta ennusteesta on hyvä, mutta konkreettista
vaihtoehtojen välillä erottavaa havaintoa ei ole vielä määritelty.

**Ehdotus:** lisää yksi täsmällinen kontrasti, jossa kaksi rajattua selitystä
ennustavat eri tuloksen samalle mitattavalle suureelle samoissa olosuhteissa.
Jos sellaista ei vielä voida muodostaa, nimeä ensimmäinen demo T1:n
mahdollisuustutkimukseksi ja avoimien mittaustarpeiden kartoitukseksi.
Historiallinen järjestys jää erilliseksi tutkimuskysymykseksi.

## Arvion yhteenveto

Suunnitelma erottaa jo poikkeuksellisen selvästi loogisen mahdollisuuden,
biologisen uskottavuuden ja toteutuneen historian sekä ilmoittaa lähteiden
osittaisen lukutilan. Huomautukset täsmentävät seuraavaa työvaihetta; ne eivät
ole näyttöä hypoteesin virheellisyydestä. Kaikki kolme ovat arvioijan avoimia
ehdotuksia. En ratkaissut omaa kritiikkiäni enkä muuttanut tutkimusväitteitä.

## Täydennys: tutkimuspaketin v0.1.0 tarkastus

Luin tämän jälkeen myös `research-v0.1.0.json`-tiedoston kokonaan.
Tarkastettu tutkimusversio: `0.1.0`. Tiedosto oli paikallinen, versionhallintaan
lisäämätön lähtöversio, joten sen sisältöä ei väitetä HEAD-commitiin kuuluvaksi.
Tiedoston SHA-256:
`556c4e0bf20834572b25b72266cfc11e226c750d8d2c805b184948133aeedec1`.

Kohdistus yhteiseen tutkimuspakettiin:

| Huomautus | Kohde | Kohteen `review_fingerprint` v0.1.0:ssa |
|---|---|---|
| BR1 | claim / C1 | `b5327f90e2ba65558c1a1e413eb5cd92b61ab486b0437c9c82ae5a10f9650877` |
| BR2 | method / method | `fe7987cd12723a54324ce87fbb3b1281859497f491a944d8f04fcac9362375ea` |
| BR3 | claim / C3 | `459df3c62db8a84f7bc07118f1f08e22a13a50f9b887ffc066fe0e8db3e5a127` |

BR1 koskee suoraan C1:n sanamuotoa: laskentamalli kuvaa oletettua itsevaurion
lisääntymiskustannusta, eikä se itsenäisesti esitä kudosvaurion mekanismia.
Ehdotan muotoa: ”Puolustusmuutos voi yhden kohtaamisen mallissa kasvattaa
odotettua jäljellä olevaa lisääntymistä, vaikka laukaisulle oletetaan
lisääntymistä vähentävä itsevauriokustannus.”

BR2 täsmentää method-kohteen yhden kohtaamisen mallin rajaa. Lyhyt lisäys
homogeenisista uhkatilanteista ja aineistokalibroinnin puuttumisesta riittää
demon menetelmäkuvaukseen.

C3 on jo nimetty avoimeksi historialliseksi hypoteesiksi, ja sen epävarmuusteksti
sisältää BR3:n keskeisen rajan. BR3 on siksi jatkotutkimuksen täsmennys, ei
väite siitä, että v0.1.0 esittäisi historian osoitettuna. C3:n nykyinen
`open`-tila tulee säilyttää; mahdollisuustulos ei oikeuta sen vahvistamista.

Tiivisteet laskettiin paikallisella `research.build.review_fingerprint`-funktiolla.
Tämä lisätarkastus ei muuttanut tarkastustasoa `report`-tasosta eikä sisältänyt
ulkopuolisten lähteiden tarkastusta tai laskennan ajoa.
