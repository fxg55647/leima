# Leima-viitteet

Lataa tämä kansio Chromen tai Edgen laajennussivulla valinnalla **Lataa pakkaamaton laajennus** kehittäjätilassa. Päivitä sen jälkeen kokeiltava HTTP- tai HTTPS-sivu. Vie hiiri viitteen päälle tai siirry linkkiin sarkaimella.

## Viitteen upottaminen

Lisää viitteen elementtiin `data-leima-ref`, jonka arvo on samalla sivulla olevan JSON-elementin tunniste. JSON-elementin sisällöksi käy sellaisenaan Leiman `stamp_citation`-työkalun palauttama `LeimaCitationVerdict`. Alla näkyvät tarkistuksen tarvitsemat kentät. Korvaa paikkamerkit saman leimauksen arvoilla. Kun tuotat upotuksen ohjelmallisesti, korvaa sarjallistetun JSONin pienempi kuin -merkit JSON-paolla `\u003c`.

```html
<a href="#lahde-1" data-leima-ref="leima-1">[1]</a>
<script type="application/json" id="leima-1">
{
  "type": "LeimaCitationVerdict",
  "schema_version": "0.1",
  "evidence": {
    "nature": "hash_commitment",
    "arweave_tx": "<tapahtumatunnus>",
    "input_hash": "<lähteen SHA-256>",
    "verdict_hash": "<arvio-PDF:n SHA-256>"
  }
}
</script>
```

## Merkin merkitys

Lisäosa hakee tapahtumatunnuksella julkisen v2-manifestin osoitteesta `https://gateway.irys.xyz/`. Vihreä merkki näkyy, kun viitteen lähdetiiviste ja arvio-PDF:n tiiviste vastaavat manifestin arvoja. Myös väitteen kiistävä arvio saa saman merkin. Puutteellinen viite, poikkeavat tiivisteet ja yhteysvirhe tuottavat harmaan ilmoituksen.

Tarkistuksen luottamusrajana on yhdyskäytävän palauttama tietue. Julkaisijan henkilöllisyys, sivulla näkyvän väitteen tai linkin vastaavuus, lähdetiedoston tavut ja tapahtuman lohkovahvistukset jäävät tämän tarkistuksen ulkopuolelle. Lisäosa lähettää yhdyskäytävälle vain tapahtumatunnuksen ja käyttää tuotantoverkkoa.

Upotuksen lukeminen on erillään tarkistuksesta. Myöhemmin samaan tarkistukseen voi kytkeä esimerkiksi sivukohtaisen JSON-viiteluettelon tai ulkoisen viitetiedoston.
