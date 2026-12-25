# Paw Club weekly pins, 4 to 10 Jan 2027 (28 pins, no links)
# Week 5 of the calendar: Winter (indoor games, winter paw care, winter treats, winter cat safety)
# plus January new-puppy season: puppy shot schedule, training basics (leave it, clicker, crate, separation anxiety) and kitten care.
B_TREATS='Homemade Dog Treats'; B_XMAS='Christmas With Pets'; B_TRAIN='Dog Training Tips'
B_NAMES='Dog Names & Cat Names'; B_DIY='DIY Cat Toys & Dog Enrichment'
B_KIT='Kitten Care Tips for New Owners'; B_PUP='Puppy Care Tips for New Owners'; B_SAFE='Pet Safety Checklists & Printables'

P = []
def add(**k): P.append(k)

# ---------- Mon 4 Jan ----------
add(board=B_PUP, keyword='puppy shot schedule', file='puppy-shot-schedule',
 title='Puppy Shot Schedule: A Simple Vaccine Timeline to Ask Your Vet About',
 desc='Puppy shot schedule at a glance: most puppies have core jabs every 2 to 4 weeks from about 6 to 8 weeks old until 16 weeks, then boosters around their first birthday. Rabies timing depends on local law. Every puppy is different, so ask your vet for your plan. Save it for vet day! #puppyshotschedule #puppyvaccines #newpuppy #puppycare #puppytips',
 alt='Puppy shot schedule cheat sheet showing a typical core vaccine timeline from 6 weeks to adult boosters.',
 pin=dict(layout='schedule', category='puppy', art='puppy', title='*Puppy Shot* Schedule', subtitle='A typical timeline to talk through with your vet.',
  rows=[{'age':'6–8','unit':'weeks','points':['*First vet visit* and first core jab','Core: distemper, parvo, hepatitis','Ask about worming and fleas']},
   {'age':'10–12','unit':'weeks','points':['*Second* core jab','Your vet may add leptospirosis']},
   {'age':'14–16','unit':'weeks','points':['*Last* puppy core jab','*Rabies*, as your local law requires','Ask when walks outside are safe']},
   {'age':'12–16','unit':'months','points':['*First boosters*','A full health check and weigh-in']},
   {'age':'Adult','unit':'every year','points':['*Yearly* check-up','Boosters every 1–3 years, as your vet advises','Kennel cough if boarding or daycare']}],
  note='Schedules vary by country, lifestyle and puppy: always follow your vet.'))

add(board=B_TREATS, keyword='kong recipes for puppies', file='frozen-puppy-kong',
 title='Kong Recipes for Puppies: Frozen Kibble and Pumpkin Filling',
 desc='Kong recipes for puppies can be simple: soak their usual kibble, mash it with plain pumpkin, layer it in and freeze. A frozen Kong keeps a teething puppy busy in the crate or at bedtime, and the kibble counts as part of the day’s food. Save it for crate time! #kongrecipesforpuppies #puppykong #frozenkong #puppyenrichment #newpuppy',
 alt='Kong recipes for puppies card: frozen kibble and pumpkin filling with 3 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='bowl', title='*Frozen Puppy* Kong', stepsTitle='How to fill it', subtitle='Uses their own kibble: 3 ingredients, 10 minutes.',
  chips=[['Prep','10 min'],['Freeze','4 hours'],['Fills','2 Kongs']], ingTitle='You need',
  ingredients=[['½','cup puppy kibble, from today’s meals'],['3','tbsp plain pumpkin purée'],['2','tbsp plain yogurt, or warm water']],
  steps=['Soak the kibble in warm water *10 min*','Mash half of it with the pumpkin','Dab pumpkin over the *small hole* first','Fill with kibble and pumpkin, in layers','Seal the top with yogurt; *freeze 4 hours*','Count the kibble in their *daily food*'],
  note='Plain pumpkin only, not pie filling. Stay close the first few times.'))

add(board=B_DIY, keyword='indoor games for dogs', file='indoor-games-for-dogs',
 title='Indoor Games for Dogs: 8 Ways to Burn Energy on Cold Days',
 desc='Indoor games for dogs save the day when it’s icy outside: hide and seek, hallway fetch, tug with rules, a cup game and a cushion course in the living room. Eight easy ideas that tire out busy dogs in 10 minutes. Save it for the next cold day! #indoorgamesfordogs #dogenrichment #dogactivities #winterwithdogs #dogtips',
 alt='Indoor games for dogs cheat sheet with 8 energy-burning games to play at home on cold days.',
 pin=dict(layout='tips', category='diy', art='puppy', title='8 *Indoor Games* for Dogs', subtitle='Too cold to go far? Burn energy in the house.',
  tips=[['Hide and seek','One person holds the dog; the other hides and calls.'],['Hallway fetch','A soft toy, a long hallway and a non-slip rug.'],['Treat stairs','Toss a treat up, then down. Healthy adult dogs only.'],['Tug with rules','Start on “take it”, stop on “drop”.'],['Cup game','A treat under one of 3 cups: which one?'],['Living room course','Cushions to step over, a chair to crawl under.'],['Bubble chase','Pet-safe bubbles to pop and chase.'],['Name the toys','Teach “get Bunny” and “get Ball”, one at a time.']],
  note='Keep games short and stop while your dog still wants more.'))

