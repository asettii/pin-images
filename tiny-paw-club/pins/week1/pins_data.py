# Paw Club weekly pins, 7 to 13 Dec 2026 (28 pins, no links)
B_TREATS='Homemade Dog Treats'; B_XMAS='Christmas With Pets'; B_TRAIN='Dog Training Tips'
B_NAMES='Dog Names & Cat Names'; B_DIY='DIY Cat Toys & Dog Enrichment'
B_KIT='Kitten Care Tips for New Owners'; B_PUP='Puppy Care Tips for New Owners'; B_SAFE='Pet Safety Checklists & Printables'
XYL='Check every peanut butter label for xylitol: it is toxic to dogs.'

P = []
def add(**k): P.append(k)

# ---------- Mon 7 Dec ----------
add(board=B_TREATS, keyword='pumpkin dog treats', file='pumpkin-dog-treats',
 title='Pumpkin Dog Treats: 3-Ingredient Peanut Butter Biscuits',
 desc='Pumpkin dog treats with just 3 ingredients: canned pure pumpkin, xylitol-free peanut butter and oat flour. Mix, roll, cut and bake at 350°F for 20 to 25 minutes for about 30 crunchy biscuits. Save this easy homemade dog treat recipe for baking day. #pumpkindogtreats #homemadedogtreats #dogtreatrecipes #diydogtreats #dogsofpinterest',
 alt='Pumpkin dog treats recipe card with 3 ingredients and 6 baking steps for peanut butter dog biscuits.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Pumpkin* Peanut Butter Dog Treats', subtitle='3 ingredients, crunchy biscuits in about 30 minutes.',
  chips=[['Prep','10 min'],['Bake','20–25 min'],['Makes','about 30']], ingTitle='You need',
  ingredients=[['1','cup canned pure pumpkin (not pie filling)'],['½','cup peanut butter, xylitol-free'],['2½','cups oat flour (blended rolled oats)']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Stir pumpkin and peanut butter until smooth','Mix in the oat flour to a soft dough','Roll *¼ inch* thick and cut small shapes','Bake *20–25 min* until firm','Cool completely; jar 1 week, fridge 2 weeks'], note=XYL))

add(board=B_XMAS, keyword='cat proof christmas tree', file='cat-proof-christmas-tree',
 title='Cat Proof Christmas Tree: 9 Simple Tips for a Safe Holiday',
 desc='Cat proof Christmas tree tips that really work: anchor the tree, skip the tinsel, hang unbreakable ornaments low, cover the tree water and hide the cords. A simple cheat sheet for a calm, safe Christmas with your cat. Save it before you decorate! #catproofchristmastree #catchristmas #christmaswithpets #catsafety #christmastree',
 alt='Cat proof Christmas tree cheat sheet with 9 tips such as anchoring the tree, skipping tinsel and covering the tree water.',
 pin=dict(layout='tips', category='christmas', art='tree', title='Cat Proof *Christmas Tree*: 9 Tips', subtitle='Keep the tree standing and your cat safe all season.',
  tips=[['Anchor the tree','Tie it to a wall hook so a climbing cat can’t tip it over.'],['Pick a sturdy base','A wide, heavy stand, or a small tree on a table.'],['Skip the tinsel','Swallowed tinsel and ribbon can block a cat’s gut.'],['Unbreakables down low','Felt, wood or plastic ornaments on the bottom branches.'],['Close the hooks','Pinch metal hooks shut so ornaments can’t drop.'],['Cover the tree water','It can hold sap, bacteria or preservatives.'],['Hide the cords','Use cord covers and unplug the lights when you’re out.'],['No edible ornaments','No popcorn strings, candy canes or salt dough.'],['Offer a better spot','A cat tree or window perch nearby is more tempting.']],
  note='Real tree? Pine needles can upset a cat’s stomach, so sweep them up daily.'))

add(board=B_TRAIN, keyword='dog body language', file='dog-body-language',
 title='Dog Body Language: Happy, Stressed and Warning Signs',
 desc='Dog body language made simple: the signs of a relaxed, happy dog, the quiet signs of stress like lip licking and whale eye, and the warnings that mean give space now. A cheat sheet every dog owner should save. #dogbodylanguage #dogtraining #dogtrainingtips #dogbehavior #dogowner',
 alt='Dog body language cheat sheet with relaxed signs, stress signs and warning signs.',
 pin=dict(layout='safelist', category='training', art='puppy', title='Dog *Body Language* Cheat Sheet', subtitle='What your dog is telling you, at a glance.',
  safeTitle='Relaxed & happy', safe=[{'name':'Soft eyes, relaxed face'},{'name':'Loose, wiggly body'},{'name':'Mouth open, soft tongue'},{'name':'Wide, swishy tail wag'},{'name':'Play bow','tip':'front down, bottom up'}],
  neverTitle='Stressed or worried', never=[{'name':'Lip licking or yawning','tip':'when not tired or hungry'},{'name':'Whale eye','tip':'the whites of the eyes show'},{'name':'Ears pinned back'},{'name':'Tail tucked low'},{'name':'Turning away, paw lift'}],
  carefulTitle='Give space now', careful=[{'name':'Stiff, frozen body'},{'name':'Hard stare'},{'name':'Growl or lifted lip'}],
  note='A growl is a warning, not bad behaviour. Never punish it: give space and ask a trainer for help.'))

add(board=B_NAMES, keyword='girl dog names', file='girl-dog-names',
 title='Girl Dog Names: 36 Cute, Foodie and Unique Ideas',
 desc='Girl dog names for your new puppy: 36 cute ideas, from sweet classics like Daisy and Luna to foodie names like Honey and Maple and unique picks like Juniper and Wren. Save this list for when you meet your new girl. #girldognames #dognames #puppynames #cutedognames #newpuppy',
 alt='Girl dog names list with 36 sweet, foodie and unique names for female puppies.',
 pin=dict(layout='names', category='names', art='puppy', title='*Girl Dog Names*: 36 Cute Ideas', subtitle='Sweet, foodie and unique names for your new girl.',
  groups=[{'name':'Sweet','items':['Daisy','Rosie','Hazel','Poppy','Willow','Luna','Bella','Ruby','Millie','Nala','Lola','Ivy']},
          {'name':'Foodie','items':['Honey','Maple','Peaches','Olive','Cookie','Ginger','Mocha','Pepper','Clementine','Biscuit','Butter','Sugar']},
          {'name':'Unique','items':['Juniper','Marigold','Wren','Clover','Pixie','Indie','Sage','Echo','Opal','Zuzu','Birdie','Dottie']}],
  note='Tip: names with one or two syllables are easiest for dogs to learn.'))

# ---------- Tue 8 Dec ----------
add(board=B_KIT, keyword='new kitten checklist', file='new-kitten-checklist-16',
 title='New Kitten Checklist: 16 Things to Get Before Day One',
 desc='New kitten checklist with everything to get before your kitten comes home: food and bowls, litter box and unscented litter, a scratching post, toys, a carrier and the first vet visit. Tick it off and save it for shopping day. #newkittenchecklist #kittencare #newkitten #kittenessentials #catcare',
 alt='New kitten checklist with 16 items in four groups: feeding, litter, comfort and play, health and safety.',
 pin=dict(layout='checklist', category='kitten', art='kitten', title='New *Kitten* Checklist', subtitle='16 things to have ready before day one.',
  groups=[{'name':'Feeding','items':['Kitten food (same as before)','Shallow food bowl','Water bowl or fountain','Small treats']},
          {'name':'Litter','items':['Low-sided litter box','Unscented litter','Scoop and liners','Enzyme cleaner']},
          {'name':'Comfort & play','items':['Soft bed or box','Scratching post','Wand toy','A hiding spot']},
          {'name':'Health & safety','items':['Sturdy carrier','Brush and nail clippers','Microchip and ID','First vet visit booked']}]))

add(board=B_TREATS, keyword='frozen dog treats', file='frozen-pumpkin-yogurt-dog-treats',
 title='Frozen Dog Treats: 3-Ingredient Pumpkin Yogurt Bites',
 desc='Frozen dog treats with 3 ingredients and no baking: plain unsweetened yogurt, pure pumpkin and a spoon of xylitol-free peanut butter. Mix, spoon into an ice cube tray and freeze for 4 hours. Save this easy recipe for a cool, healthy snack. #frozendogtreats #homemadedogtreats #pumpkindogtreats #dogtreatrecipes #diydogtreats',
 alt='Frozen dog treats recipe card for pumpkin yogurt bites with 3 ingredients and 5 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='Frozen *Pumpkin Yogurt* Dog Treats', subtitle='3 ingredients and no baking at all.',
  chips=[['Prep','5 min'],['Freeze','4 hours'],['Makes','about 20']], ingTitle='You need',
  ingredients=[['1','cup plain unsweetened yogurt (no xylitol)'],['½','cup canned pure pumpkin'],['1','tbsp peanut butter, xylitol-free (optional)']],
  steps=['Whisk everything until smooth','Spoon into a silicone mould or ice cube tray','Freeze *4 hours* until solid','Serve *1–2 cubes* at a time','Keep frozen in a sealed bag up to *2 months*'],
  note='Dairy can upset some dogs’ tummies: start with one cube.'))

add(board=B_DIY, keyword='homemade cat toys', file='homemade-cat-toys',
 title='Homemade Cat Toys: 8 Free DIY Toys From Things You Have',
 desc='Homemade cat toys you can make in minutes from things around the house: a toilet roll treat puzzle, a paper bag hideout, a cardboard box fort, a sock kicker and more. Free, easy DIY cat toys your cat will love. Save it for a rainy day. #homemadecattoys #diycattoys #catenrichment #cattoys #catlovers',
 alt='Homemade cat toys cheat sheet with 8 DIY toy ideas made from household items.',
 pin=dict(layout='tips', category='diy', art='yarn', title='*Homemade Cat Toys* From Things You Have', subtitle='8 free DIY toys your cat will love.',
  tips=[['Toilet roll treat puzzle','Fold the ends shut, poke holes and add a few treats.'],['Paper bag hideout','Cut the handles off first so heads can’t get stuck.'],['Cardboard box fort','Cut two doorways and add a soft blanket inside.'],['Sock kicker','Fill an old sock with fabric scraps and catnip; sew it shut.'],['Ping-pong ball chase','Drop a ball in an empty tub or a dry bathtub.'],['Muffin tin game','Hide treats in the cups under paper balls.'],['Crinkle ball','Scrunch a sheet of paper into a tight ball.'],['Fabric wand','A stick with a fabric strip: put it away after play.']],
  note='Never leave string, ribbon, hair ties or rubber bands out: cats can swallow them.'))

add(board=B_SAFE, keyword='dog health', file='dog-health-checklist',
 title='Dog Health Checklist: A 5-Minute Weekly Check at Home',
 desc='Dog health checklist for a quick 5-minute check at home every week: eyes and ears, gums and teeth, skin and coat, paws and nails, plus the daily signs that matter. Spot changes early and call your vet when something is new. Save it and print it! #doghealth #dogcare #dogcaretips #doghealthtips #dogowner',
 alt='Dog health checklist with weekly checks for eyes, ears, mouth, skin, paws and daily signs.',
 pin=dict(layout='checklist', category='dogcare', art='puppy', title='Dog Health *Checklist*', subtitle='A 5-minute check to do at home every week.',
  groups=[{'name':'Eyes & ears','items':['Eyes bright, no discharge','Ears clean, no smell']},
          {'name':'Mouth','items':['Gums pink and moist','No broken teeth or bad breath']},
          {'name':'Skin & coat','items':['No fleas, ticks or bald spots','No new lumps or bumps']},
          {'name':'Paws','items':['Nails short, no cracks','No cuts between the pads']},
          {'name':'Every day','items':['Eating and drinking as usual','Normal poop and pee','Usual energy','Calm breathing at rest']}],
  ))

# ---------- Wed 9 Dec ----------
add(board=B_XMAS, keyword='christmas dog', file='christmas-dog-food-guide',
 title='Christmas Dog Food Guide: Safe Bites and Never Foods',
 desc='Christmas dog food guide for the holiday table: safe bites like plain turkey, green beans and carrots, and the never foods like chocolate, grapes, mince pies, onions, stuffing and cooked bones. Save it before Christmas dinner. #christmasdog #dogsafety #christmaswithpets #foodsdogscaneat #dogcare',
 alt='Christmas dog food guide with safe foods, never foods and foods to give with care.',
 pin=dict(layout='safelist', category='christmas', art='bowl', title='Christmas *Dog Food* Guide', subtitle='What’s safe to share from the holiday table.',
  safeTitle='Safe small bites', safe=[{'name':'Plain turkey','tip':'no skin, no bones'},{'name':'Plain green beans'},{'name':'Carrots'},{'name':'Plain pumpkin'},{'name':'Apple slices','tip':'no core or seeds'},{'name':'Blueberries'}],
  neverTitle='Never', never=[{'name':'Chocolate'},{'name':'Grapes, raisins','tip':'mince pies, fruitcake'},{'name':'Onions and garlic','tip':'stuffing, gravy'},{'name':'Cooked bones'},{'name':'Xylitol sweets and gum'},{'name':'Alcohol'}],
  carefulTitle='Only a little', careful=[{'name':'Ham, turkey skin','tip':'fatty foods upset tummies'},{'name':'Cheese','tip':'a tiny bit'},{'name':'Plain bread','tip':'one bite'}],
  note='Ate something on the never list? Call your vet or ASPCA Poison Control (888) 426-4435.'))

add(board=B_TRAIN, keyword='puppy biting', file='stop-puppy-biting',
 title='Puppy Biting: How to Stop It in 8 Calm Steps',
 desc='Puppy biting is normal, and these 8 calm steps help it stop: swap hands for a chew toy, pause play when teeth touch skin, reward soft mouths and make sure your puppy gets enough sleep. Kind puppy training tips that work. Save them for the teething weeks. #puppybiting #puppytraining #puppytrainingtips #dogtraining #newpuppy',
 alt='Puppy biting cheat sheet with 8 calm training steps to stop nipping.',
 pin=dict(layout='tips', category='training', art='puppy', title='How to Stop *Puppy Biting*', subtitle='8 calm steps that work with teething puppies.',
  tips=[['Have a toy ready','Swap your fingers for a chew toy, every single time.'],['Pause the fun','Teeth on skin? Stop and go still for 10 seconds.'],['Walk away if needed','Still biting? Leave for 30 seconds, then come back calm.'],['Reward a soft mouth','Praise and treat gentle play and calm licks.'],['Plenty of naps','Tired puppies bite more: they need 18–20 hours of sleep.'],['Chill the chews','A cold, wet washcloth soothes teething gums.'],['Never hit','It scares puppies and can make biting worse.'],['Same rules for everyone','Everyone at home reacts the same way.']],
  note='Most puppies mouth much less by about 6 months with steady, kind practice.'))

add(board=B_TREATS, keyword='sweet potato dog treats', file='sweet-potato-dog-chews',
 title='Sweet Potato Dog Treats: 1-Ingredient Chews',
 desc='Sweet potato dog treats with just one ingredient: slice, bake low and slow at 250°F for 2½ to 3 hours, and you get chewy homemade dog chews with no oil, salt or spices. An easy healthy dog treat recipe to save. #sweetpotatodogtreats #homemadedogtreats #dogtreatrecipes #healthydogtreats #diydogtreats',
 alt='Sweet potato dog treats recipe card for 1-ingredient baked dog chews.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='1-Ingredient *Sweet Potato* Dog Chews', subtitle='Chewy homemade treats, baked low and slow.',
  chips=[['Prep','10 min'],['Bake','2½–3 hours'],['Makes','about 30']], ingTitle='You need',
  ingredients=[['2','medium sweet potatoes, washed'],['–','no oil, salt or spices']],
  steps=['Heat oven to *250°F (120°C)*; line 2 trays','Slice the sweet potatoes *¼ inch (6 mm)* thick','Lay the slices flat, not touching','Bake *2½–3 hours*, flipping halfway','Cool on the tray until firm and chewy','Fridge, in a sealed jar, up to *2 weeks*'],
  note='Thicker slices stay softer: good for older dogs and puppies.'))

