#!/usr/bin/env python3
"""Unit 10: Temps lliure i la universitat.  Run: python3 tools/units/unit10.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from unitlib import build

DIALOGUES = {
    'd1': [
        ('Marta', "Alba, què fas al temps lliure?"),
        ('Alba', "M'agrada llegir i caminar per la ciutat. I a tu, què t'agrada?"),
        ('Marta', "A mi m'agrada nedar. Jordi, i a tu?"),
        ('Jordi', "A mi m'agrada el futbol. Jugo cada dissabte."),
        ('Alba', "Cada dissabte? Quina energia!"),
        ('Jordi', "Sí! I tu, Marta, també jugues?"),
        ('Marta', "No, jo prefereixo nedar."),
    ],
    'd2': [
        ('Jordi', "Alba, dissabte juguem a futbol al parc. Vine amb nosaltres!"),
        ('Alba', "Gràcies, però no puc. Em sap greu. Dissabte tinc classe de català."),
        ('Jordi', "Quina llàstima! I diumenge?"),
        ('Alba', "Diumenge sí. A quina hora?"),
        ('Jordi', "A les deu. Porta aigua!"),
        ('Alba', "Perfecte. Diumenge a les deu!"),
    ],
    'd3': [
        ('Marta', "Alba, a la universitat hi ha cursos d'esport. Són molt barats."),
        ('Alba', "Ah sí? Quins cursos hi ha?"),
        ('Marta', "Natació, ioga i tennis. Jo m'entreno a la piscina del campus cada dimarts."),
        ('Alba', "Quina bona idea! Jo m'apunto avui. On és la secretaria?"),
        ('Marta', "Mira, és a l'edifici nou. Demana informació allà."),
        ('Alba', "Perfecte. I dimarts ens trobem a la piscina?"),
        ('Marta', "Esclar! Porta la tovallola."),
    ],
}

UNIT = {
    'number': 10,
    'slug': 'unit-10',
    'title': 'Temps lliure i la universitat',
    'week': 'Week 10',
    'goal': 'Talk about hobbies, invite and suggest.',
    'objectives': [
        'Talk about hobbies and sport with m\'agrada',
        'Invite someone, accept, and refuse politely',
        'Make suggestions and give simple instructions with the imperative (tu)',
        'Use reflexive verbs such as m\'apunto and em llevo',
        'Understand the first indirect-object pronouns: em, et, li',
        'Find your way around university vocabulary: campus, course, secretary\'s office',
    ],
    'minutes': {'dialogues': 15, 'vocabulary': 10, 'pronunciation': 8, 'grammar': 12, 'exercises': 12, 'culture': 3},
    'story': "Alba is feeling at home in Barcelona and wants a hobby. At the coffee machine the team compares free-time plans, Jordi invites her to play football, and Marta points her to the sports courses at the university.",
    'dialogues': [
        {
            'id': 'd1', 'title': 'Què fas al temps lliure?',
            'setting': 'The three colleagues talk about their hobbies during a coffee break.',
            'translations': [
                "Alba, what do you do in your free time?",
                "I like reading and walking around the city. And you, what do you like?",
                "I like swimming. Jordi, and you?",
                "I like football. I play every Saturday.",
                "Every Saturday? What energy!",
                "Yes! And you, Marta, do you play too?",
                "No, I prefer swimming.",
            ],
            'check': {'question': 'What does Marta prefer?', 'options': ['Football', 'Swimming', 'Reading'], 'answer': 1},
        },
        {
            'id': 'd2', 'title': 'Vine amb nosaltres!',
            'setting': 'Jordi invites Alba to a football game in the park.',
            'translations': [
                "Alba, on Saturday we're playing football in the park. Come with us!",
                "Thanks, but I can't. I'm sorry. On Saturday I have a Catalan class.",
                "What a shame! And on Sunday?",
                "Sunday, yes. What time?",
                "At ten. Bring water!",
                "Perfect. Sunday at ten!",
            ],
            'check': {'question': "Why can't Alba come on Saturday?", 'options': ['She is working', 'She has a Catalan class', 'She does not like football'], 'answer': 1},
        },
        {
            'id': 'd3', 'title': 'Cursos a la universitat',
            'setting': 'Marta tells Alba about the sports courses at the university campus.',
            'translations': [
                "Alba, at the university there are sports courses. They are very cheap.",
                "Oh yes? What courses are there?",
                "Swimming, yoga and tennis. I train at the campus pool every Tuesday.",
                "What a good idea! I'm signing up today. Where is the secretary's office?",
                "Look, it's in the new building. Ask for information there.",
                "Perfect. And on Tuesday we'll meet at the pool?",
                "Of course! Bring a towel.",
            ],
            'check': {'question': 'Where should Alba ask for information?', 'options': ['At the pool', 'At the library', "At the secretary's office"], 'answer': 2},
        },
    ],
    'vocabulary': [
        {'ca': 'el temps lliure', 'en': 'free time', 'example': 'Al temps lliure llegeixo.'},
        {'ca': "l'afició", 'en': 'hobby', 'example': "La meva afició és nedar."},
        {'ca': "l'esport", 'en': 'sport', 'example': "M'agrada l'esport."},
        {'ca': 'el futbol', 'en': 'football', 'example': 'Jugo a futbol cada dissabte.'},
        {'ca': 'el partit', 'en': 'match, game', 'example': 'Dissabte hi ha partit.'},
        {'ca': 'nedar', 'en': 'to swim', 'example': "M'agrada nedar."},
        {'ca': 'córrer', 'en': 'to run', 'example': 'Corro pel parc.'},
        {'ca': 'jugar', 'en': 'to play', 'example': 'Juguem a futbol al parc.'},
        {'ca': 'llegir', 'en': 'to read', 'example': "M'agrada llegir."},
        {'ca': 'la piscina', 'en': 'swimming pool', 'example': "La piscina és a l'edifici nou."},
        {'ca': 'la universitat', 'en': 'university', 'example': 'A la universitat hi ha cursos.'},
        {'ca': 'el campus', 'en': 'campus', 'example': 'El campus és gran.'},
        {'ca': 'el curs', 'en': 'course', 'example': 'El curs de natació és barat.'},
        {'ca': 'la facultat', 'en': 'faculty, department', 'example': 'La facultat és al costat del metro.'},
        {'ca': 'la biblioteca', 'en': 'library', 'example': 'Llegeixo a la biblioteca.'},
        {'ca': 'la secretaria', 'en': "administrative office", 'example': 'La secretaria és a l\'edifici nou.'},
        {'ca': 'apuntar-se', 'en': 'to sign up', 'example': "M'apunto al curs de ioga."},
    ],
    'vocabularyExtras': [
        {
            'type': 'phrases', 'title': 'Conversation tools',
            'intro': ['Phrases for inviting, refusing and suggesting, plus two tools for explaining yourself. Click a phrase to hear it. {{ca|Em sap greu}} and {{ca|Què et sembla?}} contain small pronouns that the grammar section explains.'],
            'items': [
                {'ca': 'Vols venir amb nosaltres?', 'en': 'Do you want to come with us?'},
                {'ca': 'Gràcies, però no puc.', 'en': "Thanks, but I can't."},
                {'ca': 'Em sap greu.', 'en': "I'm sorry."},
                {'ca': 'Què et sembla?', 'en': 'What do you think?'},
                {'ca': 'Vull dir...', 'en': 'I mean... (correcting yourself)'},
                {'ca': 'És a dir...', 'en': 'That is... (saying it another way)'},
            ],
        },
    ],
    'pronunciation': {'blocks': [
        {
            'type': 'table', 'id': 'stress', 'title': 'Where is the stress?',
            'intro': [
                'Every Catalan word of two or more syllables has one stressed syllable, which is longer and clearer than the others. In the table it is written in capitals. Unstressed vowels are short and weak, which gives Catalan its rhythm. Say each word and make the capital syllable the strongest.',
            ],
            'prompt': 'Click a row to hear that word, or play them all:',
            'audioLabel': 'Sport and university words with their stress, spoken',
            'caption': 'Word stress', 'columns': ['Word', 'Stress', 'Meaning'],
            'items': [
                ['esport', 'es-PORT', 'sport'], ['futbol', 'fut-BOL', 'football'],
                ['natació', 'na-ta-CIÓ', 'swimming'], ['universitat', 'u-ni-ver-si-TAT', 'university'],
                ['ioga', 'IO-ga', 'yoga'], ['tennis', 'TEN-nis', 'tennis'],
                ['campus', 'CAM-pus', 'campus'], ['biblioteca', 'bi-bli-o-TE-ca', 'library'],
            ],
            'say': ['esport', 'futbol', 'natació', 'universitat', 'ioga', 'tennis', 'campus', 'biblioteca'],
        },
        {
            'type': 'list', 'id': 'rhythm', 'title': 'Sentence rhythm',
            'intro': ['In a sentence, the important words carry the stress and small words such as {{ca|em}}, {{ca|et}}, {{ca|a}} and {{ca|i}} are squeezed in front of them. Try to say each phrase as one smooth group, with only the capital syllable strong.'],
            'prompt': 'Click a phrase to hear it, or play them all:',
            'audioLabel': 'Short phrases for sentence rhythm, spoken',
            'items': [
                ["M'agrada nedar", "m'a-GRA-da ne-DAR: two strong beats"],
                ['Vine amb nosaltres', 'VI-ne amb no-SAL-tres'],
                ['Gràcies però no puc', 'GRÀ-ci-es pe-RÒ no PUC'],
                ['Em sap greu', 'em sap GREU: em is very light'],
                ['Quina llàstima', 'QUI-na LLÀS-ti-ma'],
                ['A quina hora', 'a QUI-na O-ra: a is almost silent'],
                ['Porta aigua', 'POR-ta AI-gua: the two words run together'],
                ['Esclar que sí', 'es-CLAR que SÍ'],
            ],
            'say': ["M'agrada nedar", 'Vine amb nosaltres', 'Gràcies però no puc', 'Em sap greu', 'Quina llàstima', 'A quina hora', 'Porta aigua', 'Esclar que sí'],
        },
    ]},
    'grammar': {'blocks': [
        {'type': 'h3', 'text': 'Reflexive verbs'},
        {'type': 'p', 'text': "Some verbs have a small extra pronoun that points back to the person doing the action. They are called reflexive verbs. You have already met one: {{ca|em dic}} (literally 'I call myself'). In this unit: {{ca|m'apunto}} (I sign up), {{ca|m'entreno}} (I train), {{ca|ens trobem}} (we meet). The pronoun goes before the verb, and each person has its own."},
        {
            'type': 'grammar-table', 'caption': 'Present tense of llevar-se (to get up)', 'columns': ['Pronoun', 'Meaning', 'Verb'],
            'rows': [
                ['jo', 'I', 'em llevo'], ['tu', 'you (informal, one person)', 'et lleves'], ['ell / ella', 'he / she', 'es lleva'],
                ['nosaltres', 'we', 'ens llevem'], ['vosaltres', 'you (plural)', 'us lleveu'], ['ells / elles', 'they', 'es lleven'],
            ],
            'langCols': [0, 2], 'boldCols': [2],
        },
        {'type': 'p', 'text': "Before a vowel or {{ca|h}}, {{ca|em}} and {{ca|et}} lose their vowel and take an apostrophe: {{ca|m'apunto}}, {{ca|t'apuntes}}, {{ca|m'entreno}}. The rest of the verb is the ordinary present you already know."},
        {'type': 'h3', 'text': 'First look: em, et, li'},
        {'type': 'p', 'text': "The same little words also work as indirect-object pronouns, meaning 'to me', 'to you', 'to him or her'. You will see them in {{ca|m'agrada nedar}} (swimming is pleasing to me, so: I like swimming), {{ca|què t'agrada?}} and {{ca|em sap greu}} (it is sad to me, so: I'm sorry). For now, copy these as whole phrases. With a plural thing, the verb becomes {{ca|agraden}}: {{ca|M'agraden els esports.}} To stress the person, add {{ca|a mi}} or {{ca|a tu}}: {{ca|A mi m'agrada el futbol.}}"},
        {
            'type': 'grammar-table', 'caption': 'Indirect-object pronouns', 'columns': ['Pronoun', 'Meaning', 'Example'],
            'rows': [
                ['em', 'to me', "M'agrada nedar."], ['et', 'to you', "T'agrada el futbol?"], ['li', 'to him, to her', "Li agrada llegir."],
                ['ens', 'to us', "Ens agrada el campus."], ['us', 'to you (plural)', "Us agrada el curs?"], ['els', 'to them', "Els agrada el partit."],
            ],
            'langCols': [0, 2], 'boldCols': [0],
        },
        {'type': 'h3', 'text': 'The imperative (tu)'},
        {'type': 'p', 'text': "Use the imperative to invite, suggest and give instructions to someone you call {{ca|tu}}. For verbs ending in {{ca|-ar}}, the {{ca|tu}} command is the same as the {{ca|ell / ella}} form of the present. A few common verbs are irregular, so copy them."},
        {
            'type': 'grammar-table', 'caption': 'Imperative, tu form', 'columns': ['Verb', 'Command', 'Example'],
            'rows': [
                ['mirar', 'mira', "Mira, és a l'edifici nou."], ['portar', 'porta', 'Porta aigua!'], ['demanar', 'demana', 'Demana informació.'],
                ['fer', 'fes', 'Fes el curs de natació!'], ['venir', 'vine', 'Vine amb nosaltres!'], ['anar', 'ves', 'Ves a la secretaria.'],
            ],
            'langCols': [0, 1, 2], 'boldCols': [1],
        },
        {'type': 'p', 'text': "Commands are friendly when you add a smile and a {{ca|si us plau}}. The negative command ({{ca|don't}}) uses a different form, which you will meet later."},
    ]},
    'exercises': [
        {'id': 'e1', 'type': 'choice', 'prompt': 'Complete: Jo ___ a les set. (llevar-se)', 'options': ['em llevo', 'et lleves', 'es lleva'], 'answer': 0, 'explain': 'Jo goes with em: em llevo.'},
        {'id': 'e2', 'type': 'gap', 'prompt': 'Complete: El Jordi es ___ d\'hora. (llevar-se)', 'answers': ['lleva'], 'explain': 'Ell goes with es lleva.'},
        {'id': 'e3', 'type': 'choice', 'prompt': 'How do you say "I like swimming"?', 'options': ['Jo agrada nedar', "M'agrada nedar", 'Em agradar nedar'], 'answer': 1, 'explain': "M'agrada nedar: the pronoun em becomes m' before a vowel."},
        {
            'id': 'e4', 'type': 'match', 'prompt': 'Match each meaning with the right pronoun.',
            'pairs': [['to me', 'em'], ['to you', 'et'], ['to him or her', 'li'], ['to us', 'ens'], ['to you (plural)', 'us'], ['to them', 'els']],
        },
        {'id': 'e5', 'type': 'choice', 'prompt': '___ amb nosaltres! (venir, command to tu)', 'options': ['Vens', 'Ve', 'Vine'], 'answer': 2, 'explain': 'The command is vine. Vens and ve are present tense forms.'},
        {'id': 'e6', 'type': 'gap', 'prompt': 'Give the command: ___ aigua! (portar, tu)', 'answers': ['Porta', 'porta'], 'explain': 'For -ar verbs, the command is the ell form: porta.'},
        {
            'id': 'e7', 'type': 'match', 'prompt': 'Match each verb with its tu command.',
            'pairs': [['mirar', 'mira'], ['portar', 'porta'], ['fer', 'fes'], ['venir', 'vine']],
        },
        {'id': 'e8', 'type': 'choice', 'prompt': 'Jordi invites you to a football game but you cannot come. What do you say?', 'options': ['Quina bona idea!', "Gràcies, però no puc. Em sap greu.", 'Vine amb nosaltres!'], 'answer': 1, 'explain': "Gràcies, però no puc is a polite refusal, and Em sap greu says you are sorry."},
        {'id': 'e9', 'type': 'choice', 'prompt': 'Complete: Nosaltres ___ trobem a la piscina.', 'options': ['em', 'ens', 'us'], 'answer': 1, 'explain': 'Nosaltres goes with ens: ens trobem.'},
        {'id': 'e10', 'type': 'choice', 'audio': 'unit10-d2.mp3', 'prompt': 'Listen to Dialogue 2 again. What does Jordi ask Alba to bring?', 'options': ['A ball', 'Lunch', 'Water'], 'answer': 2, 'explain': 'Jordi says: Porta aigua!'},
    ],
    'culture': {
        'title': 'Universities, castells and football',
        'paragraphs': [
            "Barcelona has several universities, public and private. The {{ca|Universitat de Barcelona}} has its roots in the fifteenth century, and other well-known ones are the {{ca|Universitat Pompeu Fabra}}, the {{ca|Universitat Politècnica de Catalunya}} and the {{ca|Universitat Autònoma de Barcelona}}, whose campus is outside the city at Bellaterra. Teaching is mainly in Catalan and Spanish, and some courses are in English. Many universities also offer Catalan courses and sports services, so it is worth asking at the {{ca|secretaria}} what is open to you.",
            "{{ca|Els castells}} are human towers, a tradition that grew in the area around Valls, in the province of Tarragona, and is now found across Catalonia. Each group, called a {{ca|colla}}, builds towers of people standing on one another's shoulders. A wide crowd at the bottom, the {{ca|pinya}}, holds the structure steady, and a child, the {{ca|enxaneta}}, climbs to the top and raises a hand to show the tower is complete. UNESCO added the {{ca|castells}} to its list of intangible cultural heritage in 2010. You can watch them at many local festivals, and some colles accept beginners.",
            "Football is the most popular spectator sport in the city. FC Barcelona and RCD Espanyol are the two best-known local clubs, and the Barça motto is {{ca|Més que un club}}. {{ca|Esport}} is also part of daily life in other ways: people run along the beach, swim in municipal pools, cycle, and walk in the hills around the city.",
        ],
        'imageAlt': 'Alba, Marta and Jordi watch a colla build a human tower in a sunlit square in Barcelona while a small child climbs towards the top.',
    },
    'imageScene': "A sunny Saturday morning in a lively square in Gràcia, Barcelona. A colla of castellers in matching white shirts and black sashes is building a human tower, with a dense crowd packed at the base and a small child in a helmet climbing near the top. In the foreground Alba, Marta and Jordi stand among the spectators: Alba holds her hand over her mouth in amazement, Marta points up and explains something, and Jordi cheers with a paper cup of coffee in his hand. Balconies with plants and hanging laundry frame the square. No legible text is needed.",
    'reviewNotes': [
        "Reflexive paradigm llevar-se: em llevo, et lleves, es lleva, ens llevem, us lleveu, es lleven. Central Catalan uses -o for 1st person; check llevar-se is the right choice for 'get up' (also llevar-se vs aixecar-se).",
        "Imperative of -ar verbs equals the 3rd-person singular present (mira, porta, demana); irregular fes, vine, ves. Check that 'ves' is the right tu command of anar and that 'Ves a la secretaria' is natural.",
        "'M'agrada', 'Em sap greu', 'Què et sembla?' are presented as indirect-object pronouns (intro only). Check the explanation 'it is sad to me' for em sap greu is acceptable for beginners.",
        "'Jugar a futbol' (without article) in d2 and 'a futbol' in the vocabulary example; also 'al futbol' in 'M'agrada el futbol'. Check the usage is consistent and standard.",
        "'jo prefereixo nedar', 'Esclar!', 'Quina llàstima', 'Quina energia!', 'Porta la tovallola' for naturalness.",
        "'cursos d'esport. Són molt barats': 'barats' agreement with 'cursos'. The campus facilities and 'l'edifici nou' are invented story details.",
        "IPA is not used in this unit; the stress notation (capitals) for 'biblioteca bi-bli-o-TE-ca', 'natació', 'universitat' should be verified. Check that the TTS reads the short phrases in the rhythm list without internal pauses.",
        "Culture: Universitat de Barcelona 'roots in the fifteenth century' (founded 1450); castells UNESCO listing in 2010; origin around Valls (Tarragona); roles pinya and enxaneta; 'some colles accept beginners'; Barça motto 'Més que un club'; UAB campus at Bellaterra; teaching languages at universities (Catalan, Spanish, some English).",
        "The sentence 'Commands are friendly when you add a smile and a si us plau': 'si us plau' is formal-neutral but used with tu; confirm.",
    ],
}

if __name__ == '__main__':
    build(UNIT, DIALOGUES)
