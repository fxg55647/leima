# Leima Meeting Proof — mobiilikuvauksen toteutussuunnitelma

Päiväys: 20.9.2026. Tila: ehdotettu toteutussuunnitelma nykyisen lähdekoodin pohjalta; ei toteutus eikä todistus protokollan turvallisuudesta.

## 1. Tavoite ja sovitut lähtökohdat

Lisätään nykyiseen Android-sovellukseen kuvausistunto, jossa käyttäjä ottaa useita valokuvia ja sovellus tallentaa niiden ympäriltä jatkuvaa sensoriaineistoa. Toinen puhelin voi liittyä sensoritodistajaksi: se mittaa sensoreita ja lukee QR-koodeja kameralla, mutta ei tallenna kuvia tai videota. Molemmat voivat myös valita kuvaajan roolin.

Ensimmäiset kuvauskohteet ovat pelto, ulkotyömaa ja metsä. Sovellus ohjaa ottamaan esimerkiksi neljän kuvan sarjan, jossa kokonaisuus ja yksityiskohdat täydentävät toisiaan. Lisäksi tarjotaan vapaa kuvaus. Kuvauspohjat kuuluvat ensimmäiseen monikuvaisen istunnon toteutukseen.

Kohtaamisen lopussa puhelimet lukevat vuorotellen toistensa kertakäyttöiset QR-haasteet. Näin niiden erilliset todistepaketit voidaan yhdistää samaan istuntoon. QR-dekoodaus toteutetaan paikallisesti ilman tekoälymallia tai pilvipalvelua.

Kummastakin puhelimesta syntyy oma ZIP. Käyttäjä toimittaa molemmat Leimaan nykyistä usean todisteen työnkulkua laajentamalla. Paketit voi kopioida samaan puhelimeen tai tietokoneelle millä tahansa toimivalla tavalla. Automaattinen Bluetooth-/Wi-Fi-siirto tai puhelinten välinen USB-protokolla ei ole tämän ensimmäisen toteutuksen edellytys.

Suunnitelman rajaus: ensimmäinen julkaistava kuvausversio sisältää valokuvat, usean kuvan istunnon, sensoritodistajan, vastavuoroisen QR-luvun, omien pakettien allekirjoituksen sekä Leiman deterministisen paketti- ja paritarkistuksen. Videokuvaus, UWB, BLE-mittaus, palvelinhaasteet ja laiteattestaatio ovat erillisiä jatkovaiheita. GNSS-raakakeruu toteutetaan omassa vaiheessaan ennen spoofauksen tutkimista. Tavoitteena ei vielä ole luvata varmennettua fyysistä etäisyyttä tai absoluuttista sijaintia.

## 2. Nykyinen koodipohja ja tarvittavat muutokset

| Nykyinen osa | Koodista tarkistettu toiminta | Muutos |
| --- | --- | --- |
| `android/app/src/main/java/fi/leima/android/MainActivity.kt` | CameraX Preview + ImageCapture; yksi JPEG muodostaa heti oman ZIP:n | Erotetaan kameran hallinta ja istunnon logiikka. Kuva lisätään avoimeen istuntoon; ZIP luodaan lopussa |
| `SensorRecorder.kt` | SensorManager-kuuntelijat, viiden sekunnin / 2000 näytteen liukuva puskuri; viimeisin sijainti | Uusi istuntotallennin kirjoittaa jatkuvaa lokia levylle. Nykyinen tallennin jää vanhan kuvakaappauksen käyttöön |
| `EvidenceStore.kt` | Yksi media, metadata, manifesti ja manifestin SHA-256; ei allekirjoitusta | Rinnalle uusi versioitu istuntopaketti, joka tukee useita kuvia ja myös nollaa kuvaa |
| `android/tools/verify_package.py` | Tarkistaa vain v1-paketin, jossa on yksi kuva | Rinnalle v2-tarkistus ja kahden paketin vertailu |
| `browser_session.py` | Vain tunnettu kuva ja kolme metatiedostoa; ZIP 50 MiB, purettu 100 MiB, kuva 20 MiB | Vanha tarkistus säilyy. Uusi meeting-pakettien tarkistin ja omat kokorajat |
| `main.py` | `/api/evidence/browser-sessions` vastaanottaa yhden Android-paketin | Uusi endpoint kahdelle meeting-ZIP:lle |
| `templates/index.html`, `main.py` | Bundle-työnkulku hyväksyy useita manifest-JSON-/verdict-PDF-liitteitä | Hyödynnetään nykyistä usean todisteen käyttökulkua ja lisätään meeting-ZIP-tiedostojen käsittely |

Nykyinen usean todisteen käyttöliittymä ei sellaisenaan tarkoita uuden mobiili-ZIP-skeeman tukea. Uusi parseri ja sen yhdistäminen käyttöliittymään kuuluvat toteutukseen.

Androidin nykyinen pohja: Kotlin, Compose, minSdk 28, compile/targetSdk 36, CameraX 1.5.3. Riippuvuuksia ei päivitetä laajasti tämän työn sivuvaikutuksena. Uudet kirjastoversiot lukitaan toteutusvaiheessa yhteensopivuustestin jälkeen.

## 3. Käyttäjän kulku

### 3.1 Aloitus

Kamera-osioon lisätään valinnat **Aloita kuvaus** ja **Liity todistajaksi**. Kuvaus toimii myös yksin; silloin paketti ei saa kahden osapuolen kohtaamismerkintää.

Käyttäjä näkee ennen aloitusta:

