# Catalan content audit, 2026-12-09

First-pass machine review (kimi-k3.1-pro + deepseek-v4.1-flash, chosen from a 12-model benchmark). Not a native speaker: every item below still needs a human decision. Nothing in the course has been changed. Produced with `tools/export_for_audit.py` and `language-skills/engine/audit.py`.

## Triage (my reading of the 62 flags)

**Looks right, worth fixing (confirmed against our source where marked ✔)**
- ✔ unit-11 pronunciation: Felicitats note says "second syllable"; stress is on the last (-TATS). Bona Festa Major "MA-jor" should be ma-JOR.
- ✔ unit-05: telèfon note says "first o"; it has one o, the final one.
- ✔ unit-12: "viure (vius), dormir (dormo), voler (vull)": the first is a tu form, the rest are jo forms. Use visc.
- unit-10: imperative of anar is written vés (accent), not ves.
- unit-02: plural rule "add -s" with germà → germans is misleading (germà is irregular).
- unit-09: weak pronoun "always before the verb" is too strong (after infinitives and affirmative imperatives they follow). Say "before a conjugated verb".
- unit-07: poder is followed by an infinitive, not a noun; only voler takes a noun.
- unit-11: "a day of the week has no article" needs "in time expressions" (el dissabte exists).
- unit-05: gloss "can't hear you well" for no t'entenc bé should be "don't understand you well".
- unit-03: "Hi ha un metro al costat de casa" → una estació / parada de metro.
- unit-11: Les sabates són mullades → estan mullades.
- unit-05/12 and unit-08: smaller rule wordings (-re verbs such as escriure; -ig ending; j/g; reduced vowels; "never s+consonant"; x in learned words).
- unit-10: facultat gloss "faculty, department" (department is departament).

**Needs a native decision (real question, not an obvious error)**
- "a Poblenou" (4 uses in units 4 and 6): both models say el Poblenou, so al Poblenou. Common in speech either way.
- v pronounced /b/ in Barcelona (letter name ve, vaig "vahtch"): the course teaches v; Barcelona speech merges v and b. Decide the course's stance and say so.
- Letter names E, O, R vowel quality in unit 1; Poblenou "pu-ble-NOU" (secondary stress?); menjador = living room vs dining room; reunió d'hora vs a primera hora; Tens un consell meu (unit 12) sounds odd; Gira pel segon carrer; parada vs estació for metro.

**Probably false positives, skip**
- "Hi ha dues cadires.." and similar double full stops: an artefact of the exporter, not in the course.
- gener /ʒəˈne/ (closed e is correct); tella (roof tile is correct); Esclar que sí (valid spelling); les nou i cinc (9:05 is correct, the text doesn't call it 9:15); prices without amb (both are used); Que bé! (accepted); sisplau (a preference, not an error).

---

*First-pass review by language models (kimi-k3.1-pro, deepseek-v4.1-flash), 2026-12-09. Not a native speaker. Every suggestion needs a human decision; nothing has been changed.*

- Source: `/tmp/claude-1000/s/071557177961/scratchpad/export`
- Chunks reviewed: 27
- Items flagged: 62 (20 flagged by both models = higher confidence)

## Both models agree (20)

### `unit-01.md` · para 95
> ITEM: V | ve | /ˈve/

- **improve / variant-leak** (kimi-k3.1-pro): "/ˈve/" → **"/ˈbe/"**. In everyday Central Catalan the letter name ve undergoes betacism, so /ˈbe/ is the natural Barcelona pronunciation.
- **error / variant-leak** (deepseek-v4.1-flash): "V | ve | /ˈve/" → **"V | ve | /ˈbe/"**. In Central Catalan, v is pronounced [b], so the letter name 've' is homophone with 'be'.

### `unit-01.md` · para 96
> ITEM: W | ve doble | /ˈve ˈdobːlə/

- **improve / variant-leak** (kimi-k3.1-pro): "/ˈve ˈdobːlə/" → **"/ˈbe ˈdobːlə/"**. The same Central Catalan betacism applies to ve in ve doble.
- **error / variant-leak** (deepseek-v4.1-flash): "W | ve doble | /ˈve ˈdobːlə/" → **"W | ve doble | /ˈbe ˈdobːlə/"**. In Central Catalan, 've doble' is pronounced with [b] for v, i.e. /ˈbe ˈdobːlə/.

### `unit-03.md` · para 8
> Jordi: No, està a prop. Hi ha un metro al costat de casa.  [English gloss: No, it's near. There's a metro station next to my home.]

- **improve / idiom** (kimi-k3.1-pro): "Hi ha un metro al costat de casa." → **"Hi ha una parada de metro al costat de casa."**. Un metro is misleading for “a metro station”; parada de metro is the natural everyday expression.
- **improve / vocabulary** (deepseek-v4.1-flash): "Hi ha un metro al costat de casa." → **"Hi ha una estació de metro al costat de casa."**. In Catalan, "metro" alone normally refers to the metro system or the unit, not a station, so the gloss is better matched by "una estació de metro".

### `unit-03.md` · para 159
> ITEM: número quaranta set | the final t of the number is not heard

- **error / spelling** (kimi-k3.1-pro): "número quaranta set" → **"número quaranta-set"**. Compound numbers such as 47 are written with a hyphen in IEC-standard Catalan.
- **error / spelling** (deepseek-v4.1-flash): "número quaranta set" → **"número quaranta-set"**. Catalan compound numbers from 30 upward are written with a hyphen between the tens and the unit.
- **error / other** (deepseek-v4.1-flash): "the final t of the number is not heard" → **"the final t of the number is heard"**. The final t in set is pronounced; final t is silent after n or l (cent, vint), not after a vowel.

### `unit-04.md` · para 39
> VOCAB treballar = to work. Example: Treballo a Poblenou.

- **improve / grammar** (kimi-k3.1-pro): "Treballo a Poblenou." → **"Treballo al Poblenou."**. In everyday Barcelona Catalan the neighbourhood is normally el Poblenou, so a + el contracts to al.
- **error / grammar** (deepseek-v4.1-flash): "Treballo a Poblenou." → **"Treballo al Poblenou."**. The Barcelona neighborhood is officially el Poblenou and requires the definite article, contracted with a to al.

### `unit-05.md` · para 17
> Alba: Perdona, no t'entenc bé. Pots repetir, si us plau?  [English gloss: Sorry, I can't hear you well. Can you repeat that, please?]

