# Paw Club weekly pins, 14 to 20 Dec 2026 (28 pins, no links)
# Week 2 of the calendar: Christmas block (dog Christmas cookies, holiday guests, first Christmas with a puppy, DIY stocking toys)
# plus treats, enrichment, training (leash pulling, crate), Christmas pet names and kitten-proofing.
B_TREATS='Homemade Dog Treats'; B_XMAS='Christmas With Pets'; B_TRAIN='Dog Training Tips'
B_NAMES='Dog Names & Cat Names'; B_DIY='DIY Cat Toys & Dog Enrichment'
B_KIT='Kitten Care Tips for New Owners'; B_PUP='Puppy Care Tips for New Owners'; B_SAFE='Pet Safety Checklists & Printables'
XYL='Check every peanut butter label for xylitol: it is toxic to dogs.'
POISON='Ate something toxic? Call your vet or ASPCA Poison Control (888) 426-4435.'

P = []
def add(**k): P.append(k)

# ---------- Mon 14 Dec ----------
add(board=B_XMAS, keyword='dog christmas', file='dog-christmas-cookies',
 title='Dog Christmas Cookies: Easy 4-Ingredient Cut-Out Biscuits',
 desc='Dog Christmas cookies made with 4 simple ingredients: whole wheat flour, unsweetened applesauce, an egg and a pinch of cinnamon. Roll, cut stars and trees, and bake at 350°F for 20 to 25 minutes. No nutmeg, raisins, chocolate or xylitol, ever. Save this festive dog treat recipe for Christmas baking! #dogchristmas #christmasdogtreats #homemadedogtreats #christmaswithpets #dogtreatrecipes',
 alt='Dog Christmas cookies recipe card with 4 ingredients and 6 steps for star and tree shaped dog biscuits.',
 pin=dict(layout='recipe', category='christmas', art='tree', title='*Christmas* Cookies for Dogs', subtitle='Stars and trees from 4 simple ingredients.',
  chips=[['Prep','15 min'],['Bake','20–25 min'],['Makes','about 24']], ingTitle='You need',
  ingredients=[['2','cups whole wheat flour'],['½','cup unsweetened applesauce'],['1','egg'],['¼','tsp ground cinnamon (optional)']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mix applesauce, egg and cinnamon','Stir in the flour to a firm dough','Roll *¼ inch* thick; cut stars and trees','Bake *20–25 min* until firm and dry','Cool fully; tin 1 week, freezer *3 months*'],
  note='Never add nutmeg, raisins, chocolate or xylitol: all are toxic to dogs.'))

add(board=B_TRAIN, keyword='dog leash', file='dog-leash-pulling',
 title='Dog Leash Pulling: 8 Steps to a Calm, Loose Leash Walk',
 desc='Dog leash pulling stops faster when pulling never pays: stand still when the leash goes tight, walk on when it is loose and reward your dog by your leg. Eight calm steps for nicer walks, from quiet practice spots to sniff breaks as a reward. Save it for your next walk! #dogleash #leashtraining #dogtrainingtips #looseleashwalking #puppytraining',
 alt='Dog leash pulling cheat sheet with 8 steps to teach a loose leash walk.',
 pin=dict(layout='tips', category='training', art='puppy', title='Stop *Leash Pulling* in 8 Steps', subtitle='Pulling never pays; a loose leash always does.',
  tips=[['Be a tree','Leash goes tight? Stop and stand still.'],['Loose leash, we go','Walk on the moment the leash softens.'],['Pay by your leg','Treats right by your side, where you want them.'],['Turn around','Pulling ahead? Calmly walk the other way.'],['Start somewhere boring','A hallway or garden before a busy street.'],['Short sessions','5 minutes of practice, a few times a day.'],['Sniffing is a reward','Say “go sniff” after a few nice steps.'],['Never yank','Calm and consistent beats a sharp tug.']],
  note='A well-fitted harness can help while your dog is learning.'))

add(board=B_DIY, keyword='enrichment for dogs', file='lick-mat-fillings',
 title='Enrichment for Dogs: Lick Mat Fillings Cheat Sheet',
 desc='Enrichment for dogs can be as easy as a lick mat: spread a smooth base like plain yogurt or pumpkin, add a few toppers and freeze it to make it last. This cheat sheet lists dog-safe fillings, toppers and cleaning tips. Licking calms dogs, so save it for busy days! #enrichmentfordogs #lickmat #dogenrichment #diydogenrichment #calmdog',
 alt='Enrichment for dogs cheat sheet with lick mat fillings, toppers, freezing tips and cleaning tips.',
 pin=dict(layout='checklist', category='diy', art='bowl', title='*Lick Mat* Fillings for Dogs', subtitle='Dog-safe bases, toppers and tips to make it last.',
  groups=[{'name':'Smooth bases','items':['Plain unsweetened yogurt','Pure pumpkin purée','Mashed ripe banana','Peanut butter, xylitol-free']},
   {'name':'Toppers','items':['Blueberries','Grated carrot','A few kibbles','Plain cooked chicken bits']},
   {'name':'Make it last','items':['Spread thin into the grooves','Freeze for 1–2 hours','Layer two fillings','Soaked kibble, then freeze']},
   {'name':'Clean & safe','items':['Wash after every use','Supervise the first times','Take it away if chewed','Count it in daily food']}]))

add(board=B_NAMES, keyword='names for pets', file='christmas-pet-names',
 title='Names for Pets: 36 Christmas Names for Puppies and Kittens',
 desc='Names for pets with a festive twist: 36 Christmas names for a new puppy or kitten, from Holly and Jingle to Gingersnap, Sugarplum, Rudolph and Frosty. Perfect for a pet joining the family this Christmas. Save your favourites for later! #namesforpets #christmaspetnames #puppynames #kittennames #christmaspuppy',
 alt='Names for pets list with 36 Christmas names for puppies and kittens in 3 groups.',
 pin=dict(layout='names', category='names', art='tree', title='*Christmas* Pet Names', subtitle='36 festive names for a new puppy or kitten.',
  groups=[{'name':'Festive','items':['Holly','Noel','Jingle','Carol','Merry','Joy','Angel','Star','Tinsel','Winter','Nick','Belle']},
   {'name':'Sweet treats','items':['Gingersnap','Cocoa','Cranberry','Pudding','Sprout','Plum','Figgy','Marshmallow','Eggnog','Truffle','Clove','Sugarplum']},
   {'name':'Reindeer & snow','items':['Rudolph','Dasher','Comet','Cupid','Prancer','Vixen','Blitzen','Frosty','Snowball','Flurry','Aspen','Kringle']}],
  note='Tip: try the name out loud for a few days before you decide.'))

# ---------- Tue 15 Dec ----------
add(board=B_TREATS, keyword='dog treats homemade', file='apple-oat-dog-treats',
 title='Dog Treats Homemade: 3-Ingredient Apple Oat Bites',
 desc='Dog treats homemade with just 3 ingredients: a grated apple (core and seeds removed), oat flour and an egg. Mix, roll, cut small bites and bake at 350°F for 20 to 25 minutes for about 30 crunchy treats. Save this easy apple dog treat recipe for baking day! #dogtreatshomemade #homemadedogtreats #appledogtreats #dogtreatrecipes #diydogtreats',
 alt='Dog treats homemade recipe card for 3-ingredient apple oat bites with 6 baking steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Apple Oat* Bites for Dogs', subtitle='3 ingredients, about 30 crunchy little treats.',
  chips=[['Prep','10 min'],['Bake','20–25 min'],['Makes','about 30']], ingTitle='You need',
  ingredients=[['1','apple, cored, seeds removed, grated'],['2','cups oat flour (blended rolled oats)'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mix the grated apple and the egg','Stir in the oat flour to a soft dough','Roll *¼ inch* thick and cut small bites','Bake *20–25 min* until golden and firm','Cool; fridge 1 week, freezer *3 months*'],
  note='Remove the core and every seed: apple seeds are not safe for dogs.'))

add(board=B_KIT, keyword='new kitten', file='kitten-proof-home',
 title='New Kitten Home Prep: How to Kitten-Proof Every Room',
 desc='New kitten on the way? Kitten-proof every room first: tidy cords and blind cords, block gaps behind appliances, keep the toilet lid down, close washer and dryer doors and remove lilies and other toxic plants. A room-by-room checklist for a safe first week. Save it before your kitten comes home! #newkitten #kittenproofing #kittencare #newkittenchecklist #catsafety',
 alt='New kitten checklist showing how to kitten-proof the living room, kitchen, bathroom and every room.',
 pin=dict(layout='checklist', category='kitten', art='kitten', title='*Kitten-Proofing* Your Home', subtitle='A room-by-room checklist before day one.',
  groups=[{'name':'Living room','items':['Tidy or cover cords','Tie up blind cords','Block gaps behind the TV','No lilies or toxic plants']},
   {'name':'Kitchen','items':['Bins with tight lids','Food off the worktops','Medicines in a cupboard','Close the oven door']},
   {'name':'Bathroom & laundry','items':['Toilet lid down','Cleaners locked away','Hair ties out of reach','Check the washer and dryer']},
   {'name':'Every room','items':['Window screens closed','String and ribbon away','Check recliners first','Small things off the floor']}]))

add(board=B_SAFE, keyword='dog health care', file='dog-grooming-checklist',
 title='Dog Health Care: A Simple Grooming Checklist by Day, Week and Month',
 desc='Dog health care starts with grooming: brush teeth daily with dog toothpaste, brush the coat and check ears weekly, trim nails every few weeks and bath every 1 to 3 months. A simple grooming checklist that also helps you spot problems early. Save it and stick it on the fridge! #doghealthcare #doggrooming #dogcare #doghealth #dogownertips',
 alt='Dog health care grooming checklist grouped by every day, every week, every month and every 1 to 3 months.',
 pin=dict(layout='checklist', category='dogcare', art='puppy', title='Dog *Grooming* Checklist', subtitle='What to do each day, week and month.',
  groups=[{'name':'Every day','items':['Brush teeth (dog toothpaste)','Wipe paws after walks','Check for burrs and ticks']},
   {'name':'Every week','items':['Brush the coat','Check and clean ears','Wipe around the eyes','Feel for new lumps']},
   {'name':'Every month','items':['Trim nails (or every 2–4 weeks)','Trim fur between pads','Wash the bed and blanket']},
   {'name':'Every 1–3 months','items':['Bath with dog shampoo','Groomer for long coats','Teeth checked at the vet']}]))

add(board=B_TRAIN, keyword='puppy training', file='puppy-training-first-month',
 title='Puppy Training: 8 Things to Teach in the First Month',
 desc='Puppy training in the first month is all about small wins: the name game, sit, potty outside, a cosy crate, gentle handling, calm socialising, settling on a mat and coming when called. Short, happy 5-minute sessions work best. Save this first-month plan for your new puppy! #puppytraining #newpuppy #puppytrainingtips #dogtraining #puppy',
 alt='Puppy training cheat sheet with 8 things to teach a puppy in the first month.',
 pin=dict(layout='tips', category='training', art='puppy', title='Your Puppy’s *First Month*', subtitle='8 small lessons for a happy, confident puppy.',
  tips=[['The name game','Say their name, treat when they look at you.'],['Sit','Lure a treat over their nose; reward the sit.'],['Potty outside','After naps, meals and play: praise outdoors.'],['The crate is cosy','Meals and chews inside, door open at first.'],['Gentle handling','Touch paws, ears and mouth with treats.'],['Calm socialising','New sounds, people and floors; ask your vet where it’s safe.'],['Settle on a mat','Reward calm lying down on one spot.'],['Come!','Say it happily, crouch down, reward big.']],
  note='Keep sessions to 5 minutes and always end on a win.'))

# ---------- Wed 16 Dec ----------
add(board=B_XMAS, keyword='christmas pets', file='christmas-guests-pets',
 title='Christmas Pets and Holiday Guests: 8 Tips for a Calm Visit',
 desc='Christmas pets and holiday guests can mix happily with a little planning: set up a quiet room, tell guests the no-scraps rule, watch the front door, keep bags with medicines or sugar-free gum off the floor and stick to the usual walks and meals. Save these 8 calm tips before the visitors arrive! #christmaspets #christmaswithpets #holidaypetsafety #dogchristmas #catchristmas',
 alt='Christmas pets cheat sheet with 8 tips for keeping dogs and cats calm and safe with holiday guests.',
 pin=dict(layout='tips', category='christmas', art='tree', title='Holiday *Guests* and Pets', subtitle='8 tips for a calm, safe Christmas visit.',
  tips=[['A quiet room','Bed, water and a chew away from the noise.'],['Share the rules','No scraps, no bones, no sweets from guests.'],['Watch the door','Pets slip out when guests arrive: ID tags on.'],['Bags off the floor','Medicines and sugar-free gum can be toxic.'],['Food out of reach','Keep the buffet and bin up high.'],['Keep the routine','Walks and meals at the usual times.'],['Kids and pets','Supervise every hello; let pets walk away.'],['No forced cuddles','Let your pet choose who to greet.']],
  note=POISON))

add(board=B_TREATS, keyword='dog biscuit recipes', file='cheese-dog-biscuits',
 title='Dog Biscuit Recipes: Easy 4-Ingredient Cheese Biscuits',
 desc='Dog biscuit recipes don’t get easier than these cheese biscuits: whole wheat flour, grated cheddar, an egg and water. Roll, cut and bake at 350°F for about 20 minutes for 35 crunchy biscuits. Cheese is rich, so keep it to a few a day. Save this homemade dog biscuit recipe! #dogbiscuitrecipes #homemadedogtreats #dogbiscuits #dogtreatrecipes #diydogtreats',
 alt='Dog biscuit recipes card for 4-ingredient cheese dog biscuits with 6 baking steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Cheesy* Dog Biscuits', subtitle='4 ingredients, about 35 crunchy biscuits.',
  chips=[['Prep','15 min'],['Bake','18–22 min'],['Makes','about 35']], ingTitle='You need',
  ingredients=[['2','cups whole wheat flour'],['¾','cup grated mild cheddar'],['1','egg'],['½','cup water, plus more if needed']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mix the flour and grated cheese','Add the egg and water to a firm dough','Roll *¼ inch* thick and cut shapes','Bake *18–22 min* until golden','Cool; fridge 1 week, freezer *3 months*'],
  note='Cheese is rich: a few biscuits a day, and skip it for dairy-sensitive dogs.'))

add(board=B_DIY, keyword='mental stimulation for dogs diy', file='diy-snuffle-mat',
 title='Mental Stimulation for Dogs DIY: How to Make a Snuffle Mat',
 desc='Mental stimulation for dogs DIY style: make a snuffle mat from a rubber sink mat and fleece strips. Cut, thread, knot, fill every hole and sprinkle kibble for 10 minutes of happy sniffing. Sniffing tires dogs out as much as a walk. Save this easy how-to for a rainy day! #mentalstimulationfordogsdiy #snufflemat #dogenrichment #diydogtoys #enrichmentfordogs',
 alt='Mental stimulation for dogs DIY cheat sheet with 8 steps to make a fleece snuffle mat.',
 pin=dict(layout='tips', category='diy', art='yarn', title='Make a DIY *Snuffle Mat*', subtitle='A sniffing game from a sink mat and old fleece.',
  tips=[['Get a rubber sink mat','The kind with holes, about 12 x 16 inches.'],['Cut fleece strips','About 1 x 6 inches (2.5 x 15 cm).'],['Thread through two holes','Up through one hole, down through the next.'],['Tie a single knot','Tight enough that it won’t pull out.'],['Fill every hole','Rows close together make a thick mat.'],['Fluff and sprinkle','Scatter kibble or treats deep inside.'],['Supervise play','Take it away if the strips get chewed.'],['Wash it weekly','Machine wash cold and air dry.']],
  note='Use fleece, not wool or cotton: it won’t fray into loose threads.'))

add(board=B_NAMES, keyword='cat names girl', file='girl-cat-names',
 title='Cat Names Girl: 36 Classic, Pretty and Cute Ideas',
 desc='Cat names girl lists to help you choose: 36 classic, pretty and cute names for a female kitten, from Cleo and Penny to Aurora, Freya, Mittens and Jellybean. Say a few out loud and see which one your kitten answers to. Save your favourites for later! #catnamesgirl #catnames #kittennames #girlcatnames #cutekittens',
 alt='Cat names girl list with 36 classic, pretty and cute names for female kittens.',
 pin=dict(layout='names', category='names', art='kitten', title='*Girl Cat Names*: 36 Ideas', subtitle='Classic, pretty and cute names for her.',
  groups=[{'name':'Classic','items':['Cleo','Lucy','Sophie','Molly','Gracie','Penny','Stella','Zoe','Coco','Misty','Maisie','Kitty']},
   {'name':'Pretty','items':['Aurora','Isla','Freya','Iris','Pearl','Violet','Ophelia','Celeste','Rosalie','Delilah','Esme','Thea']},
   {'name':'Cute & quirky','items':['Mittens','Sushi','Lulu','Bubbles','Jellybean','Mimi','Fifi','Kiki','Popcorn','Dumpling','Sprinkles','Marzipan']}],
  note='Tip: names ending in an “ee” sound catch a cat’s ear quickly.'))

# ---------- Thu 17 Dec ----------
add(board=B_SAFE, keyword='pet health record', file='pet-health-record',
 title='Pet Health Record: What to Write Down for Your Dog or Cat',
 desc='Pet health record checklist: everything to keep in one place for your dog or cat, from the microchip number and vet phone numbers to vaccine dates, monthly weight, allergies and food. Handy for vet visits, pet sitters and emergencies. Save it and start your record today! #pethealthrecord #petcare #dogcare #catcare #petprintables',
 alt='Pet health record checklist with basics, vet contacts, vaccine and parasite dates, and weight and notes.',
 pin=dict(layout='checklist', category='safety', art='bowl', title='*Health Record* Checklist', subtitle='What to keep in one place for your pet.',
  groups=[{'name':'The basics','items':['Name, breed, birthday','Microchip number','Insurance details','A recent photo']},
   {'name':'Vet contacts','items':['Your vet’s phone','Nearest emergency vet','Poison line (888) 426-4435']},
   {'name':'Vaccines & parasites','items':['Dates given (from your vet)','Next due dates','Flea, tick and worm plan']},
   {'name':'Weight & notes','items':['Weight each month','Allergies','Medicines your vet gave','Food brand and amount']}]))

add(board=B_TRAIN, keyword='dog sleeping positions meaning', file='dog-sleeping-positions',
 title='Dog Sleeping Positions Meaning: 8 Poses and What They Say',
 desc='Dog sleeping positions meaning, decoded: side sleepers feel safe, belly-up dogs are relaxed and trusting, the doughnut curl keeps warm, and the lion pose means resting but alert. Eight common poses and what they usually tell you about your dog. Save it and check tonight! #dogsleepingpositionsmeaning #dogbehaviour #dogbodylanguage #dogfacts #doglovers',
 alt='Dog sleeping positions meaning cheat sheet with 8 sleeping poses and what each usually means.',
 pin=dict(layout='tips', category='training', art='puppy', title='Dog *Sleeping Positions*', subtitle='8 common poses and what they usually mean.',
  tips=[['On the side','Deeply relaxed and feeling safe.'],['Belly up','Very trusting, and a good way to cool down.'],['The doughnut','Curled tight to keep warm or feel secure.'],['Superman','Belly flat, legs out: ready to jump up and play.'],['Lion pose','Head on paws: resting but still alert.'],['Back to back','Snuggled against you or a buddy: bonding.'],['The burrower','Under blankets: loves a cosy den.'],['Head on the edge','Propped up to keep an eye on things.']],
  note='Sudden changes in sleep, restlessness or snoring? Ask your vet.'))

add(board=B_TREATS, keyword='dog treat recipes', file='blueberry-banana-dog-bites',
 title='Dog Treat Recipes: 4-Ingredient Blueberry Banana Bites',
 desc='Dog treat recipes with fruit dogs love: ripe banana, blueberries, oat flour and an egg make about 30 soft little bites. Drop small spoonfuls on a tray and bake at 350°F for 15 to 18 minutes. Save this easy blueberry dog treat recipe for later! #dogtreatrecipes #homemadedogtreats #blueberrydogtreats #easydogtreats #diydogtreats',
 alt='Dog treat recipes card for 4-ingredient blueberry banana dog bites with 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Blueberry* Dog Bites', subtitle='Banana and blueberry, about 30 soft treats.',
  chips=[['Prep','10 min'],['Bake','15–18 min'],['Makes','about 30']], ingTitle='You need',
  ingredients=[['1','ripe banana, mashed'],['½','cup blueberries, fresh or frozen'],['1½','cups oat flour'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mash the banana with the egg','Stir in the oat flour, then the blueberries','Drop *teaspoon-size* dots on the tray','Bake *15–18 min* until set','Cool; fridge 5 days, freezer *3 months*'],
  note='Soft treats go off faster: keep them in the fridge.'))

add(board=B_KIT, keyword='kitten care', file='kitten-feeding-schedule',
 title='Kitten Care: A Simple Feeding Schedule by Age',
 desc='Kitten care made simple with a feeding schedule by age: about 4 small meals a day from 8 to 12 weeks, 3 meals from 3 to 6 months, 2 to 3 meals until 1 year, then adult food when your vet says. Fresh water always, and no cow’s milk. Save it for your new kitten! #kittencare #kittenfeeding #newkitten #kittentips #catcare',
 alt='Kitten care feeding schedule by age, from 8 weeks to 1 year and older.',
 pin=dict(layout='schedule', category='kitten', art='kitten', title='*Kitten* Feeding Schedule', subtitle='How often to feed, from 8 weeks to adult.',
  rows=[{'age':'8–12','unit':'weeks','points':['About *4 small meals* a day','Kitten food only','Fresh water always']},
   {'age':'3–6','unit':'months','points':['About *3 meals* a day','Weigh monthly to check growth']},
   {'age':'6–12','unit':'months','points':['*2–3 meals* a day','Still kitten food']},
   {'age':'1 yr+','unit':'adult','points':['*2 meals* a day','Switch to adult food when your vet says']},
   {'age':'Always','unit':'every age','points':['No cow’s milk: it upsets tummies','Change foods slowly over 7–10 days']}],
  note='Amounts depend on the food and your kitten: follow the label and ask your vet.'))

# ---------- Fri 18 Dec ----------
add(board=B_XMAS, keyword='merry christmas cat', file='diy-cat-stocking-toys',
 title='Merry Christmas Cat: 6 DIY Stocking Toys to Make at Home',
 desc='Merry Christmas cat lovers: fill your cat’s stocking with 6 DIY toys made from things at home, like a felt catnip mouse, a mini stocking catnip pouch, a tissue box treat hunt and a cardboard tree scratcher. No bells, ribbon or string. Save it for Christmas Eve crafting! #merrychristmascat #catchristmas #diycattoys #christmaswithpets #homemadecattoys',
 alt='Merry Christmas cat cheat sheet with 6 DIY stocking toys for cats.',
 pin=dict(layout='tips', category='christmas', art='yarn', title='DIY *Stocking* Toys for Cats', subtitle='6 easy gifts from things you have at home.',
  tips=[['Felt catnip mouse','Two felt shapes, a pinch of catnip, sewn shut.'],['Mini stocking pouch','An old sock toe filled with catnip, stitched tight.'],['Tissue box hunt','Drop toys and treats into an empty tissue box.'],['Cardboard tree scratcher','Glue rolled cardboard strips into a tree shape.'],['Catnip kick log','Roll an old towel around catnip and stitch it.'],['Cork bat-about','A clean wine cork for chasing across the floor.']],
  note='Skip bells, ribbon, tinsel and string: cats can swallow them.'))

add(board=B_TREATS, keyword='homemade dog food', file='dog-food-toppers',
 title='Homemade Dog Food Toppers: 8 Simple, Dog-Safe Add-Ons',
 desc='Homemade dog food toppers make dinner exciting without changing the whole diet: plain cooked chicken, scrambled egg, pumpkin purée, steamed green beans, grated carrot, blueberries, plain yogurt and onion-free broth. Toppers are extras, so keep them small. Save this dog-safe list for later! #homemadedogfood #dogfoodtoppers #healthydogtreats #dogfood #dogtreats',
 alt='Homemade dog food toppers cheat sheet with 8 simple dog-safe add-ons.',
 pin=dict(layout='tips', category='treats', art='bowl', title='Homemade *Dog Food* Toppers', subtitle='8 simple, dog-safe add-ons for the bowl.',
  tips=[['Plain cooked chicken','No skin, no bones, no seasoning.'],['Scrambled egg','Cooked plain, no butter or salt.'],['Pumpkin purée','A spoonful of pure pumpkin, not pie filling.'],['Steamed green beans','Chopped small and unsalted.'],['Grated carrot','Raw or lightly steamed.'],['Blueberries','A small handful, fresh or frozen.'],['Plain yogurt','Unsweetened and xylitol-free.'],['Low-salt broth','Only if there’s no onion or garlic.']],
  note='Toppers are extras, not a diet: ask your vet before changing food.'))

add(board=B_PUP, keyword='puppy care', file='puppy-first-vet-visit',
 title='Puppy Care: First Vet Visit Checklist (What to Bring and Ask)',
 desc='Puppy care starts with the first vet visit: bring the breeder or rescue papers, any vaccine records and a few treats, and ask your vet about vaccines, worming, flea care, food and microchipping. A simple checklist so you don’t forget anything. Save it before the appointment! #puppycare #newpuppy #puppyvetvisit #newpuppychecklist #puppytips',
 alt='Puppy care checklist for the first vet visit with what to bring, what to ask and how to prepare.',
 pin=dict(layout='checklist', category='puppy', art='puppy', title='First *Vet Visit* for Puppies', subtitle='What to bring, what to ask, how to prepare.',
  groups=[{'name':'Bring','items':['Breeder or rescue papers','Any vaccine records','Leash, collar or carrier','Small treats and a toy']},
   {'name':'Before the visit','items':['Touch paws, ears, mouth daily','Short car rides','Write your questions down']},
   {'name':'Ask your vet','items':['Vaccine schedule','Worm and flea plan','Which food, how much','Microchip and ID']},
   {'name':'Also ask','items':['When to neuter or spay','Pet insurance','Where it’s safe to walk','Next visit date']}]))

add(board=B_DIY, keyword='diy scratching post for cats', file='diy-cat-scratching-post',
 title='DIY Scratching Post for Cats: 8 Easy Steps With Sisal Rope',
 desc='DIY scratching post for cats in 8 easy steps: a heavy wooden base, a tall post, untreated sisal rope wrapped tight and a little catnip to say hello. Tall and sturdy matters more than pretty, so your cat can stretch right out. Save this easy build for the weekend! #diyscratchingpostforcats #catscratchingpost #diycattoys #catdiy #catcare',
 alt='DIY scratching post for cats cheat sheet with 8 steps to build a sisal rope post.',
 pin=dict(layout='tips', category='diy', art='kitten', title='DIY Cat *Scratching Post*', subtitle='A tall, sturdy post in 8 easy steps.',
  tips=[['A heavy base','A wood board about 18 x 18 inches.'],['A tall post','At least 30 inches, so cats can stretch out.'],['Screw from underneath','Two long screws so it never wobbles.'],['Natural sisal rope','Untreated rope, about 50 feet.'],['Wrap it tight','Coil from the bottom up, no gaps.'],['Fix the ends only','Staples or pet-safe glue at top and bottom.'],['Put it where they nap','Cats scratch right after waking up.'],['Say hello with catnip','Rub a little on and praise every scratch.']],
  note='Tall and sturdy beats pretty: a wobbly post won’t get used.'))

# ---------- Sat 19 Dec ----------
add(board=B_TREATS, keyword='dog treats', file='no-bake-peanut-butter-oat-balls',
 title='Dog Treats: No-Bake Peanut Butter Oat Balls (3 Ingredients)',
 desc='Dog treats with no oven needed: mix xylitol-free peanut butter, plain unsweetened yogurt and rolled oats, roll into small balls and chill for 30 minutes. About 16 soft treats in 10 minutes of work. Save this no-bake dog treat recipe for busy days! #dogtreats #nobakedogtreats #peanutbutterdogtreats #homemadedogtreats #easydogtreats',
 alt='Dog treats recipe card for 3-ingredient no-bake peanut butter oat balls with 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*No-Bake* Peanut Butter Balls', subtitle='3 ingredients, no oven, about 16 treats.',
  chips=[['Prep','10 min'],['Chill','30 min'],['Makes','about 16']], ingTitle='You need',
  ingredients=[['1','cup rolled oats'],['½','cup peanut butter, xylitol-free'],['¼','cup plain unsweetened yogurt']],
  steps=['Stir the peanut butter and yogurt smooth','Mix in the oats until well coated','Chill *10 min* if the mix is sticky','Roll into *marble-size* balls','Chill on a tray *30 min* until firm','Fridge 5 days, freezer *2 months*'],
  note=XYL))

add(board=B_TRAIN, keyword='crate training puppy', file='crate-training-7-days',
 title='Crate Training Puppy: A Simple 7-Day Step-by-Step Plan',
 desc='Crate training puppy plan for the first week: days 1 and 2 with the door open and meals inside, short door-closed spells on days 3 and 4, longer calm stays with a chew on days 5 and 6, then naps and nights in the crate. Go at your puppy’s pace. Save this 7-day plan! #cratetrainingpuppy #cratetraining #puppytraining #newpuppy #puppytrainingtips',
 alt='Crate training puppy plan with steps for days 1 to 7 and beyond.',
 pin=dict(layout='schedule', category='training', art='puppy', title='*Crate Training* in 7 Days', subtitle='Go at your puppy’s pace; repeat a step if needed.',
  rows=[{'age':'1–2','unit':'days','points':['Door open, treats inside','*Meals* in the crate','Soft bed and a chew']},
   {'age':'3–4','unit':'days','points':['Close the door for *a few minutes*','Sit nearby, open before any fuss']},
   {'age':'5–6','unit':'days','points':['*10–30 minutes* with a chew','Leave the room briefly']},
   {'age':'7','unit':'day','points':['Naps in the crate','Nights next to your bed']},
   {'age':'Always','unit':'every day','points':['Potty break *before* crate time','Calm exits, no big hellos']}],
  note='Never use the crate as punishment. Young puppies need night potty breaks.'))

add(board=B_SAFE, keyword='plants safe for cats', file='plants-safe-for-cats',
 title='Plants Safe for Cats: Safe Picks and Toxic Plants to Avoid',
 desc='Plants safe for cats include spider plants, Boston ferns, calatheas, Christmas cactus and areca palms. Lilies, amaryllis, mistletoe, holly and sago palms are toxic, and lilies can be deadly. Keep poinsettias and the tree out of reach. Save this cat-safe plant guide before you buy! #plantssafeforcats #catsafeplants #catsafety #toxicplants #catcare',
 alt='Plants safe for cats cheat sheet with safe plants, toxic plants to avoid and plants to keep out of reach.',
 pin=dict(layout='safelist', category='safety', art='kitten', title='*Plants* Safe for Cats', subtitle='Safe picks, never plants and the in-betweens.',
  safeTitle='Safe for cats', safe=[{'name':'Spider plant'},{'name':'Boston fern'},{'name':'Calathea','tip':'prayer plant'},{'name':'Christmas cactus'},{'name':'Areca palm'}],
  neverTitle='Never for cats', never=[{'name':'Lilies','tip':'every part, even pollen'},{'name':'Amaryllis'},{'name':'Mistletoe'},{'name':'Holly'},{'name':'Sago palm'}],
  carefulTitle='Keep out of reach', careful=[{'name':'Poinsettia','tip':'upsets tummies'},{'name':'Aloe vera','tip':'upsets tummies'},{'name':'Christmas tree','tip':'needles and water'}],
  note='Ate any part of a lily? Call your vet now. ASPCA Poison Control (888) 426-4435.'))

add(board=B_NAMES, keyword='cute dog names', file='cute-dog-names',
 title='Cute Dog Names: 36 Tiny, Fluffy and Foodie Ideas',
 desc='Cute dog names for every new pup: 36 tiny, fluffy and foodie ideas, from Pip and Nugget to Cloud, Koala, Pancake and Tater Tot. Great for small breeds, fluffy puppies and dogs with big personalities. Save your favourites for later! #cutedognames #dognames #puppynames #cutepuppies #newpuppy',
 alt='Cute dog names list with 36 tiny, fluffy and foodie names for puppies.',
 pin=dict(layout='names', category='names', art='puppy', title='*Cute Dog Names*: 36 Ideas', subtitle='Tiny, fluffy and foodie names for your pup.',
  groups=[{'name':'Tiny & sweet','items':['Pip','Teacup','Squish','Nugget','Pocket','Smudge','Gizmo','Bubba','Tink','Wiggles','Scout','Bitsy']},
   {'name':'Fluffy','items':['Cloud','Puff','Snuggles','Cotton','Woolly','Koala','Panda','Bambi','Dandelion','Fuzzy','Moppet','Huggy']},
   {'name':'Foodie','items':['Pancake','Meatball','Tater Tot','Burrito','Churro','Gnocchi','Ravioli','Wasabi','Bonbon','Custard','Crumpet','Sausage']}],
  note='Tip: pick a name that doesn’t sound like a command, like “Kit” and “sit”.'))

# ---------- Sun 20 Dec ----------
add(board=B_XMAS, keyword='christmas puppies', file='puppy-first-christmas',
 title='Christmas Puppies: A Calm First Christmas Day Plan',
 desc='Christmas puppies need a calm, simple day: a potty break and short walk before the guests, a chew while you open presents, naps in a quiet room, no table scraps or bones at dinner and an early, cosy bedtime. A first Christmas plan for your new puppy. Save it for the big day! #christmaspuppies #christmaspuppy #newpuppy #christmaswithpets #puppycare',
 alt='Christmas puppies plan for a calm first Christmas Day, from morning to bedtime.',
 pin=dict(layout='schedule', category='christmas', art='puppy', title='Puppy’s First *Christmas*', subtitle='A calm plan for the big day, morning to bed.',
  rows=[{'age':'AM','unit':'morning','points':['Potty break and *breakfast*','A short walk before the fun']},
   {'age':'Gifts','unit':'presents','points':['A *puppy-safe chew* while you open','Wrapping and ribbon in the bin']},
   {'age':'Nap','unit':'midday','points':['Quiet room or crate','Puppies need *18–20 hours* of sleep']},
   {'age':'Dinner','unit':'feast','points':['*No* scraps, bones or sweets','Food and bin out of reach']},
   {'age':'Bed','unit':'evening','points':['Last potty break','Early, cosy bedtime']}],
  note='Ate something toxic? Call your vet or ASPCA (888) 426-4435.'))

add(board=B_DIY, keyword='diy dog enrichment toys', file='how-to-stuff-a-kong',
 title='DIY Dog Enrichment Toys: How to Stuff a Kong in 5 Layers',
 desc='DIY dog enrichment toys start with a well-stuffed Kong: plug the tip, add a kibble base, a fruit and veg middle, seal it with peanut butter or yogurt and freeze it. Five layers turn a 2-minute snack into a 30-minute calm chew. Save this Kong stuffing guide! #diydogenrichmenttoys #kongstuffing #dogenrichment #enrichmentfordogs #puppytips',
 alt='DIY dog enrichment toys guide showing how to stuff a Kong in 5 layers.',
 pin=dict(layout='schedule', category='diy', art='bowl', title='How to Stuff a *Kong*', subtitle='5 layers for a long, calm chew.',
  rows=[{'age':'1','unit':'plug','points':['A smear of *xylitol-free* peanut butter','Seals the small hole at the tip']},
   {'age':'2','unit':'base','points':['Kibble mixed with *pumpkin* or yogurt','Press it down firmly']},
   {'age':'3','unit':'middle','points':['Blueberries and carrot pieces','A few plain cooked chicken bits']},
   {'age':'4','unit':'seal','points':['A thick layer of yogurt or peanut butter']},
   {'age':'5','unit':'freeze','points':['*2–4 hours* or overnight','For a much longer chew']}],
  note='Pick a size bigger than your dog’s mouth, and count it in daily food.'))

add(board=B_PUP, keyword='dog health tips', file='dog-nail-trimming',
 title='Dog Health Tips: How to Trim Dog Nails in 8 Calm Steps',
 desc='Dog health tips for nail day: get your dog used to paw touches first, use sharp dog clippers in good light, find the quick and trim just the tip, one paw a day if needed. Reward every nail. Long nails can hurt joints, so keep them short. Save these calm nail trimming steps! #doghealthtips #dognailtrimming #doggrooming #dogcare #puppycare',
 alt='Dog health tips cheat sheet with 8 calm steps to trim dog nails at home.',
 pin=dict(layout='tips', category='dogcare', art='puppy', title='Trim Dog *Nails* Calmly', subtitle='8 steps for a stress-free nail day.',
  tips=[['Practise paw touches','Handle paws daily with a treat, no clippers yet.'],['Sharp dog clippers','Or a grinder; blunt ones squeeze.'],['Good light','Sit somewhere bright and calm.'],['Find the quick','The pink part on light nails: stay clear.'],['Dark nails? Tiny slices','Stop when you see a grey dot in the centre.'],['Just the tip','Cut at an angle, a little at a time.'],['One paw a day is fine','Short and happy beats all at once.'],['Treat every nail','Make nail day the best day.']],
  note='Unsure, or a nail bleeds a lot? Call your vet or a groomer.'))

add(board=B_TREATS, keyword='diy dog treats', file='carrot-cake-pupcakes',
 title='DIY Dog Treats: Carrot Cake Pupcakes for Dog Birthdays',
 desc='DIY dog treats for a birthday or a special day: carrot cake pupcakes made with oat flour, grated carrot, an egg and xylitol-free peanut butter, topped with plain Greek yogurt. Bake in a muffin tin at 350°F for 20 to 25 minutes for 6 pupcakes. Save this dog birthday cake recipe! #diydogtreats #dogbirthdaycake #pupcakes #homemadedogtreats #dogbirthday',
 alt='DIY dog treats recipe card for carrot cake pupcakes with yogurt frosting and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='Carrot Cake *Pupcakes*', subtitle='A dog birthday treat in a muffin tin.',
  chips=[['Prep','15 min'],['Bake','20–25 min'],['Makes','6']], ingTitle='You need',
  ingredients=[['1','cup oat flour'],['1','cup grated carrot'],['1','egg'],['¼','cup peanut butter, xylitol-free'],['½','cup plain Greek yogurt (topping)']],
  steps=['Heat oven to *350°F (175°C)*; grease a muffin tin','Mix carrot, egg and peanut butter','Stir in the oat flour and fill 6 cups','Bake *20–25 min* until springy','Cool fully, then top with the yogurt','Fridge *3 days*; share one over a few days'],
  note=XYL))

assert len(P)==28, len(P)