- Roolin: kuvaaja tai sensoritodistaja.
- Kuvaajalla kuvauspohjan: Pelto, Työmaa, Metsä tai Vapaa kuvaus, sekä kuvaamisen tarkoituksen.
- Mitä tallennetaan: kuvat vain kuvaajalla, liikeanturit, valittu sijainti ja QR-lukutapahtumat.
- Sijaintiluvan ja saatavilla olevien sensorien tilan sekä vapaan tallennustilan.
- Tiedon siitä, että QR-lukijan kameraruudut käsitellään muistissa eikä niitä sisällytetä todistajan pakettiin.

Kameralupa tarvitaan molemmilla QR-lukua varten. Sijaintilupa pyydetään erikseen. Puuttuva sijainti tai sensori kirjataan näkyväksi rajoitteeksi, ei keksityksi mittausarvoksi. Ilman kameralupaa voi tehdä yksittäisen sensoriluonnoksen, mutta ei suorittaa vastavuoroista QR-kohtaamista.

### 3.2 Liittyminen ja tallennus

A luo istunnon ja näyttää kutsu-QR:n. B lukee sen, tarkistaa osallistujatiedot ja näyttää oman liittymis-QR:n A:lle. Tämän jälkeen molemmat tietävät saman istuntotunnuksen ja toistensa istuntokohtaiset julkiset avaimet.

Tämä ensimmäinen vaihto on liittyminen, ei vielä lopullinen kohtaamishavainto. Sen voi tehdä ennen erilleen lähtemistä. Jos halutaan aloittaa alun perin eri paikoista, lisätään myöhemmin etänä jaettava kutsu ja palvelimen osallistujarekisteri; ensimmäinen offline-versio ei väitä tukevansa tätä työnkulkua kokonaan.

Kummankin käyttäjä aloittaa oman tallennuksensa. Puhelimet eivät lupaa yhtäaikaista aloitusta. Käyttöliittymä näyttää tallennuksen keston, onnistuneiden kuvien määrän, sensorien tilan ja aineiston koon. Kuvaaja voi ottaa useita kuvia; sensoritodistajalla näkyy samanaikaisesti mittauksen tila.

### 3.2.1 Ohjatut kuvauspohjat ja havaintopaikat

Kuvaaja valitsee pohjan ja kuvaustarkoituksen ennen ensimmäistä kuvaa. Neljä kuvaa on ehdotettu sarja, ei pakollinen vähimmäismäärä tai enimmäismäärä. Käyttäjä voi ohittaa kuvausvaiheen ja ottaa lisäkuvia istunnon kokorajojen puitteissa. Ohitukset näkyvät yhteenvedossa; vajaa sarja ei yksin tee muuten eheästä paketista virheellistä. Ohjeet ovat ennalta kirjoitettuja eikä niiden näyttäminen vaadi tekoälyä.

| Pohja | 1. Yleiskuva | 2. Kohteen rakenne | 3. Lähikuva | 4. Täydentävä kuva |
| --- | --- | --- | --- | --- |
| Pelto | Pelto ja ympäristön maamerkkejä | Kasvusto lähempää: peittävyys, tasaisuus ja näkyvä kunto | Kasvi, lehdet, tähkä tai hedelmä; tarvittaessa näkyvä vaurio | Maanpinta ja kasvien tyvi, esimerkiksi taimet, rikkakasvit tai näkyvä märkyys |
| Työmaa | Työmaa ja sen ympäristö | Dokumentoitava työkohde tai työvaihe | Olennainen rakenne, liitos tai havaittu vaurio | Toinen kuvakulma tai yksityiskohta näkyvän mitta-asteikon kanssa |
| Metsä | Metsikkö avarasta kohdasta, ympäristö ja aukot | Useita puita mahdollisuuksien mukaan tyveltä latvaan | Lehdet, neulaset, kuori tai havaittu vaurio | Aluskasvillisuus, taimet, puiden tyvet tai näkyvät maastovauriot |

Metsässä valitaan lisäksi tarkoitus: **Yleiskatsaus**, **Puuston kunto**, **Hakkuun jälki** tai **Taimikko**. Yleiskatsaus käyttää taulukon sarjaa. Puuston kunnossa lähikuva kohdistetaan havaittuun vaurioon tai tarkasteltavaan puun osaan; hakkuun jäljessä yksityiskohtia ovat kannot ja ajourat; taimikossa taimet ja niiden lähiympäristö. Käyttäjä voi kirjata muun tarkoituksen lyhyenä tekstinä. Sovellus ei lupaa tunnistaa puulajia tai diagnosoida vauriota kuvauksen aikana.

Pellon yleiskuva ja kasvin lähikuva otetaan samaksi merkitystä havaintopaikasta: yleiskuva ensin, sitten käyttäjä lähestyy siinä näkyvää valitsemaansa kohtaa sensorikeruun jatkuessa. Lähikuvaan merkitään viittaus kyseiseen yleiskuvaan. Sama käytäntö toimii metsässä ja työmaalla. Viittaus on käyttäjän ilmoittama yhteys, jota sensorit voivat tukea; sitä ei esitetä automaattisesti todennettuna kuvan sijaintina.

Yksi sarja muodostaa **havaintopaikan**. Käyttöliittymässä näkyy esimerkiksi **Paikka 1 · Lähikuva · 3/4**, ja painikkeella **Lisää havaintopaikka** aloitetaan uusi sarja samassa istunnossa. Paikka saa oman tunnuksen ja haluttaessa käyttäjän nimen. Puuttuva GPS ei estä paikan muodostamista: nimi tai järjestysnumero ei kuitenkaan ole mitattu koordinaatti.