add(board=B_NAMES, keyword='male dog names', file='male-dog-names',
 title='Male Dog Names: 36 Strong, Short and Snuggly Ideas',
 desc='Male dog names for every kind of boy: strong ones like Atlas and Bruno, short and snappy picks like Finn and Jax, and soft, snuggly names like Teddy and Winston. 36 ideas in one list. Save it for when your new pup comes home! #maledognames #boydognames #dognames #puppynames #newpuppy',
 alt='Male dog names list with 36 strong, short and snuggly ideas in three groups.',
 pin=dict(layout='names', category='names', art='puppy', title='*Male Dog* Names', subtitle='36 strong, short and snuggly ideas.',
  groups=[{'name':'Strong & brave','items':['Atlas','Bruno','Duke','Rocco','Titan','Hank','Axel','Diesel','Moose','Gunner','Tank','Brutus']},
   {'name':'Short & snappy','items':['Finn','Jax','Ted','Rex','Ozzy','Gus','Kip','Ned','Alf','Zed','Bo','Ike']},
   {'name':'Soft & snuggly','items':['Teddy','Milo','Ollie','Benji','Buddy','Charlie','Winston','Archie','Toby','Barney','Rupert','Murphy']}]))

# ---------- Tue 5 Jan ----------
add(board=B_TRAIN, keyword='leave it command', file='leave-it-command',
 title='Leave It Command: Teach It in 8 Easy Steps',
 desc='Leave it command training in 8 small steps: start with a treat in a closed fist, reward your dog for backing off, then build up to the floor, walks and dropped food. A short daily practice that keeps dogs safe. Save it for your next training session! #leaveitcommand #dogtraining #puppytraining #dogtrainingtips #positivetraining',
 alt='Leave it command cheat sheet with 8 steps from a closed fist to real-life practice on walks.',
 pin=dict(layout='tips', category='training', art='puppy', title='Teach Your Dog *Leave It*', subtitle='The cue that stops them grabbing what they shouldn’t.',
  tips=[['Closed fist','Treat in your fist. Wait until they back off.'],['Mark and reward','Say “yes!” and treat from your other hand.'],['Add the cue','Say “leave it” just before you show the fist.'],['Open hand','Treat on a flat palm; close it if they lunge.'],['On the floor','Treat on the floor, your foot ready to cover it.'],['Look at me','Reward a look up at you, not at the treat.'],['On the lead','Walk past a treat on the floor; reward the pass.'],['Real life','Practise near dropped food, socks and toys.']],
  note='Always reward with a treat better than the one they left.'))

add(board=B_TREATS, keyword='winter dog treats', file='gingerbread-dog-biscuits',
 title='Winter Dog Treats: Gingerbread Dog Biscuits (No Nutmeg)',
 desc='Winter dog treats with a cosy smell: these gingerbread dog biscuits use whole wheat flour, a little ground ginger, apple sauce and an egg. No nutmeg, sugar or raisins, so they are made for dogs, not people. Cut out little gingerbread pups and bake for 20 minutes. Save it for a snowy afternoon! #winterdogtreats #gingerbreaddogtreats #homemadedogtreats #dogtreatrecipes #bakingfordogs',
 alt='Winter dog treats recipe card for gingerbread dog biscuits with 4 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Gingerbread* Dog Biscuits', subtitle='A cosy winter bake, made for dogs.',
  chips=[['Prep','15 min'],['Bake','20 min'],['Makes','about 30']], ingTitle='You need',
  ingredients=[['2','cups whole wheat flour'],['½','tsp ground ginger'],['⅓','cup unsweetened apple sauce'],['1','egg, plus 2–3 tbsp water']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mix the flour and ginger in a bowl','Add apple sauce and egg; *knead a dough*','Roll *¼ inch* thick; cut little shapes','Bake *20 min*, until firm and dry','Cool fully; tin for *1 week*'],
  note='No nutmeg, sugar, raisins or xylitol, unlike people gingerbread.'))

add(board=B_DIY, keyword='cat enrichment toys', file='cat-enrichment-toys',
 title='Cat Enrichment Toys: 16 DIY Ideas for Chasing, Hunting and Hiding',
 desc='Cat enrichment toys don’t have to cost anything: a paper ball, kibble in a toilet roll, a box with holes, a blanket fort and a catnip sock. This checklist has 16 DIY ideas for chasing, hunting, hiding and sniffing. Save it and tick off your cat’s favourites! #catenrichmenttoys #catenrichment #diycattoys #indoorcat #cattoys',
 alt='Cat enrichment toys checklist with 16 DIY ideas for chasing, hunting, hiding and senses.',
 pin=dict(layout='checklist', category='diy', art='yarn', title='*Cat Enrichment* Toys', subtitle='16 DIY ideas. Tick the ones your cat loves.',
  groups=[{'name':'Chase','items':['Paper ball','Bottle cap on tiles','Ping-pong ball in the bath','Wand toy, with you only']},
   {'name':'Hunt','items':['Treats in an egg box','Kibble in a toilet roll','Muffin tin and balls','Paper bag, handles cut off']},
   {'name':'Hide & explore','items':['Box with holes cut in','Tunnel of paper bags','Blanket fort','Laundry basket den']},
   {'name':'Senses','items':['Pot of cat grass','Bird feeder by a window','Catnip sock','Old T-shirt that smells of you']}]))

