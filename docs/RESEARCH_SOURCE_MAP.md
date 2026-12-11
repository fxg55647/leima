# Lähdekartta ja julkaisuista johdettu tutkijahakemisto

Kartta on itsenäinen paikallisesti avattava HTML, joka rakennetaan samoista
tietueista kuin muut esitykset. Selain ei lataa ulkoisia kirjastoja, aineistoja
tai yksityisen repon sisältöä. Lukeminen ei edellytä palvelinta.

## Koppistutkimuksen kartta

```powershell
.venv\Scripts\python.exe -m research.source_map research/bombardier-beetle/research.json research/bombardier-beetle/source-catalog.json --out outputs/bombardier-beetle/source-map.html
```

Koko demo (`python -m research.bombardier-beetle.build_demo`) rakentaa saman kartan
ja linkittää sen demon aloitussivuun. Kartta ja sen lähtötietue sisältyvät demon
tiedostotiivisteisiin. Tämä ei ole ulkoisesti aikaleimattu vahvistus.

## Päivittäminen tutkimuksen aikana

1. Lisää uusi lähde `research.json`-tiedostoon, jos se liitetään tutkimuksen
   väiteperustaan. Vasta löytynyt viite voi olla ensin kartan
   `additional_sources`-listassa. Älä tee samasta DOI:sta kahta solmua.
2. Täydennä `source-catalog.json`-tiedoston `source_details`. Jokaisella lähteellä
   on pysyvä ID, lyhyt karttanimi, julkaisun aihe ja työn tilat. Tutkimuksen
   lähtölähteiden otsikot ja URL:t luetaan `research.json`-tiedostosta.
3. Kirjaa todellinen tarkastuspäivä, tarkastusperusta (`basis_url`), tarkka kohta
   (`locator`) ja tarkastuksen rajaus (`scope`). Säilytä vanha päivä, jos tietoa
   ei tarkastettu uudelleen. Kirjaa lukemisen laajuus `reading_scope`-kenttään.
4. Lisää varmistettu viittaus `citations`-listaan: `from`, `to` ja samat
   tarkastusperustan kentät. Viittaus on suuntautuva yhteys ja voi kuulua sykliin.
   Lähteen viittausluetteloon kuuluminen ei ole näyttöä väitteen puolesta.
5. Lisää nimeltä tarkastettu tekijä `people`-listaan ja linkitä tämän ID lähteen
   `authors`-listaan. Nimien samankaltaisuus ei yksin oikeuta henkilöiden
   yhdistämistä. `authors_complete: false` kertoo puuttuvista tekijöistä.
6. Rakenna kartta uudelleen. Muutokset näkyvät uudessa HTML:ssä. Tämä ei ole
   jatkuvasti taustalla hakeva tai selaimen sisällä tietoja kirjoittava palvelu.
   Lähtötietueiden muutoksia voi ehdottaa normaalisti PR:llä.

`additional_sources`-lähteen voi myöhemmin siirtää tutkimuksen lähdelistaan
säilyttäen saman ID:n ja poistamalla sen kartan lisälähteistä. Viittausyhteydet
ja tekijälinkit säilyvät. Validaattori hylkää ID- ja DOI-duplikaatit sekä
olemattomiin lähteisiin tai henkilöihin viittaavat yhteydet.

## Suunnitelma: rekursiivinen viitehaku ja päivittyvä tutkimuskentän kartta

Lähdekeruu alkaa tutkimuskysymyksestä ja yhdestä tai useammasta lähtöjulkaisusta.
Haku seuraa sekä julkaisun lähdeluetteloa taaksepäin että siihen viittaavia
myöhempiä julkaisuja eteenpäin. Tutkimuskysymykseen liittyvät uudet julkaisut
toimivat seuraavan kierroksen lähtöpisteinä. Haku voidaan rajata esimerkiksi
viiteportaiden määrällä, julkaisumäärällä tai ajoajalla. Kirjaa käsitellyt ja
odottavat kohteet, jotta sama viite ei käynnistä uutta kierrosta ja hakua voi
jatkaa keskeytyksen jälkeen. Yhdistä duplikaatit DOI:n tai muun pysyvän
julkaisutunnuksen perusteella ja säilytä eri reitit, joilla sama lähde löytyi.

