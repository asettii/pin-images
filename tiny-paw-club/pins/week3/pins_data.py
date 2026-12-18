# Paw Club weekly pins, 21 to 27 Dec 2026 (28 pins, no links)
# Week 3 of the calendar: new puppy for Christmas (puppy-proofing, first night, first 7 days, New Year's Eve fireworks prep)
# plus treats, DIY, care, training, names and kitten/cat care for new owners.
B_TREATS='Homemade Dog Treats'; B_XMAS='Christmas With Pets'; B_TRAIN='Dog Training Tips'
B_NAMES='Dog Names & Cat Names'; B_DIY='DIY Cat Toys & Dog Enrichment'
B_KIT='Kitten Care Tips for New Owners'; B_PUP='Puppy Care Tips for New Owners'; B_SAFE='Pet Safety Checklists & Printables'

P = []
def add(**k): P.append(k)

# ---------- Mon 21 Dec ----------
add(board=B_PUP, keyword='new puppy checklist', file='puppy-proof-home',
 title='New Puppy Checklist: How to Puppy-Proof Every Room',
 desc='New puppy checklist for a safe home: cover cords, lock away medicines and cleaners, move chocolate and grapes out of reach, close off the stairs and check the garden fence. Go room by room at puppy height before the big day. Save it before your puppy comes home! #newpuppychecklist #puppyproofing #newpuppy #puppycare #christmaspuppy',
 alt='New puppy checklist showing how to puppy-proof the living room, kitchen, hall and bathroom, and garden.',
 pin=dict(layout='checklist', category='puppy', art='puppy', title='*Puppy-Proof* Your Home', subtitle='Get down to puppy height and check every room.',
  groups=[{'name':'Living room','items':['Cover or lift cords','Shoes and toys away','Block gaps behind sofas','Batteries out of reach']},
   {'name':'Kitchen','items':['Bin with a locking lid','Chocolate and grapes up high','Cleaners behind a latch','Handbags off the floor']},
   {'name':'Hall & bathroom','items':['Baby gate on the stairs','Toilet lid down','Medicines locked away','Laundry off the floor']},
   {'name':'Garden','items':['No gaps in the fence','Toxic plants removed','Slug bait and tools away','Pond or pool covered']}]))