add(board=B_SAFE, keyword='overweight dog', file='overweight-dog-check',
 title='Overweight Dog? The Simple Rib, Waist and Tummy Check',
 desc='Overweight dog or just fluffy? Use your hands: you should feel the ribs easily, see a waist from above and a tummy tuck from the side. This cheat sheet shows healthy signs, signs of extra weight and when a dog may be too thin. Ask your vet before changing food. Save it for the monthly weigh-in! #overweightdog #doghealth #healthydog #dogweight #dogcare',
 alt='Overweight dog check showing healthy shape signs, signs of extra weight and signs a dog may be too thin.',
 pin=dict(layout='safelist', category='dogcare', art='puppy', title='Is My Dog *Overweight*?', subtitle='A 1-minute hands-on check you can do at home.',
  safeTitle='Healthy shape', safe=[{'name':'Ribs easy to feel','tip':'under a thin layer'},{'name':'A waist from above','tip':'just behind the ribs'},{'name':'Tummy tucks up','tip':'seen from the side'},{'name':'Moves easily','tip':'keen on walks and play'},{'name':'Steady weight','tip':'check once a month'}],
  neverTitle='Extra weight', never=[{'name':'Ribs hard to feel','tip':'under a thick layer'},{'name':'No waist','tip':'straight or round from above'},{'name':'Belly hangs low','tip':'no tuck from the side'},{'name':'Pants on short walks','tip':'tires quickly'},{'name':'Fat pads','tip':'at the base of the tail'}],
  carefulTitle='Too thin? Call your vet', careful=[{'name':'Bones show','tip':'ribs and hips easy to see'},{'name':'Weight loss','tip':'with no diet change'},{'name':'Eating less','tip':'or eating but still thin'}],
  note='Before any diet, ask your vet for your dog’s ideal weight.'))

# ---------- Wed 6 Jan ----------
add(board=B_SAFE, keyword='dog paw care', file='winter-dog-paw-care',
 title='Dog Paw Care in Winter: Before, During and After Every Walk',
 desc='Dog paw care in winter is quick: trim the fur between the pads, use a dog-safe balm before you go, keep to snow or grass instead of salt, and wipe and dry every paw when you get home. A before, during and after plan for icy walks. Save it for the cold months! #dogpawcare #winterdogcare #dogpaws #dogwalking #dogcaretips',
 alt='Dog paw care cheat sheet for winter walks with steps before, during and after the walk.',
 pin=dict(layout='schedule', category='safety', art='puppy', title='Winter *Paw Care* for Dogs', subtitle='Salt, ice and dry pads: what to do on every walk.',
  rows=[{'age':'Before','unit':'the walk','points':['*Trim the fur* between the pads','Rub on a dog-safe paw balm','Booties, if your dog accepts them']},
   {'age':'During','unit':'the walk','points':['Walk on *snow or grass*, not salt','Stop if they lift a paw or limp']},
   {'age':'After','unit':'the walk','points':['*Wipe paws* with warm water','Dry well between the toes','Check for cuts and ice balls']},
   {'age':'Weekly','unit':'check','points':['*Look for cracks* or redness','Keep nails short for grip']},
   {'age':'Never','unit':'do this','points':['Let them *lick road salt* or grit','Use human creams or heat on paws']}],
  note='Cracked, bleeding or sore pads? Call your vet.'))

