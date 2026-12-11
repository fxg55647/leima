# Lähdekeruun kokeilu

Tämä on tässä chatissa ajettavan keruun pysyvä työtila, ei itsenäinen
taustapalvelu. Tutkimuskysymys täytetään käyttäjän vastauksesta ennen keruuta.
Tavoiteaika on 60 minuuttia; ympäristön rajat voivat keskeyttää ajon aiemmin.

## Keruun toimintatapa

1. Kirjaa tutkimuskysymys, rajaus, aloitusaika ja tavoiteltu päättymisaika
   tiedostoon `session.json`. Käytä aikaleimoissa aikavyöhykettä.
2. Etsi lähteitä ja tallenna jokaisen käsitellyn lähteen jälkeen tila tiedostoon.
   Suosi alkuperäislähteitä. Kirjaa tarkka URL, otsikko, lukuaika, olennainen
   lähdekohta ja sen suhde tutkimuskysymykseen. Erota omat päätelmät lähteen
   väitteistä. Hakutuloskatkelma ei tarkoita, että lähde olisi luettu.
3. Jos captcha, kirjautuminen, maksumuuri tai tekninen este estää lukemisen,
   lisää kohde `human_queue`-listaan ja jatka muista lähteistä. Älä merkitse
   estynyttä lähdettä luetuksi. Älä tallenna salasanoja, evästeitä tai tokeneita.
4. Jonokohteen kentät: `id`, `url`, `title`, `reason`, `needed_action`,
   `why_needed`, `created_at`, `status` (`waiting`, `ready`, `resolved`,
   `unavailable`), `session_note` ja `resolution_note`.
   `session_note` kertoo, onko sama selainistunto vielä käytettävissä vai
   pitääkö sivu avata uudelleen. Älä oleta captchan säilyvän voimassa.
5. Jos selain on luovutettu ihmiselle ja työkalut estävät sen käytön,
   älä yritä kiertää estoa. Jatka vain erillisillä sallituilla hakutyökaluilla
   tai muulla kerätyn aineiston käsittelyllä.
6. Aikarajan tai muun keskeytyksen kohdalla tallenna `status`, `stopped_at`,
   `stop_reason`, yhteenveto ja seuraavat tehtävät. Raportoi myös, jos kaikki
   jäljellä olevat lähteet tarvitsevat ihmistä.

## Ihmisen palatessa

Näytä `waiting`-kohteet perusteluineen. Ihminen ratkaisee kirjautumisen tai
captchan asianomaisessa selainistunnossa, tai toimittaa luvallisesti hankitun
lähdetiedoston. Käyttäjän ilmoituksen jälkeen kohde voidaan merkitä `ready`.
Agentti yrittää lukemista uudelleen ja merkitsee `resolved` vasta kun lähde
on todella saatu käsiteltyä. Uusi este palauttaa kohteen odottamaan.

## Käynnistys tässä chatissa

"Kerää aiheesta [tutkimuskysymys] lähdeaineistoa enintään tunnin ajan.
Käytä research/collection-pilot/session.json-tiedostoa tilan tallentamiseen
ja noudata saman kansion README.md-ohjetta. Kirjaa ihmisen apua tarvitsevat
sivut jonoon ja jatka muista lähteistä. Tallenna välitulokset jatkuvasti."

Chatin vastaamisen päättyminen ei itsessään käynnistä taustatyötä.
Keskeytyneen keruun jatkaminen tehdään uudella viestillä tallennetusta tilasta.