Neljä kuvaa kuvaa valittua havaintopaikkaa. Koko pellon tai metsäalueen kattavuus ei seuraa kuvamäärästä; laajempaa dokumentointia varten käyttäjä ottaa sarjoja eri paikoista. Automaattinen edustava otantasuunnitelma ei kuulu ensimmäiseen versioon. Nykyinen ehdotettu 20 kuvan / 10 minuutin istuntoraja koskee kaikkia sarjoja yhteensä. Tarvittaessa jatketaan uudella istunnolla.

Vapaa kuvaus sallii kuvat ilman neljän vaiheen ohjausta. Sensoritodistajaa ei pyydetä täyttämään kuvauspohjaa. Yhteenveto näyttää kuvaajalla sarjat paikoittain, vaiheiden valmistumisen, ohitukset ja lisäkuvat; kuvasarjan kattavuus erotetaan QR-kohtaamisen tilasta.

### 3.3 Kohtaamisen vahvistaminen

Kuvaus päätetään painikkeella **Vahvista kohtaaminen**. Uusia varsinaisia kuvia ei sen jälkeen lisätä tähän istuntoon. Sensorit tallentuvat vielä QR-vaihdon ajan.

1. A näyttää tuoreen loppuhaasteen; B lukee sen takakameralla.
2. B näyttää vastauksen ja oman tuoreen haasteensa; A lukee ne takakameralla.
3. A näyttää kuittauksen B:n haasteesta; B lukee sen.
4. Kumpikin viimeistelee ja tallentaa oman pakettinsa.

Kolmas pieni QR-vaihto antaa B:lle myös A:n allekirjoitetun lukukuittauksen. Se ei siirrä kuvia eikä edellytä lopullisten pakettitiivisteiden ristiinallekirjoitusta. Vaiheittainen käyttöliittymä kertoo aina **Näytä koodi** tai **Lue toisen koodi**. Takakamerat ja näytöt suunnataan vuorotellen; kahta samanaikaista ruudun kuvausta ei edellytetä.

### 3.4 Tallennus ja vienti

Lopussa näytetään kuvamäärä, kesto, sensorien kattavuus ja paikallisen QR-vaihdon tila. Teksti erottaa **Paketti valmis** -tilan Leiman myöhemmästä tarkistuksesta.

Paketin vienti käyttää Androidin tiedostovalitsinta. Nimi esimerkiksi `leima-meeting_<session>_<participant>.zip`. Sovellukseen lisätään valmiiden istuntojen lista, uudelleenvienti ja käyttäjän tekemä poisto. Molemmat ZIP:t voi myöhemmin ladata Leimaan tietokoneelta. Sovellus ei oleta, että suora puhelinten välinen kaapelisiirto on jokaisessa laiteparissa mahdollinen.

## 4. Androidin rakenne ja tilakone

Uudet tiedostot sijoitetaan `android/app/src/main/java/fi/leima/android/meeting/`-hakemistoon:

| Tiedosto | Vastuu |
| --- | --- |
| `MeetingModels.kt` | Versioidut tietomallit, roolit, tilat ja virhetyypit |
| `CaptureTemplates.kt` | Versioidut Pelto-, Työmaa-, Metsä- ja Vapaa kuvaus -pohjat, tarkoitukset ja kuvausohjeet |
| `MeetingViewModel.kt` | Käyttöliittymän tila ja käyttäjäkomennot |
| `MeetingCoordinator.kt` | Liittyminen, tallennus, QR-protokolla, keskeytys ja viimeistely |
| `MeetingScreen.kt` | Aloitus-, kamera-, QR-, yhteenveto- ja vientinäkymät |
| `CameraCaptureController.kt` | CameraX Preview, ImageCapture, ImageAnalysis ja niiden elinkaari |
| `QrCodec.kt`, `QrAnalyzer.kt` | QR:n generointi, dekoodaus ja tiukasti rajattu protokollaparsinta |
| `SessionSensorRecorder.kt` | Jatkuva IMU- ja sijaintikeruu |
| `RawGnssRecorder.kt` | Myöhemmän vaiheen raakamuotoiset GNSS-havainnot |
| `SessionJournal.kt` | Sarjoitettu lokikirjoitus, tapahtumat ja kaatumisesta palautuminen |
| `MeetingEvidenceStore.kt` | Hakemistot, manifesti, allekirjoitus ja atominen ZIP-viimeistely |
| `MeetingKeyStore.kt` | Istuntokohtainen avain, allekirjoitus ja avaimen turvatason raportointi |
| `SessionRepository.kt` | Keskeneräiset ja valmiit istunnot, vienti ja poisto |

Tilakone:

`IDLE → PAIRING → READY → RECORDING → CONFIRMING → FINALIZING → COMPLETE`

Virhetilat: `INTERRUPTED`, `CANCELLED`, `FAILED`. Yksittäisellä kuvalla on lisäksi `REQUESTED → SAVED` tai `FAILED`. Kaikki komennot tarkistetaan tilakoneessa, ei pelkästään nappien enabled-tilassa. Päällekkäiset suljinpainallukset eivät käynnistä rinnakkaista tallennusta.

Näytön kierto säilyttää istuntotilan ViewModelissa. Laitteen prosessikuoleman jälkeen levyn istuntopäiväkirja on totuuden lähde. Taustalle siirtyminen keskeyttää ensimmäisen version tallennuksen; se ei jatku huomaamatta eikä esitä katkoa yhtenäisenä aineistona. Paluussa voidaan viedä keskeneräinen aineisto tai aloittaa uusi istunto. Taustapalvelu ei kuulu ensimmäiseen versioon.

