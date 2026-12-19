# Leima Research — yksi tutkimus, monta esitystä

Ensimmäinen paikallinen prototyyppi. Tutkimuksen ensisijainen muoto on `research.json`,
ei generoitu artikkeli. Pysyvät lähde- ja väitetunnisteet yhdistävät esitykset.

**Trustless Science** explores how a source check in one study could inform
later studies and when researchers would need to repeat it.

- **English** · [HTML](https://leima.io/docs/trustless-science) · [GitHub](https://github.com/fxg55647/leima/blob/staging/research/SCIENCE_INFRASTRUCTURE.md)
- **Finnish** · [HTML](https://leima.io/docs/trustless-science-fi) · [GitHub](https://github.com/fxg55647/leima/blob/staging/research/SCIENCE_INFRASTRUCTURE.fi.md)

**Uusi osallistuja:** [aloita tästä](START_HERE.md).

**Lähdekartta ja tutkijahakemisto:** [käyttö- ja päivitysohje](../docs/RESEARCH_SOURCE_MAP.md).
`python -m research.source_map` rakentaa tutkimuksesta ja lähdekatalogista
haettavan paikallisen kartan. Viittaukset, saatavuus, lukutila ja tekijät
säilyvät erillisinä tietueina. Tutkijakortit perustuvat kirjattuun tekijyyteen.

**Yksityinen aineistovarasto:** [käyttöohje](../docs/RESEARCH_EVIDENCE_STORE.md).
`python -m research.evidence_store` tallentaa hankitun lähdetiedoston erilliseen
yksityiseen Git-klooniin, tarkistaa tiivisteet, noutaa aineiston tarkastettavaksi
ja vie rajatun julkisen viitetietueen. Julkaisu yksityisen repon staging-haaraan
on erillinen komento. Viitetietueiden renderöinti ja agentti-/PR-automaatio eivät
vielä kuulu tutkimusrakentajaan.

Valinnainen `reviews`-lista tallentaa myös arviot, joissa ei löydy huomautuksia.
Yksi arvio koskee yhtä kohdetta ja sisältää tekijän, päivän, tarkastetun version,
täyden commit-SHA:n, kohteen tiivisteen, tarkastuksen syvyyden ja rajat sekä
tuloksen (`no_findings`, `findings`, `inconclusive`). `criticisms` linkittää
huomautukset; niiden puuttuminen ei ole hyväksyntä tai osoitus väitteen totuudesta.
Muuttunut kohteen perusta merkitsee arvion `needs_reassessment`-tilaan.
Arviot näkyvät kaikissa tekstiesityksissä, HTML:ssä ja RO-Cratessa.

**Arviointi agenteilla:** [kritiikki-PR:n työohje ja kopioitava arviointitehtävä](REVIEWING.md).
Ihmiset ja agentit voivat ehdottaa huomautuksia samalla versionoidulla menettelyllä.
Rajatut tehtävät voi avata [tutkimustehtävän issue-pohjalla](../.github/ISSUE_TEMPLATE/research_task.md).
Kritiikin valinnainen `verification` kirjaa toteutuneen tarkastustason
(`report`, `source_check`, `rerun`), laajuuden ja rajat. Puuttuva tieto näytetään
kirjaamattomana; taso ei ole väitteen totuusarvio.

## Käyttö

```powershell
.venv\Scripts\python.exe -m research.build research/japan-americas/research.json --out outputs/japan-americas
.venv\Scripts\python.exe -m research.build research/example/research.json --out outputs/research-demo
```

Tulokset: `article.md`, `audit.md`, `index.html`, `research.json`,
`ro-crate-metadata.json` (RO-Crate 1.3) ja `release-manifest.json`.
Verkkonäkymä toimii paikallisena tiedostona ilman ulkoisia skriptejä tai palvelinta.
Esimerkin pelattavat valinnat visualisoivat tulkintaa; ne eivät ole historiallinen simulaatio.
Japanin tutkimuspaketti on avoin suunnitelma, ei valmis tutkimus.

## Tietomalli 0.1

- `sources`: lähde, osoite, täsmällinen kohta, lainaus, lähdekritiikki ja mahdollinen capture-tiiviste.
- `claims`: väite, tila, epävarmuus, riippuvuudet ja perustellut FOR/AGAINST/CONTEXT-suhteet.
- `stamps`: alkuperäinen leimattu väite ja lähde, AI-arvio, verkko ja vahvistustila.
  Leimaa ei siirretä automaattisesti muutetulle väitteelle.
- `work_log`: toteutuneet työtapahtumat. Tyhjä loki ei merkitse nollaa työtä tai kustannusta.
- `game`: kohtaukset ja valinnat, jotka viittaavat väitteisiin ja ilmoittavat lisäoletuksensa.

Tämä on Leiman oma versionoitu malli. RO-Crate kuvaa tiedostot ja viittaa väitteisiin;
tarkat evidenssisuhteet säilyvät JSON-tiedostossa. Täysi RDF-ontologia ja ulkoinen
RO-Crate-vaatimustenmukaisuusvalidointi ovat jatkotyötä. Paikallinen validointi tarkistaa
ID:t, linkit, riippuvuussyklit, tuetut tilat ja keskeiset vientirajat.

## GitHub-työnkulku

### Kritiikki ja vastaukset

Valinnainen `criticisms`-lista sisältää pysyvän ID:n, kohteen (`claim`, `source`
tai `method`), tyypin, prioriteetin (1 tärkein), huomautuksen ja perustelun,
tekijän/mallin, lähdetunnisteet, vastauksen sekä ratkaisun perusteluineen ja vaikutuksineen.
Tilat ovat `open`, `accepted`, `partly_accepted` ja `rejected`.
Suljettu ratkaisu vaatii vastauksen ja perustelun. Kritiikki ei ole automaattisesti vastanäyttöä.

`reviewed_version` ja `reviewed_target_sha256` sitovat huomautuksen arvioituun versioon
ja sen sisältöön. Väitekohteen tiiviste kattaa myös riippuvuudet, niiden lähteet ja menetelmän.
Jos perusta muuttuu, esityksessä näkyy `needs_reassessment`; kirjattu ratkaisu ja vastaus
säilyvät. Pelkkä muualla tehty muutos ei avaa ratkaisua uudelleen.
Uudelleenarvioinnissa säilytä aiempi huomautus ja ratkaisu Git-historiassa ennen uuden
tiivisteen hyväksymistä. Älä päivitä tiivistettä automaattisesti rakentamisen yhteydessä.

Japanin paketissa K1–K3 ovat avoimia tarkistuskysymyksiä, eivät tehtyjä lähdekatselmointeja.
Kritiikit näkyvät artikkelissa, tarkastusnäkymässä, verkkonäkymässä ja RO-Cratessa.

1. Muuta tutkimuksen JSON-tiedostoa ja kirjaa tulkinnan muutoksen peruste.
2. Säilytä ID, jos sama väite täsmentyy; luo uusi ID, jos väite vaihtuu olennaisesti.
3. Tee PR, joka kertoo muuttuneet väitteet, uudet lähdekohdat ja vaikutukset esityksiin.
4. CI validoi ja renderöi tutkimuspaketit. Tarkastaja arvioi lähdeperustan erikseen.
5. Hyväksytty tutkimusversio voidaan julkaista tagilla ja liittää siihen CI:n paketti.

Tässä repossa noudatetaan olemassa olevaa staging/deploy-menettelyä. Tämä lisäys ei
muuta tuotannon deployta, ei luo tagia eikä julkaise mitään automaattisesti.
CI:n zip on koontiartefakti; GitHub Release ja ulkoinen säilytys ovat erillisiä vaiheita.

## Todiste ja tietosuoja

Release-manifesti sitoo kaikkien julkaisutiedostojen täsmälliset tavut SHA-256:lla,
paitsi oman tiedostonsa. Ulkoinen leimatulos tallennetaan erilliseen kuoreen, jotta
omaa leimaa ei lisätä jo tiivistettyyn tiedostoon. Tiiviste ei todista väitteen totuutta.
Rakentaminen on determinististä: sama syöte tuottaa samat julkaisutiedostot.

Raakalähteitä, cookies-tietoja, yksityisiä captureja tai käyttörajoitettua aineistoa
ei lisätä tähän julkiseen malliin. Renderer hylkää muut kuin public-lähteet; tämä ei
korvaa ihmisen metadatan tietosuojatarkistusta. `access: public` tarkoittaa tässä
metadatan julkaisukelpoisuutta, ei kokotekstin lisenssiä tai vapaata saatavuutta.

## Julkinen tutkimusnäkymä ja hankkeen esittelysivusto

Leima Researchin yhteyteen julkaistaan verkossa kaksi yleisölle tarkoitettua tuotosta.

- **Tutkimuksen julkinen HTML-lukunäkymä.** Tutkimusversiosta generoitu `index.html`
  julkaistaan osoitteessa, jonka voi avata ilman kirjautumista. Lukija voi lukea
  tutkimuksen ja avata väitteisiin liittyvät lähdekohdat, epävarmuudet ja arviot.
- **Leima Researchin julkinen esittelysivusto.** Sivusto kertoo, mitä hankkeessa
  tapahtuu, miten ihmiset ja agentit keräävät ja tarkastavat lähteitä sekä mitä
  väitteiden versiointi, arviot ja Leima-leimat merkitsevät lukijalle. Sivustolta
  pääsee lukemaan julkaistua tutkimusta.

### Ehdotus lähdeviitteiden ja arvioiden esitystavaksi

- Artikkelissa arvioitavan väitteen vieressä näkyy klikattava lähdeviite, kuten
  `[1]`. Se avaa lähteen nimen, tarkan kohdan (esimerkiksi sivun, taulukon tai
  aikakoodin), linkin alkuperäiseen lähteeseen ja mahdollisen julkaisukelpoisen
  katkelman. Pysyvä osoite yksilöi väitteen, lähdekohdan ja arvioidun version.
- Jokaisessa uudessa lähdearviossa (`verdict`) näytetään **sanallinen arvioluokka**
  (esimerkiksi *Tukee täysin*, *Tukee osittain* tai *Ei riitä arviointiin*),
  **yhden virkkeen perustelu** ja avattava **koko arvio**. Virke kertoo, mitä
  lähde osoittaa ja mikä olennainen rajaus jää voimaan. Se tallennetaan osaksi
  samaa arvioitua versiota. Vanha arvio saa näyttää saatavilla olevat tiedot.
- Arvio koskee yhtä väite–lähdekohta-paria. Tutkimuksen väitteen kokonaistila ja
  lähteen lukutila näytetään omina tietoinaan. Jos samasta väitteestä on useita
  lähdearvioita, lukija voi avata kunkin erikseen ja nähdä myös eriävät arviot.

#### Vertailtavat avaustavat

Viitenumeron vieressä voi olla arvioluokkaa kuvaava väripiste. Sanallinen luokka
ja yhden virkkeen perustelu näkyvät esikatselussa, kun lukija vie osoittimen
viitteelle tai kohdistaa sen näppäimistöllä. Esikatselu kertoo, että viitteestä
voi avata koko arvion. Kosketusnäytöllä napautus avaa arvion suoraan.

- **Modaali** antaa pitkälle arviolle tilaa artikkelin päällä ja palauttaa
  kohdistuksen suljettaessa samaan viitteeseen.
- **Tekstin alle avautuva arvio** pitää väitteen ja arvion samassa lukujärjestyksessä.
  Pitkä arvio siirtää jäljempänä olevaa tekstiä.
- **Sivupaneeli** näyttää väitteen ja arvion rinnakkain leveällä näytöllä.
  Kapealla näytöllä sama sisältö voi avautua tekstin alle.

## Seuraavat kokonaisuudet

- Valinnainen nanopublication-vienti yksittäisille, erikseen valituille väitteille:
  väite, lähdeperusta/alkuperätiedot ja julkaisutiedot RDF-muodossa sekä muodon
  validointi. Nykyinen tutkimuspaketti säilyy ensisijaisena; verkkoon julkaiseminen
  on erillinen toiminto. Kokeile ensin Finlex-esimerkillä. Hypoteesin tila säilyy
  viennissä eikä vienti merkitse väitteen vahvistamista.
- Valinnaiset tarkemmat viittaukset ja esitystilat: tavallinen teksti,
  klikattavat pysyvät väitetunnisteet sekä tarkastusnäkymä, jossa näkyvät tarkat
  lähdekohdat, epävarmuudet ja arvioinnit. Viittaus erottaa tutkimuksen, väitteen
  ja arvioidun version; tunnisteet eivät vaihdu tekstin järjestyksen mukana.
  Beetle-tutkimus voi alkaa tavallisena tekstinä ja saada rakenteiset viitteet
  vähitellen. Näiden käyttöä ei edellytetä kaikilta tutkimuksilta.
- Kirjallisuuskatsaus, lähdepaketit ja tarkat kohtaviitteet Japanin tutkimukseen.
- [Rekursiivinen viitehaku ja samalla päivittyvä tutkimuskentän kartta](../docs/RESEARCH_SOURCE_MAP.md#suunnitelma-rekursiivinen-viitehaku-ja-päivittyvä-tutkimuskentän-kartta).
- Työ- ja kustannuslokin formaatti sekä yhteenvedot (puuttuva tieto erikseen).
- [HTML-versionäkymä, versionumerointi ja Arweave-julkaisu](../docs/RESEARCH_RELEASE_PLAN.md).
  Suunnitelma kattaa myös yksittäisten lähdeviitteiden tallennuksen ja agenttien haun.
- [Päivittäinen julkaiseminen julkisessa tutkimuspäiväkirjassa](../docs/RESEARCH_RELEASE_PLAN.md#päivittäinen-julkaiseminen).
- RO-Crate-profiili ja riippumaton validointi.
- Lähteistetty simulaatio/peli, jonka oletukset ovat erillisiä tutkimustuloksista.
- Leima-integraatio release-manifestille; rakentaja ei kutsu leimauspalvelua.

## Työvaiheet ja ihmisen päätökset

Valinnaiset `actors` ja `activities` täydentävät mallia taaksepäin yhteensopivasti.
Tekijällä on `id`, `kind` (`human`/`agent`), `name` sekä valinnaiset `model` ja
`version` (null tarkoittaa kirjaamatonta). Tapahtumalla on `id`, `kind`
(`research`/`human_decision`), `date` (ISO-päivä), `actor`, `description`,
`rationale`, `inputs`, `outputs` sekä valinnainen `tool` (`name`, `version`).
Syötteet ja tulokset viittaavat lähteiden, väitteiden, leimojen tai kritiikkien
ID:ihin tai tiedostoon `research.json`. Ihmisen päätös vaatii ihmistekijän.
Työkalutunnisteiden `tool-`-alku on varattu rakentajalle.

Työvaiheet näkyvät audit.md:ssä ja HTML-näkymässä. RO-Crate kuvaa tekijät
Person/SoftwareApplication-olioina ja työvaiheet CreateAction/ChooseAction-olioina,
joiden agent, object, result ja instrument linkittävät tekijän, syötteet,
tulokset ja mahdollisen työkalun. Tämä ei vielä ole Workflow Run -profiili.
Kirjaukset ovat tekijöiden ilmoittamia; rakentaja ei kerää MCP-kutsuja eikä
varmenna tapahtuma-aikoja. Kirjaa jälkikäteen lisätyn tapahtuman ajoituksen
rajoitus perusteluun. Työmäärä- ja kustannusmittaukset pysyvät erillisessä work_logissa.