- **improve / register** (kimi-k3.1-pro): "Pots repetir, si us plau?" → **"Pots repetir, sisplau?"**. The exchange with Jordi otherwise uses informal tu, so sisplau is more register-consistent than formal/plural si us plau.
- **error / other** (deepseek-v4.1-flash): "I can't hear you well." → **"I don't understand you well."**. No t'entenc bé means 'I don't understand you well', so the gloss mistranslates entendre as 'hear'.

### `unit-05.md` · para 78
> ITEM: o to u | Poblenou | pu-ble-NOU

- **error / other** (kimi-k3.1-pro): "Poblenou | pu-ble-NOU" → **"Poblenou | PO-ble-NOU"**. Poblenou retains secondary stress on poble, so its first o keeps the o sound and this row should not illustrate o-to-u reduction.
- **error / other** (deepseek-v4.1-flash): "Poblenou | pu-ble-NOU" → **"ordinador | ur-di-na-DOR"**. Poblenou keeps a secondary stress on the first o, pronounced [ɔ], so it does not reduce to u.

### `unit-05.md` · para 84
> ITEM: telèfon | the first o is unstressed, so it sounds like u

- **improve / other** (kimi-k3.1-pro): "the first o is unstressed, so it sounds like u" → **"the final o is unstressed, so it sounds like u"**. Telèfon has only one o, and it is the final o that is unstressed.
- **error / other** (deepseek-v4.1-flash): "the first o is unstressed, so it sounds like u" → **"the final o is unstressed, so it sounds like u"**. Telèfon has no first o; the only o is the final unstressed one.

### `unit-05.md` · para 104
> EXPLANATION (English, with Catalan examples): The endings are close to the -ar verbs: -o for jo (as before), -s for tu, nothing for ell or ella. In -re verbs the nosaltres and vosaltres endings are -em and -eu; in -ir verbs they are -im and -iu. Many -re verbs change a consonant, such as rebo but re

- **error / grammar** (kimi-k3.1-pro): "In -re verbs the nosaltres and vosaltres endings are -em and -eu; in -ir verbs they are -im and -iu." → **"In rebre the nosaltres and vosaltres endings are -em and -eu; in obrir they are -im and -iu, and escriure below also has -im and -iu."**. Escriure ends in -re but has escrivim and escriviu, so the general rule as written contradicts the following table.
- **improve / spelling** (kimi-k3.1-pro): "the b becomes p at the end of a word" → **"the b is written p in reps and rep"**. In reps the p comes before final -s, so the current wording does not accurately describe both forms.
- **improve / grammar** (deepseek-v4.1-flash): "the b becomes p at the end of a word" → **"the b becomes p before a consonant or at the end of a word"**. In reps the b devoices before s, not word-finally.