Kameraresurssit irrotetaan elinkaaren päättyessä. Myöhäinen kuvauscallback saa kirjoittaa vain siihen session/capture-tunnukseen, jolle se käynnistettiin. Viimeistely odottaa jo aloitettua kuvausta tai merkitsee sen epäonnistuneeksi ennen manifestin luomista.

## 5. Valokuvien tallennus

Käytetään nykyistä CameraX ImageCapture -pohjaa. JPEG kirjoitetaan ensin istunnon yksityiseen hakemistoon väliaikaisella nimellä. Onnistunut kuva nimetään lopulliseksi ja lisätään lokiin. Tallennusvirhe ei lisää olematonta kuvaa manifestiin.

Jokaiseen kuvaan liittyy oma metadata:

- `captureId`, `sessionId`, `participantId`, järjestysnumero.
- `observationPointId`, `templateId`, `templateVersion`, `purpose`, `shotType` ja tarvittaessa `overviewCaptureId`; lisäkuvalla `shotType: extra`. Vapaassa kuvauksessa käytetään `templateId: free`, eikä yleiskuvaviite ole pakollinen.
- Kuvauspyynnön ja valmistumisen UTC- sekä `elapsedRealtimeNanos`-ajat.
- Kuvan mitat, suunta, objektiivin suunta ja saatavilla oleva EXIF.
- Sensorilokin ajallinen viite ja tuoreimman sijaintimittauksen ikä.
- Tallennustapa sekä kuvausvirheet ja saatavilla olevat kameran ajoitustiedot.

Pyynnön tai callbackin aikaa ei nimetä valotushetkeksi. Tarkempi Camera2-/CameraX-ajoitus lisätään vasta, kun käytetyn laitteen kellopohja ja metadata on testattu. Myös EXIF-aika on laitteen ilmoittama.

Ensimmäisessä versiossa alkuperäisiä valokuvia ei jälkikäsitellä. Kohtuullinen resoluutio valitaan ennen kuvausta. Jos peittoja tai rajausta tarvitaan myöhemmin, niille suunnitellaan erillinen johdannaistiedosto ja dokumentoitu suhde alkuperäiseen; niitä ei sekoiteta nykyisen selainkuvakaappauksen tietosuojalupaukseen.

`session.json` sisältää lisäksi `observationPoints`-luettelon: paikan tunnus ja nimi, pohja ja sen versio, kuvaustarkoitus sekä vaihekohtainen tila (`captured`, `skipped`, `not_taken`). Paikan mahdollinen sijaintiarvio sisältää mittauksen lähteen, ajan ja tarkkuuden. Tarkistin varmistaa, että kuvien paikka- ja yleiskuvaviitteet osoittavat saman istunnon olemassa oleviin tietoihin. Käyttäjän kommentit merkitään käyttäjän ilmoittamiksi. Pohjan toteutunut kattavuus tallennetaan erilleen paketin eheydestä, allekirjoituksista ja kohtaamishavainnosta.

## 6. QR-protokolla ilman tekoälyä

Käytetään ZXing core -kirjaston QRCodeReader-/QRCodeWriter-toimintoja ja CameraX ImageAnalysis -syötettä. Dekoodataan vain QR-formaattia rajatulta lukualueelta. Käytetään `STRATEGY_KEEP_ONLY_LATEST`-asetusta ja suljetaan jokainen ImageProxy myös virhetilanteessa. YUV:n rowStride, pixelStride, crop ja kierto huomioidaan. QR-ruutuja ei kirjoiteta levy-, pikkukuva- tai debug-lokeihin.

Analyysi on oma kameratila. Jos Preview + ImageCapture + ImageAnalysis ei toimi jollakin laitteella luotettavasti yhdessä, vaihdetaan kuvaus- ja QR-tilojen use case -sidonnat; sensorikeruu jatkuu. Ensimmäinen versio käyttää tätä yksinkertaista vuorottelua oletuksena.

Jokainen viesti sisältää tyypin, protokollaversion, istuntotunnuksen, lähettäjän avaintunnuksen, vastaanottajan avaintunnuksen kun tiedossa, viestitunnuksen ja vaiheen vaatimat noncet. Satunnaistunnukset tuotetaan kryptografisella satunnaislähteellä; nonce vähintään 128 bittiä. Kutsussa ja liittymisessä välitetään julkiset avaimet, myöhemmissä viesteissä niiden SHA-256-tunnisteet.

Loppuvaiheen viestit:

| Viesti | Sisältö | Vastaanottajan tarkistus |
| --- | --- | --- |
| `finish_challenge` A → B | Istunto, A, B, tuore nonce A, viestitunnus | Tunnettu istunto ja A:n allekirjoitus |
| `finish_response` B → A | Edellisen viestin tiiviste, nonce A, tuore nonce B | B:n allekirjoitus ja vastaus juuri avoimeen A:n haasteeseen |
| `finish_ack` A → B | Vastauksen tiiviste, nonce B | A:n allekirjoitus ja vastaus juuri avoimeen B:n haasteeseen |

Oma luonti-/näyttötapahtuma ja toisen QR:n onnistunut lukutapahtuma tallennetaan `events.jsonl`:ään. Allekirjoitetut viestit tallennetaan sellaisenaan `pairing.json`:iin. Sama jo hyväksytty QR on idempotentti; väärän istunnon, väärän osapuolen ja väärän vaiheen viestit hylätään. Vanha loppuhaaste ei kelpaa uuden vaihdon vastaukseksi. Prototyypin paikallinen vastausaikaraja on 120 sekuntia per odotettu vastaus. Uusinta luo uuden yritystunnuksen ja noncet; vanha yritys säilyy lokissa keskeytyneenä.

