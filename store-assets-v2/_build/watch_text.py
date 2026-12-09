"""On-watch UI strings and overlay regions for store screenshot localization.

Brand/hardware tokens Nova, VOXWRIST, START, BACK, REC stay untranslated.
Regions are normalized [x0, y0, x1, y1] on a 416×416 circular display crop.
"""

SCREEN_IDS = ['ask-1-home',
 'ask-2-brief',
 'ask-3-listen',
 'ask-4-answer',
 'ask-5-reminder',
 'ask-6-think',
 'ask-7-reminders',
 'notes21-1-ready',
 'notes21-2-recording',
 'notes21-3-sent',
 'notes21-4-missing-email']

REGIONS = {'ask-1-home': {'action': [0.21, 0.8, 0.81, 0.9],
                'status': [0.17, 0.68, 0.84, 0.8],
                'title': [0.36, 0.09, 0.64, 0.17]},
 'ask-2-brief': {'events': [0.17, 0.62, 0.84, 0.8],
                 'header': [0.32, 0.08, 0.69, 0.18],
                 'summary': [0.12, 0.35, 0.88, 0.6],
                 'weather': [0.33, 0.19, 0.77, 0.31]},
 'ask-3-listen': {'action': [0.25, 0.82, 0.75, 0.92],
                  'status': [0.32, 0.08, 0.64, 0.19],
                  'timer': [0.37, 0.72, 0.63, 0.84]},
 'ask-4-answer': {'action': [0.24, 0.82, 0.77, 0.93],
                  'answer': [0.09, 0.35, 0.91, 0.79],
                  'query': [0.1, 0.24, 0.84, 0.33]},
 'ask-5-reminder': {'action': [0.24, 0.82, 0.77, 0.93],
                    'chip': [0.22, 0.74, 0.8, 0.84],
                    'confirm': [0.09, 0.42, 0.91, 0.64],
                    'query': [0.1, 0.24, 0.84, 0.34]},
 'ask-6-think': {'status': [0.17, 0.72, 0.83, 0.84], 'title': [0.36, 0.09, 0.64, 0.17]},
 'ask-7-reminders': {'header': [0.33, 0.09, 0.68, 0.18], 'item': [0.2, 0.45, 0.81, 0.56]},
 'notes21-1-ready': {'action_primary': [0.19, 0.71, 0.82, 0.82],
                     'action_secondary': [0.32, 0.83, 0.69, 0.92],
                     'title': [0.32, 0.09, 0.68, 0.17]},
 'notes21-2-recording': {'hint': [0.28, 0.84, 0.73, 0.93],
                         'status': [0.4, 0.09, 0.61, 0.17],
                         'timer': [0.37, 0.72, 0.63, 0.85]},
 'notes21-3-sent': {'action': [0.17, 0.78, 0.84, 0.86],
                    'body': [0.08, 0.21, 0.92, 0.73],
                    'status': [0.28, 0.1, 0.8, 0.21]},
 'notes21-4-missing-email': {'action_primary': [0.19, 0.71, 0.82, 0.82],
                             'action_secondary': [0.26, 0.83, 0.75, 0.93],
                             'title': [0.32, 0.09, 0.68, 0.17]}}

WATCH_TEXT = {'en': {'ask-1-home': {'action': 'START to talk', 'status': '23° · 1 reminder', 'title': 'Nova'},
        'ask-2-brief': {'events': '15:00 Point équipe\n19:00 Dîner chez Léa',
                        'header': 'Today',
                        'summary': 'A nice day ahead: some sun, and your dentist at 9:30.',
                        'weather': '23°  13/24°'},
        'ask-3-listen': {'action': 'START to send', 'status': 'Listening…', 'timer': '0:03'},
        'ask-4-answer': {'action': 'START reply',
                         'answer': "Yes! It'll be 14 degrees this afternoon. Still, take a light "
                                   'jacket for the evening.',
                         'query': "What's the weather this afternoon?"},
        'ask-5-reminder': {'action': 'START reply',
                           'chip': '18:00 · Call Paul',
                           'confirm': "Got it, I'll remind you to call Paul at 18:00.",
                           'query': 'Remind me to call Paul at 6pm.'},
        'ask-6-think': {'status': 'Finding my voice…', 'title': 'Nova'},
        'ask-7-reminders': {'header': 'Reminders', 'item': '18:00  Call Paul'},
        'notes21-1-ready': {'action_primary': 'Press START',
                            'action_secondary': 'To E-mail',
                            'title': 'VOXWRIST'},
        'notes21-2-recording': {'hint': 'BACK cancels', 'status': 'REC', 'timer': '0:03'},
        'notes21-3-sent': {'action': 'START new note',
                           'body': '« Buy bread and call the plumber tomorrow morning about the leak '
                                   'under the sink. »',
                           'status': 'Sent · E-mail'},
        'notes21-4-missing-email': {'action_primary': 'Press START',
                                    'action_secondary': 'Add your email',
                                    'title': 'VOXWRIST'}},
 'fr': {'ask-1-home': {'action': 'START pour parler',
                       'status': '23° · 2 rdv · 1 rappel',
                       'title': 'Nova'},
        'ask-2-brief': {'events': '15:00 Point équipe\n19:00 Dîner chez Léa',
                        'header': "Aujourd'hui",
                        'summary': 'Belle journée en vue : un peu de soleil, et ton dentiste à 9 h '
                                   '30.',
                        'weather': '23°  13/24°'},
        'ask-3-listen': {'action': 'START envoyer', 'status': "J'écoute…", 'timer': '0:03'},
        'ask-4-answer': {'action': 'START répondre',
                         'answer': 'Oui ! Il fera 14 degrés cet après-midi. Prends quand même une '
                                   'veste légère pour le soir.',
                         'query': 'Quel temps fera-t-il cet après-midi ?'},
        'ask-5-reminder': {'action': 'START répondre',
                           'chip': '18:00 · Appeler Paul',
                           'confirm': "C'est noté, je te rappelle d'appeler Paul à 18 h.",
                           'query': "Rappelle-moi d'appeler Paul à 18 h."},
        'ask-6-think': {'status': 'Je prépare ma voix…', 'title': 'Nova'},
        'ask-7-reminders': {'header': 'Rappels', 'item': '18:00  Appeler Paul'},
        'notes21-1-ready': {'action_primary': 'Appuyez sur START',
                            'action_secondary': 'Vers E-mail',
                            'title': 'VOXWRIST'},
        'notes21-2-recording': {'hint': 'BACK annule', 'status': 'REC', 'timer': '0:03'},
        'notes21-3-sent': {'action': 'START nouvelle note',
                           'body': '« Acheter du pain et rappeler le plombier demain matin pour la '
                                   "fuite sous l'évier. »",
                           'status': 'Envoyée · E-mail'},
        'notes21-4-missing-email': {'action_primary': 'Appuyez sur START',
                                    'action_secondary': 'E-mail à ajouter',
                                    'title': 'VOXWRIST'}}}


def strings_for(locale: str, screen_id: str) -> dict[str, str]:
    """Return overlay strings for one screen; falls back to English."""
    if locale in ("en", "fr"):
        loc = WATCH_TEXT.get(locale) or WATCH_TEXT["en"]
        base = dict(WATCH_TEXT["en"].get(screen_id, {}))
        base.update(loc.get(screen_id, {}))
        return base
    from watch_text_locales import merged_watch_text

    return dict(merged_watch_text(locale).get(screen_id, {}))


def regions_for(screen_id: str) -> dict[str, list[float]]:
    return REGIONS[screen_id]
