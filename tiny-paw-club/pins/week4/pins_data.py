# Paw Club weekly pins, 28 Dec 2026 to 3 Jan 2027 (28 pins, no links)
# Week 4 of the calendar: New Year (party safety for cats, New Year pet goals, snow day games, winter walks)
# plus puppy feeding schedule, socialisation checklist, foods dogs can eat, treats, DIY, names and cat behaviour.
B_TREATS='Homemade Dog Treats'; B_XMAS='Christmas With Pets'; B_TRAIN='Dog Training Tips'
B_NAMES='Dog Names & Cat Names'; B_DIY='DIY Cat Toys & Dog Enrichment'
B_KIT='Kitten Care Tips for New Owners'; B_PUP='Puppy Care Tips for New Owners'; B_SAFE='Pet Safety Checklists & Printables'

P = []
def add(**k): P.append(k)

# ---------- Mon 28 Dec ----------
add(board=B_PUP, keyword='puppy feeding schedule', file='puppy-feeding-schedule',
 title='Puppy Feeding Schedule: How Many Meals a Day by Age',
 desc='Puppy feeding schedule by age: four meals a day up to 12 weeks, three from 3 to 6 months, then two meals a day from 6 months on. With simple meal times to copy and tips for changing food slowly. Portions depend on breed and food, so ask your vet. Save it for the fridge! #puppyfeedingschedule #puppyfood #newpuppy #puppycare #puppytips',
 alt='Puppy feeding schedule by age showing four, three and two meals a day with example meal times.',
 pin=dict(layout='schedule', category='puppy', art='bowl', title='*Puppy Feeding* Schedule', subtitle='How many meals a day, from 8 weeks to 1 year.',
  rows=[{'age':'8–12','unit':'weeks','points':['*4 meals* a day','Try 7 AM, 11 AM, 3 PM and 7 PM','Same food as before, at first']},
   {'age':'3–6','unit':'months','points':['*3 meals* a day','Try 7 AM, 12 PM and 6 PM']},
   {'age':'6–12','unit':'months','points':['*2 meals* a day','Try 7 AM and 6 PM','Still on puppy food']},
   {'age':'1 year','unit':'and up','points':['*2 meals* a day, for life','Large breeds switch to adult food later']},
   {'age':'Always','unit':'every day','points':['*Measure* each meal, don’t guess','Change food slowly, over 7 days','Fresh water all day']}],
  note='Portions depend on breed, weight and food: ask your vet.'))