add(board=B_NAMES, keyword='boy dog names', file='boy-dog-names',
 title='Boy Dog Names: 36 Classic, Foodie and Unique Ideas',
 desc='Boy dog names for your new puppy: 36 ideas, from classics like Max, Cooper and Teddy to foodie names like Biscuit and Waffles and unique picks like Atlas, Otis and Koda. Save this list for naming day! #boydognames #dognames #puppynames #cutedognames #maledognames',
 alt='Boy dog names list with 36 classic, foodie and unique names for male puppies.',
 pin=dict(layout='names', category='names', art='puppy', title='*Boy Dog Names*: 36 Cute Ideas', subtitle='Classic, foodie and unique names for your new boy.',
  groups=[{'name':'Classic','items':['Max','Charlie','Cooper','Buddy','Milo','Teddy','Rocky','Duke','Bear','Oliver','Jack','Leo']},
          {'name':'Foodie','items':['Biscuit','Waffles','Pretzel','Bagel','Nacho','Taco','Peanut','Mochi','Bean','Pickles','Chip','Toast']},
          {'name':'Unique','items':['Finn','Ziggy','Atlas','Bruno','Otis','Rocco','Koda','Apollo','Moose','Winston','Murphy','Gus']}],
  note='Tip: say the name once, then treat when he looks at you.'))