Viestin allekirjoitus tehdään täsmällisistä tavusta: JSON-envelope sisältää `payloadBase64`-kentän ja allekirjoituksen. Alle kirjoitetaan viestityypin domain-erotin ja dekoodatut payload-tavut. Tarkistin ei serialisoi JSON:ia uudelleen allekirjoituksen tarkistusta varten. Kiellettyjä ovat päällekkäiset JSON-avaimet, tuntemattomat versiot, liian pitkät kentät ja yli 2 KiB QR-viestit. Lopullinen tiivis kenttämuoto lukitaan Android/Python-yhteistestillä ennen käyttöliittymää.

QR-luku on sovelluksen allekirjoitettu ilmoitus onnistuneesta dekoodauksesta. Kun ruutukuvaa ei tallenneta, Leima ei voi jälkikäteen itsenäisesti nähdä QR:n lukutilannetta. Tämä rajoite näkyy tuloksessa. QR voidaan välittää etänä: paikallinen luku ja allekirjoitus eivät yksin ole etäisyystodiste.

## 7. Sensorit, sijainti ja kellot

Istuntotallennin rekisteröi tarkoituksella valitut sensorit: kiihtyvyysanturi, gyroskooppi, magneettikenttä ja saatavilla oleva rotaatiovektori. Kaikkien sensorien automaattisen rekisteröinnin sijaan kirjataan kunkin valitun sensorin olemassaolo, rekisteröinnin tulos, valmistaja ja mittausominaisuudet.

Alustava näytteenottopyyntö: kiihtyvyys ja gyro 50 Hz, magnetometri ja rotaatio 20 Hz, sijainti noin 1 Hz. Todelliset välit tallennetaan ja raportoidaan; nämä eivät ole taattuja taajuuksia. Callback kopioi arvot rajattuun jonoon, erillinen kirjoittaja kirjoittaa JSONL:ää. Jonon ylivuoto kirjataan `droppedSamples`-tapahtumana. Anturien arvoja ei kerätä koko istunnon ajaksi muistiin.

Jokainen sensorinäyte sisältää tyypin, arvot, yksiköt skeeman kautta, sensorin aikaleiman, vastaanottoajan ja accuracy-koodin. NaN/Infinity korvataan dokumentoidusti nullilla ja virhelipulla. Sijaintiloki sisältää kaikki saadut mittaukset: koordinaatit, tarkkuuden, tarjoajan, monotoniajan, UTC-ajan, mock-merkinnän sekä saatavilla olevan korkeuden/nopeuden/suunnan.

Kummankin laitteen monotoniakello on oma. Kahden puhelimen `elapsedRealtimeNs`-arvoja ei verrata suoraan. Tallennetaan paikallisia UTC–monotoniakello-ankkureita ja kellonmuutostapahtumat. QR-viestit antavat tapahtumajärjestystä ja yhteisiä vertailukohtia, eivät tarkkaa kellojen synkronointia. Palvelinkelloankkurit ja niiden epävarmuus lisätään verkkovaiheessa.

Raaka-GNSS-vaiheessa lisätään GnssMeasurementsEvent- ja GnssStatus-keruu: GnssClock, kellon katkoslaskuri, satelliittijärjestelmä ja SVID, C/N₀, vastaanotettu satelliittiaika ja epävarmuus, pseudorange-rate ja epävarmuus, ADR sekä sen tila ja epävarmuus, carrier-taajuus ja saatavilla oleva AGC. API-versioiden ja laitteiden puuttuvat kentät merkitään puuttuviksi. Pseudorange-johdannaiset lasketaan vasta palvelimella validoidusta kellodatasta; niitä ei teeskennellä suoraan saatavaksi koordinaattiarvoksi.

## 8. Pakettimuoto v2

Esimerkkirakenne:

```text
session.json
pairing.json
events.jsonl
sensors/imu.jsonl
sensors/location.jsonl
sensors/gnss.jsonl             # vain jos kerättiin
captures/000001.jpg            # vain kuvaajalla
captures/000001.json
captures/000002.jpg
captures/000002.json
manifest.json
manifest.sha256
signature.json
```

`session.json`: `schemaVersion: 2`, `kind: meeting_session`, protokollaversio, istunto- ja osallistujatunnus, rooli, oma ja toisen avaintunniste, aloitus/lopetus, completionStatus, keruuvalinnat, laite-/sovellustiedot, saatavilla olevat kanavat ja katkot. Sensoritodistajan `captures` on tyhjä; mediaa ei vaadita parserissa tälle roolille. Kuvaajarooli vaatii vähintään yhden onnistuneen kuvan valmiille kuvausistunnolle.

Manifesti luettelee kaikkien varsinaisten sisältötiedostojen polut, tavumäärät ja SHA-256-tiivisteet. Manifesti ei listaa itseään, `manifest.sha256`:tä tai `signature.json`:ia, jotta ei synny kehämäistä tiivisteriippuvuutta. Parseri sallii vain manifestin sisältötiedostot ja nämä täsmälleen kolme kontrollitiedostoa. `signature.json` sisältää algoritmin, julkisen avaimen ja allekirjoituksen manifestin täsmällisistä tavuista domain-erottimen kanssa. Allekirjoitus on ECDSA P-256 / SHA-256; formaatiksi sovitaan ASN.1 DER ja avaimelle DER SubjectPublicKeyInfo base64-muodossa.

Istuntokohtainen Android Keystore -avain allekirjoittaa sekä QR-viestit että oman manifestin. Tarkistetaan, että paketin avain vastaa liittymisessä tunnettua avainta. Laitteiden avainten on oltava eri. Ohjelmistossa suojattu avain voidaan hyväksyä kokeilutilassa erillisellä turvatiedolla; sitä ei ilmoiteta laitteistossa varmennetuksi.