add(board=B_TREATS, keyword='dog recipes', file='salmon-oat-dog-squares',
 title='Dog Recipes: Crunchy Salmon Oat Squares, 3 Ingredients',
 desc='Dog recipes don’t get easier than this one: a tin of salmon in water, oat flour and an egg. Press it flat, score into tiny squares and bake at 350°F for 25 minutes. About 60 crunchy, fishy bites dogs go wild for. Save this recipe for your next baking day! #dogrecipes #salmondogtreats #homemadedogtreats #dogtreatrecipes #bakingfordogs',
 alt='Dog recipes card for crunchy salmon oat squares with 3 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Salmon Oat* Dog Squares', subtitle='3 ingredients, about 60 crunchy little bites.',
  chips=[['Prep','10 min'],['Bake','25 min'],['Makes','about 60']], ingTitle='You need',
  ingredients=[['1','small tin salmon in water (5–6 oz)'],['1','cup oat flour, plus a little extra'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Drain the salmon; *remove bones and skin*','Mash with the egg, then mix in the flour','Press *¼ inch* thick; score small squares','Bake *25 min*, cool, then snap apart','Fridge 4 days, freezer *2 months*'],
  note='Choose salmon in water with no added salt. Never feed raw salmon.'))

add(board=B_DIY, keyword='diy dog bed', file='no-sew-dog-bed',
 title='DIY Dog Bed: No-Sew Fleece Bed in 8 Easy Steps',
 desc='DIY dog bed with no sewing machine: two pieces of fleece, a pair of scissors and an old pillow or duvet for the filling. Cut a fringe, tie the knots and it’s ready by nap time. Easy to untie and wash too. Save this cosy weekend project for your pup! #diydogbed #nosewdogbed #dogbeddiy #dogdiy #dogbed',
 alt='DIY dog bed cheat sheet with 8 steps to make a no-sew fleece bed with tied knots.',
 pin=dict(layout='tips', category='diy', art='puppy', title='*DIY Dog Bed* Without Sewing', subtitle='Two pieces of fleece, scissors and one hour.',
  tips=[['Measure your dog','Curled up asleep, then add 12 inches each way.'],['Cut two fleece pieces','Same size; wash them first so they’re soft.'],['Lay them together','Soft sides facing out, edges lined up.'],['Cut out the corners','A 4-inch square from each corner.'],['Cut the fringe','Strips 1 inch wide and 4 inches long.'],['Tie three sides','Double-knot each top strip to the one below.'],['Stuff it flat','An old pillow or a folded duvet works well.'],['Tie the last side','Untie it later to wash the cover.']],
  note='Not for dogs who eat fabric: tie the knots short and check them often.'))

add(board=B_KIT, keyword='cat sleeping', file='cat-sleeping-positions',
 title='Cat Sleeping Positions: 8 Poses and What They Say',
 desc='Cat sleeping positions can tell you a lot: the tight curl keeps warmth in, the loaf is a light nap, a belly-up sprawl shows real trust and a paw over the face blocks the light. Eight common poses explained. Save it and see which one your cat picks tonight! #catsleeping #catsleepingpositions #catbehaviour #catfacts #catlover',
 alt='Cat sleeping positions cheat sheet with 8 poses and what each one usually means.',
 pin=dict(layout='tips', category='kitten', art='kitten', title='*Cat Sleeping* Positions', subtitle='8 common poses and what they usually mean.',
  tips=[['The curl','Nose to tail: keeping warm and cosy.'],['The loaf','Paws tucked in: a light nap, ready to move.'],['Belly up','Very relaxed. It’s trust, not a tummy-rub invite.'],['Side sprawl','Deep sleep, and feeling safe at home.'],['Paw over the face','Blocking the light: do not disturb.'],['One eye open','Half asleep, still keeping watch.'],['The sploot','Back legs stretched out, often to cool down.'],['On top of you','Warmth, your smell and good company.']],
  note='Hunched, hiding or sleeping much more than usual? Call your vet.'))

# ---------- Tue 29 Dec ----------
add(board=B_TRAIN, keyword='puppy training tips', file='puppy-socialisation-checklist',
 title='Puppy Training Tips: Socialisation Checklist (8 to 16 Weeks)',
 desc='Puppy training tips start with socialisation: let your pup calmly meet new people, sounds, surfaces and places before about 16 weeks. This checklist has 16 gentle firsts to tick off, always with treats and never forced. Ask your vet about safe places before all the jabs. Save it! #puppytrainingtips #puppysocialisation #puppytraining #newpuppy #puppychecklist',
 alt='Puppy training tips checklist for socialisation with people, sounds, surfaces and places to tick off.',
 pin=dict(layout='checklist', category='training', art='puppy', title='Puppy *Social* Checklist', subtitle='16 gentle firsts for 8 to 16 weeks. Ask your vet where it’s safe to go before all the jabs.',
  groups=[{'name':'People','items':['Someone in a hat','Calm children','A person with a beard','Umbrella or walking stick']},
   {'name':'Sounds','items':['Vacuum, far away','Doorbell, low volume','Traffic from your arms','Thunder sounds, quietly']},
   {'name':'Surfaces & touch','items':['Grass, tiles and carpet','A wobbly cushion','Paws and ears handled','Collar and harness on']},
   {'name':'Places & animals','items':['Short car rides','The vet, just for treats','A friendly, vaccinated dog','A café, on your lap']}]))

add(board=B_TREATS, keyword='bone broth for dogs', file='bone-broth-for-dogs',
 title='Bone Broth for Dogs: Simple Slow Cooker Recipe',
 desc='Bone broth for dogs is a warm winter topper: simmer chicken, carrot and celery in plain water for 8 hours, strain out every bone and skim off the fat. Never add onion, garlic or salt. Freeze it in cubes and thaw one over dinner. Save this recipe for a cold day! #bonebrothfordogs #dogfoodtopper #homemadedogtreats #dogbroth #winterdogcare',
 alt='Bone broth for dogs recipe card made in a slow cooker with chicken, carrots, celery and water in 6 steps.',
 pin=dict(layout='recipe', category='treats', art='bowl', title='*Bone Broth* for Dogs', stepsTitle='How to make it', subtitle='A warm winter topper from the slow cooker.',
  chips=[['Prep','15 min'],['Cook','8 hours'],['Makes','about 6 cups']], ingTitle='You need',
  ingredients=[['4','lb chicken wings, backs or legs'],['2','carrots, chopped'],['2','celery stalks, chopped'],['6','cups water, or enough to cover']],
  steps=['Put everything in the slow cooker','Cook on low for *8 hours*, lid on','Strain twice; *throw away every bone*','Chill 3–4 hours, then *skim off the fat*','Freeze in an ice cube tray','Fridge *3 days*, freezer 3 months'],
  note='No onion, garlic, leek or salt. Cooked bones are never safe to chew.'))

add(board=B_KIT, keyword='cat tail', file='cat-tail-language',
 title='Cat Tail Language: Happy, Unsure and Back-Off Signs',
 desc='Cat tail signals are easy to read once you know them: straight up means hello, a hooked tip means friendly, a puffed tail means frightened and a fast swish means stop. A cheat sheet of happy, back-off and unsure signs. Save it and watch your cat talk! #cattail #catbodylanguage #catbehaviour #cattips #newcat',
 alt='Cat tail language cheat sheet showing happy signs, back-off signs and unsure signs.',
 pin=dict(layout='safelist', category='kitten', art='kitten', title='*Cat Tail* Language', subtitle='What your cat is saying before the meow.',
  safeTitle='Happy to see you', safe=[{'name':'Straight up','tip':'hello, I’m glad you’re here'},{'name':'Hooked tip','tip':'friendly and curious'},{'name':'Up and quivering','tip':'very excited to see you'},{'name':'Wrapped around you','tip':'a cat-style hug'},{'name':'Low and loose','tip':'calm and relaxed'}],
  neverTitle='Please back off', never=[{'name':'Puffed up','tip':'frightened; give space'},{'name':'Fast swishing','tip':'annoyed; stop stroking'},{'name':'Thumping','tip':'a clear last warning'},{'name':'Tucked under','tip':'scared or very worried'},{'name':'Arched back, tail up','tip':'trying to look bigger'}],
  carefulTitle='Watch and wait', careful=[{'name':'Tip twitch','tip':'focused or irritated'},{'name':'Slow sway','tip':'ready to pounce'},{'name':'Held halfway','tip':'not sure yet'}],
  note='Tail suddenly limp, or sore to touch? Call your vet.'))

add(board=B_NAMES, keyword='orange cat names', file='orange-cat-names',
 title='Orange Cat Names: 36 Warm, Foodie and Funny Ideas',
 desc='Orange cat names for your little ball of sunshine: 36 ideas from Marmalade, Clementine and Nacho to Ember, Saffron and Sir Purrcy. Great for ginger boys and girls, tabby or plain. Save your favourites and let your cat choose! #orangecatnames #orangecat #gingercat #catnames #kittennames',
 alt='Orange cat names list with 36 foodie, sunny and funny ideas for ginger cats and kittens.',
 pin=dict(layout='names', category='names', art='kitten', title='*Orange Cat* Names', subtitle='36 ideas for ginger boys and girls.',
  groups=[{'name':'Good enough to eat','items':['Marmalade','Clementine','Nacho','Apricot','Cheddar','Mango','Pumpkin','Paprika','Satsuma','Peaches','Turmeric','Kumquat']},
   {'name':'Sun & fire','items':['Ember','Sunny','Blaze','Amber','Rusty','Copper','Sol','Phoenix','Marigold','Saffron','Maple','Sunset']},
   {'name':'Big personality','items':['Sir Purrcy','Tigger','Ginger','Weasley','Archie','Carrot Top','Rory','Simba','Tango','Fanta','Bengal','Dorito']}],
  note='Fun fact: about 8 in 10 orange cats are boys.'))

# ---------- Wed 30 Dec ----------
add(board=B_SAFE, keyword='happy new year cats', file='new-year-cat-safety',
 title='Happy New Year Cats: Party Safety Do’s and Don’ts',
 desc='Happy new year cats are the ones with a quiet room, a full water bowl and no party poppers: streamers, ribbon, balloons and cocktails are the hidden dangers of the night. Here is what to set up, what to keep away and what to watch. Save it before the party starts! #happynewyearcats #catsafety #newyearseve #petsafety #indoorcat',
 alt='Happy new year cats party safety cheat sheet with what to set up, what to keep away and what to watch.',
 pin=dict(layout='safelist', category='safety', art='kitten', title='*New Year* Cat Safety', subtitle='Hosting a party? Set this up before guests arrive.',
  safeTitle='Set up first', safe=[{'name':'A quiet room','tip':'door shut, sign on it'},{'name':'Litter, water, bed','tip':'all in that room'},{'name':'A box to hide in','tip':'with a blanket on top'},{'name':'Soft music or TV','tip':'to cover the bangs'},{'name':'Microchip checked','tip':'your phone number is right'}],
  neverTitle='Keep away', never=[{'name':'Streamers, ribbon','tip':'dangerous if swallowed'},{'name':'Balloons','tip':'and bits of burst ones'},{'name':'Alcohol','tip':'clear glasses quickly'},{'name':'Onion or garlic dips','tip':'toxic to cats'},{'name':'Lilies in bouquets','tip':'deadly, even the pollen'}],
  carefulTitle='Watch out for', careful=[{'name':'Front door','tip':'guests let cats slip out'},{'name':'Candles','tip':'tails and flames'},{'name':'Party poppers','tip':'loud and stringy'}],
  note='Ate something risky? Call your vet or ASPCA Poison Control: (888) 426-4435.'))

add(board=B_TRAIN, keyword='scared dog', file='help-a-scared-dog',
 title='Scared Dog? 8 Kind Ways to Help Them Feel Safe',
 desc='Scared dog at home? Start with more distance, a safe den, calm body language and letting your dog choose to come closer. Comfort won’t make fear worse, but forcing will. Eight kind steps for noises, strangers and new places. Save it for the next worried day! #scareddog #nervousdog #anxiousdog #dogbehaviour #dogtrainingtips',
 alt='Scared dog cheat sheet with 8 kind ways to help a nervous dog feel safe.',
 pin=dict(layout='tips', category='training', art='puppy', title='Help a *Scared Dog*', subtitle='8 kind ways to build confidence, step by step.',
  tips=[['Spot the early signs','Lip licking, yawning, tucked tail, wide eyes.'],['Add distance','Move away from the scary thing first.'],['Make a safe den','A covered crate or a corner nobody enters.'],['Let them choose','Never pull them closer or hold them there.'],['Get small','Turn sideways, crouch and look away.'],['Scary thing = chicken','A treat each time it appears, far away.'],['Comfort is fine','A calm voice does not reward fear.'],['Keep days predictable','Same walks, meals and bedtime.']],
  note='Sudden or severe fear? Ask your vet or a certified behaviourist.'))

add(board=B_TREATS, keyword='treats for dogs', file='turkey-dog-meatballs',
 title='Treats for Dogs: Mini Turkey Meatballs, 4 Ingredients',
 desc='Treats for dogs that smell like dinner: lean turkey mince, grated carrot, oats and an egg, rolled into mini meatballs and baked at 375°F for 20 minutes. About 40 soft bites, ready for the freezer. No onion, garlic or salt. Save this recipe for batch-baking day! #treatsfordogs #dogmeatballs #homemadedogtreats #turkeydogtreats #dogtreatrecipes',
 alt='Treats for dogs recipe card for mini turkey meatballs with 4 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='bowl', title='*Mini Turkey* Meatballs', subtitle='4 ingredients, soft, and easy to freeze.',
  chips=[['Prep','15 min'],['Bake','20 min'],['Makes','about 40']], ingTitle='You need',
  ingredients=[['1','lb plain, lean turkey mince'],['½','cup finely grated carrot'],['½','cup rolled oats'],['1','egg']],
  steps=['Heat oven to *375°F (190°C)*; line a tray','Mix everything in a bowl','Roll into *1-inch* balls with wet hands','Bake *20 min*, to 165°F in the middle','Cool fully, then cut up for small dogs','Fridge 3 days, freezer *3 months*'],
  note='Use plain mince, never sausage meat or anything with onion or garlic.'))

