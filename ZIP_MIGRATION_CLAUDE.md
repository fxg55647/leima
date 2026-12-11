# Toteutusohje Claude Codelle: Leima ZIP-paketteihin

## Tavoite ja päätökset

Muuta Leiman web-palvelun analyysileimojen toimitus ja uudelleenkäyttö ZIP-pohjaiseksi. Käyttäjä lataa yhden paketin ja voi syöttää saman paketin validointiin, Leima-leimojen yhdistelmäanalyysiin ja verkkosivun vastaavuustarkistukseen purkamatta tiedostoja itse.

**Taaksepäinyhteensopivuutta ei tarvita.** Poista korvattavat erillislataukset ja vanhat tiedostoparien/-kolmikoiden syöttöpolut. Älä toteuta legacy-haaroja, vanhojen manifestien migraatiota tai rinnakkaista vanhaa käyttöliittymää. Päivitä testit uuteen sopimukseen.

Tämä työ ei lisää W3C VC:tä, issuer-allekirjoituksia, lompakoita tai Androidin ZIP-katselinta. Androidin nykyiset capture- ja meeting-paketit ovat eri formaatteja: älä muuta niitä tai väitä niiden olevan tämän validaattorin tukemia. Myös sähköpostin erillinen notaaritarkistus ja code-review-API jäävät omiksi toiminnoikseen.

Lue projektin CLAUDE.md ja TESTING.md. Säilytä käyttäjän keskeneräiset muutokset. Toteuta ja testaa paikallisesti; tämä ohje ei valtuuta tuotantodeployta tai pushausta.

## Nykyinen toteutus — tarkista ennen muokkausta

- main.py: build_manifest tuottaa stamp_format_version=1 -manifestin; _run_analysis muodostaa lähteen sekä verdict.pdf/txt/html/json-tavut ja säilyttää ne session storessa.
- POST /files/{session_id} julkaisee manifestin ilman stamp-kenttää Arweaveen ja lisää paikalliseen manifestiin stamp.tx_id/url-kentät.
- GET /download/{session_id}/all.zip tuottaa jo leima-stamp.zip:n. TXT/HTML/JSON generoidaan siinä uudelleen, vaikka alkuperäiset tavut ovat storessa. Korjaa tämä: pakkaa täsmälleen hashatut tavut.
- templates/partials/answer.html sisältää formaattivalinnat; templates/partials/files.html erilliset latausnapit sekä ZIP-napin.
- POST /validate odottaa source_file-, verdict_file- ja manifest_file-kenttiä. Se tarkistaa nykyisin lähteen, verdict-PDF:n ja ketjutietueen.
- templates/index.html ja /ask:n bundle-haara käyttävät bundle_manifests/bundle_verdicts-kenttiä.
- /check-correspondence käyttää manifestia ja source-indexiä erillisinä syötteinä.
- POST /api/stamp palauttaa JSON-vastauksen ilman ladattavan paketin osoitetta.
- validator.html on erillinen julkaistava validaattori. Selvitä sen julkaisupolku ja päivitä paikallinen lähde uuteen formaattiin; pysyvästi julkaistua vanhaa kopiota ei voi muuttaa tällä työllä.
- tests/test_integrity.py ja tests/browser/test_validation_ux.py testaavat nykyistä lataus-/validointipolkua. Testeissä ulkoiset palvelut on korvattu testivastauksilla.

## 1. Yksi selkeä pakettisopimus

Ota uusille analyysileimoille käyttöön stamp_format_version=2. Dokumentoi tarkka JSON-rakenne ja hyväksytyt tiedostonimet. Käytä ZIP:n juuressa tätä rakennetta:

```text
manifest.json
source.<todellinen tiedostopääte>
verdict.pdf
verdict.txt
verdict.html
verdict.json
source-index.json          # vain kun analyysillä on indeksi
```

