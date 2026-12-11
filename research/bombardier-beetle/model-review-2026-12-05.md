# Laskentamallin riippumaton agenttiarvio

Päivä: 5.12.2026. Tekijä: Codex-alagentti `beetle_model_review`.
Tarkkaa malliversiota ei ole annettu arvioijalle, joten sitä ei kirjata.
Arvio koskee paikallisten tiedostojen lukemista ja laskennan toistoa; uusia
biologisia lähteitä tai alkuperäisaineistoja ei tässä tarkistettu.

## Tarkastettu aineisto

Luin kokonaan `model_sanity_check.py`, `model-sanity-results.json` ja
`research-roadmap-2026-10-05.md`. Tarkastettujen tavujen SHA-256:

| Tiedosto | SHA-256 |
|---|---|
| `model_sanity_check.py` | `ef882e84cf6b6fe4b05ba64cd8df27ab6e4aa591ec080cf11af0201d093d5572` |
| `model-sanity-results.json` | `3e9915aec65336431559819b2861d9faf670d5b58f16c41d6d6513c7980e747a` |
| `research-roadmap-2026-10-05.md` | `3b5b851dc1f388dda56278c4c400a12a9a55d6dfaaa107783a44facc36ab82cd` |

## Toteutunut tarkastus

Ajoin projektin Pythonilla 3.12.13 mallin `check_algebra()`-funktion. Sen 4 632
tarkistusta läpäisivät. Laskin tallennetun JSONin kaikki kuusi skenaariota
uudelleen niiden parametreista: baseline, candidate ja difference vastasivat
tallennettuja liukulukuja täsmälleen.

Lisäksi vertasin toteutusta erikseen kirjoitettuun neljän haaran summaan:

```text
(1-C) * [(1-p)(1-q) + (1-p)q(1-d0)
         + p(1-a)e0 + pa e1(1-d)]
```

Jokainen kahdeksasta parametrista sai arvot 0, 0.5 ja 1. Kaikki 6 561
kombinaatiota vastasivat toteutusta absoluuttisella toleranssilla 1e-12, ja
tulokset pysyivät välillä 0–1. Tarkistin myös vauriokynnyksen neutraaliuden
28 tapauksessa, joissa laskettu kynnys osui sallitulle välille 0–1.

Tarkistus suoritettiin muistissa tuomalla moduuli `importlib`-kirjastolla.
Alkuperäisiä tiedostoja tai tallennettua tulos-JSONia ei muutettu.

Tarkistukselle lisättiin tämän jälkeen pysyvä toistokoodi
`model_review_check.py`, ja se ajettiin 5.12.2026 kello 10.28 UTC.
Koneellinen tulos on `model-review-results-2026-12-05.json`; mukana ovat
suoritushetki, Python-versio ja syötetiedostojen sekä tarkistuskoodin tiivisteet.
Kaikki yllä luetellut tarkistusmäärät toistuivat. Ajo:

```powershell
.venv/Scripts/python.exe research/bombardier-beetle/model_review_check.py --out research/bombardier-beetle/model-review-results-2026-12-05.json
```

Uudella ajolla suoritushetki muuttuu, joten tulostiedoston ei odoteta olevan
tavutasolla sama; laskennan tarkistusmäärien ja syötetiivisteiden tulee vastata
samaa tarkastettua versiota. Tuloksen `relative_tolerance: 0` koskee erillisiä
haarasumma- ja kynnystarkistuksia; alkuperäisen `check_algebra()`-funktion
sisäiset toleranssit määräytyvät sen omasta koodista.

## Havainnot ja johtopäätös

**Laskennan toistossa ei löytynyt ristiriitaa tarkastetun haaramallin,
kaavojen ja tallennettujen esimerkkitulosten välillä.** Malli osoittaa
loogisen mahdollisuuden: valituilla oletuksilla puolustushyöty ja positiivinen
itsevaurion kustannus voivat esiintyä yhdessä niin, että odotettu
lisääntymistuotos kasvaa. Toiset esimerkkiparametrit muuttavat edun haitaksi.

Tämä on rajattu `rerun`-tason tulos. Se ei vahvista biologista parametrialuetta,
historiallista välivaihetta, hypoteesin uutuutta eikä tutkimusta kokonaisuutena.

## Demon kannalta olennaiset avoimet kysymykset

1. **Yksi edullinen muutos ei vielä ole kehityspolku.** Tässä ohjelmassa ei ole
   peräkkäisiä periytyviä muutoksia, populaatiota tai mutaatioverkkoa. Demon
   malliväite kannattaa rajata yhden muutoksen mahdolliseen etuun. Jos
   kehityspolkuja lasketaan myöhemmin, jokaisen sallitun askeleen peruste on
   kirjattava erikseen. Etenemissuunnitelma tunnistaa tämän jo.
2. **Parametrit eivät mittaa kudosvauriota suoraan.** `damage` on pakoon pääsystä
   ehdollinen suhteellinen menetys myöhemmässä lisääntymisessä. Ohjelmaan
   syötetty positiivinen `damage` ei osoita kudosvaurion olemassaoloa. Tämän
   fysiologinen ja lisääntymiseen liittyvä yhteys tarvitsee aineistoa.
3. **Vertailun edellytys on sama kohtaamistilanne.** `e0` ja `e1` on estimoitava
   yhteismitallisesti. Lajien tai eri saalistajien julkaistuista kokeista
   poimitut luvut eivät ilman perustelua muodosta mallille vertailuparia.
4. **Toteutuksen rajoitukset pitää säilyttää näkyvissä.** Kaikki lisääntyminen
   oletetaan mahdollisen kohtaamisen jälkeiseksi; toistuvia hyökkäyksiä,
   varastojen ehtymistä tai vaurion kertymistä ei mallinneta. Turhat laukaisut
   käsitellään vain hyökkäyksettömässä haarassa. Nämä ovat mallin rajauksia,
   eivät laskentavirheitä.

Suositus seuraavaan yhteistyövaiheeseen: lähdeagentti rajaa mitkä mallin
suureista voidaan ylipäätään sitoa julkaistuihin mittauksiin; mallintaja
säilyttää muut suureet avoimina. Riippumaton arvioija tarkistaa tämän
muunnoksen ennen kehityspolkujen laskemista. Tämän arvion tekijä ei ole tehnyt
näitä myöhempiä vaiheita eikä hyväksynyt omia huomioitaan tutkimusmuutoksiksi.
