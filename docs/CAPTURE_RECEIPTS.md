# Selainpaketin allekirjoitettu tallennekuitti v1

Toteutettu ensimmäinen vaihe 11.10.2026: Android-keystore-allekirjoitus ja palvelimen kertakäyttöinen haaste. Appin/laiteympäristön attestointi ja lähdepalvelimen vastauksen alkuperän todentaminen ovat jatkotyötä.

## Mitä tarkistetaan

Leima app allekirjoittaa selainpaketin sisältötiedostojen SHA-256-tiivisteet, metadataan täsmäävän URL:n ja app-version sekä mahdollisen palvelinhaasteen. Pysyvä P-256-avain luodaan Android Keystoreen; yksityistä avainta ei viedä appista. Palvelin tarkistaa allekirjoituksen sisällytettyä julkista avainta vasten. Avaimen kuulumista aitoon appiin tai laitteeseen ei vielä varmenneta.

`capture-receipt.json` sisältää `algorithm`, `payloadBase64`, `publicKeySpkiDerBase64` ja `signatureBase64Der`. SHA256withECDSA allekirjoittaa tavut `leima-capture-receipt-v1` + NUL + alkuperäiset payload-tavut. P-256-avain on DER SPKI -muodossa, allekirjoitus ECDSA DER -muodossa ja base64 käyttää tavallista aakkostoa. JSON:ia ei uudelleensarjoiteta allekirjoituksen tarkistuksessa.

Payloadin `files` kattaa kaikki sisältötiedostot paitsi itse kuitin ja manifestin. Paketin manifesti kattaa myös kuitin, joten sidonta ei muodosta kehää. Vanhoja allekirjoittamattomia paketteja voi edelleen lukea ja arvioida; haasteen tarkistuspolku edellyttää allekirjoitettua kuittia.

## Käyttö

Palvelimella asetetaan `LEIMA_MCP_KEYS` ja `LEIMA_CAPTURE_CHALLENGE_DB` pysyvän SQLite-tietokannan poluksi. Kaikkien samaa palvelua ajavien prosessien on käytettävä samaa tietokantaa. Tilapäinen tiedostojärjestelmä tai toisistaan erilliset palvelininstanssit eivät sovellu tähän toteutukseen. Ilman tietokantamääritystä polku palauttaa 503; olemassa oleva analyysipolku säilyy käytettävissä.

PC:llä asetetaan `LEIMA_URL` ja `LEIMA_CAPTURE_API_KEY` palvelimen hyväksymäksi avaimeksi.

1. `python -m bridge capture-challenge` hakee `id`, `nonce` ja viiden minuutin voimassaolorajan.
2. Agentti antaa `browser_capture`-työkalulle `challenge: {"id": "...", "nonce": "..."}`. Vain id ja nonce välitetään appille.
3. Paketti siirretään normaalisti PC:n arkistoon, esimerkiksi `python -m bridge sync --keep`.
4. `python -m bridge verify-receipt <sha256>` lähettää paketin palvelimelle ja näyttää tarkistustuloksen. `--yes` hyväksyy lähetyksen ilman komentorivikysymystä.

API:t ovat `POST /api/evidence/capture-challenges` ja multipart-`POST /api/evidence/capture-verifications` (`package`). Käytä Bearer-tunnistusta. Haaste sidotaan API-avaimen tiivisteeseen, vanhenee viidessä minuutissa ja kulutetaan atomisesti vasta onnistuneen paketti- ja allekirjoitustarkistuksen jälkeen. Uudelleenkäyttö hylätään myös prosessin uudelleenkäynnistyksen jälkeen. Epäselvän verkkovastauksen jälkeen samaa haastetta ei voi turvallisesti olettaa käyttämättömäksi; tee uusi tallenne uudella haasteella.

Tarkistustulos ilmoittaa allekirjoituksen, sisältöeheyden ja haasteen hyväksynnän sekä erikseen `key_trust: self_asserted`, `app_integrity: not_verified`, `device_integrity: not_verified` ja `source_origin: not_verified`. Tulos on palvelimen API-vastaus, ei vielä palvelimen allekirjoittama VC.

## Rajat ja seuraava vaihe

Allekirjoituksen voi tarkistaa paikallisesti komennolla `python capture_receipt.py evidence.zip`. Tämä tarkistaa allekirjoituksen ja sisältösidonnan, mutta ei haasteen palvelintilaa tai allekirjoittajan luotettavuutta.

Haaste osoittaa tuoreen allekirjoituksen, ei itsessään tuoretta lähteen hankintaa. App-versio, URL ja laitteen kellonaika ovat allekirjoittajan ilmoittamia tietoja. Keystore-avaimen käyttö ei yksin todista hardware backingia eikä appin muokkaamattomuutta. Palvelimen tarkistustulos ei tee sisällöllisestä verdictistä totta.

Seuraava vaihe on palvelinpuolella validoitu avain-/app-/laiteattestointi, avaimen hyväksymis- ja peruutuskäytäntö sekä hankintaketjun vahvistaminen. Androidin dokumentaatio: [Keystore](https://developer.android.com/privacy-and-security/keystore), [key attestation](https://developer.android.com/privacy-and-security/security-key-attestation).