add(board=B_DIY, keyword='brain games for dogs', file='scent-games-for-dogs',
 title='Brain Games for Dogs: 8 Easy Scent Games at Home',
 desc='Brain games for dogs work best through the nose: try which hand, find it, a scent trail, a box search and hide and seek. Ten minutes of sniffing can settle a busy dog better than another lap of the garden. Sorted from easy to tricky. Save these for a rainy day! #braingamesfordogs #scentgames #nosework #dogenrichment #dogtips',
 alt='Brain games for dogs cheat sheet with 8 easy scent games to play at home, from easy to tricky.',
 pin=dict(layout='tips', category='diy', art='puppy', title='8 *Scent Games* for Dogs', subtitle='Brain work for the nose, from easy to tricky.',
  tips=[['Which hand?','Treat in one fist; let them sniff it out.'],['Find it!','Drop treats on the floor, one at a time.'],['Garden scatter','Throw a handful of kibble in the grass.'],['Box search','Ten open boxes, only one with a treat.'],['Scent trail','Tiny treats in a line to a big reward.'],['Room search','Hide five treats while they wait outside.'],['Find the toy','Name it, show it, hide it, send them.'],['Hide and seek','You hide, call once and wait quietly.']],
  note='Use part of their daily food, so the extra treats don’t add up.'))