### `unit-06.md` · para 111
> EXPLANATION (English, with Catalan examples): Before a place, a joins with el: a + el becomes al, as in Vaig al metro. With la and l' nothing changes: Anem a la platja. Vaig a l'estació. Before the name of a city there is no article: Vaig a Poblenou. To say how you travel, use amb (amb el metro, amb

- **error / grammar** (kimi-k3.1-pro): "Before the name of a city there is no article: Vaig a Poblenou." → **"Before most city names there is no article: Vaig a Barcelona."**. Poblenou is a neighbourhood normally called el Poblenou, so it is a misleading example and the absolute city-name rule also needs qualifying.
- **error / grammar** (deepseek-v4.1-flash): "Before the name of a city there is no article: Vaig a Poblenou." → **"Before a city name that does not take an article, there is no article: Vaig a Girona. With el Poblenou, use al: Vaig al Poblenou."**. Poblenou is a neighbourhood that takes the article el, so 'a Poblenou' is wrong, and some city names also take an article.

### `unit-06.md` · para 128
> ROW: de ... a ... | from ... to ... | De Gràcia a Poblenou.

- **improve / grammar** (kimi-k3.1-pro): "De Gràcia a Poblenou." → **"De Gràcia al Poblenou."**. Everyday Central Catalan normally keeps the article in el Poblenou, and a + el contracts to al.
- **error / grammar** (deepseek-v4.1-flash): "De Gràcia a Poblenou." → **"De Gràcia al Poblenou."**. Poblenou takes the article el, so a + el contracts to al.

### `unit-07.md` · para 93
> EXPLANATION (English, with Catalan examples): Two irregular verbs do most of the work in a bar. Use voler (to want) to order and poder (can, may) to ask permission. You met poder in Unit 6; here it is together with voler. Both are followed by a noun or by an infinitive, the -ar, -er or -ir form of a

- **improve / grammar** (kimi-k3.1-pro): "Both are followed by a noun or by an infinitive, the -ar, -er or -ir form of a verb that does not change." → **"Voler can be followed by a noun or an infinitive; in this use poder is followed by an infinitive, the unchanged verb form, usually ending in -ar, -er, -re or -ir."**. Poder does not normally take a noun directly when asking permission, and the list of infinitive endings omits Catalan -re forms such as beure.
- **error / grammar** (deepseek-v4.1-flash): "Both are followed by a noun or by an infinitive, the -ar, -er or -ir form of a verb that does not change." → **"Voler is followed by a noun or an infinitive; poder is followed by an infinitive, the -ar, -er or -ir form of a verb that does not change."**. Poder is not normally followed directly by a noun in this bar-permission pattern; it takes an infinitive (Puc agafar...).

### `unit-08.md` · para 89
> LIST "The ending -ig" (English intro): At the end of a word, ig after a vowel sounds like tx, that is "ch". You already met this in the surname Puig. You will need it for mig (half), as in mig quilo. Its feminine form is mitja. Click a word to hear it, or play them all:

- **error / other** (kimi-k3.1-pro): "At the end of a word, ig after a vowel sounds like tx, that is "ch"." → **"At the end of a word, -ig sounds like tx, that is "ch"."**. The same final -ig pronunciation occurs in mig, so limiting the rule to a preceding vowel is inaccurate.
- **error / other** (deepseek-v4.1-flash): "At the end of a word, ig after a vowel sounds like tx, that is "ch"." → **"In the words below, the ending -ig sounds like tx, that is "ch"."**. The rule does not cover mig, which is in the list, and it overgeneralizes beyond the words where -ig is pronounced [tʃ].

### `unit-08.md` · para 94
> ITEM: vaig | I go: sounds like vahtch

- **error / other** (kimi-k3.1-pro): "vaig | I go: sounds like vahtch" → **"vaig | I go: sounds like bahtch"**. In Central Catalan vaig starts with /b/, so an English-style respelling beginning with v is misleading.
- **improve / variant-leak** (deepseek-v4.1-flash): "sounds like vahtch" → **"sounds like bahtch"**. In Barcelona Central Catalan, v is pronounced /b/, so vaig sounds like [batʃ], not with English /v/.

### `unit-09.md` · para 93
> EXPLANATION (English, with Catalan examples): Where does it go? Always right before the verb, even in a question or a negative sentence: La recomanes? No la recomano. Les comprem.

- **error / grammar** (kimi-k3.1-pro): "Always right before the verb" → **"In the sentences in this lesson, it goes right before the verb"**. Weak pronouns can also follow infinitives, gerunds and affirmative imperatives, so the placement rule is not universal.
- **improve / grammar** (deepseek-v4.1-flash): "Always right before the verb" → **"In these sentences, right before the verb"**. Catalan object pronouns also attach after infinitives, gerunds and affirmative imperatives, so 'always' is inaccurate.

### `unit-11.md` · para 81
> ITEM: Felicitats | stress on the second syllable: fe-li-ci-TATS

- **error / other** (kimi-k3.1-pro): "stress on the second syllable: fe-li-ci-TATS" → **"stress on the last syllable: fe-li-ci-TATS"**. Felicitats is stressed on its final syllable (-tats), not its second syllable.
- **error / other** (deepseek-v4.1-flash): "stress on the second syllable: fe-li-ci-TATS" → **"stress on the last syllable: fe-li-ci-TATS"**. In felicitats the stress falls on the final syllable, not the second syllable.

### `unit-11.md` · para 86
> ITEM: Bona Festa Major | stress the last word: MA-jor

- **error / other** (kimi-k3.1-pro): "stress the last word: MA-jor" → **"stress the last word: ma-JOR"**. Catalan major is stressed on its final syllable, not on ma.
- **error / other** (deepseek-v4.1-flash): "stress the last word: MA-jor" → **"stress the last word: ma-JOR"**. In major the stress falls on the final syllable, so the uppercase should mark JOR, not MA.

### `unit-11.md` · para 108
> EXPLANATION (English, with Catalan examples): fa plus a time means "ago", and it can go at the start or at the end: Fa dos dies vam anar a la platja. or Vam anar a la platja fa dos dies. A day of the week has no article: dissabte, diumenge.

- **improve / grammar** (kimi-k3.1-pro): "A day of the week has no article: dissabte, diumenge." → **"For a specific day, you can leave out the article: dissabte, diumenge."**. Catalan days of the week can take an article (el dissabte, els diumenges), so the explanation should not present article omission as a universal rule.
- **improve / grammar** (deepseek-v4.1-flash): "A day of the week has no article: dissabte, diumenge." → **"In time expressions, a day of the week has no article: dissabte, diumenge."**. The unqualified rule is misleading because Catalan uses articles with days of the week in other contexts.

### `unit-12.md` · para 43
> VOCAB el consell = advice, a piece of advice. Example: Tens un consell meu.

- **improve / idiom** (kimi-k3.1-pro): "Tens un consell meu." → **"Et dono un consell."**. The current stand-alone example sounds unnatural; this is the everyday way to offer someone a piece of advice.
- **improve / idiom** (deepseek-v4.1-flash): "Tens un consell meu." → **"Tinc un consell per a tu."**. "Tens un consell meu" is an odd collocation; a native would offer advice with "Tinc un consell per a tu".

### `unit-12.md` · para 74
> ITEM: Pots repetir | the stressed syllable is the last one, the rest is quiet

- **error / other** (kimi-k3.1-pro): "Pots repetir | the stressed syllable is the last one, the rest is quiet" → **"Pots repetir | pots has a full stressed vowel; repetir has final stress and reduced e vowels"**. Pots is itself stressed and keeps its full vowel, so the note wrongly implies that everything before the final syllable is weak.
- **improve / other** (deepseek-v4.1-flash): "the stressed syllable is the last one, the rest is quiet" → **"the stressed syllable of repetir is the last one, the rest is quiet"**. "Pots" also carries a stressed vowel, so the note is misleading if applied to the whole phrase.

## One model only (42)

### `unit-01.md` · para 48
> PHRASE Pots repetir, si us plau? = Can you repeat, please?

- **error / grammar** (deepseek-v4.1-flash): "Pots repetir, si us plau?" → **"Ho pots repetir, si us plau?"**. In Catalan, 'repetir' in this sense is transitive and requires the weak pronoun 'ho' for 'it'.

### `unit-01.md` · para 78
> ITEM: E | e | /ˈɛ/

- **error / other** (deepseek-v4.1-flash): "E | e | /ˈɛ/" → **"E | e | /ˈe/"**. The name of the letter E is pronounced with closed e [e] in Central Catalan, not open [ɛ].

### `unit-01.md` · para 88
> ITEM: O | o | /ˈɔ/

- **error / other** (deepseek-v4.1-flash): "O | o | /ˈɔ/" → **"O | o | /ˈo/"**. The name of the letter O is pronounced with closed o [o] in Central Catalan, not open [ɔ].

### `unit-01.md` · para 91
> ITEM: R | erra | /ˈerə/

- **error / other** (deepseek-v4.1-flash): "R | erra | /ˈerə/" → **"R | erra | /ˈɛrə/"**. The letter name 'erra' has open e [ɛ] in Central Catalan.

### `unit-02.md` · para 60
> LIST "Say the names" (English intro): The letters j and g before e or i sound like the s in English "measure": Jordi, Girona. Listen to the names of the team and their families, then say them aloud. Click a name to hear it, or play them all:

- **error / other** (deepseek-v4.1-flash): "The letters j and g before e or i sound like the s in English "measure": Jordi, Girona." → **"The letter j, and the letter g before e or i, sound like the s in English "measure": Jordi, Girona."**. J is pronounced /ʒ/ before any vowel, not only before e or i, as the example Jordi shows.

### `unit-02.md` · para 64
> ITEM: Laia | two syllables: LAI-a

- **improve / other** (deepseek-v4.1-flash): "two syllables: LAI-a" → **"two syllables: LAH-yuh"**. In Central Catalan Laia is [ˈla.jə], with the i as a glide in the second syllable, not a diphthong in the first.

### `unit-02.md` · para 84
> EXPLANATION (English, with Catalan examples): To make a plural, add -s to most nouns (germà becomes germans). A feminine noun that ends in -a changes it to -es (germana becomes germanes). The articles become els and les: els germans, les germanes.

- **error / grammar** (kimi-k3.1-pro): "To make a plural, add -s to most nouns (germà becomes germans)." → **"Most nouns form the plural with -s; germà takes the ending -ans and becomes germans."**. Germà → germans involves more than simply adding -s, so the stated rule is misleading for learners.

### `unit-03.md` · para 14
> Marta: Aquest és el pis. Hi ha dues habitacions, una cuina i un menjador.  [English gloss: This is the flat. There are two bedrooms, a kitchen and a living room.]

- **error / vocabulary** (kimi-k3.1-pro): "un menjador" → **"una sala d'estar"**. Menjador means “dining room”, so sala d'estar is needed to match the gloss's “living room”.

### `unit-03.md` · para 18
> Marta: Sí, el balcó està davant del menjador. Hi ha una taula i dues cadires.  [English gloss: Yes, the balcony is in front of the living room. There's a table and two chairs.]

- **error / consistency** (kimi-k3.1-pro): "davant del menjador" → **"davant de la sala d'estar"**. This keeps the room reference consistent with the intended “living room” in the gloss and comprehension check.

### `unit-03.md` · para 42
> VOCAB el menjador = living room, dining room. Example: El menjador té un balcó.

- **error / vocabulary** (deepseek-v4.1-flash): "el menjador = living room, dining room" → **"el menjador = dining room"**. Menjador means dining room; the living room is la sala (d'estar).

### `unit-03.md` · para 193
> EXPLANATION (English, with Catalan examples): With a name or without an article nothing changes: Visc a Gràcia. Hi ha un metro al costat de casa. To give an address, say the street and then the number: al carrer de Verdi, número vint-i-tres.

- **improve / vocabulary** (deepseek-v4.1-flash): "Hi ha un metro al costat de casa." → **"Hi ha una estació de metro al costat de casa."**. In Catalan, "metro" refers to the transport system, not normally to a station, so "un metro" is ambiguous and better expressed as "una estació de metro".

### `unit-03.md` · para 202
> EXERCISE e9 (choice). Prompt: How do you say "There are two chairs"? Correct: Hi ha dues cadires.. Wrong on purpose: Estan dues cadires.; Hi han dues cadires.. Explanation: Hi ha never changes, even with a plural: hi ha dues cadires.

- **error / other** (kimi-k3.1-pro): "Hi ha dues cadires.." → **"Hi ha dues cadires."**. The correct answer has a duplicated full stop.

### `unit-04.md` · para 8
> Alba: A les quatre! Que bé!  [English gloss: At four! How nice!]

- **error / spelling** (kimi-k3.1-pro): "Que bé!" → **"Què bé!"**. The exclamative què is tonic and must carry a grave accent.

### `unit-04.md` · para 95
> ITEM: gener | /ʒəˈne/ | the first e is weak, the last e is stressed

- **error / other** (kimi-k3.1-pro): "/ʒəˈne/" → **"/ʒəˈnɛ/"**. In standard Central Catalan, gener has stressed open /ɛ/, not closed /e/.

### `unit-04.md` · para 120
> EXPLANATION (English, with Catalan examples): As in Unit 1, the verb ending already shows who is speaking, so you can usually leave out the pronoun: Treballo a Poblenou. Negatives and questions are built as before: No treballo el dissabte. Treballes el dissabte? All the verbs in this unit follow the

- **error / grammar** (deepseek-v4.1-flash): "Treballo a Poblenou." → **"Treballo al Poblenou."**. The Barcelona neighborhood is el Poblenou, so the preposition a must contract with the article to al.

### `unit-04.md` · para 147
> EXERCISE e5 (choice). Prompt: How do you say 'It's two o'clock'? Correct: Són les dues.. Wrong on purpose: És les dues.; És la una.. Explanation: Every hour except one uses Són les: Són les dues.

- **improve / other** (kimi-k3.1-pro): "Són les dues.." → **"Són les dues."**. The correct answer has a duplicated final full stop.

### `unit-04.md` · para 156
> CULTURE (English): Time itself sounds a little different in Catalan. The traditional way to tell time counts quarters towards the next hour, so 9:15 is un quart de deu. You will hear this at the office and in the street, alongside simpler forms such as les nou i cinc.

- **error / vocabulary** (deepseek-v4.1-flash): "les nou i cinc" → **"les nou i quart"**. In Catalan 9:15 is les nou i quart (or les nou i quinze), while les nou i cinc means 9:05.

### `unit-05.md` · para 12
> Alba: Molt bé. Vostè és molt amable. Adéu, bon dia!  [English gloss: Very good. You are very kind. Goodbye, have a good day!]

- **error / idiom** (deepseek-v4.1-flash): "Adéu, bon dia!" → **"Adéu, que tingui un bon dia!"**. In Catalan bon dia is a greeting, not a farewell meaning 'have a good day'; the formal farewell is que tingui un bon dia.

### `unit-05.md` · para 72
> LIST "Unstressed o sounds like u" (English intro): In syllables without stress, Catalan o sounds like u, as in "put". You write telèfon but you say something like "te-LÈ-fun". The stressed syllable is the one that stays clear. Say these phone and office words, copying the unstressed o as a short u. 

- **improve / other** (deepseek-v4.1-flash): "Catalan o sounds like u, as in "put". You write telèfon but you say something like "te-LÈ-fun"." → **"Catalan o sounds like u, as in "boot" (but shorter). You write telèfon but you say something like "te-LÈ-foon"."**. The English vowels in 'put' and 'fun' are not [u] and would mislead learners of the Central Catalan vowel system.

### `unit-05.md` · para 147
> EXERCISE e4 (choice). Prompt: You phone a client you do not know (one person). Which question is polite? Correct: Pot repetir, si us plau?. Wrong on purpose: Pots repetir, si us plau?; Poden repetir, si us plau?. Explanation: With vostè, use the ell form of the verb: pot. Poden is for several people

- **error / other** (kimi-k3.1-pro): "Pot repetir, si us plau?." → **"Pot repetir, si us plau?"**. Remove the stray full stop after the question mark.

### `unit-06.md` · para 23
> Jordi: La línia 4, la groga. Jo també vaig a Poblenou. Anem junts!  [English gloss: Line 4, the yellow one. I'm going to Poblenou too. Let's go together!]

- **improve / grammar** (kimi-k3.1-pro): "Jo també vaig a Poblenou." → **"Jo també vaig al Poblenou."**. For the Barcelona neighbourhood, the usual local form is el Poblenou, so the article is kept after a.

### `unit-06.md` · para 39
> VOCAB la parada = the stop (bus or metro). Example: La parada és a prop.

- **error / vocabulary** (deepseek-v4.1-flash): "the stop (bus or metro)" → **"the stop (bus or tram)"**. In Barcelona, metro stops are called "estacions"; "parada" is used for bus or tram stops, so the gloss wrongly includes metro.

### `unit-06.md` · para 41
> VOCAB l'autobús = the bus. Example: Vaig amb l'autobús.

- **improve / idiom** (kimi-k3.1-pro): "Vaig amb l'autobús." → **"Vaig en autobús."**. For travelling by bus in general, en autobús is natural; amb l'autobús suggests a particular bus or accompanying it.

### `unit-06.md` · para 97
> ITEM: ll /ʎ/ | tella | roof tile

- **error / vocabulary** (deepseek-v4.1-flash): "ll /ʎ/ | tella | roof tile" → **"l /l/ | teula | roof tile"**. The standard Central Catalan word for 'roof tile' is teula, which has a single l, not the digraph ll.

### `unit-06.md` · para 127
> ROW: pel, per la | along, through, by way of | Gira pel segon carrer.

- **improve / idiom** (deepseek-v4.1-flash): "Gira pel segon carrer." → **"Segueix pel segon carrer."**. Girar is used with 'al segon carrer' for turning at or into a street; 'per' is natural here with seguir meaning 'along'.

### `unit-07.md` · para 51
> PHRASE Pots repetir, si us plau? = Can you repeat, please?

- **improve / grammar** (deepseek-v4.1-flash): "Pots repetir, si us plau?" → **"Ho pots repetir, si us plau?"**. In Catalan, 'repetir' normally takes the neuter pronoun 'ho' when asking someone to repeat what they said.

### `unit-07.md` · para 65
> LIST "Consonant clusters" (English intro): Catalan words often have two or three consonants in a row. Say each one smoothly, without adding a vowel between them. The r after another consonant is a quick tap: tres, croqueta. Catalan words never start with s plus a consonant, so a vowel goes in front:

- **improve / other** (deepseek-v4.1-flash): "Catalan words never start with s plus a consonant" → **"Native Catalan words do not start with s plus a consonant"**. The absolute claim is false because Catalan also has loanwords and Latin expressions with initial s + consonant.

### `unit-07.md` · para 74
> LIST "Where is the stress?" (English intro): Most Catalan words follow a simple rule, so no accent is written. Words that end in a vowel, or in -s, -en or -in, are stressed on the second-to-last syllable. Words that end in any other consonant are stressed on the last syllable. When a word breaks the

- **error / spelling** (kimi-k3.1-pro): "Words that end in a vowel, or in -s, -en or -in, are stressed on the second-to-last syllable." → **"Words that end in a vowel, in a vowel followed by -s, or in -en or -in are stressed on the second-to-last syllable."**. The rule concerns vowel + -s, not every final -s: words ending in consonant + -s, such as llavors, are stressed on the last syllable.

### `unit-08.md` · para 19
> Marta: Les taronges són a dos euros cinquanta el quilo.  [English gloss: The oranges are two euros fifty a kilo.]

- **error / grammar** (deepseek-v4.1-flash): "Les taronges són a dos euros cinquanta el quilo." → **"Les taronges són a dos euros amb cinquanta el quilo."**. In Catalan prices, the cent part is conventionally introduced by "amb" (or "i ... cèntims"), not juxtaposed as in Spanish.

### `unit-08.md` · para 21
> Marta: Els tomàquets, un euro vint. L'enciam, un euro trenta. I les taronges, dos euros cinquanta.  [English gloss: The tomatoes, one euro twenty. The lettuce, one euro thirty. And the oranges, two euros fifty.]

- **error / grammar** (deepseek-v4.1-flash): "Els tomàquets, un euro vint. L'enciam, un euro trenta. I les taronges, dos euros cinquanta." → **"Els tomàquets, un euro amb vint. L'enciam, un euro amb trenta. I les taronges, dos euros amb cinquanta."**. Standard Catalan uses "amb" before the cent part in prices, unlike the Spanish-style juxtaposition.

### `unit-08.md` · para 82
> LIST "x and tx" (English intro): At the start of a word and between vowels, the letter x sounds like English "sh". The letters tx together sound like English "ch". At the end of a word x is also "sh", as in peix. In a few learned words, such as taxi, x is pronounced like ks. Click a row to hear that

- **error / other** (deepseek-v4.1-flash): "At the start of a word and between vowels, the letter x sounds like English "sh"." → **"At the start of a word, and between vowels in native words, the letter x sounds like English "sh"; in learned words it can be /ks/ or /gz/."**. The rule is wrong for learned words like examen and exacte, where x is /gz/ or /ks/, not /ʃ/.

### `unit-09.md` · para 22
> Alba: Perquè demà tinc una reunió d'hora.  [English gloss: Because I have an early meeting tomorrow.]

- **error / idiom** (kimi-k3.1-pro): "Perquè demà tinc una reunió d'hora." → **"Perquè demà tinc una reunió ben d'hora."**. Reunió d'hora is unidiomatic because d'hora is an adverb; ben d'hora naturally expresses that the meeting is very early.

### `unit-09.md` · para 96
> EXPLANATION (English, with Catalan examples): Perquè (one word) means "because" and gives a reason: Perquè demà tinc una reunió d'hora.

- **improve / idiom** (kimi-k3.1-pro): "Perquè demà tinc una reunió d'hora." → **"Perquè demà tinc una reunió a primera hora."**. D'hora is adverbial and does not naturally modify reunió; a primera hora is the idiomatic way to describe an early meeting.

### `unit-10.md` · para 43
> VOCAB la facultat = faculty, department. Example: La facultat és al costat del metro.

- **error / vocabulary** (deepseek-v4.1-flash): "la facultat = faculty, department." → **"la facultat = faculty"**. In a university context, "department" is "departament" in Catalan, while "facultat" means faculty or school.

### `unit-10.md` · para 57
> ITEM: natació | na-ta-CIÓ | swimming

- **error / other** (deepseek-v4.1-flash): "na-ta-CIÓ" → **"na-ta-ci-Ó"**. The stress falls only on the final ó and the i is a separate syllable, so the guide should be na-ta-ci-Ó.

### `unit-10.md` · para 71
> ITEM: Esclar que sí | es-CLAR que SÍ

- **error / spelling** (deepseek-v4.1-flash): "Esclar que sí" → **"És clar que sí"**. The standard IEC spelling is two words with an acute accent: és clar.

### `unit-10.md` · para 99
> ROW: anar | ves | Ves a la secretaria.

- **error / spelling** (deepseek-v4.1-flash): "anar | ves | Ves a la secretaria." → **"anar | vés | Vés a la secretaria."**. The IEC imperative of anar (tu) is vés with an acute accent, so both the command and the example need it.

### `unit-10.md` · para 108
> EXERCISE e8 (choice). Prompt: Jordi invites you to a football game but you cannot come. What do you say? Correct: Gràcies, però no puc. Em sap greu.. Wrong on purpose: Quina bona idea!; Vine amb nosaltres!. Explanation: Gràcies, però no puc is a polite refusal, and Em sap greu says you are sorry.

- **error / other** (kimi-k3.1-pro): "Em sap greu.." → **"Em sap greu."**. The duplicated full stop is a punctuation typo.

### `unit-11.md` · para 48
> VOCAB les sabates = the shoes. Example: Les sabates són mullades.

- **error / grammar** (kimi-k3.1-pro): "Les sabates són mullades." → **"Les sabates estan mullades."**. Mullades describes a current state, so natural Catalan uses estar mullat rather than ser mullat.

### `unit-11.md` · para 83
> ITEM: Quina sort | what luck: lively on SOR

- **improve / other** (kimi-k3.1-pro): "what luck: lively on SOR" → **"what luck: lively on SORT"**. The pronunciation guide should mark the whole stressed syllable, sort, including the final t of the standard citation form.

### `unit-12.md` · para 63
> LIST "Reduced vowels: a review" (English intro): In Central Catalan, an unstressed a or e becomes a short, quiet "uh" sound, /ə/. An unstressed o sounds like u. Only the stressed vowel keeps its full sound, so listen for the one syllable that is louder and clearer. The rest of the word is much quiet

- **improve / other** (kimi-k3.1-pro): "Only the stressed vowel keeps its full sound" → **"Stressed vowels keep their full sound, and unstressed i and u also keep their quality"**. Unstressed i and u are not reduced in Central Catalan, so the current wording overgeneralizes vowel reduction.

### `unit-12.md` · para 86
> EXPLANATION (English, with Catalan examples): Other verbs follow the same patterns: viure (vius), dormir (dormo), voler (vull), poder (puc), fer (faig). Use haver de + infinitive for obligation: He de treballar.

- **error / grammar** (deepseek-v4.1-flash): "Other verbs follow the same patterns: viure (vius), dormir (dormo), voler (vull), poder (puc), fer (faig)." → **"Here are the first-person forms of some other common verbs: viure (visc), dormir (dormo), voler (vull), poder (puc), fer (faig)."**. The other examples are first-person singular, so viure should be visc (vius is the tu form), and these verbs do not all share the same conjugation pattern.