add(board=B_TREATS, keyword='pumpkin dog treats recipe', file='soft-pumpkin-oat-cookies',
 title='Pumpkin Dog Treats Recipe: Soft Oat Cookies With No Flour',
 desc='Pumpkin dog treats recipe with no flour and no rolling pin: pure pumpkin purée, rolled oats and an egg make about 24 soft cookies. Scoop, flatten and bake at 350°F for 15 to 18 minutes. Use plain pumpkin, never pie filling. Save this easy recipe for baking day! #pumpkindogtreatsrecipe #pumpkindogtreats #homemadedogtreats #softdogtreats #dogtreatrecipes',
 alt='Pumpkin dog treats recipe card for soft flourless oat cookies with 3 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='Soft *Pumpkin* Oat Cookies', subtitle='No flour, no rolling pin, 3 ingredients.',
  chips=[['Prep','10 min'],['Bake','15–18 min'],['Makes','about 24']], ingTitle='You need',
  ingredients=[['1','cup pure pumpkin purée'],['2','cups plain rolled oats'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Whisk the pumpkin and the egg','Stir in the oats; rest *5 min* to soften','Scoop *teaspoon-size* balls and flatten','Bake *15–18 min* until set underneath','Cool; fridge 5 days, freezer *3 months*'],
  note='Use pure pumpkin, not pie filling: it has sugar and spices.'))

add(board=B_DIY, keyword='cat house diy', file='diy-cardboard-cat-house',
 title='Cat House DIY: Turn a Cardboard Box Into a Cosy Den',
 desc='Cat house DIY for a rainy afternoon: one sturdy cardboard box, two round doorways, a fleece blanket and a scratch pad on the roof. Two exits help a shy cat feel safe. Eight easy steps and almost free. Save it for your next big delivery box! #cathousediy #diycathouse #cardboardcathouse #catdiy #catenrichment',
 alt='Cat house DIY cheat sheet with 8 steps to turn a cardboard box into a cosy indoor cat den.',
 pin=dict(layout='tips', category='diy', art='kitten', title='DIY *Cardboard* Cat House', subtitle='A cosy indoor den from one delivery box.',
  tips=[['Pick a sturdy box','Big enough for your cat to turn around in.'],['Strip it clean','Remove all tape, labels and staples.'],['Cut the front door','About 7 inches wide, with smooth edges.'],['Add a second exit','Cats feel safer with two ways out.'],['Cut a small window','A peep hole for watching the room.'],['Glue the flaps shut','Use non-toxic glue and let it dry fully.'],['Make the bed','A fleece blanket that smells of home.'],['Scratch pad on top','Lay corrugated card flat on the roof.']],
  note='For indoor use. Replace the box when it gets soggy or chewed.'))

add(board=B_NAMES, keyword='unique dog names', file='unique-dog-names',
 title='Unique Dog Names: 36 Ideas You Won’t Hear at the Park',
 desc='Unique dog names for a pup who stands out: 36 ideas from nature, myth and far-off places, like Bracken, Thistle, Orion, Saga, Kyoto and Oslo. Short names with clear sounds are easiest for your dog to learn. Save your favourites before you choose! #uniquedognames #dognames #puppynames #dognameideas #newpuppy',
 alt='Unique dog names list with 36 ideas inspired by nature, myths and stars, and places.',
 pin=dict(layout='names', category='names', art='puppy', title='*Unique* Dog Names', subtitle='36 ideas you won’t hear at every park.',
  groups=[{'name':'From nature','items':['Bracken','Thistle','Flint','Sorrel','Cedar','Briar','Tundra','Lark','Cove','Heath','Yarrow','Basalt']},
   {'name':'Myths & stars','items':['Orion','Saga','Juno','Vega','Osiris','Calypso','Odin','Lyra','Ajax','Selene','Draco','Altair']},
   {'name':'Far-off places','items':['Kyoto','Oslo','Cairo','Sienna','Lima','Zurich','Havana','Bergen','Malta','Quito','Nairobi','Dakar']}],
  note='Tip: one or two syllables are easiest for a dog to learn.'))

# ---------- Tue 22 Dec ----------
add(board=B_TRAIN, keyword='potty training puppy', file='potty-training-puppy',
 title='Potty Training Puppy: 8 Simple Rules That Work',
 desc='Potty training puppy rules that keep it simple: go out after every sleep, meal and play, use the same spot, wait quietly and reward within seconds. Watch for sniffing and circling, and never punish accidents. Save these 8 rules and stick them by the back door! #pottytrainingpuppy #housetraining #puppytraining #newpuppy #puppytips',
 alt='Potty training puppy cheat sheet with 8 simple rules for house training.',
 pin=dict(layout='tips', category='training', art='puppy', title='*Potty Training* Made Simple', subtitle='8 rules for fewer puddles and faster wins.',
  tips=[['After sleep, food and play','Straight outside every single time.'],['Every 1–2 hours by day','Young puppies can’t hold it for long.'],['Same spot, same door','The smell reminds them what to do.'],['Stand still and wait','Be boring for 5 minutes; no games yet.'],['Reward within 3 seconds','Treat outside, right after they finish.'],['Know the signs','Sniffing, circling or going quiet? Go now.'],['Clean with enzyme spray','Ordinary cleaners leave a smell behind.'],['Never punish accidents','It only teaches puppies to hide it.']],
  note='Sudden accidents or straining? Ask your vet.'))

add(board=B_TREATS, keyword='dog cookies', file='carrot-apple-dog-cookies',
 title='Dog Cookies: Crunchy Carrot and Apple, 4 Ingredients',
 desc='Dog cookies with a good crunch: grated carrot, unsweetened applesauce, oat flour and an egg. Roll, cut and bake at 350°F for 25 minutes, then let them dry in the cooling oven. About 35 small cookies with no added sugar or salt. Save this recipe for baking day! #dogcookies #homemadedogtreats #carrotdogtreats #dogtreatrecipes #bakingfordogs',
 alt='Dog cookies recipe card for crunchy carrot and apple cookies with 4 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Carrot Apple* Dog Cookies', subtitle='4 ingredients, about 35 crunchy cookies.',
  chips=[['Prep','15 min'],['Bake','25 min'],['Makes','about 35']], ingTitle='You need',
  ingredients=[['1','cup finely grated carrot'],['½','cup unsweetened applesauce'],['2½','cups oat flour, plus extra to roll'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mix the carrot, applesauce and egg','Stir in the oat flour to a firm dough','Roll *¼ inch* thick and cut small shapes','Bake *25 min*; dry in the cooling oven','Cool; fridge 1 week, freezer *3 months*'],
  note='Check the applesauce label: no added sugar and no xylitol.'))

add(board=B_PUP, keyword='dog bath', file='dog-bath-steps',
 title='Dog Bath Time: 8 Steps for a Calm, Clean Dog',
 desc='Dog bath time goes better with a plan: brush first, lay a non-slip mat, use lukewarm water and dog shampoo, rinse until the water runs clear and dry well. Keep water out of the eyes and ears. Save these 8 calm steps for the next muddy walk! #dogbath #doggrooming #dogcare #dogbathtime #dogtips',
 alt='Dog bath cheat sheet with 8 steps for a calm bath at home, from brushing to drying.',
 pin=dict(layout='tips', category='dogcare', art='puppy', title='Calm *Dog Bath* in 8 Steps', subtitle='Less splash, less stress, one clean dog.',
  tips=[['Brush first','Wet knots turn into tight mats.'],['Set everything out','Towels, shampoo and treats within reach.'],['Non-slip mat','Slipping is what scares most dogs.'],['Lukewarm water','Test it on your wrist, like a baby’s bath.'],['Wet from the neck back','Leave the head until last.'],['Dog shampoo only','Human shampoo can dry out their skin.'],['Face with a damp cloth','Keep water out of the eyes and ears.'],['Rinse twice, dry well','Pat with towels and keep them warm.']],
  note='Sore, red or very itchy skin? Skip the bath and ask your vet.'))

add(board=B_KIT, keyword='how to take care of kittens', file='kitten-first-week',
 title='How to Take Care of Kittens: A Gentle First Week Plan',
 desc='How to take care of kittens in the first week: start with one quiet room, let them come to you, keep the same food, play in short bursts and open up the house slowly. Book a vet check early on. A calm day-by-day plan for new owners. Save it for homecoming day! #howtotakecareofkittens #newkitten #kittencare #kittentips #kittenfirstweek',
 alt='How to take care of kittens in the first week, a day-by-day plan from day 1 to day 7.',
 pin=dict(layout='schedule', category='kitten', art='kitten', title='*Kitten’s* First Week at Home', subtitle='A gentle plan, one small step at a time.',
  rows=[{'age':'1','unit':'day','points':['*One quiet room*, carrier left open','Show the litter tray and water','Let them hide; sit nearby']},
   {'age':'2–3','unit':'days','points':['Same food as *before*','Short play with a wand toy','Stroke only if they come to you']},
   {'age':'4–5','unit':'days','points':['Book or visit the *vet*','Meet the family one by one','Touch paws and ears gently']},
   {'age':'6–7','unit':'days','points':['Explore *one new room* a day','Other pets: swap scents first']},
   {'age':'Always','unit':'every day','points':['Play, eat, then *sleep*','Scoop the tray daily']}],
  note='Skipping meals, or very sleepy and floppy? Call your vet.'))

# ---------- Wed 23 Dec ----------
add(board=B_PUP, keyword='new puppy', file='new-puppy-first-night',
 title='New Puppy First Night: A Calm Hour-by-Hour Plan',
 desc='New puppy first night nerves? Keep the evening quiet, put the crate next to your bed, take a last potty trip and answer night cries with a short, boring trip outside. A calm plan from evening to morning so everyone gets some sleep. Save it for the first night home! #newpuppy #puppyfirstnight #christmaspuppy #puppysleep #puppycare',
 alt='New puppy first night plan with steps for evening, bedtime, night and morning.',
 pin=dict(layout='schedule', category='puppy', art='puppy', title='Puppy’s *First Night* Home', subtitle='A calm plan from evening to morning.',
  rows=[{'age':'6 PM','unit':'dinner','points':['Same food as the *breeder or rescue*','Quiet house, no visitors']},
   {'age':'8 PM','unit':'wind down','points':['Gentle play, then a chew','Lights low, TV quiet']},
   {'age':'10 PM','unit':'bedtime','points':['Last *potty trip*, then bed','Crate or pen *next to your bed*','Blanket with a familiar smell']},
   {'age':'Night','unit':'1–2 trips','points':['Crying? Try a quick potty break','No play, no bright lights','A calm hand nearby helps']},
   {'age':'6 AM','unit':'morning','points':['*Outside first*, then praise','Breakfast and a short cuddle']}],
  note='A few tears are normal: your puppy has just left their family.'))

add(board=B_DIY, keyword='homemade dog toys', file='recycling-dog-toys',
 title='Homemade Dog Toys: 8 Puzzle Games From the Recycling Bin',
 desc='Homemade dog toys can come straight from the recycling bin: a muffin tin puzzle, an egg box treat hunt, rolled towel, cereal box parcel and a box full of paper. Remove tape, staples and lids, and stay close while your dog plays. Save these for a rainy day! #homemadedogtoys #diydogtoys #dogpuzzle #dogenrichment #boredombusters',
 alt='Homemade dog toys cheat sheet with 8 puzzle games made from boxes, tubes, tins and towels.',
 pin=dict(layout='tips', category='diy', art='bowl', title='Dog Toys From *Recycling*', subtitle='8 free puzzle games for clever noses.',
  tips=[['Muffin tin puzzle','Kibble in the cups, tennis balls on top.'],['Egg box hunt','Hide treats inside and close the lid.'],['Rolled towel','Sprinkle kibble, roll it up, let them unroll.'],['Box of paper','Drop treats into scrunched plain paper.'],['Cereal box parcel','Fold in a treat; let them rip it open.'],['Tube in a box','Stand card tubes upright, kibble inside.'],['Three-cup game','Hide a treat under one; which cup is it?'],['Box in a box','Nest three boxes with a prize in the last.']],
  note='Remove tape and staples. Stay close, and stop if your dog eats the card.'))

add(board=B_TREATS, keyword='frozen treats for dogs', file='apple-carrot-pupsicles',
 title='Frozen Treats for Dogs: 2-Ingredient Apple Carrot Pupsicles',
 desc='Frozen treats for dogs with just apple, carrot and water: blend, pour into an ice cube tray and freeze for 4 hours. Dairy-free, about 14 cubes, and a nice cool lick for teething puppies. Remove the apple core and every seed first. Save this easy pupsicle recipe! #frozentreatsfordogs #pupsicles #frozendogtreats #homemadedogtreats #teethingpuppy',
 alt='Frozen treats for dogs recipe card for 2-ingredient apple carrot pupsicles with 6 steps.',
 pin=dict(layout='recipe', category='treats', art='bowl', title='Apple Carrot *Pupsicles*', subtitle='2 ingredients plus water, dairy-free.',
  chips=[['Prep','10 min'],['Freeze','4 hours'],['Makes','about 14']], ingTitle='You need',
  ingredients=[['1','apple, cored, every seed removed'],['1','medium carrot, peeled'],['1','cup cold water']],
  steps=['Chop the apple and carrot small','Blend with the water until *very smooth*','Pour into an *ice cube tray*','Freeze for *4 hours* until solid','Pop out and store in a freezer bag','Serve *1–2 cubes*; keeps 2 months'],
  note='Small dogs and puppies: crush the cube first so it can’t be gulped.'))

add(board=B_TRAIN, keyword='dog barking', file='stop-dog-barking',
 title='Dog Barking: 8 Calm Ways to Get a Quieter House',
 desc='Dog barking always has a reason: a noise at the window, boredom, a knock at the door or a call for attention. Find the trigger first, then block the view, reward the quiet moments and teach a calm “enough” cue. Shouting only joins in. Save these 8 calm ways! #dogbarking #stopdogbarking #dogtrainingtips #dogbehaviour #dogtraining',
 alt='Dog barking cheat sheet with 8 calm ways to reduce barking at home.',
 pin=dict(layout='tips', category='training', art='puppy', title='Calm the *Barking*', subtitle='Find the reason first, then change the habit.',
  tips=[['Find the trigger','Note when, where and at what they bark.'],['Block the view','Window film or a closed curtain helps.'],['Reward the quiet','Treat after 2 silent seconds, then 5, then 10.'],['Teach “enough”','Say it once, calmly, and reward the pause.'],['Practise the doorbell','Ring, treat on their mat, repeat.'],['Burn off energy','A sniffy walk before the busy time of day.'],['Don’t shout','To your dog, it sounds like joining in.'],['Ignore demand barks','Wait for quiet, then give attention.']],
  note='New or non-stop barking can mean pain or worry: ask your vet.'))

# ---------- Thu 24 Dec ----------
add(board=B_PUP, keyword='puppy schedule', file='puppy-daily-schedule',
 title='Puppy Schedule: A Simple Day From 7 AM to 10 PM',
 desc='Puppy schedule for 8 to 16 weeks: potty, food, play and nap, repeated through the day from 7 AM to 10 PM. Young puppies need 18 to 20 hours of sleep, so naps matter as much as walks. Shift the times to suit your home. Save it and stick it on the fridge! #puppyschedule #puppyroutine #newpuppy #puppycare #puppytips',
 alt='Puppy schedule for 8 to 16 week old puppies with a simple daily routine from 7 AM to 10 PM.',
 pin=dict(layout='schedule', category='puppy', art='puppy', title='*Puppy Schedule* by the Hour', subtitle='For 8–16 weeks: potty, eat, play, nap, repeat.',
  rows=[{'age':'7 AM','unit':'wake up','points':['*Potty*, breakfast, potty again','Short play, then a nap']},
   {'age':'10 AM','unit':'mid-morning','points':['Potty and *5 min* of training','Chew toy, then a nap']},
   {'age':'12 PM','unit':'lunch','points':['Potty, *lunch*, potty again','Cuddles and a long nap']},
   {'age':'3 PM','unit':'afternoon','points':['Potty, then explore the garden','A new sound or surface, then nap']},
   {'age':'6 PM','unit':'dinner','points':['Potty, *dinner*, potty again','Family play time']},
   {'age':'10 PM','unit':'bedtime','points':['Calm chew from 9 PM','Last *potty trip*, then bed']}],
  note='Puppies sleep 18–20 hours a day. Cranky and nippy? Try a nap.'))

add(board=B_TREATS, keyword='dog treats homemade recipes', file='chicken-training-treats',
 title='Dog Treats Homemade Recipes: Tiny Chicken Training Bites',
 desc='Dog treats homemade recipes for training need to be tiny, soft and smelly: blend plain cooked chicken with an egg and oat flour, spread thin, bake at 350°F for 15 to 18 minutes and cut into pea-size squares. Over 100 bites from one tray. Save it for puppy class! #dogtreatshomemaderecipes #trainingtreats #homemadedogtreats #puppytraining #dogtreatrecipes',
 alt='Dog treats homemade recipes card for tiny chicken training bites with 3 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Chicken* Training Bites', subtitle='Tiny, soft and smelly: over 100 from one tray.',
  chips=[['Prep','10 min'],['Bake','15–18 min'],['Makes','100+']], ingTitle='You need',
  ingredients=[['1','cup plain cooked chicken, no bones'],['½','cup oat flour'],['1','egg']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Blend the chicken and egg to a paste','Mix in the oat flour','Spread *¼ inch* thick on the tray','Bake *15–18 min*; cool, cut *pea-size*','Fridge 3 days, freezer *2 months*'],
  note='Use plain chicken: no skin, salt, onion or garlic.'))

add(board=B_KIT, keyword='cat essentials', file='cat-essentials-buy-skip',
 title='Cat Essentials: What to Buy, What to Skip',
 desc='Cat essentials without the waste: spend on a large litter tray, a tall scratching post, a sturdy carrier and wide bowls, and skip scented litter, bell collars that don’t snap open and string toys left out. An honest list for new cat owners. Save it before you shop! #catessentials #newcat #catcare #catsupplies #cattips',
 alt='Cat essentials cheat sheet showing what to buy, what to skip and what is nice to have later.',
 pin=dict(layout='safelist', category='kitten', art='kitten', title='*Cat Essentials*: Buy or Skip', subtitle='Spend on what your cat will really use.',
  safeTitle='Worth buying', safe=[{'name':'Large litter tray','tip':'1.5 times your cat’s length'},{'name':'Tall scratching post','tip':'sturdy, 30 inches or more'},{'name':'Hard carrier','tip':'one that opens at the top'},{'name':'Wide, shallow bowls','tip':'water away from the food'},{'name':'Wand toy','tip':'put away after play'}],
  neverTitle='Skip these', never=[{'name':'Scented litter','tip':'many cats avoid it'},{'name':'Non-breakaway collar','tip':'it can get caught'},{'name':'String and ribbon','tip':'dangerous if swallowed'},{'name':'Tiny covered trays','tip':'cramped and smelly'},{'name':'Dog flea products','tip':'can be deadly to cats'}],
  carefulTitle='Nice to have later', careful=[{'name':'Water fountain','tip':'for fussy drinkers'},{'name':'Window perch','tip':'bird TV'},{'name':'Puzzle feeder','tip':'for fast eaters'}],
  note='Your vet can advise on flea care that is safe for cats.'))

add(board=B_NAMES, keyword='black cat names', file='black-cat-names',
 title='Black Cat Names: 36 Dark, Magical and Sweet Ideas',
 desc='Black cat names for your little house panther: 36 ideas from Onyx, Shadow and Nyx to Merlin, Sabrina, Espresso and Liquorice. Moody, magical or just plain sweet, for boys and girls. Save your favourites and try them out loud! #blackcatnames #blackcat #catnames #kittennames #blackkitten',
 alt='Black cat names list with 36 dark, magical and sweet ideas for boy and girl cats.',
 pin=dict(layout='names', category='names', art='kitten', title='*Black Cat Names*: 36 Ideas', subtitle='Dark, magical and sweet, for boys and girls.',
  groups=[{'name':'Dark & moody','items':['Onyx','Shadow','Nyx','Raven','Midnight','Ebony','Jet','Inky','Eclipse','Sable','Obsidian','Dusk']},
   {'name':'Magical','items':['Merlin','Sabrina','Salem','Morgana','Hex','Mystic','Phantom','Circe','Wizard','Rune','Spell','Hecate']},
   {'name':'Sweet & funny','items':['Espresso','Liquorice','Panther','Blackjack','Blackberry','Poppy Seed','Sooty','Caviar','Domino','Kohl','Nori','Treacle']}],
  note='Fun fact: a black cat with a red-brown glow? Sun can tint dark fur.'))

# ---------- Fri 25 Dec ----------
add(board=B_PUP, keyword='new puppy schedule', file='puppy-first-7-days',
 title='New Puppy Schedule: What to Do in the First 7 Days',
 desc='New puppy schedule for week one: settle in on day 1, start a potty routine on day 2, play the name game on day 3, see the vet by day 4 or 5 and try short alone time on day 6. One small goal a day is plenty. Save this first-week plan for your new puppy! #newpuppyschedule #newpuppy #puppyfirstweek #christmaspuppy #puppycare',
 alt='New puppy schedule for the first 7 days at home with one small goal for each day.',
 pin=dict(layout='tips', category='puppy', art='puppy', title='*First 7 Days* With a Puppy', subtitle='One small goal a day is plenty.',
  marks=['1','2','3','4','5','6','7'],
  tips=[['Day 1: settle in','Show the bed, water and potty spot. No visitors.'],['Day 2: start the routine','Same times for meals, naps and potty trips.'],['Day 3: the name game','Say their name, treat when they look at you.'],['Day 4: vet check','Book it early and bring all the paperwork.'],['Day 5: gentle handling','Touch paws, ears and collar, with a treat.'],['Day 6: alone for 2 minutes','Leave with a chew, come back calmly.'],['Day 7: carry and look','See traffic and people from your arms.']],
  note='Ask your vet when it’s safe to walk on the ground outside.'))

add(board=B_DIY, keyword='diy cat toys', file='gift-box-cat-toys',
 title='DIY Cat Toys: 8 Ideas for Leftover Gift Boxes and Paper',
 desc='DIY cat toys from today’s leftovers: turn gift boxes into a tunnel, a peekaboo puzzle and a castle, and plain paper into a ball pit. Take off tape, ribbon, staples and bag handles first, because cats can swallow or get caught in them. Save these 8 free ideas! #diycattoys #cattoys #cardboardcattoys #catenrichment #indoorcat',
 alt='DIY cat toys cheat sheet with 8 ideas using leftover gift boxes, card tubes and plain paper.',
 pin=dict(layout='tips', category='diy', art='yarn', title='Gift Box *Cat Toys*', subtitle='8 free ideas for leftover boxes and paper.',
  tips=[['Box tunnel','Open both ends and line up three boxes.'],['Peekaboo box','Cut paw holes in the lid; drop a ball inside.'],['Paper ball pit','Fill a low box with scrunched plain paper.'],['Box castle','Stack two sturdy boxes with cut-out doors.'],['Treat tube','Fold the tube ends, cut holes, add kibble.'],['Paper bag den','Handles cut off, laid on its side.'],['Card scratcher','Pack strips on edge, tight in a shallow box.'],['Ping-pong tray','One ball in a shallow box to bat about.']],
  note='Remove tape, ribbon, staples and handles. Skip foil and glitter paper.'))

add(board=B_PUP, keyword='dog walking', file='dog-walking-checklist',
 title='Dog Walking Checklist: What to Take on Every Walk',
 desc='Dog walking is easier with a packed bag by the door: poo bags, water, treats, ID tag and a light for dark evenings. This checklist covers what to take, what to check before you go, manners on the way and what to do back home. Save it and hang it by the lead! #dogwalking #dogwalk #dogcare #dogwalkingtips #dogowner',
 alt='Dog walking checklist with what to pack, what to check before leaving, manners on the walk and back home.',
 pin=dict(layout='checklist', category='dogcare', art='puppy', title='*Dog Walking* Checklist', subtitle='Pack it once and keep it by the door.',
  groups=[{'name':'In the bag','items':['Poo bags, plus spares','Water and a folding bowl','Small, soft treats','A small towel']},
   {'name':'Before you go','items':['Collar fits two fingers','ID tag and phone number','Light or reflective vest','Phone fully charged']},
   {'name':'On the walk','items':['Ask before saying hello','Time to sniff','Shorter lead near roads','No eating things found']},
   {'name':'Back home','items':['Wipe and dry the paws','Check for ticks and burrs','Fresh water','Refill the bag']}]))

add(board=B_TRAIN, keyword='dog tricks', file='easy-dog-tricks',
 title='Dog Tricks: 8 Easy Ones to Teach This Weekend',
 desc='Dog tricks are brain work your dog will love: paw, spin, touch, high five, bow, roll over, weave and tidy up. Each one starts with a treat lure and a happy “yes!”. Five minutes at a time, and stop while it’s still fun. Save this list and teach the first one today! #dogtricks #dogtraining #puppytricks #dogenrichment #dogtrainingtips',
 alt='Dog tricks cheat sheet with 8 easy tricks and a one-line way to teach each one.',
 pin=dict(layout='tips', category='training', art='puppy', title='8 Easy *Dog Tricks*', subtitle='Sorted from easiest to cleverest.',
  tips=[['Touch','Hold out your palm; reward a nose bump.'],['Paw','Treat in a closed fist; reward the paw tap.'],['Spin','Lead a treat in a slow circle by their nose.'],['High five','Same as paw, with your hand held upright.'],['Take a bow','Treat low to the chest, bottom stays up.'],['Leg weave','Step forward and lure them through.'],['Roll over','From a down, treat from nose to shoulder.'],['Tidy up','Reward each toy dropped into a basket.']],
  note='Sore hips, long back or an older dog? Skip roll over and bow.'))

# ---------- Sat 26 Dec ----------
add(board=B_TREATS, keyword='3 ingredient dog cake', file='3-ingredient-dog-cake',
 title='3 Ingredient Dog Cake: Mini Banana Cake for Gotcha Day',
 desc='3 ingredient dog cake for a birthday or gotcha day: mash a ripe banana with an egg, stir in oat flour and bake in a small ramekin at 350°F for 20 to 25 minutes. Top with plain yogurt and a few blueberries if you like. Save this mini cake for your dog’s big day! #3ingredientdogcake #dogcake #dogbirthdaycake #gotchaday #homemadedogtreats',
 alt='3 ingredient dog cake recipe card for a mini banana oat cake with 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='3-Ingredient *Dog Cake*', stepsTitle='How to make it', subtitle='A mini banana cake for gotcha day.',
  chips=[['Prep','5 min'],['Bake','20–25 min'],['Makes','1 mini cake']], ingTitle='You need',
  ingredients=[['1','ripe banana, mashed'],['1','egg'],['½','cup oat flour']],
  steps=['Heat oven to *350°F (175°C)*','Mash the banana and beat in the egg','Stir in the oat flour until smooth','Pour into a greased *4-inch ramekin*','Bake *20–25 min*; cool fully, turn out','Optional: top with *plain yogurt*'],
  note='Share it over 2–3 days: a small slice is plenty for most dogs.'))

add(board=B_SAFE, keyword='fireworks and pets', file='fireworks-and-pets',
 title='Fireworks and Pets: A New Year’s Eve Plan Hour by Hour',
 desc='Fireworks and pets don’t mix, so plan ahead for New Year’s Eve: check ID tags and microchip details, walk early, close curtains, set up a hiding den and stay home if you can. Very scared pets may need help, so ask your vet this week. Save this plan before 31 December! #fireworksandpets #newyearseve #petsafety #dogsandfireworks #scareddog',
 alt='Fireworks and pets plan for New Year’s Eve with steps for this week, afternoon, evening, midnight and the day after.',
 pin=dict(layout='schedule', category='safety', art='bowl', title='*Fireworks* and Pets Plan', subtitle='Get ready now for a calmer New Year’s Eve.',
  rows=[{'age':'Now','unit':'this week','points':['Check *ID tags* and microchip details','Very scared pet? *Ask your vet* now','Set up a cosy den']},
   {'age':'3 PM','unit':'before dark','points':['Long *walk in daylight*, on a lead','Cats indoors, cat flap locked']},
   {'age':'6 PM','unit':'evening','points':['Dinner and potty before the noise','Curtains closed, *TV or music on*']},
   {'age':'12 AM','unit':'midnight','points':['Stay with them, calm and relaxed','Let them *hide*; comfort is fine','Doors and windows shut']},
   {'age':'Jan 1','unit':'next day','points':['Check the garden for *debris*','Lead on: some bangs come late']}],
  note='Pet gone missing? Call local vets, shelters and the microchip company.'))

add(board=B_KIT, keyword='cat litter box ideas hidden', file='hidden-litter-box-ideas',
 title='Cat Litter Box Ideas Hidden: Smart Spots Cats Will Use',
 desc='Cat litter box ideas hidden in plain sight: a cabinet with a side door, a storage bench, a big lidded tub or a curtain under a console table. The trick is space, air and easy access, or your cat will go elsewhere. Save this checklist before you build or buy! #catlitterboxideashidden #hiddenlitterbox #litterbox #catcare #catowner',
 alt='Cat litter box ideas hidden in furniture, with a checklist of spots, sizes, places and cleaning habits.',
 pin=dict(layout='checklist', category='kitten', art='kitten', title='*Hidden* Litter Box Ideas', subtitle='Out of sight, but easy for your cat to use.',
  groups=[{'name':'Where to hide it','items':['Cabinet with a side door','Storage bench, hole in the end','Big tub with a cut-out door','Curtain under a table']},
   {'name':'Make it big enough','items':['Tray 1.5 times cat length','Room to stand and turn','Low step for kittens']},
   {'name':'Choose the spot','items':['Quiet, but not a dead end','Away from food and water','Never by a noisy washer','Open air holes at the back']},
   {'name':'Keep cats happy','items':['Scoop every day','One tray per cat, plus one','Easy to open and wash','Unscented litter']}]))

add(board=B_NAMES, keyword='boy cat names', file='boy-cat-names',
 title='Boy Cat Names: 36 Handsome, Funny and Cosy Ideas',
 desc='Boy cat names for every kind of gentleman: 36 ideas from Jasper, Atticus and Hugo to Sir Pounce, Wonton, Flapjack and Bramble. Try two or three for a few days and see which one fits. Save your favourites for kitten day! #boycatnames #catnames #kittennames #malecatnames #newkitten',
 alt='Boy cat names list with 36 handsome, funny and cosy ideas for male cats and kittens.',
 pin=dict(layout='names', category='names', art='kitten', title='*Boy Cat Names*: 36 Ideas', subtitle='Handsome, funny and cosy names for him.',
  groups=[{'name':'Handsome','items':['Jasper','Atticus','Hugo','Arthur','Rupert','Silas','Louis','Ambrose','Monty','Casper','Cosmo','Percy']},
   {'name':'Funny','items':['Sir Pounce','Wonton','Chonk','Sprocket','Professor','Goose','Captain','Bandit','Whiskers','Boots','Sherlock','Moustache']},
   {'name':'Warm & cosy','items':['Flapjack','Fudge','Cardigan','Hobbes','Barley','Rusty','Chai','Acorn','Tweed','Thimble','Crumble','Bramble']}],
  note='Tip: use the name at every meal and your cat will soon know it.'))

# ---------- Sun 27 Dec ----------
add(board=B_TRAIN, keyword='puppy training schedule', file='puppy-training-by-age',
 title='Puppy Training Schedule: What to Teach at Every Age',
 desc='Puppy training schedule by age: name and potty habits at 8 to 10 weeks, sit and swapping toys by 12 weeks, loose lead and leave it by 4 months, then recall, stay and calm greetings up to 6 months. Every puppy learns at its own speed. Save this age-by-age guide! #puppytrainingschedule #puppytraining #puppytips #newpuppy #dogtraining',
 alt='Puppy training schedule by age, from 8 weeks to 6 months, with skills to teach at each stage.',
 pin=dict(layout='schedule', category='training', art='puppy', title='*Puppy Training* by Age', subtitle='What to teach, from 8 weeks to 6 months.',
  rows=[{'age':'8–10','unit':'weeks','points':['Their *name* and potty spot','Happy in the crate','Being touched all over']},
   {'age':'10–12','unit':'weeks','points':['*Sit* and come, indoors','Swap a toy for a treat','Collar and lead in the house']},
   {'age':'3–4','unit':'months','points':['*Down*, wait and leave it','Short walks on a loose lead','New people, places and sounds']},
   {'age':'4–6','unit':'months','points':['*Recall* on a long line','Four paws on the floor for hellos','Stay for 10, then 30 seconds']},
   {'age':'6+','unit':'months','points':['*Teenage phase*: go back to basics','Practise in busier places']}],
  note='Keep it short: 5 minutes, 2–3 times a day, always with rewards.'))

add(board=B_TREATS, keyword='pumpkin treats for dogs', file='pumpkin-dog-gummies',
 title='Pumpkin Treats for Dogs: No-Bake Wobbly Gummies',
 desc='Pumpkin treats for dogs without the oven: warm plain gelatine in water, stir in pure pumpkin purée, pour into a silicone mould and chill for 3 hours. About 40 wobbly little gummies from 2 ingredients plus water. Use unflavoured gelatine only. Save this fun recipe! #pumpkintreatsfordogs #doggummies #nobakedogtreats #homemadedogtreats #pumpkindogtreats',
 alt='Pumpkin treats for dogs recipe card for no-bake gummies with pumpkin, gelatine and water in 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='Pumpkin *Dog Gummies*', subtitle='No oven: 2 ingredients plus water.',
  chips=[['Prep','10 min'],['Chill','3 hours'],['Makes','about 40']], ingTitle='You need',
  ingredients=[['1','cup pure pumpkin purée'],['3','tbsp plain, unflavoured gelatine'],['½','cup cold water']],
  steps=['Sprinkle gelatine on the water; wait *5 min*','Warm gently until melted; *don’t boil*','Take off the heat, stir in the pumpkin','Pour into a small *silicone mould*','Chill for *3 hours* until firm','Pop out; keep in the fridge *5 days*'],
  note='Never use flavoured jelly: it can contain sugar or xylitol.'))