# ---------- Thu 10 Dec ----------
add(board=B_DIY, keyword='dog enrichment ideas', file='dog-enrichment-ideas',
 title='Dog Enrichment Ideas: 8 Easy Brain Games at Home',
 desc='Dog enrichment ideas that tire your dog out at home: a snuffle mat, a muffin tin puzzle, a towel burrito, a frozen lick mat, find-it games and sniff walks. Easy DIY mental stimulation for dogs on busy or rainy days. Save it for later! #dogenrichment #dogenrichmentideas #mentalstimulationfordogs #diydogtoys #dogactivities',
 alt='Dog enrichment ideas cheat sheet with 8 easy brain games for dogs at home.',
 pin=dict(layout='tips', category='diy', art='puppy', title='*Dog Enrichment* Ideas', subtitle='8 easy brain games for busy or rainy days.',
  tips=[['Snuffle mat','Hide kibble in a fleece mat and let them sniff it out.'],['Muffin tin puzzle','Treats in the cups, tennis balls on top.'],['Towel burrito','Roll treats inside an old towel to unroll.'],['Frozen lick mat','Spread plain yogurt or pumpkin; freeze 1 hour.'],['Find it!','Hide treats around one room, then say “find it”.'],['Sniff walk','Let them sniff at their own pace for 10 minutes.'],['Box shred','Treats in a cardboard box to rip open, supervised.'],['Scatter feeding','Toss part of a meal on the grass to forage.']],
  note='Use part of their daily food so brain games don’t add extra calories.'))

