#!/usr/bin/env python3
"""Unit 3: On vius? Finding a flat in Gràcia.  Run: python3 tools/units/unit03.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from unitlib import build

DIALOGUES = {
    'd1': [
        ('Alba', "Jordi, on vius?"),
        ('Jordi', "Visc a Gràcia, al carrer de Verdi."),
        ('Alba', "Gràcia està lluny d'aquí?"),
        ('Jordi', "No, està a prop. Hi ha una estació de metro al costat de casa."),
        ('Alba', "Jo busco un pis. Hi ha pisos a Gràcia?"),
        ('Jordi', "Sí, i hi ha moltes places i molts bars."),
        ('Alba', "Genial!"),
    ],
    'd2': [
        ('Marta', "Aquest és el pis. Hi ha dues habitacions, una cuina i un menjador."),
        ('Alba', "Hi ha un bany?"),
        ('Marta', "Sí, el bany està al costat de la cuina."),
        ('Alba', "I hi ha balcó?"),
        ('Marta', "Sí, el balcó està davant del menjador. Hi ha una taula i dues cadires."),
        ('Alba', "Hi ha llit?"),
        ('Marta', "Sí, hi ha un llit i un armari a cada habitació."),
        ('Alba', "Quin pis tan bonic!"),
    ],
    'd3': [
        ('Marta', "Alba, ja tens pis?"),
        ('Alba', "Sí! Ara visc a Gràcia, al carrer de Torrijos."),
        ('Marta', "Quin número?"),
        ('Alba', "El número quaranta-set."),
        ('Jordi', "Quina sort! Jo visc al número vint-i-tres del carrer de Verdi."),
        ('Marta', "Esteu a prop!"),
        ('Alba', "Genial! Hi ha un supermercat per aquí?"),
        ('Jordi', "Sí, hi ha un supermercat al costat de la plaça."),
    ],
}

_UNITS = ['', 'u', 'dos', 'tres', 'quatre', 'cinc', 'sis', 'set', 'vuit', 'nou']
_TENS = {30: 'trenta', 40: 'quaranta', 50: 'cinquanta', 60: 'seixanta', 70: 'setanta', 80: 'vuitanta', 90: 'noranta'}


def _num(n):
    if n == 100:
        return 'cent'
    if n < 30:
        return 'vint' + ('-i-' + _UNITS[n - 20] if n > 20 else '')
    t = n - n % 10
    return _TENS[t] + ('-' + _UNITS[n % 10] if n % 10 else '')


NUMBERS = [(str(n), _num(n)) for n in range(21, 101)]

UNIT = {
    'number': 3,
    'slug': 'unit-03',
    'title': 'On vius? Finding a flat in Gràcia',
    'week': 'Week 3',
    'goal': 'Describe places and talk about your home and address.',
    'objectives': [
        'Ask and say where someone lives',
        'Say where things and places are with estar',
        'Say what there is in a place with hi ha',
        'Use prepositions of place: davant de, al costat de, a prop de and more',
        'Count from 21 to 100 and give a street number',
    ],
    'minutes': {'dialogues': 15, 'vocabulary': 10, 'pronunciation': 8, 'grammar': 12, 'exercises': 12, 'culture': 3},
    'story': "Alba is still staying in a temporary room, so she needs a flat. Jordi tells her about his neighbourhood, Gràcia, Marta shows her a flat that is free, and Alba soon has an address of her own.",
    'dialogues': [
        {
            'id': 'd1', 'title': 'On vius?',
            'setting': 'Alba asks Jordi about his neighbourhood on the way back from lunch. Learn as set phrases (explained later): {{ca|vius}} and {{ca|visc}} (from viure, to live) and {{ca|busco}} (I am looking for).',
            'translations': [
                "Jordi, where do you live?",
                "I live in Gràcia, on Verdi Street.",
                "Is Gràcia far from here?",
                "No, it's near. There's a metro station next to my home.",
                "I'm looking for a flat. Are there flats in Gràcia?",
                "Yes, and there are lots of squares and lots of bars.",
                "Great!",
            ],
            'check': {'question': 'Where does Jordi live?', 'options': ['In Girona', 'In Gràcia', 'In Poblenou'], 'answer': 1},
        },
        {
            'id': 'd2', 'title': 'Aquest és el pis',
            'setting': "Marta shows Alba a flat that is free in Gràcia. Learn as set phrases (explained later): {{ca|Quin pis tan bonic!}} (What a pretty flat!).",
            'translations': [
                "This is the flat. There are two bedrooms, a kitchen and a living room.",
                "Is there a bathroom?",
                "Yes, the bathroom is next to the kitchen.",
                "And is there a balcony?",
                "Yes, the balcony is in front of the living room. There's a table and two chairs.",
                "Is there a bed?",
                "Yes, there's a bed and a wardrobe in each bedroom.",
                "What a pretty flat!",
            ],
            'check': {'question': 'Where is the balcony?', 'options': ['Next to the kitchen', 'In front of the living room', 'In the bedroom'], 'answer': 1},
        },
        {
            'id': 'd3', 'title': "L'adreça",
            'setting': "A few days later, Alba has found a flat. Learn as set phrases (explained later): {{ca|Quina sort!}} (Lucky you! / What luck!) and {{ca|per aquí}} (around here).",
            'translations': [
                "Alba, do you have a flat yet?",
                "Yes! Now I live in Gràcia, on Torrijos Street.",
                "What number?",
                "Number forty-seven.",
                "What luck! I live at number twenty-three on Verdi Street.",
                "You're close to each other!",
                "Great! Is there a supermarket around here?",
                "Yes, there's a supermarket next to the square.",
            ],
            'check': {'question': "What is the number of Alba's new flat?", 'options': ['Twenty-three', 'Forty-seven', 'Seventy-four'], 'answer': 1},
        },
    ],
    'vocabulary': [
        {'ca': 'el pis', 'en': 'flat, apartment', 'example': 'Busco un pis a Gràcia.'},
        {'ca': 'la casa', 'en': 'house, home', 'example': 'Estic a casa.'},
        {'ca': 'el barri', 'en': 'neighbourhood', 'example': 'Hi ha moltes places al barri.'},
        {'ca': 'el carrer', 'en': 'street', 'example': 'Visc al carrer de Verdi.'},
        {'ca': 'la plaça', 'en': 'square', 'example': 'Hi ha un bar a la plaça.'},
        {'ca': 'el número', 'en': 'number', 'example': 'El número és el quaranta-set.'},
        {'ca': "l'adreça", 'en': 'address', 'example': "Quina és l'adreça?"},
        {'ca': "l'habitació", 'en': 'room, bedroom', 'example': 'El pis té dues habitacions.'},
        {'ca': 'la cuina', 'en': 'kitchen', 'example': 'La cuina està al costat del menjador.'},
        {'ca': 'el menjador', 'en': 'living room, dining room', 'example': 'El menjador té un balcó.'},
        {'ca': 'el bany', 'en': 'bathroom', 'example': 'El bany està al costat de la cuina.'},
        {'ca': 'el balcó', 'en': 'balcony', 'example': 'El balcó està davant del menjador.'},
        {'ca': 'la taula', 'en': 'table', 'example': 'Hi ha una taula al menjador.'},
        {'ca': 'la cadira', 'en': 'chair', 'example': 'Hi ha dues cadires.'},
        {'ca': 'el llit', 'en': 'bed', 'example': "Hi ha un llit a l'habitació."},
        {'ca': "l'armari", 'en': 'wardrobe, cupboard', 'example': 'Hi ha un armari a cada habitació.'},
        {'ca': "l'ascensor", 'en': 'lift, elevator', 'example': 'Hi ha un ascensor?'},
        {'ca': 'el veí / la veïna', 'en': 'neighbour', 'example': 'El Jordi i l\'Alba són veïns.'},
    ],
    'vocabularyExtras': [
        {
            'type': 'phrases', 'title': 'Conversation tools',
            'intro': ['Useful when you are looking at flats and the other person talks too fast. Click a phrase to hear it. {{ca|Pots repetir?}} uses {{ca|pots}} from the verb {{ca|poder}} (Unit 6), so learn it as a set phrase (explained later).'],
            'items': [
                {'ca': 'Pots repetir, si us plau?', 'en': 'Can you repeat that, please?'},
                {'ca': 'Més a poc a poc, si us plau.', 'en': 'More slowly, please.'},
                {'ca': 'Què vol dir veí?', 'en': 'What does veí mean? (asking for clarification)'},
                {'ca': 'Vull dir un pis, no una casa.', 'en': 'I mean a flat, not a house. (correcting yourself)'},
                {'ca': 'Un moment, si us plau.', 'en': 'Just a moment, please. (taking time to think)'},
            ],
        },
        {
            'type': 'grid', 'id': 'numbers2', 'title': 'Numbers 21 to 100',
            'intro': [
                'From 21 to 29 Catalan joins {{ca|vint}} to the unit with {{ca|-i-}}: {{ca|vint-i-u}}, {{ca|vint-i-dos}}. From 30 the tens are {{ca|trenta}}, {{ca|quaranta}}, {{ca|cinquanta}}, {{ca|seixanta}}, {{ca|setanta}}, {{ca|vuitanta}}, {{ca|noranta}}, and you add a hyphen and the unit: {{ca|trenta-dos}}, {{ca|quaranta-set}}. The number 100 is {{ca|cent}}. Before a noun, {{ca|u}} becomes {{ca|un}} or {{ca|una}}: {{ca|vint-i-un pisos}}, {{ca|trenta-una cadires}}.',
            ],
            'prompt': 'Click a number to hear it, or play the whole list:',
            'audioLabel': 'Numbers 21 to 100, spoken',
            'ariaLabel': 'Numbers 21 to 100',
            'items': [[d, w] for d, w in NUMBERS],
            'say': [w.replace('-', ' ') for _, w in NUMBERS],
        },
    ],
    'pronunciation': {'blocks': [
        {
            'type': 'table', 'id': 'finalnt', 'title': 'Silent final t',
            'intro': [
                'After {{ca|n}} or {{ca|l}} at the end of a word, the letter {{ca|t}} is usually not pronounced in standard Central Catalan. That is why {{ca|cent}} sounds like "sen" and {{ca|vint}} sounds like "bin". You will need this for the numbers.',
            ],
            'prompt': 'Click a row to hear that word, or play them all:',
            'audioLabel': 'Words with a silent final t, spoken',
            'caption': 'Words with a silent final t', 'columns': ['Pattern', 'Word', 'Meaning'],
            'items': [
                ['nt sounds like n', 'cent', 'a hundred'], ['nt sounds like n', 'vint', 'twenty'],
                ['nt sounds like n', 'pont', 'bridge'], ['nt sounds like n', 'gent', 'people'],
                ['lt sounds like l', 'molt', 'much, very'], ['lt sounds like l', 'alt', 'tall, high'],
            ],
            'say': ['cent', 'vint', 'pont', 'gent', 'molt', 'alt'],
        },
        {
            'type': 'list', 'id': 'silentr', 'title': 'The silent r',
            'intro': ['At the end of many words the letter {{ca|r}} is not pronounced: {{ca|carrer}} sounds like "ka-RREH". The r is silent in most words that end in {{ca|-er}} or {{ca|-or}} and in infinitives. In a few short words it is pronounced, and it comes back in the plural.'],
            'prompt': 'Click a word to hear it, or play them all:',
            'audioLabel': 'Words with a silent or pronounced final r, spoken',
            'items': [
                ['carrer', 'the final r is silent'],
                ['ascensor', 'the final r is silent'],
                ['menjador', 'the final r is silent'],
                ['cambrer', 'the final r is silent'],
                ['carrers', 'in the plural the r is pronounced'],
                ['mar', 'a short word: the r is pronounced'],
                ['per', 'a short word: the r is pronounced'],
            ],
            'say': ['carrer', 'ascensor', 'menjador', 'cambrer', 'carrers', 'mar', 'per'],
        },
        {
            'type': 'list', 'id': 'places', 'title': 'Say the addresses',
            'intro': ['Practise the sounds of this unit with real places in Gràcia. Say each one aloud after the voice.'],
            'prompt': 'Click a place to hear it, or play them all:',
            'audioLabel': 'Places in Gràcia, spoken',
            'items': [
                ['Gràcia', 'stress on the first syllable'],
                ['carrer de Verdi', 'the r in carrer is silent'],
                ['carrer de Torrijos', 'the j sounds like the s in measure'],
                ['plaça del Sol', 'the ç sounds like s'],
                ['plaça de la Vila', 'the v sounds like b'],
                ['número quaranta-set', 'numbers from 30 are written with a hyphen and said as one word'],
            ],
            'say': ['Gràcia', 'carrer de Verdi', 'carrer de Torrijos', 'plaça del Sol', 'plaça de la Vila', 'número quaranta-set'],
        },
    ]},
    'grammar': {'blocks': [
        {'type': 'h3', 'text': 'estar: where something is'},
        {'type': 'p', 'text': 'You already know {{ca|ser}} for who and what someone is, and where they are from. To say where a person, a place or a thing is, use {{ca|estar}}. It is irregular, so learn the six forms as they are.'},
        {
            'type': 'grammar-table', 'caption': 'Present tense of estar', 'columns': ['Pronoun', 'Meaning', 'Verb'],
            'rows': [
                ['jo', 'I', 'estic'], ['tu', 'you (informal, one person)', 'estàs'], ['ell / ella', 'he / she / it', 'està'],
                ['nosaltres', 'we', 'estem'], ['vosaltres', 'you (plural)', 'esteu'], ['ells / elles', 'they', 'estan'],
            ],
            'langCols': [0, 2], 'boldCols': [2],
        },
        {'type': 'p', 'text': 'Examples from the dialogues: {{ca|El bany està al costat de la cuina.}} {{ca|Gràcia està lluny d\'aquí?}} {{ca|Esteu a prop!}} Questions and negatives work as before: {{ca|No estic a casa.}}'},
        {'type': 'h3', 'text': 'hi ha: there is, there are'},
        {'type': 'p', 'text': 'Use {{ca|hi ha}} to say that something exists in a place. It never changes: it means both "there is" and "there are". It is normally used with {{ca|un}}, {{ca|una}}, numbers, or no article.'},
        {
            'type': 'grammar-table', 'caption': 'hi ha', 'columns': ['Use', 'Catalan', 'English'],
            'rows': [
                ['statement, one thing', 'Hi ha un bany.', 'There is a bathroom.'],
                ['statement, several things', 'Hi ha dues cadires.', 'There are two chairs.'],
                ['question', 'Hi ha balcó?', 'Is there a balcony?'],
                ['negative', 'No hi ha ascensor.', 'There is no lift.'],
            ],
            'langCols': [1],
        },
        {'type': 'p', 'text': 'The difference between the two: {{ca|hi ha}} introduces something new ({{ca|Hi ha un bany.}}). {{ca|estar}} says where a known thing is, so it comes with {{ca|el}}, {{ca|la}} or a name ({{ca|El bany està al costat de la cuina.}}).'},
        {'type': 'h3', 'text': 'Prepositions of place'},
        {
            'type': 'grammar-table', 'caption': 'Prepositions of place', 'columns': ['Preposition', 'Meaning', 'Example'],
            'rows': [
                ['a', 'at, in', 'Visc a Gràcia.'],
                ['davant de', 'in front of', 'El balcó està davant del menjador.'],
                ['darrere de', 'behind', 'El bar està darrere de la plaça.'],
                ['al costat de', 'next to', 'El bany està al costat de la cuina.'],
                ['a prop de', 'near', 'Estic a prop de la plaça.'],
                ['lluny de', 'far from', 'Gràcia no està lluny de l\'estudi.'],
                ['entre', 'between', 'El bar està entre la plaça i el carrer.'],
            ],
            'langCols': [0, 2],
        },
        {'type': 'p', 'text': 'The little words {{ca|a}} and {{ca|de}} join with {{ca|el}} and {{ca|els}}. Before {{ca|la}} and {{ca|les}} they stay separate, and before a vowel {{ca|la}} becomes {{ca|l\'}}.'},
        {
            'type': 'grammar-table', 'caption': 'a and de with the article', 'columns': ['Rule', 'With a', 'With de'],
            'rows': [
                ['a/de + el', 'al carrer', 'del menjador'],
                ['a/de + els', 'als bars', 'dels bars'],
                ['a/de + la', 'a la plaça', 'de la cuina'],
                ['a/de + l\'', 'a l\'habitació', 'de l\'habitació'],
            ],
            'langCols': [1, 2],
        },
        {'type': 'p', 'text': 'With a name or without an article nothing changes: {{ca|Visc a Gràcia.}} {{ca|Hi ha una estació de metro al costat de casa.}} To give an address, say the street and then the number: {{ca|al carrer de Verdi, número vint-i-tres}}.'},
    ]},
    'exercises': [
        {'id': 'e1', 'type': 'choice', 'prompt': 'Choose: El bany ___ al costat de la cuina.', 'options': ['hi ha', 'està', 'estàs'], 'answer': 1, 'explain': 'We say where a known thing is with estar: el bany està.'},
        {'id': 'e2', 'type': 'gap', 'prompt': 'Complete: Jo ___ a casa.', 'answers': ['estic'], 'explain': 'Jo estic: I am (at home).'},
        {'id': 'e3', 'type': 'choice', 'prompt': 'Choose: Al menjador ___ una taula i dues cadires.', 'options': ['està', 'estan', 'hi ha'], 'answer': 2, 'explain': 'We introduce new things with hi ha, which does not change.'},
        {'id': 'e4', 'type': 'gap', 'prompt': 'Complete: Tu ___ a prop de la plaça.', 'answers': ['estàs'], 'explain': 'Tu estàs: you are.'},
        {'id': 'e5', 'type': 'choice', 'prompt': 'Choose: El balcó està davant ___ menjador.', 'options': ['de el', 'del', 'de la'], 'answer': 1, 'explain': 'de + el becomes del: davant del menjador.'},
        {'id': 'e6', 'type': 'gap', 'prompt': 'Complete: La cuina està al costat ___ bany.', 'answers': ['del'], 'explain': 'de + el becomes del: al costat del bany.'},
        {
            'id': 'e7', 'type': 'match', 'prompt': 'Match each number with its name.',
            'pairs': [['25', 'vint-i-cinc'], ['40', 'quaranta'], ['58', 'cinquanta-vuit'], ['73', 'setanta-tres'], ['99', 'noranta-nou'], ['100', 'cent']],
        },
        {
            'id': 'e8', 'type': 'match', 'prompt': 'Match each preposition with its meaning.',
            'pairs': [['davant de', 'in front of'], ['darrere de', 'behind'], ['al costat de', 'next to'], ['a prop de', 'near'], ['lluny de', 'far from'], ['entre', 'between']],
        },
        {'id': 'e9', 'type': 'choice', 'prompt': 'How do you say "There are two chairs"?', 'options': ['Estan dues cadires.', 'Hi ha dues cadires.', 'Hi han dues cadires.'], 'answer': 1, 'explain': 'Hi ha never changes, even with a plural: hi ha dues cadires.'},
        {'id': 'e10', 'type': 'choice', 'audio': 'unit03-d3.mp3', 'prompt': 'Listen to Dialogue 3 again. At what number does Jordi live on Verdi Street?', 'options': ['Quaranta-set', 'Trenta-tres', 'Vint-i-tres'], 'answer': 2, 'explain': 'Jordi says: Jo visc al número vint-i-tres. Forty-seven is the number of Alba\'s flat.'},
    ],
    'culture': {
        'title': 'Neighbourhoods and barri life',
        'paragraphs': [
            'Barcelona is divided into 10 districts, and these are divided into smaller neighbourhoods called {{ca|barris}}. People often say which {{ca|barri}} they live in before they say the city: Alba works in Poblenou and now lives in Gràcia. Each {{ca|barri}} has its own character, its own squares and often its own local festivals.',
            'Gràcia was a separate town until it joined Barcelona in 1897, and it still feels like a village inside the city. It is known for its small squares, such as {{ca|la plaça del Sol}} and {{ca|la plaça de la Vila}}, with café terraces where neighbours meet. Its Festa Major in August is famous for its decorated streets, and you will hear more about it in Unit 11.',
            'Most people in Barcelona live in a {{ca|pis}}, a flat in an apartment block. An address is written as the street, the number, and then the floor and the door of the flat. When you move, it is common to get to know your neighbours, your nearest shops and your local market, and those small habits are a good way to practise Catalan.',
        ],
        'imageAlt': "Alba, Marta and Jordi look up at a building on a sunny Gràcia square with a café terrace behind.",
    },
    'imageScene': "A sunny morning in Plaça del Sol in the Gràcia district of Barcelona. Jordi, a friendly man in his thirties, points across the square to a tall apartment building with green shutters and small balconies. Alba, a young woman with a backpack and a phone in her hand, looks up at the building with a happy smile. Marta stands next to them holding a small key on a ring. In the background there are café terraces with people drinking coffee and orange juice, and a few children play near a tree. No legible text is needed.",
    'reviewNotes': [
        "Numbers: vint-i-u, trenta-u etc. use the short form u in the grid; confirm this is the preferred IEC form for the list (un/una before a noun). Check the intro examples 'vint-i-un pisos' and 'trenta-una cadires'.",
        "TTS reads the grid numbers with spaces instead of hyphens (vint i u, trenta dos); check it still sounds right.",
        "estar vs ser for location: the grammar teaches estar for location. Catalan also commonly says 'On és el bany?' with ser for fixed places; check the wording of the explanation and that 'Gràcia està lluny d'aquí?' is natural.",
        "Phrases: 'Pots repetir, si us plau?', 'Què vol dir veí?', 'Vull dir un pis, no una casa.' check naturalness.",
        "d1 'Visc a Gràcia, al carrer de Verdi.' and 'Hi ha una estació de metro al costat de casa.' (no article before casa after de). 'Jo busco un pis' (without the article is also fine).",
        "d3 'Quina sort!' and 'per aquí', 'Esteu a prop!' (the two of you live close to each other).",
        "Pronunciation: final nt /n/ (cent, vint, pont, gent) and lt /l/ (molt, alt) are silent t in Central Catalan; check each word. Silent final r in carrer, ascensor, menjador, cambrer; r pronounced in carrers, mar, per. Check 'per' (/pər/ in Central).",
        "Culture: 10 districts in Barcelona, Gràcia annexed in 1897, Plaça del Sol and Plaça de la Vila squares, Festa Major in August; check these facts.",
        "Address format 'street, number, floor, door' is stated without examples; check.",
        "e5 distractors 'de el' / 'de la' and e9 'Hi han' (a common learner mistake) are intended as wrong answers.",
    ],
}

if __name__ == '__main__':
    build(UNIT, DIALOGUES)