add(board=B_DIY, keyword='diy cat tree', file='diy-cat-tree',
 title='DIY Cat Tree: 8 Rules for a Safe, Sturdy Build',
 desc='DIY cat tree plans all need the same basics: a wide, heavy base, sisal-wrapped posts, platforms close enough to climb and a strap to the wall. Put it by a window and test every level before your cat does. Save these 8 rules before you buy the wood! #diycattree #cattree #catdiy #catfurniture #indoorcat',
 alt='DIY cat tree cheat sheet with 8 rules for a safe and sturdy build, from the base to the wall strap.',
 pin=dict(layout='tips', category='diy', art='kitten', title='Build a DIY *Cat Tree*', subtitle='8 rules for a safe, sturdy climb.',
  tips=[['Go wide at the bottom','A heavy base, at least 24 x 24 inches.'],['Use solid wood','¾ inch plywood won’t bend or crack.'],['Posts they can grip','About 4 inches thick, wrapped in sisal.'],['Steps, not leaps','Platforms 12–16 inches apart.'],['Room to lie down','Perches of 12 x 16 inches or more.'],['Cover it softly','Fleece or carpet; tuck in every staple.'],['Strap it to the wall','Any tree over 4 feet needs an anchor.'],['Window seat','Cats use a tree with a view the most.']],
  note='Push and shake every level before your cat tries it.'))