add(board=B_PUP, keyword='dog essentials', file='dog-essentials-checklist',
 title='Dog Essentials Checklist: Everything a New Dog Needs',
 desc='Dog essentials checklist for new owners: collar and ID tag, leash and harness, crate and bed, bowls, food and training treats, chew toys and grooming basics. Everything to buy before your new dog or puppy comes home. Save it for shopping day! #dogessentials #newpuppyessentials #newpuppychecklist #puppycare #dogowner',
 alt='Dog essentials checklist with 16 items for walks, home, food and care.',
 pin=dict(layout='checklist', category='dogcare', art='puppy', title='Dog *Essentials* Checklist', subtitle='Everything to have ready for a new dog or puppy.',
  groups=[{'name':'Walks','items':['Collar with ID tag','Leash','Harness','Poop bags']},
          {'name':'Home','items':['Crate or pen','Bed and blanket','Food and water bowls','Baby gate']},
          {'name':'Food & treats','items':['Food (ask your vet)','Small training treats','Chew toys']},
          {'name':'Care','items':['Brush','Nail clippers','Dog shampoo','Enzyme cleaner','Vet records']}]))

add(board=B_KIT, keyword='kitten care tips', file='kitten-care-tips',
 title='Kitten Care Tips: 8 Simple Rules for the First Weeks',
 desc='Kitten care tips for the first weeks at home: start in one quiet room, keep the same food, offer small meals often, play twice a day, handle gently and book the first vet visit early. Simple new kitten tips to save. #kittencaretips #kittencare #newkitten #kittentips #catcare',
 alt='Kitten care tips cheat sheet with 8 simple rules for a new kitten’s first weeks.',
 pin=dict(layout='tips', category='kitten', art='kitten', title='*Kitten Care* Tips for the First Weeks', subtitle='8 simple rules for a happy, healthy start.',
  tips=[['Start in one room','Food, water, litter and a bed in one quiet room.'],['Keep the same food','Change slowly over 7–10 days to avoid upsets.'],['Small meals, often','Young kittens usually eat 3–4 times a day.'],['Litter near, not next to food','Cats don’t like eating beside their toilet.'],['Play twice a day','10–15 minutes with a wand toy, never your hands.'],['Handle gently daily','Paws, ears and mouth: vet visits get easier.'],['Book the vet early','A check-up, vaccines and a parasite plan.'],['Let them sleep','Kittens can sleep 18–20 hours a day.']]))