Kumpikin allekirjoittaa oman pakettinsa. Toisen lopullista manifestia ei tarvitse siirtää tai allekirjoittaa. Pakettien yhteys perustuu samaan istuntoon, samoihin osallistuja-avaimiin ja yhteensopivaan allekirjoitettuun QR-transkriptiin.

Kirjoitusjärjestys: pysäytä keruu → odota jonot ja kuvaustyöt → sulje lokit → kirjoita session/pairing → laske sisältötiivisteet → kirjoita manifesti → allekirjoita → rakenna `.partial`-ZIP → nimeä valmis ZIP → merkitse istunto valmiiksi. Valmiita sisältötiedostoja ei enää muokata. ZIP:n siirron eheyttä varten voi laskea erillisen ZIP-tiivisteen; allekirjoituksen identiteetti perustuu manifestiin, ei ZIP:n pakkausmetatietoihin.

## 9. Koko, suorituskyky ja tietosuoja

Ehdotetut kokeiluversion rajat, vahvistetaan kahden puhelimen mittauksilla:

| Raja | Alkuarvo |
| --- | --- |
| Istunnon kesto | 10 minuuttia QR-vaihe mukaan lukien |
| Valokuvia | Enintään 20 |
| Kuvaresoluutio | Tavoite noin 4 megapikseliä, laitteen tuen mukaan |
| Yksi kuva | Enintään 20 MiB ja 25 miljoonaa pikseliä |
| Yhden paketin sisältö | Enintään 100 MiB |
| Yksi ZIP | Enintään 110 MiB |
| Kahden ZIP:n HTTP-pyyntö | Enintään 224 MiB multipart-kehyksineen |
| ZIP-jäsenten määrä | Enintään 128 |
| Yksi JSONL-rivi | Enintään 64 KiB |

Rajat toteutetaan sekä sovelluksessa että palvelimessa. Varaudutaan siihen, että kuvat, lokit ja valmis ZIP ovat levyllä samanaikaisesti. Tilaa tarkistetaan ennen aloitusta, kuvausta ja ZIP:n rakentamista. Suurten pakettien käsittely ei tapahdu pääsäikeessä eikä palvelimen koko requestia muistiin lukemalla. Julkaisualustan/proxyn upload-raja tarkistetaan ennen endpointin käyttöönottoa; tarvittaessa samassa käyttöliittymässä tehdään kaksi väliaikaista uploadia ja atominen parin hyväksyntä.

JPEG:tä ei pakata uudelleen laadun heikentämiseksi. JSONL voidaan ZIP-pakata tehokkaammin. QR-lukijan frameja ei säilytetä. Sijaintia tai kuvia ei kirjoiteta tavallisiin sovelluslokeihin. Viety ZIP sisältää valitut todisteet luettavassa muodossa; vientinäkymä kertoo tämän. Paketin salaaminen Leiman avaimelle on erillinen versioitava lisä, jos aineistoa halutaan välittää toisen puhelimen kautta paljastamatta sisältöä.

## 10. Leiman vastaanotto ja tarkistus

Lisätään `meeting_session.py`, joka tarkistaa yhden v2-paketin, ja `meeting_pair.py`, joka tarkistaa kahden paketin välisen yhteyden. Reittiehdotus on `POST /api/evidence/meeting-pairs`, kentät `package_a` ja `package_b`. Vastaanottoajat ovat palvelimen havaintoja latauksesta, eivät kuvausajoista.

Tarkistusjärjestys:

1. Rajattu vastaanotto väliaikaiseen tallennukseen; pyynnön ja kummankin tiedoston kokorajat.
2. ZIP-rakenne: ei duplikaatteja, polkusiirtymiä, absoluuttisia polkuja, symlinkkejä, salattuja jäseniä, normalisointitörmäyksiä eikä pakkauspommeja. Purkurajoja valvotaan myös todellisista luetuista tavuista.
3. Skeema, tiedostolistat, koot, kuvatyypit, pikselirajat ja tiivisteet.
4. Manifestiallekirjoitus sekä QR-viestien allekirjoitukset ja avainten vastaavuus.
5. Sama istunto ja vastavuoroiset osapuolet; kaksi eri osallistujaa. A:n paketin lataaminen kahdesti ei kelpaa pariksi.
6. QR-haasteiden, vastausten, kuittausten ja viestitiivisteiden yhteensopivuus. Kummankin lokin pitää sisältää sen roolin odotetut paikalliset tapahtumat.
7. Katkot, puuttuvat kanavat ja ajallisen tulkinnan epävarmuus raporttiin.
8. Yhteinen kuitti, joka sitoo kummankin manifestitiivisteen sekä tarkistimen version.

Tuloksessa pidetään erillään `packageIntegrity`, `participantSignatures`, `pairLink`, `freshness`, `sensorCoverage` ja `physicalPresenceAssessment`. Alkuvaiheessa viimeinen on `not_assessed`: hyväksytty QR-pari ei automaattisesti tarkoita fyysisen kohtaamisen todistamista. Tekoälyä ei käytetä allekirjoitusten, pakettien tai QR-parin tarkistamiseen.

Sama jo hyväksytty manifestipari palauttaa saman tuloksen. Ristiriitaiset uudet paketit samoilla session/participant-tunnuksilla eivät korvaa aiempia hiljaisesti. Kuittien ja uniikkiusrajojen tila säilytetään pysyvässä tietokannassa, ei pelkästään nykyisten muistisanakirjojen tapaan. Raakapaketit ovat yksityisessä tallennuksessa; niitä ei välitetä automaattisesti julkiseen ankkurointiin tai tekoälyanalyysiin.