# ---------- Thu 31 Dec ----------
add(board=B_SAFE, keyword='foods dogs can eat', file='foods-dogs-can-eat',
 title='Foods Dogs Can Eat: Safe Snacks and Never Foods',
 desc='Foods dogs can eat from your kitchen: carrot sticks, green beans, blueberries, plain cooked chicken and plain pumpkin. Keep grapes, raisins, onion, garlic, chocolate, xylitol and macadamia nuts well away. A quick cheat sheet for the whole family. Save it and stick it on the fridge! #foodsdogscaneat #dogsafefoods #toxicfoodsfordogs #dogsafety #dogfood',
 alt='Foods dogs can eat cheat sheet with safe snacks, foods never to give and foods for small amounts only.',
 pin=dict(layout='safelist', category='safety', art='bowl', title='Safe *Foods Dogs* Can Eat', subtitle='Plain, small pieces only. Stick it on the fridge.',
  safeTitle='Safe snacks', safe=[{'name':'Carrot sticks','tip':'raw or cooked'},{'name':'Green beans','tip':'plain, no salt'},{'name':'Blueberries','tip':'a few at a time'},{'name':'Cooked chicken','tip':'no skin or bones'},{'name':'Plain pumpkin','tip':'never pie filling'}],
  neverTitle='Never', never=[{'name':'Grapes, raisins','tip':'can harm the kidneys'},{'name':'Onion, garlic','tip':'raw, cooked or powder'},{'name':'Chocolate','tip':'dark is the worst'},{'name':'Xylitol','tip':'in gum and some peanut butter'},{'name':'Macadamia nuts','tip':'even a few'}],
  carefulTitle='Only a little', careful=[{'name':'Cheese','tip':'high in fat and salt'},{'name':'Peanut butter','tip':'xylitol-free only'},{'name':'Apple','tip':'no core, no seeds'}],
  note='Ate something toxic? Call your vet or ASPCA Poison Control: (888) 426-4435.'))