add(board=B_TREATS, keyword='easy homemade dog treats', file='banana-oat-dog-cookies',
 title='Easy Homemade Dog Treats: 2-Ingredient Banana Oat Cookies',
 desc='Easy homemade dog treats with just 2 ingredients: a ripe banana and oat flour. Mash, mix, roll, cut and bake at 350°F for 12 to 15 minutes. No eggs, no sugar, no peanut butter needed. Save this simple dog cookie recipe! #easyhomemadedogtreats #homemadedogtreats #dogtreatrecipes #diydogtreats #dogcookies',
 alt='Easy homemade dog treats recipe card for 2-ingredient banana oat dog cookies.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='2-Ingredient *Banana Oat* Dog Cookies', subtitle='No eggs, no sugar, ready in 25 minutes.',
  chips=[['Prep','10 min'],['Bake','12–15 min'],['Makes','about 20']], ingTitle='You need',
  ingredients=[['1','large ripe banana, mashed'],['1','cup oat flour (blended rolled oats)']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mash the banana until smooth','Stir in the oat flour to a soft dough','Roll *¼ inch* thick and cut small shapes','Bake *12–15 min* until firm','Cool; fridge in a sealed box up to *1 week*'],
  note='Dough too sticky? Add oat flour a spoonful at a time.'))

# ---------- Fri 11 Dec ----------
add(board=B_XMAS, keyword='christmas picture ideas with dogs', file='christmas-picture-ideas-dogs',
 title='Christmas Picture Ideas With Dogs: 8 Easy Photo Tips',
 desc='Christmas picture ideas with dogs that are easy at home: shoot by a window, get down to eye level, hold a treat above the lens, use burst mode and set up a cozy tree corner. Fun, calm holiday photos of your dog. Save it for your Christmas card! #christmaspictureideaswithdogs #christmasdog #dogphotography #christmaswithpets #dogchristmas',
 alt='Christmas picture ideas with dogs cheat sheet with 8 photo tips.',
 pin=dict(layout='tips', category='christmas', art='tree', title='*Christmas Photo* Ideas With Dogs', subtitle='8 easy tips for cute holiday pictures at home.',
  tips=[['Window light','Shoot next to a bright window, no flash.'],['Get down low','Hold the camera at your dog’s eye level.'],['Treat above the lens','Your dog will look straight at the camera.'],['Burst mode','Take lots of shots and keep the best one.'],['Cozy tree corner','A blanket by the tree, soft lights behind.'],['Matching pyjamas','The whole family in the same plaid.'],['Props for seconds','A Santa hat only briefly, if your dog is relaxed.'],['Short and sweet','5 minutes, lots of praise, then playtime.']],
  note='Keep lights, cords and ornaments out of chewing reach during the shoot.'))