Ensimmäisen version sensoriraportti kertoo mitatut suureet, puuttuvat havainnot ja havaittavat katkot. Varsinaista kahden liikkuvan laitteen GNSS-/IMU-johdonmukaisuustestiä varten tarvitaan erillinen algoritmi, kalibroitu testiaineisto ja virheellisten hyväksyntöjen/hylkäysten mittaus. Kahden puhelimen IMU-aikasarjojen ei oleteta olevan samanlaisia.

## 11. Verkkovarmennus ja vahvempi protokolla myöhemmin

Ensimmäinen versio toimii kohtaamisen aikana ilman internetiä. Tuoreet satunnaiset QR-haasteet yhdistävät istunnon, mutta palvelin ei voi todistaa niiden luontiaikaa. Raportin freshness on `local_challenge_only`.

Seuraava versio lisää palvelimen allekirjoittaman istuntotunnuksen, osallistujien avaimiin sidotut loppuhaasteet ja määräajan. Palvelin kirjaa haasteen antoajan sekä ennen määräaikaa saapuvat pienet allekirjoitetut vastaukset pysyvästi. Suuret kuvat voi ladata myöhemmin. Pelkkä vanhan palvelinhaasteen löytyminen myöhemmin ladatusta ZIP:stä ei todista, että vastaus syntyi määräajassa.

Laiteattestaatio lisätään erikseen: palvelin antaa attestation-challengen, tarkistaa varmenneketjun, luotetut juuret, peruutukset, challenge-sidonnan, sovellustunnisteen ja sovitun laiteturvapolitiikan. Avaimen varmentaminen ei varmista jokaista sensorinäytettä tai sitä, mitä kamera fyysisesti näki.

BLE RSSI, UWB secure ranging ja satunnaiset liikehaasteet ovat myöhempiä evidenssikanavia. RSSI:tä ei muunnettaisi tarkaksi senttimetrimääräksi. Myöskään 10–30 cm etäisyyttä ei pakoteta QR-luvun oletukseksi: luettava etäisyys riippuu kamerasta ja koodin koosta. Etäreleointi ja manipuloitu sovellus kuuluvat erillisiin hyökkäystesteihin.

Videokuvaus voidaan lisätä CameraX VideoCapturella uuden raja- ja pakkaussuunnitelman jälkeen. Sen pitää ratkaista keskeytyneen tiedoston viimeistely, tallennustila, lämpeneminen, äänen erillinen valinta ja videoaikajanan sensorikohdistus. Videota ei lisätä ensimmäisen valokuvaversion sivutuotteena.

## 12. Toteutusjärjestys ja hyväksymiskriteerit

### Vaihe 0 — yhteiset sopimukset ja kehitysympäristö

Kirjoitetaan v2-skeema, QR-viestiesimerkit ja yhteiset Android/Python-testivektorit. Varmistetaan JDK 17, Android SDK ja nykyisen sovelluksen käännös. Aiempi README ei osoita, että laitetestit olisi ajettu.

Valmis, kun samat QR-payload-tavut, tiivisteet ja ECDSA-allekirjoitukset voidaan käsitellä molemmilla kielillä ja vanhan Android-pohjan build-tilanne on kirjattu.

### Vaihe 1 — yhden puhelimen monikuvainen istunto

Toteutetaan tilakone, kamerakontrolleri, levylle kirjoittava sensori-/sijaintiloki, useat kuvat, tilarajat, keskeytyminen, istuntolista ja ZIP-vienti. Paketti on vielä kehitysaineisto, jos allekirjoitusvaihe puuttuu.

Tässä vaiheessa toteutetaan myös neljä kuvauspohjaa, metsän tarkoitusvalinnat, ohjattu kuvausjärjestys, vaiheiden ohittaminen, lisäkuvat ja useat havaintopaikat. Yhteenveto ryhmittelee kuvat paikoittain ja näyttää puuttuvat vaiheet.

Valmis, kun 10 kuvan istunto ja 10 minuutin sensorikeruu onnistuvat ilman muistinkäytön kasvua istunnon keston mukana; kaikki kuvat ja tapahtumat löytyvät paketista ja keskeytys näkyy oikein.

Lisäksi jokaisella ohjatulla pohjalla onnistuu neljän kuvan sarja, vapaassa kuvauksessa lyhyempi sarja ja samassa istunnossa kaksi eri havaintopaikkaa. Kuvien tarkoitus, vaihe ja yleiskuvaviite säilyvät viennissä. Ohitettua vaihetta ei näytetä kuvattuna.

### Vaihe 2 — sensoritodistaja ja QR-paritus

Lisätään ZXing, liittymisvaihto, Keystore-avain, kolme loppuvaiheen QR-viestiä ja molempien omien pakettien allekirjoitukset. Todistajapaketti sallii nolla kuvaa.

Valmis, kun kahdella oikealla puhelimella syntyy yhteensopiva kuvaaja/todistaja-pari ilman kameraframejen tallentamista todistajalla. Väärä istunto, vanha haaste ja vaihdettu avain hylätään. Molemmat kuvaajina testataan myös.

### Vaihe 3 — tarkistimet ja Leiman käyttökulku

Lisätään CLI-tarkistin, palvelinparserit, pysyvä kuitti ja käyttöliittymän kaksi ZIP-valintaa nykyisen usean todisteen työnkulun yhteyteen. Tulokset ovat deterministiset ja ilmoittavat todistamisen rajat.

