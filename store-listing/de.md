# Connect IQ Store listing (de)

## Voxwrist Notes

**Short description**

Diktiere eine Notiz vom Handgelenk mit zwei Tastendrücken: START, sprechen, START. Sie landet in deinem Postfach.

**Long description**

Diktiere eine Notiz vom Handgelenk mit zwei Tastendrücken: START, sprechen, START. Sie landet in deinem Postfach.

Voxwrist Notes nimmt deine Stimme mit dem Mikrofon der Uhr auf, lässt sie mit DEINEM eigenen API-Schlüssel transkribieren (OpenAI oder ein kostenloser Groq- oder Google-Gemini-Schlüssel), zeigt den Text auf der Uhr an und sendet ihn dorthin, wo du ihn haben willst:
• E-Mail (Standard): Gib einfach deine Adresse ein;
• Notion: eine neue Seite (oder Datenbankzeile);
• Todoist: eine neue Aufgabe;
• Sonstiges (Link): für Power-User (Zapier, Make, n8n …).

Für das Handgelenk gemacht: eine große Taste, klare Zustände (bereit, Aufnahme, Senden, Gesendet, Fehler mit Ursache und Lösung), Englisch und Französisch, keine Tastatur, kein langes Drücken.
Offline? Die Notiz bleibt auf der Uhr (bis zu 5) und wird automatisch gesendet, sobald das Smartphone wieder erreichbar ist.

Einstellungen (Garmin-Connect-App › Connect IQ Apps › Voxwrist Notes › Einstellungen): ein Transkriptionsschlüssel: Groq (kostenlos, console.groq.com), Google Gemini (kostenlos, aistudio.google.com) oder OpenAI (etwa 0,006 $ pro Audiominute), Ziel, deine E-Mail-Adresse oder Notion-Token + Seitenlink oder Todoist-Token, Sprache, maximale Dauer.

Jede E-Mail enthält einen Abmeldelink. Audio, Text und Schlüssel werden vom Voxwrist-Relay nie gespeichert. Kein Konto, keine Werbung, keine Tracker.
Erfordert eine Garmin-Uhr mit Mikrofon (Connect IQ 6.0.3+), gekoppelt mit der Garmin-Connect-App.

## Voxwrist Ask

**Short description**

KI-Sprachassistent am Handgelenk: Frag alles, hör die Antwort und prüfe deine E-Mails, deinen Kalender und das Wetter.

**Long description**

KI-Sprachassistent am Handgelenk: Frag alles, hör die Antwort und prüfe deine E-Mails, deinen Kalender und das Wetter.

Drücke START, sprich, drücke START: Die Antwort erscheint auf dem Display und wird laut vorgelesen (mit einem OpenAI- oder Gemini-Schlüssel).

WAS VOXWRIST ASK KANN
• KI-Sprachassistent: Stelle jede Frage per Sprache und erhalte die Antwort auf dem Display und laut.
• Tagesüberblick beim Start: Wetter für deine Stadt, die restlichen Termine von heute, Anzahl ungelesener E-Mails mit den neuesten Absendern und Betreffs.
• Sprach-Erinnerungen: „Erinnere mich um 18 Uhr daran, Paul anzurufen“. Drei Ziele: nur Uhr, Uhr + Kalender-E-Mail (.ics) oder nur Kalender-E-Mail. Die E-Mail-Adresse für Erinnerungen legst du in Garmin Connect fest (standardmäßig die Notizen-Adresse) und bestätigst sie einmalig über einen Link, der per E-Mail kommt. Verschieben oder löschen geht per Sprache, auch im E-Mail-Modus; wenn die E-Mail nicht gesendet werden kann, bleibt die Erinnerung auf der Uhr. Eine sehr bald fällige Erinnerung kann bis zu 5 Minuten zu spät klingeln: Das ist Garmins Grenze für Hintergrund-Apps.
• Folgefragen: Frag einfach weiter („und morgen?“), ohne dich zu wiederholen.
• Eine animierte Kugel, die zuhört, nachdenkt und spricht; gib ihr einen Namen und eine Farbe (Aurore, Lagon, Braise).
• Maximal 2 Tastendrücke, keine Tastatur, kein langes Drücken.

FUNKTIONIERT MIT DEINEN E-MAILS, DEINEM KALENDER UND DEM WETTER
Optionale Einstellungen (Garmin-Connect-App › Connect IQ Apps › Voxwrist Ask › Einstellungen):
• Wetter: Gib deine Stadt ein (zum Beispiel Paris).
• Kalender: Füge den privaten iCal-Link deines Google-, iCloud- oder Outlook-Kalenders ein.
• E-Mail: deine Adresse und ein App-Passwort (IMAP-Zugriff, nur lesend). Funktioniert mit Gmail, iCloud, Yahoo, Orange und Free. Outlook-/Hotmail-Postfächer werden nicht unterstützt.

DEIN KI-SCHLÜSSEL, KOSTENLOS ODER KOSTENPFLICHTIG
• Google Gemini: kostenlos (aistudio.google.com), Antworten und, wenn verfügbar, Stimme.
• Groq: kostenlos (console.groq.com), Antworten auf dem Display.
• OpenAI: beste Stimme, ein paar Cent pro Tag.
• Anthropic Claude: für Antworten, mit einem Gemini-, Groq- oder OpenAI-Schlüssel, der deine Stimme versteht.
Ohne OpenAI- oder Gemini-Schlüssel werden Antworten angezeigt, nicht gesprochen.

DATENSCHUTZ
• Audio, Texte und Schlüssel werden vom Voxwrist-Relay nie gespeichert.
• Das Postfach wird nur gelesen. Erinnerungen: Wenn du eines der beiden E-Mail-Ziele wählst, laufen nur Text und Uhrzeit der Erinnerung über das Relay und unseren Versanddienst; es wird nichts zu deinem Kalender hinzugefügt, solange du die Datei nicht öffnest und bestätigst.
• Kein Konto, keine Werbung.

Erfordert eine Garmin-Uhr mit Mikrofon, gekoppelt mit der Garmin-Connect-App.