add(board=B_TRAIN, keyword='dog training tips', file='stop-dog-jumping',
 title='Dog Training Tips: How to Stop Your Dog Jumping on People',
 desc='Dog training tips to stop jumping on people: turn away when paws go up, reward four paws on the floor, teach sit as the way to say hello and keep greetings calm. Simple, kind steps for the whole family. Save them for the next visitor! #dogtrainingtips #dogtraining #puppytraining #dogbehavior #dogjumping',
 alt='Dog training tips cheat sheet with 8 steps to stop a dog jumping on people.',
 pin=dict(layout='tips', category='training', art='puppy', title='How to Stop Your Dog *Jumping*', subtitle='8 kind steps for calm hellos.',
  tips=[['Turn away','Paws up? Turn your back and fold your arms.'],['Reward four on the floor','Treat the moment all four paws are down.'],['Teach sit to say hello','Sit becomes the way to get attention.'],['Keep hellos calm','Low-key greetings keep excitement low.'],['Leash at the door','Step on the leash when guests arrive.'],['Ask guests to help','Pet only after a sit.'],['Practise daily','5 minutes of door practice every day.'],['Everyone, every time','One person allowing jumps undoes the work.']]))

add(board=B_DIY, keyword='diy dog toys', file='diy-dog-toys',
 title='DIY Dog Toys: 6 Easy Toys From Old Clothes and Towels',
 desc='DIY dog toys you can make from old T-shirts, socks, towels and jeans: a braided tug, a tennis ball sock, a towel knot rope and a frozen washcloth for teething puppies. Cheap, easy homemade dog toys. Save the ideas! #diydogtoys #homemadedogtoys #dogtoys #dogenrichment #puppy',
 alt='DIY dog toys cheat sheet with 6 homemade toys made from old clothes and towels.',
 pin=dict(layout='tips', category='diy', art='puppy', title='*DIY Dog Toys* From Old Clothes', subtitle='6 cheap, easy toys to make in minutes.',
  tips=[['T-shirt tug','Cut an old T-shirt into 3 strips and braid them tight.'],['Tennis ball sock','Knot a ball inside a long sock for throwing.'],['Towel knot rope','Twist an old towel and knot both ends.'],['Frozen washcloth','Soak, twist and freeze: great for teething puppies.'],['Denim tug','Braid strips of old jeans for a tougher chew.'],['Bottle crunch','An empty bottle in a sock, cap and ring removed.']],
  note='Supervise homemade toys and throw them out once they start to tear.'))

add(board=B_NAMES, keyword='cat names', file='cat-names',
 title='Cat Names: 36 Cute Ideas for Boys and Girls',
 desc='Cat names for your new kitten: 36 cute ideas, from sweet names like Mochi and Pumpkin to classics like Oliver and Luna and unique picks like Mango, Zelda and Pixel. Find the perfect name and save the list! #catnames #kittennames #cutecatnames #catnamesideas #newkitten',
 alt='Cat names list with 36 cute, classic and unique names for kittens.',
 pin=dict(layout='names', category='names', art='kitten', title='*Cat Names*: 36 Cute Ideas', subtitle='Sweet, classic and unique names for boys and girls.',
  groups=[{'name':'Cute','items':['Mochi','Pumpkin','Peanut','Bean','Pickle','Muffin','Toffee','Pebble','Button','Waffle','Cupcake','Noodle']},
          {'name':'Classic','items':['Oliver','Luna','Leo','Simba','Chloe','Lily','Bella','Tiger','Smokey','Oscar','Felix','Nala']},
          {'name':'Unique','items':['Mango','Zelda','Pixel','Fig','Saffron','Bowie','Nova','Pippin','Tofu','Basil','Kiwi','Onyx']}],
  note='Tip: cats respond best to names with a clear “ee” sound, like Mochi or Kiwi.'))

# ---------- Sat 12 Dec ----------
add(board=B_TREATS, keyword='dog ice cream recipe', file='dog-ice-cream',
 title='Dog Ice Cream Recipe: 3-Ingredient Banana Peanut Butter',
 desc='Dog ice cream recipe with 3 ingredients: plain unsweetened yogurt, a ripe banana and xylitol-free peanut butter. Blend, pour into small cups and freeze for 4 to 6 hours. A fun homemade frozen dog treat for birthdays and gotcha days. Save it! #dogicecream #dogicecreamrecipe #frozendogtreats #homemadedogtreats #dogbirthday',
 alt='Dog ice cream recipe card with 3 ingredients and 6 easy steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Dog Ice Cream*: 3 Ingredients', subtitle='Banana peanut butter, no churning needed.',
  chips=[['Prep','5 min'],['Freeze','4–6 hours'],['Makes','4 small cups']], ingTitle='You need',
  ingredients=[['2','cups plain unsweetened yogurt (no xylitol)'],['1','ripe banana'],['2','tbsp peanut butter, xylitol-free']],
  steps=['Blend everything until smooth','Pour into small paper cups or a mould','Freeze *4–6 hours*','Let it soften *5 minutes* before serving','Serve one small cup at a time','Keeps frozen up to *2 months*'],
  note='Dairy can upset some dogs: try a little first. ' + XYL))

