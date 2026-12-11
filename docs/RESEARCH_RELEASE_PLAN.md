# Tutkimuksen versiot, Arweave-julkaisu ja haku

Toteutussuunnitelma Leima Researchin julkisille tutkimusversioille.

## Versionumerointi

Tutkimuksella on pysyvä `research_id` ja jokaisella julkaistulla versiolla oma
`MAJOR.MINOR.PATCH`-numero. Esimerkiksi `leima-research-demo@0.1.0` yksilöi julkaisun.
Julkaisutiedoston skeemaversio ja Git-commit kirjataan erikseen.

| Muutos | Esimerkki | Milloin |
| --- | --- | --- |
| `PATCH` | `0.2.0` → `0.2.1` | Typografia, ulkoasu tai metadatan korjaus, jolla ei ole vaikutusta väitteen merkitykseen tai näyttöön. |
| `MINOR` | `0.2.0` → `0.3.0` | Muutos väitteeseen, lähdekohtaan, arvioon, menetelmään tai näyttösuhteeseen, kun tutkimuskysymys säilyy. |
| `MAJOR` | `1.3.0` → `2.0.0` | Tutkimuskysymys tai rajaus muuttuu niin paljon, että tuloksia täytyy tulkita uuden lähtökohdan kautta. |

`0.x` on avoin tutkimusluonnos. `1.0.0` on ensimmäinen tutkimuksena hyväksytty
julkaisu. Taulukon PATCH- ja MINOR-säännöt pätevät myös ennen versiota 1.0.0.
Jo julkaistua numeroa ei käytetä uudelleen eri sisällölle. Saman väitteen ID
säilyy tarkennuksessa, ja merkitykseltään uusi väite saa uuden ID:n. Aiempi
arvio säilyy sidottuna arvioituun versioon ja kohteen tiivisteeseen. Jos arvioinnin
perusta muuttuu, nykyinen näkymä osoittaa uudelleenarvioinnin tarpeen.

## Versionäkymä julkisessa HTML:ssä

Tutkimuksen `index.html` linkittää **Versiot**-näkymään. Näkymä näyttää
versionumeron, päivän, edeltävän version, muutosten yhteenvedon ja linkit
versiokohtaisiin lukunäkymiin. Kahden version vertailu näyttää, mitä väitteitä,
lähdekohtia ja arvioita lisättiin, muutettiin tai poistettiin, miksi muutos tehtiin
ja mitkä arviot kaipaavat uusintaa. Käytä samoja tunnisteita artikkelissa ja
vertailussa. Viittaukset tiettyyn julkaisuun säilyvät, vaikka esittelysivuston
linkki uusimpaan vaihtuu.

Rakenna versiolista ja vertailu julkaistujen tutkimustietueiden ja manifestien
pohjalta. Lukeminen ja vertailu toimivat julkisessa HTML:ssä ilman GitHub-tiliä.
Ensimmäinen vertailu voidaan toteuttaa olemassa olevilla kuoriaisdemon versioilla.

## Päivittäinen julkaiseminen

Tutkimuksen julkisessa HTML-näkymässä on päivämäärän mukaan järjestetty
**Tutkimuspäiväkirja**. Tutkija voi julkaista lyhyen päivityksen aina, kun työssä
syntyy jaettavaa. Päivitys kertoo, mitä löydettiin tai tarkastettiin, mikä
tulkinta mahdollisesti muuttui ja mikä jäi auki. Jokaisella merkinnällä on oma
jaettava osoite, päiväys, tekijä ja linkit asiaan liittyviin lähdekohtiin,
väitteisiin, arvioihin tai karttanäkymään.

Tutkimuspaketin muutoksista voi muodostaa päivitysluonnoksen automaattisesti.
Tutkija tarkistaa sanamuodon ja julkaistavat lähdetiedot ennen julkaisua.
Lukijalle näytetään, onko kyse löydetystä viitteestä, tarkastetusta lähdekohdasta,
alustavasta tulkinnasta vai arvioidusta tuloksesta. Korjaus linkitetään aiempaan
merkintään, jotta muutoksen syy näkyy myös myöhemmin.

Päiväkirjamerkintä voi viitata viimeisimpään tutkimusversioon tai nimettyyn
työversioon. Varsinaiselle tutkimusjulkaisulle annetaan oma versionumero,
muutosyhteenveto ja julkaisutietue. Päiväkirjaa voi päivittää usein, ja pysyvä
Arweave-julkaisu tehdään erikseen valituille versioille tai merkinnöille.

Ensimmäinen kokeilu on yksi kuoriaistutkimuksen lähdekierros. Julkaistaan
merkintä siitä, mitä uutta löytyi, mitkä kohdat tarkastettiin ja mihin seuraava
kierros keskittyy. Merkintä linkittää lähdekarttaan ja tutkimuksen senhetkiseen
versioon.

## Arweaven tuotantolompakko ja julkaisukohteet

