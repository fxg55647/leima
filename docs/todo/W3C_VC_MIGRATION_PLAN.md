# Leiman siirtyminen W3C Verifiable Credentials -malliin

Päiväys 22.9.2026. Päivitys 12.12.2026. Avainhistorian ensimmäinen paikallinen toteutus on valmis. VC-myöntäminen ja tuotantokäyttö ovat kesken.

### Päätös 12.12.2026 — HTTPS-identiteetti ja riippumaton avainhistoria

Leima käyttää pysyvää HTTPS-myöntäjätunnistetta. Domainin hallinta yksin ei anna oikeutta vaihtaa luotettuja avaimia. Tuotantodomainia ja vaihtoväliä ei ole lukittu.

- Offline-työkaluissa kutsuttava `credentials.keys.append_event` allekirjoittaa Ed25519-juuriavaimella ES256-julkisen avaimen vaihdon (`rotate`) tai perumisen (`revoke`). Ensimmäisellä kutsulla historia on tyhjä lista ja edellinen tiiviste on None. Aika on Unix-sekunteja ja kasvaa joka tapahtumassa. Julkaise vain jo voimaan tulleet tapahtumat. Peruminen hylkää toistaiseksi myös aiemmat allekirjoitukset kyseisellä avaimella.
- Säilytä palautettu JSON-lista myös domainin ulkopuolella. Viimeisen tietueen SHA-256-tiiviste sitoo koko ketjun edeltäjäviitteiden kautta. Suunniteltu Arweave-julkaisu sisältää vain tiivisteen ja algoritmin. Julkaisua tai riippumatonta arkistointia ei ole vielä kytketty.
- Palvelin lukee asetukset `VC_ISSUER`, `VC_ROOT_PUBLIC` (32 julkista tavua base64url-muodossa ilman täytettä), `VC_HISTORY_FILE` (JSON-listan polku) ja `VC_HISTORY_HEAD` (palautettu tiiviste). Yksityinen juuriavain jää palvelimen ulkopuolelle. Ilman tiedostopolun asetusta molemmat reitit palauttavat 404.
- `/.well-known/jwks.json` näyttää aktiiviset avaimet. `/.well-known/leima-key-history.json` tarjoaa koko allekirjoitetun historian. Tarkistaja antaa `verify_history`-funktiolle erikseen luotetun myöntäjän, julkisen juuriavaimen ja viimeisimmän tiivisteen. Vanha tiiviste todistaa vain oman historiaversionsa. Ennen tuotantoa toteutetaan riippumaton jakelu ja tuoreuden tarkistus sekä juuriavaimen palautumismenettely. `key_at` edellyttää luotettua aikaa, jota VC:n oma päiväys ei yksin osoita.

## 1. Tavoite ja suositus

Leiman kaikki ulospäin annettavat todistukset saavat yhteisen, allekirjoitetun VC-muodon. Dokumenttianalyysi, sähköposti, mobiiliaineisto, tapaamiset, koodikatselmointi ja TREAD käyttävät samaa myöntämis- ja tarkistuskerrosta, mutta kukin oman väitteensä ja hyväksymissääntönsä mukaan. Käyttäjä voi ladata todistuksen ja tarkistaa sen myös Leiman ulkopuolella.

Suositus on vaiheittainen siirtymä: ensin yhteinen VC-ydin ja analyysileiman pilotti, sitten muut todistuspolut, viimeiseksi TREADin kuluttajat. Vanhojen todisteiden tarkistus säilytetään. Raaka-aineiston paketteja, QR-protokollia ja sisäisiä tapahtumalokeja ei tarvitse muuttaa VC:iksi; VC todistaa niitä koskevan tarkistuksen ja sitoutuu alkuperäisiin tavuihin.

VC ei tee AI:n tuloksesta totta, tunnista aineiston lataajaa eikä takaa tapahtuman fyysistä aitoutta. Leiman allekirjoitus, lähteen oma allekirjoitus, aineiston eheys, julkaisun vahvistus ja vastaanottajan hyväksymispäätös ovat erillisiä asioita. Myös itsenäinen tarkistaja tarvitsee luotetun myöntäjän ja hyväksymispolitiikan.