add(board=B_TREATS, keyword='sweet potato dog treats', file='sweet-potato-dog-biscuits',
 title='Sweet Potato Dog Treats: Crunchy 3-Ingredient Biscuits',
 desc='Sweet potato dog treats, the crunchy kind: mash cooked sweet potato with an egg, stir in oat flour, cut out small shapes and bake for 30 minutes. Three ingredients make about 40 biscuits, and they keep well in a tin. Save this recipe for baking day! #sweetpotatodogtreats #homemadedogtreats #dogbiscuits #dogtreatrecipes #healthydogtreats',
 alt='Sweet potato dog treats recipe card for crunchy biscuits with 3 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Sweet Potato* Dog Biscuits', subtitle='3 ingredients, about 40 crunchy bites.',
  chips=[['Prep','15 min'],['Bake','30 min'],['Makes','about 40']], ingTitle='You need',
  ingredients=[['1','cup cooked sweet potato, mashed, no skin'],['2','cups oat flour'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mash the sweet potato with the egg','Stir in the flour to a *soft dough*','Roll *¼ inch* thick; cut small shapes','Bake *30 min*, then cool in the oven','Tin for *1 week*, freezer 3 months'],
  note='Plain sweet potato only: no butter, sugar or spice.'))

add(board=B_KIT, keyword='foster kittens setup', file='foster-kittens-setup',
 title='Foster Kittens Setup: Room Checklist Before They Arrive',
 desc='Foster kittens setup starts with one small, warm, easy-to-clean room: blocked gaps, washable bedding, shallow bowls, a low litter tray and a kitchen scale for weigh-ins. This checklist has 16 things to get ready before the kittens arrive. Follow your rescue’s vet advice. Save it for your first foster! #fosterkittenssetup #fosterkittens #kittencare #kittenfoster #newkitten',
 alt='Foster kittens setup checklist with 16 items for the safe room, food, litter and health.',
 pin=dict(layout='checklist', category='kitten', art='kitten', title='*Foster Kitten* Room Setup', subtitle='16 things to get ready before the kittens arrive.',
  groups=[{'name':'Safe room','items':['Small, warm, easy to clean','Cables and gaps blocked','Washable bedding','Hiding box or carrier']},
   {'name':'Food & water','items':['Food from the rescue','Shallow water bowls','Kitchen scale for weigh-ins','Notebook for meals']},
   {'name':'Litter','items':['Low-sided litter tray','Unscented, non-clumping litter','Scoop and bags','A spare tray']},
   {'name':'Health & play','items':['Rescue vet’s phone number','Wand toy and balls','Kept apart from your pets','Hand soap by the door']}]))

add(board=B_TRAIN, keyword='clicker training', file='clicker-training-basics',
 title='Clicker Training for Dogs: Start in 5 Simple Stages',
 desc='Clicker training for dogs is easy to start: click, then treat, until your dog learns the click means yes. Then click a sit, mark small steps and add a cue once it’s reliable. A simple plan for the first 3 weeks, 5 minutes at a time. Save it for training time! #clickertraining #dogtraining #puppytraining #dogtrainingtips #positivereinforcement',
 alt='Clicker training cheat sheet with 5 stages from charging the clicker to fading it for known cues.',
 pin=dict(layout='schedule', category='training', art='puppy', title='*Clicker Training* Basics', subtitle='From the first click to new tricks, step by step.',
  rows=[{'age':'Day 1','unit':'charge it','points':['*Click, then treat*: 10 times','Twice a day, no cue yet','They learn: click = treat']},
   {'age':'Day 2','unit':'first click','points':['*Click a sit* the moment it happens','Treat within 2 seconds']},
   {'age':'Week 1','unit':'small steps','points':['*Click tiny steps*: look, touch, down','One skill at a time, 5 minutes']},
   {'age':'Week 2','unit':'add a cue','points':['*Add a word* once it’s reliable','Then click, treat, repeat']},
   {'age':'Week 3','unit':'and on','points':['*Fade the clicker* for known cues','Keep it for new tricks']}],
  note='Noise-shy dog? Use a soft clicker or a short word like “yes!”'))

# ---------- Thu 7 Jan ----------
add(board=B_DIY, keyword='bored dog', file='bored-dog-7-day-plan',
 title='Bored Dog? A 7-Day Enrichment Plan, 10 Minutes a Day',
 desc='Bored dog chewing the sofa? Try one 10-minute enrichment idea a day: scatter feeding, a frozen Kong, a muffin tin puzzle, a new trick, a new walk route, hide and seek and a box to shred. A 7-day plan with no shopping needed. Save it for the week ahead! #boreddog #dogenrichment #enrichmentideas #dogactivities #happydog',
 alt='Bored dog 7-day enrichment plan with one 10-minute activity for each day of the week.',
 pin=dict(layout='schedule', category='diy', art='puppy', title='A Week for a *Bored Dog*', subtitle='One 10-minute idea a day, no shopping needed.',
  rows=[{'age':'Mon','unit':'sniff','points':['*Scatter feed* breakfast on the grass','Or across a towel indoors']},
   {'age':'Tue','unit':'chew','points':['*Frozen Kong* or a lick mat','Calm time after a walk']},
   {'age':'Wed','unit':'think','points':['*Muffin tin puzzle*: treats under balls']},
   {'age':'Thu','unit':'learn','points':['*One new trick*: spin, touch or bow']},
   {'age':'Fri','unit':'explore','points':['*A new walk route*, with time to sniff']},
   {'age':'Sat','unit':'play','points':['*Hide and seek* with the family']},
   {'age':'Sun','unit':'shred','points':['*Box shred*: treats in a paper-filled box','Calm cuddles after']}],
  note='Boredom often looks like chewing, barking or digging.'))

add(board=B_TREATS, keyword='chicken jerky for dogs', file='chicken-jerky-for-dogs',
 title='Chicken Jerky for Dogs: Oven-Dried Strips, 1 Ingredient',
 desc='Chicken jerky for dogs needs just one ingredient: slice chicken breast thin, lay it on a rack and dry it in a low oven for 2 to 3 hours until firm right through. No salt, oil or seasoning, and far cheaper than shop-bought jerky. Save this recipe for treat day! #chickenjerkyfordogs #homemadedogtreats #dogjerky #dogtreatrecipes #singleingredient',
 alt='Chicken jerky for dogs recipe card: oven-dried chicken strips with 1 ingredient and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='bowl', title='*Chicken Jerky* for Dogs', stepsTitle='How to make it', subtitle='1 ingredient, a low oven and a little patience.',
  chips=[['Prep','15 min'],['Bake','2–3 hours'],['Makes','1 jar']], ingTitle='You need',
  ingredients=[['2','boneless, skinless chicken breasts'],['✓','That’s all: no salt, oil or seasoning']],
  steps=['Heat oven to *200°F (95°C)*; rack on a tray','Freeze the chicken *1 hour* to slice easily','Trim the fat; slice *⅛ inch* thin','Lay strips on the rack, not touching','Bake *2–3 hours* until dry right through','Fridge *2 weeks*, freezer 3 months'],
  note='Snap one: dry right through. Wash up well after raw chicken.'))