add(board=B_SAFE, keyword='pet health', file='when-to-call-the-vet',
 title='Pet Health Red Flags: When to Call the Vet Right Away',
 desc='Pet health red flags to know by heart: trouble breathing, collapse, a swollen hard belly, straining to pee, pale gums, a seizure or anything toxic eaten. If you see one, call your vet or an emergency clinic now, even at night. Save this list where the whole family can find it! #pethealth #petsafety #doghealth #cathealth #petowner',
 alt='Pet health checklist of red flags that mean you should call the vet right away.',
 pin=dict(layout='checklist', category='safety', art='bowl', title='When to *Call the Vet* Now', subtitle='See one of these in a dog or cat? Don’t wait.',
  groups=[{'name':'Breathing & gums','items':['Struggling to breathe','Choking or blue tongue','Pale or white gums','Cat panting at rest']},
   {'name':'Tummy & toilet','items':['Swollen, hard belly','Retching, nothing comes up','Straining, no pee','Blood in vomit or poo']},
   {'name':'Body & brain','items':['Collapse or can’t stand','A seizure','Sudden wobbling','Eye injury']},
   {'name':'Accident or poison','items':['Hit by a car or a big fall','Bleeding that won’t stop','Ate something toxic','ASPCA poison line: (888) 426-4435']}]))

assert len(P)==28, len(P)