Manifestissa tulee olla yksiselitteinen formaatin tunniste, versio, lähteen tiedostonimi sekä files-kartta, joka sitoo jokaisen sisältötiedoston nimen sen SHA-256-tiivisteeseen. Voit käyttää nykyistä sha256:<64 hex> -esitystä. Manifesti ei luettele itseään eikä ZIP:iä. Säilytä nykyiset tarpeelliset analyysi- ja TREAD-metatiedot, mutta päivitä niiden kuluttajat uuteen rakenteeseen; vanhoja input/verdict/verdict_formats-hashkenttiä ei tarvitse ylläpitää rinnalla.

Pidä muodostusjärjestys yksisuuntaisena:

1. Muodosta kaikki lähde- ja verdict-tavut kerran.
2. Muodosta niiden tiedostonimi–hash-kartta ja viimeistele manifestin metatiedot.
3. Julkaise manifesti ilman stamp-kenttää Arweaveen.
4. Lisää paikalliseen manifestiin stamp.tx_id ja stamp.url.
5. Pakkaa alkuperäiset tavut ja lopullinen paikallinen manifesti ZIP:iin.

Älä julkaise lähteitä, verdict-sisältöä tai koko ZIP:iä Arweaveen. Älä siirrä käyttäjän väitettä tai muita uusia arkaluonteisia tietoja julkiseen manifestiin vain tätä muutosta varten. Ne löytyvät paketissa olevasta verdict.jsonista.

Leiman todiste kohdistuu sisältötiedostojen tavuihin ja ankkuroidun manifestin sisältöön. Pelkkä uudelleenpakkaus voi muuttaa ZIP:n tavuja ilman sisältömuutosta: tarkistuksen tulee silti onnistua. ZIP:n omaa hashia ei tarvita eikä manifestiin saa syntyä kehämäistä hash-riippuvuutta.

## 2. Keskitetty rakentaja ja lukija

Erota paketin muodostus, turvallinen lukeminen ja sisällön eheystarkistus esimerkiksi evidence_package.py-moduuliin. Käytä samaa lukijaa kaikissa palvelimen ZIP-syöttöpoluissa. Pidä verkkohaku erillään paikallisesta ZIP-/hash-tarkistuksesta.

Lukija palauttaa validoidun manifestin ja sisältötavut. Se ei pura tiedostoja levylle eikä suorita tai renderöi paketin HTML:ää. Tarkista:

- Tunnettu formaatti ja versio, oikeat JSON-tyypit ja pakolliset kentät; virheellinen rakenne ei saa aiheuttaa 500-virhettä.
- Täsmälleen yksi manifest.json ja yksi manifestissa nimetty lähde; kaikki neljä verdict-muotoa ovat pakollisia.
- ZIP:n tiedostojoukko vastaa manifestin files-karttaa plus manifest.jsonia. Puuttuvat ja ylimääräiset tiedostot hylätään.
- Jokaisen tiedoston hash, myös TXT/HTML/JSON ja mahdollinen source-index.json. PDF:n tarkistaminen yksin ei riitä koko paketin hyväksyntään.
- Hylkää duplikaattinimet, hakemistot, absoluuttiset polut, ../-polut, kenoviivat, symlinkit, salatut jäsenet ja tuntemattomat tiedostonimet. Formaatti on litteä; älä yritä normalisoida vaarallista nimeä hyväksyttäväksi.
- Rajaa ladattavat pakatut tavut, puretut tavut per jäsen ja yhteensä, jäsenmäärä sekä manifestin koko. Käytä aluksi dokumentoituja rajoja, esimerkiksi 50 MiB pakattu, 50 MiB/jäsen, 150 MiB purettuna yhteensä, 1 MiB manifesti ja enintään 8 jäsentä. Varmista rajat normaaleilla sovelluksen tuottamilla paketeilla.
- Lue upload enintään rajaan+1 asti; älä luota pelkkään ilmoitettuun kokoon. Tarkista ZIP-metatiedot etukäteen ja toteutuneet tavumäärät rajatuilla luvuilla purun aikana. Suuri purkusuhde yksin ei ole virhe, jos rajat pitävät.
- Käsittele vioittunut ZIP, CRC-virhe ja tukematon pakkaustapa ymmärrettävinä syötevirheinä. Hylkää myös JSON:n duplikaattiavaimet.