add(board=B_TRAIN, keyword='separation anxiety in dogs', file='separation-anxiety-in-dogs',
 title='Separation Anxiety in Dogs: Signs, What Helps and What to Avoid',
 desc='Separation anxiety in dogs shows up as howling, chewing at doors or accidents when they’re left alone. What helps: tiny practice absences, calm goodbyes, a walk first and a long chew only when you leave. Avoid telling off and long first goodbyes. Ask your vet or a behaviourist if it’s severe. Save it! #separationanxietyindogs #dogtraining #dogbehaviour #anxiousdog #dogtrainingtips',
 alt='Separation anxiety in dogs cheat sheet showing what helps, what to avoid and signs to watch.',
 pin=dict(layout='safelist', category='training', art='puppy', title='Separation *Anxiety* in Dogs', subtitle='Signs to spot, and small steps that help.',
  safeTitle='What helps', safe=[{'name':'Tiny absences','tip':'seconds, then minutes'},{'name':'Calm goodbyes','tip':'and calm hellos'},{'name':'A walk first','tip':'tired dogs settle better'},{'name':'A long chew','tip':'only when you leave'},{'name':'A cosy safe spot','tip':'bed, blanket, your T-shirt'}],
  neverTitle='What to avoid', never=[{'name':'Telling off','tip':'it adds to the fear'},{'name':'Long first goodbyes','tip':'build up slowly'},{'name':'Big fuss at the door','tip':'keep it boring'},{'name':'Hours alone','tip':'before they’re ready'},{'name':'Forcing the crate','tip':'if it causes panic'}],
  carefulTitle='Signs to watch', careful=[{'name':'Howling','tip':'soon after you leave'},{'name':'Chewed doors','tip':'or scratched exits'},{'name':'Accidents','tip':'only when alone'}],
  note='Severe panic or injuries? Ask your vet or a qualified behaviourist.'))

add(board=B_NAMES, keyword='cute names for kittens', file='cute-names-for-kittens',
 title='Cute Names for Kittens: 36 Tiny, Sweet and Silly Ideas',
 desc='Cute names for kittens, from tiny and sweet like Button and Pip, to soft and fluffy like Cloud and Velvet, to silly picks like Purrlock and Meowzart. 36 ideas for your new little one. Save it and say them out loud to find the one! #cutenamesforkittens #kittennames #catnames #newkitten #cutekittens',
 alt='Cute names for kittens list with 36 tiny, fluffy and silly ideas in three groups.',
 pin=dict(layout='names', category='names', art='kitten', title='*Cute Names* for Kittens', subtitle='36 tiny, sweet and silly ideas.',
  groups=[{'name':'Tiny & sweet','items':['Button','Pip','Tink','Dot','Mimi','Poppy','Bitsy','Wren','Pixie','Lulu','Fern','Kit']},
   {'name':'Soft & fluffy','items':['Cloud','Fluff','Velvet','Willow','Snuggles','Feather','Puff','Cotton','Bunny','Misty','Downy','Plush']},
   {'name':'Silly & fun','items':['Purrlock','Meowzart','Catsby','Ziggy','Wobbles','Bonkers','Hiccup','Zoomie','Gizmo','Squeak','Fidget','Rascal']}]))

# ---------- Fri 8 Jan ----------
add(board=B_SAFE, keyword='winter cat safety', file='winter-cat-safety',
 title='Winter Cat Safety: Cosy Habits and Cold-Weather Dangers',
 desc='Winter cat safety in a nutshell: warm beds off the floor, cats indoors on freezing nights, and a tap on the car before you start the engine. Watch out for antifreeze, open fires, space heaters and road salt. Call your vet straight away if you think your cat licked antifreeze. Save it for the cold months! #wintercatsafety #catcare #catsafety #wintercats #indoorcat',
 alt='Winter cat safety cheat sheet with cosy habits, winter dangers and daily checks.',
 pin=dict(layout='safelist', category='safety', art='kitten', title='*Winter* Cat Safety', subtitle='Keep indoor and outdoor cats warm and safe.',
  safeTitle='Keep them cosy', safe=[{'name':'Warm beds','tip':'off the floor, out of draughts'},{'name':'Window perch','tip':'a sunny spot to nap'},{'name':'Indoors at night','tip':'above all in a freeze'},{'name':'Fresh water','tip':'check outdoor bowls for ice'},{'name':'Extra play','tip':'to keep moving indoors'}],
  neverTitle='Winter dangers', never=[{'name':'Antifreeze','tip':'sweet-tasting and deadly'},{'name':'Car engines','tip':'cats curl up there to keep warm'},{'name':'Open fires','tip':'always use a guard'},{'name':'Road salt','tip':'wipe paws after outings'},{'name':'Space heaters','tip':'burns and tip-overs'}],
  carefulTitle='Check every day', careful=[{'name':'Tap the car','tip':'before you start the engine'},{'name':'Paws','tip':'look for cold or cracks'},{'name':'Older cats','tip':'need extra warmth'}],
  note='Antifreeze? Call your vet or ASPCA Poison Control (888) 426-4435.'))

