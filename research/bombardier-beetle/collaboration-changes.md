# Agenttiyhteistyön muutokset — 5.12.2026

Tämä on todellinen paikallinen kolmen agenttiroolin kierros samassa Codex-ympäristössä.
Eri kielimalleja ei tässä kierroksessa verrattu. Alkuperäiset lokit säilyvät
Codex-keskustelussa; paketti sisältää agenttien kirjoittamat raportit.

## Lähtöversio 0.1.0

Kokoaja jäsensi aiemman suunnitelman tutkimuspaketiksi. Lähtötiedosto on
`research-v0.1.0.json`. Aiemmat tutkimusmuistiot ovat päivältä 5.10.2026.
Niitä ei esitetä tämän päivän uusina lähdetarkastuksina.

## Todelliset agenttitehtävät

- `beetle_model_review`: luki mallin ja toisti laskennan. Erillinen tarkastusskripti
  ja koneellinen tulos ovat paketissa. Laskennan onnistuminen ei validoi biologisia oletuksia.
- `beetle_reasoning_review`: luki suunnitelman, muistiot ja jäädytetyn tutkimuspaketin.
  Palautti BR1–BR3-huomautukset; lähdeartikkeleita ei tarkastettu uudelleen.
- Kokoaja integroi palautteen K1–K3-kritiikeiksi ja teki alla olevat muutokset.

## Toimituksellinen ratkaisu 0.2.0

1. **BR1 / K1:** C1:n sanamuoto rajattiin oletettuun itsevauriokustannukseen.
   Epävarmuus erottaa kudosvaurion I ja lisääntymistappion damage.
2. **BR2 / K2:** menetelmäkuvaukseen lisättiin homogeenisten kohtaamisten oletus.
   Uhkan vakavuudesta riippuva laukaisu jää mallintamatta.
3. **BR3 / K3:** C3 pysyi avoimena historiallisena hypoteesina. Epävarmuuteen
   lisättiin, ettei mahdollisuustulos erottele historiallisia vaihtoehtoja.

Ratkaisut ovat kokoaja-agentin toimituksellisia ratkaisuja, eivät ihmisen hyväksymiä
tutkimustuloksia. Arvioija ei hyväksynyt omaa kritiikkiään.
Kritiikkien tiivisteet sidottiin alkuperäiseen v0.1.0-kohteeseen. Kohteiden muututtua
ne näkyvät nykyisessä näkymässä `needs_reassessment`-tilassa. Tämä on tarkoituksellinen
merkki uudelleenarvioinnin tarpeesta; tiivisteitä ei vaihdettu vastaamaan korjattua tekstiä.

## Seuraava tutkimuskierros

- Tarkastetaan olennaisten lähteiden tarkat kohdat uudelleen ja tallennetaan
  lähdekohtainen tarkastus sekä aineiston käyttöoikeudet.
- Selvitetään, mitä malliparametreja julkaistu aineisto todella rajoittaa.
- Uusi arvioija tarkastaa korjaukset ennen tutkimuksellista hyväksyntää.
- GitHub-issue- ja PR-kierros voidaan tehdä paikallisen demon jälkeen.
  Tässä työvaiheessa ei tehty pushia, PR:ää, julkaisua tai ulkoista leimausta.

## Demon rakentaminen

Projektin juuresta:

```powershell
.venv\Scripts\python.exe research/bombardier-beetle/model_review_check.py
.venv\Scripts\python.exe -m research.bombardier-beetle.build_demo
```

Jälkimmäisen vaihtoehtoinen käynnistystapa on Pythonin `runpy.run_path`, jos
käyttöympäristö ei tue yhdysmerkkiä moduulipolussa. Valmis aloitussivu on
`outputs/bombardier-beetle/demo.html`. Se toimii ilman palvelinta.
`demo-manifest.json` sisältää mukana toimitettujen tiedostojen SHA-256-tiivisteet;
se ei ole ulkoisesti varmennettu aikaleima.