add(board=B_PUP, keyword='dog care', file='daily-dog-care-routine',
 title='Dog Care Routine: A Simple Daily Checklist',
 desc='Dog care routine for every day: potty breaks, measured meals, walks, a short training game, play, brushing and a calm bedtime. A simple daily dog care checklist that keeps your dog happy and your day easy. Save it and stick it on the fridge! #dogcare #dogcaretips #dogroutine #puppycare #dogowner',
 alt='Daily dog care routine checklist from morning to bedtime.',
 pin=dict(layout='schedule', category='dogcare', art='puppy', title='Daily *Dog Care* Routine', subtitle='A simple rhythm from morning to bedtime.',
  rows=[{'age':'AM','unit':'morning','points':['Potty break right away','*Breakfast*, measured','20–30 minute walk']},
        {'age':'Noon','unit':'midday','points':['Potty break and fresh water','*10 minutes* of training games']},
        {'age':'PM','unit':'afternoon','points':['Play or a sniff walk','Quiet nap time']},
        {'age':'Eve','unit':'evening','points':['*Dinner*, measured','Walk and potty break','Brush and paw check']},
        {'age':'Bed','unit':'bedtime','points':['Last potty break','Calm cuddle, then sleep']}],
  note='Puppies need more potty breaks: about every 1–2 hours when they are young.'))

add(board=B_KIT, keyword='litter box training kittens', file='litter-box-training-kittens',
 title='Litter Box Training Kittens: 8 Easy Tips',
 desc='Litter box training kittens is easy with the right setup: a low-sided box, unscented litter, a quiet spot away from food, a gentle lift into the box after meals and naps, and daily scooping. Never punish accidents. Save these kitten tips! #litterboxtraining #kittencare #newkitten #kittentips #catcare',
 alt='Litter box training kittens cheat sheet with 8 easy tips.',
 pin=dict(layout='tips', category='kitten', art='kitten', title='*Litter Box Training* a Kitten', subtitle='8 easy tips for a clean start.',
  tips=[['Low-sided box','Easy for little legs to climb into.'],['Unscented litter','Non-clumping is safer for very young kittens.'],['Quiet spot','Away from food, noise and busy doorways.'],['After meals and naps','Gently place your kitten in the box.'],['Scoop every day','Cats avoid a dirty box.'],['One box per cat, plus one','Two kittens? Three boxes.'],['Never punish accidents','Clean them with an enzyme cleaner.'],['Praise quietly','A calm “good kitty” when they use it.']],
  note='Still having accidents? Ask your vet to rule out a health problem.'))

add(board=B_XMAS, keyword='cat christmas', file='cat-christmas-calm',
 title='Cat Christmas Tips: 8 Ways to Keep Your Cat Calm and Safe',
 desc='Cat Christmas tips for a calm holiday: keep the routine, set up a quiet room, say no to lilies, tidy ribbon away, give safe gifts and keep medicines shut away from curious paws. Save it for a happy, stress-free Christmas with your cat. #catchristmas #christmascat #christmaswithpets #catcare #catsafety',
 alt='Cat Christmas tips cheat sheet with 8 ways to keep a cat calm and safe at the holidays.',
 pin=dict(layout='tips', category='christmas', art='kitten', title='Cat *Christmas*: 8 Calm Tips', subtitle='A happy, stress-free holiday for your cat.',
  tips=[['Keep the routine','Meals and play at the usual times.'],['A quiet room','Bed, water, litter and a hiding spot away from guests.'],['No lilies','Lilies are deadly to cats, even pollen and vase water.'],['Ribbon away','Tidy ribbon and string as gifts are opened.'],['Safe gifts','A wand toy, catnip mouse or a new box.'],['Medicines shut away','Ask guests to keep bags closed.'],['Window watching','A perch by the window keeps them busy.'],['Let them come to you','No picking up a shy cat.']]))

