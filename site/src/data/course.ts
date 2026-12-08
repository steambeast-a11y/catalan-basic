// The 12-unit outline shown on the landing page. A unit is "built" only when src/data/unit-NN.json exists.
export interface Outline { n: number; title: string; goal: string }
export const outline: Outline[] = [
  { n: 1, title: 'Hola! First day at the studio', goal: 'Greet people, introduce yourself, say where you are from.' },
  { n: 2, title: 'Qui és qui? Meeting the team', goal: 'Ask about and describe people, jobs and family.' },
  { n: 3, title: 'On vius? Finding a flat in Gràcia', goal: 'Describe places and talk about your home and address.' },
  { n: 4, title: 'Un dia de feina', goal: 'Talk about your routine and tell the time.' },
  { n: 5, title: 'El telèfon i els missatges', goal: 'Make phone calls and arrange a meeting.' },
  { n: 6, title: 'Pel carrer i amb el metro', goal: 'Ask for and give directions; use public transport.' },
  { n: 7, title: 'Anem a fer un vermut', goal: 'Order drinks and tapas; ask and refuse permission.' },
  { n: 8, title: 'Al mercat', goal: 'Shop for food, ask prices and quantities.' },
  { n: 9, title: 'La cervesera artesana', goal: 'Recommend, give opinions, agree and disagree.' },
  { n: 10, title: 'Temps lliure i la universitat', goal: 'Talk about hobbies, invite and suggest.' },
  { n: 11, title: 'La festa major', goal: 'Congratulate people and tell what happened.' },
  { n: 12, title: 'Com ha anat? Looking back, looking ahead', goal: 'Review, retell and say goodbye.' },
];