add(board=B_PUP, keyword='dog ear cleaning', file='dog-ear-cleaning',
 title='Dog Ear Cleaning: A Simple Weekly Check and Clean',
 desc='Dog ear cleaning is a quick weekly job: check that the inside is pale pink with no smell, use a vet-approved cleaner and cotton pads (never cotton buds), massage, let your dog shake and wipe. Call your vet for redness, a bad smell or lots of head shaking. Save it for grooming day! #dogearcleaning #doggrooming #dogcare #doghealth #dogcaretips',
 alt='Dog ear cleaning cheat sheet with a weekly check, what to gather, how to clean and when to call the vet.',
 pin=dict(layout='schedule', category='dogcare', art='puppy', title='Dog *Ear Cleaning*, Gently', subtitle='A calm weekly routine. Ask your vet which cleaner to use.',
  rows=[{'age':'Look','unit':'every week','points':['*Pale pink*, clean and no smell','Floppy ears need it most']},
   {'age':'Gather','unit':'first','points':['*Vet-approved* ear cleaner','Cotton pads, never cotton buds','Treats and a towel']},
   {'age':'Clean','unit':'2 minutes','points':['*Fill the ear* as the label says','Massage the base for 20 seconds','Let them shake; wipe the outer ear']},
   {'age':'Dry','unit':'after swims','points':['*Dry the ears* gently with a towel']},
   {'age':'Call','unit':'your vet','points':['*Redness, smell* or dark wax','Head shaking, scratching or pain']}],
  note='Never clean a sore or smelly ear: get it checked first.'))

add(board=B_TREATS, keyword='healthy dog treats', file='baked-apple-chips-for-dogs',
 title='Healthy Dog Treats: Baked Apple Chips, 1 Ingredient',
 desc='Healthy dog treats can be as simple as baked apple chips: slice apples thin, cut out every seed and core, and bake low for 2 hours until crisp. One ingredient, no sugar and a big crunch, great for New Year healthy habits. Save this recipe for your treat jar! #healthydogtreats #applechipsfordogs #homemadedogtreats #dogtreatrecipes #lowfatdogtreats',
 alt='Healthy dog treats recipe card for baked apple chips with 1 ingredient and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='Baked *Apple Chips* for Dogs', subtitle='A crunchy, low-fat treat with 1 ingredient.',
  chips=[['Prep','10 min'],['Bake','2 hours'],['Makes','about 30']], ingTitle='You need',
  ingredients=[['2','apples, any sweet kind'],['✓','That’s all: no sugar or spice']],
  steps=['Heat oven to *225°F (110°C)*; line 2 trays','Wash; *cut out the core and seeds*','Slice *⅛ inch* thin, across the apple','Lay flat in one layer, not touching','Bake *2 hours*, turning halfway','Cool until crisp; tin for *1 week*'],
  note='Never feed the seeds or core. Keep treats small.'))

add(board=B_DIY, keyword='cat wand toy diy', file='diy-cat-wand-toy',
 title='Cat Wand Toy DIY: Make a Teaser in 8 Easy Steps',
 desc='Cat wand toy DIY from things you already have: a wooden dowel, a short strong cord and a bundle of fleece strips tied tight. Make it in 15 minutes, then play like prey and let your cat catch it at the end. Save it for your next craft hour! #catwandtoydiy #diycattoys #homemadecattoys #cattoys #indoorcat',
 alt='Cat wand toy DIY cheat sheet with 8 steps to make a fleece teaser toy and play with it.',
 pin=dict(layout='tips', category='diy', art='yarn', title='DIY Cat *Wand Toy*', subtitle='A stick, fleece strips and 15 minutes.',
  tips=[['Find a stick','A wooden dowel about 2 feet long, sanded.'],['Cut fleece strips','Old fleece or a T-shirt, 1 inch wide.'],['Make a bundle','Five strips, folded in half.'],['Tie it tight','Wrap the middle with a strip; double-knot.'],['Add a cord','Short and strong, about 1 foot long.'],['Fix it to the stick','Tie through a drilled hole, then tape over.'],['Play like prey','Hide it, twitch it, let it “escape”.'],['Let them catch it','End every game with a win and a treat.']],
  note='Play together, then put it away: cords can be swallowed.'))

