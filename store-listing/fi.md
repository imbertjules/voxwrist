# Connect IQ Store listing (fi)

## Voxwrist Notes

**Short description**

Sanele muistiinpano ranteestasi kahdella painalluksella: START, puhu, START. Se päätyy postilaatikkoosi.

**Long description**

Sanele muistiinpano ranteestasi kahdella painalluksella: START, puhu, START. Se päätyy postilaatikkoosi.

Voxwrist Notes tallentaa äänesi kellon mikrofonilla, litteroi sen SINUN omalla API-avaimellasi (OpenAI tai ilmainen Groq- tai Google Gemini -avain), näyttää tekstin kellossa ja lähettää sen minne haluat:
• Sähköposti (oletus): syötä vain osoitteesi;
• Notion: uusi sivu (tai tietokannan rivi);
• Todoist: uusi tehtävä;
• Muu (linkki): kokeneille käyttäjille (Zapier, Make, n8n …).

Tehty ranteeseen: yksi iso painike, selkeät tilat (valmis, tallennus, lähetys, lähetetty, virhe syineen ja korjausohjeineen), englanti ja ranska, ei näppäimistöä, ei pitkää painallusta.
Ei verkkoyhteyttä? Muistiinpano säilyy kellossa (enintään 5) ja lähetetään automaattisesti, kun puhelin on taas tavoitettavissa.

Asetukset (Garmin Connect -sovellus › Connect IQ apps › Voxwrist Notes › Asetukset): yksi litterointiavain: Groq (ilmainen, console.groq.com), Google Gemini (ilmainen, aistudio.google.com) tai OpenAI (noin 0,006 $ äänminuutilta), kohde, sähköpostiosoitteesi tai Notion-tunnus + sivun linkki tai Todoist-tunnus, kieli, enimmäiskesto.

Jokaisessa sähköpostissa on peruutuslinkki. Voxwrist-relay ei koskaan tallenna ääntä, tekstiä tai avaimia. Ei tiliä, ei mainoksia, ei seuraimia.
Vaatii mikrofonilla varustetun Garmin-kellon (Connect IQ 6.0.3+), joka on yhdistetty Garmin Connect -sovellukseen.

## Voxwrist Ask

**Short description**

Tekoälyääniavustaja ranteessasi: kysy mitä tahansa, kuule vastaus ja tarkista sähköpostisi, kalenterisi ja sää.

**Long description**

Tekoälyääniavustaja ranteessasi: kysy mitä tahansa, kuule vastaus ja tarkista sähköpostisi, kalenterisi ja sää.

Paina START, puhu, paina START: vastaus ilmestyy näytölle ja luetaan ääneen (OpenAI- tai Gemini-avaimella).

MITÄ VOXWRIST ASK TEKEE
• Tekoälyääniavustaja: kysy mikä tahansa kysymys äänellä ja saat vastauksen näytölle ja ääneen.
• Päivän yhteenveto käynnistettäessä: kaupunkisi sää, päivän jäljellä olevat kalenteritapahtumat, lukemattomien sähköpostien määrä sekä viimeisimmät lähettäjät ja aiheet.
• Äänimuistutukset: "muistuta minua soittamaan Paulille klo 18". Kolme kohdetta: vain kello, kello + kalenterisähköposti (.ics) tai vain kalenterisähköposti. Muistutusten sähköpostiosoite asetetaan Garmin Connectissa (oletuksena muistiinpanojen osoite) ja vahvistetaan kerran sähköpostilla lähetetyn linkin kautta. Siirrä tai peruuta äänellä, myös sähköpostitilassa; jos sähköpostia ei voi lähettää, muistutus pysyy kellossa. Hyvin pian erääntyvä muistutus voi soida jopa 5 minuuttia myöhässä: se on Garminin raja taustasovelluksille.
• Jatkokysymykset: jatka ("entä huomenna?") toistamatta itseäsi.
• Animoitu pallo, joka kuuntelee, ajattelee ja puhuu; anna sille nimi ja väri (Aurore, Lagon, Braise).
• Enintään 2 painallusta, ei näppäimistöä, ei pitkää painallusta.

TOIMII SÄHKÖPOSTIESI, KALENTERISI JA SÄÄN KANSSA
Valinnaiset asetukset (Garmin Connect -sovellus › Connect IQ apps › Voxwrist Ask › Asetukset):
• Sää: syötä kaupunkisi (esimerkiksi Helsinki).
• Kalenteri: liitä Google-, iCloud- tai Outlook-kalenterisi yksityinen iCal-linkki.
• Sähköposti: osoitteesi ja sovelluskohtainen salasana (vain luku -IMAP-yhteys). Toimii Gmailin, iCloudin, Yahoon, Orangen ja Freen kanssa. Outlook/Hotmail-sähköpostia ei tueta.

TEKOÄLYAVAIMESI, ILMAINEN TAI MAKSULLINEN
• Google Gemini: ilmainen (aistudio.google.com), vastaukset ja ääni, kun saatavilla.
• Groq: ilmainen (console.groq.com), vastaukset näytöllä.
• OpenAI: paras ääni, muutama sentti päivässä.
• Anthropic Claude: vastauksiin, Gemini-, Groq- tai OpenAI-avaimella, joka ymmärtää äänesi.
Ilman OpenAI- tai Gemini-avainta vastaukset näytetään, mutta niitä ei lueta ääneen.

TIETOSUOJA
• Voxwrist-relay ei koskaan tallenna ääntä, tekstejä tai avaimia.
• Postilaatikko on vain luku -tilassa. Muistutukset: jos valitset jommankumman sähköpostikohteen, vain muistutuksen teksti ja aika kulkevat relayn ja lähetyspalvelumme kautta; kalenteriisi ei lisätä mitään, ellet avaa tiedostoa ja vahvista.
• Ei tiliä, ei mainoksia.

Vaatii mikrofonilla varustetun Garmin-kellon, joka on yhdistetty Garmin Connect -sovellukseen.