## 2. Nykytila ja siirtymän kattavuus

Kartoitus perustuu nykyiseen työpuuhun. Siinä on keskeneräisiä ja Gitissä vielä seuraamattomia muutoksia, joten taulukko ei kuvaa varmennettua tuotantoversiota. Erityisesti ZIP-toteutuksen ja tapaamistoiminnon julkaistu tila tarkistetaan ennen toteutuksen aloitusta.

| Polku | Nykyinen toteutus tai suunnitelma | Ehdotettu VC-tyyppi ja muutos |
| --- | --- | --- |
| Dokumentti-, teksti-, verkko- ja kuva-analyysi | `main.py`: `/ask`, `/api/stamp`, `_ensure_stamped`; `evidence_package.py`: ZIP v2, tiedostotiivisteet ja Arweave-manifesti | `LeimaAnalysisCredential`: lähde, kaikki verdict-muodot, analyysimenetelmä ja ohjelmistoversio sidotaan samaan todistukseen. |
| Sähköpostianalyysi | `email_eml.py`, `main.py`: EML/IMAP, valittu MIME-osa ja DKIM-metatiedot | Sama analyysityyppi ja sähköpostievidenssin profiili; alkuperäinen viesti, analysoitu osa ja johdettu teksti erotetaan. |
| Sähköpostin notarisointi | `notary.py`: `email-notary`, EML-tiiviste, DKIM-tulos ja sähköpostiliite | `LeimaEmailNotaryCredential`: täsmällinen lausuma suoritetuista tarkistuksista; ei AI-arviota eikä väitettä henkilöllisyydestä. |
| Historiallinen sähköpostitodistus | [Erillinen suunnitelma](HISTORICAL_EMAIL_PROOF_PLAN.md), ei valmis ominaisuus | `LeimaHistoricalEmailCredential`: sääntö, rajapäivä, piilotettu sähköpostisidonta ja tila yhteisen VC-ytimen kautta. |
| Mobiili- ja selaintallenne | Androidin `EvidenceStore.kt`, `browser_session.py`, `/api/evidence/browser-sessions`, `android/tools/verify_package.py` | `LeimaCaptureCredential`: palvelimen tarkistuksen tulos. Tallennepaketti säilyy evidenssinä; kuitti ei automaattisesti tarkoita myönnettyä VC:tä. |
| Tapaaminen ja todistajalaitteet | `meeting_crypto.py`, Androidin `meeting/`, `android/docs/meeting_v2_schema.md`, `MEETING_PROOF_IMPLEMENTATION_PLAN.md` | `LeimaMeetingCredential`: tarkistettujen osallistujapakettien ja allekirjoitusketjujen tulos. Laiteallekirjoitukset säilyvät erillisinä. |
| Koodikatselmointi | `main.py`: selaimen koodipolku ja `/api/code-review`, `code_review.py` | `LeimaCodeReviewCredential`: repo, commit, tiedostojoukko, sääntöjen sisältötiiviste ja arvio. Yhtenäistetään nykyiset toisistaan eroavat manifestit. |
| Julkaisu- ja käyttöympäristön valvonta | `tread_check.py`, `tread_arweave.py`, `verify.py`, `tread.user.js`, `audit.html`, `TREAD.md` | `LeimaDeploymentCredential`: ajallisesti rajattu havainto tarkistetusta versiosta. Päivitetään myös workflowt, webhook-kuluttajat ja auditoinnit kartoituksen perusteella. |
| Tarkistus ja jatkoanalyysi | `/validate`, `/check-correspondence`, `upload_validator.py`, `validator.html`, `neutral_witness.py`, käyttöliittymän osat | Yhteinen versiotunnistus ja tarkistustulos. Jatkoanalyysi viittaa aiempaan todistukseen, eikä peri sen luottamusta ilman tarkistusta. |

## 3. Standardiprofiili

