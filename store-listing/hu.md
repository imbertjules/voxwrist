# Connect IQ Store listing (hu)

## Voxwrist Notes

**Short description**

Diktálj jegyzetet a csuklódról két gombnyomással: START, beszélj, START. A postaládádba érkezik.

**Long description**

Diktálj jegyzetet a csuklódról két gombnyomással: START, beszélj, START. A postaládádba érkezik.

A Voxwrist Notes az óra mikrofonjával rögzíti a hangodat, a SAJÁT API-kulcsoddal átíratja (OpenAI, vagy ingyenes Groq- vagy Google Gemini-kulcs), megjeleníti a szöveget az órán, és oda küldi, ahová szeretnéd:
• E-mail (alapértelmezett): csak add meg a címedet;
• Notion: új oldal (vagy adatbázissor);
• Todoist: új feladat;
• Egyéb (hivatkozás): haladó felhasználóknak (Zapier, Make, n8n …).

A csuklóra tervezve: egy nagy gomb, egyértelmű állapotok (kész, felvétel, küldés, elküldve, hiba okkal és megoldással), angol és francia nyelv, billentyűzet nélkül, hosszú nyomás nélkül.
Kapcsolat nélkül? A jegyzet az órán marad (legfeljebb 5), és automatikusan elküldjük, amint a telefon újra elérhető.

Beállítások (Garmin Connect alkalmazás › Connect IQ apps › Voxwrist Notes › Beállítások): egy átírási kulcs: Groq (ingyenes, console.groq.com), Google Gemini (ingyenes, aistudio.google.com) vagy OpenAI (kb. $0.006 hangpercenként), célhely, az e-mail-címed vagy a Notion-token + oldalhivatkozás vagy a Todoist-token, nyelv, maximális időtartam.

Minden e-mail tartalmaz leiratkozási hivatkozást. A Voxwrist relay soha nem tárol hangot, szöveget vagy kulcsot. Nincs fiók, nincs hirdetés, nincs nyomkövető.
Mikrofonnal rendelkező Garmin órát igényel (Connect IQ 6.0.3+), amely párosítva van a Garmin Connect alkalmazással.

## Voxwrist Ask

**Short description**

MI-hangasszisztens a csuklódon: kérdezz bármit, hallgasd meg a választ, és nézd meg az e-mailjeidet, a naptáradat és az időjárást.

**Long description**

MI-hangasszisztens a csuklódon: kérdezz bármit, hallgasd meg a választ, és nézd meg az e-mailjeidet, a naptáradat és az időjárást.

Nyomd meg a START gombot, beszélj, nyomd meg a START gombot: a válasz megjelenik a kijelzőn, és hangosan fel is olvassa az asszisztens (OpenAI- vagy Gemini-kulccsal).

MIT TUD A VOXWRIST ASK
• MI-hangasszisztens: tegyél fel bármilyen kérdést hanggal, és a választ megkapod a kijelzőn és hangosan is.
• Napi összefoglaló induláskor: időjárás a városodra, a mai nap hátralévő naptáresményei, olvasatlan e-mailek száma a legutóbbi feladókkal és tárgyakkal.
• Hangvezérelt emlékeztetők: "emlékeztess 18 órakor, hogy hívjam fel Pált". Három célhely: csak óra, óra + naptáras e-mail (.ics) vagy csak naptáras e-mail. Az emlékeztetők e-mail-címét a Garmin Connectben állítod be (alapértelmezés szerint a jegyzetek címe), és egyszer meg kell erősíteni egy e-mailben küldött hivatkozással. Hanggal áthelyezheted vagy törölheted, e-mail módban is; ha az e-mail nem küldhető el, az emlékeztető az órán marad. A nagyon hamar esedékes emlékeztető legfeljebb 5 percet késhet: ez a Garmin korlátja a háttérben futó alkalmazásokra.
• Továbbkérdezés: folytasd ("és holnap?") ismétlés nélkül.
• Animált gömb, amely hallgat, gondolkodik és beszél; adj neki nevet és színt (Aurore, Lagon, Braise).
• Legfeljebb 2 gombnyomás, billentyűzet nélkül, hosszú nyomás nélkül.

AZ E-MAILJEIDDEL, A NAPTÁRADDAL ÉS AZ IDŐJÁRÁSSAL MŰKÖDIK
Opcionális beállítások (Garmin Connect alkalmazás › Connect IQ apps › Voxwrist Ask › Beállítások):
• Időjárás: add meg a városodat (például Budapest).
• Naptár: illeszd be a Google-, iCloud- vagy Outlook-naptárad privát iCal-linkjét.
• E-mail: a címed és egy alkalmazásjelszó (csak olvasásra szolgáló IMAP-hozzáférés). Működik Gmaillel, iClouddal, Yahooval, Orange-dzsal és Free-vel. Az Outlook/Hotmail levelezés nem támogatott.

AZ MI-KULCSOD, INGYENES VAGY FIZETŐS
• Google Gemini: ingyenes (aistudio.google.com), válaszok, és hang, ha elérhető.
• Groq: ingyenes (console.groq.com), válaszok a kijelzőn.
• OpenAI: a legjobb hang, napi néhány cent.
• Anthropic Claude: válaszokhoz, Gemini-, Groq- vagy OpenAI-kulccsal, amely megérti a hangodat.
OpenAI- vagy Gemini-kulcs nélkül a válaszok megjelennek, de nem hangzanak el.

ADATVÉDELEM
• A Voxwrist relay soha nem tárol hangot, szöveget vagy kulcsot.
• A postafiók csak olvasható. Emlékeztetők: ha bármelyik e-mailes célhelyet választod, csak az emlékeztető szövege és időpontja megy át a relayen és a küldő szolgáltatásunkon; semmi sem kerül a naptáradba, hacsak nem nyitod meg a fájlt és nem erősíted meg.
• Nincs fiók, nincs hirdetés.

Mikrofonnal rendelkező Garmin órát igényel, amely párosítva van a Garmin Connect alkalmazással.