add(board=B_TREATS, keyword='dog pancakes', file='dog-pancakes',
 title='Dog Pancakes: 3-Ingredient Yogurt Mini Stack',
 desc='Dog pancakes for a lazy New Year’s brunch: plain yogurt, oat flour and an egg, cooked in a dry non-stick pan for about 2 minutes a side. Makes around 12 mini pancakes, no sugar, no syrup and no butter. Let them cool before serving. Save it for your next breakfast together! #dogpancakes #pancakesfordogs #homemadedogtreats #dogbreakfast #dogtreatrecipes',
 alt='Dog pancakes recipe card for a mini stack made with yogurt, oat flour and egg in 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='Mini *Dog Pancakes*', subtitle='3 ingredients, ready in 15 minutes.',
  chips=[['Prep','5 min'],['Cook','10 min'],['Makes','about 12']], ingTitle='You need',
  ingredients=[['½','cup plain, unsweetened yogurt'],['½','cup oat flour'],['1','egg']],
  steps=['Whisk the egg and the yogurt','Stir in the oat flour; rest *5 min*','Warm a *dry non-stick pan* on medium-low','Drop in *1 tablespoon* for each pancake','Cook about *2 min* a side, until set','Cool fully; fridge *3 days*'],
  note='No syrup, sugar or butter. Check the yogurt label for xylitol.'))

add(board=B_DIY, keyword='handmade cat toys', file='cat-food-puzzles',
 title='Handmade Cat Toys: 8 DIY Food Puzzles, Easy to Hard',
 desc='Handmade cat toys that feed and entertain: an egg box feeder, a tube pyramid, a paw-hole shoebox and more, all from clean recycling. Food puzzles slow down fast eaters and give indoor cats a job to do. Start easy and build up. Save these 8 for a rainy weekend! #handmadecattoys #catpuzzle #catenrichment #diycattoys #indoorcat',
 alt='Handmade cat toys cheat sheet with 8 DIY food puzzles from clean recycling, sorted from easy to hard.',
 pin=dict(layout='tips', category='diy', art='kitten', title='DIY Cat *Food Puzzles*', subtitle='8 handmade toys, sorted from easy to hard.',
  tips=[['Ice cube tray','One bit of kibble in each hole.'],['Egg box feeder','Lid off; a few pieces in every cup.'],['Paper cup hunt','Four cups on their sides, food in two.'],['Paper parcel','Fold kibble into a twist of plain paper.'],['Tube pyramid','Glue six card tubes in a stack; dry well.'],['Paw-hole shoebox','Cut 2-inch holes in the lid, food inside.'],['Rolling tube','Fold the ends shut, cut two kibble-size holes.'],['Two-level box','Holes in a card shelf drop food below.']],
  note='Use non-toxic glue and stay close while your cat plays.'))

add(board=B_NAMES, keyword='black dog names', file='black-dog-names',
 title='Black Dog Names: 36 Bold, Starry and Sweet Ideas',
 desc='Black dog names for a pup with a shiny midnight coat: 36 ideas from Bear, Ranger and Onyx to Comet, Galaxy, Mocha and Truffle. Bold, starry or sweet, for boys and girls. Say each one out loud before you pick. Save your favourites for later! #blackdognames #blackdog #dognames #puppynames #blacklab',
 alt='Black dog names list with 36 bold, starry and sweet ideas for boy and girl dogs.',
 pin=dict(layout='names', category='names', art='puppy', title='*Black Dog* Names', subtitle='36 bold, starry and sweet ideas.',
  groups=[{'name':'Bold & strong','items':['Bear','Ranger','Onyx','Diesel','Coal','Raven','Zorro','Slate','Titan','Jett','Storm','Harley']},
   {'name':'Night sky','items':['Comet','Galaxy','Luna','Nova','Orion','Astro','Twilight','Cosmo','Stella','Eclipse','Nebula','Midnight']},
   {'name':'Dark & sweet','items':['Mocha','Truffle','Cola','Oreo','Bean','Brownie','Guinness','Olive','Fig','Cocoa','Pepper','Plum']}],
  note='Tip: a bright collar helps people see a black dog at dusk.'))

# ---------- Fri 1 Jan ----------
add(board=B_SAFE, keyword='healthy pets', file='new-year-pet-goals',
 title='Healthy Pets: 16 Small New Year Goals for Dogs and Cats',
 desc='Healthy pets come from small habits, not big resolutions: book the yearly vet check, measure meals, play for 10 minutes a day and update the microchip. Here are 16 easy New Year goals for dogs and cats, sorted into four groups. Save it and tick off one a week! #healthypets #petcare #newyeargoals #dogcare #catcare',
 alt='Healthy pets checklist with 16 small New Year goals for health, food, fun and safety.',
 pin=dict(layout='checklist', category='dogcare', art='puppy', title='*New Year* Pet Goals', subtitle='16 small habits for happier dogs and cats.',
  groups=[{'name':'Health','items':['Book the yearly vet check','Start brushing teeth','Weigh once a month','Check coat and skin weekly']},
   {'name':'Food','items':['Measure every meal','Fewer, smaller treats','Wash bowls every day','Fresh water, twice a day']},
   {'name':'Fun','items':['10 minutes of play a day','One new trick a month','Swap toys every week','A slow, sniffy walk']},
   {'name':'Safety','items':['Update the microchip','Check collar and ID tag','Pack a first aid kit','Save the vet’s number']}]))