# ---------- Sat 9 Jan ----------
add(board=B_KIT, keyword='kitten play', file='safe-kitten-play',
 title='Kitten Play: Do’s, Don’ts and Safe Toys for Bite-Free Fun',
 desc='Kitten play shapes how your cat will behave as an adult: use wand toys and kickers so hands are never the toy, keep strings and hair ties away after play, and end laser games on a toy they can catch. Short sessions 2 to 3 times a day. Save it for your new kitten! #kittenplay #kittencare #kittentips #newkitten #cattraining',
 alt='Kitten play cheat sheet with great toys, things to avoid and toys to use with care.',
 pin=dict(layout='safelist', category='kitten', art='kitten', title='Safe *Kitten Play*', subtitle='Fun that teaches gentle paws, not biting hands.',
  safeTitle='Great for play', safe=[{'name':'Wand toys','tip':'keep hands far away'},{'name':'Kicker toys','tip':'for bunny kicks'},{'name':'Paper balls','tip':'to bat and chase'},{'name':'Boxes and tunnels','tip':'to pounce from'},{'name':'Short sessions','tip':'2–3 times a day'}],
  neverTitle='Please don’t', never=[{'name':'Hands as toys','tip':'it teaches biting'},{'name':'String or hair ties','tip':'left out after play'},{'name':'Rough play','tip':'or chasing to scare'},{'name':'Telling off','tip':'just stop the game'},{'name':'Rubber bands','tip':'easy to swallow'}],
  carefulTitle='Okay with care', careful=[{'name':'Laser pointer','tip':'end on a toy they can catch'},{'name':'Feather toys','tip':'with you only'},{'name':'Catnip','tip':'often from 6 months'}],
  note='Bitten? Freeze, go quiet and swap in a toy.'))

add(board=B_TREATS, keyword='tuna dog treats', file='tuna-fudge-dog-treats',
 title='Tuna Dog Treats: Soft 3-Ingredient Tuna Fudge',
 desc='Tuna dog treats with a smell dogs can’t ignore: blend a tin of tuna in water with an egg and oat flour, bake it flat for 20 minutes and cut it into about 100 tiny training bites. Use tuna with no added salt and keep it as an occasional treat. Save this recipe for training week! #tunadogtreats #trainingtreats #homemadedogtreats #dogtreatrecipes #dogtraining',
 alt='Tuna dog treats recipe card for soft tuna fudge with 3 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Tuna Fudge* for Dogs', subtitle='Soft, smelly and perfect for training.',
  chips=[['Prep','5 min'],['Bake','20 min'],['Makes','about 100']], ingTitle='You need',
  ingredients=[['1','tin tuna in water (5 oz), not drained'],['1','egg'],['½','cup oat flour']],
  steps=['Heat oven to *350°F (175°C)*; line an 8-inch tin','Blend the tuna, its water and the egg','Stir in the flour to a *thick batter*','Spread flat; *bake 20 min* until firm','Cool, then cut into *tiny squares*','Fridge *4 days*, freezer 2 months'],
  note='Tuna in water with no added salt, as an occasional treat only.'))

add(board=B_TRAIN, keyword='crate training older dog', file='crate-training-older-dog',
 title='Crate Training Older Dog Guide: 8 Slow, Kind Steps',
 desc='Crate training older dog guide for adult and rescue dogs: go slower, make it cosy and let it be their idea. Leave the door open, feed meals inside and close it for seconds before minutes. Never use the crate as a punishment. Save it for your crate set-up! #cratetrainingolderdog #cratetraining #rescuedog #dogtraining #dogtrainingtips',
 alt='Crate training older dog cheat sheet with 8 slow steps for adult and rescue dogs.',
 pin=dict(layout='tips', category='training', art='puppy', title='Crate Training an *Older Dog*', subtitle='Adult or rescue? Go slower, make it their idea.',
  tips=[['Pick the right size','Room to stand, turn and stretch out.'],['Make it cosy','A soft bed, and a cover over three sides.'],['Door open, always','Let them explore it on their own.'],['Treat trail','Scatter treats near it, then inside.'],['Meals in the crate','Bowl at the back, door still open.'],['Close it briefly','Seconds at first, while you sit nearby.'],['Build up slowly','A minute more each time, with a chew.'],['Never a punishment','A safe den, not a time-out.']],
  note='Panting, drooling or trying to escape? Slow down and ask your vet.'))

add(board=B_NAMES, keyword='food names for pets', file='food-names-for-pets',
 title='Food Names for Pets: 36 Sweet, Savoury and Snack Ideas',
 desc='Food names for pets are always a hit: sweet ones like Cookie and Maple, savoury picks like Nacho and Dumpling, and fruit and veg names like Olive and Kiwi. 36 tasty ideas for puppies and kittens. Save it for naming day! #foodnamesforpets #petnames #puppynames #kittennames #cutepetnames',
 alt='Food names for pets list with 36 sweet, savoury and fruit and veg names for puppies and kittens.',
 pin=dict(layout='names', category='names', art='puppy', title='*Food Names* for Pets', subtitle='36 tasty ideas for puppies and kittens.',
  groups=[{'name':'Sweet treats','items':['Cookie','Muffin','Honey','Maple','Cupcake','Brownie','Toffee','Waffles','Mochi','Sprinkles','Peaches','Fudge']},
   {'name':'Savoury bites','items':['Nacho','Pickles','Dumpling','Meatball','Bagel','Pretzel','Tater','Noodle','Biscuit','Gnocchi','Sushi','Taco']},
   {'name':'Fruit & veg','items':['Olive','Kiwi','Mango','Bean','Pea','Fig','Radish','Basil','Plum','Sprout','Berry','Pumpkin']}],
  note='Just names: not all of these foods are safe for pets!'))