# ---------- Sun 13 Dec ----------
add(board=B_TRAIN, keyword='dog training', file='basic-dog-commands',
 title='Dog Training Basics: 8 Commands Every Dog Should Know',
 desc='Dog training basics: the 8 commands every dog should know, with one simple step for each: name, sit, down, stay, come, leave it, drop it and place. Short, positive puppy training sessions of 5 minutes. Save the cheat sheet! #dogtraining #puppytraining #dogtrainingtips #dogcommands #newpuppy',
 alt='Dog training cheat sheet with 8 basic commands and how to teach each one.',
 pin=dict(layout='tips', category='training', art='puppy', title='8 Basic *Dog Commands*', subtitle='One simple step to teach each one.',
  marks=['1','2','3','4','5','6','7','8'],
  tips=[['Name','Say it once; treat when they look at you.'],['Sit','Lure a treat over the nose; reward when the bottom lands.'],['Down','From a sit, lower the treat between the paws.'],['Stay','Start with 1 second and 1 step back.'],['Come','Say it happily, back away, reward big.'],['Leave it','Cover a treat; reward when they back off.'],['Drop it','Trade the toy for a treat, then give it back.'],['Place','Guide them onto a mat and reward calm.']],
  note='Keep sessions to 5 minutes and always end on a win.'))

add(board=B_DIY, keyword='cat enrichment', file='indoor-cat-enrichment',
 title='Cat Enrichment Ideas: 8 Ways to Keep Indoor Cats Happy',
 desc='Cat enrichment ideas for indoor cats: a window perch, wand play twice a day, food puzzles, boxes and bags, cat grass, rotating toys and high places to climb. Easy ways to keep an indoor cat busy and happy. Save it for later! #catenrichment #indoorcat #diycattoys #catcare #happycat',
 alt='Cat enrichment ideas cheat sheet with 8 ways to keep indoor cats happy.',
 pin=dict(layout='tips', category='diy', art='kitten', title='Indoor *Cat Enrichment* Ideas', subtitle='8 easy ways to keep an indoor cat happy.',
  tips=[['Window perch','Bird and squirrel TV, all day long.'],['Wand play twice a day','10–15 minutes of chase and pounce.'],['Food puzzles','Make meals a little hunt.'],['Boxes and bags','Handles cut off, new box every week.'],['Cat grass','A safe green to nibble.'],['Rotate the toys','Swap toys weekly so they feel new.'],['Climb high','A cat tree or wall shelves.'],['Hide-and-seek treats','A few treats around the room.']],
  note='Ten minutes of play before meals mimics a hunt, eat, sleep rhythm.'))

add(board=B_TREATS, keyword='peanut butter dog treats', file='peanut-butter-dog-biscuits',
 title='Peanut Butter Dog Treats: Easy 4-Ingredient Biscuits',
 desc='Peanut butter dog treats with 4 simple ingredients: whole wheat flour, xylitol-free peanut butter, an egg and water. Roll, cut and bake at 350°F for 18 to 20 minutes for about 40 crunchy biscuits. Save this classic homemade dog treat recipe! #peanutbutterdogtreats #homemadedogtreats #dogbiscuits #dogtreatrecipes #diydogtreats',
 alt='Peanut butter dog treats recipe card with 4 ingredients and 6 steps.',
 pin=dict(layout='recipe', category='treats', art='biscuits', title='*Peanut Butter* Dog Biscuits', subtitle='4 ingredients, about 40 crunchy treats.',
  chips=[['Prep','15 min'],['Bake','18–20 min'],['Makes','about 40']], ingTitle='You need',
  ingredients=[['2','cups whole wheat flour'],['½','cup peanut butter, xylitol-free'],['1','egg'],['½','cup water, plus more if needed']],
  steps=['Heat oven to *350°F (175°C)*; line a tray','Mix the flour, peanut butter and egg','Add water a little at a time to a firm dough','Roll *¼ inch* thick and cut shapes','Bake *18–20 min* until firm','Cool; jar 1 week, freezer *3 months*'],
  note=XYL))

add(board=B_SAFE, keyword='dog care tips', file='winter-dog-care',
 title='Dog Care Tips for Winter: 8 Ways to Keep Your Dog Safe',
 desc='Dog care tips for winter: wipe paws after walks to remove road salt, use paw balm, a coat for small or short-haired dogs, shorter walks in deep cold, watch for antifreeze and keep ID tags on. A winter safety cheat sheet for every dog owner. Save it! #dogcaretips #winterdogcare #dogsafety #dogcare #dogowner',
 alt='Winter dog care tips cheat sheet with 8 ways to keep dogs safe in cold weather.',
 pin=dict(layout='tips', category='dogcare', art='puppy', title='Winter *Dog Care* Tips', subtitle='8 ways to keep your dog safe in the cold.',
  tips=[['Wipe paws after walks','Road salt stings and is harmful if licked.'],['Paw balm','A thin layer protects pads on icy days.'],['A coat for small dogs','Small and short-haired dogs lose heat fast.'],['Shorter walks in deep cold','Lifting paws or shivering? Head home.'],['Antifreeze alert','Sweet-tasting and very toxic: wipe up drips.'],['Warm bed off the floor','Away from drafts and cold tiles.'],['Never leave them in the car','Cars get dangerously cold too.'],['Keep ID tags on','Snow hides scents, so dogs get lost more easily.']],
  note='Shivering, whining or slowing down? Go inside and warm up.'))

assert len(P)==28, len(P)