add(board=B_KIT, keyword='dogs and cats together', file='introduce-kitten-to-dog',
 title='Dogs and Cats Together: How to Introduce a Kitten to a Dog',
 desc='Dogs and cats together can work if you go slowly: separate rooms first, then swap scents, meet through a gate and only then share a room with the dog on a lead. Move on only when both are calm, even if it takes weeks. Save this step-by-step plan for homecoming day! #dogsandcatstogether #newkitten #kittencare #dogandcat #kittentips',
 alt='Dogs and cats together plan showing how to introduce a kitten to a dog in 5 slow stages.',
 pin=dict(layout='schedule', category='kitten', art='kitten', title='*Kitten Meets Dog*, Slowly', subtitle='Five stages. Move on only when both are calm.',
  rows=[{'age':'1','unit':'apart','points':['Kitten in their *own room*','Door closed for a few days','Walk the dog before each session']},
   {'age':'2','unit':'scent','points':['*Swap blankets* between them','Feed on each side of the door']},
   {'age':'3','unit':'look','points':['Meet through a *gate or screen*','Under a minute at first','Treats for calm dogs']},
   {'age':'4','unit':'same room','points':['Dog *on a lead*, kitten free','High shelf or perch to escape to']},
   {'age':'5','unit':'daily life','points':['Short, *supervised* time together','Never alone until you’re sure']}],
  note='Staring, stiff or chasing? Go back one stage and ask a trainer.'))

add(board=B_TREATS, keyword='dog muffins', file='courgette-cheese-dog-muffins',
 title='Dog Muffins: Mini Courgette and Cheese, 4 Ingredients',
 desc='Dog muffins with a savoury twist: grated courgette (zucchini), a little cheddar, oat flour and two eggs, baked in a mini muffin tin at 350°F for 18 to 20 minutes. Makes about 18 soft minis, good for older dogs too. Save this easy recipe for your next bake! #dogmuffins #pupmuffins #homemadedogtreats #dogtreatrecipes #bakingfordogs',
 alt='Dog muffins recipe card for mini courgette and cheese muffins with 4 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='Courgette *Dog Muffins*', subtitle='Soft, savoury minis with a little cheese.',
  chips=[['Prep','10 min'],['Bake','18–20 min'],['Makes','about 18']], ingTitle='You need',
  ingredients=[['1','cup grated courgette (zucchini)'],['¼','cup grated cheddar'],['1','cup oat flour'],['2','eggs']],
  steps=['Heat oven to *350°F (175°C)*','Squeeze the courgette dry in a towel','Beat the eggs; mix in everything else','Fill a greased *mini muffin tin*','Bake *18–20 min* until firm','Cool; fridge 4 days, freezer *2 months*'],
  note='Cheese is rich: start with half a muffin for a small dog.'))

add(board=B_TRAIN, keyword='rescue dogs', file='rescue-dog-3-3-3',
 title='Rescue Dogs and the 3-3-3 Rule: 3 Days, 3 Weeks, 3 Months',
 desc='Rescue dogs need time, and the 3-3-3 rule is a simple guide: about 3 days to calm down, 3 weeks to learn your routine and 3 months to feel at home. See what to expect and what to do at each stage. Every dog is different, so go at their pace. Save it before adoption day! #rescuedogs #333rule #adoptadog #newdog #dogtrainingtips',
 alt='Rescue dogs 3-3-3 rule guide with what to expect and do in the first 3 days, 3 weeks and 3 months.',
 pin=dict(layout='schedule', category='training', art='puppy', title='The *3-3-3 Rule* for Rescue Dogs', subtitle='What to expect, and how to help.',
  rows=[{'age':'Before','unit':'day one','points':['One *quiet room* with a bed','Find out what they eat now']},
   {'age':'3','unit':'days to calm','points':['May *hide, sleep* or not eat much','No visitors, no big trips','Short walks on a secure lead']},
   {'age':'3','unit':'weeks to settle','points':['Learns your *routine*','True habits start to show','Begin easy, reward-based training']},
   {'age':'3','unit':'months to bond','points':['*Trust* and a real bond','Join a class, meet new friends']},
   {'age':'Always','unit':'their pace','points':['Some dogs need much *longer*','Reward every brave moment']}],
  note='Not eating for a full day, or unwell? Call your vet.'))

# ---------- Sat 2 Jan ----------
add(board=B_DIY, keyword='dogs in snow', file='snow-day-dog-games',
 title='Dogs in Snow: 8 Snow Day Games They’ll Love',
 desc='Dogs in snow don’t need fancy toys: build a snow maze, bury a favourite toy, chase soft snowballs or colour treat spots with a little carrot water. Keep it to 10 or 15 minutes, then dry paws and warm up. Save these 8 easy games for the next snow day! #dogsinsnow #snowdog #snowday #dogenrichment #winterdog',
 alt='Dogs in snow cheat sheet with 8 easy snow day games to play in the garden.',
 pin=dict(layout='tips', category='diy', art='puppy', title='8 *Snow Day* Dog Games', subtitle='Easy garden fun, 10 to 15 minutes at a time.',
  tips=[['Snow maze','Dig paths with a shovel; hide treats inside.'],['Buried toy','Cover a bright toy and say “find it”.'],['Catch the snowball','Soft, loose snow only; never icy balls.'],['Footprint trail','Drop a treat in every third boot print.'],['Snow hurdles','Low piles to step over, not to leap.'],['Treat igloos','Three little domes, one with a prize.'],['Dig box','One loose heap where digging is allowed.'],['Carrot water art','Pour a trail of carrot water to sniff.']],
  note='Shivering or lifting paws? Go in. Wipe off road salt, never let them lick it.'))

