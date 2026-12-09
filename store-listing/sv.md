# Connect IQ Store listing (sv)

## Voxwrist Notes

**Short description**

Diktera en anteckning från handleden med två tryck: START, tala, START. Den hamnar i din inkorg.

**Long description**

Diktera en anteckning från handleden med två tryck: START, tala, START. Den hamnar i din inkorg.

Voxwrist Notes spelar in din röst med klockans mikrofon, låter transkribera den med DIN egen API-nyckel (OpenAI, eller en gratisnyckel från Groq eller Google Gemini), visar texten på klockan och skickar den dit du vill:
• E-post (standard): ange bara din adress;
• Notion: en ny sida (eller databasrad);
• Todoist: en ny uppgift;
• Annat (länk): för avancerade användare (Zapier, Make, n8n …).

Byggd för handleden: en stor knapp, tydliga lägen (redo, spelar in, skickar, skickat, fel med orsak och åtgärd), engelska och franska, inget tangentbord, inget långt tryck.
Offline? Anteckningen sparas på klockan (upp till 5) och skickas automatiskt när telefonen är tillbaka.

Inställningar (appen Garmin Connect › Connect IQ-appar › Voxwrist Notes › Inställningar): en transkriberingsnyckel: Groq (gratis, console.groq.com), Google Gemini (gratis, aistudio.google.com) eller OpenAI (cirka 0,006 USD per ljudminut), destination, din e-postadress eller Notion-token + sidlänk eller Todoist-token, språk, maxlängd.

Varje e-postmeddelande har en avregistreringslänk. Ljud, text och nycklar lagras aldrig av Voxwrist-reläet. Inget konto, inga annonser, inga spårare.
Kräver en Garmin-klocka med mikrofon (Connect IQ 6.0.3+) parkopplad med appen Garmin Connect.

## Voxwrist Ask

**Short description**

AI-röstassistent på handleden: fråga vad som helst, hör svaret och kolla din e-post, kalender och vädret.

**Long description**

AI-röstassistent på handleden: fråga vad som helst, hör svaret och kolla din e-post, kalender och vädret.

Tryck på START, tala, tryck på START: svaret visas på skärmen och läses upp högt (med en OpenAI- eller Gemini-nyckel).

VAD VOXWRIST ASK GÖR
• AI-röstassistent: ställ vilken fråga som helst med rösten och få svaret på skärmen och högt.
• Daglig översikt vid start: väder för din stad, dagens återstående kalenderhändelser, antal olästa e-postmeddelanden med de senaste avsändarna och ämnena.
• Röstpåminnelser: ”påminn mig klockan 18 om att ringa Paul”. Tre destinationer: enbart klockan, klocka + kalender-e-post (.ics) eller enbart kalender-e-post. E-postadressen för påminnelser anges i Garmin Connect (som standard anteckningsadressen) och bekräftas en gång via en länk som skickas med e-post. Flytta eller avboka med rösten, även i e-postläge; om e-postmeddelandet inte kan skickas stannar påminnelsen på klockan. En påminnelse som förfaller mycket snart kan ringa upp till 5 minuter för sent: det är Garmins gräns för bakgrundsappar.
• Följdfrågor: fortsätt prata (”och i morgon?”) utan att upprepa dig.
• Ett animerat klot som lyssnar, tänker och talar; ge det ett namn och en färg (Aurore, Lagon, Braise).
• Högst 2 tryck, inget tangentbord, inget långt tryck.

FUNGERAR MED DIN E-POST, DIN KALENDER OCH VÄDRET
Valfria inställningar (appen Garmin Connect › Connect IQ-appar › Voxwrist Ask › Inställningar):
• Väder: ange din stad (till exempel Paris).
• Kalender: klistra in den privata iCal-länken till din Google-, iCloud- eller Outlook-kalender.
• E-post: din adress och ett app-lösenord (IMAP med enbart läsbehörighet). Fungerar med Gmail, iCloud, Yahoo, Orange och Free. E-post från Outlook/Hotmail stöds inte.

DIN AI-NYCKEL, GRATIS ELLER BETALD
• Google Gemini: gratis (aistudio.google.com), svar och röst när det finns.
• Groq: gratis (console.groq.com), svar på skärmen.
• OpenAI: bäst röst, några ören om dagen.
• Anthropic Claude: för svar, med en Gemini-, Groq- eller OpenAI-nyckel för att förstå din röst.
Utan en OpenAI- eller Gemini-nyckel visas svaren i stället för att läsas upp.

INTEGRITET
• Ljud, texter och nycklar lagras aldrig av Voxwrist-reläet.
• Brevlådan är skrivskyddad. Påminnelser: om du väljer någon av e-postdestinationerna passerar bara påminnelsens text och tid genom reläet och vår e-posttjänst; inget läggs till i din kalender om du inte öppnar filen och bekräftar.
• Inget konto, inga annonser.

Kräver en Garmin-klocka med mikrofon, parkopplad med appen Garmin Connect.