Sama keruu tuottaa HTML-kartan **jo julkaistusta tutkimuksesta**. Haku tallentaa
julkaisujen, tekijöiden ja suuntautuvien viittausten tiedot lähdekatalogiin ja
rakentaa kartan uudelleen jokaisen tallennetun hakukierroksen jälkeen.
Kartasta voi seurata, mistä lähtöjulkaisusta kukin haara löytyi, kuka julkaisut
kirjoitti ja miten ne viittaavat toisiinsa. Merkitse hakupäivä, tietokannat,
haun rajaus ja kesken jääneet haarat, jotta lukija näkee kartan kattavuuden.

Vasta löydetyt julkaisut tulevat karttaan ehdokkaina. Viittaustiedon alkuperä,
kokotekstin saatavuus, toteutunut lukeminen ja näytön suhde omaan väitteeseen
kirjataan erikseen. Ensimmäinen kokeilu voidaan tehdä aloittamalla
kuoriaistutkimuksen lähdekatalogin ydinjulkaisuista. Julkaisukelpoinen kartta
voidaan liittää tutkimuksen julkiseen HTML-näkymään.

## Toisistaan riippumattomat tilat

- `availability`: `unknown`, `queued`, `available`, `stored`, `needs_human`.
  Saatavuus tai yksityiseen varastoon tallentaminen ei tarkoita lukemista.
- `reading`: `not_read`, `partial`, `read`. Luetun aineiston rajaus kirjataan aina.
  Tekijäluettelon tarkastus ei muuta artikkelia luetuksi.
- Näyttösuhteet tulevat nykyisen tutkimusmallin väitteistä ja niiden
  FOR/AGAINST/CONTEXT-perusteluista. Kartta ei keksi niitä viittausten perusteella.

Arkiston tallennus- ja noutotyökalu on erillinen: ks.
[aineistovaraston ohje](RESEARCH_EVIDENCE_STORE.md). `stored` päivitetään
toteutuneen tallennuksen perusteella; kartan rakentaja ei kirjaudu GitHubiin
varmistamaan aineiston senhetkistä saatavuutta. Nykyinen kartta käyttää aiemman
S10-lähdemuistion tunnistetta, joka ei vielä ole väitteisiin liitetty lähde.

## Tutkijakortit

Tutkijakortti muodostuu varmennetusta nimestä ja tähän kokoelmaan kirjatuista
julkaisuista. Julkaisun aihe ei ole väite koko henkilön asiantuntemuksesta.
Alkuversio ei arvioi ihmisten paremmuutta tai päättele nykyisiä työpaikkoja,
yhteystietoja, mielipiteitä tai yhteistyöhalukkuutta. Alkuperäislähteen tekijätieto
ja sen tarkastusperusta avautuvat kortista. Osittaisuus on näkyvä, ei piilotettu.

Kartan julkinen vienti sallii vain määritellyt kentät ja kieltäytyy lähteistä,
joiden metadatan `access` ei ole `public`. Ylimääräiset yksityiset kentät eivät
mene HTML:ään. Julkaisija tarkastaa silti valittujen kenttien sisällön: vapaaseen
tekstikenttään kirjoitettua salaisuutta ei voida tunnistaa automaattisesti.
Raakatiedostoja, yksityisiä hakulinkkejä tai arkiston polkuja ei syötetä karttaan.

## Tarkistukset

```powershell
python -m pytest tests/test_source_map.py tests/browser/test_source_map.py -q
```

Testit tarkistavat viitteiden eheyttä, julkaisurajoja, HTML:n tekstien turvallista
käsittelyä, haun ja valintojen toimintaa sekä 320/736/1200 pikselin näkymiä.
