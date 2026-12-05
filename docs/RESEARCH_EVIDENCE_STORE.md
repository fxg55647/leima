# Yksityinen tutkimusaineiston varasto

Ensimmäinen toteutus: `research/evidence_store.py`, Pythonin vakiokirjasto,
Git ja kirjautunut GitHub CLI (`gh`). Oletusrepo on yksityinen
`fxg55647/leima-research-evidence`; paikallinen klooni on `evidence/research-repository`.
Julkisen projektin `.gitignore` sulkee koko `evidence/`-kansion pois.

## Tallennus ja nouto

Aja projektin juuresta:

```powershell
.venv\Scripts\python.exe -m research.evidence_store clone
.venv\Scripts\python.exe -m research.evidence_store add evidence/source.pdf --metadata evidence/intake.json
```

`clone` tarkastaa GitHubista, että kohde on yksityinen, ja ottaa käyttöön
`staging`-haaran. Kloonaus tehdään vain kerran. Tallennus ei tee verkkohakua,
committia, pushia tai AI-arviota. Se vastaanottaa jo hankitun tiedoston.
Säilytä myös vastaanoton JSON paikallisen `evidence/`-kansion alla:

```json
{
  "id": "E-beetle-S10-v1",
  "research_id": "bombardier-beetle",
  "source_id": "S10",
  "title": "Lähteen otsikko",
  "url": "https://doi.org/10.3389/fmicb.2018.02361",
  "retrieved_at": null,
  "retrieval_note": "Vanhan lähdemuistion mukaan ladattu 7.10.2026; tarkka aika ei ole tiedossa.",
  "collected_by": "Aineiston kerääjä tai eksplisiittisesti tuntematon",
  "access": "public",
  "access_note": "Kuvaa saatavuus ja tallennettavan aineiston luonne."
}
```

Uudessa haussa `retrieved_at` on todellinen aikavyöhykkeellinen hakuaika,
esimerkiksi ISO 8601 -muodossa. Tuntematonta aikaa ei korvata arkistointiajalla.
`recorded_at` syntyy vastaanotossa erikseen. `access` kuvaa alkuperäislähteen
saatavuutta, ei arkiston näkyvyyttä. Työkalu ei ratkaise aineiston käyttöoikeuksia.

Tallennus palauttaa tietueen ID:n ja tiedoston SHA-256:n. Tiedosto säilytetään
sellaisenaan `objects/<sha256>`-polussa, lähdetiedot `records/<id>.json`-tiedostossa.
Enimmäiskoko on 40 MiB/tiedosto. ZIP:iä ei pureta tai sen sisältöä ajeta.
Sama sisältö tallennetaan kerran; samaa tietue-ID:tä ei ylikirjoiteta.
Muuttunut lähde saa uuden ID:n. Kokoelman kasvaessa binäärivarasto tai LFS
voidaan liittää myöhemmin.

```powershell
.venv\Scripts\python.exe -m research.evidence_store verify E-beetle-S10-v1 --sha256 TARKKA_SHA256
.venv\Scripts\python.exe -m research.evidence_store get E-beetle-S10-v1 --sha256 TARKKA_SHA256 --out evidence/reviewer-copy.zip
.venv\Scripts\python.exe -m research.evidence_store export-reference E-beetle-S10-v1 --sha256 TARKKA_SHA256 --out evidence/reference.json
```

Noutava agentti saa odotetun tiivisteen tutkimuksen viitetietueesta. Työkalu
vertailuttaa myös tietueen, tallennetun tiedoston ja noudetun kopion. Olemassa
olevaa kohdetiedostoa ei korvata. Noutokopio pidetään `evidence/`-kansiossa.

Julkinen vienti sisältää vain ID:n, tutkimus- ja lähdetunnisteet, SHA-256:n,
tavumäärän, toimitustavan `on_request` sekä tarkastuksen rajat. Se ei sisällä
yksityistä otsikkoa, URL:ää, muistiinpanoja, tekijää, polkua tai repon nimeä.
Viitteen voi tarkastamisen jälkeen lisätä julkiseen tutkimuskansioon erillisenä
`evidence-references/`-tietueena. Nykyinen tutkimusrakentaja ei vielä renderöi
näitä tietueita. Tämä vienti ei ole Leima-arvion sisältävän todistepaketin
ehdotustietue; kyse on lähdeaineiston viitteestä.

## Julkaisu yksityiseen repoon

```powershell
.venv\Scripts\python.exe -m research.evidence_store publish
```

Komento tarkistaa repon yksityisyyden GitHubista uudelleen. Se tarkistaa kaikkien
tietueiden sisältötiivisteet, lisää vain niiden tiedostot sekä käytetyt objektit,
committaa ja pushaa `staging`-haaraan. Muut valmiiksi stagella olevat muutokset
estävät ajon. Virhettä ei ohiteta eikä force-pushia käytetä. Konfliktit ja
etärepon uudet commitit ratkaistaan normaalisti Gitillä. Yksityisen aineistorepon
push ei deployaa julkista Leima-sovellusta.

## Agentin tarkastus

Tiedoston tiivistetarkastus ei ole ZIP:n sisäisen manifestin tarkastus, lähteen
aitouden vahvistus tai tutkimusväitteen arviointi. Näiden tilaksi jää
`not_checked`. Tarkastaja lukee noudetun aineiston ja palauttaa rajatun raportin:
tekijä/malli, päivä, aineiston ID ja SHA-256, todella tarkastetut kohdat,
havainnot sekä rajoitukset. Julkaisukelpoinen arvio viedään erikseen nykyisen
tutkimusmallin arviointi- tai kritiikkitietueeksi. Raakalähdettä tai yksityisiä
muistiinpanoja ei kopioida siihen.

Ensimmäinen toteutus ei automatisoi verkkolatauksia, pääsyn myöntämistä,
agenttien käynnistystä, sisäisten todistepakettien validointia tai PR-arviointia.
Repoon pääsy annetaan tarkastajalle erikseen; tunnuksia ei tallenneta aineistoon.

Testit: `python -m pytest tests/test_research_evidence_store.py -q`.