Ketjutarkistus hakee tietueen konfiguroidusta gatewaysta validoidulla tx_id:llä. Älä käytä paketissa annettua URL:ia mielivaltaisen palvelinpuolen haun kohteena. Vertaa tietuetta koko paikalliseen manifestiin stamp-kenttää lukuun ottamatta. Gateway-häiriö tarkoittaa, ettei ankkuria saatu tarkistettua; se ei saa tuottaa vihreää onnistumista eikä perusteetonta väitettä manipuloinnista.

## 3. Lataus ja leimaus

- Korvaa latausnappirivi yhdellä napilla: Download Leima package (.zip), käyttöliittymän nykyisellä kielellä.
- Poista formaattivalinnat. Kaikki neljä verdict-muotoa ovat aina mukana.
- Käytä yhtä selkeästi nimettyä latausreittiä, esimerkiksi GET /download/{session_id}/package.zip. Poista vanhat erilliset source-, verdict-, manifest- ja source-index-latausreitit sekä korvattu all.zip-reitti.
- Vastaa application/zip ja Content-Disposition attachment; turvallinen palvelimen muodostama tiedostonimi, esimerkiksi leima-<lyhyt-session-id>.zip.
- Paketin lataaminen edellyttää onnistunutta leimausta. Keskeneräisestä analyysistä ei saa saada leimatuksi esitettyä pakettia. Vanha/puuttuva sessio tuottaa hallitun virheen.
- Älä muodosta verdict-tiedostoja uudelleen latauksessa. HTML/TXT/JSON:n tulee pysyä samoina myös jos muodostusfunktio tai malliasetus myöhemmin muuttuu.
- Tee session leimauksesta uudelleenyritysten ja rinnakkaisten painallusten suhteen turvallinen: jo onnistuneen leimauksen lataus tai uudelleenpyyntö ei saa julkaista uutta ankkuria. Älä merkitse epäonnistunutta julkaisua onnistuneeksi.

POST /api/stamp voi edelleen palauttaa koneelle hyödyllisen JSON-kuittauksen. Lisää siihen paketin download_url. API-asiakas hakee saman ZIP:n kuin käyttöliittymä. Dokumentoi, että linkki on väliaikainen, sidottu muistissa olevaan sessioon ja voi lakata toimimasta esimerkiksi palvelimen käynnistyessä uudelleen. Älä lupaa pysyvää tiedostosäilytystä. Käytä yhteistä paketinmuodostusta ja manifestisopimusta UI:n ja API:n välillä.

## 4. ZIP syötteeksi kaikkiin analyysileiman käyttökohteisiin

### Validate

Korvaa kolmen tiedoston lomake yhdellä package_file-uploadilla (.zip). Poista vanhat kolme kenttää backendista ja UI:sta. Näytä paketin rakenne-/eheystarkistus sekä Arweave-tarkistus ymmärrettävästi. Hyväksyntä edellyttää molempia.

Pidä erillinen tx_id + eml_file -notaaritarkistus toiminnassa. Jos samalla pyynnöllä annetaan ristiriitaisia tarkistustapoja, palauta selkeä virhe.

Sano tuloksessa, että sisältö vastaa ankkuroidun manifestin tiivisteitä. Pelkkä hash- ja gateway-tarkistus ei todista tutkimuksen totuutta tai tunnistetun Leima-issuerin allekirjoitusta. ZIP:n aikaleimat eivät ole luotettu leimausaika.

### Leima-leimojen yhdistelmäanalyysi (Bundle)

Korvaa bundle_manifests/bundle_verdicts ZIP-uploadien listalla, esimerkiksi bundle_packages. Tarkista jokaisen paketin eheys ja ankkuri ennen AI-analyysiä. Keskeytä, jos jokin paketti on virheellinen tai ankkuria ei voida varmistaa; älä syötä sitä AI:lle varmennettuna leimana. Rajaa myös pakettien määrä ja koko yhteensä.