Perusta Leima Researchille oma Arweave-tuotantolompakko. Nimeä avaimen haltija
ja ota käyttöön suojattu palautuskopio ennen rahoitusta. Dokumentoi julkinen
osoite ja avaimen vaihtomenettely. Julkaisijan osoite toimii julkaisijan
tunnisteena myös agenttien haussa. Nykyinen Leima-leimaus ja TREAD käyttävät
Irys-integraatiota Ethereum-avaimella. Julkaisutyökalulle testataan erikseen
suora Arweave-lähetys ja mahdollinen Arweaveen tallentava niputuspalvelu.
Valintaan vaikuttavat aineiston luettavuus tunnisteella ja viitteiden löytyminen
GraphQL-haussa. [Arweave JS:n lompakko ja allekirjoitus](https://github.com/ArweaveTeam/arweave-js/blob/master/README.md)

1. Rakenna ja tarkista paikallisesti HTML, Markdown-artikkeli, tarkastusraportti,
   `research.json`, RO-Crate-metadata ja SHA-256-julkaisumanifesti. Tallenna tiedostot
   omilla sisältötyypeillään. ZIP voidaan lisätä valinnaiseksi lataukseksi.
2. Tallenna julkaisussa käytetyt julkiset lähdeviitteet omina JSON-kohteinaan.
   Käytä jo julkaistun, sisällöltään identtisen viitetietueen tunnistetta uudelleen.
3. Rakenna Arweaven polkumanifesti, jonka aloitustiedosto on `index.html`.
   Polkumanifesti liittää selaimen osoitepolut tallennettujen tiedostojen
   tunnisteisiin. Tutkimuksen SHA-256-manifesti säilyttää tiedostojen tiivisteet.
   [Arweave Path Manifests](https://cookbook.ar.io/fundamentals/transactions/manifests.html)
4. Julkaise lopuksi erillinen julkaisutietue, joka yhdistää version, Git-commitin,
   edeltävän julkaisun, manifestien tunnisteet sekä lähdeviitteiden tunnisteet ja
   tiivisteet. Uusi julkaisu tulee versionäkymään vasta, kun tallennuksen vahvistus
   ja tiedostojen nouto tiivisteineen on tarkistettu. Säilytä kesken jääneen ajon
   tallennustunnisteet uusintaa varten. Julkaisutietueen ulkoinen Leima-leima
   voidaan liittää omana tietueenaan.

Julkaisuun käytetään julkaisukelpoista metadataa ja katkelmia. Arweave on pysyvä
arkisto, joten julkaistavat tiedostot ja tagit tarkastetaan ennen lähetystä.
Korjattu tai peruttu julkaisu merkitään uudella, aiempaan viittaavalla tietueella.

## Lähdeviite omana tietueenaan

Yksi tietue yhdistää yhden väitteen ja yhden lähdekohdan. Tietue sisältää
tutkimuksen, väitteen, lähteen ja viitteen pysyvät tunnisteet, arvioidun
version ja kohdetiivisteen, lähteen DOI:n tai URL:n, tarkan kohdan, mahdollisen
julkaisukelpoisen katkelman sekä arvion, jos sellainen on. Arvio sisältää
arvioluokan, yhden virkkeen tiivistelmän, arvioijan ja arviointipäivän sekä
viittauksen koko verdictiin. Erilliset arviot voivat viitata samaan kohteeseen.
Viitteen tai arvioinnin muuttuessa uusi tietue voi viitata edeltäjäänsä.

Julkaisukohtaista näkyvyyttä varten julkaisutietue luettelee juuri kyseiseen
versioon kuuluvat viite- ja arviointitietueet. Näin vanhassa ja uudessa versiossa
käytössä oleva sama tietue löytyy molempien versioiden kautta.

## Haku ulkopuolisille agenteille

- **Täsmähaku Arweavesta.** Sovitaan julkiset, dokumentoidut tagit kuten
  `App-Name=Leima-Research`, `Leima-Type`, `Schema-Version`, `Research-Id`,
  `Research-Version`, `Claim-Id`, `Citation-Id` ja `DOI` soveltuville tietueille.
  Haku rajataan tunnettuun julkaisijan osoitteeseen ja tulokset sivutetaan.
  Agentti hakee JSONin löydetyllä tunnisteella ja tarkistaa kytkennän haluttuun
  julkaisuun sekä sisällön tiivisteen julkaisun manifestista tai viiteluettelosta.
  [Arweave GraphQL -opas](https://cookbook.ar.io/guides/graphql/)
- **Aihe- ja tekstihaku.** Julkaistaan hakemisto tutkimuksen ja version mukaan
  sekä avoin hakurajapinta, joka indeksoi julkiset otsikot, DOI:t, avainsanat ja
  tiivistelmät. Hakutulos palauttaa version, väite- ja lähdetunnisteet, tarkan
  kohdan, pysyvän URL:n ja Arweave-tunnisteen. Sama haku voidaan tarjota MCP:llä.
  Hakemiston voi rakentaa uudelleen Arweaven julkaisutietueista.

## Ensimmäinen päästä päähän -pilotti

Toteuta HTML-vertailu kuoriaisdemon kahdella versiolla. Kokeile julkaisua ensin
Finlex-esimerkin pienellä julkaisukelpoisella paketilla ja yhdellä lähdeviitteellä.
Pilotti onnistuu, kun ulkopuolinen agentti löytää lähdeviitteen pelkän julkisen
hakuohjeen avulla, noutaa sen, tarkistaa sen kuuluvan oikeaan versioon ja avaa
siitä täsmällisen lähdekohdan ja arvion.