add(board=B_PUP, keyword='dog grooming', file='brushing-by-coat-type',
 title='Dog Grooming: How Often to Brush Every Coat Type',
 desc='Dog grooming starts with the right brush: once a week for short coats, two or three times a week for double coats and every day for long or curly ones. See which tool to use for each coat and what to avoid. Save this brushing guide and keep the fur off the sofa! #doggrooming #dogbrushing #dogcare #doggroomingtips #doodlegrooming',
 alt='Dog grooming guide showing how often to brush short, double, long, curly and wiry coats and which brush to use.',
 pin=dict(layout='schedule', category='dogcare', art='puppy', title='*Brushing* by Coat Type', subtitle='How often, and which brush to use.',
  rows=[{'age':'Short','unit':'once a week','points':['Beagle, Boxer, Dachshund','*Rubber mitt* or soft bristle brush']},
   {'age':'Double','unit':'2–3 a week','points':['Husky, Labrador, Corgi','*Undercoat rake*, then a slicker','Daily in shedding season']},
   {'age':'Long','unit':'every day','points':['Yorkie, Maltese, Shih Tzu','*Pin brush*, then a metal comb']},
   {'age':'Curly','unit':'every day','points':['Poodle, Doodle, Bichon','*Slicker* to the skin, then a comb','Trim every 4–8 weeks']},
   {'age':'Wiry','unit':'1–2 a week','points':['Schnauzer, many terriers','*Slicker* and comb for the beard']}],
  note='Never shave a double coat or cut out mats with scissors: ask a groomer.'))