Lue väite ja analyysitekstit hash-tarkistetusta verdict.jsonista. Nykyinen manifesti ei sisällä kaikkia bundle-haaran odottamia question/verdict_summary/model-kenttiä. Sovita kuluttaja oikeaan tuottajaan; älä rakenna uutta polkua puuttuvien manifestikenttien varaan. Säilytä lähdepakettien tx_id:t ja tiedostohashit yhdistelmän jäljitettävyyttä varten.

### Verkkosivun vastaavuustarkistus

Korvaa manifest_file + source-index-tiedosto yhdellä ZIP:llä. Tarkista paketti ja ankkuri ennen indeksin käyttöä. Ilman source-index.jsonia näytä, ettei paketti tue tätä toimintoa. Säilytä verkkosivun haun nykyiset turvarajat; älä anna ZIP:n metatietojen ohittaa niitä.

### Erillinen validator.html

Päivitä paikallinen lähde lukemaan uusi paketti ja tarkistamaan sama tiedostojoukko sekä kaikki hashit. Käytä selaimessa rajattua ZIP-lukijaa; älä lataa satunnaista uusinta kirjastoa CDN:stä. Jos lisäät riippuvuuden, lukitse versio ja säilytä lisenssi. Säilytä työkalun nykyinen itsenäisen jakelun tavoite. Kirjaa loppuraporttiin, jos uusi validaattori tarvitsee erillisen julkaisun ja siihen viittaavan osoitteen päivityksen; älä julkaise ilman pyyntöä.

## 5. Testit ja hyväksymisehdot

Laajenna nykyistä oikeaa /ask → /files → lataus → /validate -testiketjua uuteen formaattiin. Käytä testien nykyisiä Gemini-/Irys-korvauksia; älä leimaa oikeaan verkkoon.

Pakollinen kattavuus:

1. UI- ja API-polku tuottavat saman sopimuksen mukaisen ZIP:n, jonka validaattori hyväksyy.
2. Lähde eri päätteillä, kaikki verdict-muodot ja valinnainen source-index tarkistetaan. Jokaisen yksittäisen sisältötiedoston muutos hylätään.
3. Manifestin tai ankkuroidun tietueen muutos, puuttuva/ylimääräinen tiedosto, tuplanimi, vaarallinen polku, väärä versio, virheelliset JSON-tyypit, viallinen/salattu ZIP ja kokorajojen ylitys hylätään hallitusti.
4. Gateway-häiriö ei tuota hyväksyntää. Leimausvirheen jälkeen ei voi ladata valmiiksi leimattua pakettia; uudelleenyritys onnistuu. Jo onnistuneen leimauksen uusinta ei tee uutta uploadia.
5. Pakatun kuoren muuttaminen samoilla sisältötavuilla ei riko hyväksyntää. Lataus käyttää alkuperäisiä hashattuja export-tavuja.
6. Bundle hyväksyy useita kelvollisia paketteja ja keskeyttää ennen AI-kutsua virheellisestä paketista. Vastaavuustarkistus hyväksyy indeksillisen paketin ja ilmoittaa puuttuvasta indeksistä.
7. Vanhat erilliset latausreitit eivät enää palvele tiedostoja; erillistiedostojen syöttösopimusta ei ylläpidetä. Notaarin oma tarkistus säilyy.
8. Selaintesti 360 px ja 1440 px: yksi latausnappi, yksi validointiupload, onnistuminen ja manipuloinnin havaitseminen. Testaa myös erillisen validaattorin uusi ZIP-polku.

Aja TESTING.md:n mukaiset backend- ja selaintestit projektin ympäristössä. Päivitä README.md:n lataus-, validointi-, API- ja bundle-ohjeet sekä TESTING.md. Dokumentoi pakettisopimus omaan lyhyeen tiedostoon.

Valmista on, kun käyttäjä voi ladata leiman, tarkistaa sen ja käyttää sitä uudessa analyysissä yhtenä ZIP:nä ilman käsin purkamista; kaikki mukana olevat sisältötiedostot ovat ankkuroidun manifestin suojaamia. Raportoi toteutetut muutokset, ajetut testit ja mahdollisesti vielä julkaisematta oleva erillinen validaattori. Älä kutsu toteutusta VC-tueksi tai Android-katselimeksi.
