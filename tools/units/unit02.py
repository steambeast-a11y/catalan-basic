#!/usr/bin/env python3
"""Unit 2: Qui és qui? Meeting the team.  Run: python3 tools/units/unit02.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from unitlib import build

DIALOGUES = {
    'd1': [
        ('Jordi', "Alba, tu ets dissenyadora, oi?"),
        ('Alba', "No, jo sóc programadora. I tu? De què treballes?"),
        ('Jordi', "Jo sóc dissenyador."),
        ('Alba', "Ah, dissenyador! I la Marta? Què és?"),
        ('Jordi', "La Marta és la cap de projecte."),
        ('Alba', "Molt bé!"),
    ],
    'd2': [
        ('Jordi', "Alba, tens germans?"),
        ('Alba', "Sí, tinc una germana. Es diu Laia. I tu, Jordi?"),
        ('Jordi', "Jo tinc dos germans, el Pau i el Joan."),
        ('Alba', "I tu, Marta?"),
        ('Marta', "Jo no tinc germans. Sóc filla única."),
    ],
    'd3': [
        ('Marta', "Alba, aquest és el formulari. Primer, com et dius?"),
        ('Alba', "Em dic Alba."),
        ('Marta', "I els cognoms?"),
        ('Alba', "Puig i Serra."),
        ('Marta', "Perfecte. I ets de Girona, oi?"),
        ('Alba', "Sí, sóc de Girona."),
        ('Marta', "Molt bé. Ja està!"),
    ],
}

UNIT = {
    'number': 2,
    'slug': 'unit-02',
    'title': 'Qui és qui? Meeting the team',
    'week': 'Week 2',
    'goal': 'Say what people do, talk about your family, and give your name and surnames on a form.',
    'objectives': [
        'Say and ask what someone does for a living',
        "Use el, la, l' and un, una, and the masculine and feminine forms of job titles",
        'Talk about your family with tenir (to have)',
        'Ask questions with qui, què and com',
        'Give your first name and surnames on a form',
    ],
    'minutes': {'dialogues': 15, 'vocabulary': 10, 'pronunciation': 8, 'grammar': 12, 'exercises': 12, 'culture': 3},
    'story': "It is Alba's second day at the studio. She finds out what everyone does, chats about family at the coffee machine, and fills in her first form with Marta.",
    'dialogues': [
        {
            'id': 'd1', 'title': 'Què és?',
            'setting': 'Alba and Jordi talk about their jobs at the coffee machine.',
            'translations': [
                "Alba, you're a designer, right?",
                "No, I'm a programmer. And you? What do you do?",
                "I'm a designer.",
                "Ah, a designer! And Marta? What is she?",
                "Marta is the project manager.",
                "Great!",
            ],
            'check': {'question': "What is Jordi's job?", 'options': ['Dissenyador', 'Programador', 'Cap de projecte'], 'answer': 0},
        },
        {
            'id': 'd2', 'title': 'Tens germans?',
            'setting': 'During the coffee break the three colleagues talk about their families.',
            'translations': [
                "Alba, do you have brothers or sisters?",
                "Yes, I have a sister. She's called Laia. And you, Jordi?",
                "I have two brothers, Pau and Joan.",
                "And you, Marta?",
                "I don't have any brothers or sisters. I'm an only child.",
            ],
            'check': {'question': 'How many brothers or sisters does Marta have?', 'options': ['None', 'Two', 'One'], 'answer': 0},
        },
        {
            'id': 'd3', 'title': 'El formulari',
            'setting': "Marta helps Alba fill in her first form at the studio.",
            'translations': [
                "Alba, this is the form. First, what's your name?",
                "My name is Alba.",
                "And your surnames?",
                "Puig i Serra.",
                "Perfect. And you're from Girona, right?",
                "Yes, I'm from Girona.",
                "Very good. That's it!",
            ],
            'check': {'question': "What are Alba's surnames?", 'options': ['Puig i Serra', 'Serra i Puig', 'Marta Puig'], 'answer': 0},
        },
    ],
    'vocabulary': [
        {'ca': 'el dissenyador / la dissenyadora', 'en': 'designer', 'example': "El Jordi és dissenyador."},
        {'ca': 'el programador / la programadora', 'en': 'programmer', 'example': "L'Alba és programadora."},
        {'ca': "l'enginyer / l'enginyera", 'en': 'engineer', 'example': 'Ell és enginyer.'},
        {'ca': 'el professor / la professora', 'en': 'teacher, professor', 'example': 'Ella és professora.'},
        {'ca': 'el cambrer / la cambrera', 'en': 'waiter, waitress', 'example': 'Ella és cambrera.'},
        {'ca': "l'estudiant", 'en': 'student (m. or f.)', 'example': 'Sóc estudiant.'},
        {'ca': 'el cap / la cap de projecte', 'en': 'project manager', 'example': 'La Marta és la cap de projecte.'},
        {'ca': "l'oficina", 'en': 'the office', 'example': "Benvinguda a l'oficina!"},
        {'ca': 'la reunió', 'en': 'the meeting', 'example': 'La reunió és a les nou.'},
        {'ca': 'el formulari', 'en': 'the form', 'example': 'Aquest és el formulari.'},
        {'ca': 'el nom', 'en': 'first name', 'example': 'El nom és Alba.'},
        {'ca': 'els cognoms', 'en': 'surnames', 'example': 'Els cognoms són Puig i Serra.'},
        {'ca': 'la família', 'en': 'the family', 'example': 'La família és de Girona.'},
        {'ca': 'el pare / la mare', 'en': 'father / mother', 'example': 'La mare és professora.'},
        {'ca': 'el germà / la germana', 'en': 'brother / sister', 'example': 'La germana és estudiant.'},
        {'ca': 'el fill / la filla', 'en': 'son / daughter', 'example': 'Sóc filla única.'},
        {'ca': "l'ordinador", 'en': 'the computer', 'example': 'Tinc un ordinador.'},
    ],
    'vocabularyExtras': [
        {
            'type': 'phrases', 'title': 'Conversation tools',
            'intro': ['Questions you will use all the time. Click a phrase to hear it. {{ca|De què treballes?}} uses a verb you will learn in Unit 4, so learn it as a set phrase (explained later).'],
            'items': [
                {'ca': 'Com et dius?', 'en': "What's your name?"},
                {'ca': 'Em dic Alba.', 'en': 'My name is Alba.'},
                {'ca': 'Qui és?', 'en': 'Who is it? Who is he or she?'},
                {'ca': 'De què treballes?', 'en': 'What do you do for a living?'},
                {'ca': 'Com es diu?', 'en': "What's he, she or it called?"},
            ],
        },
    ],
    'pronunciation': {'blocks': [
        {
            'type': 'table', 'id': 'eo', 'title': 'Open and closed e and o',
            'intro': [
                'Unit 1 introduced the seven stressed vowels. Now train your ear on the two pairs that are easiest to mix up. When a word has a written accent, {{ca|è}} and {{ca|ò}} mark the open sounds and {{ca|é}} and {{ca|ó}} mark the closed ones. Many words have no written accent, so listen and copy.',
            ],
            'prompt': 'Click a row to hear that word, or play them all:',
            'audioLabel': 'Open and closed e and o in example words, spoken',
            'caption': 'Open and closed e and o', 'columns': ['Sound', 'Word', 'Meaning'],
            'items': [
                ['open e /ɛ/', 'cafè', 'coffee'], ['open e /ɛ/', 'mel', 'honey'],
                ['closed e /e/', 'també', 'also'], ['closed e /e/', 'pera', 'pear'],
                ['open o /ɔ/', 'dona', 'woman'], ['open o /ɔ/', 'cosa', 'thing'],
                ['closed o /o/', 'avió', 'plane'], ['closed o /o/', 'poma', 'apple'],
            ],
            'say': ['cafè', 'mel', 'també', 'pera', 'dona', 'cosa', 'avió', 'poma'],
        },
        {
            'type': 'list', 'id': 'names', 'title': 'Say the names',
            'intro': ['The letter {{ca|j}}, and the letter {{ca|g}} before {{ca|e}} or {{ca|i}}, sound like the {{ca|s}} in English "measure": {{ca|Jordi}}, {{ca|Girona}}. Listen to the names of the team and their families, then say them aloud.'],
            'prompt': 'Click a name to hear it, or play them all:',
            'audioLabel': 'Names from the unit, spoken',
            'items': [
                ['Jordi', 'the j sounds like the s in measure'],
                ['Marta', 'stress on the first syllable'],
                ['Alba', 'stress on the first syllable'],
                ['Laia', 'two syllables: LAI-a'],
                ['Pau', 'one syllable, rhymes with how'],
                ['Joan', 'stress on the second syllable: zhoo-AN'],
                ['Puig', 'the ig at the end sounds like ch, as in pooch'],
                ['Serra', 'the rr is rolled'],
            ],
            'say': ['Jordi', 'Marta', 'Alba', 'Laia', 'Pau', 'Joan', 'Puig', 'Serra'],
        },
    ]},
    'grammar': {'blocks': [
        {'type': 'h3', 'text': "The articles el, la, l' and un, una"},
        {'type': 'p', 'text': 'Every Catalan noun is masculine or feminine, and the word for "the" or "a" matches it.'},
        {
            'type': 'grammar-table', 'caption': 'Articles', 'columns': ['Article', 'Masculine', 'Feminine'],
            'rows': [
                ['the', 'el dissenyador', 'la dissenyadora'],
                ['the, before a vowel', "l'enginyer", "l'enginyera"],
                ['a, an', 'un germà', 'una germana'],
            ],
            'langCols': [1, 2],
        },
        {'type': 'p', 'text': "You met this in Unit 1: Catalan speakers use the article before first names when they talk about someone, {{ca|el Jordi}}, {{ca|la Marta}}, {{ca|l'Alba}}. When you speak to the person, leave it out: {{ca|Hola, Marta!}}"},
        {'type': 'h3', 'text': 'Masculine and feminine job titles'},
        {
            'type': 'grammar-table', 'caption': 'Job titles', 'columns': ['Masculine', 'Feminine', 'Rule'],
            'rows': [
                ['dissenyador', 'dissenyadora', 'add -a'],
                ['programador', 'programadora', 'add -a'],
                ['enginyer', 'enginyera', 'add -a'],
                ['cambrer', 'cambrera', 'add -a'],
                ['estudiant', 'estudiant', 'same form; only the article changes'],
            ],
            'langCols': [0, 1],
        },
        {'type': 'p', 'text': "After {{ca|ser}}, a job usually has no article: {{ca|Sóc programadora.}} To ask about a job, use {{ca|Què és?}}"},
        {'type': 'p', 'text': 'To make a plural, add {{ca|-s}} to most nouns ({{ca|llibre}} becomes {{ca|llibres}}). A few change more: {{ca|germà}} becomes {{ca|germans}}. A feminine noun that ends in {{ca|-a}} changes it to {{ca|-es}} ({{ca|germana}} becomes {{ca|germanes}}). The articles become {{ca|els}} and {{ca|les}}: {{ca|els germans}}, {{ca|les germanes}}.'},
        {'type': 'h3', 'text': 'tenir (to have)'},
        {'type': 'p', 'text': 'Use {{ca|tenir}} to talk about your family and what you have. It is irregular, so learn the six forms as they are.'},
        {
            'type': 'grammar-table', 'caption': 'Present tense of tenir', 'columns': ['Pronoun', 'Meaning', 'Verb'],
            'rows': [
                ['jo', 'I', 'tinc'], ['tu', 'you (informal, one person)', 'tens'], ['ell / ella', 'he / she', 'té'],
                ['nosaltres', 'we', 'tenim'], ['vosaltres', 'you (plural)', 'teniu'], ['ells / elles', 'they', 'tenen'],
            ],
            'langCols': [0, 2], 'boldCols': [2],
        },
        {'type': 'p', 'text': 'Negatives and questions work just like in Unit 1: {{ca|No tinc germans.}} {{ca|Tens germans?}}'},
        {'type': 'h3', 'text': 'Three question words'},
        {'type': 'ol', 'items': [
            '**{{ca|Qui?}}** asks about a person: {{ca|Qui és?}} (Who is it?)',
            '**{{ca|Què?}}** asks about a thing or a job: {{ca|Què és?}} (What is it? What does she do?)',
            "**{{ca|Com?}}** asks how or what something is called: {{ca|Com et dius?}} (What's your name?) You already know {{ca|D'on ets?}} from Unit 1.",
        ]},
    ]},
    'exercises': [
        {'id': 'e1', 'type': 'choice', 'prompt': 'Which is the feminine form of dissenyador?', 'options': ['dissenyadora', 'dissenyador', 'dissenyadore'], 'answer': 0, 'explain': 'Add -a for the feminine: dissenyadora.'},
        {'id': 'e2', 'type': 'choice', 'prompt': 'Choose the article: ___ germana', 'options': ['el', 'la', "l'"], 'answer': 1, 'explain': 'Germana is feminine, so la germana.'},
        {'id': 'e3', 'type': 'choice', 'prompt': 'Choose the article: ___ oficina', 'options': ['el', 'la', "l'"], 'answer': 2, 'explain': "Oficina starts with a vowel, so l'oficina."},
        {'id': 'e4', 'type': 'gap', 'prompt': 'Complete with the feminine form: Ella és ___ . (programador)', 'answers': ['programadora'], 'explain': 'Ella és programadora: add -a.'},
        {'id': 'e5', 'type': 'gap', 'prompt': 'Complete: Jo ___ una germana.', 'answers': ['tinc'], 'explain': 'Jo tinc: I have.'},
        {'id': 'e6', 'type': 'choice', 'prompt': '___ et dius? — Em dic Alba.', 'options': ['Com', 'Qui', 'Què'], 'answer': 0, 'explain': 'Com et dius? asks what your name is.'},
        {'id': 'e7', 'type': 'gap', 'prompt': 'Complete: El Jordi ___ dos germans.', 'answers': ['té'], 'explain': 'Ell té: he has.'},
        {
            'id': 'e8', 'type': 'match', 'prompt': 'Match each pronoun with the right form of tenir.',
            'pairs': [['jo', 'tinc'], ['tu', 'tens'], ['ell', 'té'], ['nosaltres', 'tenim'], ['vosaltres', 'teniu'], ['ells', 'tenen']],
        },
        {
            'id': 'e9', 'type': 'match', 'prompt': 'Match each masculine job title with its feminine form.',
            'pairs': [['dissenyador', 'dissenyadora'], ['enginyer', 'enginyera'], ['cambrer', 'cambrera'], ['professor', 'professora']],
        },
        {'id': 'e10', 'type': 'choice', 'audio': 'unit02-d2.mp3', 'prompt': 'Listen to Dialogue 2 again. How many brothers does Jordi have?', 'options': ['Un germà', 'Dos germans', 'No té germans'], 'answer': 1, 'explain': 'Jordi says: Jo tinc dos germans.'},
    ],
    'culture': {
        'title': 'Names, surnames and official forms',
        'paragraphs': [
            'Many people in Catalonia have two surnames, one from each parent. In Catalan they are traditionally joined with {{ca|i}}, so Alba could be {{ca|Alba Puig i Serra}}. On a form you will see {{ca|Nom}} (first name) and {{ca|Cognoms}} (surnames, always plural).',
            'Official forms in Catalonia are usually available in both Catalan and Spanish. Spanish citizens have a national identity card, the {{ca|DNI}}. People who come from abroad to live in Spain receive an {{ca|NIE}}, an identification number for foreigners, and you will be asked for it on many forms, from a gym membership to a work contract.',
            'In many workplaces, especially creative and technology companies, colleagues use first names and {{ca|tu}} with each other. Job titles come in masculine and feminine forms, so choose the one that matches the person.',
        ],
        'imageAlt': "Alba fills in a form while Marta points to a line and Jordi looks on with a coffee in the studio.",
    },
}

if __name__ == '__main__':
    build(UNIT, DIALOGUES)