add(board=B_TREATS, keyword='liver treats for dogs', file='liver-brownies-for-dogs',
 title='Liver Treats for Dogs: Tiny Baked Liver Brownies',
 desc='Liver treats for dogs are top training rewards: blend chicken livers with an egg and oat flour, bake at 350°F for 25 minutes and cut into tiny cubes. One tray makes about 80. Liver is very rich, so a few small pieces a day are plenty. Save this one for recall practice! #livertreatsfordogs #dogtrainingtreats #homemadedogtreats #dogtreatrecipes #livertreats',
 alt='Liver treats for dogs recipe card for tiny baked liver brownies with 3 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Liver Brownies* for Dogs', subtitle='A high-value reward: about 80 tiny cubes.',
  chips=[['Prep','10 min'],['Bake','25 min'],['Makes','about 80']], ingTitle='You need',
  ingredients=[['1','lb chicken livers, rinsed'],['1½','cups oat flour'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tin','Blend the livers and egg until smooth','Stir in the oat flour','Spread *½ inch* thick in the tin','Bake *25 min*, until no pink is left','Cool, cut tiny; freeze for *2 months*'],
  note='Liver is rich in vitamin A: a few tiny cubes a day, not every day.'))

add(board=B_NAMES, keyword='names for white cats', file='white-cat-names',
 title='Names for White Cats: 36 Snowy, Soft and Sweet Ideas',
 desc='Names for white cats, from snowy to sweet: 36 ideas like Blizzard, Aspen, Pearl, Opal, Mochi and Coconut. Lovely for a winter kitten or a fluffy white rescue, boy or girl. Save your favourites and try two or three for a few days! #namesforwhitecats #whitecat #whitecatnames #catnames #kittennames',
 alt='Names for white cats list with 36 snowy, elegant and sweet ideas for boys and girls.',
 pin=dict(layout='names', category='names', art='kitten', title='*White Cat* Names', subtitle='36 snowy, soft and sweet ideas.',
  groups=[{'name':'Snow & sky','items':['Blizzard','Aspen','Frost','Snowy','Cloud','Yuki','Alaska','Flurry','Moon','Crystal','Polar','Elsa']},
   {'name':'Soft & elegant','items':['Pearl','Opal','Ivory','Bianca','Blanche','Lily','Angel','Dove','Duchess','Gwen','Alba','Silk']},
   {'name':'Sweet & tasty','items':['Mochi','Coconut','Sugar','Vanilla','Marshmallow','Tofu','Meringue','Nougat','Milky','Cotton','Macaron','Feta']}],
  note='Did you know? White cats with blue eyes are more often deaf.'))

# ---------- Sun 3 Jan ----------
add(board=B_SAFE, keyword='dog walk', file='winter-dog-walk-temperature',
 title='Dog Walk in Winter: How Cold Is Too Cold?',
 desc='Dog walk or stay in? Most dogs are fine above 45°F, small and thin-coated dogs struggle below freezing, and below 20°F every dog is at risk of frostbite and hypothermia on a long outing. A simple temperature guide with paw tips. Save it for the cold months! #dogwalk #winterdogwalk #dogsafety #winterdogcare #dogcare',
 alt='Dog walk temperature guide for winter showing when it is too cold for dogs and what to do.',
 pin=dict(layout='schedule', category='safety', art='puppy', title='*Too Cold* for a Dog Walk?', subtitle='A simple temperature guide for winter days.',
  rows=[{'age':'45°F +','unit':'7°C and up','points':['Fine for *most dogs*','Enjoy your normal walk']},
   {'age':'32–45°F','unit':'0 to 7°C','points':['*Coat* for small or thin-coated dogs','Watch puppies and older dogs']},
   {'age':'20–32°F','unit':'−7 to 0°C','points':['*Shorter* walks, then warm up','Risky for small, young or old dogs']},
   {'age':'< 20°F','unit':'below −7°C','points':['*Quick potty trip* only','Frostbite risk for every dog','Play indoors instead']},
   {'age':'After','unit':'every walk','points':['Rinse off *salt*, dry between toes','Check for ice balls and cracks']}],
  note='Shivering, slow or confused? Warm up and call your vet.'))

add(board=B_TRAIN, keyword='training puppies', file='puppy-recall-steps',
 title='Training Puppies to Come When Called: 8 Recall Steps',
 desc='Training puppies to come when called starts indoors: pick one cue, pay with the best treats, play the two-person game and add a long line before you try the park. Never call your pup for anything they dislike. Save these 8 steps and practise a little every day! #trainingpuppies #puppyrecall #recalltraining #puppytraining #dogtrainingtips',
 alt='Training puppies to come when called, a cheat sheet with 8 recall steps from indoors to the park.',
 pin=dict(layout='tips', category='training', art='puppy', title='Teach a Perfect *Recall*', subtitle='8 steps, from your kitchen to the park.',
  tips=[['Pick one cue','“Come!” or a whistle, the same for everyone.'],['Start up close','Say it one step away, then treat at once.'],['Pay like a jackpot','Chicken or cheese, only for recall.'],['Two-person game','Call back and forth across the room.'],['Run away','Puppies love to chase: be the fun one.'],['Touch the collar','Hold it gently, treat, then let them go.'],['Add a long line','Practise outside with 15 to 30 feet.'],['Never call to scold','Coming to you must always feel good.']],
  note='No off-lead time near roads until recall works every single time.'))

add(board=B_DIY, keyword='dog toy storage', file='dog-toy-storage-rotation',
 title='Dog Toy Storage: Sort, Store and Rotate Like a Pro',
 desc='Dog toy storage that keeps old toys exciting: sort by type, leave out only four or five, hide the rest in a lidded box and swap them every week. Plus a list of worn toys to throw away for safety. Save this checklist for your next tidy-up day! #dogtoystorage #dogtoys #toyrotation #dogenrichment #petorganisation',
 alt='Dog toy storage checklist for sorting, storing, rotating and throwing away dog toys.',
 pin=dict(layout='checklist', category='diy', art='biscuits', title='*Dog Toy* Storage Plan', subtitle='Rotate toys weekly and old ones feel new again.',
  groups=[{'name':'Sort by type','items':['Chew toys','Tug and fetch toys','Puzzle and food toys','Soft, cuddly toys']},
   {'name':'Store them well','items':['Low basket for daily toys','Lidded box for the rest','Food toys washed and dry','Tug toys out of reach']},
   {'name':'Rotate weekly','items':['Leave out only 4 or 5','One toy of each type','Swap every Sunday','Wash before you put away']},
   {'name':'Throw away','items':['Loose eyes or squeakers','Stuffing coming out','Cracked or sharp plastic','Small enough to swallow']}]))

add(board=B_PUP, keyword='old dog', file='senior-dog-care',
 title='Old Dog Care: 8 Ways to Make Home More Comfortable',
 desc='Old dog at home? Small changes make a big difference: rugs on slippery floors, a thicker bed, a ramp for the car, shorter walks more often and a night light. Vet checks twice a year help spot sore joints early. Save these 8 ideas for your grey-faced friend! #olddog #seniordog #seniordogcare #dogcare #dogcaretips',
 alt='Old dog care cheat sheet with 8 ways to make home more comfortable for a senior dog.',
 pin=dict(layout='tips', category='dogcare', art='puppy', title='Comfy Home for an *Old Dog*', subtitle='8 small changes for stiff legs and grey faces.',
  tips=[['Rugs on slippery floors','A safe path from bed to bowl to door.'],['A thicker bed','Memory foam, away from draughts.'],['Ramp or steps','For the car and the sofa; no jumping.'],['Shorter walks, more often','Two or three gentle ones beat one long one.'],['Night lights','Help fading eyes find the water bowl.'],['More potty breaks','Last thing at night and first thing too.'],['Keep nails short','Long nails make slipping worse.'],['Easy brain games','Sniffing keeps an older mind busy.']],
  note='See the vet twice a year. Slowing down can be pain, not just age.'))

assert len(P)==28, len(P)