Pohjaksi valitaan [W3C VC Data Model 2.0](https://www.w3.org/TR/vc-data-model-2.0/). Se on tietomalli; allekirjoitus, avaimen luottamus ja siirtoprotokolla ratkaistaan lisäksi. Käytetään v2-kontekstia ja versionoitua Leima-sanastoa. Myöntäjä on Leima; todistuksen kohde voi olla aineisto tai tapahtuma, eikä haltijan tarvitse olla kohde.

Ensiversion allekirjoitusehdotus on [VC JOSE/COSE](https://www.w3.org/TR/vc-jose-cose/) -määrittelyn JOSE-profiili: kompakti JWS, VC suoraan hyötykuormana ja mediatyyppi `application/vc+jwt`. Leima vaatii suojattuun otsakkeeseen `typ: vc+jwt`, `alg` ja `kid`. Alustava algoritmi on ES256; kirjaston ja vähintään yhden riippumattoman tarkistajan yhteensopivuus varmennetaan ennen lukitsemista. Vanhaa VC 1.1:n JWT-mäppäystä ei sekoiteta tähän profiiliin.

Peruutustiedon lähtökohdaksi valitaan [Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/). Määritellään erikseen tuoreusrajat, allekirjoittajan luottamus ja katkosten käyttäytyminen. Nämä kolme standardia on julkaistu W3C Recommendation -tasolla 15.5.2025; lähteet tarkistettu 22.9.2026.

Leiman toteutuspäätökset:

- Käytetään aluksi vakaata HTTPS-myöntäjätunnistetta ja erikseen määriteltyä luotettujen avainten jakelua. DID tai käyttäjän lompakko ei ole ensimmäisen vaiheen vaatimus.
- Julkaistaan muuttumaton Leima-konteksti ja tyypitetyt skeemat. Kaikille omille kentille määritellään merkitys; pelkkä `@context`-kentän lisääminen manifestiin ei riitä.
- Tarkistin käyttää kiinnitettyjä, sallittuja konteksteja ja skeemoja. Todistus ei saa ohjata mielivaltaisiin verkkohakuihin.
- Lompakot, Verifiable Presentation, haltijan avaimen todistus ja valikoiva paljastaminen ovat myöhempiä integraatioita. VC-tiedoston tuki ei itsessään lupaa yhteensopivuutta minkään tietyn lompakon kanssa.

## 4. Yhteinen sisältö ja evidenssi

Alla on kenttäkartta, ei vielä valmis JSON-skeema. Leima-kohtaiset nimet ja URI:t lukitaan protokollavaiheessa.

| Tieto | Suunniteltu paikka ja merkitys |
| --- | --- |
| Tunniste ja tyyppi | Satunnainen `id`; `type` sisältää `VerifiableCredential` ja Leiman todistustyypin. |
| Myöntäjä | `issuer` viittaa vakaaseen Leima-identiteettiin; `kid` valitsee tämän identiteetin hyväksytyn avaimen. |
| Voimassaolo | `validFrom`, tarvittaessa `validUntil`. Havainto-, analyysi-, myöntämis- ja julkaisuajat säilyvät erillisinä. |
| Kohde ja väite | `credentialSubject`: tyypin rajattu väite aineistosta, tapahtumasta tai sähköpostisidonnasta. Ei oletusarvoista henkilötunnistetta. |
| Evidenssi | `evidence` ja Leima-profiili: artefaktien roolit, tavupituudet ja algoritmilla merkityt tiivisteet sekä tarkistusten tulokset. |
| Säännöt ja toteutus | Versionoitu policy-tunniste ja sisältötiiviste, sovelluksen commit; AI-polussa käytetty malli ja analyysimenetelmän versio. |
| Skeema | `credentialSchema` lukittuun tyyppiskeemaan valitun skeemaprofiilin mukaisesti. |
| Peruutus | `credentialStatus`, kun tyypin elinkaaripolitiikka sitä vaatii; puuttuva tila käsitellään tämän politiikan mukaan. |

Analyysitodistus sitoutuu alkuperäiseen lähteeseen sekä PDF-, TXT-, HTML- ja JSON-tuloksiin. PDF on käyttäjän luettava esitys, allekirjoitettu VC on koneellisesti tarkistettava todistus. Tarkistin ei päättele aitoutta PDF:ssä näkyvästä leimakuvasta tai linkistä.

DKIM-, C2PA-, PDF-allekirjoitus- ja tapaamistarkistukset tuottavat erilliset havainnot. Erottelu: läpäisty, epäonnistunut, ei saatavilla, ei sovellettavissa. Allekirjoitettu sähköpostin päiväys on lähettäjän väite ajasta; `validFrom` on myöntäjän ilmoittama voimassaolon alku. Kumpaakaan ei esitetä riippumattomana aikaleimana. Mahdollinen TSA-todiste säilytetään omana evidenssinään.

## 5. Paketti, allekirjoitus ja Arweave

Ehdotettu uusi analyysipaketti on v3: `manifest.json`, `credential.jwt`, `anchor.json` ja aineistot. Tapaamis- ja tallennepakettien nykyiset omat versionumerot eivät muutu automaattisesti tämän takia.

Riippuvuudet pidetään yksisuuntaisina:

1. Viimeistellään kaikki aineistot ja niiden tiivisteet sisältävä evidenssimanifesti.
2. VC sisältää manifestin täsmällisten tavujen tiivisteen sekä tyypin väitteen. Manifesti ei sisällä VC:n, koko ZIP:n tai myöhemmin syntyvän ankkuriviitteen tiivistettä.
3. Allekirjoitetaan VC kerran ja tallennetaan täsmälliset JWS-tavut. Tarkistaminen ei serialisoi allekirjoitettua sisältöä uudelleen.
4. Julkaisuprofiilin mukaan Arweaveen viedään joko nämä samat julkiset VC-tavut tai yksityisen VC:n tavutiivisteen sisältävä minimaalinen ankkuritietue.
5. `anchor.json` sisältää transaktiotunnisteen, julkaisumoodin ja tarvittavat tiedot ankkurin tarkistamiseen. Se on hakuvihje: tarkistin todentaa vastaavuuden, eikä luota sen ilmoittamaan onnistumiseen.

Näin transaktiotunnistetta ei tarvitse sisällyttää itseään edeltävään allekirjoitukseen eikä synny tiivistekehää. Myöntäjän VC-avain erotetaan Irys-lompakon avaimesta. Arweave-julkaisu ei korvaa VC-allekirjoitusta.

Julkaisun tilat ovat `prepared`, `signed`, `submitted`, `confirmed` ja `failed`. Määritellään, mitä vahvistus tarkoittaa Irys/Arweave-polussa: pelkkä gatewayn HTTP 200 ei yksin ole lopullisuustodiste. Pysyvä työn tila ja idempotenssitunniste estävät uuden todistuksen tai peruutusindeksin syntymisen uudelleenyrityksessä. Allekirjoituksen jälkeen VC:tä ei enää muokata; korjaus tuottaa uuden version.

## 6. Yksityisyys ja myöntäjän luottamus

Oletuksena aineisto ja sisältöä paljastava VC toimitetaan käyttäjälle yksityisesti. Julkiseen ketjuun viedään minimaalinen ankkuri. Julkinen VC sallitaan vain profiilille, jonka julkaistavat kentät on erikseen rajattu; esimerkiksi historiallinen sähköpostitodistus käyttää suunnitelmansa salaiseen satunnaisarvoon perustuvaa sidontaa. Myös tavallinen dokumenttitiiviste voi paljastaa tunnetun dokumentin, ja tunnisteet mahdollistavat yhdistämisen.

Julkisiin VC:ihin, tageihin tai lokeihin ei oletuksena kuulu alkuperäinen sähköposti, vastaanottaja, viestin otsikko, AI:n koko vastaus, sijainti, laitetunniste tai yksityinen sidonnan salaisuus. Julkistaminen esitetään käyttäjälle nykyisen leimausvaiheen yhteydessä. Pelkkä JWT-koodaus ei salaa sisältöä.

Allekirjoitusavain säilytetään salaisuushallinnassa tai KMS:ssä. Testi ja tuotanto käyttävät eri identiteettejä. Dokumentoidaan avainten kierto, vanhojen julkisten avainten autentikoitu historia, kompromissin vaikutus ja palautuminen. Todistuksen sisältämä JWK, `kid` tai URL ei yksin ole luottamusankkuri. Vuotaneella avaimella takautuvasti päivättyjä todistuksia vastaan tarvitaan myös luotettava historia ja ankkurointia koskeva politiikka.

Peruutus kertoo, ettei myöntäjä enää seiso todistuksensa takana; se ei poista vanhaa tapahtumaa tai tiedostoa. Korvaava todistus viittaa edeltäjäänsä. Statuspalvelun katkos tai liian vanha lista tuottaa tuntemattoman tilan ja estää hyväksynnän silloin, kun vastaanottajan politiikka vaatii tuoreen tilan. Offline-tarkistus voi vahvistaa allekirjoituksen ja aineiston eheyden, mutta ei lupaa ajantasaista peruutustietoa.

## 7. Tarkistus ja käyttökokemus

Yhteinen tarkistin palauttaa erilliset tulokset: formaatti/skeema, allekirjoitus, myöntäjän luottamus, voimassaolo, peruutustila, aineiston eheys, lähdeallekirjoitukset, ankkurointi ja käyttötarkoituksen hyväksyntä. Yhtä vihreää ”aito”-tulosta ei johdeta pelkästä onnistuneesta hash-vertailusta.

Tarkistusjärjestys: koko- ja formaattirajat → sallittu profiili ja algoritmi → luotettu avain ja allekirjoitus → tyyppiskeema ja aikarajat → status → paikallinen evidenssi → ankkuri → vastaanottajan politiikka. Puuttuva lähde voi jättää evidenssin tarkistamatta, vaikka VC-allekirjoitus olisi kunnossa. Tuntematon profiili hylätään ilman legacy-varatulkintaa.

Käyttöliittymä tarjoaa ”Lataa todistuspaketti” ja tarvittaessa ”Lataa VC”. Validointi hyväksyy vanhat paketit, uuden paketin ja erillisen VC:n, ja kertoo tarkalleen puuttuvat tarkistukset. Historiallisessa sähköpostissa vastaanottava palvelu tarkistaa lisäksi oman vahvistetun sähköpostinsa sidonnan. Tiedoston hallussapitoa ei tulkita henkilöllisyydeksi. Tuleva haltijasidottu esitys tarvitsee oman nonce-, yleisö- ja uudelleenkäytön estävän protokollan.

## 8. Taaksepäinyhteensopivuus ja käyttöönotto

- Kerätään todelliset käytössä olevat legacy-muodot ja testiaineistot ennen muutoksia. README:n vanha kolmen tiedoston malli ja työpuun ZIP v2 käsitellään erikseen.
- Vanhat Arweave-tietueet ja allekirjoitetut tavut säilyvät muuttumattomina. Lukija valitsee nimenomaisen version ja tyypin; tuntemattomia versioita ei arvata.
- Vanhan todistuksen mahdollinen VC-kääre on uusi, nykyhetkellä annettu lausuma vanhan todisteen tarkistuksesta. Se ei muuta vanhaa julkaisuhetkeä VC:n myöntämishetkeksi eikä täytä puuttuvia tarkistuksia jälkikäteen.
- Käyttöönotto etenee lukijat ensin, rinnakkainen VC-vienti toisena, VC oletuksena viimeisenä. Vanhoille API-kuluttajille säilytetään sovittu versioitu rajapinta siirtymäajan.
- TREADin skeema- ja lukijamuutokset otetaan käyttöön ennen uuden muodon kirjoittamista. Julkaisu kulkee projektin staging/deploy-menettelyn kautta, ilman SHA-ketjun rikkovaa rebasea.
- Palautus poistaa uuden myöntämisen käytöstä ominaisuuslipulla. Jo myönnettyjen VC:iden tarkistin, julkiset avaimet ja statuspalvelu jäävät toimintaan.

## 9. Toteutusrakenne

Ehdotetut uudet moduulit; tarkat nimet päätetään toteutuksen alussa:

- `credentials/models.py`, `schemas/credentials/`, `contexts/`: yhteinen malli, tyyppiprofiilit ja muuttumattomat sanastot.
- `credentials/issuer.py`, `credentials/keys.py`: myöntäminen, allekirjoitukset ja luotetut avaimet.
- `credentials/verifier.py`: sama tarkistusydin palvelimelle ja itsenäiselle CLI:lle; ei riippuvuutta `main.py`:n istunnoista.
- `credentials/status.py`, `credentials/anchor.py`: elinkaari, ankkurointi ja julkaisun pysyvä tila.
- `credentials/adapters/`: nykyisten analyysi-, sähköposti-, capture-, meeting-, code-review- ja TREAD-tulosten muunnos tyyppikohtaisiksi väitteiksi.
- Uusi VC-tarkistuskomento; nykyisen `verify.py`:n TREAD-tehtävää ei korvata huomaamatta yleisellä tarkistimella.

Nykyisten endpointien vastauksiin lisätään VC-tuki versionoidusti. Käyttöliittymä ja API käyttävät samaa myöntämispolkua. Androidin nykyinen ECDSA DER -allekirjoitusformaatti ei ole suoraan JOSE ES256:n allekirjoitustavumuoto; muunnos ja testivektorit tarvitaan vain jos laitteelle myöhemmin tuodaan oma VC-myöntäminen.

## 10. TODO ja vaiheiden hyväksymiskriteerit

### P0 — Kartoitus ja protokollapäätös

- [ ] Varmista julkaistut versiot, kaikki tuottajat/kuluttajat, workflowt ja julkiset rajapinnat; tallenna anonymisoidut legacy-fixturet.
- [ ] Lukitse Leima VC v1 -profiili: tyypit, kontekstit, skeemat, tavutiivisteet, aikojen merkitys ja julkaisumoodit.
- [ ] Päätä issuer-URI, avainten jakelu ja säilytys, ES256-kirjasto, statuspolitiikka sekä yksityisen ja julkisen viennin rajat.
- [ ] Päätä paketin v3 rakenne sekä legacy/API-tuen siirtymäehdot.

Valmis kun jokaiselle taulukon polulle on täsmällinen väite, evidenssivaatimus, julkisten kenttien lista ja hyväksymissääntö. Avoimia avain- tai yksityisyyspäätöksiä ei siirretä tuotantopilotin jälkeiseen aikaan.

### P1 — Yhteinen ydin ja riippumaton tarkistus

- [ ] Toteuta myöntäminen, allekirjoitus, skeemat ja tarkistin sekä avainten kierto ja status.
- [ ] Tee julkiset testiavaimet ja positiiviset/negatiiviset testivektorit; ei tuotantoaineistoja.
- [ ] Varmenna valittu standardiprofiili riippumattomalla toteutuksella, ja dokumentoi mitä se tarkistaa Leiman omista kentistä.

Valmis kun toinen toteutus tarkistaa allekirjoituksen ja VC-rakenteen ja Leiman tarkistin todentaa tyyppikohtaiset väitteet. Statuskatkos ja tuntematon myöntäjä eivät muutu onnistumiseksi.

### P2 — Analyysileiman pilotti ja toimitus

- [ ] Liitä `/ask` ja `/api/stamp` samaan VC-adapteriin; kata kaikki lähdetyypit ja vientimuodot.
- [ ] Toteuta paketti v3, Arweave-ankkuri, pysyvä julkaisutila ja idempotentit uudelleenyritykset.
- [ ] Päivitä `/validate`, lataukset, PDF:n viitteet sekä vastaavuustarkistus ja jatkoanalyysin syötteet.
- [ ] Aja rajattu rinnakkaisvienti ja kokeile palautus vanhaan myöntämiseen.

Valmis kun lähde → analyysi → allekirjoitus → julkaisu → lataus → riippumaton tarkistus toimii, ja vanhat fixturet läpäisevät oman formaattinsa tarkistukset.

### P3 — Sähköposti ja henkilösidonnaiset käyttötapaukset

- [ ] Siirrä sähköpostianalyysi ja `notary.py` yhteiseen malliin, myös toimitettavat liitteet.
- [ ] Päivitä [historiallisen sähköpostin suunnitelma](HISTORICAL_EMAIL_PROOF_PLAN.md) käyttämään tätä VC-profiilia sen oman JWS-hyötykuorman sijaan.
- [ ] Säilytä sen DKIM-, sidonta-, salaisuus-, vastaanottajavahvistus- ja palautusvaatimukset; toteuta erillinen vastaanottajademo.

Valmis kun sähköpostitodistusten väitteet pysyvät erillisinä eikä julkinen vienti tai lokitus paljasta yksityistä viestiä tai sidonnan salaisuutta.

### P4 — Mobiili, tapaamiset ja todistajat

- [ ] Lisää capture-adapteri ja sen palvelinkuitti/VC-erottelu sekä Android-vienti ja tarkistustyökalun tuki.
- [ ] Liitä tapaamisadapteri vasta kun tapaamispakettien ja paritodisteen palvelintarkistus on valmis; keskeneräistä ominaisuutta ei oleteta valmiiksi.
- [ ] Sido kaikki tarvittavat laitepaketit ja osapuolten allekirjoitukset; erottele laitteiden väitteet Leiman tarkistuksesta.

Valmis kun puuttuva tai muutettu osallistujapaketti ei kelpaa ehjäksi tapaamistodisteeksi ja capture/meeting-legacy säilyy luettavana.

### P5 — Koodikatselmointi ja TREAD

- [ ] Yhtenäistä selaimen ja API:n koodikatselmointitodistukset; sido sääntöjen sisältö, ei vain muuttuvaa URL:ia.
- [ ] Versionoi TREAD-todistus ja päivitä riippumattomat tarkistajat, selainmonitorit, auditoinnit ja automaation kuluttajat.
- [ ] Erota palvelun ja riippumattoman monitorin avaimet ja roolit; määrittele havaintojen tuoreus.
- [ ] Harjoittele rinnakkaisajo ja palautus stagingissa projektin julkaisuohjeiden mukaan.

Valmis kun uusi julkaisu ja sen tarkistusketju voidaan todentaa päästä päähän ilman, että sovelluksen oma VC yksin riittää osoittamaan sen turvallisuuden.

### P6 — Oletusmuoto, dokumentaatio ja ylläpito

- [ ] Siirrä kaikki käytössä olevat myöntämispolut VC-oletukseen hyväksyttyjen pilottien jälkeen.
- [ ] Päivitä README, API-ohje, SECURITY_MODEL, TREAD, mobiili- ja tapaamisohjeet sekä esimerkkipaketit.
- [ ] Julkaise integraatio-ohje: luottamusasetukset, statuskatkokset, offline-rajat ja legacy-tuki.
- [ ] Lisää sisältöä tallentamaton seuranta: myöntämisvirheet, ankkurointiviive, tuntemattomat profiilit ja statuspalvelun saatavuus.
- [ ] Nimeä protokollan, backendin, Androidin, TREADin ja avainhallinnan vastuuhenkilöt ennen toteutustöiden jakoa.

Valmis kun jokainen käytössä oleva todistuspolku on katettu, ylläpito pystyy kiertämään avaimen ja peruuttamaan virheellisen todistuksen, eikä legacy-tarkistus ole rikkoutunut. Vaiheet P3–P5 voivat edetä erillisinä kokonaisuuksina P1–P2:n jälkeen; koko siirtymä ei ole valmis pelkällä analyysipilotilla.

## 11. Yhteiset julkaisun estävät testit

- Muutettu VC, evidenssi, manifesti, ankkuriviite tai tiedoston rooli; tuntematon skeema; päällekkäiset JSON-avaimet; ZIP-polkuhyökkäykset ja purkukokorajat.
- Väärä myöntäjä tai avain, algoritmin vaihto, `none`, väärä `typ`, avaimen kierto ja kompromissi; tokenin käyttö väärän todistustyypin tarkoitukseen.
- Vanhentunut tai tulevaisuuteen ajoitettu todistus, peruutus, vanha statuslista, katkos ja offline-tarkistus.
- Gatewayn väärä sisältö, keskeneräinen julkaisu, aikakatkaisu allekirjoituksen/julkaisun jälkeen, prosessin uudelleenkäynnistys ja rinnakkaiset saman pyynnön yritykset.
- Julkisen datan ja lokien yksityisyys, sähköpostisidonnan väärä osoite/salaisuus sekä kielletyt verkkohakukohteet.
- Legacy-fixturet, selaimen ja API:n sama lopputulos, Android/Python-testivektorit ja riippumaton VC-tarkistus.

Testit lisätään nykyisten eheys-, selain-, TREAD- ja Android-testien rinnalle. Tämä suunnitelmamuutos ei muuta suoritettavaa koodia.