# ---------- Sun 10 Jan ----------
add(board=B_SAFE, keyword='pet first aid kit', file='pet-first-aid-kit',
 title='Pet First Aid Kit: 16 Things to Pack for Dogs and Cats',
 desc='Pet first aid kit checklist for dogs and cats: gauze, self-cling bandage, blunt scissors, saline, a tick remover, a muzzle that fits, a towel and your vet’s numbers. 16 things to pack and keep by the door or in the car. First aid never replaces your vet. Save it and pack yours today! #petfirstaidkit #petsafety #dogfirstaid #catcare #petemergency',
 alt='Pet first aid kit checklist with 16 items for wound care, tools, handling and emergency numbers.',
 pin=dict(layout='checklist', category='safety', art='bowl', title='Pet *First Aid* Kit', subtitle='16 things to pack for dogs and cats.',
  groups=[{'name':'Wound care','items':['Gauze pads and rolls','Self-cling bandage','Blunt-tip scissors','Saline wound wash']},
   {'name':'Tools','items':['Tick remover','Tweezers','Digital thermometer','Disposable gloves']},
   {'name':'Handling','items':['Soft muzzle that fits','Spare lead and collar','Old towel or blanket','Torch']},
   {'name':'Numbers & papers','items':['Your vet’s number','24-hour vet','Poison Control (888) 426-4435','Vaccine record']}]))

add(board=B_TREATS, keyword='peanut butter dog treats', file='peanut-butter-carob-cookies',
 title='Peanut Butter Dog Treats: Carob Chip Cookies (No Chocolate)',
 desc='Peanut butter dog treats that look like chocolate chip cookies but use dog-safe carob instead: xylitol-free peanut butter, flour, an egg and carob chips with no added sugar. Never use chocolate, and check the peanut butter label for xylitol. Makes about 24 cookies. Save this recipe for the weekend! #peanutbutterdogtreats #carobdogtreats #homemadedogtreats #dogcookies #dogtreatrecipes',
 alt='Peanut butter dog treats recipe card for carob chip cookies with 4 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Peanut Butter* Carob Cookies', subtitle='The dog-safe “chocolate chip” cookie.',
  chips=[['Prep','15 min'],['Bake','15 min'],['Makes','about 24']], ingTitle='You need',
  ingredients=[['½','cup xylitol-free peanut butter'],['1½','cups whole wheat flour'],['1','egg, plus ⅓ cup water'],['¼','cup carob chips, no added sugar']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mix peanut butter, egg and water','Stir in the flour, then *the carob chips*','Roll into balls; *flatten with a fork*','Bake *15 min*, until golden at the edges','Cool fully; tin *1 week*, freezer 3 months'],
  note='Check the label: no xylitol (birch sugar). Carob only, never chocolate.'))

add(board=B_KIT, keyword='cat scratching furniture', file='cat-scratching-furniture',
 title='Cat Scratching Furniture? 8 Kind Ways to Stop It',
 desc='Cat scratching furniture is normal behaviour, so the fix is to redirect it: tall, sturdy posts right next to the sofa, a mix of textures, double-sided tape on favourite spots and a treat every time they use the post. Eight kind ways, no punishment needed. Save it to protect your sofa! #catscratchingfurniture #cattips #catbehaviour #scratchingpost #newkitten',
 alt='Cat scratching furniture cheat sheet with 8 kind ways to redirect scratching to a post.',
 pin=dict(layout='tips', category='kitten', art='kitten', title='Cats *Scratching* Furniture?', subtitle='8 kind fixes that give claws a better place to go.',
  tips=[['Scratching is normal','It cleans claws, stretches and marks home.'],['Tall, sturdy posts','Long enough to stretch, heavy so it won’t wobble.'],['Put them in the way','Next to the sofa and where they wake up.'],['Try every texture','Sisal, cardboard and carpet, upright and flat.'],['Make the sofa dull','A throw or double-sided tape on favourite spots.'],['Reward the post','A treat and praise each time they use it.'],['Trim the tips','Short nails do less damage.'],['Catnip helps','Rub a little on the new post.']],
  note='Never declaw and never punish: just redirect to the post.'))

add(board=B_DIY, keyword='diy flirt pole', file='diy-flirt-pole',
 title='DIY Flirt Pole for Dogs: Make It and Play Safely in 8 Steps',
 desc='DIY flirt pole for dogs in 15 minutes: a sturdy pipe or dowel, a strong cord and an old tug toy tied to the end. Keep the lure low, start and end on a cue, and let your dog win every few chases. Five minutes tires most dogs out. Save it for indoor and garden play! #diyflirtpole #flirtpole #dogtoys #diydogtoys #dogexercise',
 alt='DIY flirt pole cheat sheet with 8 steps to make a flirt pole and play safely with your dog.',
 pin=dict(layout='tips', category='diy', art='puppy', title='DIY *Flirt Pole* for Dogs', subtitle='A tug toy on a stick: big exercise, small space.',
  tips=[['Pick a pole','A 3-foot PVC pipe or a sturdy dowel.'],['Add a strong cord','Bungee or rope, about 3 feet long.'],['Tie on a toy','A fleece tug or an old rope toy.'],['Tape the grip','Wrap the handle so it won’t slip.'],['Start with a sit','The game begins on your cue.'],['Keep it low','Circles on the ground, no high jumps.'],['Let them win','Every few chases they get to catch it.'],['End with “drop”','Swap for a treat, then put it away.']],
  note='Not for puppies under 1 year or dogs with sore joints: ask your vet.'))