Valmis, kun molemmat ZIP:t voidaan siirtää käsin tietokoneelle, ladata Leimaan ja saada yhteinen manifestipariin sidottu kuitti. Yksikin muuttunut sisältötavu estää eheän parin hyväksymisen. Vanhojen v1-pakettien vastaanotto toimii edelleen.

### Vaihe 4 — raakadata ja fyysinen pilotointi

Lisätään raakamuotoinen GNSS-keruu. Mitataan akku, lämpötila, lokimäärät, QR-luettavuus ja sensorien saatavuus eri puhelimissa. Kerätään vertailuaineistoa lähestymisestä, paikallaanolosta, erillisistä liikkeistä ja sisätiloista.

Valmis, kun havaintojen puuttuminen ja epävarmuus on raportoitu laitekohtaisesti ja aineisto soveltuu myöhemmän vertailualgoritmin kehitykseen. Pelkkä tämän vaiheen valmistuminen ei vielä anna spoofauksen torjuntalupausta.

### Vaihe 5 — palvelinhaasteet ja attestaatio

Lisätään luvun 11 verkkoprotokolla ja attestaatio. Tämän jälkeen arvioidaan UWB:n, liikehaasteiden ja videon lisäarvo mitatuilla kokeilla.

Vaiheet 1–3 muodostavat ensimmäisen käyttökelpoisen valokuvauksen ja kahden paketin yhdistämisen kokonaisuuden. Vaihe 4 on tarpeen alkuperäisen GNSS-idean tutkimiseen; vaihe 5 vahvistaa alkuperää ja tuoreutta.

## 13. Testit

### Automaattiset testit

- Kuvauspohjat: jokainen pohja ja metsän tarkoitusvalinta, vaiheiden ohitus, lisäkuva, kaksi havaintopaikkaa, vapaa kuvaus ja olemattomaan tai väärän paikan yleiskuvaan osoittava viite.
- Tilakone: kaksoispainallukset, kuvaus QR-vaiheen jälkeen, myöhäiset callbackit, keskeytys ja viimeistelyn uusinta.
- Paketit: nolla kuvaa todistajalla, useita kuvia kuvaajalla, muokattu kuva/loki/manifesti/allekirjoitus, puuttuva tiedosto ja ylimääräinen jäsen.
- QR: oikea vaihto, väärä osallistuja, oma koodi, vanha nonce, väärä järjestys, toistuva frame, ylisuuri payload, virheellinen allekirjoitus ja eri istuntojen sekoitus.
- Yhteentoimivuus: Androidin tuottamat allekirjoitukset Pythonissa ja Python-testivektorit Androidissa.
- Kellot: UTC-kellon hyppy, epäjärjestyksessä saapuneet tapahtumat, kaksi täysin eri monotoniakellon lähtöarvoa.
- ZIP-vastaanotto: pakkauspommi, duplikaatit, polkusiirtymä, liian suuri purettu sisältö, rikkinäinen JPEG ja samasta paketista tehty pari.
- Kuitti: sama upload uudelleen, kaksi samanaikaista pyyntöä, palvelimen uudelleenkäynnistys ja ristiriitainen myöhempi upload.

### Oikeilla laitteilla

- Ohjattu sarja pellolla, ulkotyömaalla ja metsässä: ohjeen ymmärrettävyys, yleiskuvan ja lähikuvan yhdistäminen, uuden havaintopaikan aloittaminen ja puuttuvan vaiheen näkyminen yhteenvedossa.
- Vähintään kaksi eri valmistajan Android-puhelinta; alarajan API 28 erikseen jos tuettu laite saatavilla.
- QR kirkkaassa valossa, hämärässä, heijastuksissa ja eri näytön kirkkaudella; puhelinten vuorottelu ilman ohjaajan apua.
- Kameran/sijainnin lupa estetty tai poistettu, karkea sijainti, GPS pois ja raakamuotoisen GNSS:n puuttuminen.
- Näytön kääntö, lukitus, puhelu, taustalle siirtyminen, prosessin tappaminen ja tallennustilan loppuminen.
- 20 kuvaa, 10 minuutin tallennus, kuvan kirjoituksen aikainen lopetus sekä katkennut vienti ja uusinta.
- Todistajan ZIP:n ja sovelluksen tallennushakemistojen tarkistus: ei JPEG-/video-/QR-frame-tiedostoja.
- QR:n etävälityskokeilu: tulos ei saa väittää etäisyyttä todennetuksi pelkän QR-vaihdon perusteella.

Komennot toteutusvaiheessa:

```text
# android-hakemistossa
gradlew.bat :app:assembleDebug :app:lintDebug :app:testDebugUnitTest
gradlew.bat :app:connectedDebugAndroidTest

# projektin juuressa, kun uudet testit on luotu
python -m pytest test_browser_session.py test_browser_session_regressions.py test_meeting_session.py test_meeting_pair.py
```

## 14. Teknisten valintojen lähteet

- CameraX valokuvan tallennus: https://developer.android.com/media/camera/camerax/take-photo
- CameraX ImageAnalysis, backpressure ja ImageProxy-elinkaari: https://developer.android.com/media/camera/camerax/analyze
- ZXing core ja QR-koodit: https://github.com/zxing/zxing
- Raaka-GNSS ja laitekohtaiset rajoitteet: https://developer.android.com/develop/sensors-and-location/sensors/gnss
- Android Key Attestation ja palvelimella tehtävä tarkistus: https://developer.android.com/privacy-and-security/security-key-attestation

Lähteet tarkistettu 20.9.2026. Kuvausistunnon protokolla, tiedostomuoto ja rajat ovat tässä dokumentissa ehdotettuja Leiman ratkaisuja; lähteet eivät todista niiden turvallisuutta.
