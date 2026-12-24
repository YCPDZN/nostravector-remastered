# NOSTRAVECTOR Remastered · Changelog

The full, detailed history of the game, feature by feature, in the order it was built. The short guide is in [README.md](README.md).

A story-driven 3D sci-fi exploration game that runs in the browser on phones and desktops. It's set in **2125 AD**.

## Play

Open `index.html` in a modern browser, keeping the `data/` folder next to it. It needs an internet connection the first time, because the 3D engine (Three.js) and the fonts load from public CDNs. Everything else is in `data/`: the models, music and voice lines, one script file per asset. These are plain `<script>` files rather than fetched files, so the game still runs when you double-click `index.html` (file://) with no web server.

**itch.io:** zip `index.html` together with the `data/` folder and upload the zip as an HTML game. `index.html` must sit at the top of the zip.

## What's in the game

- **Main menu** with the wandering astronaut, Continue, New Game, Wanderers, Mission Brief and Settings.
- **Up to 500 wanderers** per save (the Wanderers screen shows how many you have, e.g. 499/500), and **up to 500 residents** living in the world (the resident list shows e.g. 312/500).
- **Saves without limits:** saves are stored in the browser's database (IndexedDB), which has room for hundreds of megabytes, so big rosters and long playthroughs always save. A quick copy is also kept in localStorage while it fits, so the game starts instantly; once saves outgrow it, the game reads them from the database. The game asks the browser to keep its storage permanently. Export/Import include everything. Only a browser that blocks storage entirely (some private-browsing modes) can't save, and the game says so.
- **Editing a wanderer** (Wanderers → Edit active) changes their name, identity and looks, but not their species: that is chosen once, when the playthrough begins. Start a new game to play another species.
- **Residents: sending a wanderer into the world** (Wanderers → Send into the world, tap twice): that wanderer leaves your playable list for good and lives on in the same save as a "player", like an MMO with bots instead of real people.
  - **Never playable again:** they can't be recruited, controlled or switched to. They stay on the Wanderers screen, greyed out, with where they were last seen. At least one wanderer always stays playable.
  - **Where they turn up:** in Chapters I–II, on Earth, coming and going every few minutes. From Chapter III they travel the galaxy on their own: a few minutes on one world, then a warp to the next (home, a major system, or somewhere nearby). It's a fixed schedule worked out from the clock, so the ground, space and the galaxy map always agree.
  - **Tracking them:** on the galaxy map, each resident is a marker (blue hero, white neutral, red villain) with their level and where they are; while warping, a dashed line shows the jump. **RESIDENTS** jumps to each in turn, and a system's panel lists who's there or arriving.
  - **Death and respawn:** if a resident's ship goes down (shot down as a villain, or taking too much fire helping you), they respawn on their species' home planet a minute and a half later: Earth (Human), Aridaxx (Chompy), Eris (Erisian), Malana (Grek), and set off again from there.
  - **Levels:** they keep levelling while you're away (about a level every half hour) up to **110**, past the player's cap of 100.
  - **On the ground (on-device AI):** each resident chooses what to do from what's around them: mining deposits, visiting stalls, wandering, jetpack hops, emotes (wave, dance, cheer), coming over to you, following you for a while. Heroes may hand you a few materials; villains taunt you and grab deposits near you. They never fight you on the ground.
  - **Two or more together:** they decide things between them: chat, trade, spar, race, dance, explore together, or (a hero and a villain) argue. Three or more sometimes gather as a group.
  - **Dialogue:** over 1,600 lines in `data/resLines.js` (loaded only when a save has residents): everyday lines by alignment, species, exploration (by world type and for named worlds), Chapters I–V, bosses and leaders, your own Diplomacy wars (at war, conquests, puppets, tributaries, colonies, resistance, peace), conversations between two residents, and talk topics. They pick lines to fit where you are, your chapter and your wars.
  - **Talking to them:** walk up and press E / tap WAVE: what they're up to, this place, tips, how the war is going (Chapter III on), buy a few materials (not from villains), **Real life…**, or bye.
  - **Ask something…:** type anything (the phone keyboard works too). They work out what you mean from words they know: places, leaders and bosses, species, the war, tips (matched to what you asked), trading, who they are, how you're feeling, real-world jobs. If they can't make sense of it, they're confused in their own voice (a hero apologises, a neutral says "huh?", a villain sneers) and suggest what to ask instead. Anything about not being safe always goes straight to the support conversation, never to confusion.
  - **Not knowing:** sometimes they just don't have an answer, more often at low level and right after arriving somewhere. They may not know a world you ask about ("never been to Ossian"), or answer a question with "honestly no clue, I just got here".
  - **Resident empires (Chapter III on) are OFF by default.** Switch them on with **Residents found empires** in the Resident empires panel. While off, nobody founds or expands an empire and no new wars start (any war already under way still plays out). While on, at most one empire is founded every couple of minutes, the number of empires is capped (4 to 24, scaled to your resident count) and at most six wars run at once, so a big population never spams empires.
  - When on, residents found empires on unclaimed worlds once they reach level 35 (villains first, heroes last), expand nearby, and go to war with each other using the same casus belli you have (Annihilation, Subjugation, Vassalisation, Tribute, Restoration). They never attack your colonies unless they're at war with you (see below). Wars play out over time; outcomes match the casus belli (worlds change hands, puppets, tributaries, resistances, restorations).
    - **You choose:** stay neutral, **set one empire on another** (pick the target and casus belli, or let them choose), **broker peace**, or **demand an empire disbands** (they comply, grudgingly if they're villains, and won't found another for a while).
    - **Where:** Pause → **Resident empires**, the galaxy map's **EMPIRES** button, or "About your empire…" when talking to a ruler. Their worlds are ringed in their colours on the galaxy map, with the empire's name at its capital; a system's panel says who claims it.
    - **Trash talk:** declarations, fights, victories and defeats come with matchup-specific lines (hero vs hero, villain vs villain, neutral vs neutral, hero vs neutral, neutral vs villain, hero vs villain), about 350 in `data/resWar.js`, marked ⚔ in the zone chat. Rulers at war who meet fight on the ground, or dogfight in space (where one can be shot down and respawn at home).
    - **War with you:** declare war on a resident empire from Diplomacy → Factions (tap twice), and a villain's empire may declare war on you. The score moves with your level and colonies against their strength: at 100 their empire falls, at −100 they take one of your colonies (or some units). Beat their ruler (Challenge) to win outright. A villain won't make peace in a war they started until the score passes 25.
    - **Swearing:** their fights include swearing; switch it off in the Resident empires panel ("Swearing in their fights") and it's blanked out (#@!%).
  - **Text only:** residents never speak aloud. Everything they say is written (chat, speech bubbles and the dialogue box), with no voice acting or typing sounds.
  - **Personality:** when you send a wanderer into the world you describe who they are in your own words (or tap ideas: shy, funny, grumpy, loves building, talks like a pirate, a catchphrase in quotes...). Tap a resident on the Wanderers screen to edit it later. The on-device AI reads it for traits, loves and a speaking style, which then shape how they write everything they say ("me arms hurt — by the stars"), tilt what they choose to do (a builder builds, a shy one keeps their distance, a lazy one idles), and shape their reactions.
  - **Roleplay… (safe for work):** wave, hug, high five, dance together, sit and chat, share food, tell a joke, compliment, tease, spar for fun, walk together, ask about their day, or *Do something else…* and type your own action ("offer them a flower"). They answer in character, by personality and alignment. Anything not safe for work gets a friendly in-character refusal.
  - **Bases:** residents build bases of their own (up to three, one per world): a camp, then a house, then a fortress with a tower and a flag in their empire's colours (blue-trimmed wood for heroes, stone for neutrals, black and red for villains). Bases stay put when their owner is away, are labelled ("Vex's fortress"), are solid to walk into, keep well clear of the station, your ship, stalls, towns and cities, and are saved with the slot.
  - **Real life… (out of character, villains too):**
    - *I'm stressed out:* they listen, reflect what you're dealing with (work, school, relationships, money, health, loneliness, everything at once, something else), and offer simple, widely used techniques: box breathing, 5-4-3-2-1 grounding, small things to try, sleep and worry tips, and who to talk to. They check in afterwards. They say plainly that they're a game character, not a therapist.
    - *I'm not safe right now:* they urge you to contact your local emergency services or speak to a crisis line (free, confidential, any time). No phone numbers are shown in game, so it stays immersive.
    - *Job advice:* general tips on finding a job, CVs, interviews, changing career, asking for a raise, burnout, trouble at work, starting out and losing a job, with a reminder to get advice for your own situation.
  - **In space (Chapter III on):** their ships fly around your system. Heroes and neutrals join your fights; a villain may eventually turn on you (space only).
  - **What you see:** nameplates (name, level, species, coloured by alignment), speech bubbles, and a small zone chat (bottom left; on phones above the controls, or under the objectives when held sideways; in space under the objective).
  - **Safe for the story:** they only appear in free roam: never in cutscenes, dialogue close-ups, New London, the station, nightmares or Chapter I's opening storm. They don't collide with you or touch your world or saves. Phones show up to 3 at once (without shadows), other screens up to 6.
  - **Preview:** add `?residents=all` to the address to bring every resident to where you are.
- **Opening:** a flight through the Milky Way to Earth, with five narrated quotes.
- **Character creator:** you choose callsign, species, gender, skin, hair, beard, and suit or armour colours.
- **Four playable species:**
  - **Human:** from Earth, which survived the Third World War 30 years ago and has only recently entered spaceflight.
  - **Erisian:** from the dwarf planet Eris. They travel to Earth as merchants or as bodyguards to human nobles.
  - **Chompy:** from Janira Prime and Aridaxx. They're long-lived, and some remember Sevirrus's fracturing of their empire 300 years ago. Today they're loyal to Emperor Hak Chompjak V.
  - **Grek:** from the garden space station Archiostal, guided by their god Archamus.
- **Multiple wanderers:** create several characters, switch between them at any time, and each one tracks its own chapter progress.
- **Manual save / load:** three slots, and nothing is saved unless you choose to.
- **Prologue:** a hypothermic collapse on the Antarctic ice and a rescue by James Brown, with his lines voiced.
- **Chapter I · Antarctica:** explore the research station. Objectives:
  1. Speak to James Brown (voiced).
  2. Inspect the station: the bunk, heater, window, radio and outer hatch.
  3. Sleep in the bunk.
- **The dream:** after you sleep, the leader of your species appears and speaks to you in a voiced, unnamed monologue.
- **The wake-up:** you wake to find the outer hatch open and James Brown gone. The new objective is to find him.
- **Procedural Antarctica:** step outside into endless, procedurally generated terrain in the style of No Man's Sky: snowfields, wind-cut ridges, rocky cliffs, frozen lakes, rock outcrops and ice spires, all under a blizzard. Each wanderer has their own world seed. James's footprints lead away from the station; fresh patches of prints and his lantern glow lead you to him about 400 m out (objectives: Find James Brown → Speak to James Brown). Hold Shift (or push the stick fully) to run.
- **Make camp:** once James joins you, the next objective is to set up a camp with him: build a **crafting table** (+60 XP), then a **teleporter** beside it (+120 XP), which links your camp to the station's pad. Then:
  - **Speak to James Brown:** a gold marker leads you to him. He warns (voiced) that a big storm is rolling in off the plateau, too soon to reach the station, so you'll have to build a shelter.
  - **Build a shelter:** a floor with a roof over it, closed in by walls or doorways. One side may stay open as the way in, and bigger bases of several floors and roofs work too. The objective tracks your floor, walls (3) and roof as you build.
  - **Get inside the shelter:** the storm builds for about 20 seconds after James's warning: wind and snow speed up, the snowflakes grow and a whiteout swallows the sky. When it hits at full strength, the sky darkens to slate, your exosuit flashes red and announces **WEATHER WARNING: SUPER BLIZZARD INCOMING** (SUIT), and the narrator explains how to survive it (five voiced lines with subtitles).
  - **Suit heat:** a heat gauge appears under your stamina. Out in the blizzard it drains (about 90 seconds from full to empty). It recovers inside a shelter, beside a camp heater, inside the station, and once the storm is over. Below 30% the exosuit gives its voiced exposure warning (SUIT2). At zero heat the suit performs an emergency recovery, putting you back at the station with 60% heat.
  - **Wait out the storm with James:** the super blizzard lasts five minutes of active play once it hits (the objective shows a countdown, which pauses while the game is paused), then it clears.
  - **Sleep:** a few seconds after the storm clears, James says (voiced) "I'll make a bed. Feel free to sleep." and lays a bedroll in your shelter (or beside you if the shelter is gone). Press E at the bed to sleep. In the dream, a figure you can't yet name (shown as ????) warns you not to trust James Brown. He describes the soldier James was speaking to, a faction of radical humans gathering under a new banner, and their master, who still stands beside the Federation's ruler. He names none of them. For human wanderers all seven lines are voiced (CH1GREK1–7). Erisian, Chompy and Grek wanderers hear the first three voiced, and lines 4–7 are a single non-human version shared by all three (voiced, CH1GREK4–7NONHUMAN). You wake in the morning beside the bed.
  - **Find James's rover by the teleporter:** a few seconds after you wake, James says (voiced) he wants to get out of Antarctica, and you can take his rover to the nearest ferry about a kilometre away. He parked it next to your teleporter (or the station's pad), and a gold marker shows it.
    - He then adds a second voiced line (CH1ROVER2) about his dream of the Sol System: Mars, Europa, and Saturn through a ship's window. This sets up the speech he refers back to on the pier when he betrays you.
  - **Drive to the ferry:** press E at the rover to drive it. Use W/S or the stick for throttle, A/D to steer, and E (EXIT) to get out. It does up to about 85 km/h, tilts with the snow, kicks up powder, and stops dead if you hit rocks, trees or walls. James rides with you when he's following. Inside the rover your suit heat recovers. The objective counts down the distance to the **Ross Sea ferry terminal**: a flat landing on the coast with a wooden pier, a red-and-white ferry, a terminal building and open water with drifting ice. The pier, the jetty, the gangway (a ramp with handrails) and the ferry's deck can all be walked on. The cabin is solid, and you can't step off into the sea.
  - **The betrayal:** as you reach the terminal, James steps onto the pier between you and the gangway and turns on you, in a fully voiced 15-line speech (JBBETRAYAL1–15). Near the end his hand comes out of his coat.
  - **Push James Brown into the water:** walk up to him and press E (PUSH). He goes over the side into the sea and is gone.
  - **Boss: Croxian Mascar (level 30):** a man with a scythe steps off the ferry and introduces himself as Croxian Mascar. The fight is scored by **Predator IV**, which plays from the start of the chase until it ends. James was meant to hand you over to his people. The ferry casts off and swings round to a second berth along the shore. **Run to the ferry**: down the pier, along the coast and onto the far jetty, where the ferry ties up with its gangway down (about 22 seconds after it casts off). Get up the gangway onto the deck to escape. The hull's side is a wall, so use the gangway or jump. Croxian chases you: his scythe sweeps (red ring warning) hit for 48, and his leaps onto where you were standing (red circle) hit for 60. Dodge (Q) avoids a hit, and blocking takes most of it. He taunts you as he goes (all of his lines are voiced). **Never run at him**: get close while moving towards him and he kills you outright. If you die, the fight resets to just before James turns on you. Get aboard and you escape Antarctica.
  - **Leaving Antarctica:** a letterboxed cutscene follows. The ferry pulls away from the jetty and gathers speed out to sea while the camera rises from the shore, with you at the stern and smoke trailing from the funnel. **ARRIVING IN AFRICA** fades in, the screen goes black, and **Starting Chapter II · AFRICA** appears. Your wanderer is now in Chapter II.

### Chapter II — Africa

- **Opening cutscene: the collapse.** A near-death sequence shot like a horror film, on a sun-blasted dirt road out of an African harbour (dunes, acacias, shipping containers and cranes behind you).
  - Handheld, shaking camera with dutch tilts, a low drone that keeps rising, ragged breathing and a heartbeat that races and skips. The picture blurs, drains of colour and pulses red with every beat, and your eyelids keep closing for too long.
  - Your wanderer staggers with one leg dragging, lurches sideways twice, flings out an arm to catch their balance and coughs up blood. Then they stop, hand to head, nose pouring blood into a spreading stain on the sand, and the world doubles. A full blackout blink.
  - Their knees drop out from under them, one shaking arm holds them up, and they cough blood twice more. They fall face-first in slow motion, arms trailing. The impact is a heavy crash with a red flash, and then the heart stops.
  - Lying on your side in the sand, ears ringing, vision tunnelling and fingers twitching, a weak heartbeat returns and a man sprints up the road: **Orion Mascar** (shown as ???). He drops to his knees and shakes you, speaking six voiced lines (CH2ORION1–6) in a text box while you fight to stay conscious. His jaw and mouth move with his voice, and his face is set grim and frightened rather than smiling. When he finishes, the heart flatlines and your eyes close.
  - It plays straight after the ferry, or the first time you deploy a Chapter II wanderer.
- **2 weeks later:** over black, **2 WEEKS LATER** appears and the narrator picks up the story in six lines (voiced, CH2NARRA1–6, with subtitles). You escaped Croxian Mascar of Terra Imperia, collapsed on the road, and spent fourteen feverish days being nursed by a man called Orion, who went very quiet when you whispered Croxian's name. Now you're awake. Space, E or a tap skips a line.
- **Free roam in Africa:** you wake outside **Orion's home** at the edge of the harbour town, a mud-brick house with a shaded porch, a water tank and his own teleporter pad. Africa is a second open world:
  - Rolling savanna with sand, dry grass, rocky kopjes and gullies under a warm, hazy sky.
  - Groves of flat-topped acacias (chop them for wood), HD rocks and supply crates. There's no ice and no obsidian, and Antarctica's wildlife doesn't live here.
  - The day/night cycle, building, crafting, teleporters and your inventory all carry over. Africa keeps its own builds, mined nodes and time of day, separate from Antarctica's.
  - **Objectives:** Wake up at Orion's ✓ → **Speak to Orion** (he's on the porch, with a gold marker; his four lines are voiced, CH2ORIONFREEROAM1–4, and he lip-syncs) → **Explore Africa**.
  - **Orion Mascar joins you:** after you speak to him, Orion becomes your companion at **level 14**, and he gains a level every time you do. He takes the same orders as James: **1 Mine · 2 Explore · 3 Base · 4 Wander · 5 Follow**, through the companion panel (shown as ORION · LV n) or by walking up to him (ORDER).
    - He has his own voiced replies (ORIONCOMMAND1–5), the same from Chapter II through Chapter V.
    - He follows you, and catches up if you get too far ahead. He mines rocks, trees and crates for you, and hits harder as he levels. He explores the savanna (digging as he goes), wanders nearby, or heads home to his porch.
    - He stands beside your wanderer on the main menu, just as James did.
    - **Armed:** Orion carries a **rifle** and shoots hostile animals that come near (threats come before any order). When he mines, he swaps it for his **obsidian pickaxe**.
  - Saving remembers that you're in Africa. Deploying a Chapter II wanderer who has seen the opening takes you straight back there.
- **Day and night:** outside, a full day lasts 20 minutes. The sun rises and sets with warm dusk light, nights turn dark blue with a sky full of stars, and the light and haze change with it. Each planet keeps its own time of day in your save.
- **HD Antarctica:** the ice uses an HD snow texture (tiled every 4 m, seamless across the endless terrain) under an HD polar sky panorama. Rock outcrops use an HD rock model (with colour, normal and roughness maps), and groves of bare, wind-stripped trees built from an HD bark model stand on the flatter ground. The distance haze and sunlight are matched to the sky's horizon and sun.
- **The meeting on the ice:** about halfway along James's trail, a cutscene plays: James talking with a soldier in black armour with cyan trim. The armour is a Human Federation of Sol (HFOS) design, but the Federation doesn't wear those colours. Press Space/E to advance a line, or Skip. It plays once per wanderer.
- **Lip sync:** James and all four species leaders move their jaws and mouths with their recorded voices.

## Controls

| | Phone | Computer |
|---|---|---|
| Move | Left thumbstick (push fully to run, lightly to walk) | WASD / arrow keys (run by default; C toggles walking) |
| Sprint | SPRINT button (toggle) | Hold Shift |
| Jump | JUMP | Space |
| Jetpack | Hold JUMP while in the air | Hold Space while in the air |
| Block | Hold BLOCK | Hold R or the right mouse button |
| Dodge roll | DODGE | Q |
| Attack / mine / place / use | ATTACK | Click (without dragging) or F |
| Look | Drag the right side | Drag the mouse; wheel to zoom |
| Interact / advance text | TALK / LOOK / TAKE button, or tap the text | E or Enter |
| Hotbar | Tap a slot | 1–6 (once James has joined you: mouse wheel) |
| Order companions | Companion button (JAMES) under your objectives, or walk up and tap ORDER | 1 Mine · 2 Explore · 3 Base · 4 Wander · 5 Follow · V picks which companion (or Everyone) |
| Build | BUILD button | B opens the build menu · F / click places · X stops building |
| Zoom (outside, once James has joined) | — | − / = |
| Inventory & crafting | Bag button | I or Tab |
| Earth map | Tap the minimap | M |
| Pause | ☰ button | Esc |

## Survival

- **Health and stamina:** sprinting, jumping, dodging and swinging cost stamina, which refills when you rest.
- **Movement and combat animations:**
  - **Sprint:** long strides, pumping arms and a hard forward lean, kicking up snow as you go.
  - **Block:** arms crossed in front of you behind a hexagonal suit shield. Attacks from the front do a quarter of their damage and cost 14 stamina each, with a knock-back. You move slowly and can't sprint while blocking, and blocking stops when your stamina runs out.
  - **Jetpack:** a twin-nozzle pack on your back. Hold jump in the air (or after stepping off a ledge) to thrust upwards with flame and smoke, leaning into the direction you're moving, and steer better than in a normal jump. Fuel (an orange bar under stamina) lasts about 3 seconds and refills on the ground.
- **Gathering:** attack rocks (stone, sometimes scrap metal), ice spires (ice, sometimes frost crystal) and supply crates (scrap metal, cloth, sometimes frost crystal). Three crates sit near the station to get you started.
- **Crafting** (Inventory → Craft):
  - Ice pick: doubles mining and melee damage.
  - Med kit: +40 health.
  - Thermal lamp, wind barrier and signal beacon.
  - Camp heater: heals you while you stand nearby.
- **James Brown, companion:** after you find him and he finishes speaking, James joins you. He carries his own rifle (slung on his back, ready for when hostile creatures arrive) and takes orders:
  - **1 · Mine:** heads for the nearest rock, ice spire or crate, mines it with his pick and adds what he finds to your bag.
  - **2 · Explore:** scouts on his own, up to ~260 m away, and sometimes brings back a resource.
  - **3 · Meet me back at base:** walks back to the station and waits by the door (and is inside when you go in).
  - **4 · Wander around:** strolls around where he is.
  - **5 · Follow me:** the default. If you get more than 40 m ahead, he catches up by appearing just behind you.
  Each order gets a voiced reply from James (Chapters I and II; he has different lines when he rejoins you later). On a phone, tap **JAMES** under your objectives, or walk up to him and tap **ORDER**. He shows as a green dot on the minimap.
- **Voiced scenes:** the meeting cutscene (James and the soldier) and James's lines at the end of the trail are fully voiced with lip sync.
- **Main menu by chapter:**
  - **Chapter I to early Chapter IV:** the normal blue menu, the original theme, and the year 2125 AD.
  - **Chapter IV, after the time skip:** always blood red: every screen, from the main menu (all eight buttons included) to the in-game HUD, pause and inventory menus, uses the red interface, red night with falling ash, the Chapter IV theme, the year 2127 AD, a taunting voice, and a rewritten mission brief.
  - **Chapter V onwards:** back to the normal menu and the original theme, still in 2127 AD. **Settings → Menu style** lets you switch to Blood red (which brings back the Chapter IV theme and the voice).
  - To preview, add `?menu=ch4pre`, `?menu=ch4` or `?menu=ch5` to the game's address.
- **Main menu:** the backdrop and the corner panel follow where the active wanderer's save is:
  - **Chapters I–II, and Earth in any chapter:** Antarctica at polar night, with aurora and snowfall. Once James has joined you, he walks alongside your wanderer.
  - **Chapters III–V, aboard the ship:** your dropship cruising through the system you saved in, past the world you were nearest, with that system's star (or Sagittarius A*). In the blood-red Chapter IV menu, space is tinted red too.
  - **Chapters III–V, landed:** the ground takes the colours of the world you landed on (Archiostal's gardens when docked).
  - **Corner panel:** the place (system or planet), who holds it now, and your alignment. Takeovers change the name: the Catharsis in Chapter IV's Grek space, the Grek again in Chapter V, and your own Diplomacy (your colonies and their governors, conquests, occupations, renamed puppets, restored states, tributaries, and wars). Continue and the save slots name the system or world as well.
  - In the blood-red Chapter IV menu, the voice's taunts sit above the panel (on phones, along the bottom in place of the footer).
- **Options:** in the pause menu (and Settings on the main menu) you can turn the music on or off separately from all sound. Both choices are remembered.
- **Nostrapedia** (main menu): the in-game encyclopaedia. **Leaders** holds detailed files on the four species leaders. They are classified until Chapter III, except the leader of your wanderer's species, whose file opens once you have met them in your dream.
  **Companions** holds files on the people who travel with you. James Brown's file is open from Chapter I; the rest are redacted and open as the story continues (Chapter II, III or IV).
  **Ancient figures** is open from the start: history files on people you never meet in the game. They cover **Lord Sevirrus** (defeated in 1800 AD at Alphinos, capital city of Aridaxx), **Shakhak Chompjak** (founder of the Chompy Empire, c. 1.5 billion BC to 199,999,998 BC, victor over the Grob leader Javek at Steca) and **Lianna Erisconos** (mother of Vishara, Alexia and Nyrexia, former Grob Governor of Eris, c. 2.5 billion BC to 1 billion BC).
  **Terra Imperia** appears from Chapter III, with files on its leadership; one of them changes as the story moves through Chapters IV and V.
  Two further sections are **classified**: their files show only redaction bars until they are declassified in Chapter IV, after which they appear in full colour.
  **Creations** lists what you've made in Custom creations; full entries for them are coming soon.
- **Custom creations** (main menu): creator tools in the spirit of Spore's editors and Galactic Adventures. Creations are stored on this device separately from save slots, and are only saved when you press Save.
  - **Species creator:** build a creature with a live 3D preview (drag to rotate, scroll to zoom, Walk to see it move). You can set legs (0, 2, 4 or 6), leg length, arms, body length and width, tail, back spikes, neck, head, snout, 1–8 eyes, horns, ears, skin pattern (plain, stripes, spots, bands, scales), three colours, bioluminescence and size. Add lore: temperament, diet, homeworld and a description.
  - **Planet maker:** pick a preset (terran, ice, desert, ocean, volcanic, jungle, toxic or gas giant) and tune the seed, sea level, continents versus islands, mountains, size, colours, atmosphere, clouds, rings, moons, climate, gravity and life.
  - **Characters:** five ready-made characters from two games, each rigged automatically and armed: from *Project BC*, Josiah Richards (golden chains), Peter Chambers (rifle), Gareth Williams (dual pistols) and Kevin Murderhorn (black chains); from *Sevirrus*, Lord Sevirrus of Janira Prime (black sword, with a slasher-style neck snap). Each has a full biography, and you can preview Idle, Walk and Attack. You can also **upload your own .glb**: it's rigged automatically (using its skeleton if it has one, named arm/leg groups if it has those, or by splitting the model into head, arms and legs), and you can give it a name, weapon, height, description and the neck twitch. Uploads are stored in the browser's IndexedDB on this device.
  - **Adventure maker:** name and summarise an adventure, choose its planet (Earth or one of yours), set the difficulty and XP reward, cast up to 8 characters (Human, one of your species or any character, as ally, neutral or enemy, each with a line of dialogue), and write up to 8 acts with goals (reach, talk, collect, defeat, explore, survive), a target and story text. The preview shows your cast on the stage under your planet. Playing adventures comes in a later update.
- **Levels 1–100:** every wanderer earns XP and levels up from 1 to a maximum of 100. The level and XP bar sit above your objectives, and the level shows in the Wanderers list and on the main menu.
  - **XP from:** mining (rock 12, ice 10, crate 15; half when James mines), crafting (tools 30, everything else 20), placing builds (8), walking outside (1 per 40 m), hunting (skua 30, leopard seal 70, elephant seal bull 130; half when James makes the kill), and story moments (inspecting 15 each, talking to James 50, resting 100, stepping outside 50, the meeting 100, finding James 150, James joining 250).
  - **Each level:** +2 max health (298 at level 100), and a full heal on level up. Levels 20, 50 and 80 each add +1 mining damage.
  - XP needed per level grows from 200 (level 1→2) to about 70,000 (99→100); reaching level 10 takes about 7,400 XP, level 50 about 448,000, and level 100 about 2.7 million. Wanderers made before levels existed get XP for the story they've already played.
- **Antarctic wildlife:** the ice is no longer empty.
  - **Emperor penguins** (passive) waddle about in colonies of 6–12 and belly-slide away if you get too close or hit them. They can't be hurt.
  - **South polar skuas** circle overhead and dive-bomb you (6 damage).
  - **Leopard seals** hunt you on sight within about 20 m and bite hard (12 damage).
  - **Elephant seal bulls** are territorial: get within 9 m and they rear up and charge (20 damage), but they give up if you back off.
  Hostiles show as red dots on the minimap, have health bars once hit, and bring in the combat music. Dodging (Q) avoids a hit. James shoots at anything hostile near you with his rifle. If your health hits zero you black out and wake at the station with half health, keeping your items. Creatures drop **blubber** and **skua feathers**, used for two new recipes: the **Seal ration** (restores 25 health) and the **Insulated lining** (+20 max health while carried). The area around the station stays safe.
- **Minimap and Earth map:** outside, a heading-up minimap (top right) shows the terrain, the station, your beacons and a gold diamond on the current objective, with its distance. Tap it or press M for the full north-up Earth map with your coordinates.
- **Antarctica exploration music:** four tracks play while you're out on the ice, shuffled with quiet gaps of 9–25 seconds between them. The music fades when you go inside, softens during pauses and cutscenes, and steps aside for combat themes.
- **Combat themes:** five tracks (Predator I–IV and Wonders of Laniakea, combat version). In play, one is picked at random whenever something hostile engages you; it takes over from the ambient music and fades out a few seconds after the fight ends. You can preview them in Settings → Combat themes, where each tap plays the next track.
- **Companion chatter:** companions speak up in a fight now and then, never more than a few lines a minute. Settings → Companion chatter (or Options in the pause menu) switches between NORMAL, LESS and OFF.
- **Held items:** whatever is selected in the hotbar (ice pick, med kit, thermal lamp, or a placeable) is shown in your right hand, positioned to fit your species.
- **Placeables:** select a placeable in the hotbar (lamp, wind barrier, heater, beacon) and a green preview appears in front of you; attack to place it. Walk up to it and press E (TAKE) to pick it back up.
- **Base building** (B, or the BUILD button): a No Man's Sky-style build menu.
  - **Pieces:** floor, wall, doorway, roof and ramp, each in **wood, stone, metal, obsidian or ice** (2–3 of that material per piece).
  - **Placement:** pieces snap to a 3 m grid. Walls and doorways sit on the grid lines, and turn to face the way you're facing. New pieces line up with the heights of what you've already built, so you can stack storeys: build a ramp, walk up it, and lay floors on top of your walls.
  - **Walking:** floors, roofs and ramps can be walked on, and walls block you. Doorways can be walked through. You can also land on and walk along the tops of walls and crafting tables, and if you ever end up inside a wall, rock or tree you can always walk back out.
  - **Changing your mind:** while building, walk up to a piece and press E (TAKE) to dismantle it for a full refund. The preview turns red when you can't place a piece, or can't afford it.
- **New materials:**
  - **Wood:** chop trees (2–4 each, +14 XP; James chops them too), or find it in supply crates.
  - **Obsidian:** from rare black volcanic glass outcrops. You need the ice pick selected to break them.
  - **Metal plate:** refined from 3 scrap metal at a crafting table.
- **Crafting table** (build menu → Structures): refined recipes (metal plates) and teleporters only work within 5 m of one. Inside the station counts as having one. Press E at a table to open crafting.
- **Merchants:** an Erisian trader keeps a stall on the ice (a pink diamond on the minimap). Press E to trade, selling resources for **Units** and buying materials, med kits and rations. Your Units balance shows in the inventory. Each planet the story reaches gets its own merchants.
- **Teleporters:** a teleporter pad stands outside the station, and you can build your own at any base (it needs a crafting table nearby). Every pad joins one network: step onto a pad and press E to pick a destination. You can rename your bases, and pads show as cyan rings on the minimap. Pads on other planets are listed under their planet, and you can reach them once the story takes you there by ship.
- **Nothing is lost between chapters:** your inventory, Units, everything you've built (stored per planet) and your companions' orders belong to the wanderer, not the chapter, so they carry into every chapter.
- **Commanding companions:** the companion panel and the 1–5 keys work for any companion in your party. With more than one companion, the panel shows who you're commanding; tap a name, choose Everyone, or press V to switch. Orion joins in Chapter II and Nico in Chapter III; the others join in later chapters.
- What you mine and build is remembered per wanderer and saved with your save game.

## Repository layout

```
index.html                  the game code, UI and loader (about 0.8 MB)
data/                       every model, texture, music track and voice set as <id>.js, loaded by index.html
assets/models/              source 3D models (.glb); primes/, vectors/, companions/ and terra_imperia/ and ancient/ hold Nostrapedia figures; characters/ holds the Project BC and Sevirrus models, including hfos_soldier.glb (original HFOS colours)
assets/audio/               main menu themes (incl. Chapter IV), combat themes (combat/), Antarctica exploration music (antarctica/), opening narration, James Brown's lines (prologue + Chapter I)
assets/models/world/        HD rock and tree-bark models (packed with JPEG textures into data/)
assets/models/companions/   Nico (Lady Luck) model
assets/audio/music_africa/   Africa exploration music (CH2AFRICA1–5)
assets/audio/storm/         exosuit warning (SUIT, SUIT2) and narrator lines (NARRATOR1–5) for the super blizzard
assets/textures/            HD Antarctica sky panorama and snow texture (packed as JPEG into data/)
assets/logo_reference.png   logo / font style reference
```

The files in `assets/` are the source copies. The game doesn't load them directly; it loads the packed copies in `data/`.

## Saves

The game never autosaves. It writes progress only when you choose **Save game**, either from the main menu (Save / Load) or from the pause menu in a chapter.

- **Export / import (for itch.io and other browsers):** on the Save / Load screen, **Export saves** downloads one file (`nostravector-saves-YYYY-MM-DD.json`) holding every save slot, wanderer, setting and custom creation, including uploaded .glb models. **Import saves** (tap twice to confirm) loads such a file and replaces what's on this device, then reloads the game. Browsers, and itch.io's game frames especially, can wipe site storage, so export now and then. Only saved progress is exported, so save first.
- There are three save slots. Each holds all your wanderers, the active one, their chapter progress, and where you were standing if you saved in the station.
- Changes since your last save are kept only in memory and are marked **UNSAVED**. Loading or overwriting a slot asks you to confirm.
- **Delete save** (in Save / Load or the pause menu) clears a slot after a second tap to confirm.
- Each wanderer remembers exactly where they were, in every chapter, and saving, loading, Continue and going to the main menu all put you back on that spot (never a chapter's starting point):
  - **Chapter I:** in the station or out on the ice, and **behind the wheel of the rover** if you saved while driving (the rover stays exactly where you left it).
  - **Chapter II:** in Africa and Ad-Nostra, back in Antarctica, in New London, and **partway through the escape from New London** (the chase picks up where you saved, with Orion and Nico beside you).
  - **Chapters III–V:** in space, in a world's sky, on any planet, at Ad-Nostra, and **aboard the Nostra**: on the same deck, where you stood, in flight or landed.
  - Scenes you can't pause in (conversations, cutscenes, the trial) can't be saved partway through either. A boss fight saved partway through starts that fight again.
- When the game starts, it reads your most recent save so Continue picks up where you left off. That only reads; it never writes.
- Saves live in the browser's local storage, so each browser and device keeps its own slots.

### Weapons and tools update
- **Obsidian pickaxe:** a new tool and an upgrade on the ice pick. You craft it at a crafting table from your ice pick (which is used up), 3 obsidian, 2 wood and 1 metal plate. It triples your mining and melee damage (the ice pick doubles it), hits animals harder, breaks obsidian, and has its own black-glass model in your hand.
- **James uses his rifle now:** when he shoots, the rifle comes off his back and up to his shoulder, with both hands on it and the pick put away. When the fight ends, it goes back over his shoulder. The same rifle logic drives Orion.

### Africa music and the split build
- **Africa has its own music:** five exploration tracks (CH2AFRICA1–5) play as a shuffled playlist with quiet gaps between them, the same way Antarctica's do. Crossing between Antarctica and Africa fades one playlist out and starts the other.
- **No more single-file limit:** the embedded assets moved out of `index.html` (which was 94 MB, close to GitHub's 100 MB limit) into `data/`. The game itself hasn't changed.

### African wildlife
Africa's savanna now has its own animals, all built and animated in code. They trot at walking pace, gallop when running, graze when standing, and swish their tails.
- **Passive: Thomson's gazelle.** They roam in herds of 5–9 and the whole herd bolts when you get within about 15 m. You can hunt them for raw meat (and sometimes cloth). James and Orion never shoot them.
- **Neutral: Cape buffalo.** They graze in groups of three and ignore you until you hit one. Then the whole herd charges (*The buffalo herd charges!*). They give up after about 12 seconds or once you're far enough away. Companions only shoot a buffalo that's already charging.
- **Predators:**
  - **Lions** hunt in pairs. A lion stalks slowly at first, then charges hard.
  - **Spotted hyenas** run in packs of three. When one sees you, the whole pack comes, and they fan out around you instead of queueing in a line.
- **New food:** animals drop **Raw meat**. Craft **Roast meat** from 1 raw meat and 1 wood; it restores 30 health. Seal rations need ice, so this gives Africa its own way to heal.
- **Combat music:** fights in Africa use the same Predator combat themes as Antarctica.
- **Blacking out in Africa:** you come to outside Orion's home. Once Orion has joined you, he carries you back there.

### Nostrapedia: Lore events
A new **Lore events** tab sits next to Ancient figures. When you open an event, the figures who were there stand on the stage, but only those whose own Nostrapedia file you've unlocked.
1. **The Third World War** (ended in the 2090s). The United States, China and Russia fought each other despite sharing one United Nations banner. It is said Orion Mascar fought alongside Thomas Hawthorne. Their names stay redacted until you meet them: Orion in Chapter II, Hawthorne in Chapter III.
2. **The Massacre at Carax** (1790 AD). Sevirrus massacred the Chompy mining world of Carax under orders from the Cult of Zark.
3. **The Murder of Jakal Chompjak XVI** (before 1790 AD). Sevirrus killed his cousin Damix Chompjak, then his own father, and seized the empire.
4. **The Siege of Carax** (1800 AD). While Sevirrus was pinned down on Aridaxx by his uncle Jazmak and by Arixal, Hanaxa and Aniz Chompjak, Am-Grek's Grek took Carax. Arixal defeated both Jazmak and Sevirrus and put Hanaxa on the throne.
5. **Sevirrus' Redemption** (1826 AD). After 26 years in prison, the Chompy Empire released Hak (once Sevirrus). He returned to Carax and defeated the High Priest of Destruction, breaking the Cult of Zark.
6. **The Siege of Carax: the Catharsis** (Chapter V). Redacted until Chapter V, the second siege you witness after the final boss of Chapter IV. Carax is the Catharsis capital by then, and the allies (the Chompy Empire, Archamus, the Erisian Empire, the Grek and the Human Federation of Sol, with you among them) attack it. At the top of its five-floor bastion, the same summit where Hak was blinded in 1826, they defeat **Lord Zark**; the Catharsis is destroyed, Hawthorne dies, and its worlds pass to you. On the stage, an 8.5 m Lord Zark towers over the six who beat him: Archamus, Vishara, Hak, your own wanderer as they look now, Am-Grek and Darius.

### Lord Sevirrus: red eyes and the neck snap
- **Red eyes:** Sevirrus's irises are now blood red with a faint glow and near-black pupils, everywhere his model appears: the Nostrapedia (Ancient figures and Lore events) and the character viewer.
- **Slasher neck snap:** every few seconds his head snaps sideways and tilts, holds, then eases back. It always goes the same way, never alternating left and right. It now plays on his Nostrapedia figure too, not only on the rigged character.

### Fix: combat theme preview
- A combat theme you play from **Settings** now stops when you leave Settings, and the main menu theme fades back in. Before, it kept playing through the menus until you went back into Settings and cycled it off.

### Alignment (KOTOR / Mass Effect style, every chapter)
- **Your chart:** press **L**, or choose **Alignment** in the pause menu. A vertical bar runs from **ENLIGHTENED HERO** (cyan, top) through **NEUTRAL** (grey, middle) to **AWAKENED VILLAIN** (red, bottom). Every wanderer starts at grey (0). As you move up or down, the marker, the fill and your rank stay grey with a hint of cyan or red that grows stronger the further you go. The scale runs from −100 to +100; you're a hero at +34 or above and a villain at −34 or below. Your alignment is saved with your wanderer and carries through every chapter.
- **Companion charts:** the Alignment screen shows only the companions you have with you right now: James in Chapter I, Orion from Chapter II, and anyone who joins later. Characters from the other NOSTRAVECTOR games (the Project BC cast and Lord Sevirrus) appear only once they've been brought into your party. Party members also show an **Influence** bar. A companion's Nostrapedia file shows their chart only while they're travelling with you.
  - Starting points come from each character's alignment: Good +45 to +65, Neutral around 0, Evil −55 to −75.
  - James Brown's chart reads **UNKNOWN** with a "?" marker, and he approves of everything you do.
- **Character model:** a 3D model stands beside the big chart, slowly turning. It shows your own wanderer by default, as they look right now. Click a companion's card and the big chart and model switch to that companion alone, life-size and large. Click the card again, or **Back to you**, to return. Lord Sevirrus keeps his red eyes and neck snap here too.
- **Darker clothes:** going down the villain path darkens outfits. Nothing changes until −15. From there clothing (never skin, hair or eyes) slides toward near-black, and it's fully dark by −80.
  - Your wanderer: the suit and accents darken with your own alignment. It works for every species and is back to default colours once you're neutral or good again.
  - Companions: each companion's outfit follows their own alignment, in the world, on the main menu and in the Alignment viewer. Characters who start out as villains (Sevirrus, Kevin, Peter, Josiah and the like) stay exactly as they are.
- **Nostrapedia follows your save:** a companion's Nostrapedia file shows the alignment they have in this save. The order/chaos side of their original alignment is kept, and the good/evil side follows their chart (Good from +15, Evil from −15). Orion pushed to −55 reads *Chaotic Evil · was Chaotic Good*, both in the list and in his file, and his figure wears his darkened outfit. A new game, or a companion you've never influenced, shows the original alignment.
- **Tyrotaronus in the Vectors section:** Tyrotaronus is also filed under the Oilkoumene Vectors. That file follows the same alignment, so in the Chapter V villain preview it reads *Neutral Evil · was True Neutral*. Because he's scaled, only his silver armour darkens.
- **Deeds:**
  - Heroic: **Share food** with a companion (key **6** or the companion panel; uses a roast meat or seal ration) +4. Kill a hostile animal while you have companions with you +1. Build a camp heater or signal beacon +1 (counts the first 10).
  - Villainous: **Intimidate** a companion (key **7**) −4. Attack a peaceful buffalo herd −3. Strike a harmless penguin −2. Kill a gazelle while you're at full health, for sport rather than food, −2.
- **Companion reactions:** heroic companions favour good deeds and dislike evil ones, villainous companions the reverse, and neutral companions simply drift with you. Losing influence never makes anyone leave. Instead, their own alignment slides in the direction you pushed it.

### Nico, companion (Chapter III on)
- **Orders, just like Orion:** **1 Mine · 2 Explore · 3 Base · 4 Wander · 5 Follow**, through the companion panel (shown as **NICO · LV n**; tap her name, or press **V** to switch between Orion, Nico and Everyone) or by walking up to her (**ORDER**). Each order gets a reply in her own words (text only for now).
- **Level 30** at the escape, and rising with you.
- **Fighting:** she draws both pistols on anything hostile nearby and fires fast, with muzzle flashes and tracers. When she mines, she swaps them for an obsidian pickaxe, then draws again when she's done.
- She shows as a pink marker on the minimap, can be lent or put on a puppet's throne in Diplomacy like Orion and James, and reacts to your good and evil deeds.
- **Main menu:** she stands on your right, with Orion on your left (beyond James, if he's still with you), and walks with you the same steady way Orion does.

### Fix: shooting animations (Orion, Nico, James and others)
- **What was wrong:** models without a skeleton are split into arms, legs and head by where each part sits. Hands, gloves and fingers hang below hip height, so they were put with the **legs**: when Orion or Nico raised their guns, their arms went up and their hands stayed at their hips. Nico's coat tails and hair were put with her **arms**, so they flew up in a black mass when she aimed, while her real upper arms stayed on her body.
- **Now:** parts are sorted by name first (hands, gloves, fingers, sleeves and shoulders go with their arm; capes, coat tails, hair and hips stay on the body), and each shoulder pivots at the top of its upper arm, not at a guessed height. Orion shoulders his rifle with both hands, Nico aims both pistols straight ahead with her coat left where it is, and James's hands come up with his rifle too.
- **Carrying a rifle:** when not firing, Orion (and anyone with a rifle) holds it at a low ready, muzzle forward and down, instead of hanging straight down into the ground.

### Fix: where you are, everywhere it's shown (Chapter III on)
- **The big map** (M on foot, or tap the minimap) is titled with the planet you're on (ARCHIOSTAL, VENUS…), with its system and faction underneath. It used to say EARTH everywhere.
- **The chapter line** (HUD and pause menu) names the planet you're on, or the system you're flying through: *Chapter III · Venus*, *Chapter III · Malana Prime*.
- **Saves** are named the same way: *Chapter III · Venus*, with *On Venus · Sol* (or *In space · Steca Prime*) underneath, instead of "Antarctic wilds" or "Station". **Continue** on the main menu says where it will put you.

### Fix: Orion missing after loading a save
- A Chapter III save always resumes in Chapter III (in space, or on the planet you were on), even if it's missing older story flags. Before, such a save could drop you back into Chapter I's Antarctica, without Orion.
- Once he's joined you, Orion now comes into every world you arrive in, however you got there, just as Nico and your crew do.
- **Only one Orion:** arriving somewhere asks for Orion twice in quick succession (entering the world, then the area's own setup). On a first visit both calls used to load him, leaving a second, frozen Orion standing in New London (and anywhere else this happened). Now every call shares the one load.

### Music in space (Chapters III, IV before the time skip, and V)
- Nine tracks play in a shuffled loop, never the same one twice in a row, while you fly and on every world you land on, carrying on unbroken through landings and take-offs: **Space Theme I–III, Vast Horizons, Wonders of the Galaxies, Inner Tranquility** and **Free Roam I–III**.
- They play in Chapter III, in Chapter IV until the two-year time skip, and again in Chapter V. Combat music takes over in dogfights, as it does on the ground.
- Each track is its own `data/spN.js` (sp1–sp9, in the order above; sources in `assets/audio/music_space/`), fetched only when it's about to play, with the next one loaded behind it, so the game's first load isn't any slower.

### The Nostra (NV1): your ship
- **The ship:** from Chapter III you fly the **NV1 Nostra**: a long black hull with gold trim, **NOSTRA** down both flanks and **NV1** on the nose and engine pods, mandible prongs at the bow, twin raked dorsal fins, open-frame wings carrying two big engine pods, and twin main engines, all glowing blue. Three rows of amber windows are her three decks. She replaces the old dropship in space, on the ground and on the main menu's space backdrop (the nightmare's prophecy fleet keeps the old silhouette).
- **Rigged:** four landing legs fold out as she sets down and tuck away on take-off, the boarding ramp lowers at the stern once she's down, her engine flames follow the throttle, and the wingtip nav lights blink red and green.
- **Aboard: three decks you can walk.** Walk up the ramp (**Board the Nostra**), or press **E** / tap **DECKS** in space (not while hostiles are about; the ship holds her position).
  - **Deck 1 · Cargo & engines:** the cargo bay, the ramp, a **crafting bench** (counts as a crafting table), a weapon rack and the reactor (check it for warp cells, drive and hull).
  - **Deck 2 · Crew deck:** bunks (**rest** to restore your health), the galley (cook), the mess table and a lounge. Companions you've dismissed wait here.
  - **Deck 3 · Bridge:** the great bow window, side stations, the **holo-table** (the galaxy map, in flight) and the **pilot's seat**: take off from the ground, or take the helm again in space.
  - A **lift** joins the decks.
  - **Tap or click anything you can use:** the lift, bench, galley, bunks, reactor, ramp, pilot's seat, holo-table and companions waiting aboard. Close by, it's used straight away; further off, you walk over (steering round tables and crates) and use it when you get there. Moving yourself cancels the walk. With a mouse, the cursor turns to a hand over anything usable. E / the action button still work as before. The hotbar and health bars stay on screen aboard.
  - **Save anywhere:** in space, aboard or on the ground. A save made aboard is called *Aboard the Nostra · Venus · Bridge* (for example) and loads you back aboard, on the same deck, where you stood, in flight or landed. The chapter line reads *Chapter III · The Nostra · Venus* (or the system, in space); it used to show the HUD's placeholder, *Chapter I · Antarctica*.

### Sol, expanded: moons and dwarf planets
Every one is landable, with its own look:
- **Mars:** Phobos, Deimos.
- **The belt:** **Ceres** (a Federation mining colony).
- **Jupiter:** **Io** (yellow sulphur plains and lava lakes, deadly), **Europa** (an ice shell with rust-brown lineae, split by cracks of open ocean you can swim in), Ganymede, Callisto.
- **Saturn:** Mimas, **Enceladus** (white ice with a few open cracks), Rhea, **Titan** (orange haze over dunes, with methane lakes you can swim in), Iapetus (two-toned).
- **Uranus:** Miranda, Titania, Oberon. **Neptune:** Triton.
- **The far dark:** **Pluto** and Charon, Haumea, Makemake, joining Eris and Dysnomia.

The galaxy map marks moons, dwarf planets and worlds with open water. Inner moons fly the Federation's flag; the outer ones are unclaimed. Icy shells use a new terrain type (`ice` in `PKIND`). Coming down over open water (Earth's oceans, Europa's cracks), the Nostra sets down on the nearest shore.

### Phones, both ways up

Every screen was checked on a phone held upright (390×844) and sideways (844×390): the menus, the Nostrapedia, Custom creations, all four chapters' play screens, inventory, crafting, the map, shops, teleporters, dialogue, the companion orders, diplomacy, side quests, Resident empires, Options, the cantina brawl, space, the galaxy map, the ship decks and the cutscenes. What changed:

- **Title screen, sideways:** the logo shrinks and the rows tighten, so all eight menu items fit (Custom creations, Nostrapedia and Settings used to fall off the bottom). The mission brief wraps instead of running off the edge, and the screen scrolls if a list is ever too long.
- **Nostrapedia tabs:** on phones the eight tabs are one row you swipe, which keeps the open tab in view and gives the file itself more room.
- **Companion orders, sideways:** the list opens as a scrollable panel beside the Following companions box, instead of running over the move stick and off the screen. Upright, it stops above the stick and scrolls.
- **Pickup messages, sideways:** they sit above the move stick, not on it.
- **Shops and other menus, sideways:** less padding and a compact header, so the lists get the height.
- **Custom creations, sideways:** a compact header and tabs, so the editor form gets the room. Sliders are taller and easier to grab on touch screens.
- "New species" no longer reads "New specie".
- The game can be added to a phone's home screen and opens full screen.

Desktop is unchanged.

### Your story in the Nostrapedia

The Nostrapedia's **Lore events** tab now records your own story from Chapters I and II, plus the nightmare at the start of Chapter III. Each event stays hidden until you finish its mission, and a toast tells you when a new one has been added. Once you are past a chapter, all of its events are there.

| Event | Appears when you… |
|---|---|
| The Survivor of the Drop | sleep at the research station (it names the leader you dreamt of) |
| The Meeting in the Snow | find James Brown out on the ice (the soldier's masters stay redacted until the trial) |
| The Super Blizzard | wait out the storm with James |
| The Betrayal at the Pier | escape Antarctica on the ferry |
| The Man Who Asked No Questions | speak to Orion |
| The Night of the Lions | check on the woman at the farmhouse |
| The Brawl at the Salt Lantern | are arrested by the Federation |
| The Trial in the House of Commons | stand trial (Hawthorne's greeting depends on your species) |
| The Escape from New London | escape to the ship in Parliament Square |
| *Your* Chapter III nightmare | have the nightmare above Earth. There are four (The Nightmare of Sevirrus for Chompy, The Vision of the Citadel for Erisians, The Nightmare of New London for humans, The Prophecy in the Dark for Grek), but your species is fixed for the whole game, so you only ever see your own |

Each event shows the people who were there, as they were at the time.

### Companions, all the same way
- **One walk for everyone:** every companion now walks with Nico's and Orion's walk: legs swinging, arms swinging against them, a gentle sway at rest. That includes James Brown (his lantern arm swings too, less when he's holding it up), the crew you recruit, and anyone who joins later. It's one shared function (`compWalkPose`), so a new companion gets it for free.
- **Give [name] orders:** walk up to any companion and the prompt names them: "Give Orion orders", "Give Nico orders", "Give Peter orders" and so on, for the crew too (before, only Orion and Nico had a prompt). Pressing E opens their orders with them already chosen. When someone joins you, the banner says "GIVE [NAME] ORDERS".
- **The Following companions box:** the box under your objectives is now called **FOLLOWING COMPANIONS**, with how many are with you. Tap or click it to see each companion's **level** and what they're doing (Following, Mining, Exploring...). Tap one (or Everyone) to give them orders. V still cycles through them on a keyboard.
- **Ready for later:** a story companion from the Nostrapedia (Khazglar, Charon, Kizna and the rest) only needs adding to your party to walk, fight, follow orders and show up in the box, using its Nostrapedia model.

### Into the atmosphere, and the real Earth (No Man's Sky style)
Coming down to a planet no longer drops you straight onto the ground. Below 420 m you fly **into its sky**, and you choose where to land.
- **Flying in a world's sky:**
  - The whole planet is there to fly over. Its ground is drawn as six faces of tiles that split finer the closer you are, so mountains rise on the horizon and the world curves away below you.
  - You get the sea, drifting clouds, a sky that's blue by day and black by night (the same 20-minute day as on the ground), and stars when you climb.
  - **W / S** throttle, **A / D** turn, **↑ / ↓** (or drag) pitch, **Shift** afterburner. On a phone: the stick, THRUST, BRAKE and BOOST.
  - The ship levels itself, and won't let you fly into the ground ("Terrain · pull up").
  - **Climb above the ceiling** (about 4 km over Earth, less over small worlds) and you're back in space.
  - The galaxy map and the decks wait until you're out of the atmosphere.
  - **Small worlds are drawn bigger** on the ground and in the air, at least 2.4 km in radius (the Moon is nearly four times its old size, a little moonlet eight), so there's room to fly. Their hills are a little gentler for it.
- **Landing where you like:**
  - Press **E** (or tap **LAND**) anywhere below about 1.5 km. The Nostra sets down a little ahead of you.
  - Over water, she finds the nearest shore.
  - Over a city or a wonder, the button names it ("LAND · PARIS") and she sets down on its landing ground.
- **Taking off** lifts you back into the sky over the same spot, ready to fly on and land somewhere new.
- **Saves:** a save made in the sky puts you back in the sky.
- **Capitals:** Alphinos, Karribassa and Citadel el Erisconos now stand at fixed places on their worlds. You can see them lit up from the air, with a marker, and fly to them. Land near one and you set down at its edge.
- **The ground is no longer a mirror image:** east is east and north is north, so what you saw from the air is where you land. Older saves on a planet are moved to match.

**Earth, as it really is.**
- **The real continents:** Earth's coastlines come from Natural Earth's 1:50m land map (public domain). Over them, by hand:
  - **Mountains and plateaus:** the Himalaya and Tibet, the Andes and Altiplano, the Rockies, Alps, Atlas, Urals, Ethiopian Highlands, Kilimanjaro, Fuji and the Southern Alps.
  - **Ice and climate:** the ice sheets of Antarctica and Greenland, plus the deserts and rainforests.
  - **Rivers:** the Nile, Amazon, Mississippi, Yangtze, Danube, Ganges, Yamuna, Congo and Seine, each carved down to the water.
- **Scale:** on the ground and in the air, Earth is drawn at 14 times its space scale (33.6 km across the middle), so crossing the Atlantic takes about a minute on afterburner. Every city and wonder sits at its real latitude and longitude.
- **Eight continents:** the HUD names the one you're over, with a banner as you cross into it: Africa, Antarctica, Asia, Europe, North America, Oceania, South America, and **Zealandia**, the drowned eighth continent (New Zealand and New Caledonia are its peaks).
- **The cities:** each has hover traffic and sights you can walk up to and read about.
  - **New Paris:**
    - The Seine runs through it, with the Île de la Cité and Notre-Dame.
    - The Eiffel Spire is re-forged in lattice with light down its edges.
    - The Champ de Mars is the landing ground. The Trocadéro faces the Spire across the river.
    - From the Arc de Triomphe at the Étoile, the tree-lined Champs-Élysées runs to the Concorde's obelisk, then the Tuileries and the Louvre with its glass pyramid.
    - Sacré-Cœur stands on Montmartre and the Grande Arche at La Défense.
    - Haussmann blocks have zinc mansards, there are bridges with gilded statues, and a maglev ring circles the city.
  - **New York:**
    - Manhattan sits between the Hudson and the East River.
    - Lady Liberty stands on her star fort in the harbour, with a fusion torch.
    - Towers include One World Trade Center (a square that turns as it rises) and the memorial pools, the Flatiron, the Empire State with its mast, and the Chrysler's steel sunbursts.
    - The Brooklyn and Manhattan bridges cross the East River. Times Square is a canyon of light.
    - Central Park, with the Reservoir, is the landing ground.
  - **New Beijing:**
    - Tiananmen Square holds the Monument, the Mausoleum, the Great Hall and the Museum.
    - Tiananmen Gate leads into the Forbidden City: red walls and moat, corner towers, and the great halls on their marble terraces.
    - Also: Jingshan's pavilion, the Temple of Heaven, the Bird's Nest, the CCTV loop, a vase-shaped supertall and hutong courtyards.
  - **New Tokyo:**
    - The Skytree stands by the Sumida, and Tokyo Tower in orange and white.
    - Sensō-ji has the Thunder Gate and its lantern, Nakamise and the pagoda.
    - Also: the Imperial Palace and its moat, the Shibuya scramble with its screens and Hachikō, and the Shinjuku towers with the twin-spired Government Building.
    - The Rainbow Bridge crosses to Odaiba, the city is full of neon, and Fuji is on the horizon.
  - **New Cairo:**
    - The Nile runs past Gezira Island and the lotus-lattice Cairo Tower.
    - Also: Tahrir and the Egyptian Museum, and the Citadel with the domes and pencil minarets of the Mosque of Muhammad Ali.
    - New glass pyramids rise in the east.
    - On the Giza plateau stand **the Great Pyramid** (the last ancient wonder still standing), Khafre with its casing cap, Menkaure, the queens' pyramids and the Sphinx.
- **The town of New Kingston** (Jamaica), on the north shore of Kingston Harbour:
  - Pastel houses with water tanks on their roofs, palms along the waterfront, and New Kingston's glass towers round Emancipation Park, where Redemption Song rises from its pool.
  - Downtown: the Parade with its fountain, the sky-blue Ward Theatre and the Parish Church. National Heroes Park, with its seven heroes and the white arch over the flame, is the landing ground.
  - Also: Devon House on its lawn, the Bob Marley Museum at 56 Hope Road with its red, gold and green gate, the National Stadium with Usain Bolt in bronze, and Hope Gardens.
  - Gantry cranes and a container ship at the port. Across the water, the Palisadoes carry the airport's runway and the Plumb Point lighthouse out to Port Royal, Fort Charles and the leaning Giddy House.
  - The green foothills of the Blue Mountains rise behind the town.
- **The New Seven Wonders:**
  - **The Great Wall:** about 3 km of wall and watchtowers over the Yanshan mountains, from the desert's edge to the sea at Shanhaiguan. You can walk along its top.
  - **Petra:** rose-red cliffs and the narrow Siq lit with candles. Al-Khazneh (the Treasury) is carved into the rock, with the Royal Tombs, the colonnaded street and the Monastery high above.
  - **Christ the Redeemer:** on Corcovado above Rio, with Sugarloaf and its cable car in Guanabara Bay. There are favelas on the slopes, and Copacabana's beach and its wave-mosaic promenade.
  - **Machu Picchu:** on its saddle between Huayna Picchu and Machu Picchu mountain, with terraces, the stone houses, the Temple of the Sun and Intihuatana.
  - **Chichén Itzá:** El Castillo with its serpent stairs, the Great Ball Court, the Temple of the Warriors and the Thousand Columns, El Caracol and the Sacred Cenote, in the Yucatán jungle.
  - **The Colosseum:** half-ruined, with the arena and its hypogeum, the Arch of Constantine, the Forum and the pines of the Palatine.
  - **The Taj Mahal:** on the Yamuna, with its minarets, the mosque and its twin, the long pool and cypresses of the garden, and the Great Gate.
- **Ad-Nostra** is marked at Cape Town, South Africa. Land there and you set down outside the town, as before.
- **New London** is Federation airspace: you can fly past its skyline, but you're still wanted there, so you can't land.
- **Continent enemies:** away from the cities, every continent has its own wildlife, hunting in packs, alone or from the air, with neutral herds that charge if you attack them and prey that bolts.
  - **Europe:** wolf packs, brown bears, wild boar and red deer.
  - **Asia:** Bengal tigers, dhole packs, wild yaks, deer and black kites.
  - **Africa:** lions, hyena packs, buffalo, gazelles and kites.
  - **North America:** grizzlies, coyote packs, bison stampedes, deer and bald eagles.
  - **South America:** jaguars, peccary herds, tapirs, capybaras and Andean condors.
  - **Oceania:** saltwater crocodiles, dingo packs, feral camels and brumbies.
  - **Zealandia:** boar and Haast's eagles, brought back from extinction.
  - **Antarctica:** leopard seals, elephant seal bulls, skuas and penguins.
- **Trees on Earth** grow where the climate does: thick in the rainforests, sparse on the steppe, none in the Sahara or on the ice. The land beyond the ground near you is drawn out to the horizon, so you can see the city skylines and the mountains from the street.
- **Saves:** a save on Earth from before this update sets you down near where you were.

### Planet types and weather (No Man's Sky style)
Every world now has a scanner description: its **type** and its **weather**. You see it on the galaxy map, in the space HUD as you approach, on the card when you land, on the big map, and under the minimap.
- **Types** include Paradise, Faux Paradise, Lush, Verdant, Temperate, Ocean, Desert, Arid, Dusty, Scorched, Volcanic, Magma, Toxic, Caustic, Noxious, Frozen, Glacial, Arctic, Barren, Dead, Desolate, Gas Giant and Ice Giant, with "Moon", "Moonlet" or "Dwarf Planet" swapped in where it fits. Sol's worlds are written by hand (Venus: Toxic Planet · caustic acid storms; Mars: Dusty Planet · planet-wide dust storms; Titan: Hazy Moon · methane rainstorms; Io: Volcanic Moon · sulphur ash storms). The 490 generated systems get theirs from their world type and seed, the same every time.
- **True paradise** worlds have **no storms at all**: Verdance and the new **Arcadia** (golden skies) in Halcyon, plus about 30 out in the generated galaxy.
- **Faux paradise** worlds look exactly like paradise until the weather turns: the new **Siren** (Halcyon, flash superstorms with lightning), **Lorelei** (Thalassa Reach, hurricane-force storms over white beaches and lagoons) and **Mirage** (Ossian Drift, scorching firestorms), plus about 30 generated ones. Their first storm comes soon after you land.
- **Storms** come and go: calm for a minute and a half to three minutes, a **weather warning** ten seconds before, then 45 to 75 seconds of storm. Each kind looks different: rain, superstorm (with lightning and thunder), dust, blizzard, ash, firestorm, toxic rain and methane rain. The sky darkens, the haze closes in and the wind picks up.
- **Shelter:** a dangerous storm wears down your suit (the heat bar). Shelter under the Nostra (within about 10 m of it), in a shelter you built, by a heater, in a vehicle, or under water. If your suit runs out, the exosuit's emergency recovery puts you back at your ship. Gentle rain on lush worlds like Earth and Malana does no harm.
- The minimap shows the weather: the type and "calm for now", then "⚠ Flash superstorm incoming", then the storm and how long it has left.

### Fixes and phone polish (after the cantina and city update)
- **Cantinas left behind:** taking off now clears the last world's cantina, with its regulars, bartender, fighter and blood. Before, the regulars stayed standing in the world, and flying from Earth to Ad-Nostra brought Earth's cantina along next to Orion's farm.
- **Ad-Nostra state:** the Nostra parked outside Ad-Nostra now belongs to that visit only. Before, loading another save afterwards could leave the ship parked in Chapter II's Africa, with the ferry closed.
- **Storms:**
  - A cantina is now shelter from a storm, and rain no longer falls inside it.
  - A lightning flash can't follow you off a planet any more.
- **Brawls:**
  - A **FORFEIT** button sits on the fight screen (or press **Esc**), so you can walk out of a fight on a phone, where there's no pause during a brawl.
  - Whatever you were holding is put away for the fight.
  - Afterwards you're set down clear of the furniture.
- **At Ad-Nostra** the nav line points to the Nostra instead of the old station.
- **Lighter on phones:**
  - Each cantina is merged into a handful of draw calls and no longer adds a real light (which recompiled every material and cost every frame).
  - Each capital's landmarks are merged too.
  - New London's new districts share materials, so the city merges into fewer draw calls.
- **Phone layout:**
  - The galaxy map panel fits on short landscape screens instead of running off the bottom.
  - Space markers near the edge of the screen keep their names on screen.
  - Checked on a phone-sized touch screen: the weather line, MC prompt, fight choice, fight pad, stick and forfeit button, the storm HUD, New London's sights, and the Salt Lantern.

### Cantina brawls (Chapter III on)
You can now step into the ring yourself, the way Orion did in The Salt Lantern. The fight is Chapter II's: **J / click** punch (jab, cross, hook), **K / right-click** uppercut, **L** grab and slam, hold **Shift** to block, and **F** for RAGE once the meter's full. On a touch screen you get the same pad and stick.
- **Every cantina has a ladder of three fighters:** a contender, a bruiser and the house champion. Beat one to unlock the next. Each win pays a purse and XP (more in the tougher houses), and rematches pay a third. Lose and you can always run it back. Brawl health is separate from your real health.
- **The MC** stands on the bar (talk to them to fight) and shouts their own lines through the fight. **The bartender** sells a drink: 15 units for +30 health.
- **The Salt Lantern:** after Chapter II the regulars are back, and **MC Irie** runs fights from the bar. His recorded lines play wherever they fit, and the cantina owner points you at him. The fighters are Kofi ‘Big K’ Mensah, Zawadi Okafor and the Harbour Bull. Daniel's no longer on the floor.
- **On inhabited worlds:** a cantina stands a short walk from where you land, with its door facing your ship. Each species builds its own:
  - **Chompy:** violet walls, gold spikes and a dome.
  - **Erisian:** crystal spires.
  - **Grek:** timber beams and a mossy roof.
  - **Human:** steel, pipes and orange neon.

  Inside there's a ring with ropes, a bar and shelves of glowing bottles, tables, the regulars and the MC.
  - **Named houses:** The Gilded Fang (Alphinos, MC Gravvik the Loud), The Violet Tide (Karribassa, Mistress Ollara), The Billionth Year (Eris, Serelith of the Long Bar) and The Quiet Root (Malana, Old Maag).
  - **Everywhere else**, every other world with traders gets a house of its own, named from its seed (The Iron Drift, The Rusty Comet and so on), with its own fighters and MC.
- Indoors, the roof lifts away and the camera stays inside the room.

### Ad-Nostra from the Nostra
Land on Earth, board the Nostra and sit at the helm: **Fly to Ad-Nostra, Cape Town** sets you down in the open ground north of Orion's farm. The town, the harbour and The Salt Lantern are a short walk west. Board the Nostra there and take off to return to orbit over Earth. Saves made at Ad-Nostra, or aboard there, come back to Ad-Nostra. The ferry south is closed while the Nostra waits outside town.

### The capitals, rebuilt
Every tower's windows are now mapped by world position, so every tower has properly sized floors of lit rooms instead of stretched noise. Windows and street lines brighten as the sun goes down. Each city has a style of its own:
- **Alphinos (imperial):** amethyst towers in gold-edged setbacks with gold crowns. At its heart is a stepped ziggurat palace with four minarets, the great spire, a beam of light into the sky, the Imperial crest turning overhead and searchlights sweeping the clouds. The **Boulevard of Emperors** runs from the palace to the **Grand Gate** facing the spaceport, with a canal down the middle, statues, braziers and crest banners. A ring road circles the city.
- **Karribassa (garden):** rounded teal towers with glass domes and terraces of gardens, glowing violet trees along the streets, and floating lanterns. At its heart is the **Hall of Oaths**, a great ribbed dome on a ring of columns with a lantern spire and an oath-flame, inside a circular canal with four bridges. Twin arches form its gate.
- **Citadel el Erisconos (crystal, new, on Eris):** a walkable city of pale lilac crystal spires. At its heart is a great crystal spire crowned by six more, with the Matriarch's faceted hall at their feet. A ring of crystal blades with four gates surrounds the plaza, shards drift overhead and **an aurora** ripples high over it all.
- **The vision's Citadel** (the Erisian nightmare) is richer too, with a polished processional floor, crystal columns, pointed windows full of aurora, the throne on three steps with a crown of crystal, and banners of the house.

### New London, expanded
Westminster now runs all the way to the Palace, rebuilt in Federation stone with light in its seams:
- **Downing Street:** a gated street west off Whitehall, with security pylons and a shimmer of a barrier. **Number 10** has its black door, white numerals, fanlight, lamp and a faint shield across the door. **Number 11** stands next door. The Georgian terrace has white-framed windows, railings, chimney stacks and aerials. The **Foreign Office** stands across the street.
- **Horse Guards Parade:** gravel, with Federation flags round it.
- **Trafalgar Square:** **Nelson's Column** with its four bronze lions and rings of light climbing the column, and two fountains with rising and falling jets lit from beneath. **The National Gallery** has a portico, dome and glowing name, **St Martin-in-the-Fields** has its spire and clock, and a Federation screen hangs on the buildings round the square.
- **Admiralty Arch and The Mall:** a red avenue lined with plane trees, lamps and Federation flags, with hover traffic overhead.
- **St James's Park:** lawns, trees, the lake with its lit bridge, and lights drifting over the water.
- **The Victoria Memorial:** white marble tiers and fountains, with a gilded figure under a turning halo.
- **Buckingham Palace:** the east front with its balustrade, centre portico and balcony with a crimson drape, a holographic crest and the Federation flag. The forecourt has black and gold railings, open gates and a shimmer of a field, and **sentries** in crimson and bearskins with a line of light across the visor.
- You can **look** at Number 10, Number 11, Nelson's Column, the National Gallery, the Palace and the Memorial. The big map names them all, and the city's bounds are bigger to fit them.

### Carax: singularity storms
Carax circles Sagittarius A*, and when the accretion disc flares the fortress world gets the deadliest weather in the galaxy (Fortress World · Singularity storms · catastrophic).
- **Warning:** 18 seconds ahead, triple alarm, "CATASTROPHIC WEATHER WARNING · GET UNDER YOUR SHIP". Storms last 70 to 100 seconds, with only one to two minutes of calm between them (the first comes 40 to 70 seconds after you land).
- **The sky:** blood-red haze two and a half times as thick as a normal storm, burning embers streaming sideways, orange flashes, and a constant rumble and camera shake.
- **Falling debris:** burning rocks come down out of the sky every second or two, sometimes three at once, often right on top of you. A pulsing red ring marks each impact a second before it lands, so you can dodge. A direct hit does up to 44 damage and knocks you flying.
- **Gravity surges:** every 6 to 13 seconds the black hole's tide lifts you off your feet and throws you sideways.
- **Radiation:** your suit lasts about 30 seconds in the open. Then there's no emergency recovery: the radiation burns straight through at 9 HP a second until you black out (you come to by the Nostra).
- **The only safe place** is under the Nostra (within about 10 m of the hull). The hull takes the debris, the surges can't reach you, and your suit recharges.

### The giants' smaller moons
Forty-nine more moons, also all landable: little grey, red, dark or icy rocks, most of them lumpy rather than round.
- **Jupiter:** Metis, Adrastea, Amalthea and Thebe close in; Leda, Himalia, Lysithea, Elara, Ananke, Carme, Pasiphae and Sinope far out.
- **Saturn:** the shepherds Pan, Daphnis, Atlas, Prometheus, Pandora, Epimetheus and Janus in and around the rings; **Tethys** with Telesto and Calypso sharing its orbit; **Dione** with Helene and Polydeuces; Hyperion, Phoebe and Ymir.
- **Uranus:** **Ariel** and **Umbriel**; Cordelia, Ophelia, Bianca, Cressida, Desdemona, Juliet, Portia, Rosalind, Belinda and Puck close in; Caliban and Sycorax far out.
- **Neptune:** Naiad, Thalassa, Despina, Galatea, Larissa, Hippocamp and Proteus; Nereid, Halimede, Sao and Neso far out.

So space doesn't fill with labels, a small moon is only marked once you're within about 15 km. The galaxy map lists the main worlds and counts the small ones under their planet (Saturn · +14 smaller moons, and so on). Every inner moon sits well clear of its planet's push-back zone, so you can always reach it and land.

### Swimming
- Walk (or fall) into deep water and you **swim**: head out, a front crawl when you move, treading water when you don't. Slower than on land; Shift / SPRINT for a hard crawl.
- **Space / UP** swims up, **C / Ctrl / DIVE** dives (on a touch screen, JUMP and DODGE become UP and DIVE). Let go and you drift back to the surface.
- **Air:** under the surface your suit's air runs down (the blue **AIR** bar); at the surface it fills again. Run out and you start to drown.
- Underwater the world closes in, tinted the colour of that sea. You can swim in Earth's seas, Europa's and Enceladus's cracks, Titan's methane lakes and any ocean world's seas. Lava is never water, and companions wait for you on the shore.

### Fix: getting stuck on the Nostra
- **The lift to the bridge** let you off inside the holo-table's footprint, so every step was refused and you were stuck for good. It now lets you off in open floor beside the table.
- **Never stuck aboard:** if you're ever standing inside something (a table, a bunk, a crate), you step straight out to the nearest open floor.
- **Never stuck outside:** on the ground, if you end up inside something you can't walk out of (the ship, deep water, a capital's tower), you're set down on the nearest open ground. Before, only things like rocks and buildings let you walk out.
- **The landed ship's footprint** matches the Nostra (her long hull, her wings and engine pods), not the old dropship's box, so you no longer walk through her wings or get caught on invisible corners. The ramp end stays open to board. Landing, blacking out and coming down the ramp all set you down by the ramp, clear of her.

### Dismissing companions
- Once you have the Nostra (Chapter III on), the companion panel has **Dismiss · wait aboard the Nostra** (or key **8**). Each companion says their own goodbye (Orion: *"I'll wait aboard the Nostra. Put the kettle on when you get back…"*; Nico: *"I'll keep the Nostra warm. Try not to get yourself shot without me."*; anyone else has a line of their own), and goes to wait on the crew deck. Future companions just add their lines to `DISMISS_LINES`.
- Walk up to them aboard and **talk** to bring them back (*"Come with me."*), or leave them be.

### Rifles and armour (craftable from Chapter I)
- **Rifles**, each upgrading the last: **Scrap rifle** (scrap, stone, cloth · 14 damage, 28 m), **Plasma rifle** (needs a crafting table · 26 damage, 38 m), **Rail rifle** (needs a crafting table · 46 damage, 55 m). Select one in the hotbar and click / tap to fire: it aims a little for you at the nearest hostile ahead, with a muzzle flash and a tracer. You carry it at a low ready and shoulder it to fire. It works on the escape's generals too.
- **Armour sets**, each upgrading the last, worn as soon as you craft them: **Scrap plate** (15% off every hit, +10 max health), **Frostguard** (25%, +20), **Obsidian plate** (needs a crafting table · 35%, +35) and **Nostra exo-armour** (needs a crafting table · 50%, +50, black and gold with a glowing core). Each set shows on you as shoulder plates, a chest plate and shin guards in its colours.

### Editing a resident
- Tap a resident on the Wanderers screen: edit their **personality**, or **Name, looks & species…** opens the full character creator for them, species included. Their level, personality, bases and empire stay theirs, and they turn up in their new look.

### Fix: the camera keeps up with the ship
- The chase camera used to ease towards its spot behind the ship at a fixed rate, so the faster you flew, the further it fell behind: at full pulse drive it trailed **over a kilometre** back and the ship shrank to a dot. It now moves with the ship every frame and only eases the turns, so it sits about 40–50 m behind at any speed, on the pulse drive and through the warp's spool-up alike.

### Fix: the helm and the holo-table aboard the Nostra
- In flight, pressing **E** (or Enter / Space) at the **pilot's seat** or the **holo-table** seemed to do nothing. The seat did hand you back to the helm, but the space controls then read that same key press as "walk the ship" and put you straight back on the bridge, so you could never fly off, and the galaxy map never got the chance to open. That key press now stops at the ship: the pilot's seat puts you back in control, and the holo-table opens the galaxy map. (Tapping or clicking them was never affected.)
- **Phones: tapping the pilot's seat from across the bridge.** Tap something aboard that's out of reach and you walk over to it, giving up with *"Can't get there from here"* if you stop getting closer. That limit counted real seconds, but on a slow phone the walk itself runs slower, so a tap on the pilot's seat from where you arrive on the bridge (behind the holo-table) often gave up halfway round the table. It now counts game time, so a slow phone walks you all the way, as a fast one does.

### Fix: saves carry on from wherever you saved (every chapter)
- **Aboard the Nostra, then the main menu:** quitting to the main menu while aboard used to forget you were aboard, so Continue put you at the helm (or at the foot of the ramp). Where you stood is now remembered before you step off.
- **The escape from New London:** a save made during the chase, loaded after reopening the game, started the escape again from the Commons doors. It now carries on from where you saved.
- **The rover:** a save made while driving came back with you on foot, standing where the rover was, and the rover as much as a second's drive behind. You're now back behind the wheel, and the rover is exactly where you saved.
- Tested by saving and loading (from the pause menu, Continue, and after reopening the game) in the station, on the ice, in the rover, in Africa, Ad-Nostra, Antarctica in Chapter II, New London, mid-escape, in space, in a world's sky, on Mars and on Earth, and aboard the Nostra in flight and landed.

### The wind, turned down
- The ambient wind (on the ice, on the savanna, on every planet, and in the blizzard) plays at about a third of its old volume, with less hiss. Calm and stormy weather keep the same difference between them; it's all just quieter.

### Fix: loading a save made in space
- Loading a save from inside the game used to show the white Antarctic landscape for a moment before space appeared: in the second between leaving where you were and the save starting, the game treated you as standing in the Antarctic station. Now it's loading from that moment. A Chapter III save shows black, then goes straight to space (or the planet you saved on), and Continue from the main menu does the same.
- In a session that had never visited Antarctica, that same moment could freeze the game. That's fixed too.

### Fix: companions on the main menu
- Orion (and James, and any companion standing with you on the main menu) no longer flickers between walking and standing. He starts walking only once you're properly ahead, keeps a steady pace, and stops once he's caught up.

### Naming: Tyromairon
- The Vector of Darkness is now called **Tyromairon** everywhere: his Nostrapedia name, his file, and Tyronihlus's "Serves" line. *Tyromairon’as* is no longer used.

### Chapter II: the call
- **Orion's phone:** about ten seconds after Orion joins you (or after you load a save from that point), his phone rings. A woman in distress tells him that lions came over her fence and broke her door in. She has locked herself in the back room, and she's expecting: the baby is coming now. Orion tells her to stay put and keep breathing, then tells you to follow him. He switches to **Follow** automatically.
- **On the phone:** when it rings, Orion stops where he is and lifts the phone to his ear like a real one. His left arm bends at a new elbow joint and reaches up to the side of his head, elbow dropping down and out. The handset sits flat against his cheek, top at his ear and bottom angled toward his mouth. He holds it there through the whole call, then lowers it before turning to you with his last line.
- **Objectives:**
  1. **Reach the farmhouse east of town**, about 220 m east of Orion's home. A gold marker shows the way on the map.
  2. **Drive off the lions**, with a counter of how many are left. Three lions prowl a broken-fenced yard around the smashed front door. Orion's kills count too. If you leave and come back, any lions still alive return.
  3. **Check on the woman.** Call through the farmhouse door. Clearing the lions is a heroic deed (+3).
- **The farmhouse:** a mud-walled farmhouse on a levelled yard, with its front door hanging off one hinge, claw marks beside it and gaps in the fence where the lions came through.
- The call (CH2ORIONCALL1–7) and the door scene (CH2DOOR1–2) are fully voiced, and Orion lip-syncs his lines.
- **Inside the farmhouse:** after the door, the screen fades to a small lamp-lit room.
  - **Nico** (her own model, `assets/models/companions/nico_lady_luck.glb`) stands by the bed. She still looks heavily pregnant, as a new mother does; that's built from her model at runtime. Beside her, her newborn son sleeps in a gently rocking cradle.
  - The baby was born just after she called, and he hasn't made a sound. She has already named him **Orion**, after the stars of Orion's Belt her grandmother showed her, which is a coincidence that catches Orion off guard.
  - The scene is ten fully voiced lines (CH2FARM1–10). Camera shots switch between over Orion's shoulder, over Nico's and a close-up of the cradle. Orion and Nico both lip-sync.
- **Next objective:** Nico's husband, Daniel Brown, went into town for supplies yesterday and hasn't come back. The objectives are **Reach Ad-Nostra, the harbour town** (gold marker at the east gate), then the hunt for Daniel (see *Daniel Brown and The Salt Lantern* below).
- **Nico joins as a companion from Chapter III**, in her normal (not pregnant) model, with her two pistols. See *Nico, companion (Chapter III on)*.
- **Nico's Nostrapedia file** (Companions) opens the moment you meet her inside the farmhouse; until then it's redacted ("Unlocks in Chapter II"). It shows her in her normal model.
  - **Facts:** born 2000 AD, cryogenically frozen in 2030 AD and woken in 2123 AD, home is a farmhouse east of town in Africa, her son Orion was born in 2125 AD, and her alignment is Neutral Good (a placeholder until her alignment is decided).
  - **Text:** a short biography of the century she lost and the new life she built.
  - **Map marker:** pink, reserved for when she joins the party.

### Cinematic conversations (Chapters I and II) and the pause fix
- **Cinematic conversations:** whenever a character speaks to you up close (James, Orion, the woman behind the farmhouse door, Croxian Mascar), the game switches to a cinematic camera.
  - Letterbox bars slide in, and the HUD steps aside: objectives, minimap, hotbar, loot messages, companion panel, navigation and the pause button.
  - You turn to face the speaker.
  - Each new line changes the shot. The camera cycles through over the right shoulder, over the left shoulder and a close-up on the speaker, with a slow push-in during every line.
  - In the station the camera stays inside the walls, and outside it never dips below the ground.
  - Radio-style lines from someone more than 14 m away, inspections and narration keep the normal view.
- **No pausing during scenes:** pausing in the middle of a conversation used to close it without running its ending, which soft-locked the story. While anyone is talking, during Orion's phone call, during the meeting cutscene and through the betrayal on the pier, the pause button is hidden and Esc/P shows *You can’t pause during a scene*. Switching tabs mid-scene no longer pauses and breaks it either.

### Fix: companions on the minimap
- Every companion with you now has a live marker on the minimap and the big map (M). James is green with a "J" and Orion is orange with an "O".
- The marker moves with them and has a pointer showing which way they're facing. It turns with the map just like your own arrow, and sits on the rim when they're out of view.
- On the big map their name is written under the marker.
- Before, Orion had no marker of his own at all.
- **Ready for future companions:** markers come from your party, not a hard-coded list.
  - Every story companion still to join has its own colour reserved: Khazglar, Charon, Kizna, Nyrexia, Croxian, Malia, James (Terra Imperia), Josiah II and Tyrotaronus.
  - **Custom companions** (your own uploaded characters, or the Project BC and Sevirrus cast) get a steady colour of their own and their first name, as soon as they're in your party.
  - A new companion's marker appears once its model is registered with `registerCompanionRig(id, () => root)` (also `window.nvRegisterCompanion`).

### Built-in worlds for your own adventures
**Custom creations → Planets** now lists 40 built-in worlds under your own, in four groups. Open any of them to see its type, gravity, climate, life, whether you can land, a short description and a spinning 3D preview. They are read-only. All of them can be picked as an **adventure's planet** or a **species' homeworld**. The main story doesn't use them; Chapter III comes separately.
- **Sol · planets:** Earth, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune. The four giants have rings, and they're described as having no surface, so in an adventure you explore their **cloud cities**.
- **Sol · dwarf planets:** Ceres, Pluto, Haumea, Makemake, and Eris (the Erisian homeworld).
- **Sol · moons:**
  - Earth: the Moon
  - Mars: Phobos, Deimos
  - Jupiter: Io, Europa, Ganymede, Callisto
  - Saturn: Mimas, Enceladus, Tethys, Dione, Rhea, Titan, Iapetus
  - Uranus: Miranda, Ariel, Umbriel, Titania, Oberon
  - Neptune: Triton
  - Pluto: Charon (home of the robot Charon)
  - Eris: Dysnomia
- **Beyond Sol · worlds of the lore:**
  - Janira Prime (Chompy homeworld)
  - Aridaxx (Chompy capital, city of Alphinos)
  - Carax (the airless fortress world in the galactic core, with its full history)
  - Malana (Am-Grek's birthplace, Malana Prime system)
  - Steca (where Shakhak beat Javek)
- Gravity values for the Sol worlds are the real ones. The look of the lore worlds (jungle, desert, airless rock, volcanic) is a placeholder until their appearance is decided.

### Adventures: build a world, then play it as anyone
Open an adventure in **Custom creations → Adventures**. The editor has a new **World** section with **Build world** and **Play**. Adventures are separate from the story. They never give XP, never touch your wanderer's save, and never change a planet anywhere else: sculpting and placing belong to that adventure alone, and every playthrough starts fresh. (The old "XP reward" slider is gone.)

**World studio (Build world).** You build on a 200 × 200 m patch of the adventure's planet. The ground uses the planet's own colours, sky, water level and roughness, airless worlds get a black starry sky, and gas and ice giants give you a **cloud city** deck ringed with towers above a sea of cloud.
- **Landscape:** Raise, Lower, Smooth and Flatten brushes, with adjustable size (2–24 m) and strength. Reset landscape (tap twice) undoes all sculpting.
- **Place:**
  - Start point
  - Cast member: pick one from the adventure's cast; placing them again moves them.
  - Creature: any species you made, or a plain critter, hostile or peaceful.
  - Props: rock, tree, crate, crystal, ruined pillar, beacon, tower.
  - Collectibles
  - Act markers: one per act; reach and explore acts head for them.
- **Erase** removes the nearest object.
- **Controls:** left click/drag uses the tool, right drag turns the camera, the wheel zooms, WASD moves the camera.
- **Test play** plays your unsaved world and drops you back in the studio. **Save** stores the world inside the adventure.

**Play.** Choose who to play as:
- your current wanderer
- the Project BC and Sevirrus cast
- your uploaded characters
- any story companion whose Nostrapedia file you've opened

Controls: WASD to move, Shift to sprint, Space to jump (higher in low gravity), F or a click to attack, E to talk, drag to turn the camera, Esc to leave. The camera follows you third-person.
- **Talking:** cast members say their line when you press E near them. Enemy cast and hostile creatures chase and attack you, with damage set by the adventure's difficulty. You regenerate health out of combat. Fall off a cloud city and you're back at the start.
- **Objectives** come from your acts, in order. Each act opens with its title and story text.
  - **Reach:** step onto its marker.
  - **Explore:** spend a few seconds near its marker.
  - **Talk:** talk to the named cast member, or to anyone if no target is set.
  - **Collect:** pick up N collectibles.
  - **Defeat:** the named cast member, or N creatures.
  - **Survive:** 10 seconds × the amount.
- Finishing every act shows **Adventure complete**. Losing all your health shows **You were defeated**. Either way you can play again from scratch.
- **On phones and tablets:**
  - **Play:** a left stick moves you, with TALK, JUMP, SPRINT (toggle) and ATTACK buttons on the right. Drag the screen to turn the camera, pinch to zoom, and use ✕ to leave.
  - **Studio:** the tools become a bottom sheet you can hide (Hide ▾ / Tools ▴). One finger uses the tool, a second finger turns the camera and pinches to zoom, and **Move camera** lets one finger turn the view.

### Mobile pass
- Adventures now have full touch controls, in both play and the world studio (see above), with layouts sized for phones.
- The Alignment screen fits phones better: a smaller chart and model, the companion list scrolls, and the "press L" hint is hidden on touch screens. Open it from the pause menu.
- Everything else added recently already works by touch: companion orders, Share food and Intimidate (companion panel), the farmhouse door (TALK button), conversations (tap to continue), the map (tap the minimap), the Nostrapedia, Custom creations and the built-in worlds.

### Adventures now look like the main game
- **Playing an adventure** uses the same HUD as the main game, built from the same markup and styles:
  - **Top left:** the objective list (with ticks) and the red health bar.
  - **Top right:** the slanted pause button, which opens a pause panel with Resume, Restart and Leave adventure. Esc or P works too.
  - **Each new act:** opens with the big centred chapter-style title card, with the act's story text in the narration box.
  - **Talking:** uses the main dialogue box (name, line, *Tap to continue*) and the slanted **E** prompt.
  - **Feedback:** pickups and tips appear in the loot feed, and damage flashes red around the edges.
  - **On phones:** the stick appears under your thumb, with the same TALK / ATTACK / JUMP / SPRINT buttons as the story.
- **The world studio** uses the game's panel style, slanted chips for tools and the game's buttons.
- **Play as** lists characters with the main menu's numbered rows, and **Adventure complete** / **You were defeated** use the game's panels and buttons.

### Chapter II: Ad-Nostra, the harbour town
- **Where:** Ad-Nostra is the harbour town on the coast west of Orion's home. Its east gate is about 30 m from his porch, straight down the dirt road, and the town runs about 170 m west to the quay. The land is levelled across the town, and west of it the savanna runs down to the sea. Inside town there's a stone quay with deep water; outside town it's a sandy beach. You can't walk into the sea, but you can walk out along both piers.
- **The town** is fixed, so every wanderer gets the same streets. The wildlife and savanna around it are still each wanderer's own.
  - **East gate:** two pillars and a lintel with the town's name (AD-NOSTRA) on both sides, and a low wall either side.
  - **Main street:** flat-roofed, whitewashed and ochre houses of one to three storeys, with parapets, shuttered windows, doors onto the street, awnings, and rooftop water tanks, solar panels and dishes. There are back rows of houses behind the main street and a lane running north to south. Street lamps line the way.
  - **Named buildings, with signs:** the Harbour Office, The Salt Lantern (the cantina), the Clinic and General Supplies (crates stacked outside).
  - **The market square:** four cloth-covered stalls, an old stone signal tower with a red beacon, a baobab and palms. The **Erisian trader** has a stall here and buys and sells like the one in Antarctica, at Ad-Nostra's prices.
  - **The harbour:** a stone quay with bollards, two big corrugated warehouses, stacks of shipping containers, two quay cranes with their jibs over the water, and two wooden piers. Fishing dhows bob at the piers, and a container freighter rides at anchor offshore.
- **Day and night:** at night the street lamps, the square's lamps and about a third of the windows light up, and the tower's beacon blinks.
- **Townsfolk:** 15 people live their lives in town. Most are human, in work clothes. There's also an Erisian bodyguard, a Grek pilgrim from Archiostal and a Chompy spice seller who remembers the Empire whole. They stop and turn to you as you pass. Press **E** to talk (the prompt reads **Talk · name**, and TALK on phones); conversations use the cinematic camera.
  - **HFOS guards:** the town's guards are Human Federation of Sol infantry, in the HFOS model with the Federation's own blue armour and gold trim (not the black and cyan of the soldier on the ice). The gate warden and a sentry stand either side of the east gate, and a patrol walks the main street.
  - Some townsfolk walk the main street, the square, the quay or the pier. Others keep to their posts: the two gate guards, the shopkeeper, the cantina owner, the harbour clerk and a stall keeper.
  - Human townsfolk get proper shoulder and hip joints, so their arms swing from the shoulder and hang at their sides.
  - Some lines change with your species. A human wanderer hears the Grek pilgrim say all humans look in a hurry; other species hear "everyone in this town", and a Grek wanderer is greeted as kin of Archiostal. The sentry speaks differently to humans and to off-worlders.
- **Asking about Nico's husband:** walking through the gate shows **AD-NOSTRA** the first time. Once you've met Nico, it ticks off *Reach Ad-Nostra* and says **FIND NICO’S HUSBAND · Ask the townsfolk**. Each townsperson then adds a line about him, and the objective counts how many you've asked. Together, their answers make a trail: he came in through the gate yesterday morning with his cart, bought seed, lamp oil and a tin of formula at General Supplies, and was seen pushing the cart down the main street toward the harbour. The harbour clerk will have to check the boat log. Where he went from there hasn't been written yet. The objective stays open, and the save flag `ch2.husbandFound` is ready for that scene.
- **Map:** buildings show as pale blocks on the map and minimap, and the sea shows dark blue.
- The townsfolk's lines are text only for now (no voice files).
- **Phones:** each townsperson's parts are combined into one mesh per limb, and only people within 75 m are drawn (with shadows within 28 m). This cuts the town's draw calls by about 60%, so it runs about as smoothly as the open savanna. Talking uses the TALK button like everywhere else.

### Fix: human wanderers no longer stand in an A-pose
The human suit is modelled with its arms held about 34° out from the body, and the idle and walk animations left them there, so human wanderers stood and walked with their arms out. The arms now hang at the sides when standing and swing from there when walking, on the main menu and in every chapter. Other species were already fine. Poses that set the arms themselves (combat, collapsing, sleeping) are unchanged.

### Chapter II: the ferry and the Ad-Nostra teleporter
- **Discovering Ad-Nostra** (walking in through the gate the first time) unlocks two things, both announced in the loot feed:
  - **The Ad-Nostra teleporter:** a pad in the market square, just south of the signal tower. It appears and joins your teleporter network, alongside Orion's teleporter, any pads you've built in Africa, and the Antarctic ones (listed under *take the ferry to get here*).
  - **The ferry to Antarctica:** the Nostra Line ferry, white with a red waterline and funnel, moored on the north side of the main pier with its gangway down. A red FERRY · ANTARCTICA sign stands at the pier head.
- **Taking the ferry:** walk out along the main pier to the gangway and press **E** (*Board the ferry · Antarctica*, BOARD on phones).
  - The ship pulls away from the pier in a letterboxed shot, the screen fades to black, and a title card reads *Across the Southern Ocean · ANTARCTICA*.
  - You step off on the pier at the Antarctic ferry terminal, the one you escaped from. The ferry waits at the pier there, and boarding it at its gangway (*Board the ferry · Ad-Nostra*) brings you back to Ad-Nostra's main pier the same way.
- **In Antarctica in Chapter II:**
  - The ice, station, teleporters, your Antarctic builds and James's rover (if you drove it) are all there, and the station's teleporter takes you home to the station, where the lamps are on and the hatch is open.
  - James Brown is gone, and his trail and camp no longer appear.
  - Your Chapter II objectives stay on screen, and the chapter label reads *Chapter II · Antarctica*.
  - **Orion comes with you.** Once he's joined you, he boards with you and steps off beside you at either pier. In Antarctica he follows, mines, explores, wanders and shoots hostile animals just as he does in Africa, and you can walk up to him for orders (ORDER). On **Base** there, he waits by the station's door. He's also there if you load a save made in Antarctica.
- **Saving** in Antarctica (outside or inside the station) brings a Chapter II wanderer back there on Continue or Load.

### Chapter II: back on the pier (the flashback)
The first time you step off the ferry in Antarctica with Orion, it all comes back. It plays once per wanderer and is letterboxed. It runs about 46 seconds, because its timing is built from the voice recordings, so every line plays and is subtitled to its last word:
1. **Panic:** on the pier where James betrayed you, your wanderer grabs their helmet, shakes and drops to their knees. Their heart races, their breathing goes ragged, and the picture blurs and drains of colour while Orion stares.
2. **Flashes of Chapter I,** in near-black-and-white with white-flash cuts: James Brown at the gangway, his hand coming out of his coat, saying the whole of his last speech in his own voice ("This is where we part company… You should have learned to fear the man who kept telling you there was nothing to fear"). The shot changes angle every few seconds. As soon as he finishes, he goes over the side into the sea.
3. **Croxian Mascar, the heart of it:**
   - He steps off the ferry ("My name is Croxian Mascar…", his own voice).
   - He comes down the gangway at you far too fast, and his scythe swings again and again. Each hit lands with a red flash, a hard shake and a thud.
   - He leaps and slams down in front of you ("Run, wanderer…", "The ice keeps whatever I give it").
   - A slowed close-up of his mask as the scythe comes up ("Too close."), then one last swing straight at the camera and a red-and-black strobe.
4. **Black and ringing,** then Orion's voice from far away: "Hey. HEY!" (CH2ORIONANTARCTICA0, muffled and quieter, as if heard through the ringing).
5. **Orion,** angry, right in your face on the pier (six lines, with the cinematic camera). You were screaming and clawing at the boards, and there's nothing here. You screamed *that name* again, the one you whispered with the fever in his house. "Don't say it again. Not to me. Not anywhere I can hear it." Then: get up.

6. **Your reply,** chosen from two options in the dialogue box (click, tap, or press 1 / 2):
   - **"Got it."** gives **+10 influence with Orion.** He calms down: "Good." He apologises for shouting, says he's watched men come home from a war and lose themselves on a quiet street years later, and he won't let that happen to you. "Come on. Let's get off this pier."
   - **"I will find Croxian. And when I do…"** gives **−20 influence with Orion.** He's furious: "And when you do, what? You'll kill him?" You couldn't stand on this pier without falling apart, and he'd cut you down before you got close enough to say his name. "I told you not to say it. You heard me, and you said it anyway." He won't leave you on the ice, but you're done talking about him.
   - The choice is saved as `ch2.antChoice` (`calm` or `vengeance`) for later chapters. Influence shows in Orion's alignment panel and in the loot feed (*Orion · influence +10*).
   - Dialogue choices are new to the game. Any conversation can now offer them with `openChoice(speaker, options)`, and `influence(companion, amount)` changes one companion's influence directly.

**Flashback subtitles:** James's, Croxian's and Orion's words appear one at a time in time with their voices, in big uppercase text that shakes with the heartbeat and has a split-colour glow. Each line is shown in full: it's split into sentence pages (14 words at most), the words build up as they're spoken (timed by word length), and a page only turns once every word on it has been said. James's words are icy blue-white. Croxian's are blood red, shudder hardest, and now and then a word (sometimes his own name) glitches into symbols. Orion's are amber. They replace the normal subtitle bar for this scene only.

The flashback uses the voice lines James and Croxian already have. Orion's two replies are voiced and lip-synced: CH2ANTORIONGOOD1–3 for "Got it." and CH2ANTORIONBAD1–4 for the Croxian reply. They're packed as `data/antOrionVoices.js`, with the sources in `assets/audio/orion_ch2_antarctica/`. His six lines before the choice are voiced too: CH2ORIONANTARCTICA1–6 (and 0 for the far-off "Hey. HEY!"), packed as `data/antOrionFlashVoices.js`, with the sources in the same folder. The flag is `ch2.antFlashback`.
- **Fix:** the Chapter I super blizzard can never start again once you've escaped Antarctica.

### Fix: saves put you back exactly where you left off (both chapters)
- **Load** and **Continue** now always return you to the exact spot you saved or quit at, in Chapter I (in the station or out on the ice) and in Chapter II (in Africa or back in Antarctica).
- **What was wrong:**
  - Loading a Chapter II save, or pressing Continue, always restarted you at Orion's porch, because your saved position was never passed on.
  - The position from the last slot you loaded could also hang around and override where you'd actually got to since.
- Chapter II saves made before the ferry existed didn't record which region you were in. They're treated as Africa, where they could only have been.

### Chapter II: Daniel Brown and The Salt Lantern
Daniel Brown is Nico's husband, and no relation to James.
- **The trail (three clues):**
  - The **Gate Warden** saw him come in yesterday morning with his cart and never leave.
  - The **Shopkeeper** sold him seed, lamp oil and a tin of formula ("said his wife was due any day").
  - The **Old Man** in the square saw him pushing the cart toward the harbour.
  - You can ask them in any order. The objective reads *Find Daniel Brown in Ad-Nostra · clues n/3*, and each new clue shows in the loot feed. Other townsfolk still have something to say about him, but only these three count.
- **The Harbour Clerk** gives nothing away until you have all three clues (a gold marker then points to the harbour office). Once you do, he says Daniel never boarded a boat, and his cart has been outside The Salt Lantern since last night. The marker moves to the cantina door, and the objective becomes *Find Daniel Brown in The Salt Lantern*. The cantina owner is cagey: "I pour the drinks, friend. I don't keep track of who drinks them."
- **The Salt Lantern** now has a walk-in ground floor: a bar with shelves of bottles and stools, three tables with chairs, and hanging lamps. Daniel's cart (seed sacks and a tin of formula) is parked by the door. Shop awnings no longer block the doorways underneath them.
- **The scene:** walk in and Daniel is in the corner, kissing a woman who isn't Nico, with the regulars around the walls. Orion: "Daniel?" Daniel: "Orion?! Wait. Wait, this isn't what it looks like." Orion: "Your wife is lying in that farmhouse with your newborn son in her arms… And you are here." Then he goes for him.
- **The fight: you play as Orion.** A brawler in the packed cantina:
  - **Moves:** a three-hit combo (jab, cross, hook), an uppercut that can put Daniel down, block, a grab where Orion hauls Daniel overhead and slams him into the boards, and a **RAGE** finisher when the meter is full (a spinning lift and slam in slow motion).
  - **Daniel** closes in, throws jabs, crosses and telegraphed haymakers, blocks when he sees a punch coming, and gets knocked down and back up. Hits draw blood on the floor.
  - **HUD:** health bars (Orion 140, Daniel 160), the RAGE meter, combo counters, and big pop-up text (*FIGHT!*, *RAGE READY*, *K.O.!*).
  - **Controls:** WASD / arrows to move, J or left click to punch, K or right click for the uppercut, L / E to grab, hold Shift / Space to block, F / Q for RAGE. On phones, a thumbstick on the left and PUNCH, UPPER, GRAB, BLOCK and RAGE buttons on the right, laid out for small landscape screens and away from notches and rounded corners.
  - **The crowd** cheers from the walls, and **MC Irie**, a Jamaican hype man in red, stands on the bar pumping his fist and calling the fight in patois (with plenty of Jamaican swearing: bumbaclaat, bloodclaat, rassclaat, raas) for big hits, combos, slams, knockdowns, Orion getting hurt, RAGE and the K.O. The woman shouts "Get off him! Somebody help!"
  - If Daniel knocks Orion out, MC Irie calls "Run it back!" and the fight restarts.
- **After the K.O.:** a slow-motion orbit round Daniel on the floor, then Orion: "That's for Nico." / "Come on. He can explain the rest to her himself when he wakes up." The woman and the crowd are gone. Daniel is left lying where Orion put him, and the objective ticks off (`ch2.husbandFound`).
- **Performance:** while you're in the cantina scene, the savanna outside (which the walls hide) and the street townsfolk aren't drawn. This cuts each frame from about 3.2 million triangles to about 0.2 million, so the fight runs smoothly on phones. The townsfolk's merged meshes are also culled again when off screen, everywhere in town.
- **Music:** *Rotating Motors* (cheafpicproductions, made with Suno) is the fight track. It loops from *FIGHT!* through the K.O. (and through a retry without restarting), fades out after the fight, and follows the music volume setting. It's packed as `data/cantinaFightMusic.js`, with the source at `assets/audio/music_cantina/CANTINA_FIGHT_MUSIC.mp3`.
- **Voice:** the scene is fully voiced. *CH2CANTINA1–7* covers Orion, Daniel and the woman in the scene, the woman's scream during the fight, and Orion's two lines after the K.O. The scene's timing follows these recordings, so no line is cut off. *CH2CANTINAFIGHT1–20* are MC Irie's twenty lines (CH2HYPE1–20). Each plays with its caption, the caption stays up as long as he's talking, he isn't cut off by a routine line, and the woman waits for his opening line to finish. They're packed as `data/cantinaVoices.js` and `data/hypeVoices.js`, with the sources in `assets/audio/cantina_ch2/` and `assets/audio/hype_ch2/`. **Lip sync:** whoever is speaking moves their mouth with the voice. Orion's jaw opens with his lines (and stays shut while someone else talks), and the human townsfolk now have a mouth, so Daniel, the woman and MC Irie open theirs with the audio, MC Irie all through the fight.

### Fix: the pause menu shows the right chapter
The pause menu always said *Chapter I · Antarctica*. It now shows the chapter and place you're actually in, matching the in-game HUD: *Chapter II · Africa*, *Chapter II · Antarctica* after the ferry, or *Chapter I · Antarctica*.

## Chapter II · Arrested, and New London

After Daniel Brown goes down, four HFOS guards storm The Salt Lantern, train their rifles on you and Orion, and arrest you both (CH2ARREST1–6). A title card takes you north to **New London, Europe: the capital of the Human Federation of Sol**.

You arrive under escort in **Parliament Square**, then you're free to walk Westminster, rebuilt in Federation stone, bronze and light:
- **Houses of Parliament** with Gothic bays and pinnacles, St Stephen's Entrance, the Central Tower, and Victoria Tower flying the Federation flag
- **Elizabeth Tower (Big Ben)** with glowing seams, a halo, and four lit clock faces whose hands keep the in-game time
- **Portcullis House** with bronze chimneys and a lit window grid
- **Parliament Square** with founder statues, trees and a holographic Federation emblem
- **The London Eye** across the Thames: 32 lit pods on a turning wheel
- Westminster Bridge, the embankments, a skyline of towers, Whitehall, and hover traffic, with full day and night lighting

Objective: **Report to the Houses of Parliament.** The door guard tells you the Council isn't ready yet (CH2LONDON1–4). Saving in New London brings you back there.

### Voices, and the nightmare in New London
- The arrest and New London lines are voiced (`data/arrestVoices.js`: CH2ARREST1–6 for the arrest, CH2ARREST7–10 for the four New London lines).
- The Chapter II nightmare (James, then Croxian Mascar) happens **once**. You get it the first time you take Orion back to Antarctica, or, if you haven't done that before the arrest, in Parliament Square right after Orion mentions the war. Whichever comes first, it doesn't happen again in the other place. The New London version swaps Orion's pier and ice lines for Westminster ones (CH2ORIONALTVISION1–6, `data/lonOrionVoices.js`). The memories themselves still play out on the Antarctic pier.

### New London music, map, mobile and autosave
- **Music:** five New London tracks (`data/lonMusic1–5.js`, from CH2LONDON1–5) play in turn while you walk Westminster. Each is fetched only when it's about to play, and they fade out for the nightmare and cutscenes.
- **Map:** New London has its own drawn minimap and big map: the Thames, Westminster Bridge, the streets, the Palace, Big Ben with its halo, Portcullis House, Parliament Square and the London Eye. Landmark names appear on the big map. The research-station marker only shows in Antarctica.
- **Mobile:** on phones held sideways, the minimap sits left of the bag and menu buttons, clear of the action button, and the hotbar is a row along the bottom instead of a column through the attack buttons.
- **Saving:** only when you save. A save made between the cantina fight and the arrest goes on to New London.

## Chapter II · Thomas Hawthorne
After the door guard sends you back to wait, **Thomas Hawthorne**, Head of Government of the Human Federation of Sol, comes out to meet you with two HFOS guards. He uses the existing `tiHaw` model. How he treats you depends on your species:
- **Human:** fake friendly. Warm, apologetic, "New London looks after its own", and a soft warning to stay where his guards can see you (CH2HAWHUMAN1–8).
- **Anyone else:** openly hostile. "You will call me General", and the threat of chains (CH2HAWALIEN1–8).

Orion has known him since the war and gets the last word either way. Afterwards the objective is **Wait for the Council's summons**, and the codex's Third World War entry stops redacting Hawthorne's name. Voiced from `data/hawVoices.js` (CH2HAWTHORNEHUMAN1–8, then CH2HAWTHORNENONHUMAN1–8).

## Chapter II · The House of Commons, and the escape from New London
- **The summons:** after Hawthorne leaves, an HFOS guard takes you and Orion into the **House of Commons** (CH2SUMMON1). The chamber has green benches facing each other, the Speaker's chair under a Federation hologram, the Table with its despatch boxes and mace, and Members on their feet.
- **The trial (CH2TRIAL1–22):** President **Darius Ancin** and **Thomas Hawthorne** judge you, and the verdict is **guilty**. Then **Nico** bursts in. She exposes Hawthorne's spy (the woman with Daniel) and Terra Imperia hiring James Brown, then Croxian Mascar, to kill you. Orion speaks about the paranoia ("Croxian. Croxian. CROXIAN!"), and Hawthorne flies into a rage.
- **The escape:** you run from the Palace to a Federation ship in Parliament Square, with Orion and Nico.
  - **Hawthorne** chases you. He is level 55, has no health bar, can't be hurt, and smashes you if he catches you.
  - The whole escape is scored by **Wonders of Laniakea** (combat version), and it keeps playing when he summons his generals.
  - On the way he summons **Croxian Mascar** and **Malia de Toro** (level 20 each, with health bars). Croxian can't kill you in one blow here.
  - **Nico** (level 30, two pistols) beats them easily, with Orion backing her up.
  - Board the ship and it takes off, followed by "Escaped New London" and a Chapter II to-be-continued screen. If you die, the escape restarts from the Palace door.
- Voiced: the trial (`data/trialVoices.js`, CH2TRIAL1–22) and the escape shouts (`data/escapeVoices.js`, CH2ESCAPE1–9). The guard's summons (CH2SUMMON1) is text only for now.

### Lip sync for everyone who speaks
Hawthorne, Darius, Nico, Malia and the HFOS guards move their mouths with their lines, and Croxian's mask eyes flare as he speaks. Orion's mouth moves through the trial and the escape too. Recorded lines follow the voice; lines without a recording still move the mouth while the words appear. On phones, **Skip** during the trial jumps straight to the escape.

### Mobile, again
On phones the objective list shows only what's still to do, plus the step you just finished, so long chapters don't run over the joystick or push Orion's panel off screen. Held sideways, the dialogue box is slimmer so cutscenes like the trial and the arrest stay visible. The escape's boss bars fit between the task list and the minimap sideways, and sit above the controls upright.

## Chapter III · Sol (stage 1)
After the escape from New London, **Chapter III · Sol** begins in your ship, just off Earth.
- **Space:** the whole Sol system at game scale (planets a few kilometres across, as in No Man's Sky): the Sun, Mercury, Venus, Earth and the Moon, Mars, Jupiter, Saturn with its rings, Uranus and Neptune. Each planet has a name, faction and distance marker.
- **HD procedural planets:** cube-sphere terrain with three levels of detail, coloured by height, plus oceans, atmosphere glow and clouds (Earth, Venus). The gas giants have procedural banded skies (Jupiter's Great Red Spot, Saturn's rings).
- **Flying:** W/S thrust, A/D turn, ↑/↓ or drag to pitch, Shift for the **pulse drive** (crosses the system in seconds, off near planets). On phones: a stick, plus THRUST / PULSE / BRAKE buttons.
- **Seamless landing:** fly down onto any rocky planet (Mercury, Venus, Earth, the Moon, Mars). Below about 420 m you hit the air and the ship sets down. Then walk the surface with Orion, on the same terrain you saw from orbit. Walk back to the ship and press FLY to take off. Gas giants have no surface.
- Saves remember space (position and heading) and the planet you're on.
- **Next stages:** mining and traders.

## Chapter III · The galaxy map and the warp (stage 2)
- **Galaxy map:** press **M** in space (or tap **GALAXY MAP**). It shows the spiral disc at a tilt with all **500** systems on it. Drag to pan, scroll, pinch or use + / − to zoom, and tap a system to read about it: its star, faction, worlds and distance in light-years. Your system has a spinning marker, the one you've picked gets brackets and a dashed jump line, and systems you haven't visited have a faint ring. Faction space is tinted (Chompy Empire orange, the Order of Archamus gold, the Federation blue). The generated systems are small dots until you zoom in, get their glow as you get closer, and are all named once you're zoomed right in (zoom goes much further now). The top of the map counts how many you've visited.
- **Ten hand-made systems:**
  - **Sol:** now with **Eris**, the Erisians' frozen homeworld, and its moon **Dysnomia** beyond Neptune.
  - **Malana Prime** (the Order of Archamus): **Archiostal**, the Grek garden station, a slowly turning ring of forest under glass that orbits Malana (docking comes later); Malana, where Am-Grek was born; and a gas giant.
  - **Sagittarius A\*:** the black hole at the galaxy's core, with an accretion disc and photon ring. **Carax** circles it.
  - **Steca Prime** (Chompy Empire), in the galactic core a short jump from Sagittarius A\*: Aridaxx, the capital, volcanic Steca with lava seas, and a ringed gas giant.
  - **Janira Proxima** (Chompy Empire): a red dwarf with Janira Prime.
  - **Five uncharted systems:** Thalassa Reach (an ocean world), Cinder Vey (lava world Vey and its moon Ash), Nadir (a dying red sun and frozen worlds), Ossian Drift (a blue giant, a desert world and a ringed giant) and Halcyon (green Verdance and its moon Lull).
  - Every rocky world and moon can be landed on, and each star has its own colour and light.
- **490 more systems**, generated from a fixed seed, so the galaxy is the same on every device and in every save. The first 90 are unchanged from before, so saves made in them still work:
  - **Stars:** red, orange, yellow and white dwarfs, white stars, and blue and orange giants, each with a spectral class.
  - **Worlds:** 1 to 5 each, from lush and ocean worlds to arid, lava, toxic, frozen and barren ones, plus gas and ice giants (some ringed) and moons. Hot worlds sit close to their star and giants further out.
  - **Factions:** the 114 systems around Steca Prime and Janira Proxima belong to the Chompy Empire; the rest are unclaimed.
- **Lore:** the **Erisian Empire is a puppet state of the Chompy Empire**, and the **Order of Archamus** controls Archiostal and holds the **Grek Empire as its puppet state**. The Nostrapedia (Vishara, Hak Chompjak V, Am-Grek and Archamus), the species lore and the galaxy map all say so.
- **Warp:** pick a system and press **WARP**. The drive spools up, the stars stretch into a tunnel tinted towards the star you're heading for, there's a white-out, and you drop out beside the system's main world. You can't fly into stars or the black hole.
- **Hyperdrive range (as in No Man's Sky):** you can't jump anywhere you like. Each jump reaches only as far as your hyperdrive, so you hop from star to star.
  - **Starting drive, 3,000 ly:** reaches about a hundred systems along Sol's arm, but never the core. Sagittarius A\* and Carax, Steca Prime and Janira Proxima are all out of reach at the start.
  - **Hyperdrive Mk I, 6,000 ly:** opens the core (Sagittarius A\* is 7 hops from Sol). Costs 4 metal plates, 3 frost crystals and 1 warp cell.
  - **Mk II, 12,000 ly:** reaches all 500 systems. Costs the Mk I plus 8 metal plates, 6 frost crystals and 4 obsidian.
  - **Mk III, 25,000 ly:** costs the Mk II plus 12 metal plates, 10 frost crystals and 8 obsidian.
  - Upgrades are crafted in the inventory as **ship upgrades**. Each one replaces the last and doesn't take a hotbar slot.
- **Warp cells (fuel):** a jump burns one cell per **2,500 ly**, so most hops cost 1–2. The map's ring shows your **jump range**: your drive's reach, or less if you're short of cells. The jump line shows the cost, or turns red with *Out of range*. The panel explains what's stopping you: out of range (hop through nearer systems, or craft the next drive), or how many more cells you need. You start Chapter III with **5**. Craft more from the inventory: **2 metal plates, 2 frost crystals, 2 scrap metal** each.
- **Objectives:** after your first landing the task is *Warp to another star system*, then *Explore the galaxy*. Saves remember which system you're in, the systems you've visited, and the world you're standing on.
- **Fix:** loading a save straight onto a planet no longer shows the Antarctic sky in place of the planet's own.

## Chapter III · Mining and traders (stage 3)
- **Mining on every rocky world.** Deposits are scattered across the ground around where you land, and what's there depends on the world. Hit them (click / F, or the attack button) as you would in Antarctica:
  - **Rocks**, tinted to the planet, give stone and sometimes scrap.
  - **Metal ore** (dark boulders studded with gold-coloured metal) gives scrap metal, sometimes a ready-made metal plate. Volcanic worlds have the most.
  - **Crystal clusters** glow in the planet's own colour and give frost crystals, which go into warp cells and hyperdrives. Icy worlds have the most.
  - **Ice spires** grow on icy worlds and give ice.
  - **Obsidian** is on volcanic and toxic worlds (and rarely on barren ones). It needs an ice pick.
  - **Trees** grow in groves on lush worlds, with round crowns in the planet's own green, and give wood.
  - **Crashed supply pods** are half-buried and glowing. They give scrap, cloth and crystal, and about a third of the time a **warp cell**.
  - What you mine stays mined, separately on each planet.
- **Your ship's fabricator** counts as a crafting table within about 16 m of the ship. That means metal plates, warp cells and hyperdrive upgrades can all be crafted on any planet.
- **Traders.** Some worlds have a trader's stall near your landing spot, and you're told when you land. The minimap marks it and the galaxy map lists "trader" beside the world.
  - **Who trades where:** Chompy traders on Chompy worlds, Grek traders on Grek and Order of Archamus worlds. Erisians, the galaxy's wandering merchants, trade on Earth, on Eris and on about a quarter of uncharted worlds.
  - **Where they are:** every hand-made inhabited world has one, as do most generated Chompy worlds, about 620 worlds in all.
  - **What they sell:** warp cells, frost crystals, metal plates, obsidian, scrap and med kits.
  - **What they buy:** your ore, crystals and the rest. Warp cells can now be sold too.
  - **Prices** differ from world to world. Where a trader sells dear, they also buy cheap.

## Chapter III · Space combat (stage 4)
- **Dogfights, No Man's Sky style.** Out in space, away from planets, you'll sometimes be jumped. This starts after your first landing, roughly every minute or two when the dice say so. An alarm sounds, the combat music starts, and red markers lock onto each hostile, with name, distance and health bar. Hostiles off screen or behind you show as red dots on the screen edge.
  - **Pirates** attack across the galaxy, less often in Chompy Empire space, where the Emperor's patrols keep the peace.
  - **Terra Imperia interceptors** hunt you in Sol, in black and crimson: Hawthorne hasn't given up.
  - **In Chapter IV**, with Hawthorne gone over to the Catharsis, Sol's attackers are **Catharsis ships** instead of Terra Imperia. In Chapter V they're gone too, and only pirates are left. They look nothing like a built ship: black shards with a cold violet core and curled spines that fire violet bolts. They're tougher (85 health) and a little faster, and pay more when destroyed.
- **Your guns:** twin photon cannons. Fire with **Space**, **F** or the **left mouse button**, or the **FIRE** button on phones. When you point near a target, the crosshair turns red and your shots lead it a little.
- **Shields and hull:** hits drain your shields first, and shields recharge after 4 seconds without being hit. Once they're down, the hull takes damage and the screen flashes red. The hull doesn't recharge in space; it's patched up when you land.
- **The enemy** fly attack runs: they lead their shots, break away when they get close, and turn back for another pass.
- **Rewards:** each kill pays 40–110 units, XP, scrap metal, sometimes a frost crystal, and now and then a warp cell. Kills are counted in your save.
- **Getting away:** hostiles jam the pulse drive and the hyperdrive (no warping in combat). You can fight, outrun them (beyond 6 km they give up), or dive into a planet's atmosphere, where they break off.
- **Losing:** if your hull is destroyed, the ship is towed back to the system's main world with shields and hull restored, minus a quarter of your units.

## The core: the Grek Empire and the Catharsis
- **Chapter III:**
  - The **Grek Empire** holds Sagittarius A\* and Carax, its capital, plus a ring of 39 systems around the core (green on the galaxy map, with Grek traders).
  - Closer in, right round the black hole, are 8 **Catharsis** systems, violet on the map. The Catharsis is a **puppet state of the Grek Empire** (Am-Grek subjugated them; his Nostrapedia entry now says so).
  - In Chapter III the Catharsis is **neutral**. Their ships patrol their systems, marked *Catharsis · neutral*, and never attack. Pirates mostly stay out of their space.
  - Their worlds have **Catharsis traders**: tall robed figures with violet eyes and a hood of spines.
- **Chapter IV:**
  - The **Catharsis breaks free of the Grek Empire** and takes every Grek world but one. All 48 systems are theirs, and **Carax is their capital**.
  - **Malana** is the last Grek world.
  - Catharsis space is hostile: Catharsis ships attack there, as they do in Sol, and there are no Catharsis traders.
- **Chapter V:**
  - **The Catharsis no longer exists.** It was destroyed at the siege of Carax, at the end of Chapter IV.
  - **Its land is yours.** You defeated the Catharsis there, so all 48 systems it held (about 150 worlds, Carax and Sagittarius A\* included) become your realm's colonies, marked *won at the siege of Carax*, ready for governors in Diplomacy. Your own space has fewer pirates.
  - **Thomas Hawthorne is dead.** He died at the siege of Carax with the Catharsis. His Nostrapedia entry and the *Siege of Carax* lore event now say so.
  - The Grek Empire is back to Malana Prime (Malana and Archiostal).
  - No Catharsis ships attack anywhere; Sol and the core have only pirates.
  - The Catharsis drops out of Diplomacy. Any war you had with it ends, and a companion you'd lent to it comes home.
  - The galaxy map, system descriptions, planet factions and traders all switch with the chapter of the wanderer you're playing.

## Diplomacy (Chapters III–V)
Open **Diplomacy** from the pause menu, on foot or in space, or from the galaxy map. You can rename your own realm; the default is *The Wanderer's Dominion*.
- **Factions and leaders:**
  - **The Chompy Empire:** Emperor Hak Chompjak V.
  - **The Order of Archamus:** Archamus, in Chapter III only. In Chapters IV and V the Order is folded into the **Grek Empire**, co-led by **Archamus and Am-Grek**, and Archiostal and Malana Prime fly Grek colours.
  - **The Grek Empire:** Am-Grek in Chapter III.
  - **The Catharsis:** Lord Zark, in Chapters III and IV. In Chapter IV he's a story boss, so the Catharsis can't be warred on or defeated. In Chapter V the Catharsis is gone, destroyed at the siege of Carax, and its land is yours.
  - **The Erisian Empire:** Vishara Erisconos. Alexia Erisconos takes over once her mid-Chapter III coup happens, and Vishara returns in Chapters IV and V.
  - **Human Federation of Sol:** President Darius Ancin.
  - **Terra Imperia:** Thomas Hawthorne, in Chapter III only. Terra Imperia now holds **Mercury and Venus**.
- **War:** declare on any story faction. In Chapters III and IV you're warned first that it's not recommended because it can break quests. Win at 100 war score:
  - **+6** for each of their ships shot down. Their navy guards their space while you're at war, in their own colours.
  - **+15** for each world you occupy: land, stay within about 25 m of your ship, and hold for 30 seconds. Their capital gives **+25**.
  - You can make peace at any time, and occupied worlds go back.
  - Traders on their worlds won't deal with you during the war.
- **Casus belli:**
  - **Annihilation:** destroy them. Every world they held becomes your colony.
  - **Vassalisation:** they become your puppet. You choose their leader (their own, or one of your companions, who then leaves your crew to rule) and can rename them. Puppets can be renamed later or released.
  - **Subjugation:** like Annihilation, every world they held becomes your colony, but the **[Species] Resistance** rises from the ashes.
    - Its fighters jump you in their old space, roughly half the times you're attacked there, and your colonies there are marked *resistance active*.
    - Declare **War · Crush the resistance** (+6 per fighter shot down) to break it.
  - **Tribute:** like Vassalisation, but they keep their own leader and name and **pay you tribute**: 60–600 units, scaling with their worlds, every 5 minutes of play. You can end the tribute whenever you like.
  - **Restoration:** for 3,000 units, an annihilated empire (or one whose resistance you crushed) returns as the **[Species] Restoration** (Chompy Restoration, Grek Restoration and so on) and takes back the worlds you took from it.
- **Colonies:** land on an unclaimed world and colonise it for 500 units. Worlds taken in an Annihilation are colonies too. Appoint a **governor** to each: one of your companions, or anyone you name. Governors never rebel and never complain.
- **Lending companions:** offer a companion to another faction and they serve it until you call them home. If you go to war with that faction, they fly in its fleet as a named ace (150 health). Shoot their ship down and they eject and rejoin your crew. Win the war and they come home too. Companions never die.
- **Crew:** bring the **Project BC** characters (Josiah Richards, Peter Chambers, Gareth Williams, Kevin Murderhorn), **Lord Sevirrus**, or any character you've created aboard as companions. They follow you, fight with their own weapons, mine, and take the same five orders as Orion and James (1 Mine · 2 Explore · 3 Base · 4 Wander · 5 Follow, or the companion panel). Send them home whenever you like.

## Side quests (Chapters III–V)
**134 hand-written side quests** (119, plus 15 from the leaders in Chapter V), so the galaxy isn't empty. Each trader stall on the planets lists work under **Jobs**: two offers per stall (three on the Federation's worlds), chosen by who runs it:

| Offered by | Quests |
|---|---|
| Erisian merchants and bodyguards | 24 |
| The Chompy Empire | 24 |
| The Grek and the Order of Archamus | 20 |
| The Catharsis (Chapter III only, while it's neutral) | 10 |
| Earth's people, on the Federation's worlds of Sol | 15 |
| Anyone, anywhere | 26 |

- **Objectives:**
  - Bring materials you can mine (stone, scrap, crystal, ice, obsidian, wood, cloth, metal plates).
  - Shoot down a number of hostile ships.
  - Deliver something to a world in a nearby system. The quest ends when you land there.
  - Survey a nearby system. It ends when you drop out of warp there.
  - Settle a debt, donation or bribe at the stall.
  - Materials and bounties are handed in at the stall where you took the job.
- **Choices and alignment:** most quests end in a choice. The kind option moves you towards **hero** and the cruel one towards **villain**, by only **2 to 5 points**, and some choices are neutral. Reaching **100** either way takes dozens of quests down the same path. Your companions react to every choice, as with other good and evil deeds. Rewards are units and XP, and the cruel choice usually pays more.
- **Quest givers:** the people behind the jobs stand by the trader stalls, as Erisians, Chompies, Grek, robed Catharsis figures or humans in work clothes. Walk up, press **E** (TALK on phones) and they offer their job in their own words, or take it back when you've done it. The stall's Jobs list offers the same work.
- **Chapter V leaders:** five leaders give quests in person, three each (15 more, worth 3–6 alignment points), **one at a time from each leader**: finish Hak's current quest before he gives you his next. They won't if you're at war with their faction, or if it's been destroyed or subjugated.
  - **Emperor Hak Chompjak V** on Aridaxx.
  - **Vishara Erisconos** on Eris.
  - **President Darius Ancin** on Earth.
  - **Archamus** and **Am-Grek** on Malana.
- **Quest log:** **Side quests** in the pause menu shows your active quests (**only 5 at a time**) with their progress, lets you track or abandon them, lists what you've finished, and shows your alignment between villain and hero. The tracked quest appears under your objectives, on foot and in space, and the galaxy map marks every system where one of your quests ends with a gold diamond.


## Chapter III: the nightmare in space
Moments after escaping Earth, out over the planet, the wanderer has another episode, like the ones in Antarctica and New London. It happens once, and what they see depends on their species:

| Species | The nightmare |
|---|---|
| Chompy | **Sevirrus's cutscenes**: a fast montage of the game before this one, in its own dark and brutal style, cut together like the nightmare on the ice. It shows the Carax massacre, the siege of Aridaxx, the assassination of Damix and Jakal, and the Emperor coming apart, ending on "I am NOT WEAK!". Nostravector's subtitles, title cards and Skip button replace Sevirrus's own. |
| Erisian | A future that hasn't happened yet: **Alexia Erisconos overthrows her sister Vishara** in the Citadel el Erisconos. |
| Human | **Chapter II replayed**, with its own recordings: the farm, the cantina, the arrest, Hawthorne, the trial and the escape. Between Hawthorne's "ENOUGH!" at the trial and Croxian, it falls into **the Third World War**, Orion and Hawthorne's war, from the Orion prequel: New London and **Dover** 2090, **Normandy** 2091, Kaliningrad 2094 and **the battle of Harbin**, 2095. |
| Am-Grek | A **prophecy** of what's coming, told without a single name: a man falling, a black banner, ships darkening the sky and an empire of glass. |

Then Orion and Nico bring them back. **Skip** jumps past the memories, then past the wake-up.

- **Music for the Chompy nightmare:** **Wonders of Laniakea** (combat version) plays across the whole montage, in place of Sevirrus's own score. That score isn't loaded at all now, which saves about 27 MB of memory on phones; the battle keeps time by its own clock. The staged fallback uses it too, with Fields of Carax only if it can't be decoded.
- **What the montage shows, with every line voiced:** the duel at Carax ("Turn back, prince", "Everyone kneels", and "Look at your hands. Empty. Like your homes will be by nightfall."), the settlers, the siege of Aridaxx, the assassination (Jakal's "Hak. Put it down. You are still my son.", "DAMIX!" and "…I loved you."), "Long live the Emperor." and the Emperor coming apart. Each clip jumps into its scene by running it ahead silently; a line that was already starting at the jump is now said from the top, where before it only showed as a subtitle (this is what silenced Jakal's "…I loved you").
- **Skipping the Chompy nightmare:** **Skip** cuts to the next clip. Press it twice quickly to skip them all.
- **What was taken from Sevirrus:** only its cutscenes, with no gameplay, menus or saves. Their code sits at the bottom of `index.html` (`#sevCinePage`).
- **Assets:** the 5 models, the score and the 56 voice lines those cutscenes use are in `data/sevCine.js` (13 MB).
- **The Sevirrus game file:** `sevirrus.html` is not needed.
- **Fallback:** if the cutscenes can't load, the staged Chompy memories play instead.

- **Data for the fallback:**
  - `data/sevVoices.js`: 15 Sevirrus lines.
  - `data/sevCarax.js`: the music.
  - `data/sevDamix.js`, `data/sevJakal.js` and `data/sevSettler.js`: Damix Chompjak, Jakal Chompjak XVI and the Carax settlers, all with their Sevirrus models.
- **Loading:** these packs, and `data/sevCine.js`, load only when the Chompy nightmare plays.
- **Erisian nightmare voices:** `data/nmErisVoices.js` holds `CH3NMERIS1–8` in order (sources in `assets/audio/nightmare_ch3/`), and loads only when the Erisian nightmare plays. Slot 1 (The Vision) is left empty on purpose, so that card is text only.
- **The war beneath the human nightmare (from the Orion prequel):** fourteen memories, each of the three places opening on a card that says where and when.
  - **New London, November 2090** (*The Third World War*): the dropship is gone; young Thomas Hawthorne wakes his commander, Orion Mascar, 21, in the burning street, beside a lit signal beacon. Facing the cathedral, the Pact's Iron Warden calls down in Mandarin ("Intruder. London belongs to the Sino-Russian Pact now.") and Orion answers it. Then the Warden is down: "Tonight, London breathes."
  - **Dover Castle, December 2090** (*Ashes of Dover*): the inner bailey at night under the Great Tower, the Roman lighthouse, Pact artillery and braziers. Orion faces Talina Alvarez ("You swore the same oath I did."), beats her to one knee, and she takes his left eye: the strike cuts to black. When it comes back he wears the eyepatch, his hand over it, and calls after her as she walks away: the crush since the academy. "Idiota. Go home, Orion." Thomas on the radio: "ORION!"
  - **Dover Beach, December 2090** (*The Apprentice*): Thomas alone on the shingle under the white cliffs, with Czech hedgehogs, beached landing ships and the old pillbox, facing the Tidebreaker ("The Commander's not here. You've got me instead."). Then the machine burns on its side: "It's down!" "He'd be proud of you, son."
  - **Normandy, June 2091** (*Iron Tide*): a Norman church square at the end of the bocage, in the evening light (half-timbered houses, apple trees, an American tank). "How's the eye?" "Gone, Tom." Talina waits for the rematch, loses again, and Orion holds out his hand: "You are a fool, Orion Mascar. …Bien. I will come."
  - **Kaliningrad, winter 2094** (*Born Under Siege*): snow, the panel blocks, a burnt tram, tank traps and the field hospital the Pact cut off. Talina Alvarez kneels in its doorway with their newborn son in an army blanket; Orion kneels beside her, and Thomas stands guard. "Born in a siege. This one will see the war end." "Then I'll end it."
  - **Harbin, spring 2095** (*The Last Fortress*): Central Street's old Russian facades under Pact banners and Chinese neon, up to the square before the Church of Saint Sophia (red brick, green onion domes). British Command's order, Marshal Yi Liang's "The Red Sun does not set", then Yi Liang on his knees offering his army for his life. Thomas leaves the call to Orion ("It always was."); Orion accepts, and the war ends.
  - It follows Nostravector's story: Orion takes the good path (he lets Talina go at Dover, saves her at Normandy, stays with her and Croxian, and spares Yi Liang at Harbin).
  - **Orion's eye:** from the moment Talina strikes at Dover, Orion is the prequel's eyepatch model, through Normandy, Kaliningrad and Harbin. In New London and before the strike he has both eyes.
  - **Models:** young Orion (and Orion with the eyepatch), young Thomas, Talina Alvarez and Yi Liang are the prequel's own rigged characters: `data/ww3Orion.js`, `ww3OrionEye.js`, `ww3Thomas.js`, `ww3Talina.js`, `ww3Yi.js` (sources in `assets/models/ww3/`). Talina carries her sabre in the duels and the baby at Kaliningrad. Their leg bones are renamed so the nightmare can pose them, the animation clips are left out and the textures are 512 px.
  - **Voices:** the prequel's own recordings, packed in order as `data/nmWarVoices.js` (sources in `assets/audio/nightmare_ch3/ww3/`): Chapter I lines 1, 2, 11, 14 and 15, the Warden's line 1, Kaliningrad 10–12, Chapter V 1, 3 and 4, then three empty slots (13–15: Thomas, Orion and Thomas at the Harbin surrender, which have no recording yet, so those lines are subtitles only until one is added), then Dover recordings 11, 12, 21–32, 51, 63 and 64, and Normandy 2, 3, 9, 10 and 20–22.
  - **Loading:** these six packs load only when the human nightmare plays (about 22 MB).
- **Grek nightmare voices:** `data/nmGrekVoices.js` holds `CH3NMGREK1–6` in order (sources in `assets/audio/nightmare_ch3/`), and loads only when the Grek nightmare plays.
- **Wake-up voices:** `data/nmWakeVoices.js` holds the 13 wake-up lines (`CH3NMWAKECH1–4`, `ER1–3`, `HU1–3`, `GR1–3`, in that order; sources in `assets/audio/nightmare_ch3/`), and loads when the wake-up starts. Orion's opening "Hey! HEY!" is still his recording from the ice.
- **Fully voiced.** The one exception is on purpose: the Erisian nightmare's opening card (THE VISION: "Citadel el Erisconos. Not yet. But soon.", `CH3NMERIS1`) is text only.

## Chapter III: Olympus Mons, eight floors, and Khazglar
After the nightmare in space (whichever of the four you had), the next stop is Mars. These episodes aren't stopping, and the one person who might understand them is **Khazglar**, the hermit of Olympus Mons. He's not the welcoming sort.

- **The way there:**
  - The wake-up dialogue is unchanged. Once it ends, a card reads **FIND KHAZGLAR ON MARS** and the objective becomes **Find Khazglar on Olympus Mons, Mars**.
  - In Sol a **gold marker** sits on Mars at Olympus Mons. In Mars's sky the mountain is marked in gold, and over it the land button reads **LAND · OLYMPUS MONS**.
  - Land anywhere else on Mars and the pilot's seat offers **Fly to Olympus Mons · Khazglar's hermitage**.
- **Olympus Mons** is a real feature of Mars, at its real latitude and longitude (18.65° N, 133.8° W). It's a broad shield volcano about 1.3 km across and 130 m high, with a caldera, a cliff round its foot and lava terraces. You can see it from space, fly over it and walk up it.
- **The hermitage** is empty. His stone hut, his telescope and his fire are all there, but he isn't. Behind the hut a door is cut into the rock: **Enter Olympus Mons**. A gold beacon hangs over it until you've found him.

### The dungeon: eight floors inside the mountain
- **Eight floors**, each with its own name:
  1. The Lava Tubes
  2. The Ash Galleries
  3. The Obsidian Halls
  4. The Ember Vaults
  5. The Glass Gardens
  6. The Magma Gallery
  7. The Hermit's Stair
  8. The Caldera Throne, at the summit
- **The layout:** each floor is a run of rooms and corridors, with lava cracks and pools, obsidian pillars and torches. A few of the rooms are side rooms off the main route.
- **Martian creatures** live in the dark:
  - **Rust hounds** (packs)
  - **Dust stalkers**, which stalk you
  - **Ash wings**, which fly
  - **Basalt brutes** (heavy)
  - **Cinder crawlers**
- **Getting harder:** creatures run from **level 5** on the first floor to **level 14** on the seventh. Each floor brings in new kinds.
- **Wardens:** each floor's stairs up are held by a **warden**, a huge elite brute or crawler (4 × the health, better loot). Kill it and the stairs open, and stay open.
- **The stairs:**
  - The stairs down take you back a floor. On the first floor they lead out of the mountain.
  - Coming back later, the door asks whether to climb to the highest floor you've reached or start from the bottom.
- **Healing spring:** by the stairs down on every floor. It heals you fully and needs 15 seconds to refill.
- **Grinding:** **XP is worth 1.9 × inside the mountain** (the XP toasts show "×1.9"). Everywhere else it's normal. Creatures keep coming back: a fresh pack turns up every half a minute or so, away from you, while there are few about.
- **Falling:** if you go down on a floor, Orion drags you back to its stairs with 60% health. The floor's progress is kept.
- The objective tracks the climb (*Climb Olympus Mons · floor 3 of 8 · defeat the warden*), and the minimap and marker point to the warden, then the stairs. The location line reads *Olympus Mons · floor 3 of 8 · The Obsidian Halls*.
- **No weather or cold inside.** The mountain is warm, and the planet's sky and weather are switched off while you're in it.

### The summit: Khazglar, level 15 raid boss
- **All three of you, or not at all:**
  - A curtain of fire blocks the way into the caldera, and it only parts when **Orion and Nico are both with you**. If either is dismissed to the Nostra, call them back.
  - In the fight, his hammer's **ward** turns aside three quarters of every blow unless Orion and Nico are both close by and fighting.
- **The meeting is his alone, and he tests you:**
  - He leaps down off his throne and lands in front of you.
  - Twelve lines, with only him speaking: he heard every step of your climb, sizes up all three of you, and says the voice from the core wants whoever is still standing at the end.
    - A line for your species.
    - Orion carries his past "like a stone in your pocket", and Nico's luck "does not climb mountains".
  - Each line lands with something: thuds, red flashes, the arena lights flaring, a quake, his hammer raised. It ends on **"COME. AND. FACE ME."** with a hammer slam that whites out the screen.
- **The fight** (5,000 health, under a minute with Orion and Nico pulling their weight):
  - **Hammer slam** in front of him (red ring, 25 damage)
  - **Quake**: hammer high, then a shockwave across 11 m. Jump it, dodge it, or be well clear (19 damage).
  - **Leap** onto whoever he's after, which isn't always you (32 damage)
  - **Hammer throw**: it flies end over end along a line of rings straight at you, then comes back (21 damage).
  - He switches targets every few seconds, between you, Nico and Orion. Blows that land on them make them stagger and say so.
  - **Phase 2 (60%):** *"Hounds of Olympus! Wake, and hunt!"* Three rust hounds join, and he speeds up.
  - **Phase 3 (30%):** *"Feel that? The mountain is angry. Look to the sky."* Two dust stalkers join, rock falls out of the dark on all three of you (red circles: get out), and he gets faster still.
  - The boss bar shows his level, the phase, and what to watch for.
- **Wipe and retry:** fall and the fight starts again from the top, with his health full and you back at the arena's edge. He skips the speech the second time: *"Up again? Good. The mountain is not finished with you."*
- **Beaten:**
  - He kneels: *"…Hold. Hold. That is enough."*
  - Five lines, all his. Not one of you broke, he's waited a long time for someone worth the climb, and whatever calls from the core will need more than luck. Then: "So I will come down from my mountain. Lead on. I will follow."
  - Then he **joins your crew** (+1,200 XP for the fight and +200 for joining, both at 1.9 ×).
  - He fights with his **legendary hammer**: an obsidian head bound in brass, runes burning in it.
  - **As a companion he's level 15** when he joins (the level you fought him at) and rises with you after. His hammer swings slowly but hits hard (14 + 1.1 × his level), and every blow also lands at half strength on anything within 3 m of its target.
  - The way back down is at the foot of the throne. His Nostrapedia file opens, and his old side quest is retired.
- **Next objective:** Warp to another star system.

### Meanwhile: Hawthorne on Mars
- The first time you come out of Olympus Mons with Khazglar (Chapter III), the screen goes dark and cuts away to the plain below the mountain.
- **The scene:** a red dust storm at dusk, lightning in the dust, widescreen bars and a dark vignette. The **Cygnus Terra Imperius**, Terra Imperia's capital ship, stands on its struts in the dust: a long gunmetal hull, a crescent of armour round its prow, a ring at its heart burning orange and teal, three engines, the bridge tower with its red beacon and her name in crimson on her flank. Banners of Terra Imperia stand either side of the ramp.
- **The speech:** Thomas Hawthorne, alone at the foot of the ramp under a red spotlight, gives ten paragraphs to an empty plain. The xenos go: first **Hak Chompjak**, then **Vishara Erisconos**, Matriarch of Eris, then anyone else who dares to challenge Terra Imperia. It ends: *"Sol. Is. MINE!"*
- **The army:** a white flash, and the plain behind him fills, rank after rank, in violet flashes: Terra Imperia's infantry in black and crimson armour with red eyes, rifles raised. *"HAIL THE GRAND IMPERARCH! HAIL TERRA IMPERIA!"*
- **Subtitles:** the big shaking, word-by-word subtitles of the nightmares, in **cyan** for Hawthorne (the army's chant in crimson).
- About three minutes, with no dead air: his voice and model load while you walk out of the mountain, each paragraph follows straight on from the last, and the army arrives, chants and fades out in about six seconds. **Skip** (or Escape) ends it. It plays once (`ch3.hawMars`).
- **Voiced:** Hawthorne's ten paragraphs are `CH3HAWTHORNEMARS1`–`10` in `assets/audio/hawthorne_mars_ch3`, packed into `data/hawMarsVoices.js`.

### After the speech: two new quests
- When Hawthorne's cutscene ends, two cards come up and both join your objectives:
  - **Main quest · Head to Charon.** Charon is Pluto's moon, at the edge of Sol. In space it's marked in **gold** (with its distance), and the goal line reads *Head to Charon*. Landing on Charon completes it (*YOU HAVE REACHED CHARON*). Chapter III only.
  - **Side quest (optional) · Recruit Nyrexia Erisconos on Eris.** Eris is marked in **violet** in space. Nyrexia is in the **Citadel el Erisconos**: from Eris's sky, fly to the Citadel's marker and land. She stands in the plaza before the Matriarch's crystal hall, beside her sisters **Vishara** (the Matriarch, in the middle) and **Alexia** (who hasn't turned on them yet; once Alexia's coup has happened she isn't there). The objective marker points at her. If you come down elsewhere on Eris, a message tells you to fly to the Citadel. Talk to her (*Talk · Nyrexia Erisconos*): she's heard Hawthorne's speech, her sister has sealed their gates, and she wants to come with you. Say *Welcome aboard* and she **joins your crew** (+300 XP) with the same five orders as everyone else; say *Not yet* ("Then I'll be right here. Don't take too long.") and she waits.
  - **Voiced:** `RECRUITNYREXIA1`–`5` (her three lines, then the two answers) in `assets/audio/nyrexia_ch3`, packed into `data/nyxVoices.js`.
- **On the main menu:** once they've joined you, **Khazglar** (with his hammer) stands on your left beyond Orion, and **Nyrexia** on your right beyond James and Nico. They follow your wanderer the same way Orion and Nico do. Like the others, they aren't on the Chapter IV menu.
- Saves: `ch3.charonLanded`, `ch3.nyxJoined`. A save that has already seen the cutscene gets both quests straight away.

### Khalmar, brother of Khazglar (the mountain refills every 7 days)
- **7 in-game days** after the summit is cleared (a day is 20 minutes of play, so about 2 hours 20 minutes; time on the ground and in space both count, pauses don't), Olympus Mons fills again:
  - Every floor's **warden is back**, and the climb starts from floor 1.
  - **Khalmar**, Khazglar's older brother, sits on the throne: Khazglar's build, a head taller, darker stone and a cold blue glow, with an iron hammer of his own.
  - You hear about it wherever you are, and if Khazglar is with you he feels it ("My brother is home").
  - It never happens while you're inside the mountain; it waits until you leave.
- **The fight:** level 22, 6,500 health, the same moves as his brother with harder hits (70% of their original damage, where Khazglar's are 55%). He has **no ward** and the fire lets anyone through, so you don't need Orion and Nico (bring Khazglar: he'll fight his brother). His barks: *"Children of the deep! To me!"* at 60%, *"The fire answers ME. Look up!"* at 30%.
- **What he says:** the first time, six lines (he's Khazglar's brother, "older by a winter, and wiser by a lifetime", and he wants to see why Khazglar chose you; he greets his brother if Khazglar is in your party). After that, a short greeting each time he's back. Retry line: *"Again. And this time, try to last."*
- **Beaten:** he yields, says three lines, and goes back into the fire. +1,500 XP and his hoard (obsidian, crystals, warp cells, medkits). The clock restarts: he's back in another 7 days.
- **Saves:** `wanderer.playS` (seconds of play), `ch3.khzBase`, `ch3.olyNext` (when the mountain refills), `ch3.khal` (he's on the throne), `ch3.khalMet`, `ch3.khalWins`. A save from before this update starts its 7-day clock the first time you play it.
- Khalmar's lines are text only for now.

### Saves and voices
- **Saves:** flags `ch3.khzCall`, `ch3.dgnMax` (the highest floor whose warden has fallen) and `ch3.khzMet`. A save made inside the mountain loads back onto the same floor, where you stood. A boss fight saved partway through starts that fight again.
- **Voices:** every line is voiced: 23 clips, `CH3KHAZ01`–`CH3KHAZ23` in `assets/audio/khazglar_ch3`, packed in play order into `data/khazVoices.js`:
  - `01–02`: the opening. `03–06`: the species line (human, Chompy, Erisian, Grek). `07–15`: the rest of the speech.
  - `16`: the retry line. `17–18`: the phase barks. `19–23`: beaten.

### Fix: Mars's rust hounds
- The hounds inside Olympus Mons were killing players in a few seconds. They now bite for half as much (4 at floor 1), bite less often, and run a little slower.
- Their damage also grows more slowly as you climb (+12% a floor instead of +20%), and packs on the first two floors are two hounds.
- A pack takes turns: only one hound bites in any 0.7 seconds, so a whole pack can't land at once.
- Khazglar's hounds at 60% get the same changes.
- Fix: the wardens are now drawn at their full size (they were shrinking back to normal size after spawning).

## Native species and lairs across the Milky Way (Chapter III on)
- **The galaxy map is now titled MILKY WAY GALAXY.** Its subtitle counts the lairs you've cleared.
- **A species for every system:** each of the 490 generated systems and the five uncharted ones has its own native species (495 in all), each with its own name. They're built from a seed with the species editor's body plan:
  - Legless, two, four or six legs, arms on the upright ones, and one to eight eyes.
  - Horns, tails, spikes, ears or fins, five skin patterns, and colours from their world. Some glow.
  - Each species has a temperament and a way of living ("ravenous; it feeds on heat").
  - Every species comes in castes: pack **runners**, **stalkers**, heavy **bulwarks**, sometimes flying **gliders**, and in the lairs a **matriarch**.
- **Wildlife:** the generated worlds that can hold life (lush, ocean, arid, toxic and frozen) now have their species roaming the surface, at a level that fits the system.
- **Lairs: 3,060 of them.** Every landable world in those systems holds lairs: two on a planet, one on a moon. The story systems (Sol, Malana Prime, Sagittarius A\*, Steca Prime and Janira Proxima) keep their own content.
  - **Where:** when you land, a world's lairs stand 60–110 m from your ship. Each is a stone gate glowing in its world's colour, with a beacon you can see from far off. A message says how many are nearby and names the species. The marker points to the nearest lair you haven't cleared, and the beacon turns green once it's cleared.
  - **Levels:** from level 14 near Sol to level 85 on the far arms, and higher for a world's second lair.
  - **Inside:** one to three floors of rooms full of that species, and a **matriarch** guarding the way down. The **heart**, an arena where the boss waits, is at the bottom. There's a healing spring by the stairs on every floor, and progress is kept, so you can go straight down to a floor you've reached.
  - **Themes:** each lair is themed after its world: overgrown, drowned, sunken, molten, blighted, frozen or hollow, each with its own colours, light and fog. The names fit, e.g. *The Drowned Grottoes of Ithrak*.
- **3,060 bosses, all different.** Each has its own name and title (e.g. *Morskuna the Shrike*), a giant, glowing body of its species, and lines for its intro, both phases and its death. No two have the same fight. Each one gets:
  - **Four core attacks** from thirteen, always with at least one melee attack, with their own sizes, damage, timing and counts.
  - **Its own rhythm:** a fixed order of five to seven attacks that it repeats.
  - **Phase two (66%):** one or two new attacks join the rotation, it speeds up, and it calls its young.
  - **Phase three (33%):** its signature attack joins, and it gets faster still.
  - **The attacks:**
    - *Slam*: a red ring in front of it.
    - *Nova*: jump it or get clear.
    - *Leap* onto you.
    - *Charge* along a marked line.
    - *Volley*: fans of bolts.
    - *Spiral*: arms of bolts that turn.
    - *Falling stars*: circles around you.
    - *Pools*: lingering puddles that hurt while you stand in them.
    - *Sweep*: a rotating beam.
    - *Eruptions*: lines of blasts going out in a plus or a star.
    - *Brood*: it summons runners.
    - *Vortex*: it pulls you in, then a nova.
    - *Blink*: it vanishes and comes down behind you.
  - The boss bar shows its level, its phase and what's coming next ("Next: Charge · step off the line").
  - **Wipe and retry:** if you fall, the boss is back on its perch at full health and its brood is gone.
  - **Beaten:** XP (260 + 18 per level), med kits, warp cells, frost crystals and metal or obsidian. The beacon turns green. You can go back in to grind the brood.
- **The galaxy map** lists each system's native species, how many lairs it has, their level range and how many you've cleared.
- **Saves:** cleared floors are kept per lair in `lairs` on your wanderer (`{ "<lair id>": highest floor cleared }`, and floors + 1 means the boss is dead). A save made inside a lair loads back onto the same floor.

### Lairs on the story worlds (optional, Chapters III–V)
- **20 optional lairs** on the story's own worlds, one each, playable from Chapter III to Chapter V. None of them is needed for the story.
  - **Sol:** Mercury, Venus, the Moon, Mars (separate from Olympus Mons), Phobos, Ceres, Io, Europa, Ganymede, Callisto, Enceladus, Titan, Triton, Pluto and Eris.
  - **Beyond Sol:** Malana, Carax, Aridaxx, Steca and Janira Prime.
- They range from level 16 (the Moon) to level 60 (Carax), with the same procedural bosses and themes as the rest of the galaxy. The galaxy now has 3,080 lairs.

### Chapter IV: five endgame dungeons and race armour
- **Five dungeons that open only in Chapter IV.** Each is marked with a large gold beacon near where you land, and a message names the dungeon, its boss and its armour.
- **Inside:** three floors of level 88 creatures, then a **level 90 boss** (14,000 health) on that boss's own model, at 1.45 × size. Draven is his own Chompy (bearded, not Sevirrus's model). The ghosts are pale and glowing, and float.
- **Each boss has a fixed fight:** its own attacks, its own rhythm, its own phase-three signature and its own lines.

| Where | Dungeon | Boss | Fight (core · phase 2 · signature) | Armour (level 90) | Who can wear it |
|---|---|---|---|---|---|
| Aridaxx | The Usurper's Crypt | Draven, Disciple of Sevirrus: a bearded Chompy of his own, in his master's black and red armour | slam, charge, blink, volley · his legion, nova · sweep | Armor of Lord Sevirrus: 62% off every hit, +85 health | Chompy |
| Eris | The Tomb of Lianna | Ghost of Lianna Erisconos | blink, spiral, falling stars, pools · eruptions, vortex · spiral | Armor of Lianna Erisconos: 60%, +100 | Erisian |
| Malana | The Halls of Grekicus | Grekicus I | slam, leap, nova, charge · brood, falling stars · eruptions | Armor of Grekicus I: 60%, +105 | Grek |
| Janira Prime | The Founder's Vault | Ghost of Shakhak Chompjak | charge, slam, volley, leap · nova, sweep · falling stars | Armor of Shakhak Chompjak: 58%, +115 | Chompy |
| Earth | The Last Marshal's Bunker | Field Marshal Konrad Hale (Third World War) | volley, artillery, charge, gas pools · reinforcements, minefield · minigun spiral | Armor of Field Marshal Hale: 60%, +100 | Human |

- **The armour is locked to one race.** A Chompy can't wear an Erisian's set, and so on, and each set also needs level 90. You always get the set when you beat its boss. If you can't wear it yet, it waits in your bag and goes on as soon as you can.
- If you own two sets you can wear (a Chompy with both Chompy sets), the one later in the armour list (Sevirrus's) is the one you wear.
- These sets are the best armour in the game. They show on your suit in their own colours.
- The Earth dungeon's gate stands near wherever you land on Earth.

### Mobile: lairs and dungeons on phones
- **The boss bar on phones:** held upright, it sits under the companions button, clear of the objectives, the minimap and the side hotbar. Held sideways, it sits low in the middle, between the joystick and the buttons. Long boss names stay on one line and end in "…", and the level, phase and next attack are smaller.
- **The right button label:** the action button now reads **ENTER** at a lair's gate (and at Olympus Mons's door), **GO** at the stairs and **DRINK** at the healing spring. Before, it said "Pick up · …" and **TAKE**.
- **Lair names before you choose:** using a lair's gate shows its name, level and species on a card above the choice. The choice box has no title of its own, so on a phone you couldn't see which lair it was.

### Nostrapedia: Disciples of Sevirrus
- A new lore event, **Disciples of Sevirrus** (1800 AD to the present), comes after *Sevirrus' Redemption*. It's about the outlawed order that follows the usurper Sevirrus was, not the emperor he became:
  - The last of his guard carry his black plate out of burning Alphinos in 1800.
  - They wait 26 years for him, then see him come out of prison as Hak Chompjak, break the Cult of Zark and ask forgiveness. To them, that is the real betrayal.
  - They swear Hak will never wear the Usurper's armour again, and build the Usurper's Crypt around it beneath Aridaxx.
  - Their master today is Draven.
- **On the stage:** Lord Sevirrus, with Draven beside him from Chapter IV.
- **What you can see when:** Draven's name and the crypt are blacked out until Chapter IV. Once you've beaten Draven, a last paragraph tells of his death and the wanderer who walked out carrying the Armor of Lord Sevirrus.

## Equipment, ores and the furnace (every chapter)
- **Equipment slots:** armour now goes on and comes off piece by piece in four slots: **Head, Chest, Legs and Feet**. You can mix pieces from different sets.
  - **Inventory → Equipment** shows what you're wearing, your total protection and bonus health. Each slot has a **Take off** button, and each piece in your bag has **Put on**, which is greyed out with the reason if you can't wear it.
  - **New pieces go on by themselves** if their slot is free or they're better than what's there. A single piece never pulls off a suit you're wearing.
  - **Suits:** the old whole sets (scrap, Frostguard, obsidian, Nostra exo-armour and the five Chapter IV race sets) are **suits**, and a suit fills all four slots. Putting a piece on takes the suit off, and putting a suit on takes the pieces off.
  - Protection from everything you wear adds up, to a maximum of 85% off every hit.
  - **Older saves** put on the suit you were already wearing, so nothing changes until you choose.
  - Each piece shows on your suit: a helmet (a band above the brow, cheek guards, a cap and a crest), a chestplate front and back with shoulder plates, leggings (plates all round the thigh, knee cops) and boots (greaves and armoured toes). Suits look as they did.
  - **Fix:** armour now shows at the right size on Chompy, Erisian and Grek wanderers. Their arm and leg plates used to shrink to almost nothing inside their models, and that included the old suits' shoulder and shin plates.
- **Five new armour sets** with four pieces each: helmet, chestplate, leggings and boots. The ingots each piece costs follow the classic 5 / 8 / 7 / 4.

| Set | Made from | Full set | Notes |
|---|---|---|---|
| Padded | cloth | 10% · +8 health | early, before any ore |
| Copper | copper ingots | 20% · +14 | |
| Iron | iron ingots | 32% · +24 | |
| Gold | gold ingots | 26% · +45 | less protection, much more health |
| Titanium | titanium ingots | 46% · +60 | needs a crafting table |

- **The hotbar:** under **Gear · hotbar** in the inventory, every tool, weapon, food and placeable has **Put on** and **Take off** for the hotbar, and shows which slot it's in.
- **The Craft list** has filters: All, Tools, Armour, Food · med, Build and Materials.
- **Ores:** new veins appear on every rocky world. Each is a dark boulder shot through with the ore's colour.

| Vein | Gives | You need |
|---|---|---|
| Coal seam | coal (furnace fuel) | bare hands |
| Copper vein | copper ore | bare hands |
| Iron vein | iron ore | an ice pick |
| Gold vein | gold ore | an ice pick |
| Titanium vein | titanium ore | an obsidian pickaxe |

  - **Where:** lush worlds have the most coal, volcanic worlds the most gold, and barren and icy worlds the most titanium. Antarctica has coal, copper and iron in its rock too.
  - The ores, ingots and alien meat sell to traders.
- **The furnace** (build menu → Structures; 8 stone and 2 scrap). Walk up and press E (**SMELT**).
  - **Fuel:** a lump of coal smelts 8 things and a piece of wood smelts 2.
  - **Smelting:** copper, iron, gold and titanium ore into ingots (4–7 seconds each), and 3 scrap into a metal plate (6 seconds, no crafting table needed).
  - **Cooking:** raw meat into roast meat, alien meat into a **Seared alien steak** (restores 45 health), and blubber into a seal ration.
  - **How it works:** queue one, or **All** that you have. The furnace works through the queue one item at a time while it has fuel, and **keeps going while you're away**, so come back and **Collect all**. You can cancel a queued job for its ingredients back. It glows while it burns.
- **Alien meat:** the native species of the generated worlds now drop alien meat. Matriarchs and bulwarks drop two.
- **Titanium pickaxe:** upgrades the obsidian pickaxe (3 titanium ingots and 2 wood, at a crafting table). It does four times the mining and melee damage.
- **Saves:** what you're wearing is kept in `inv.eq` (`head`, `chest`, `legs`, `feet`, or `suit`). Each furnace keeps its fuel, queue and finished items with what you've built.

## Residents: their gear and their guilds
- **Residents craft armour too.** As they level, they forge the same sets you can, a piece at a time, in their own order, over what they had before:
  - **Padded** from level 8, **Copper** from 16, **Iron** from 28, **Gold** from 44 (about half of them prefer iron), and **Titanium** from 60.
  - **At level 90** they wear their own race's endgame suit: Field Marshal Hale's (Human), Lianna's (Erisian), Grekicus I's (Grek), or Shakhak's or Sevirrus's (Chompy; the villains wear Sevirrus's).
  - They wear it on their own bodies, piece by piece, and tell the zone chat when they finish one ("just forged my iron chestplate!").
  - Now and then one stops to work at the forge, hammering with sparks flying ("smelting some iron ingot", "hammering out a new helmet").
  - "What are you up to?" in their talk menu shows their gear and protection.
  - **Fix:** residents no longer appear wearing a copy of your armour. Their bodies are copied from your model, and your armour used to come along with it.
- **Guilds.** Residents band together in guilds with other residents, from level 6.
  - Every guild has a name, a tag (e.g. *The Iron Covenant [IC]*), a leader and up to 30 members. There can be about one guild per 12 residents (around 42 with 500).
  - Built for a big world: guild activity works through 60 residents at a time, with at most 6 joins, 1 new guild, 2 departures and 2 dungeon runs per update, so the chat never floods. Guild lookups, resident lookups and base collisions are indexed, and only the 40 nearest bases are built as 3D models (the rest stay solid).
  - A guild takes the alignment of its founder. Heroes and villains never share a guild, but neutrals can join either.
  - Members come and go, a guild passes to a new leader when the old one leaves, and an empty guild disbands.
  - Joins, departures and new guilds appear in the zone chat with a ⚑, and members' names carry their guild tag there.
- **Invites.** A resident in a guild may walk over and ask you to join, with three answers:
  - **Join** the guild.
  - **Not right now:** that guild won't ask again for 20 minutes.
  - **Stop asking me:** this turns guild invites off.
  - A guild only asks if it has room and would take someone of your alignment. Invites are a per-wanderer option and can be turned back on in **Pause → Guilds**.
- **In their talk menu:** *About <guild>…*, *Ask to join <guild>* (they may turn you down over your alignment, or because they're full), and, if you lead or belong to a guild, *Invite them to <your guild>* (they may prefer to stay solo for now).
- **Pause → Guilds** (once you have residents):
  - The invites toggle.
  - Your guild with its members, and **Leave the guild**.
  - **Found a guild** of your own, which residents can then be invited to.
  - Every other guild, with members' levels, alignment and gear, and **Join** where they'd have you.
  - The recent guild news.
- **Guildmates:** residents in your guild greet you with the guild tag when they arrive, hand you gifts more often (villains in your guild too), and never grab deposits near you.
- **Saves:** guilds are saved with the slot (`resGuild`). Your guild and your invite setting are saved on your wanderer (`guild`, `guildInv`).

### Tested on phones
- Upright and sideways (iPhone size), with no errors: the inventory with its Equipment slots and craft filters, the furnace, the Guilds panel, and a resident's guild invite all fit the screen and scroll.

## Dungeon runs and guild wars
- **Residents go dungeon exploring.**
  - **With you:** residents near you fight hostile creatures, including lair creatures and **lair bosses**, running in and trading blows ("BOSS! everyone on it"). Heroes are the keenest, villains the least. They follow you into lairs as they follow you anywhere.
  - **While you're away:** a resident of level 14 or more sometimes runs a lair on the world they're on (or one at their level), taking up to three guildmates of a similar level. Whether they clear it depends on their level against the lair's and how many of them go.
  - Runs are announced in the zone chat with ⚔ ("[VW] Drax and Korr cleared The Rooted Thicket of Ryrognor · Ryrognor is dead"), or they wipe.
  - **Where it shows:** their talk menu ("Lairs cleared: 5"), the Guilds panel (every member's count, and a **Dungeon runs** list), and the galaxy map ("residents cleared 2" beside a system's lairs).
- **Your companions go dungeon exploring.** There's a new order, **9 · Explore a dungeon · clear a lair here**, in the companion menu. It shows on worlds with a lair, from Chapter III.
  - The selected companion (or **Everyone**) heads into the nearest lair you haven't cleared (or a cleared one, for the loot) and leaves your party while they're gone.
  - **How long:** about 1–4 minutes depending on the lair. More companions are faster, and more companions and higher levels give a better chance.
  - **If they win:** they come back with XP for you (half for a lair you'd already cleared), med kits, crystals, metal or obsidian, ore, alien meat and sometimes a warp cell. The lair counts as cleared.
  - **If they lose:** they come back empty-handed and tell you the boss was too strong.
  - The Chapter IV dungeons are yours alone: companions won't take them.
  - **Saves:** kept in `dungeon` on your wanderer, so a run carries on through a save and finishes when you're next playing.
- **Guild wars.** When two residents from different guilds come to blows, **their guilds go to war**. A fight can also break out when a hero and a villain from rival guilds argue.
  - **The brawl:** every member of both guilds who's around piles in, paired off against each other, and anyone left over runs in to back up their guildmate ("GUILD FIGHT", "nobody touches my guild"). A "Guild war" banner shows the two tags.
  - **During the war:** members of the two guilds fight whenever they meet. Skirmishes play out while you're away, weighted by the guilds' levels, and after 30 minutes the guild that won more of them wins the war (or it's a draw). All of it goes in the zone chat.
  - **The Guilds panel** shows each war with its score and time left, and a **Broker peace** button (a small good deed).
  - **Saves:** wars are saved with the guilds (`resGuild.wars`, and runs in `resGuild.dun`).

## Mobile pass (every screen, four phone sizes, both ways up)
I checked every major screen and mode on four phone sizes, upright and sideways: a small iPhone (375 × 667), a small Android (360 × 740), a standard iPhone (390 × 844) and a large Android (412 × 915).
- **What was covered:**
  - **Menus:** the main menu, Wanderers, Settings, Mission brief, Save / Load, character creation (all three tabs), the Nostrapedia (tabs and an entry), and Custom creations (all four tabs and the species, planet and adventure editors).
  - **On a planet:** the HUD, the companion menu, pause, inventory, build menu, trader, teleporter, map, dialogue and choices, Alignment, Side quests, Diplomacy, Resident empires, Guilds, the furnace and a lair gate.
  - **Space:** flight, pause, the galaxy map and a system's panel.
  - **Your ship:** walking the decks.
- **How:** an automatic check looked for controls you can't reach (off the screen, or covered by another control), text too small to read and sideways page scrolling, and I looked over the screenshots by eye.
- **Fixed:**
  - **Space, paused:** the flight controls (FIRE, THRUST, PULSE, BRAKE, the stick) and readouts were drawn on top of the pause menu and covered its buttons. They're hidden while you're paused.
  - **Companion menu (upright phones):** with two or more companions it ran down over the action buttons, and ORDER, BUILD, BLOCK, SPRINT and DODGE sat on top of it. It's now a panel of its own above the controls, with the companions in one row and the orders two to a row, so all of them fit without scrolling.
  - **Action button vs hotbar (upright phones):** the ORDER / TAKE / ENTER button sat on top of hotbar slots 5 and 6. It's now just left of the hotbar column.
  - **Galaxy map (upright phones):** the title's second line ran under the Diplomacy, Residents and Empires buttons, which now sit below it.
  - **Galaxy map's system panel (phones):** the warp button and its explanation covered most of the panel and you could see the text through them. The footer is now compact and solid, and upright the panel is taller.
  - **Map:** the place name ran under the Close button.
  - **Space (upright):** the target's name and distance ran under the DECKS button.
  - **Sideways on small phones:**
    - The pause menu's bottom row (Options, Main menu) and the inventory's Close button were off the screen. The pause menu, inventory and furnace now fit, or scroll.
    - The residents' chat printed over your objectives and health bars. It now sits below the companion button.
    - The space readout now stays clear of the GALAXY MAP button.
    - "Drag to rotate" no longer overlaps the character-creation heading.
  - **Nostrapedia and Custom creations, sideways:** the characters and creations stood hidden behind the text panel, because a sideways phone was being framed as if it were upright. They now stand beside the panel.
  - **Inventory on phones:** new jump buttons (Equipment · Resources · Gear · Craft) take you straight to each section of the long single column.
  - **Bigger touch targets:** the furnace's fuel buttons, the craft filters and the inventory's buttons are at least 34 px tall.
  - **Readable text:** the minimap's distance and weather lines went up from 6–6.5 px to 7.5–8 px.
  - **Long boss names:** upright, they wrap onto two lines instead of being cut short.
  - **Very short upright phones:** the small logo on the main menu steps aside to leave room.
- **Not covered:** this was done in a desktop browser emulating each phone, not on real devices. Touch feel, frame rate, battery and memory on a real phone, and the Chapter I–II story scenes (they need their own saves), weren't checked.

### Olympus Mons, made easier
- Creatures are **level 5–14** (were 10–30), with about a quarter less health on the first floor, much slower growth up the mountain, and roughly **half the damage**.
- **Wardens** have about half the health they did and hit only a little harder than their floor.
- **Fewer creatures:** fewer rooms hold anything, packs are smaller, and fresh ones trickle back about every minute (was every half minute), with fewer alive at once.
- **Khazglar:** 5,000 health (was 9,000) and 55% of his old damage. His ward without Orion and Nico now lets half of each blow through (was a quarter).
- **Khalmar:** level 22, 6,500 health (was 11,000) and 70% of the old damage.
- The **healing spring** refills in 15 seconds (was 40).

## The Taredesibans
- A people of their own from the Republic of Timpur. They started out as residents only; **they're now a playable race too** (see *The Taredesibans, playable*).
- **Their look:** tall (about 1.98 m), smooth pale-blue skin, a tall cranium with swept-back pointed ears, a short dark beard, and dark indigo armour engraved with curves, with glowing teal inlays (a V across the chest, a gem at the heart, lines down the gauntlets and greaves), violet lines on the thighs and spine, three flared plates on each shoulder, and a sheer teal cape.
- **The model** is fully rigged (the same 18-bone skeleton as the other rigged characters), so they walk, wave, dance, mine and spar like every other resident. It's built by `nightmare/tools/build_taredesiban.py` (`python3 build_taredesiban.py out.glb`) and lives in `data/taredGlb.js` (the GLB is also in `assets/models/characters/taredesiban.glb`). It only loads when a Taredesiban is around.
- **Making one:** in the personality panel, when you **send a wanderer into the world** or **edit a resident**, pick **Their people: Taredesiban** (or keep the species they were made as). Changing it on an existing resident takes effect the next time they turn up.
- They keep their own armour (crafted armour isn't put on over it), and their talk menu and the resident list say *Taredesiban*.

## The Republic of Timpur
- A faction at the **far edge of the galaxy**: the tip of the outer spiral arm beyond Janira Proxima, on the opposite side of the galaxy from Sol (38 systems).
- **A puppet of the Chompy Empire:** it elects its own senate and First Consul, but Aridaxx decides its wars and treaties.
- Its capital is **Timpur** (the outermost of its systems), with its capital world **Timpur Prime**.
- On the galaxy map its space is washed in teal, and its systems and worlds read *The Republic of Timpur · puppet of the Chompy Empire*. Its traders are Chompy traders.
- Resident empires never expand into it (it isn't unclaimed).

## Phones and tablets (today's additions)
- **Hawthorne on Mars:** on a phone the widescreen bars are thinner (thinner still held upright) and sit under the game's controls, so **Skip** is always visible (this also fixes Skip being hidden behind the bottom bar on computers). Held upright, the camera uses a wider lens so Hawthorne and his ship stay in frame. Phones get a lighter scene: a smaller army (4 ranks of 7 instead of 6 of 9, built a few at a time, without shadows), less dust, fewer rocks, a simpler ground and smaller shadows.
- **Main menu:** held upright, Khazglar and Nyrexia (the outermost of your crew) step in closer so they stay on screen.
- **Residents:** phones build the 16 nearest resident bases as 3D models (40 on computers); Taredesibans are drawn without shadows like every other resident on a phone.
- **Nyrexia, Khalmar and the new panels** use the game's existing touch prompts (*TALK*) and the panels' own wrap-around buttons, so they work by tap.

## Diplomacy: the Republic of Timpur and the resident empires
- **The Republic of Timpur is a diplomacy faction** (Chapters III–V), like the story's factions: led by *the First Consul, answering to Aridaxx*, teal, with its 38 worlds and its capital Timpur Prime (+25 war score when occupied). You can lend it companions, and declare any casus belli on it (Annihilation, Subjugation, Vassalisation, Tribute; Restoration afterwards). Its fleet is the **Timpur Republic Guard**. It's a separate faction from the Chompy Empire: a war on one isn't a war on the other.
- **Resident empires in the Factions tab:** a *Resident empires* card (how many stand, or that founding is off, with **Open Resident empires**), then a card per empire: its ruler (level and alignment), its worlds, whether it's a puppet, a tributary or a resistance, who it's at war with, which of your companions serve it, and **Demand they disband** (tap twice).
- **Offer companions to resident empires:** in the Crew tab, the *Offer to a faction…* list has the story factions and, below them, every resident empire. A companion serving a resident empire:
  - leaves your crew and fights in its wars: each one adds a lot to its war strength (+10 power, about as much as two and a half worlds), so they swing who wins.
  - shows up on its card in Diplomacy and on its row in the Resident empires panel (*serving them: …*), and the empire's log notes their arrival.
  - comes home when you call them back, or by themselves if the empire is annihilated or disbanded.

## Faction leaders: fight them in their halls (Chapters III–V)
- **At war with a faction?** Land on the world where its leader holds court and a **hall** stands near your ship (gold beacon, *Enter · The Hall of …*). Inside is a lair arena with the leader on the throne. **Beat them and the war is won** (100 war score); then settle it in Diplomacy as usual. Each war has its own hall, so a new war means a new fight. Diplomacy's war card says who waits and where. Fall, and the fight starts again from the top, as in any lair.
- **The leaders** (level · health · where · theme):

| Leader | Level | Health | Where | Theme |
|---|---|---|---|---|
| Emperor Hak Chompjak V | 95 | 26,200 | Aridaxx | *The Descendant of Shakhak* |
| Archamus (Order of Archamus, Chapter III) | 100 | 30,000 | Archiostal | *The Prime Good* while hooded; at phase two **he unmasks** (his unhooded model) and *The Light Egg* begins |
| Am-Grek (Grek Empire) | 85 | 17,000 | Carax in Chapter III (alone); Archiostal in IV–V | *Wonders of Laniakea (Combat)*, for now |
| Archamus, unmasked (Grek co-leader, IV–V) | 100 | 30,000 | Archiostal, straight after Am-Grek falls | *The Light Egg* |
| Vishara Erisconos | 80 | 14,800 | Eris | *The Child of Eris* |
| Alexia Erisconos (Chapter III, once she's taken the throne) | 80 | 14,800 | Eris | combat music |
| President Darius Ancin | 75 | 11,000 | Earth | *The Guardian of Humanity* |
| Taredesiba VI, First Consul of Timpur | 90 | 22,400 | Timpur Prime | combat music |
| Lord Zark (Catharsis, Chapter III) | 100 | 30,000 | the Catharsis's capital world | *The Prime Evil* |
| A companion you put on a puppet's throne | their own level | | the puppet's capital | *The Wrong Enemy* |

- Hak is far tougher than Draven (level 90, 14,000 health). Each leader has their own moves, words for the start, phase two, phase three and their defeat, and their own model (Taredesiba VI is a Taredesiban), a little larger than life. Leaders **yield**, they don't die.
- **Resident empire rulers:** each resident empire's card in Diplomacy has **Challenge <ruler> (lv …)**. Use it on any world's surface: you face the ruler (at their level, as their species or a Taredesiban) to *The Wrong Enemy*. Win and their empire falls: its worlds are unclaimed again.
- **Your own companions in an enemy fleet:** when a companion you lent to a faction you're at war with comes at you in space, *The Wrong Enemy* plays until they're shot down.
- **Not yet:** the **Final Boss theme** (`data/thFinal.js`) is stored for Lord Zark's Chapter IV story battle (level 60, on Carax), which isn't built yet. Hawthorne (Terra Imperia) has no hall.
- Files: themes in `data/thHak.js`, `thPrimeGood.js`, `thEris.js`, `thDarius.js`, `thLightEgg.js`, `thWrong.js`, `thPrimeEvil.js`, `thFinal.js` (originals in `assets/audio/leaders_themes`); Archamus unhooded in `data/prArchamusU.js` (`assets/models/primes/archamus_unhooded.glb`). They load only when needed.

## Croxian, without his helmet
- **As your companion**, Croxian Mascar no longer wears his helmet. Under it he has his father's face (Orion's, without the beard or the cybernetic eye) and Orion's short brushed hair, cut shorter and **black**. He keeps his armour, collar, cloak and scythe.
- This is the companion's model only (`data/cpCroxianU.js`, also `assets/models/companions/croxian_unhelmeted.glb`): wherever your companion Croxian appears (your crew, his Nostrapedia companion page). The story's Croxian (Chapters I and II, the nightmare, Terra Imperia's general) keeps his helmet.
- Built from the two original models by `nightmare/tools/croxian_unhelmet.py` (`python3 croxian_unhelmet.py data/cpCroxian.js data/cpOrion.js out.glb`).
- **His height:** your companion Croxian now stands **1.85 m, the same as his father Orion**. He used to come out at about 1.34 m: the game sized characters by everything in their model, and his scythe reaches far above his head, so the scythe was being fitted to his height (and pulled him off-centre). A first fix missed most of the scythe's parts (the loader spells their names with underscores), so he still came out short; now the whole scythe is left out of the measurement. Carried weapons no longer count toward anyone's height, in the game and in the Nostrapedia; Croxian was the only character affected. (The story's Croxian in Chapters I and II is unchanged.)
- **Nostrapedia too:** Croxian's entry in the Companions section of the Nostrapedia now shows him at 1.85 m, beside Orion at the same height (it sized him by his scythe as well).

## Javek, and meeting Chapter III's people

- **Javek** joins the Nostrapedia twice: under **Companions** and under **Ancient Figures**. Both files stay **[Redacted] until Chapter IV**, when he appears. He's the last leader of the Grob Robotic Collective, the one Shakhak Chompjak beat at Steca, written to fit the lore already in the Nostrapedia (Shakhak, Lianna, Obsidnia).
- **His model** (`data/cpJavek.js`, `assets/models/companions/javek.glb`) is your rigged Javek with the **red optical sensor and the smoked lens taken out** (and their glints). **Green eyes** now sit in both goggle rings: a white eyeball, a glowing green iris and a dark pupil, skinned to his head bone so they move with him. Built by `nightmare/tools/javek_green_eyes.py`.
- **Chapter III's people are classified until you meet them.** Reaching Chapter III no longer opens their files on its own. Each file reads *"Unlocks in Chapter III, when you meet them"* until you do:
  - **Terra Imperia:** Hawthorne opens at the trial, in the Human nightmare or after his Mars speech. Alexia opens in the Erisian vision or at the Citadel. James, Malia and Croxian open where the story put you face to face with them.
  - **Companions:** Charon and Kizna open once you land on Charon. Nyrexia opens when you speak to her in the Citadel. Croxian, Malia and James open as above.
  - **The four leaders** open when you meet them (a dream, the story, the Citadel for Vishara) or face them in their hall. Your own race's leader still opens after Chapter I's first night.
  - Once you're past Chapter III, everyone from it is open, apart from leaders you have never met or fought.
- **Green eyes in both files:** the Ancient Figures Javek uses the same green-eyed model as the companion. Nothing in the game uses the red optic.
- **Javek the fugitive (companion):** the companion Javek wears **Hak Chompjak's style of glasses** (taken from Hak's own model: round lenses, navy frames, a V bridge, a glint; the blue tint is lighter so his green eyes show through) over a matching pair of green eyes, a **black hood** (open at the face, his long ears out through the sides) and a **black cape** to the backs of his knees. The hood is skinned to his head; the cape follows his chest, spine and hips as he walks. The goggles, their bolts and strap are gone. Model: `data/cpJavekC.js` / `assets/models/companions/javek_fugitive.glb`, built by `nightmare/tools/javek_fugitive.py` from the green-eyed model and `data/leader_chompy.js` (for Hak's glasses). The **Ancient Figures** Javek keeps his goggles with green eyes.
- **2014:** both files now say Javek came face to face with **Director Josiah Richards**, a British civil servant in the Cabinet Office, over a set of schematics. That's this world's Josiah Richards, the great-grandfather of Josiah Williams II, not the Prime Secretary.


## Phones

- **Lighter start-up:** Javek's two models and the helmetless Croxian (about 9 MB together) no longer download when the game starts. Each one loads the first time it's actually shown: in the Nostrapedia, as a companion, or as an Adventure hero.
- **Classified labels fit:** on a phone, the "when you meet them" labels shorten to *Ch. III · once met* / *Ch. III · meet or fight them*, and every Nostrapedia label wraps instead of widening the list.

## Javek's family

- **Javek's Ancient Figures file** now gives his birth (7,000,000,000 BC) and his family: his mother **Marissa** (deceased), his father **Jaximus, the Destroyer of Haeca** (deceased) and his grandfather **Roximus, the Builder of Haeca** (deceased). It also says he met **Maraxos II** as a child, rose to be his trusted royal chancellor, and then overthrew him.
- **Jaximus has his own Ancient Figures file**, redacted until Chapter IV like Javek's. He was a subordinate of the Xyperion Communist Grob Republic who destroyed the Haecan Republic by causing a nuclear winter, and was killed by Maragroxis VIII. The file also covers his father Roximus, the Builder of Haeca, killed by Maragroxis VII. Jaximus is shown with **red skin, like Roximus**, and a dark red coat over his torso instead of Javek's navy one: it's Javek's model recoloured in the game, so there's nothing extra to download.


## Chapter III: Charon, James Brown's revival, and the Pontifex Maximus

- **Charon and Kizna.** When you land on Charon, the two robots are waiting by your ship. Talk to them: they can't leave yet (the moon's reactor needs them until the next alignment) and **they'll join you later**. Their Nostrapedia files open when you meet them.
- **The cutscene.** Straight after, a dark, cold scene (its own stage, letterboxed, skippable): off the Antarctic coast, Hawthorne's gunship hangs over the black water with searchlights on the waves. His men winch **James Brown's frozen body** out of the sea, where the wanderer pushed him off the pier and he died of hypothermia. Hawthorne lays him on a steel slab, has his chest opened, and burns him back to life with a **Terra Imperia reactor heart**. James rises in the Pontifex Maximus's armour. Hawthorne's lines use the cyan nightmare subtitle style and James's the crimson one. There's no voice yet: send recordings and I'll wire them in.
- **The Antarctic station.** New main quest: *Defeat James Brown at the Antarctic station.* Fly to Earth (gold marker) and land anywhere on Antarctica. The old research station is a Terra Imperia stronghold now, with barricades, crimson banners, red floodlights, guards at the door and a crimson beacon. Go in to fight **James Brown, Pontifex Maximus** (level: yours + 2, at least 22). Beat him and choose:
  - **Spare him:** he joins your crew as James Brown of Terra Imperia.
  - **Kill him:** he's gone for good. He never joins you, and he disappears from the Nostrapedia's Companions section.
  - Either way, the title of Pontifex is free.
- **The Pontifex Maximus (works like Warframe's Kuva Liches).** From then on, whenever you land anywhere in Sol in Chapter III there's a chance a **Terra Imperia patrol** has landed nearby (crimson beacon). Beat its leader, a male soldier, then:
  - **Anoint him:** he rises as a Pontifex Maximus and **hunts you across Sol**. On later landings he may find you (a beacon in his armour's colour). Beat him again and **take him into your crew**, or let him go and he keeps hunting.
  - **Finish him:** he dies.
- **As many as you like.** In **Diplomacy → Crew → Pontifex Maximus**, each one you've won has:
  - **rename**;
  - **armour colour**: ten swatches or any colour you pick. The plates change colour; the crimson trim, reactor heart and visor stay Terra Imperia's;
  - **bring aboard / leave on the Nostra**;
  - **make him a resident**: he lives in the world for good, in his armour and colour.

  They level with you, take the same five orders as the rest of your crew, and can be lent to other factions like any companion. Hunters still on your trail are listed there too.
- **Nostrapedia:** a new **Pontifex Maximus** companion entry, open once James's fate is decided.
- **Phones:** the model (`data/cpPontifex.js`, 1.7 MB) only downloads the first time it's needed. Patrols are two soldiers instead of three. The cutscene uses a lighter sea, fewer floes, less snow and fewer soldiers. The Diplomacy controls wrap, and the colour swatches are thumb-sized.

### Sisters of Hawthorne, hunters and alignment

- **Sisters of Hawthorne.** Patrol leaders can be men or women. Anoint a woman and she rises as a **Sister of Hawthorne**: the same armour cut slimmer, the great horns off the helm, ivory by default. She hunts you and joins you exactly like a Pontifex. Rename her, recolour her, bring her aboard, or make her a resident (it takes a resident slot).
- **One of each at a time.** One Pontifex and one Sister can hunt you at once. While a slot is taken, a beaten soldier of that sex can't be anointed.
- **They hunt you in space too.** In Sol, a hunter can join any attack on your ship (a bigger fighter in their armour colour). Shoot them down and they eject and escape, and you still have to beat them on the ground.
- **Every time they kill you they get much stronger.** On the ground or in space, each kill adds about 8 levels plus 12% of their current level (lv 20 → 30 → 42 → 55…), capped at **lv 100**. They then leave you for dead. Kill them early: when you beat one you can **take them into your crew**, **kill them for good**, or **let them go**.
- **Their own alignments.** Each has their own alignment chart (a Pontifex starts Lawful Evil, a Sister Neutral Evil), shown in the Alignment screen and in Diplomacy → Crew.
  - Evil acts please them, raise influence and pull them further.
  - Good acts cost influence and only sway them slowly. The more they trust you, the more they listen.
- **After Terra Imperia.** Terra Imperia is gone by 2127, and the Catharsis is the threat in Chapter IV, so patrols only come in Chapter III. But a Pontifex or Sister who is a resident and **rules a resident empire** keeps a guard of their own. Challenge them from Diplomacy and beat them, and you can anoint one of their guard, a man or a woman, if that slot is free. That's how you keep making them in later chapters.

### The revival, as horror
- **The reconstruction is now a horror sequence.** James wakes on the slab mid-operation, **screaming**, strapped down. He bucks against the restraints while Hawthorne's men pin his arms. Drills come down into his chest with sparks flying and steam rising off his frozen body, and something dark spreads across the slab. The operating light flickers, a red strobe pulses, black frames cut in, and the picture warps and shakes like handheld footage while he screams. Then a hard cut to **silence**: black, then nothing but his new heartbeat, before he rises in the armour with its lights stuttering on.
- **New lines:**
  - Hawthorne: *"Hold him down. HOLD HIM!"* and *"Pain means the heart has taken. Bolt the armour on. Every plate. Into the bone."*
  - James: *"STOP— please— it's inside me— I can feel it— STOP—"*
- **Synthesised screams for now:** a distorted, voice-like synth, with new drill and searing sounds. Send recordings and I'll swap them in.
- **Patrols, hunters and anointing** (on the ground and in space) still only begin once James is defeated, whether you spare him or kill him.
- **Voiced:**
  - Charon and Kizna's talk uses **CH3CHARON1–5** (`data/chnVoices.js`), one per line.
  - The revival cutscene uses **CH3HAWTHORNE1–13** (`data/jrvVoices.js`), every spoken line in order, Hawthorne's and James's: 1–5 Hawthorne, 6 James's scream, 7 *"Hold him down"*, 8 James *"STOP— please…"*, 9 *"Pain means the heart has taken…"*, 10 James's scream, 11 *"There. Breathe, James…"*, 12 James *"…Grand… Imperarch."*, 13 the final order.
  - The synthesised scream now only plays if the voices fail to load. Both packs download only when they're needed.
- **Croxian Mascar and Malia de Toro** stand at Hawthorne's side through the revival: Croxian helmeted with his scythe, as Terra Imperia's soldier, and Malia in her armour. Hawthorne never names them or speaks to them. When James wakes screaming, **they're the ones who step in and pin him to the slab** (Croxian on the left, Malia on the right). They let go when the heart takes, and return to Hawthorne's side. His soldiers keep further back.

### Fix: twitching arms
- Humans carrying a rifle or pistols (Peter Chambers, soldiers, armed residents and townsfolk) kept twitching their supporting arm. The game decided which way that arm swings in by comparing the two arms' positions **in the world**, so whenever someone faced sideways the arms were almost level and the answer flipped every frame. It now compares them in the character's own space and remembers the result, so the arm holds steady whichever way they face.

### James Brown's scythe
- **James now carries the Pontifex scythe** (the crescent polearm with its crimson reactor channel) in his right hand, everywhere his Terra Imperia armour appears: the revival cutscene, the Antarctic station fight, as your companion if you spare him, the Nostrapedia and Adventures. It was copied from the Pontifex model into his own (`data/cpJamesTI.js`, built by `nightmare/tools/james_scythe.py`). In the station fight he swings it instead of the sword he used to get.
- A weapon built into a model now never counts toward that character's height however they're loaded, so the scythe doesn't shrink him.
- **A realistic recovery:** James is no longer flung into the air. A recovery crane (a davit on the edge of the ice) lowers its cable, and a rescue litter is slid under him in the water. He's hoisted slowly out of the sea, face down, swaying and turning a little on the cable. The boom swings in over the ice and lowers him onto the slab; on the next shot he's on his back. The camera pulls wide to follow it.

### Back to Antarctica: the real station, your Chapter I camp, and a furious James
- **Fly to your Chapter I base.** From Chapter III, Chapter I's Antarctica (the research station and everything you built there) can be reached from the sky, like Ad-Nostra: fly to the **research station landmark** on the Antarctic plateau and LAND there. You can also pick **Fly to Antarctica** at your ship's helm when you're landed on Earth. The Nostra parks on the ice, your camp is as you left it, and taking off puts you back in Earth's sky over the station.
- **Trackers.** From Chapter III, a marker shows the station from space and while flying over Earth: **ANTARCTICA · YOUR BASE · CHAPTER I CAMP**, or in gold **ANTARCTICA · THE STATION · JAMES BROWN · MAIN QUEST** while that quest is on. The old gold marker on the Earth planet itself is gone.
- **James's stronghold is now the real station,** the same one where he first met you, not a copy on Earth's generated ground. While he holds it: crimson banners on the door, barricades, red floodlights, guards outside and a crimson beacon over the roof. The door is his: landing anywhere else on Earth just points you to the marker.
- **James is furious.** Through the door, before the fight:
  - *"I can hear you out there. I'd know those footsteps anywhere. I listened to them walk away down that pier while the water filled my lungs."*
  - *"Do you know what the cold does? It takes your fingers. Then your voice. Then you can't even scream. I screamed for you anyway. Every second, until I couldn't."*
  - *"Hawthorne cut me open and put a furnace where my heart used to be. It burns every time I think of you. So come in. Come in and let me show you what you made."*
  - If you walk away: *"Run, then. You're good at that."*
- **In the fight:**
  - *"You shoved me off that pier and walked away while I drowned. I'm going to rip you apart for every second of it."*
  - *"I FROZE in that water! I felt my own heart STOP! And you didn't even look back!"*
  - *"I'LL DRAG YOU DOWN INTO THE DARK WITH ME!"*
  - Beaten: *"Go on… finish it. You've killed me once already."*
  - Spared: *"Why…? I'd have gutted you. I'd have enjoyed it. …Fine. I owe you a life, wanderer. Don't make me regret paying it back."*

### Teleporting between your bases
- **From Chapter III on (and in Chapters IV and V), the teleporter network reaches all your bases,** not just the ones in the area you're standing in. Use any teleporter (yours, the station's, Orion's or Ad-Nostra's) and the list now lets you jump to:
  - **Chapter I's Antarctica**: the station teleporter and your camp's teleporters;
  - **Africa**: Orion's teleporter, Ad-Nostra's, and any you built there;
  - **every planet where you've built a teleporter**, in any star system.
  Destinations in another area are marked *across the network · the Nostra follows you*. You arrive by the teleporter, with your ship set down nearby and your crew with you. New London's teleporter still can't be reached this way.
- **Planet bases stay where you built them.** A teleporter built on a planet now remembers the ground it stands on, so teleporting back puts you, and the base, in the same place. Teleporters built before this update land on a fixed dry spot on that planet, with your base laid out around you.

### Mission brief, and the teleporter on phones
- **The Mission brief follows your chapter.** It used to show only the opening (2125, Antarctica) or the 2127 time skip, so Chapters II and III, and Chapter IV before the time skip, read like Chapter I, out of step with the year shown in the corner. It now has its own text for each part of the story:
  - Chapter I: Antarctica.
  - Chapter II: Africa, Orion and New London.
  - Chapter III: Hawthorne on Mars and the hunt for allies across Sol, with no spoilers past where you are.
  - Chapter IV after the time skip: the Catharsis.
  - Chapter V: Lord Zark and Carax.
- **The teleporter menu on phones:**
  - Thumb-sized Teleport buttons, and the name field fits the screen.
  - The list scrolls inside the menu without dragging the page.
  - With the phone on its side, the header shrinks so the list and Close both fit.
  - Planet bases are labelled simply, e.g. *Kepler-442 b · Your base*.


### Fix: the Mission brief on desktop
- **On desktop the Mission brief was one endless line** running off the screen. The title screen takes the class `sub` while a sub-menu is open, and that's also the name of the logo's subtitle style, which forbids wrapping, so every sub-menu inherited it. The subtitle style now applies only to the subtitle under the logo, so the brief wraps into the menu column as it does on phones. The Wanderers, Save / Load and Settings menus wrap again too.

### James Brown, voiced at the station
- **The Antarctic station fight is voiced** with **CH3JB1–8** and **CH3JBREFUSAL** (`data/jbfVoices.js`, sources in `assets/audio/james_ch3/`):
  - 1–3: the three lines through the door;
  - 4: the fight starts (*"You shoved me off that pier…"*);
  - 5: phase two (*"I FROZE in that water!…"*);
  - 6: phase three (*"I'LL DRAG YOU DOWN INTO THE DARK WITH ME!"*);
  - 7: beaten (*"Go on… finish it…"*);
  - 8: spared (*"Why…? I'd have gutted you…"*);
  - REFUSAL: walking away from the door (*"Run, then. You're good at that."*).
- His lines stay on screen until he's finished saying them. Killing him is still silent.
- The pack (about 1.7 MB) starts downloading when the stronghold appears, so it's ready by the time you reach the door.

### James's fate: what your crew thinks
- **Orion, Khazglar and Nico react** once you decide James's fate (only the ones who have joined you, one after another):
  - **Spare him** and they call you out: he's been through too much, and you've left him to suffer. Each loses **12 influence** with you.
  - **Kill him** and they praise it as a mercy killing. Each gains **10 influence**.
- Then, either way, a line nobody speaks: ***YOUR ACTIONS WILL BE REMEMBERED.***

### Chapter III's choices and Chapter IV's ending
- The game now keeps a record of the choices that decide Chapter IV's ending:
  - **James Brown:** killed or spared (recorded now).
  - **Nyrexia:** whether you'd recruited her before you defeated James (recorded now, when his fate is decided).
  - **Croxian Mascar:** killed or spared. Kill him and **Orion turns villain and takes command of Terra Imperia**, the only way Pontifexes serve Terra Imperia in Chapter IV.
  - **Malia de Toro:** killed or spared.
  - **Orion Mascar:** killed or left alive. This choice only comes if you killed Croxian.
- **Good ending:** James, Croxian and Malia all spared.
- **Bad ending:** all four the other way: James, Croxian and Malia killed, and Orion left alive.
- **Neutral ending:** anything in between. Get even one choice "wrong" either way and it's neutral.
- The Croxian, Malia and Orion choices aren't in the game yet; the record is ready for them.

### Chapter IV's endings (waiting for the Siege of Carax)
- **The three endings are built** as cutscenes in the burning throne room of Carax, with Lord Zark on his knees among the ruins. The Siege of Carax isn't in the game yet; when it is, its Lord Zark fight calls **`ch4EndingPlay()`** as he falls, and your Chapter III choices pick the ending.
- **Good ending:** Zark collapses ("This changes… nothing…"). Archamus comes down out of the light, and Hak Chompjak, Vishara Erisconos and Darius Ancin walk in out of the smoke. The four of them stand around him and look down, and Hak says: *"Look at your empire now, Zark. Empty. Like your Catharsis will be by nightfall."* Ends on *THE CATHARSIS FALLS*.
- **Neutral ending:** Zark is beaten. Archamus comes down through the broken roof: *the damage has been done, and we need to keep going.* The game goes on into **Chapter V**.
- **Bad ending:**
  - **Zark's death:** Zark taunts you, and you charge and leap at him in slow motion. A white flash and shockwaves follow, light tears out of the cracks in his body, and he comes apart into embers (*LORD ZARK IS DEAD*). Then silence, with ash falling.
  - **Orion:** he walks out of the smoke in **black Terra Imperia armour with crimson trim**, blames you for Croxian's death, takes you by the throat and lifts you off the ground. He talks you through it while you kick and claw at his hand. Your sight closes in, darkens, drains of colour and keeps blacking out, under strangled breathing and a racing heartbeat. His last words are *"…no one will remember you were ever here."*
  - **Game over:** the **save slot you played to get there is erased.** Loaded or last saved to slot 1, slot 1 is gone, and so on; the other slots are untouched. If the playthrough was never saved, there's nothing to erase.
- **Skip** (or Esc) jumps straight to the outcome. Skipping the bad ending still ends in game over and still erases the save.
- **Watch them now:** add `?ending=good`, `?ending=neutral` or `?ending=bad` to the game's address, then tap once the title screen is up. **A preview never erases a save** and returns to the title when it ends.
- The lines have no voices yet: send recordings and I'll wire them in.
- **You're in the good and neutral endings too.** Once Zark falls, your wanderer walks up to him.
  - **Neutral:** Archamus comes down beside you, turns to you and speaks to you face to face. The last shot pulls away from the two of you standing over Zark.
  - **Good:** you take your place in the ring with Archamus, Hak, Vishara and Darius, all five looking down at him. He sees you from the floor too.
- **Hak looks like himself:**
  - No stray sword in his hand.
  - Once Zark is down, a clean light comes up on everyone in the good and neutral endings, so the hall's red firelight no longer turns Hak (or anyone else) pink.
  - His line is shot square on, with Darius beside him.
- **The endings on phones:**
  - Held upright, the lens widens and every shot steps back from what it's looking at, so nobody is cut off the sides of the screen.
  - Turn the phone mid-scene and the framing follows.
  - Sideways, phones frame the scenes like a computer screen.
  - Phones get half the fires (each one is a light) and no blur while you choke, so the endings stay smooth.
  - The game over screen sits inside the screen's safe area, with a thumb-sized button.

### Fix: Chapter III's nightmare not starting or getting stuck
- **It now always comes:**
  - **When:** the first time you're out in open space in Chapter III without having had it, after a few seconds of flying.
  - **Old bug:** it used to start only if you came into space at the very start of Chapter III. A save made in space, on a planet or in a planet's sky before it came never got it, and Khazglar's quest (which waits on it) could never begin.
  - **Saves on planets:** load one and it comes once you're back in open space.
  - **Never mid-warp:** it won't start in a world's sky, mid-warp, on the galaxy map or mid-landing either.
- **Waking up no longer seems stuck:**
  - Orion's "Hey! HEY! Look at me!" and the lines after it move on with **Space, E or Enter**, or a tap/click anywhere, like every other conversation. Before, only a click on the dialogue box itself worked.
  - **Esc** skips the nightmare's memories.
- **The nightmare on phones:**
  - Held upright, the memories use a wider lens and each shot steps back, so nobody is cut off the sides (the two HFOS soldiers used to be sliced in half).
  - A tap anywhere moves Orion's wake-up lines on.
  - **Skip** is thumb-sized on phones (in every cutscene, not just this one).

### Chapter IV's endings: the full dialogue
- **The good ending now has a real conversation** in the ring around Zark, after his *"This changes… nothing…"*:
  - Zark sneers up at the five of you: *"Three crowns of dust, a light that hides in the sky, and a stray off the ice…"*
  - Archamus answers him: *"No. But we are the last…"*
  - Vishara: the daughters of Eris sang the names of every world he burned on the way here.
  - Darius: humanity is done running from his shadow.
  - Hak's line, as before.
  - Zark: *"Then end it… if you can bear what comes after."*
  - Archamus: Zark won't die tonight; he'll answer in chains to every world he burned.
  - Archamus, to you: *"You walked out of the ice with nothing, and you brought every one of us to this room. Whatever comes next is yours to build."*
- **The neutral ending says more:**
  - A second line from Zark on the floor: *"Kill me, and another rises in my place. Spare me, and I rise again…"*
  - Archamus acknowledges the choices that went wrong: *"Some who should be standing beside you tonight are not… Carry them, wanderer. Do not let them carry you."*
  - He ends on Chapter V: *"Zark will crawl back into the dark to lick his wounds. When he does, we follow him there."*
- **The bad ending's lines are unchanged.**
- **No more gasping while Orion chokes you.** The synthesised strangled breaths, and the cry when he grabs you, are gone. The racing heartbeat stays.
- **Ready for voices.** Each ending plays its own pack if it's there, one clip per spoken line in order. Until then the lines play silently, as before:
  - `data/c4eGoodVoices.js`, **CH4GOOD1–11** (updated when Am-Grek and Timpur IV joined the ring):
    1. Zark: "This changes… nothing…"
    2. Zark: "Five crowns of dust…"
    3. Archamus: "No. But we are the last…"
    4. Vishara
    5. Darius
    6. Am-Grek: "Archamus guided us to this floor…"
    7. Timpur IV: "Timpur sits at the very edge of your maps…"
    8. Hak
    9. Zark: "Then end it…"
    10. Archamus: "You will not die tonight…"
    11. Archamus: "Wanderer. You walked out of the ice…"
  - `data/c4eNeutralVoices.js`, **CH4NEUTRAL1–8** (the neutral ending was rewritten as the duel: see *Chapter IV's neutral ending: Archamus against Lord Zark*).
  - `data/c4eBadVoices.js`, **CH4BAD1–15**: 1 Zark "You think you have won?…", then Orion: 2 "You killed the devil…", 3 "Croxian. My boy…", 4 "I buried what you left of him…", 5 "Hah… haha… HAHAHAHA! Look at you…", 6 "I fought in the Third World War…", 7 "No. Don't reach for that weapon…", 8 "Feel that?…", 9 "Hahaha… Listen to you! That little whistle!…", 10 "Kick. Claw at my hands…", 11 "Don't look at me like that!…", 12 "Heh… heheh… I dreamed about this…", 13 "Croxian, can you see?…", 14 "Shhh. Almost over…", 15 "Terra Imperia is mine now…".

### The bad ending: Orion comes apart
- **Six new lines from Orion,** deranged and laughing hysterically. He calls you a mongrel and vermin:
  - Two before he grabs you: *"…You're nothing but a mongrel that wandered in out of the snow!"* and *"…You are not like the people I fought in World War Three. They had honour. You're VERMIN."*
  - Four while he chokes you, the last as your sight starts to go: the whistle in your throat, *"you filthy little mongrel"*, *"I dreamed about this"*, and *"Croxian, can you see?… Papa caught the vermin!"*
- **He shakes with laughter:** head thrown back, shoulders jerking, on every laughing line.
- **The choke is paced for the longer scene:** your sight closes in while he talks but doesn't go fully dark until his last words.

### The bad ending, voiced
- **All fifteen lines of the bad ending are voiced** with **CH4BAD1–15** (`data/c4eBadVoices.js`, about 3.8 MB; sources in `assets/audio/ending_ch4_bad/`): Zark's taunt, then Orion's fourteen lines in order, laughter and all.
- Each line stays on screen until it has finished playing. The pack downloads only when the bad ending starts.

### Lip sync: Orion's bad ending and Hawthorne's Sol speech
- **Orion moves his mouth with his voice** through every line of the bad ending, laughter included, using the same face rig as everywhere else he talks.
- **Hawthorne's "Sol is MINE!" speech on Mars** is lip-synced the same way as his other scenes: his jaw follows the recording of each paragraph.
- A line without a recording still moves the mouth while its words appear on screen.

### Chapter IV's neutral ending: Archamus against Lord Zark
- **Rewritten as a duel.** Zark is beaten, but he isn't finished. Archamus comes down through the broken roof in a shaft of light, Zark rises, and the two Primes fight across the burning throne room. **You, Hak, Vishara and Darius watch from the edge of the hall in silence.** They turn to follow the fight and flinch, arms up, from the big blows.
- **The fight, beat by beat:**
  1. They charge and meet in the middle of the hall: freeze frame, flash, shockwave, a shower of sparks, then slow motion.
  2. Blades locked: they shove against each other, sparks streaming off the blades, the floor cracking gold and crimson beneath them, until they throw each other apart.
  3. Six strikes in a row, overhead and sideways, each one caught, with a hit-stop on every clash.
  4. Zark's overhead blow throws Archamus across the hall, his feet ploughing sparks out of the stone.
  5. Archamus leaps, hangs at the top of the arc, and comes down on him. Zark blocks it and is driven to one knee.
  6. They break apart, and a beam of light meets a beam of crimson in the middle of the hall. Zark pushes it most of the way back, then the light overpowers him.
  7. The light goes through. Zark is thrown up onto the throne's dais and lands on his knees, his armour glowing from the cracks.
  8. A violet rift tears open behind him. He backs into it and is gone. Archamus runs for him, too late, and the rift snaps shut.
- **Built to look sharp:**
  - **Blades:** Archamus carries a blade of light; Zark a black greatsword with burning crimson edges and a violet core. Both leave motion trails on fast swings.
  - **Effects:** sparks fly as sharp streaks, and every impact freezes for a split second before it lands.
  - **Rendering (desktop):** the scene renders at up to 1.5× resolution and with 4096-pixel shadows, then goes back to normal afterwards. Phones get fewer sparks.
- **Music:** the Prime Good's theme as Archamus comes down, The Prime Evil as Zark rises, silence as he goes, then the Prime Good's theme again.
- **The lines (CH4NEUTRAL1–8):**
  1. Zark: *"You think this is victory? You have broken a body, wanderer. Nothing more."*
  2. Archamus: *"Enough, Zark. It is over. Kneel, and let it end here."*
  3. Zark: *"Archamus. I wondered how long you would hide in the sky and let them bleed for you."*
  4. Archamus: *"I never hid. I waited for them to need me. They need me now."*
  5. Zark: *"Then come down from your light, and bleed with them."*
  6. Zark: *"Strike me down, and the dark only grows. This is not the end of me, Archamus. It is the beginning of the end of you all."*
  7. Archamus: *"He is gone. Some who should be standing beside you tonight are not, and Carax is burning. The damage has been done."*
  8. Archamus: *"But we cannot stop now. Wherever he crawls, we follow him there. We need to keep going."*
- It still ends on *THE WAR GOES ON*, and the game goes on into **Chapter V: the hunt for Lord Zark**.

## Am-Grek and Timpur IV at the end of Chapter IV
- **Both endings now include Am-Grek, High Hierarch of the Grek, and Timpur IV, First Consul of the Republic of Timpur.**
  - **Good ending:** they walk in out of the smoke with the others and join the ring around Zark (seven of you now). Each has a line: Am-Grek, *"Archamus guided us to this floor, to this hour…"*; Timpur IV, *"Timpur sits at the very edge of your maps, Zark. You never once looked our way. That was your last mistake."* Zark's taunt is now *"Five crowns of dust…"*
  - **Neutral ending:** they watch the duel in silence with you, Hak, Vishara and Darius, from the far corners of the hall, turning to follow it and flinching from the blows.

## Timpur IV, First Consul of the Republic of Timpur
- **The Republic's leader is Timpur IV** (he used to be "Taredesiba VI"). Every First Consul takes the name Timpur and wears the old crown of the kings of Timpur.
- **His own model** (`data/timpurGlb.js`, built by `nightmare/tools/build_timpur_iv.py` on top of the Taredesiban builder; the GLB is also in `assets/models/characters/timpur_iv.glb`). He's a Taredesiban with:
  - a **gold crown** of nine points, a crimson stone at the brow and teal stones at the others;
  - the Consul's gold chain and medallion across his breastplate;
  - gold rims on his pauldrons and gold cape clasps;
  - a heavy teal mantle in place of the sheer cape, and a beard going grey.
  It's fully rigged and only loads when he's needed.
- **Where he appears:** his hall on Timpur Prime (*Timpur IV, First Consul of the Republic of Timpur*, level 90), Diplomacy (*led by Timpur IV, First Consul, answering to Aridaxx*), both Chapter IV endings, the Nostrapedia, and a Taredesiban wanderer's first dream.
- **Nostrapedia:** Leaders is now *The Five Leaders*, with a file on **Timpur IV** that's also the Taredesibans' history: who they are, the kings who gave up the throne but not the crown, the Republic, and its strings to Aridaxx. It opens when you meet him (in his hall, or in your dream if you're a Taredesiban).

## The Taredesibans, playable
- **Pick Taredesiban in the wanderer creator.** Their body (`data/sp_taredesiban.js`, built by `nightmare/tools/build_sp_taredesiban.py`; also `assets/models/characters/taredesiban_playable.glb`) is the residents' model, regrouped for the wanderer's rig. The armour is engraved in greyscale and coloured by its material, so the creator can recolour:
  - **skin** (pale blue by default);
  - **armour** (dark indigo);
  - **inlays** (teal: the V on the chest, the heart gem, the lines on the gauntlets and greaves);
  - **beard**, which is optional, like a human's.
  They have no hair choices; the colour picker reads *Beard colour*.
- **Lore:** the creator shows their homeworld (*Timpur Prime, Timpur, at the far edge of the galaxy*) and a short history of the Taredesibans and the Republic.
- **Their story:**
  - **Chapter I's first dream:** Timpur IV, crowned, speaks to you, with five lines of his own (no recordings yet: subtitles).
  - **Chapter I's second dream:** the Grek's warning uses the non-human lines, as it does for Erisians, Chompy and Grek.
  - **Hawthorne** speaks to you as he does to the other alien races (the non-human lines in New London and his other scenes).
  - **Chapter III's nightmare is the Grek's:** *The Prophecy in the Dark*, with its wake-up lines and its Nostrapedia event.
  - **Khazglar** greets a Taredesiban with a line of his own, and **the Chapter IV voice** has five taunts for them. These are unvoiced: subtitles.
- **Fixes for playing as one:**
  - the creator no longer breaks on a species with no lore;
  - the nightmare used to give a Taredesiban the human one;
  - the first dream used to show humanity's leader lines with no one there;
  - residents' chatter could crash on a missing species line list;
  - Khazglar would have called you human.
- **As residents:** a Taredesiban wanderer you send into the world:
  - uses the rigged Taredesiban model;
  - calls Timpur Prime home;
  - flies a Chompy ship (Timpur's are Chompy-built);
  - has resident lines of their own.

### Taredesiban voice slots
- **Timpur IV's dream is voiced** (Chapter I, as a Taredesiban): `data/lv_taredesiban.js`, **CH1TIMPUR1–5**, one per line (sources in `assets/audio/timpur_ch1/`). It only downloads for a Taredesiban.
- **Khazglar's Taredesiban line is voiced:** **CH3KHAZ24**, the 24th clip in `data/khazVoices.js` (source in `assets/audio/khazglar_ch3/`).
- **The Chapter IV menu taunts** are typed on screen, not spoken, like all the others: nothing to record.

## The Taredesiban nightmare: Taredesiba I against Obsidnia (Chapter III)
- **A Taredesiban wanderer now has a nightmare of their own** (it used to borrow the Grek's prophecy). It's set in **12,000,000,000 BC**, the furthest back of any race's nightmare by eleven billion years. Taredesiba I, first king of Timpur and Timpur IV's ancestor, leads an offensive against **Obsidnia of the Oilkoumene, ruler of the Conqrix Empire**.
- **The setting:** a Conqrix world under a sky of newborn blue stars and a young galaxy, the ground split by violet fire, with the black spires of the Conqrix citadel on the horizon. The host of Timpur stands in ranks under teal banners behind Taredesiba; the Conqrix legion, Oilkoumene like Obsidnia, stands behind him. They don't speak; they turn to follow the fight and flinch from the blows.
- **The fight** runs on the same engine as the neutral ending's duel: hit-stop and slow motion, blade trails, streak sparks and shockwaves. Taredesiba is crowned (Timpur IV's crown, which he wore first) and carries a blade of light; Obsidnia, whose own weapon is set aside, fights with a black blade edged in violet, and everything dark here is violet rather than crimson.
  1. Obsidnia mocks him: *"I have the Minotaurus and the Hamadalians on speed dial. One word, and they wipe you, your crown and your whole pitiful people off the face of the Milky Way. And I will not hesitate."*
  2. **Dark magic:** three bolts out of Obsidnia's hand, each one broken on a ward of light around Taredesiba.
  3. The charge and the clash, the locked blades, six strikes, and Obsidnia's blow throwing Taredesiba across the field.
  4. Taredesiba leaps and comes down on him.
  5. **He calls on Archamus:** *"Archamus! Prime Good, who answers the faithful at the edge of every dark! Lend me your light!"* A shaft of light comes down on him, and The Light Egg plays.
  6. **Light against dark:** a beam of gold meets a beam of violet. The dark pushes most of the way, then the light breaks through and throws Obsidnia down.
  7. Obsidnia flees through a rift, promising to come back for the children of Timpur. Taredesiba turns to his host: *"…we will remember whose light this was."*
- **Afterwards** Orion and Nico bring you back, with three new lines.
- **Voices (all recorded):**
  - `data/c4eTaredVoices.js`, **CH3NMTARED1–9**, in order:
    1. Obsidnia: "Taredesiba. King of a few cold rocks…"
    2. Taredesiba: "The Conqrix Empire ends today…"
    3. Obsidnia: "Behind you? Ha!…"
    4. Taredesiba: "Then say your word…"
    5. Obsidnia: "Is that all your little light can do?…"
    6. Obsidnia: "Kneel, Taredesiba…"
    7. Taredesiba: "Archamus! Prime Good…"
    8. Obsidnia: "You think your god saved you?…"
    9. Taredesiba: "Let him run…"
  - The wake-up: **CH3NMWAKETA1–3**, the 14th–16th clips of `data/nmWakeVoices.js` (after CH3NMWAKEGR3).
  - Sources in `assets/audio/nightmare_ch3/`.
- **Obsidnia's lip sync:** his jaw moves with his lines.
- **Watch it now:** add `?ending=tared` to the game's address and tap once the title screen is up.
- **Nostrapedia:**
  - **New event:** *The Light at the Edge of the Dark*, for a Taredesiban who's had the nightmare.
  - **Archamus (Primes):** worshipped by the Grek **and the Taredesibans**, theirs for twelve billion years.
  - **Obsidnia (Vectors):** his empire is named as the **Conqrix Empire**, with the Minotaurus and the Hamadalians as his allies and Taredesiba I's offensive. The Grob still overthrow him, eleven billion years ago.
  - **Timpur IV's file and the Taredesiban lore** in the creator now say they worship Archamus.

## Nyrexia's death (Chapter III)
- **If you never recruit Nyrexia, Alexia kills her.** Her quest fails for good once you go in to face James at the Antarctic station (the warning says so). When Alexia's coup on Eris comes, Nyrexia is in the Citadel beside Vishara. She begs Alexia to stop, Alexia cuts her down, and Vishara screams her name. Afterwards: *ERIS FALLS · A PUPPET OF TERRA IMPERIA*, then *NYREXIA ERISCONOS · IS DEAD*. Saved as `ch3.nyxDead` and `ch3.nyxFailed`.
- **Vishara's oath.** Kneeling over her sister, then on her feet and shaking with fury, Vishara swears to hunt Alexia down and purge her side of the dynasty, in five paragraphs, before Alexia sends word to the Grand Imperarch.
- **Fully voiced:** `data/nmErisVoices.js`, after CH3NMERIS1–8:
  - **CH3NYREXIADEATH1–6** (slots 8–13): Nyrexia's two lines, Alexia's two replies, Vishara's scream, and Alexia's "Send word to the Grand Imperarch."
  - **CH3NYREXIADEATH7–8** (slots 14–18): Vishara's oath, two recordings cut into one clip per paragraph (7 at 19.5 s; 8 at 20.8 s and 39.8 s).
  - Sources in `assets/audio/nightmare_ch3/`.

## James Brown, made easier
- The Pontifex Maximus at the Antarctic station is now **your level** (at least 18; he was your level + 2, at least 22), with **3,500 + 110 × level HP** (was 6,000 + 190 × level), hits **25% softer**, waits **1.9 s** between attacks (was 1.4 s), moves a little slower, and no longer uses **nova** in phase two.
- Story bosses can now set their own damage scale (`kdMul`), attack pause (`cd`) and speed (`sp`); only James uses them.

## Companion damage, by level
- **Every companion's damage grows with their own level** (`COMP_DPS`, `compDps` and `compHit`, just after `compLevel`). Nico starts strongest; Orion and Khazglar start weaker and grow faster, and overtake her as they level up (Orion around player level 41, Khazglar around 60 against one target, sooner in a crowd thanks to his splash). Everyone else is 16 + their level per second, kept below Nico; Chapter I James is 8 + half his level.
- **The level rule you use now applies to companions** (`compGap`): +4% a level above the foe, up to ×2, and −4% a level below, down to ×0.3. They don't get one-shots, and against bosses their bonus stops at ×1.25.

## Chapter III: back to Charon
- **After James Brown, spared or killed,** a new main quest appears: *Return to Charon and speak to Charon and Kizna*. Charon is marked in gold in space (*MAIN QUEST · CHARON AND KIZNA*), and the two robots wait by your ship when you land. No Terra Imperia patrols land while they're there.
- **What they say depends on James's fate.** If you killed him, Charon is sorry for your loss and Kizna warns that Hawthorne will want a new Pontifex Maximus, and you. If you spared him, Charon jokes about hiding the reactor and Kizna warns that Hawthorne and his Sisters won't forgive it. Either way, Charon has dropped another mountain on Hawthorne's drill crews, and Kizna says the alignment is close. Unvoiced for now (subtitles).
- **Completing it** gives 250 XP and saves `ch3.charonBack`. Charon and Kizna don't join your crew yet.

## James Brown, Pontifex Maximus: his old orders, and the main menu
- **His Chapter I order lines, voiced, in every chapter.** Ordering James as the Pontifex Maximus (Chapter III on) shows his Chapter I replies and plays their recordings (CH1COMMAND1–5): "On it. I'll dig us up some supplies.", "I'll scout ahead…", "Heading back to the station…", "I'll stretch my legs around here.", "Right behind you." Chapter I James's recordings now play in every chapter too. The unused slot for new Chapter III lines (`JBARK_CH3`) is gone. With **Everyone** selected he stays silent, as before.
- **On the main menu.** Spare him at the station and his Terra Imperia model stands beside your wanderer, on the right beyond Nico and Nyrexia, walking with the rest of the crew. Hidden on the blood-red Chapter IV menu, like everyone else.

## Fix: invisible after landing at the station
- Landing at the Antarctic station (James's stronghold) left your wanderer invisible: taking off hides you, and that landing never showed you again. It now does, and clears the landing's black flash. Landing at Ad-Nostra had the same problem and is fixed too.

## The return to Charon, voiced
- **Charon and Kizna's conversation after James Brown is fully voiced:** **CH3CHARONRETURN1–6**, slots 5–10 of `data/chnVoices.js` (after the first meeting's CH3CHARON1–5). 1–2 are the lines if you killed James, 3–4 if you spared him, and 5–6 are the lines everyone hears. Sources are in `assets/audio/charon_ch3/`.
- **The first meeting replays on purpose.** Talking to them again after either conversation plays the first meeting and gives another 200 XP each time. That's an intentional XP farm, so leave it in.

## Chapter III: Hak Chompjak's call, Karribassa, and Terra Imperia's surge
- **Janira Proxima has moved next to Sol:** 2,081 light-years away, one jump with the first hyperdrive. It's moved after the galaxy is generated, so the other 490 systems (and every save's colonies, lairs and residents) stay exactly where they were. Chompy space around its old spot stays Chompy. Lore that put the Republic of Timpur "beyond Janira Proxima" now says "at the very tip of the outer spiral arm".
- **Hak calls you.** After your second visit to Charon and Kizna (which comes once James Brown is spared or killed), Hak Chompjak sends an incoming transmission a few seconds after their goodbye, the next time you're free on the ground. His spies have gone quiet, Hawthorne's fleets are over Venus, and he wants you in **Karribassa**. New main quest: *Meet Hak Chompjak in Karribassa, on Janira Prime*. Janira Prime gets a gold marker in its system, and Hak waits by your ship at the spaceport.
- **The meeting** (6 lines; one changes with whether you allied with the Chompy Empire, and Alexia already rules Eris by now) gives 300 XP. Saved as `ch3.hakCall` and `ch3.hakMet`.
- **Terra Imperia's surge starts as Hak's call ends:**
  - **Earth falls** and becomes the Grand Imperarch's capital (Terra Imperia's capital moves from Venus to Earth). You can still land on Earth, including Antarctica and Ad-Nostra.
  - **The Federation flees to Mars**, its capital in exile. Darius Ancin's hall moves there.
  - **Sol fills with Terra Imperia ships:** encounters about every 20–50 s instead of 45–120 s, 3 more fighters each time, and a 97% chance.
  - **Land grabs:** every 2.5–4 minutes of play, one faction takes one world in Sol. Terra Imperia and the Federation take turns, and Alexia's Erisians join in once she rules Eris. Unclaimed worlds go first, then enemies' worlds: Terra Imperia and the Erisians take the Federation's and **yours**, and the Federation takes Terra Imperia's (and Alexia's). Each change shows a notice, and the objectives list keeps count.
  - **Never taken:** Earth, Mars, Eris and Charon.
  - **Taking worlds back:** any world Terra Imperia seizes can be bombarded and captured like Mercury and Venus, and comes back as your colony. Worlds the Erisians take need a war with them (Diplomacy).
  - Saved in `dip().surge`. It only runs in Chapter III, and not if Terra Imperia is already beaten.
- **Hak is voiced:** `data/hakVoices.js` holds **CH3HAKPREMEET1–10**. 1–3 are the call, and 4–10 are the meeting (8 if you allied with the Chompy Empire, 9 if you didn't). Sources are in `assets/audio/hak_ch3/`.
- **On phones:** the new objectives, the space markers (which never wrap), the talk prompt, the goal line in space, the notices and the messages all have short versions, so they fit small screens upright and sideways. The return-to-Charon objective, marker and messages got short phone versions too.

## Chapter III: infiltrating the Cygnus Terra Imperius
- **After meeting Hak, the next main quest:** *Infiltrate the Cygnus Terra Imperius, Terra Imperia's capital ship, in orbit over Mercury.* Mercury gets a gold marker, and stays open to you for the mission even while Terra Imperia holds it.
- **The supply shuttle:** land on Mercury and a Terra Imperia supply shuttle is loading by your ship, under a crimson beacon and guarded by two soldiers. **BOARD** it to go up to the Cygnus.
- **Four decks:** steel and crimson corridors (a new `ship` lair theme) full of Terra Imperia soldiers with rifles, more of them on the upper decks. Each deck's way up is held by an officer (a named Centurion, Praetorian and so on) with about three times the health. Cleared decks stay cleared, so if you fall or leave you come back to the deck you'd reached. The soldiers now fight inside lairs, but only aboard the Cygnus.
- **The bridge: Thomas Hawthorne** (your level + 2, at least 24) with volley, charge, slam and falling-star attacks, then cross and nova, and a sweep at the end, scored by *The Wrong Enemy*. His lines: "You came all the way up here to die on my ship? How very Federation of you." · "Do you know what this ship is? It is the future…" · "SOL IS MINE! EVERY WORLD, EVERY MOON, EVERY LAST ONE OF YOU!"
- **He escapes.** Beaten, he sneers that the Cygnus was never the prize, Earth is, and gets away in a pod off the bridge (he dies at Carax later). 900 XP plus his level bonus. Saved as `ch3.cygDone`. Hawthorne's Cygnus lines are subtitles for now.
- **On phones:** short versions of the objective, marker, prompt, goal line and messages.

## Livelier capitals, four new cities, and Hak in the heart of Karribassa
- **People in the streets:** every capital now has its own people walking the plaza and up and down the grand avenue, stopping now and then. Chompy walk Alphinos and Karribassa, Erisians the Citadel el Erisconos, Grek Carax, Malana and Archiostal, and Taredesibans Timpur Prime. Each wears colours close to their city's, and traders stand at the stalls. There are 14 in most cities, 20 in the big ones and 6 on phones. People only animate when you're nearby (closer on phones), and their shadows are off on phones.
- **Market stalls** line the avenue in every capital (8, or 4 on phones), with awnings in the city's colours and lamps that glow at night.
- **Four new cities**, each with its own landmark, visible from the sky and flown to like the other three:
  - **Carax** (Grek, big): the Temple of Archamus, a stepped green-and-gold pyramid with the Light Egg floating over it in a column of light, a ring of obelisks and a pylon gate. Its note says *capital of the Catharsis* in Chapter IV.
  - **Malana** (Grek): the same temple style, smaller.
  - **Archiostal** (Grek, in the station's gardens): the temple city stands just ahead of wherever you dock.
  - **Timpur Prime** (Taredesiban): the Senate of Timpur, a columned rotunda under a teal dome crowned with the old crown of the kings of Timpur (its crimson stone lit), teal banners and a colonnade gate.
  - Two new city styles, `grek` and `consul`, for the towers, windows, streets and traffic.
- **Hak in Karribassa:** he now waits in the heart of the city, on the south bridge across the canal in front of the Hall of Oaths (the dome on its ring of white columns), with two Chompy guards (one fewer pair on phones). The minimap's gold marker points to him. If you land away from the city, you're told to fly there from the sky.
- **The minimap marker** also points to Charon and Kizna and to the Cygnus supply shuttle when they're waiting.

## Fix: talking to Hak in Karribassa
- **Hak answers now.** Pressing E / TALK beside Hak Chompjak on the bridge before the Hall of Oaths opened an empty box instead of the meeting, because the talk button never handed his prompt to the Chapter III code. The same fix makes **BOARD** on the Cygnus supply shuttle and **FIGHT** on a governor work too.

## The Cygnus Terra Imperius, rebuilt: a five-storey corridor, and the place to farm Pontifexes and Sisters
- **Five decks**, up from four, each named: the Hangar, Barracks, Armoury, Reactor and Command Decks. Above them is the bridge.
- **Each deck is one grand corridor**, 48 m wide and 264 m long, five storeys high:
  - Four railed galleries run up each wall, lit red underneath, with rows of lit windows behind them.
  - Steel pillars carry alarm beacons, and crimson banners of Terra Imperia hang three storeys from the top rail.
  - Lit ribs cross the ceiling, and a crimson runner with gold edges and guide lights runs down the floor.
  - At the far end is a great window onto Mercury and the Sun. Behind you are the hangar doors with Terra Imperia's star on them.
  - Crew bays 36 × 30 m open off both sides, with crates against their walls.
  - The pillars and crates are solid, and the fog is thinner aboard so you can see down the corridor.
- **Lots of troops:** about 30 soldiers on each deck (around 14 on phones), in squads down the corridor and in the bays. A fresh squad comes every 18 s or so whenever fewer than 14 are left (6 on phones). Soldiers far down the corridor stand still until you get close, so this stays cheap.
- **Anointing aboard:** every deck has its officer (who holds the lift up) and two Praetorian guards in the bays (one on phones), each with a **gold pip** over their head. Beat one and they drop to one knee instead of dying, under a gold glow. Walk up and press **ANOINT**: anoint them (a man rises as a Pontifex Maximus, a woman as a Sister of Hawthorne), finish them, or leave them for now. The usual limit holds: one Pontifex and one Sister hunting you at a time. If a slot is taken, they stay kneeling until it's free.
- **Officers' names now match them:** a woman officer gets a woman's name, a man a man's.
- **After Hawthorne, the Cygnus stays in orbit.** The supply shuttle keeps running from Mercury (Mercury stays open to you while it does) for as long as Terra Imperia stands. Every later boarding is a fresh run: deck 1, every officer back at their post, a new layout each time.
  - **On the bridge:** whoever has hunted you longest waits there for the full duel. Beat them and they're yours, or kill them. If nobody is hunting you, the ship's commander holds the bridge, and you can anoint them when they fall.
  - **Anoint someone on the way up** while the commander holds the bridge, and the new Pontifex or Sister goes up to take it: you meet them at the top of the same run.
- In the story, decks you've cleared stay cleared. A save that had cleared all four old decks picks up on deck 5.
- **Labels aboard:** lifts instead of stairs ("Lift up · deck 3 · The Armoury Deck", "Lift to the bridge"), a med station instead of a spring, and "Leave the Cygnus" on deck 1.

## The Cygnus in orbit: fly to her and dock
- **You can see the Cygnus Terra Imperius in space** whenever she's in play (the story, and afterwards for as long as Terra Imperia stands). She's a 760 m capital ship in a slow orbit 2.4 km above Mercury, going round about every 12 minutes:
  - A long, flattened six-sided hull with a split prow, a dorsal spine and keel, flank sponsons with turrets, and stabiliser wings.
  - A command tower aft, with the lit bridge across its top and a comms spire.
  - Five engine nozzles glowing crimson-orange, and hundreds of lit windows.
  - Crimson lines down her flanks and spine, and the star of Terra Imperia on her back.
  - An open, lit hangar on her starboard flank, and blinking running lights.
- **Her own marker** (gold for the main quest, red afterwards) replaces the old one on Mercury, with the distance: "THE CYGNUS TERRA IMPERIUS · MAIN QUEST · DOCK".
- **Docking:** fly within about 470 m of her and you dock. The screen goes black and you're straight aboard, on deck 1 or the deck you'd reached. Later boardings put the hunter or the commander on the bridge as before. Within 3 km you're told to fly in close.
- **Undocking:** leave by deck 1's lift (or the bridge once it's won) and you're back in orbit, just above her, pointing away from Mercury.
- **The shuttle still runs** from Mercury's surface as another way up. If you board that way, you come back down to Mercury.
- The quest line in space now says to fly to her in orbit over Mercury and dock.

## Docking with the Cygnus, cleaned up; Hawthorne aboard is level 1
- **No glimpse of Mercury when you dock.** The screen stays black the whole way in (no grey flash of sky). There's no "Mercury" title, no faction line and no shuttle message. Nothing on Mercury's ground (a patrol, a Pontifex or Sister who's found you, the war, a governor) turns up and announces itself while you're aboard.
- **Thomas Hawthorne on the Cygnus's bridge is level 1**, on purpose. His health still follows his usual formula (5,350 at level 1).

## Hawthorne has his say on the bridge
- **Walking onto the Cygnus's bridge now starts a conversation with Thomas Hawthorne** before the fight. It's subtitles only, like the rest of his Cygnus lines.
  - He talks about the five decks you cut through and about what you are. A human hears that they'd rather serve aliens; anyone else hears they're an alien on the finest ship humanity ever built.
  - He points to Earth out of the window, now his, with the Federation run off to Mars.
  - He talks about James, with different lines for whether you spared him or killed him.
  - He talks about Hak, with different lines for whether you allied with the Chompy Empire.
- **You answer him** with one of four replies: "It ends here", "Why? What is all of this for?", "You're not much of a fighter, are you?" or "Surrender". Each gets its own retort, then he sends his guards away to fight you himself.
- His fight-opening line is now "Come on, then. Show me what Hak paid for."
- The full conversation plays once per save (saved as `ch3.cygHawTalk`). If you come back to the bridge after falling, he just has one line for you.

## Hawthorne voiced on the Cygnus, and the scene he stages after he falls
- **Hawthorne is voiced aboard the Cygnus:** `data/hawCygVoices.js` holds **CH3CYG1–20**.
  - 1–8 are his first lines on the bridge: 2/3 for whether you're human, 5/6 for whether you spared or killed James, 7/8 for whether you allied with the Chompy Empire.
  - 9–12 are his comebacks to your four replies, 13 is "Enough. Guards, stand down", and 14 is his line when you come back after falling.
  - 15–18 are his fight lines (start, phase two, phase three, beaten), and 19–20 are his escape.
  - Sources are in `assets/audio/hawthorne_cygnus_ch3/`.
- **After you beat him, a scene plays, and nothing explains it.** It's Sevirrus coming apart in the Alphinos throne hall, played back beat for beat:
  - It's the same scene from the old game: the same hall, camera, timing, crown and crimson blade, the same guard stumbling in ("M-Majesty… the wounded are asking for—"), and the same subtitles and Skip button.
  - Every line is word for word, from "Three strikes…" through "WHO TOLD YOU TO LOOK AT ME?!" to "…and then it will finally be quiet."
  - But it's **Thomas Hawthorne** in it, with his name on the subtitles. The name never flickers to Hak's the way Sevirrus's did. He's re-enacting Hak's past to mock him, and the game never tells you.
  - When it ends you're back on the bridge with him on one knee, composed again, and he says his escape lines (CH3CYG19–20) and leaves in the pod.
  - It plays once, the first time you beat him.
- **How it's made:** it runs on the Sevirrus cutscene page (`#sevCinePage`, `data/sevCine.js`) with Hawthorne in Sevirrus's place.
  - `data/hawMirror.js` is his model with the same 18-bone skeleton as Sevirrus, made from `assets/models/terra_imperia/thomas_hawthorne.glb` by the new `nightmare/tools/haw_rig.py`. It flattens his parts, scales him to 1.9 m, measures his joints from his own geometry and weights him with `rig_glb.py`. The rigged model is also kept as `nightmare/models/HAWTHORNE_rigged.glb`.
  - Sevirrus's voice is taken out. The guard keeps his. Hawthorne's slots wait for **CH3CYG21–30** (his ten lines, in order). Add them to the end of `hawCygVoices` and they're used automatically, with the scene's timing stretched to fit them.
  - If the scene can't load, the game goes straight on to his escape.

## Fix: two pieces of music at once in Hawthorne's fight
- **The Cygnus bridge fight plays The Wrong Enemy and nothing else.** Starting a leader's theme switched off the combat music, and that brought the area's own playlist back up underneath it. Now the area music stays down for as long as a leader's theme plays. This fixes every leader fight (Hak, Vishara, Darius, Archamus and the rest), not just Hawthorne's.
- **The Wrong Enemy is loaded while you climb the decks**, so the fight starts on it straight away. No random combat track plays first while it loads. If a leader's theme ever fails to load, Predator II plays instead, on its own.
- The scene Hawthorne stages after the fight has no game music under it.
- The space dogfight with Terra Imperia's aces (also The Wrong Enemy) lets the area music back up when it ends.

## The staged scene, voiced and in cyan; Hawthorne drops the act
- **Hawthorne's voice in the scene he stages:** CH3HAWTHORNEFAKESEVIRRUSSCENE1–10 are in `data/hawCygVoices.js` as slots 20–29 (CH3CYG21–30), one per line in order. The scene's timing follows his delivery. Sources are in `assets/audio/hawthorne_cygnus_ch3/`.
- **His subtitles in that scene are cyan**, name and line, including the screamed ones. The guard keeps his own colour.
- **Five new lines at the end of it** (moved from the bridge right after, see below). He's done pretending, vile and gloating:
  - Sol fell to him while you were away.
  - Darius Ancin has been driven out of Mars.
  - "Your little Hak" is next.
  - "I read your history", and he asks if you enjoyed the performance.
  - Tell Hak he's coming to rip that crown off his head.
  - These are subtitles only for now. Slots 30–34 (CH3CYG31–35) wait for his voice.

## Hawthorne's five lines, said in the fake hall
- **He says them inside the staged scene**, not back on the bridge. After "…and then it will finally be quiet." he stays in the fake Alphinos hall with the fake crown back on his head, crooked, his eyes still burning. The camera pushes slowly in on his face while he drops the act and speaks straight down the lens: Sol has fallen, Darius is driven off Mars, "your little Hak" is next, "I read your history", and he's coming for the crown.
- In cyan like the rest of his lines. The scene now runs about two and a half minutes and fades out after the fifth line. Back on the bridge he says his two escape lines and leaves in the pod.
- Each line has its own voice slot (CH3CYG31–35, slots 30–34). Until they're recorded they show as subtitles. Once they're in `hawCygVoices`, the scene's timing follows them like the other ten.

## Hawthorne fully voiced on the Cygnus
- **His five lines in the fake crown are voiced:** CH3HAWTHORNEFAKESEVIRRUSSCENE11–15, slots 30–34 of `data/hawCygVoices.js`. The staged scene's timing follows his delivery, so it now runs about 2 min 40 s. Sources are in `assets/audio/hawthorne_cygnus_ch3/`.
- Everything Hawthorne says aboard the Cygnus is now voiced, 35 clips in all: the bridge conversation and replies, the fight, the staged scene and his escape.

## Fixes: the game's HUD over Hawthorne's staged scene, and its lettering
- **No game HUD over the scene.** The quest list, minimap, notice cards, pickup messages and boss bar used to show on top of it. The whole HUD is hidden from the first fade until the scene ends, then comes back for his escape lines.
- **His subtitles use the old scene's own lettering.** Same font, same shadows, the red glow on the screamed lines kept. Only the colour changes, to plain cyan. The cyan glow is gone.

## Chapter III: Sol falls, and back to Hak Chompjak
- **The moment Hawthorne leaves the Cygnus**, after his escape lines and the pod, the news reaches you: **Sol has fallen.** While you were aboard, Terra Imperia took every world in Sol:
  - Mars, the Moon, Charon, the unclaimed worlds and the Federation's, and **your colonies** (they're counted, and Hak mentions it).
  - Only Erisian land keeps its colours: Eris, and any world Alexia's Erisians seized in the land grab.
  - Darius Ancin is driven out of Mars. The Federation has nowhere left in Sol, so Darius has no hall.
  - The land grab is over. From now on only Terra Imperia moves, retaking what you take back.
  - Sol's faction now reads "Terra Imperia · all of Sol, but for Eris", Mars reads "taken from the Federation", and the objectives line counts Sol fallen.
  - Worlds he took (your old colonies included) can be bombarded and taken back by beating their governors, as before. Mars, Earth and Charon stay open to land on.
  - Notices: SOL HAS FALLEN · DRIVEN OUT OF MARS · your colonies lost (if you had any) · the new main quest.
- **New main quest: Return to Hak Chompjak in Karribassa** (on Janira Prime). He waits on the bridge before the Hall of Oaths again, with his guards, the gold minimap marker, the Janira Prime marker in space and the goal line.
  - **He tells you what you missed:** Sol has fallen (your colonies too, if you had any), Eris kept its colours only because Alexia knelt, Darius was driven out of Mars, and the Cygnus was never the prize.
  - **You answer with one of three replies:** "He knew your past… he acted it out for me" (Hak: "…He did what?", then "a man who studies his enemy that closely is afraid of him"), "He says you're next" or "So what do we do now?". Each gets its own answer.
  - **He closes** by offering his fleets (if you allied with the Chompy Empire) or repeating his offer of alliance (if not), and tells you to take Sol back world by world.
  - Gives 300 XP. Saves `ch3.solFell`, `ch3.solLost`, `ch3.hakBack` and `dip().surge.fell`.
  - Voices go in `data/hakBackVoices.js` as **CH3HAKBACK1–11** (slots 0–10). Until it exists, the lines play as subtitles.

## Temporary: Reset progress (on the Load game screen)
- **Load game** (from the title menu or the pause menu) now has a **Temporary** section under the save slots: reset the active wanderer to the start of **Chapter I · Chapter II · Chapter III**. It's for testing only.
- **Tap a chapter twice.** The first tap only asks ("Tap Chapter II again to reset NOVA to New London, before the trial · unsaved progress is lost").
- It **keeps** the wanderer's name, species, looks and world seed. **Everything else starts over:** level, items, crew, colonies, diplomacy, Pontifexes, lairs, every quest and where you were.
- **Chapter I** plays the opening, as for a new wanderer.
- **Chapter II · New London** puts you in New London **just before the trial**. Chapter I is finished, and Chapter II is done up to Hawthorne: Africa with Orion, Nico at the farm, Ad-Nostra and the fight in The Salt Lantern, the arrest, arriving in New London, the flashback and reporting at Parliament. Hawthorne has come out to meet you, and the Council's summons is on its way. The guard comes for you, then the trial and the escape.
- **Chapter III** marks Chapters I and II as finished (Orion and Nico aboard, New London behind you) and plays the CHAPTER III · SOL card into space.
- Nothing is written until you save, so loading your old save undoes it.
- To remove it: the block marked `TEMPORARY` after the Main menu button's handler, `#slotReset` in the save-slots screen, and the line marked `TEMPORARY` in `openSlots`.

## Fix: the nightmare crashing on phones
- **The nightmare now always plays out beyond orbit**, as it does on desktop, for all five species (Chompy, Erisian, human, Grek, Taredesiban). If you're within six radii of a world when it starts, as you are in Earth orbit, the ship drifts back out under the black of the episode starting. It stops facing the planet, with the world still ahead of you.
- **The close-up terrain of every world is let go before it plays:** the planets drop to their far, light versions. A phone was holding Earth's close-up surface in memory as well as the nightmare's scene (for a Chompy, the whole Sevirrus montage), and running out. The close-up terrain is rebuilt as normal when you fly back in.

## Fix: the nightmare crashing on phones during the shaking
- **No full-screen blur on phones while it shakes.** The colour still drains, the contrast rises and the view shakes. Desktop keeps the blur. A blur filter over the whole game was too much for phones while the nightmare loads behind it.
- **The Sevirrus montage loads with far less memory.** Its 13 MB of models and voices used to be pasted into one huge page for its frame, about five copies of the same 13 MB held at once, right during the shaking. Now they wait on `window.__sevAssets`, and a few lines at the top of the page (`SEV_PULL`) copy them in as it opens. The game drops its own copy first and lets them go once the page has them. That's about two copies at the peak.
- Hawthorne's staged scene on the Cygnus loads the same lighter way.

## The Chompy nightmare on phones: staged memories, like the nightmare on the ice
- **On phones, a Chompy wanderer's nightmare is the staged memories**, played on the nightmare's dark stage like the other species' nightmares and the Antarctica flashback:
  - The Carax massacre ("Everyone kneels…").
  - Jakal Chompjak XVI's threat, then Damix ("Still the little prince…").
  - Hak killing his father ("Long live the Emperor").
  - "I took my father's head…".
  - The High Priest of Destruction.
  - Sepia memory filter, the recorded Sevirrus lines, Wonders of Laniakea under it (Fields of Carax if that can't load).
- It never loads the 13 MB Sevirrus montage, which was what phones couldn't hold. **Desktop keeps the real montage.** Orion and Nico wake you the same way on both.

## Hawthorne's staged scene on phones: on the nightmare's stage, like the Chompy nightmare
- **On phones, the scene Hawthorne stages after the Cygnus fight plays on the nightmare's dark stage, in the throne hall of Alphinos**, the same way the Chompy nightmare now does, instead of loading the 13 MB Sevirrus montage. **Desktop keeps the real montage.**
- **Same beats and every line, all in his voice:**
  - The ten breakdown lines (CH3HAWTHORNEFAKESEVIRRUSSCENE1–10), then, still crowned and straight down the lens, his five lines (11–15).
  - **Hawthorne** wears a crooked gold crown and carries a blade.
  - **The Chompy guard** stumbles in ("M-Majesty… the wounded are asking for—"), gets "WHO TOLD YOU TO LOOK AT ME?!", and is cut down. His line is subtitles only.
  - Hawthorne rages, kneels at the throne ("Father…", "I am NOT WEAK!"), then stands for "Let them come to Alphinos…" and the rest.
  - His subtitles are in his cyan, the guard's in the Chompy gold, with a red flash at each cut.
- **Skip** (or Esc) ends it. Either way he says his escape lines on the bridge and leaves in the pod. If his model can't load, it goes straight to that.

## Temporary · Reset progress: a fourth option, Chapter III · Hawthorne
- **Chapter III · Hawthorne** (on the Load game screen, two taps) puts you **aboard the Cygnus, at the bridge**, with Hawthorne ahead: walk in for his conversation and the fight.
- **Already done:**
  - Chapters I and II, and Chapter III up to the Cygnus: your species' nightmare, Khazglar, Hawthorne on Mars, Charon and Kizna, and James Brown.
  - James was spared, so he's in your crew with Khazglar. Nyrexia was never recruited, so she died in the coup on Eris.
  - Hak's call and the meeting in Karribassa. Terra Imperia's surge is under way, with Earth fallen.
  - All five of the Cygnus's decks are cleared.
- It goes in the way docking from orbit does: nothing of Mercury shows, and you leave the Cygnus back into orbit beside her.
- Level, items and the rest start from zero, as with the other resets. Hawthorne is level 1 anyway.
- Also for docking generally: the screen now stays black from touching down until you're aboard.

## Hawthorne's staged scene: the montage back on phones, loading only what it needs
- **Phones play the real Sevirrus montage again** for the scene Hawthorne stages after the Cygnus fight: the Alphinos hall, Jakal's crown and every beat, as on desktop.
- **It loads only what that scene uses.** On phones it leaves out the alien settlers, Damix, Sevirrus's score and every Sevirrus voice line except the guard's. Jakal stays because the crown comes off his model. The page copes without the models it isn't given.
- Once his lines are taken from it, the 6.6 MB of text behind Hawthorne's voice pack is let go on phones (the clips are decoded already).
- **Hawthorne's rigged model is smaller:** 2.9 MB down to 2.4 MB (`data/hawMirror.js`, `nightmare/models/HAWTHORNE_rigged.glb`). The rigging tool had left the original copy of every part in the file. The new `nightmare/tools/slim_glb.py` drops anything nothing points at, and the geometry is byte-for-byte the same.
- All in, a phone loads about half of what it did, about 9 MB instead of 17 MB.
- **The staged version is now the fallback everywhere:** if the montage can't load, on a phone or a desktop, the scene plays on the nightmare's stage (throne hall, crown, guard, all 15 lines voiced) instead of skipping to his escape.
- The Chompy nightmare on phones stays the staged memories. Its montage uses every scene, so it can't be cut down the same way.

## Hawthorne's staged scene: phones back on the staged version
- The montage crashed on phones even trimmed, so phones play the staged scene on the nightmare's stage again, as before. Desktop keeps the montage; the slimmer model and the staged fallback stay.

## Hak's marker after the Cygnus; Reset progress removed
- **Karribassa's marker leads you back to Hak:** while he's waiting (the first meeting, and the return after Sol falls), Karribassa's marker from the sky is gold and reads *Main quest · Hak*. On the ground, the marker points at the Hall of Oaths straight away, before his model has finished loading. If his model fails to load, the game tries again instead of leaving nobody there.
- **Reset progress is gone** from the Load game screen. It was a temporary testing feature (Chapters I, II at New London, III, and III at Hawthorne).

## A sixth playable race: the Oilkoumene
- **The Oilkoumene**, of the Cyrannus Galaxy: ancient, primordial, wise and powerful, the race whose bodies the Vectors wear (Tyromairon, Obsidnia, Tyrotaronus, Apolinothanatus, Tyronihlus). Pick them in character creation. They have scales, silver armour, a green glow you can recolour (it changes the glow too) and crown horns you can keep or take off. Their body is the Vectors' own, from Tyrotaronus's model (`data/sp_oilkoumene.js`).
- **Species bio:** ancient and primordial beings from the Cyrannus Galaxy, wise yet powerful. A single one of them, given the tools, can rule an empire of massive proportions.
- **Residents:** a wanderer of any race can be sent into the world as a resident, and Oilkoumene residents now have their own chat lines, a ship and a name label set at their height.
- **The dream on the ice:** an Oilkoumene dreams of Tyrotaronus, shown only as ????. When they wake, Tyrotaronus opens in the Nostrapedia, under Companions and Vectors. Before this he was locked until Chapter IV.
- **The Chapter III nightmare: The Fall of Obra-Spira.** Obra-Spira, in Cyrannus, under black glass spires and the Cyrannus Galaxy itself. Tyromairon on the throne of the Oilkoumene Empire, Tyronihlus keeping "order", Tyrotaronus refusing to take a side, and the night the empire is lost. It ends with Tyrotaronus speaking to the wanderer directly. It plays on the nightmare's stage, the same way on phones and desktop, with each brother's subtitles in his own colour. Tyromairon and Tyronihlus open in the Nostrapedia once you've seen it, and the nightmare has its own page and can be replayed from Cutscenes.
- **Species lines:** Khazglar's line, the Chapter IV menu voice's taunts, the Grek dream's non-human lines and Orion and Nico's wake-up are all written for the Oilkoumene. Voices aren't recorded yet, so these are subtitles only.

## Oilkoumene: Tamez, and their lines written for recording
- **Tamez**, a new star system out on the galaxy's rim (blue-white star, a moon, a ringed gas giant). **Tamez Prime** is a world of silver grass and black glass peaks where the few Oilkoumene in the Milky Way have settled. Oilkoumene residents call it home and come back to it when they fall. It's added after the galaxy is generated, so no other system, colony or save moves.
- **Khazglar doesn't know what you are.** His line for an Oilkoumene is now: "I do not know what you are… nothing like you has ever climbed it."
- **Orion and Nico know next to nothing about your people.** Their wake-up after the nightmare is now four lines, and Nico admits she'd never heard of your people before you.
- **Ready for voices:** the dream (`data/lv_oilkoumene.js`, CH1TYRO1–5), the nightmare (`data/nmOilkVoices.js`, CH3NMOILK1–17), the wake-up (CH3NMWAKEOK1–4, appended to `data/nmWakeVoices.js`) and Khazglar (CH3KHAZ25, the 25th clip in `data/khazVoices.js`) all play their recordings once the files exist, and show subtitles until then. The script is in `assets/audio/oilkoumene/VOICE_SCRIPT.md`.

## Oilkoumene voices: the dream and the nightmare
- **Tyrotaronus's dream on the ice is voiced:** `data/lv_oilkoumene.js`, CH1OILKOUMENE1–5 (`assets/audio/oilkoumene/`).
- **The Fall of Obra-Spira is voiced:** `data/nmOilkVoices.js`, CH3NIGHTMAREOILKOUMENE1–17, for Tyromairon, Tyronihlus and Tyrotaronus.
- Still subtitles only: Orion and Nico's wake-up (CH3NMWAKEOK1–4) and Khazglar's line (CH3KHAZ25).
- **Khazglar's Oilkoumene line is voiced:** KHAZOILKOUMENE.mp3, added as the 25th clip in `data/khazVoices.js`. Only Orion and Nico's wake-up (CH3NMWAKEOK1–4) is still subtitles.
- **Orion and Nico's wake-up is voiced:** CH3ORIONOILKOUMENE1–4, added after the Taredesiban lines in `data/nmWakeVoices.js`. Every Oilkoumene line in the game is now voiced.

## Oilkoumene on phones
- **The Fall of Obra-Spira is lighter on phones:** one kneeling Oilkoumene instead of three (the one Tyronihlus strikes down), no shadows, ten spires instead of eighteen, and fewer stars and a smaller galaxy texture in the sky. It plays on the nightmare's stage on every device, like the other races' staged nightmares that already run on phones.
- **Tyrotaronus's dream on a phone held upright:** the camera steps back so a 2.6 m figure keeps his head and horns in shot.
- **Karribassa's sky marker** reads just "HAK" on phones.

## Playtest links for the Oilkoumene
- `?ending=oilkoumene` plays the Oilkoumene nightmare, The Fall of Obra-Spira, from the title screen. `?ending=oilkdream` plays the Oilkoumene dream on the ice. Tap once the title is up. Both run through the Cutscenes player and come back to the title, need no wanderer, and save nothing.

## Cutscenes: the fall of Eris and Hawthorne's false breakdown
- **The Fall of Eris** (Chapter III) is on the Cutscenes menu once it has happened in your story: Alexia takes the Citadel and Vishara is taken below. Nyrexia is in it only if she died in it in your story. Replaying it changes nothing in your save.
- **The Grand Imperarch's Breakdown** (Chapter III) is on the menu once you've beaten Hawthorne on the Cygnus: his staged copy of Sevirrus's breakdown, in his fake castle with his fake crown. Desktop plays the montage; phones play the staged version, as in the story.
- Both come after "James Brown, Pontifex Maximus" in the list, in story order, and go back to the Cutscenes menu when they end or are skipped.

## Karribassa always on the map while Hak waits
- **In Janira Prime's sky** Karribassa's gold marker now stays on screen. When the city is off to the side, behind you or over the horizon, the marker is pinned to the edge of the screen pointing the way, like the quest markers in space. Before, it only showed while the city was already in front of you.
- **On the ground,** if you land on Janira Prime away from the city, the minimap and the big map point towards Karribassa and give the distance in km ("take off and fly there"). Before, nothing pointed the way.

## Hak's return voiced, and the vision of Karribassa burning
- **Hak's return conversation is voiced:** your CH3JANIRAPRIMESIEGE1–11 recordings, in `data/hakBackVoices.js` (copies in `assets/audio/karribassa/`), line for line, the replies and both closings included.
- **Karribassa burns (a vision, ten minutes from now):** straight after Hak's last word, the wanderer has another episode. It shows Karribassa on fire: rounded teal towers burning, fire on the canals, the glowing trees alight, embers rising, Terra Imperia's black-and-crimson ships overhead, and screams. Terra Imperia soldiers make Chompy citizens kneel and cut one down. In front of the broken columns of the Hall of Oaths, Thomas Hawthorne mocks Hak and the wanderer in Sevirrus's own words to justify the murder ("Everyone kneels. Some of them just need help.", "Stay with me. I want you to hear your people scream."). He ends with: "Once I'm done with the Chompy, I will come for the Grek next." His lines are in cyan, as in his breakdown.
- **Then Hak brings you round:** you tell him what you saw, and he answers ("My words. He keeps wearing them like a stolen coat."). Then the quest completes as before.
- It plays on the nightmare's stage on every device, with fewer towers, ships, soldiers and embers on phones and no shadows. It's on the Cutscenes menu once seen ("Karribassa Burns"). Its voices (CH3KARRVISION1–11) aren't recorded yet; the script is in `assets/audio/karribassa/VOICE_SCRIPT.md`.
- **Karribassa Burns is voiced:** CH3NIGHTMAREKARRIBASSA1–11 in `data/karrVisionVoices.js`, Hawthorne's eight lines and Hak's three (copies in `assets/audio/karribassa/`).

## Karribassa Burns: quieter, and Hawthorne's own hand
- **No more screams or explosions.** The vision is quiet now: a low drone, a soft heartbeat and Hawthorne's voice. It no longer starts or ends with a gasp.
- **Hawthorne executes the three Chompy prisoners himself.** They kneel facing you, and he walks along the line behind them and cuts them down one by one: the first after "Everyone kneels. Some of them just need help.", the other two after "…on Carax, to people just like these." His soldiers stand back and watch, and the scene holds on it before moving on.
- **Then made far more brutal:** Hawthorne beheads each prisoner. The head comes away and tumbles across the ground, blood sprays from the neck and pools where the body falls forward, and a dark red flash hits on each blow.
- **Sharper on desktop:** the vision's key light now casts real shadows (2048 shadow map), and three flickering firelights play across the city and the people in it. Phones keep the lighter version.

## Hak's fury, and his prayer
- **After the vision, Hak loses it.** Straight after he brings you round, he turns on Thomas Hawthorne in a ten-sentence tirade. It plays in the game, in Karribassa on the bridge before the Hall of Oaths, not as a cutscene. Highlights: "You put my words in your mouth, and you wore my sins like a crown you found in the gutter." "You are not a monster, Hawthorne. You are a cheap fucking imitation of one." "If you lay one finger on the Grek… I will be standing at its gates." "I buried Sevirrus once. I will bury you beside him…"
- **Darius Ancin and Vishara Erisconos join him.** After his second sentence they walk out of the Hall of Oaths and stand at his side, one on each side, without a word. Meeting them here opens their Nostrapedia pages.
- **Then he kneels and prays to Archamus,** three lines: "I have no right to ask. I was Sevirrus. But these people were never him." When he rises, the quest completes as before.
- Voices: CH3HAKRANT1–13 (`data/hakRantVoices.js`), subtitles until recorded. The script is in `assets/audio/karribassa/VOICE_SCRIPT.md`.
- **The glasses come off.** In a shocking twist, after his fourth sentence Hak takes off his glasses: his hand goes to his face, and the glasses come away and hang in his hand at his side. He says his last seven sentences bare-faced, ending with a new one: "I will find you, Hawthorne. I will pursue you to Earth." Then he puts them back on before he kneels to pray. The tirade is eleven sentences now (CH3HAKRANT1–11), and the prayer is CH3HAKRANT12–14.
- **Hak's fury and prayer are voiced:** HAKLOSESIT1–13 in `data/hakRantVoices.js` (copies in `assets/audio/karribassa/`). 1–10 are the tirade, 11–13 the prayer. They were recorded from the ten-sentence version, so the new eleventh line, "I will find you, Hawthorne. I will pursue you to Earth.", has an empty slot and shows as a subtitle until it's recorded.

## The blockade of Janira Prime
- **After Hak's prayer, Terra Imperia attacks Janira Prime.** Alarms sound, the first wave of Terra Imperia soldiers comes at you in Karribassa, and the main quest becomes: **end the blockade of Janira Prime** by taking Terra Imperia's base, 1 km from Karribassa (beyond the city, away from the spaceport). It has its own task line, a quest marker and space objectives.
- **Hak, Darius Ancin and Vishara Erisconos fight beside you,** at their faction leaders' levels (95, 75 and 80), and they hit extremely hard.
  - Hak fights with his sword.
  - Darius uses a rifle.
  - Vishara uses ice magic: bolts of frost that slow what they hit.
- **Three orders for the three of them:** **Follow**, **Hold position** (they stay where they are and fight what comes to them) and **Advance** (they march on Terra Imperia's base and fight their way in). Use the buttons by the controls or the keys G / H / J.
- **A Chompy rover,** purple and light blue, waits by the bridge before the Hall of Oaths. Drive it to the base the same way as James's rover in Chapter I. James's rover in Antarctica isn't touched.
- **The base:**
  - A ring of black walls with a gate facing the city, four towers with red lights, crimson banners, tents and a command post.
  - A beacon over it.
  - A garrison of Terra Imperia soldiers.
- **Inside, out in the open (not a lair), you fight Croxian Mascar and Malia de Toro.**
  - Croxian closes in with his blade and leaps onto where you stand.
  - Malia keeps her distance and fires bursts.
  - If a Pontifex Maximus or a Sister of Hawthorne is hunting you, they're there too. Beat them and you get the usual choice: take them into your crew, kill them, or let them go. With no Pontifex or Sister hunting you, it's just Croxian and Malia.
  - One boss bar covers them all, and The Wrong Enemy plays.
  - Beaten, Croxian and Malia fall back to their ships.
- **The blockade breaks** when they're all beaten. You get 1,500 XP, Hak says "Karribassa stands. Now he knows we are coming", and the quest moves on to taking Sol back.
- **Hak, Darius and Vishara stay with you** for the blockade, and walk in a row behind you on the main menu while they're with you.
- **Nyrexia fights with ice magic everywhere now,** like her sister Vishara.

## Hak, Darius and Vishara, until the blockade ends
- **The blockade waits for you.** Ending it is up to you: leave Janira Prime whenever you want, with Hak, Darius and Vishara still beside you, and come back to finish it when you're ready. The base, the rover and the fight are still there when you land.
  - Board the Nostra on Janira Prime with the blockade still on and Hak says: "Karribassa has walls, and its people are stubborn. It will hold a while. Where you go, we go."
  - Land back on Janira Prime afterwards and Darius says: "Still standing. Good. Let's finish this."
- **Followers come aboard.** Whoever's following you (Hak, Darius, Vishara, Nico, Orion, Khazglar, your crew) now walks the Nostra's decks behind you, the way they do on the ground. They take the lift with you and catch up if they fall behind. Companions you dismiss still wait on the crew deck.
- **Hak, Darius and Vishara can be dismissed** to wait aboard like anyone else, each with their own goodbye. Before this they would vanish, because the ship had no model for them.
- **Advance** only shows on Janira Prime, while Terra Imperia's base is standing. Everywhere else the three just take Follow and Hold position.
- **They're temporary companions.** When the blockade breaks, Hak says "Karribassa stands. Now he knows we are coming", then Darius ("That's our part done. Go take Sol back, wanderer. We'll hold the line here.") and Vishara ("Eris owes you a debt. We will not forget it.") say goodbye, and the three go home to Karribassa. They leave your side, the Nostra (even if you'd sent them to wait aboard) and the main menu.
  - Saves that ended the blockade before this lose them the same way the next time they load.

## The faction leaders' themes in the music player
- **Settings → Combat themes now plays the faction leaders' and Primes' themes too.** After the five combat tracks it goes on to Descendant of Shakhak (Hak), The Child of Eris (Vishara), The Guardian of Humanity (Darius), The Prime Good and The Light Egg (Archamus), The Prime Evil (Zark), The Wrong Enemy and the Final Boss Theme, and then stops. Each theme loads the first time you play it.

## The blockade fight's dialogue, tidied
- **Every line in the fight at Terra Imperia's base now shows under the right speaker's name.** Before, they all went out under Croxian Mascar's name, with the real speaker squeezed into the line on desktop and missing on phones.
- **The lines play one at a time,** so the bosses' retreat lines and the victory lines no longer talk over each other. They wait while a beaten Pontifex's choice is on screen, and Hak, Darius and Vishara leave only after their goodbyes have played.

## Orion steps back from the blockade
- **Straight after Hak's prayer, before Terra Imperia attacks, Orion takes you aside** (if he's with you). He found you half dead in the heat, sat by your fever for two weeks and held you on the pier in Antarctica, and he's just watched you go under in the vision. He tells you it's PTSD, and that he can't stand by and watch it happen again. Then he goes back to the Nostra.
  - You answer "Go. I'll come back to you." or "You don't have to explain. Go.", and he replies to each.
  - He stays on the crew deck until the blockade is over. Talk to him there and he asks you to finish it first. Afterwards you can call him back as usual.
  - Voiced: `data/orionLeaveVoices.js` (CH3ORIONLEAVESPARTY1–9: his six lines, his two replies, and his line on the crew deck). The script is in `assets/audio/karribassa/VOICE_SCRIPT.md`.

## Croxian's fate, and Orion's
- **Beaten at Terra Imperia's base, Croxian Mascar and Malia de Toro now stay down, and you choose: spare them, or finish them.** Spared, they don't run: they join your crew there and then, Croxian with his helmet off and his blade, Malia with her rifle. That holds even if you killed the other, so only killing both leaves you with neither. Killed, they say their last words; Croxian's are "Tell my father… tell him he was right. About all of it." While one of them is still down there fighting, the one who joined you won't attack them.
  - **Once both are decided, they speak.** Both spared: a four-line exchange, two lines each. One killed: the survivor says two lines. Both killed: nothing. The blockade breaks after that.
  - This sets `ch3.croxFate` and `ch3.maliaFate`, which Chapter IV's ending was already reading but nothing had set until now.
- **Kill Croxian and Orion Mascar leaves you for good, in a cutscene of his own: Close the Channel.** You never speak to him.
  - Straight after the blockade's goodbyes, the scene cuts away (MEANWHILE · ABOARD THE NOSTRA) to Orion alone on the crew deck, with the comms still open. He heard his son's last words.
  - He remembers Croxian as a boy and the mercy he'd have shown the wanderer. Then he closes the channel, says he's going to bring his son home, and walks to the lift without looking back.
  - One line changes with Malia's fate (spared or killed). If Croxian lives, nothing plays, whatever happened to Malia.
  - He leaves your crew, the Nostra and the main menu for good, and never turns up in Africa again. The next time you board, his bunk is made and his rifle is gone. He leaves alive (`ch3.orionGone`, `ch3.orionFate: 'spared'`), which Chapter IV reads as Orion taking Terra Imperia.
  - Skip works as in the other cutscenes. Once it has happened, it's on the Cutscenes menu after The Grand Imperarch's Breakdown.
  - Voice pack: `data/orionGriefVoices.js` (CH3ORIONGRIEF1–11, not recorded yet, so it shows as subtitles). The script is in `assets/audio/karribassa/VOICE_SCRIPT.md`.

## The blockade fight, voiced
- **The fight's opening is voiced** (`data/blockadeVoices.js`): Croxian (BLOCKADE1), Malia (BLOCKADE2) and Hak (BLOCKADE4). The Pontifex line, BLOCKADE3, isn't recorded yet, so it still shows as a subtitle.
- **Croxian and Malia's spare-or-kill lines are voiced** (`data/croxSpareVoices.js`, CH3CROXIANSPAREORKILL1–13): their beaten lines, the both-spared exchange, each survivor's two lines, and their last words (11 Croxian, 12 Malia, 13 Malia if Croxian is already dead).
- Recordings are in `assets/audio/karribassa/`, and the voice script lists them.

## Close the Channel, reworked: Orion's grief
- **His son's last words come over the comms** in Croxian's own recorded voice, and Orion breaks. He goes down onto the floor, folds over with his hands over his eyes, and sobs. His shoulders jerk, his breath catches, and he rocks. The lines follow real grief: denial, his boy as a child, the guilt of not dragging him home, Malia, then "Papa's sorry."
- **Then it stops.** He closes the channel, gets up, and his face is empty. He vows to kill the wanderer, and he goes to Thomas Hawthorne, who fought beside him in the Third World War (`ch3.orionToHawthorne`). The scene ends on **ORION MASCAR HAS GONE TO HAWTHORNE**.
- His rifle stays down until he walks to the lift. The camera works low and close on the floor, from the side, from above and from behind.
- Orion's rig has no elbows, knees or spine, so the grief is built from what it does have: he sits on the floor with his legs out, the whole body folds forward, his head bows into raised arms, and he's kept on the floor by his legs.
- **Voiced:** `data/orionGriefVoices.js` (VENGEFULMASCAR1–13; 7 and 8 are the two Malia lines). The script, with direction for each line, is in `assets/audio/karribassa/VOICE_SCRIPT.md`.

## Orion turns: his Terra Imperia file
- **After Close the Channel, Orion Mascar is filed under Terra Imperia in the Nostrapedia**, in red armour over black, with his alignment as **Chaotic Evil**. His file covers Croxian's death, his vow to kill the wanderer, and his place at Hawthorne's side. He's no longer listed among your companions.
- **Kill Croxian or Malia at Terra Imperia's base and they're gone from your companions too** (both, if you killed both). Their Terra Imperia files stay.

## The Catharsis tab
- **From Chapter IV, the Nostrapedia's Terra Imperia tab becomes THE CATHARSIS.** It holds three files:
  - **Thomas Hawthorne.** His Chapter IV file now says he joined the Catharsis. What he has become stays a silhouette until Chapter V.
  - **Orion Mascar, the new Grand Imperarch of Terra Imperia** (only if you killed Croxian and Orion lived). When Hawthorne disappeared into the Catharsis, Orion took his title and brought Terra Imperia into the Catharsis. He's in red armour over black, and he's now **Lawful Evil** (Chaotic Evil in Chapter III).
  - **Lord Zark, master of the Catharsis**, ruling from Carax, with Hawthorne (and Orion, if he turned) as his servants.
- Chapter III's Terra Imperia tab is unchanged.
- **Draven, Disciple of Sevirrus, is on the Catharsis tab too**, between Orion and Lord Zark, in his own model (bearded, in Sevirrus's black-and-red armour, with his sword). He follows the usurper Sevirrus was, who once killed for the Cult of Zark, so when the Catharsis's master turned out to be Zark, he knelt to him. Chaotic Evil, like Sevirrus. Clear the Usurper's Crypt on Aridaxx and his file marks him as fallen. Zark's file lists him among his servants.

## Gareth Williams in a suit, and darkening for your whole crew
- **Gareth Williams (Project BC) wears a suit now:** a charcoal jacket and trousers, a white shirt, a burgundy tie and black leather shoes, in place of his tank top, bare arms, white trousers and trainers. The model is rebuilt by `nightmare/tools/gareth_suit.py`.
- **He darkens with his alignment like the other companions.** As he turns villainous, his suit, shirt and tie go dark, and his face, hair and hands stay as they are. Before, his model's parts had no names, so the darkening would have turned his face dark too.
- **Every companion walking with you in the world now darkens with their alignment** (Nyrexia, Khazglar, Croxian, Malia, Josiah Williams II, Tyrotaronus, Gareth and the rest). Before, only Nico, Orion and James did out in the world; the others darkened only in the Nostrapedia and on the alignment screen.
- **Their alignments change with them.** As your deeds pull a companion toward evil (or good), their written alignment follows. They keep their own Lawful, Neutral or Chaotic side, and Good, Neutral or Evil comes from where their chart is now: Nyrexia becomes "Chaotic Evil · was Chaotic Good", Nico "Neutral Evil · was Neutral Good". It shows on each companion's card on the alignment screen (press L) as well as in the Nostrapedia.
- **Gareth and the other characters from Project BC and Sevirrus now move with your deeds too.** Before, only the story companions' alignments shifted, so Gareth stayed Neutral Good (and never darkened) whatever you did.
- **Companions now shift the way they do in KOTOR: by influence, relative to you.** A heroic companion approves of good deeds, a villainous one of evil deeds. **Gain influence and they move toward your alignment; lose it and they move away from it.** So:
  - a hero who does evil with a heroic companion (they disapprove) pushes them down toward villainy;
  - a villain who does good with a villainous companion (they disapprove) pushes them up;
  - a villain who does good with a heroic companion (they approve) drags them down toward the villain they follow;
  - a hero who does evil with a villainous companion (they approve) draws them up toward the hero they follow.
  Neutral companions still just drift with your deeds, and Pontifexes and Sisters keep their own rules (evil always pleases them). Before, companions simply moved the way of each deed.
- **Only companions in your party gain or lose influence.** Anyone waiting aboard the Nostra, lent to another faction or away in a dungeon is left out, whether the influence comes from your deeds, a conversation, or the crew's reactions to James's fate (before, Orion, Khazglar and Nico reacted to that if they'd ever joined you, even from the ship).

## Test: the whole crew in Chapter V (`?ch5allteam`)
- **Add `?ch5allteam=evil` to the game's address** and the title screen loads a test wanderer in Chapter V with every companion in the crew at once: Orion, Nico, Khazglar, Charon, Kizna, Nyrexia, Croxian, Malia, James (as Pontifex), Josiah Williams II, Javek, Tyrotaronus, and Gareth, Josiah Richards, Peter, Kevin and Sevirrus.
  - You're at **−100 (Awakened Villain)** and every companion's chart is at **−90** with high influence, so they're all darkened and read as Evil on the alignment screen (L) and in the Nostrapedia.
  - `=good` and `=neutral` do the same the other way, or grey. Left out, it's evil.
- **It uses your active wanderer's look and level**, named "… · TEST", and **Continue** puts you aboard the Nostra in Sol, with the crew following you.
- The story behind it: James spared, Croxian and Malia spared (so Orion stays), the blockade won, and Chapter IV's neutral ending into Chapter V. Pontifexes and Hak, Darius and Vishara aren't included.
- **It's never saved.** Saving is refused while it's loaded, and nothing can erase a real slot. Reload without the switch to get your own saves back.

## Josiah Williams II's face, and darkening that leaves skin alone
- **Josiah Williams II's face no longer goes black as he turns.** His chin, skull, eye-whites, brow furrow and nose bridge were being darkened like clothing while the rest of his face stayed as it was. They're skin now, and so is Malia's chin, which had the same problem.
- **Armour plates darken with the rest of the outfit.** A plate's outer surface ("chest shield face", "thigh shell face") was mistaken for a face and stayed bright while the armour around it darkened. That affected Josiah II, Khazglar and a few others.
- **Gloved fingers darken with the glove** (Josiah II, Malia, Croxian, Khazglar), instead of staying light on dark gloves.

## Fallen companions: crueller in your company
- **Every companion who started good or neutral and turns evil gets a fallen Nostrapedia file:** a new alignment line, and a paragraph on what they've become beside you, after who they were. Orion, Nico, Khazglar, Charon, Kizna, Nyrexia, Croxian, Malia, Josiah Williams II, Javek, Tyrotaronus and Gareth all have one. Born villains (James as Pontifex, Kevin, Peter, Josiah Richards, Sevirrus, Pontifexes) keep theirs as they are.
- **Gareth Williams now has a Companions file** while he's in your crew, with his alignment chart, like everyone else.
- **Out in the world, fallen companions are crueller and more destructive:**
  - They hunt harmless prey (gazelle, deer, capybara) and attack peaceful herds that stray within about 12 m, which can set a whole herd charging. None of it counts against your alignment: it's their cruelty, not yours.
  - They hit 25% harder. Khazglar's hammer blast now catches harmless prey too.
  - Every couple of minutes one of them says something cruel, and now and then they gloat over a kill. Each has their own lines.
  - Orion does all of this too, with his rifle.

## Javek, the Pontifexes and Sisters, and James darken too, and James is redeemed
- **Javek darkens now.** He never did: his model is one mesh named "…skinned mesh", so all of him was taken for skin. He now goes by material. His gunmetal, brass, navy coat, trousers and leather darken, and his skin, green eyes, teeth, glowing circuitry and Hak-style glasses don't.
- **Pontifexes and Sisters darken with how evil they are.** They start evil, so they start dark, and they go darker as evil pulls them further (or lighten if good sways them). Before, they never darkened at all.
- **Their armour darkens all over.** On James, every Pontifex and every Sister, the whole suit darkens except the face, James's cybernetics and what glows (the reactor heart, the visor slit, the cyan Terra Imperia lights). Before, parts were missed because their names contain "ear" (forearm, rear horn, polearm, heart) or "crown" (crown shell, knee crown).
- **James, spared, is Lawful Neutral, not Lawful Evil.** His file now speaks of the wanderer who spared him and the code he follows instead of a cause. Until you've spared him, his file is still the enemy's, Lawful Evil.
  - **His chart starts at Lawful Neutral**, so he darkens as he turns. **His turn to darkness is Lawful Evil** ("Lawful Evil · was Lawful Neutral"), with a fallen Nostrapedia file and cruel lines of his own, like the other fallen companions.
  - **Saves from before this** had his chart starting at Lawful Evil (−55). It's moved up once to the new scale (+63), so where you've pushed him is kept.

## Corrupted files: Javek, James, and every Pontifex and Sister
- **Javek's fall finally works.** His file reads "True Neutral (formerly Lawful Evil)", which the alignment chart couldn't read, so he could never turn (or darken). He now charts as True Neutral underneath, and the file still says what it said.
- **Corrupted Javek** becomes *Leader of the Grob, again*, **Lawful Evil · as he once was**. His file adds "Fugitive no longer", "Mechanical arm: never hidden now" and "Ambition: the Grob Robotic Collective, rebuilt", alongside his fallen paragraph.
- **Corrupted James** becomes *Pontifex Maximus · your executioner*: he serves you and whatever you order, and his code is gone.
- **Every Pontifex and Sister in your service has a Companions file of their own**: their name, rank, armour colour, level and alignment chart, with their model in their own colours, darkened as far as they've gone.
  - **Past −80, they're corrupted.** Their file becomes *Pontifex Maximus · corrupted* or *Sister of Hawthorne · corrupted*: a reactor running far past its limits, orders from no one but you, and a paragraph on the soldier burned away. A Pontifex's file notes that even James, who wore the title first, won't stand beside him. A Sister's notes that the other Sisters whisper she's what all of them were meant to become.
- **`?ch5allteam` brings a Pontifex and a Sister too** (Varro Kade and Ilse Marrow). With `=evil` they're at −95, so their corrupted files show.

## Javek's fall, fixed: the red optic is back
- **Corrupted Javek takes off the cloak.** His hood, cape and Hak-style glasses come off, and the brass goggles return with the **red optical sensor** burning in them, using the old red-optic model (`data/cpJavekR.js`, `assets/models/companions/javek_red_optic.glb`), which nothing used until now. He looks like this walking with you, aboard the Nostra and in his Nostrapedia file. If he falls (or is pulled back) while he's with you, he changes on the spot.
- **His fallen paragraph says so**: the hood and cape are gone, the goggles are back with the red optic, and the arm is out for everyone to see.
- **His file now changes in existing saves.** His chart couldn't be read before, so it never moved with your deeds and stayed at 0. A Javek chart still at exactly 0 now starts at half your own alignment, as if he'd been moving with you all along. Turn evil with him and his file becomes *Leader of the Grob, again*.
- **His Ancient Figures file stays as it is.** Only a companion's own file in the Companions tab takes their fallen version, not the Ancient Figures or Terra Imperia files that share their name.

## The Siege of Janira Prime, and the War of Restoration
- **The Siege of Janira Prime (Wonders of Laniakea motif) plays during the blockade.** It plays for as long as you're on Janira Prime with the blockade on, and it carries on through the fight with Croxian, Malia and any Pontifex or Sister, in place of The Wrong Enemy. It stops when the blockade breaks, and it's in Settings → Combat themes too (`data/thSiege.js`; the MP3 is in `assets/audio/leaders_themes/`).
- **Terra Imperia patrols all over Janira Prime during the siege.** Squads of two or three soldiers, each under a crimson beacon, are scattered across the planet when you land, and more land near you every minute or so while fewer than three are close by. They're all gone the moment the blockade breaks.
- **The War of Restoration.** Once the blockade's goodbyes (and Orion's scene, if it plays) are over, **the Chompy Empire calls a War of Restoration** to bring back the empires Terra Imperia broke, and two factions appear in Diplomacy:
  - **The Erisian Resistance**, under Vishara Erisconos, Matriarch in exile;
  - **The Human Resistance**, under Darius Ancin, President in exile (the Federation steps aside behind it until it's restored).
  Both fight beside you, so you can't declare war on them. Saves from after the blockade start the war the next time you're on your feet or in space.
- **New main quest: travel to Sol, with two objectives.**
  1. **Defeat Thomas Hawthorne on Mercury.** He makes his last stand at a command post under a crimson beacon, guarded by his Praetorians. Talk to him (Orion sends his regards, if he went to Hawthorne), then face him: **the real Hawthorne, lv 55**, far stronger than the one on the Cygnus (harder hits, quicker attacks, more health), to his own theme, **Terra Imperium**. The Hawthorne on the Cygnus keeps The Wrong Enemy. Beaten, **he slips away**, and Terra Imperia breaks: **the Human Federation of Sol is restored** to Earth (its capital again), Mars and every world Terra Imperia held in Sol, and the Human Resistance becomes the Federation again. Terra Imperia leaves Diplomacy, its patrols and fleets stop, and its land grab ends. Your colonies stay yours.
  2. **Defeat Alexia Erisconos on Eris.** She waits with a Terra Imperia guard under a pale Erisian beacon. Face her (**lv 40**, to **The Child of Eris**). Beaten, **Vishara has her taken to a cell**, and **Vishara is Matriarch of Eris again**: the Erisian Resistance becomes the Erisian Empire once more, and a war with Eris now means Vishara.
  - With both done: **Sol is free, and the War of Restoration is won** (+2,000 XP).
- **The Siege of Mercury plays in Sol for as long as the War of Restoration lasts**: in space, aboard the Nostra, landing, and on any world in Sol. A fight in a hall plays its own theme (Terra Imperium for Hawthorne, The Child of Eris for Alexia), and the siege comes back after it. It stops once Sol is free. Siege of Mercury and Terra Imperium are in Settings → Combat themes too (`data/thMercury.js`, `data/thTerra.js`; the MP3s are in `assets/audio/leaders_themes/`).

## Alexia on Eris, voiced, and Vishara's judgement
- **Alexia speaks before the duel (ALEXIA1–9).** When you reach her post on Eris she has nine lines for you: Vishara, the court that spoke her sister's name like destiny, why she took Hawthorne's offer, Janira Prime, Nyrexia, and *"If you want to reach Mercury, you will have to get past me first!"* Then you choose to face her or not. Her voice loads as soon as she's placed, so it's ready when you get there (`data/alexiaVoices.js`).
- **Beaten, she has one more thing to say (ALEXIA10):** *"Enough. Take the throne back to Vishara…"*
- **New cutscene: *No Sister of Mine* (ALEXIADEFEATED1–10).** Vishara comes into the Citadel el Erisconos for her sister. It plays on the same Citadel set as *The Fall of Eris*, and it's the reverse of that scene:
  1. Alexia is on her knees before the throne as Vishara walks up the processional. Alexia screams at her (lines 1–5): the throne, the fleets, Hawthorne leaving her to lose it alone, *"SAY SOMETHING!"*, *"I AM YOUR SISTER!"*
  2. Vishara shakes with rage and disowns her (6–9). The guards step in on *"GUARDS, TAKE HER AWAY!"*
  3. On the last line (10), the guards take Alexia out of the court while Vishara turns to you: *"WANDERER, ERIS WILL STAND WITH YOU AGAIN. NOW GO TO MERCURY…"*
  Subtitles appear in Erisian violet, and Skip works as it does for every scene on this stage (`data/alexiaFallVoices.js`; the MP3s are in `assets/audio/alexia_ch3/`).
- **Alexia no longer flees.** Afterwards: *ALEXIA ERISCONOS IS TAKEN TO A CELL*, then *VISHARA RETAKES ERIS*, and the Sol check as before.
- **Cutscenes:** *No Sister of Mine* (Chapter III) unlocks once you've beaten her.

## Charon and Kizna join, and the sieges of Mercury and Eris
- **Charon and Kizna join your crew first.** Once the War of Restoration is called, the main quest sends you to Charon. Charon and Kizna wait by your ship: the alignment is over, the reactor can run without them, and they heard Hak's call. The scene is voiced: CH3FINALCHARON1–5, then 6 (*"Excellent. Kizna, bring the rock."*) or 7 (*"We'll be right here…"*) depending on your reply (`data/chkVoices.js`; the MP3s are in `assets/audio/charon_ch3/`). Say *"Welcome aboard, both of you"* and they join as companions, taking the same orders as the rest of your crew. Charon has a gold marker in space, and there's a task for it.
- **Then you lay siege to both worlds.** The two missions only open once Charon and Kizna are with you. Saves already partway through the war go back to Charon first.
- **Each siege is fought out in the open, like the blockade of Janira Prime, with no lairs:**
  - **A Terra Imperia base**, 200–260 m from where you land, under a crimson beacon on Mercury or a pale one on Eris. It has black walls with a gate facing your ship, four towers, tents and banners, a garrison spread through it, and the command post at its heart. The quest marker points at it.
  - **Patrols all over the planet** while the siege lasts, as on Janira Prime. Squads of two or three under crimson beacons, with more landing near you every minute or so.
  - **The music:** the *Siege of Mercury* keeps playing across Sol, as before.
- **The duels happen right there at the command post.** Talk to Hawthorne or Alexia (Alexia's voiced lines 1–9), choose to face them, and the fight starts where they stand, with their guard and your crew joining in. A boss bar shows at the top of the screen.
  - **Hawthorne** (lv 55, to *Terra Imperium*): sword strikes, a leaping slam, and bursts from his sidearm. At half health he calls in two more Praetorians.
  - **Alexia** (lv 40, to *The Child of Eris*): sword strikes, bolts of Erisian light (three at a time once she's hurt), and a flash that puts her right behind you.
  - Both get faster when nearly beaten. Run more than 160 m from the post and they fall back to it, fully healed.
  - Beaten, they drop to one knee and their garrison throws down its arms. Hawthorne's death plays (see below). Alexia says her last line, and then *No Sister of Mine* plays in the throne hall.
  - Each one ends its world's siege: *THE SIEGE OF MERCURY IS WON* / *THE SIEGE OF ERIS IS WON*, the patrols are gone, and the rest plays out as before.

## The end of the Grand Imperarch
- **Hawthorne won't fight you until Alexia is beaten.** The siege of Mercury opens with Eris, but until Eris falls, talking to him only brings up *HAWTHORNE WILL NOT FACE YOU WHILE ALEXIA HOLDS ERIS* (no new lines). The task list now puts Eris first.
- **Hawthorne dies on Mercury, in a slasher-horror cutscene:** *The End of the Grand Imperarch*. Beaten, he drops to one knee, and then:
  1. **Through his own eyes**, he runs across Mercury for a Terra Imperia bunker, the camera bobbing and his breathing ragged (*"No… no, no, no…"*).
  2. He looks back. **The wanderer is following him**: your own model, whatever your race (human, Chompy, Erisian, Grek, Oilkoumene or Taredesiban), black against a huge sun, with glowing red eyes, **walking and never running** (*"Stay back! I am the Grand Imperarch of Terra Imperia!"*).
  3. He runs again, falls, gets up.
  4. He looks back, and the wanderer is **right behind him**, with a sting (*"What ARE you?!"*).
  5. From outside, he makes it through the bunker's red-lit door while the wanderer keeps walking. **Am-Grek watches from a ridge.**
  6. Inside, through his eyes, the room is dark and the red emergency lights are failing. Something bangs on the door (*"Lock it. Lock it…"*).
  7. He turns round, the lights come on, and **Hak is standing there**. *"Hello, Thomas."* Hak snaps his neck to one side the way Sevirrus did, then eases it back.
  8. Hak walks up to him and talks (*"That thing out there is not why you came in here. You came in here because it wanted you to."*). Hawthorne begs.
  9. **Hak punches him again and again**, a line for each set of blows: *"This is for Janira Prime." "For Eris." "For Darius. For every vote you spat on." "For every world you put in chains."* Blood flies with every hit, and Hawthorne sinks to his knees.
  10. **Hak strangles him** against the door. *"Shh. Don't talk. Listen. That sound is your empire ending."* Then: *"Do you know what they called me, Thomas? Before the crown. Before I was Hak."* **He channels Sevirrus**: a red flash, red eyes, a red glow, the ghost of Sevirrus over him, *The Light Egg*, and both of them snap their necks. *"Sevirrus. He never left. He was only waiting for someone like you."*
  11. *"Look at me."* **Hak drives his sword through him**: Hawthorne is lifted on the blade, the blade comes out of his back, and blood sprays. *"Goodnight, Grand Imperarch."* The blade comes out, Hawthorne falls, and Sevirrus fades.
  12. The door opens on Mercury's glare, and **the wanderer is standing in it**, with Am-Grek far behind. Hak: *"He is yours to remember, wanderer. Mine to forget. Go home. Sol is free."*
  **Voiced:** all 20 lines, CH3POSTFINALBOSS1–20 (`data/hawDeathVoices.js`; the MP3s are in `assets/audio/hawthorne_death_ch3/`). The chase plays to silence, a heartbeat and a low drone. When Hak channels Sevirrus, *The Light Egg* comes in, a hint at what's ahead.
- Afterwards: *THOMAS HAWTHORNE IS DEAD · Hak Chompjak executed him on Mercury*, and the Federation is restored as before. It saves as `ch3.hawDead`. The scene is in **Cutscenes** (Chapter III).
- **Lore:** he dies in 2125, two years before the Catharsis finds what's left of him. His Chapter IV Nostrapedia file, his Chapter V death record and Orion's Grand Imperarch file now say so.

## Fixes: Alexia and Hawthorne fight you again
- **Talking to Alexia (Eris) or Hawthorne (Mercury) at their command post now starts the duel.** Their prompts were missing from the list that routes Terra Imperia characters to their talk scenes, so you got an empty inspect box and the fight never began. Now Alexia says her nine lines and offers *Face her / Not yet*, and Hawthorne does the same once Eris has fallen.

## Vishara joins the fight on Eris
- A couple of seconds into Alexia's duel, **Vishara Erisconos arrives in a flash of light** (*VISHARA ERISCONOS JOINS THE FIGHT*): *"Alexia! Put down the sword, sister. This ends now."*, and Alexia answers her. Vishara closes in with her sword and throws violet bolts from range, each hit taking about 1.2% of Alexia's health. She leaves when the duel ends, and *No Sister of Mine* plays as before.

## After Hawthorne: something aboard the Nostra
- **Beating Hawthorne completes** *Sol has fallen to Terra Imperia* and *War · take Mercury and Venus*, and leaves one objective: **Explore the galaxy (0/5 jumps)**. Only jumps after his death count.
- **On the fifth jump, a few seconds out of warp, something comes aboard.** Alarms, red light, and you're put on the bridge. The crew deck is sealed: **you face it alone (companions 0)**. It never speaks; only the Nostra's computer does.
- **It can't be beaten.** Strike it (F, Space, a click on the deck, or the big STRIKE button on phones): its bar dips and fills straight back up (*"It doesn't even flinch"*). It stalks you and lunges for about a tenth of your health a hit, but it can't kill you. At 15% health (or after 70 s) the reactor fails, *"Abandon ship. Escape pod one is open."*, and from outside the pod pulls away as **the Nostra breaks apart and explodes**.
- **The alien is rigged:** a real skeleton (22 bones: hips, spine, neck, head, jaw, arms, digitigrade legs, a five-bone tail), weighted so the long sinewed limbs and the tail bend instead of splitting. It walks, swings and lunges with the game's own animation, its tail sways and its jaw works, and its compound eyes glow red. Model: `data/catharsisAlien.js`; the rigging script is `nightmare/tools/alien_rig.py`.
- Once per save: `ch3.alienDone`, `ch3.nostraLost`.

## Chapter IV begins: adrift, in blood red
- **Straight after the Nostra is lost, Chapter IV starts.** A red-on-black title card (*CHAPTER IV · The Nostra is gone*), the save moves to Chapter IV (`ch4.pod`), the factions switch to Chapter IV's, and **the whole interface turns blood red from that moment**, in game and on the main menu (before, Chapter IV only went red after the time skip). The space HUD, the dialogue boxes, the notices and the touch buttons, which kept hard-coded blues, go red too.
- **You fly the escape pod** in place of the Nostra, in space and on the ground. There are no decks to walk (the DECKS button goes), and using the pod on the ground takes straight off.
- **Objectives:** *Escape the Nostra* ✓ and *Main quest · Survive: you're adrift in an escape pod · find somewhere to land*. What comes next isn't written yet.

## Chapter III and the start of Chapter IV on phones
- **The objective list** stays clear of the minimap, uses a slightly smaller type, and fades out after a few lines instead of running down the screen. Long Chapter III objectives (the war, the fall of Sol, Charon, Khazglar, exploring the galaxy) have short phone wording.
- **In a duel** (Alexia, Hawthorne) the boss bar takes the objectives' place, so they no longer collide; big notices dim the list while they show.
- **Narration and barks** (Vishara, the Nostra) sit above the action buttons when upright, and at the top beside the objectives when sideways, instead of under your thumbs. Pickup messages wrap instead of running off screen.
- **In space:** upright, the objective no longer runs under the menu buttons or the target's name; sideways, the current objective is shown again on one line (it used to be hidden entirely).
- **The fight aboard the Nostra** has a big STRIKE button where the attack button sits, and its bar keeps clear of your health bars and the narration both ways round. The Chapter IV title card fits an upright phone.

## The End of the Grand Imperarch, graphically enhanced
- **Its own post-processing.** Hawthorne's death now renders through HDR bloom and a film grade instead of a flat CSS filter. Mercury is warm in the highlights and cold in the shadows, with heat shimmer off the ground. The dark bunker is crushed red-black, and lit once Hak appears. When Hak channels Sevirrus it goes blood red. On top of that: vignette, film grain, and a chromatic split that kicks on every blow, smearing further while Hawthorne runs through his own eyes. The sun, the wanderer's red eyes, the emergency lights and Mercury's day through the door all bloom.
- **Mercury, rebuilt:** real terrain under a regolith texture, with craters and mountains at the edge of the world. It stays dead flat along the run, round the bunker, his post and Am-Grek's ridge. The sun now actually lights the scene: low and white-hot, it throws long shadows toward the bunker, so the wanderer's shadow reaches Hawthorne before the wanderer does. There's a lens flare when he looks back into the sun, lumpy faceted boulders, and dust drifting in the light. The bunker gets armour, floodlights, hazard stripes round the door, a Terra Imperia ring and a turning red beacon.
- **The bunker, rebuilt:** panelled walls with rivets and grime, a grated steel floor, ceiling pipes, consoles with flickering lockdown screens, and caged emergency lights. Each one throws a shaft of red through the dust and dies when the light fails. Once the lights come on, a hard light over Hak throws their shadows across the door. When the door opens, a shaft of Mercury's day pours in.
- **Blood:** every punch splashes the door behind Hawthorne and the floor round him. The blade and the spurts throw more, and the stains on the door go with it when it opens. His pool now spreads out under him and shines.
- **Phones:** half-resolution bloom, lighter terrain and fewer motes, and no shadows. If the post-processing modules can't load, the scene still plays with the new sets, ungraded.

## Hawthorne's death at full quality everywhere, and an easier Hawthorne
- **The End of the Grand Imperarch now plays at full quality on every device, phones included.** That means full-resolution bloom, shadows from the low sun and from the light over Hak, the full terrain, every boulder and all the dust. The post-processed image is multisampled, so edges stay clean through the bloom and grade, and the scene renders sharper while it plays (up to 2× pixel density, within a pixel budget). Your usual resolution comes back when it ends. Hawthorne, Hak, Am-Grek and the wanderer all cast shadows.
- **Hawthorne is easier to beat on Mercury:**
  - He's your own level (at least 30) instead of a fixed level 55, so the level gap no longer multiplies his blows or shrugs off yours.
  - Much less health: 3,600 + 110 per level (it was 7,500 + 230 per level at level 55).
  - His sword hits for 35% less, and he swings less often (every 1.9–2.5 s, was 1.3–1.9 s).
  - His sidearm fires less often (every 4.2 s, was 3 s), and each shot hits 30% of the time (was 50%).
  - His leaping slam comes every 12–16 s (was 8–12 s) and hits for less.
  - At half health he calls in one Praetorian, not two.

## Rifles: they hit hard, and they lock on
- **Lock-on.** With a rifle selected, a red reticle marks what it will hit. It picks the hostile you're looking toward (where the camera points, not only where you face), prefers anything already hunting you and any boss, and only turns to something behind you when nothing is ahead. Fire and the lock holds: the reticle goes bright and starts turning, you swing onto the target, and every shot goes to it for 4 s after the last one while it's in range, even if something else wanders closer. Peaceful herds that aren't charging you are never locked. It works the same with the FIRE/ATTACK button on phones.
- **They hit much harder, and keep up as you level.** Each shot is the rifle's base × 1.5 × (1 + 5% a level), plus the usual level bonus:

  | | Level 1 | Level 20 | Level 40 |
  |---|---|---|---|
  | Scrap rifle | ~22 | ~42 | ~63 |
  | Plasma rifle | ~41 | ~81 | ~120 |
  | Rail rifle | ~72 | ~141 | ~216 |

  Before, they were a flat 14, 26 and 46 whatever your level.
- **And they feel it:** a flare where the shot lands, a bigger burst, a little camera kick (a thump on the rail rifle), and ordinary creatures stagger back a step. Bosses don't.

## The siege of Mercury is fought at Hawthorne's base, not on the Cygnus
- After you infiltrate the Cygnus, she stays in orbit over Mercury so you can board her again. That was still true during the siege of Mercury: she orbited overhead, auto-docked if you flew close on the way in (dropping you onto her bridge to fight Hawthorne or a commander there), and on the ground the quest marker pointed at her supply shuttle ahead of Hawthorne's base.
- **While the siege of Mercury is on, the Cygnus is gone.** She isn't in orbit and won't dock, the shuttle isn't on the ground, and the marker leads to Hawthorne's base, where his last stand happens. Mercury stays open to land on for the siege. Once Hawthorne is dead and the war ends, everything after that plays out as before.

## The siege marker points at Hawthorne's base
- On any world, the navigation line under your objectives only ever said where your ship was (*Your ship · 230 m · NE*). During the siege of Mercury, that read as the siege marker pointing at your ship.
- **The quest now comes first, in gold:** *◆ Hawthorne's base · the siege of Mercury · 230 m · NE*, with *Your ship* underneath. The same goes for every ground objective: Alexia's base on Eris, Terra Imperia's base on Janira Prime, Charon and Kizna, and the rest. The minimap's gold marker already pointed at the base; now the text agrees with it.

## Hawthorne runs for his life: a real chase, not a nightmare
- **Straight cuts.** The End of the Grand Imperarch no longer flashes white with a thud on every shot change, the way the nightmares and memories do: it cuts like a film. The scare when you're suddenly right behind him lands on the sting and the jolt, with no white screen. In the bunker the lights simply come on, with no red flash. The blows, the blade and Sevirrus keep their impacts.
- **He actually runs.** In his own eyes the camera used to bob in place, because his hidden body never moved. Now the view really covers the ground to the bunker: it drops on every footfall, rolls with his shoulders, eases in and out when he stops to look back, dips when he falls, and he pants every other step.
- **Seen from outside, it's a sprint:** a long, quick stride, arms pumping, leaning into it, a bounce off each footfall.
- **A handheld camera:** the outside shots breathe and shudder smoothly instead of jittering frame to frame.

## The pod: Chapter IV in the original look, a proper white pod, and Archamus
- **Chapter IV starts in the original interface.** When the Nostra is lost, the title card and every label say Chapter IV, but the interface keeps its normal colours: the blood red comes later. The main menu matches.
- **A white escape pod:** a blunt white teardrop with panel seams, a dark glass band across the nose, a ring of four thrusters glowing pale blue, a hatch and a blinker on its spine. It's the pod you fly in space, the one that sets down on the ground, and the one that gets clear of the Nostra as she breaks apart.
- **The first time the pod comes down on a world, you die. Not a game over:**
  1. You climb out of the wreck, by its scorch mark and the furrow it ploughed, with smoke rising off it. You stagger a few steps, panting, as the colour drains out of everything. You go down on your knees, then onto your face. Your heart slows, and stops.
  2. Black, and the wind.
  3. Out of the sunset haze, under a low sun, a tall hooded figure walks to where you lie: Archamus, only ever a black silhouette against the light, with *The Prime Good* rising underneath.
  4. He kneels over you and reaches down, the light behind him swells, and everything goes gold.
  5. *Archamus found you · CHAPTER IV · To be continued*, with **Save your game** or **Main menu**. Your place on that world is kept.
  It plays once per save (`ch4.podLanded`, `ch4.archFound`), and Skip works. It goes through the same grade, bloom and shadows as Hawthorne's death.

## The pod stays a pod in a world's sky; Chapter IV stays in the original look
- **Flying down through a world's sky, you're still in the pod.** The sky uses its own copy of your ship, and it was still drawn as the Nostra. Now the pod is there too, and on the main menu when your save is out in space in the pod.
- **No blood red in Chapter IV before the time skip:** not adrift in the pod, not landing, not in the Archamus scene, and not on the menu afterwards. The pod sequence also clears any red left over from an earlier build or a `?menu=ch4` preview.

## The main menu shows the pod
- **A save adrift in the escape pod shows the pod on the main menu,** cruising through its star system, not the Nostra. The menu could build that view before your save had loaded, when it couldn't yet tell you were in the pod, and never looked again. Now it checks every frame. The caption reads *Adrift in the escape pod · near …* instead of *Aboard your ship*.

## The pod everywhere: in space, in orbit, in a world's sky, landing, on the ground, taking off
- Instead of swapping in the pod at a handful of moments, every copy of your ship the game builds now registers itself, and one check each frame keeps all of them as the pod while you're adrift in Chapter IV. That covers space, orbit, the descent, a world's sky, the ground, take-off and the menu, including copies built later or rebuilt mid-flight.
- The Nostra's parts now sit in a group of their own that stays hidden while you're in the pod. Landing and take-off light her engine flames and fold her legs and ramp, and that used to bring pieces of her back on screen. They can't any more.

## Archamus speaks
- **Over the fallen wanderer, Archamus talks, and never quite says anything outright.** Subtitles only for now, in a warm gold of his own:
  1. *"Another light falls out of the dark, and the dark calls it chance."* (as he comes out of the haze)
  2. *"It was never chance. Not the ship. Not the thing that came aboard. Not you."*
  3. *"They told you that the end of a tyrant is the end of a war. It is the end of a page."* (kneeling over you)
  4. *"Your heart has stopped. That is a small thing. I have watched stars stop."*
  5. *"Something older than your wars has seen your face now. It will not forget it. Neither will I."* (seen from the side, his shape over you against the sky)
  6. *"Sleep, wanderer. When you open your eyes, the years will have gone on without you."*
  7. *"And you will owe me a light."* (he reaches down, and it goes gold)
- He never says what the alien was, or who sent it. *"Something older than your wars"* and *"the years will have gone on without you"* leave the door open for the time skip. The scene now runs about a minute, each line timed to read before the next, and Skip still works.

## You can see Hak kill Hawthorne
- **No red screen over the blade.** The moment the sword went in, the whole screen flashed solid red and took about half a second to clear, so the kill happened behind it. Now there's just a jolt and a faint red edge.
- **Sevirrus's glow no longer swallows them.** The red glow round Hak while he channels Sevirrus was a 3.4 m glow that, from the side, covered Hawthorne too, and the bloom made it worse. In this scene it's smaller and sits behind Hak.
- **A clear grade and a light for the kill.** The Sevirrus grade (crushed, dark red) gives way to a clearer one for this one shot, and a light from the camera's side picks the two of them out.
- **A better angle, on every screen.** The camera is now beside Hawthorne and a little behind him, so you see the blade go in and come out of his back, with Hak's face beyond. On an upright phone the shot used to be pulled back toward the door wall; it now stays inside the room. The shot is held a little longer, and the blade catches the light: bright steel, wet red.

## "Hello, Thomas": face to face
- **The reveal, then the conversation.** Hawthorne turns round in the dark, the lights slam on in his own eyes, and Hak is standing there. A beat later, on *"Hello, Thomas."*, it cuts out of his eyes to a face-to-face angle: over Hawthorne's shoulder, onto Hak's face.
- **Then shot and reverse shot.** Through what follows (*"Run all you like…"*, Hawthorne's bargaining, *"…Only blood."*), the camera sits over the listener's shoulder onto whoever is speaking, follows Hak as he walks up, and cuts when the speaker changes, with a slow push in on each line. Both angles stay on one side of the two of them, so neither swaps sides on screen. The shots stay inside the room on every screen, upright phones included.

## The Catharsis takes power after the time skip, not after the ship attack
- **While you're adrift in the pod (Chapter IV before the time skip), the galaxy is as Chapter III left it.** The Catharsis's transfer of power waits for the two-year time skip:
  - **The map:** systems and worlds keep their Chapter III owners and descriptions. Carax stays the Grek Empire's capital, not the Catharsis's.
  - **Space:** no Catharsis warships jumping you. Their worlds stay neutral and keep their traders, and their quests stay open.
  - **Diplomacy:** Am-Grek still rules the Grek alone (Archamus doesn't co-rule yet), and the Catharsis isn't locked as Chapter IV's story boss.
  - **Nostrapedia:** the Terra Imperia tab keeps its name and its Chapter III files.
- From the time skip on, it all switches to Chapter IV's, exactly as before. Under the hood, one rule (`cathEra`) now decides it everywhere, so they can't drift apart.

## Face to face with Hak, all the way through
- **The face-to-face camera now runs through all of Hak's scene, not just its first lines:**
  - **"Hello, Thomas" and the exchange after it:** shot and reverse shot.
  - **The beating:** *"This is for Janira Prime…"* to *"…every world you put in chains"* is shot over Hawthorne's shoulder onto Hak's face, so the blows come straight at you.
  - **The throat-hold:** *"Shh. Don't talk…"*, *"Sevirrus."* and *"He never left…"* look down over Hawthorne's shoulder, as he's held off his feet, onto Hak's face as Sevirrus comes up in him.
  - **The kill** keeps its own angle, beside them.
- **No more dropping back.** In the pause after each line, the camera used to fall back into Hawthorne's eyes or to the old fixed angles. It stays face to face now.
- **It follows them up and down,** from Hawthorne on his knees to Hawthorne lifted by the throat, and it takes each blow's shake.

## The Armor of Thomas Hawthorne
- **A human who beats Hawthorne on Mercury takes his armour.** After his death, once the Federation is restored: *Taken from Mercury · THE ARMOR OF THOMAS HAWTHORNE*.
- **Armor of Thomas Hawthorne:** the Grand Imperarch's navy and steel-blue parade plate. Human only, level 30. Takes 52% off every hit, +70 max health. That's a step above the Nostra exo-armour (50%, +50) and below the level-90 endgame sets.
- It's a full suit, like the other species' sets. If nothing better is on it goes straight on; otherwise it waits in your bag (Inventory → Equipment).
- **Other species don't get it.**
- **Saves that beat Hawthorne before this existed** find it in their bag the next time they're played (humans only), once (`ch3.hawArmor`).

### Hawthorne's death cutscene — remade from scratch
- "The End of the Grand Imperarch" is now a shot-by-shot film instead of the old beat sequence: 27 shots, each with its own camera framed on where the actors actually are, cutting on the voice lines (timed from the clips themselves).
- Mercury: a camera running backwards ahead of Hawthorne as he flees, over his shoulder for "Stay back!", low on the walking red-eyed wanderer, side-on as he goes down hard and gets up, a split-second look back with it right behind him, a close-up for "What ARE you?!", then the bunker wide as he gets in and it keeps walking.
- The bunker: his back to the door in the failing red light, the lights slam on over his shoulder to reveal Hak, "Hello, Thomas." in close-up, shot/reverse-shot through the talk, varied angles through the beating, the throat-hold against the door, Sevirrus, a clearly visible blade, and the door opening on the wanderer's silhouette.
- Lighting fixed: no more white-out shots. The sun sits high and off the line of the chase, the old stage key light no longer floods the bunker, and close-ups are no longer blown out. Removed the old floating red flags and the red ring.
- Hak's subtitles have their own gold colour; they turn Sevirrus-red while he's channelled.
- Fixed light shafts never appearing (a comment was swallowing the code that added them), which also stopped a per-frame error in the bunker.
- Skip works in the new cutscene. Works framed for upright phones too.

### Archamus' voice slots (the pod landing)
- Archamus' 7 lines over the fallen wanderer are ready for voicing: `assets/audio/archamus_ch4/VOICE_SCRIPT.md` lists them as CH4ARCHAMUSPOD1–7 (pack: `data/podArchVoices.js`).
- Once recorded, they play with the subtitles and the scene waits for each line to finish. Until then, subtitles only, as before.

## Archiostal rebuilt: the Seven Wards
- **Archiostal has a new shape.** The old single ring of forest is gone. The station now spreads out like a great flower, in the spirit of the big galactic hub stations of classic space opera:
  - **The Sanctum Ring** at its heart: a band of hull, glazed over, with the gardens (forest and a winding lake, lamps among the trees) on its inner face and gold rims either side.
  - **The Seven Wards:** seven long arms, each a city of its own, fanning out from the ring and curving gently forward like petals. Their hulls are lit with thousands of windows, warm gold and teal, with teal-lit edges, a skyline of towers along their backs and a light at every tip. Ward 01 Command & Cybernetics, 02 Bio-Dome & Botany, 03 Geo-Quantum, 04 Gravity Habitation, 05 Fusion & Life Support, 06 Nanomedical, 07 Logistics & Transport.
  - **The Spire of Archamus** rising from the centre into the flower, gold-banded, with a seven-sided gold crown and Archamus's light at its tip.
  - The whole station still turns slowly, as before.
- **At war, the Wards close.** While you're at war with whoever holds Archiostal (and haven't taken it), its seven arms slowly fold shut round the Spire, and they open again once the war ends. Docking still works, so you can still reach the leaders' hall.
- **Lore:** the Malana Prime system and the Grek species pages describe the Wards, the Sanctum Ring and the Spire.
- The main-menu backdrop shows the new station too, sized to match.
- **Fixed: docking at Archiostal no longer sets you down on snow.** Docking always lands you at the gardens' "north pole", and the gardens used the normal planet colours, polar ice caps and snowy peaks included, so you stepped out onto white ground. Under an artificial sky there's no ice: the poles and high ground are pale highland meadow now.

## Inside Archiostal: a space station, not a planet
Docking used to drop you onto what was really a small green planet: open hills, a planet sky, nothing to say you were aboard a station. The gardens are now the floor of the Sanctum Ring.
- **The ring overhead.** Ahead and behind, the far side of the ring curves up out of the haze, over your head and back down: its gardens, its winding river, other districts' towns, the Ward transit line and the hull walls along its edges. At the centre hang the hub, its spokes and the **Spire of Archamus**, gold-banded, its light at the tip.
- **Space beyond the glass.** The planet sky is gone: above the haze there's black space, stars and a faint galactic band, and **Malana** hangs half-lit beyond the canopy.
- **Walls and canopy.** Two great hull walls lean in along both sides of the valley, forty decks of lit windows high, with gold-capped buttresses, lamps and teal light strips. The ribs and mullions of the glass canopy arch between them. The walls are solid: you can't walk out of the ring.
- **Look up.** Inside Archiostal only, drag the camera further down and it drops behind you and tilts up, so you can look straight up at the ring, the hub and the Spire. Everywhere else the camera is unchanged.
- **Landing pad.** You set down on Dock Seven: an octagonal deck with painted gold and teal markings, a ring of light posts and a sign (*ARCHIOSTAL · THE SANCTUM RING · DOCK SEVEN*). A paved, lamp-lit walk leads from the pad to the temple city's gate.
- **The Ward transit.** A monorail on pylons runs the length of the ring, with a three-car train gliding back and forth and a platform whose sign lists all seven Wards.
- **Traffic.** Shuttles cross the habitat in their lanes, with nav lights.
- **Landscaped ground.** The gardens are meadows, groves, low hills and lakes now, never mountains, so nothing pokes through the walls. The station air is a cooler blue-grey haze, clear enough to see down the ring.
- Day and night still turn: at night the ring overhead dims with everything else.
- Scanner name: **The Sanctum Ring** (it was "Garden Station").

## Residents with real personalities, drinks, the Low-G Lounge, and guild dungeon parties

### They have personalities now, and they talk like people
- **Every resident has a personality, written or not.** Residents you never described used to have no personality at all. Now each one gets a temperament (sometimes two: shy, bold, funny, grumpy, kind, sarcastic, cheerful, calm, curious, dramatic, lazy, charming, proud or loyal), something they love, a job they had before (miner, freight pilot, medic, soldier, trader, ship's cook, teacher, farmer, smuggler, engineer, pilgrim or musician) and sometimes a catchphrase. Villains lean grumpy, proud and sarcastic; heroes lean kind, loyal and cheerful. It's worked out from who they are, so it never changes on its own. Anything you write in their personality box takes over the parts it covers.
- **They talk normally.** The old lines read like a chat window ("o/", "brb food", "gtg", "lag is real today"). A new speech pack (`data/resTalk.js`) gives them natural, in-world lines for greetings, goodbyes, musings, work, trading, gifts, level-ups, travel, fights, follows and conversations between two residents, written for each temperament. A grumpy miner and a cheerful pilgrim no longer sound the same.
- **They talk about themselves.** Idle chatter includes memories of their old job ("Ten years with a drill in my hands...") and the thing they love. A new **Tell me about yourself** option in the talk menu has them introduce themselves in their own voice. **What are you up to?** shows their personality, including their old job.
- **The older lines are cleaned up when they're spoken**: chat-speak becomes proper speech ("gtg" → "I have to go"), sentences start with capitals and end with punctuation, and lines about servers, lag, logging in or "pm me" are never picked.
- The cheesy add-ons ("um...", "Ugh.", "✨", "*yawns*") are gone. Speaking styles (formal, pirate, few words, loud, poetic) and catchphrases still apply.

### Drinks at the bar (Chapters II–V)
- **Every bar pours real drinks**: the Salt Lantern (from Chapter II), every world's cantina and the Low-G Lounge. The menu has water (on the house), the local ale and spirit (Grek root ale and Malana honey mead, Steca fire-rum, Erisian frostwine, Harbour lager...) and the house special. Each one gives back a little health.
- **They go to your head.** Tipsy, then drunk: the screen swims and the colours drift, the camera rolls, and your feet wander off course. Then wasted: the bartender cuts you off and offers water. It wears off over a couple of minutes, and water helps.
- Residents nearby raise a glass when you drink.

### The Low-G Lounge (Archiostal, Ward 04)
- **A nightclub at the Ward 04 concourse**, just east of the landing pad in Archiostal's gardens. It has a neon sign, a dance floor of lit tiles that chase the beat, a DJ at the decks between speaker stacks, a mirror ball, sweeping lasers, a bar with glowing bottles and lounge seats by the door. Dancers fill the floor.
- **The gravity is turned down inside**, so your jumps float.
- **Residents party there after clearing a dungeon.** After a successful run (yours with them, or one of their own while you're away), they head to Archiostal to celebrate for about half an hour. You'll find them inside, already a drink or two in: dancing, ordering rounds, telling each other about the boss they killed. The Wanderers screen and the galaxy map say where they are ("celebrating at the Low-G Lounge on Archiostal").

### Drunk residents start fights
- Residents in a bar or the club drink. Drunk, they walk unsteadily and say drunk things ("You’re my besht friend. Did I tell you that?").
- **Once they're drunk they look for trouble.** If anyone from a guild or empire they're at war with is there at the same time, they go straight for them, and their guilds pile in. Otherwise they pick on a regular: the cantina crowd or the club's dancers square up and fight back, and the bartender or bouncer shouts at them to take it outside. A fight sobers them up a little.

### Guilds: lead them, or be led
- **If you lead a guild**, your guildmates take orders from their talk menu: **Follow me**, **Wait here**, **You can go now**, or **Guild, follow me!** for every guildmate around. Followers go where you go, to other worlds and **down into lairs**. On each new floor they regroup beside you, and they go after the floor's matriarch and anything hostile.
- **If you're a member**, guildmates on a world with a lair will come and ask you along ("We’re going into the Hollow Burrow (level 24). Coming?"). You can also ask them yourself ("Want to run a lair together?"). Say yes and they lead you down. When a floor's matriarch falls they make for the way down, and once you're with them they take the whole party to the next floor. At the lair's heart they fight the boss with you.
- **When the boss falls**, everyone who came down with you counts the clear and heads off to celebrate at the Low-G Lounge. Join them.

### Your guild stays within reach
- **Guildmates no longer wander off across the galaxy.** Residents in *your* guild keep to your star system and the 5 nearest systems with worlds to land on. You're never stranded far from the people you count on, which matters most with Sol's missions.
- **Move on and they follow.** Warp somewhere new and any guildmate now out of range warps in to a world near you; the galaxy map shows them "warping to …" for a minute or two. Guildmates already in range carry on from where they are.
- **Shot down, they respawn near you**, not on their species' homeworld across the galaxy.
- **Their own dungeon runs** pick lairs within that range. **Their Lounge parties** only pull them to Archiostal when Malana Prime is in range; otherwise they stay close and celebrate once you're back near Malana.
- **Residents of other guilds** (and those in no guild) roam the galaxy and its dungeons as before, however far away.

## Game talk, smarter residents, and smarter fighting

### Residents talk two ways now, and the second way is LOUD
- **Game talk is back, turned up to eleven.** As well as speaking plainly, residents talk the way players do in a zone chat: lowercase, "o/", "lmao", "gg", "LET’S FUCKING GOOO", over-the-top boasts and trash talk, and plenty of swearing. Each resident leans one way or the other, from their personality: most are loud chat-heads, some mix the two, a few stay proper (anyone formal or poetic barely does it at all; anyone described as "casual slang" does it constantly).
- **A new dialogue pack of 2,610 lines** (`data/resGame1.js`–`resGame9.js`). That brings residents to **5,209 lines** in all (with the 1,755 older everyday lines, the 496 plain-speech lines and the 348 war lines).
- **Swearing.** The switch in **Pause → Resident empires** now reads **Residents swearing (everywhere)** and covers everything they say: chat, speech bubbles and conversations, not just their fights. Off, the words become #@!%.

### Smarter: they react to what's happening
- **Your moments:** they cheer your kills ("NICE KILL"), your level-ups ("DING!! LV 34!! SO PROUD") and boss kills, and mourn (or mock) your deaths ("press F for you"). Someone else often chimes in.
- **The fight:** a boss nearby gets "BOSS UP!! everyone on it" and "dodge the slam, DODGE THE SLAM".
- **The world:** storms rolling in, nightfall and sunrise, the kind of world they're on (lush, desert, frozen, toxic, lava, barren, Archiostal's gardens), and named worlds (Earth, Mars, Venus, Aridaxx, Eris, Malana, Carax, Janira Prime and more).
- **You:** standing still too long ("is {you} asleep standing up"), your jetpack, swimming, being drunk, no armour versus endgame drip, being far below or above their level, your reputation (hero, neutral or villain), your crew (Orion, Nico, Khazglar, James), your role in their guild, and your wars (at war, won, peace).
- **Themselves:** lines for each of the 14 temperaments in game talk; their own people and everyone else's ("Chompy throw the best parties, period"); the story by chapter and the big names (Hawthorne, Zark, Am-Grek, Hak, Sevirrus, Archamus, James); their own empires; jokes; level milestones.
- **Fights, lairs, the bar and conversations** all get game-talk versions: engage, hit, kill, dodge, low health and victory barks; lair invites, floors, the heart, wipes and loot; orders, toasts, drunk rambling, brawls, the Lounge; and over a hundred new back-and-forths between two residents.

### Smarter fighting
- **Residents surround what they're fighting** instead of queueing up behind each other: each takes their own side of it.
- **They dodge.** When a creature is about to strike they dive clear (a lunge sideways with a roll), and now and then sidestep anyway.
- **Rage abilities in their own style.** Every blow fills their rage; when it's full they unleash:
  - Grek **Root Slam**, a ground-shaking blow all around them.
  - Chompy **Tusk Rush**, charging through the pack.
  - Erisian **Frost Nova**, which slows everything it touches.
  - Human **Overclock Barrage**, eight shots spread across the pack.
  - Taredesiban **Teal Blade Dance**.
  - Oilkoumene **Dragonfire**, a cone of flame.
  - Villains often go **Bloodrage** instead (a frenzy of faster blows).
  - Heroes sometimes call down the **Light of Archamus**, which also heals you if you're close.
  - Pontifexes deliver **Pontifex Judgement**; fighters who love brawling spin a **Whirlwind**.
- **Your crew too.** They walk in a **formation** around and behind you, facing the way you're going, instead of following in single file. They **dive clear** of strikes, and when their rage fills they unleash their signature: Khazglar **Earthbreaker**, the ice mages **Blizzard**, Nico **Bullet Storm**, rifles **Overwatch**, the blockade's leaders **Warlord’s Roar** (which throws enemies back), everyone else **Whirlwind**. Fallen companions' versions become **Blood** abilities.

## Trading and the zone chat, MMO style

### Trading with residents
- **They come to you.** Now and then a resident walks over ("wts obsidian, you buying?") and a request pops up at the top of the screen: **Vela wants to trade with you · Obsidian and Metal plate for your Frost crystal · Accept / Decline**. It declines itself after 15 seconds.
- **Or you go to them.** **Trade…** is in every resident's talk menu now (it replaces the old fixed "Buy 3 Stone" offer, and villains trade too). You can also type `/trade Name` in the chat, or just ask them ("Vela, wanna trade?").
- **The trade window** has both sides. Tap things in your bag to put them on your side, add units (−10 / +10 / +50), and tap their goods to ask for them; tap anything on either offer to take it back off. A bar shows how the two sides compare, and the resident reacts as you build the deal ("Close. A little more?", "lmaooo no", "That’s generous. Deal!").
- **Haggle** and they make it work: if you're short they name the extra units they want, and if you're overpaying they throw in units of their own. **Accept trade** lights up once they're happy. The swap is logged in the chat (*⇄ TRADE · You and Vela: gave 3 Frost crystal · got 1 Obsidian, 1 Metal plate, 5 units*).
- **Everyone bargains differently.** Heroes and kind residents go easy, villains drive a hard bargain, residents who love trading haggle harder, proud ones want a bit more, and your guildmates give you a discount.
- **What they carry** depends on their level (ores, ingots, crystal, metal, obsidian, med kits, warp cells and more) and changes every half hour. What you trade them stays in their stock.

### The zone chat
- **Press T** (or **/**, or tap the new **CHAT** button) and type into the zone chat.
- **Say a resident's name and that resident answers you, and only them.** The others leave it alone ("Vela, where are you?" → *Vela: I’m on Malana.*). Messages that don't name anyone get no answers, apart from the odd "who are you talking to?".
- They understand the same things as **Ask something…**: places, leaders and bosses, species, the war, tips, trading, how you're feeling, who they are, what they're up to. Plus "where are you?", "wanna trade?" (they open a trade) and, if you lead their guild, "follow me".
- **`/w Name message` whispers** to a resident anywhere in the galaxy, and they whisper back from wherever they are (*Odo (whisper): deciding who to backstab next*). `/help` lists the commands.
- Your messages show in gold, whispers in violet, trades in green.

## Crowds, crime, the wanted level and prison (Chapters II–V)

### Busier cities, built to stay fast
- **Crowded capitals:** Alphinos (90 people), Karribassa, Malana, Archiostal and Carax (60 each; Carax's Grek-era crowd, not Chapter IV's) now have real crowds, with **humans among the locals**: about three in ten.
- **Earth's cities have people now:** New York (70, every skin tone), **New Kingston (55, Black Jamaicans)**, New Tokyo (70), New Beijing (60), New Paris (60) and New Cairo (55).
- **Ad-Nostra's streets** have 40 people, mostly Black South Africans, from Chapter II on.
- **Performance-friendly by design.** Every citizen is just a few numbers walking about. Only the nearest wear a full animated body, from a small reusable pool (about 18 on computers, 6 on phones). The rest are simple silhouettes drawn all at once, and far ones barely update. Phones get about a third of the crowd. The capitals with crowds replace their old 14 or 20 full-body strollers with this.

### Menace or hero
- **Citizens can be hit and killed** (your melee; the rifle never auto-aims at them). Hurting one is assault; killing one is murder, and costs you heroism (more for someone homeless). Some citizens fight back; the rest scatter in a panic.
- **Killing sprees:** kills close together call out **KILLING SPREE ×3, RAMPAGE ×5, MASSACRE ×8, UNSTOPPABLE ×12, GODLIKE ×20**, with more villainy and more heat.
- **The homeless** sit on the pavement in every crowd (about one in sixteen people). Walk up and press E to give them 5, 20, 50 or 100 units. Your heroism grows (more for more, the first few times each), they thank you, and hero residents nearby notice.
- **Rage bait (Y, or TAUNT on phones):** mock the local faction to their faces. A few of them come at you, and the law takes note: more so if you're at war with them through Diplomacy.

### Wanted: GTA-style stars and a bounty
- **Heat and stars:** crimes raise your heat; heat becomes **1 to 5 stars**, each harder to earn and worse to have (20, 60, 130, 230 and 370 heat), shown under the minimap with your **bounty**.
- **Who comes:** Federation troopers on Earth and in Africa, Imperial guards on Chompy worlds, Temple wardens on Grek worlds, House wardens on Erisian worlds, Republic guards on Timpur, enforcers under Terra Imperia. At 1 star they come with batons; from 2 stars with rifles. There are more of them, faster, tougher and quicker on the trigger with every star (up to 12 at once; 7 on phones).
- **Losing them:** get out of sight long enough and you lose a star at a time (the stars flash while they've lost you); the higher you are, the longer it takes.
- **Your guildmates** have your back against the law. Hero residents won't fight it, villains will.

### Busted: prison
- **Going down while the law is on you** gets you **BUSTED**, not a blackout. You're fined a tenth of your units and wake in a cell in a detention block nearby, with a sentence that grows with your stars (about 25 seconds at 1 star, about 5½ minutes at 5).
- **Serve it:** the sentence counts down, and sleeping on the bunk (E) passes 30 seconds at a time. When it's done you're released with a clean slate.
- **Or break out:** pick the cell lock (E at the door; stop the pin in the gold, three times, with a smaller zone the higher your stars). Then fight past the armed wardens to the way out. A slip costs 10 seconds, and getting caught mid-breakout puts you back in the cell with 30 more. **Out, the hunt carries on where it left off, a star higher** (at least 3).

### Residents live by it too
- **Their alignment moves with what they do:** killing citizens, giving to the homeless, taunting the locals. When they cross into hero or villain, the chat announces it (*⚖ Odo is now an Awakened Villain*).
- **Villains go on killing sprees** in crowds ("killing spree incoming lmao"), get **wanted** themselves, and the law comes for *them*. When the law gets them they're busted and gone for a while.
- **Heroes give to the homeless.** Non-heroes **rage-bait the locals** in the zone chat.
- **Bounties:** a wanted resident's talk menu has **Bring them in · bounty N units**. Win the scuffle and you claim the bounty and some heroism; lose and they get away.

None of this runs in New London, inside a lair, in a cutscene or during any scripted scene, so the main quest is never interrupted.

### Phones
- **The new buttons and readouts have their own place on phones**, clear of the stick, the action buttons and the minimap. Held upright: CHAT, TAUNT and the wanted stars in one row on the left, under the health bars and clear of the hotbar (higher up on small phones like the iPhone SE, clear of the action prompt). Held sideways: CHAT and TAUNT at the top centre, with the stars just under them. The trade request and the prison readout shift to suit.
- **The chat box opens at the top of the screen on touch screens**, so the on-screen keyboard can't cover it, with 16px text so phones don't zoom in.
- **Bigger tap targets** in the trade request, the trade window and the lockpick.
- **CHAT, TAUNT, the trade request and the lockpick answer the moment you touch them**, the way the game's own buttons do (the lockpick's timing especially).
- The CHAT button hides while you're in prison.
- **No more accidental presses after a tap.** Buttons that act the moment you touch them (Accept on a trade request, the minimap, CHAT) used to open something under your finger, and the phone's follow-up click could press whatever was there, such as a button in the trade window. That follow-up click is now ignored when it lands on something other than what you touched.
- **The trade window's totals and Haggle / Accept trade / Cancel stay pinned to the bottom** however long the lists get, so on a phone held sideways they're never off screen. Sideways, the window is also more compact.
- **The phone layouts actually apply now.** Some of them (the trade request's place when held sideways, and the trade window's spacing) were being overridden by the normal rules and never showed.
- **The prison readout** sits under the health bars when held upright, rather than over the objectives.
- **Held sideways, the zone chat sits at the top centre**, under CHAT and the wanted stars, instead of on top of the movement stick.

### Archamus is voiced (the pod landing)
- Archamus' 7 lines over the fallen wanderer are now voiced. The recordings (CH4ARCHAMUSPRESKIP1–7) are packed into `data/podArchVoices.js`, which the scene already loads, so the lines play out loud instead of showing as subtitles only. The source MP3s sit in `assets/audio/archamus_ch4/`.

### While you slept: the two years (Chapter IV)
- Straight after Archamus finds you, the narrator tells the two years you missed over a map of the galaxy: every empire's space in its own colour, with its name across it. Human Federation of Sol (blue; it holds Sol, so the Erisian Empire isn't shown), Chompy Empire (purple), Republic of Timpur (cyan), Grek Empire (green) and the Catharsis (red).
- The Catharsis starts as the Grek's small puppet round the core, sacks Carax, then takes the galaxy system by system. The Grek and the Chompy take ground back, lose it, and take it again, until the Catharsis holds every Grek world but Malana. A counter keeps score for each empire, and the year runs from 2125 to 2127.
- Ten lines, voiced (`data/skipNarrVoices.js`, CH4NARRATOR1–10; script in `assets/audio/narrator_ch4/VOICE_SCRIPT.md`). The short lines ("And clashed.") hold until the map has played out. Tap or Space for the next line; Skip ends it.
- The time skip happens here (`ch4.timeSkip`), so the galaxy is the Catharsis's from then on. Replays from Cutscenes (*While you slept*), and `?ending=timeskip` plays it from the title.

### Waking on Archiostal: Am-Grek, and the voice (Chapter IV)
- After the two years, you wake on a stone bier in the Sanctum Ring of Archiostal, the Grek's garden station over Malana: lawns, old trees and a lake under a golden-ribbed glass dome and a false sky, Grek wardens standing round you. Am-Grek, High Hierarch, has his back to you; he turns, comes to you and tells you what you missed. You stand, and the camera climbs out through the dome as the false sky goes dark and a red glow waits beyond it. This replaces the To be continued card after the pod.
- Ten lines for Am-Grek, voiced (CH4AMGREK1–10, `data/amGrekVoices.js`, script in `assets/audio/amgrek_ch4/VOICE_SCRIPT.md`). Skippable.
- Then you're playing, on Archiostal, by Archiostal's temple city (the save picks up there; `ch4.amgMet`). A few seconds later the HUD flashes and turns blood red (`SOMETHING HAS FOUND YOU`), and a voice with no name, **????**, speaks ten lines while you walk (voiced: CH4MYSTERIOUSVOICE1–10, `data/zarkWakeVoices.js`, script in `assets/audio/zark_ch4/VOICE_SCRIPT.md`). It's Lord Zark; nobody says so. Quitting partway picks up at the next line (`ch4.zarkI`, `ch4.zarkHeard`).
- A save made between the two years and Am-Grek wakes on Archiostal first. Replays from Cutscenes (*The last garden*); `?ending=amgrek` plays it from the title.

### Archamus on Archiostal (Chapter III)
- In Chapter III, Archamus stands in the gardens of Archiostal, hooded and glowing faintly gold. Speak to him and he sends you away, voiced (`data/archCh3Voice.js`): it's too soon to meet him.

### Meet Archamus (Chapter IV's first quest)
- After waking on Archiostal, the objective is **Main quest · Meet Archamus in the gardens of Archiostal**. He stands where he stood in Chapter III, and this time he talks: ten cryptic lines (CH4ARCHAMUSMEET1–10, `data/archMeetVoices.js`, script in `assets/audio/archamus_ch4/MEET_VOICE_SCRIPT.md`; subtitles until recorded). The quest completes when he's done (150 XP, `ch4.archMet`); after that he only repeats his last line.

### Chapter IV fixes: objectives, an invisible wanderer, and the Grek walk
- **Chapter IV has its own objectives.** It was showing Chapter III's list (Escape New London, Defeat James Brown, Warp to another star system, Explore the galaxy). After the two years it now shows **Main quest · Meet Archamus in the gardens of Archiostal**, then **Explore Archiostal** once you've met him. The pod keeps its own objectives; Chapter V is unchanged.
- **You're no longer invisible on Archiostal.** You were hidden in space and aboard the pod, and that carried through Archamus, the two years and Am-Grek onto Archiostal. Waking up now always shows you.
- **The Grek walk.** Their model is one flat body of parts, so the game couldn't find arms and legs and every Grek glided about stiff: townsfolk, city crowds on Malana, Archiostal and Carax, quest givers, wardens, Am-Grek, residents. They now get shoulders and hips like the playable Grek, so they swing their arms and walk, on every planet.

### Blood red planets, no more sliding cylinders, companions keep up, and you never vanish
- **Chapter IV's blood red reaches the ground.** Once the interface has turned red (Chapter IV after the voice finds you, and Chapter V's Blood Red style), every planet and station you stand on goes red with it, like the menu's red landscape: a black-red sky, blood red haze that still follows day, dusk, night and storms, a red sun and red ambient light, and darkened seas. The world's own colours come back the moment the red goes.
- **The coloured cylinders are gone.** City crowds drew everyone beyond the nearest few as stand-in capsules in their clothes' colours (the blue and green ones sliding about on Archiostal and Malana). Only real, animated people are drawn now, and more of the crowd near you get real bodies.
- **Companions keep up.** Everyone in your party loads at once when you arrive (one after another left the last of a big crew minutes behind, so they seemed not to come), and anyone who falls far behind catches up sooner. This is the same for every companion in Chapters III, IV and V.
- **You never vanish.** Whenever you're on foot or aboard (not driving), you're shown, whatever a cutscene, the pod, a landing or space left behind.

### Planets keep their own colours
- The blood red stays on the main menu (and the interface's red in Chapter IV). Planets and stations no longer turn red: they keep their own skies, haze and light.

### Archamus' projection: the ships that never came back, and Josiah Williams II (Chapter IV)
- **Straight after the meeting, Archamus shows you the galaxy.** He goes on talking, and a projection of the Milky Way rises inside the normal dialogue box, above his words, with no cutscene. It is the galaxy map's own Milky Way and star systems, in a flickering hologram blue, turning slowly, and it moves to whatever he's talking about on each line: Sol and Archiostal ("you are here"), Catharsis space glowing red at the core and spreading over the old Grek ring, ships flying in and their lights going out ("none returned"), the carapace, and finally Earth.
- **Twenty lines** (CH4ARCHAMUSPROJ1–20, `data/archProjVoices.js`, script in `assets/audio/archamus_ch4/PROJ_VOICE_SCRIPT.md`; subtitles until recorded). While you slept, ships went into Catharsis space and none came back. The Catharsis' carapace can't be shot by your ordinary rifles. A man on Earth knows where they are: **Josiah Williams II**, who fell into a deep depression two years ago after Terra Imperia killed his father during its occupation of Earth.
- **New objective:** after **Meet Archamus**, the main quest is **Find Josiah Williams II on Earth** (it replaces Explore Archiostal; `ch4.archProj`). Talking to Archamus again shows Earth in the projection and repeats his last line. A save that met him before this update hears the projection the next time you speak to him.
- Josiah Williams II's Nostrapedia entry now mentions his father's death and his depression.

### Josiah Williams II, at his father's grave (Chapter IV)
- **Josiah is in the game.** Once Archamus has sent you, land anywhere on Earth and Josiah Williams II is standing near your ship, on dry, level ground away from the trader's stall, at a headstone: *JOSIAH WILLIAMS · Beloved father · Taken by Terra Imperia during the occupation of Earth*, with flowers someone keeps bringing. He uses his Nostrapedia model (`data/cpJosiah2.js`).
- **He looks the way he feels.** From a distance he stands still with his head bowed over the grave and his arms hanging. Come within a few metres and he slowly turns to you and half lifts his head; walk away and he turns back to the stone.
- **Nine lines** (CH4JOSIAHMEET1–9, `data/josiahMeetVoices.js`, script in `assets/audio/josiah_ch4/MEET_VOICE_SCRIPT.md`; subtitles until recorded): he isn't interested, recognises the look of someone who came back from somewhere, tells you about his dad and the door-to-door raids, says he isn't broken, just finished, refuses to talk about the dreams, and asks you to leave him with his father.
- **Objectives:** Find Josiah Williams II completes (150 XP, `ch4.josiahMet`) and the main quest becomes **Bring Josiah Williams II back into the light**. Talking to him again repeats his last line.

### Archamus names your own homeworld
- In the projection, Archamus' third line used to say "Here is Sol, where you were born" whatever your species. He now names your species' homeworld, and the hologram flies to it and marks it **YOUR HOME**: Sol for a Human, Eris (at the edge of Sol) for an Erisian, Aridaxx for a Chompy, Tamez Prime for an Oilkoumene, Timpur Prime for a Taredesiban. For a Grek it is Malana, which Archiostal circles: "You never truly left home."
- The recorded line 3 is the human one; the other five show as subtitles until recorded (names in `assets/audio/archamus_ch4/PROJ_VOICE_SCRIPT.md`).

### Human faces from the story, and armour sets
- **Faces.** A human wanderer's face was a plain sphere with dots for eyes. Appearance → **Face** now offers faces modelled on **Darius**, **Hawthorne**, **Orion** (cybernetic eye included), **Croxian** and **Malia**: their own face, eyes, brows, nose, lips and ears, taken from their models and coloured with your skin tone. **Classic** keeps the old face. A wanderer who never picked one gets Darius (male), Malia (female) or Orion (non-binary), so existing humans look better straight away.
- **Theirs hair.** A new first hair style, **Theirs**, gives you the hair that goes with the face: Darius's and Hawthorne's swept hair, Orion's and Croxian's short brushed hair, Malia's swept crown and braids. It's the default for new humans; existing wanderers keep their hair. Hair colour still applies.
- **Beards.** With Facial hair on, Hawthorne and Orion wear their own beards; the other faces borrow Hawthorne's, shaped for these faces.
- **Armour sets.** The Spacesuit tab is now **Outfit**: the Spacesuit, or **Federation plate** (Darius's), **Imperia plate** (Hawthorne's, black and crimson), **Pontifex armour**, **Mascar armour** (Croxian's), **Orion's kit** or **Malia's kit**. Each is that character's own armoured body, without their weapon or head, with your face and hair on top, and it walks and animates like the suit. The first armour and trim colour keep the outfit's own colours; the rest repaint it. Suit design and visor apply to the spacesuit only.
- Residents copied from a wanderer get the same face and outfit. Equipment you wear (helmets, chestplates and so on) still goes on over any outfit.

### Phones, and the back of your head
- **Hair all the way round.** With **Theirs** hair, the back of the head was bare skin (their models only have hair on top and in front), which showed whenever you wore an outfit. It's now covered, wrapping just past the ears, in your hair colour.
- **Outfits are light enough for phones.** Each outfit was hundreds of separate parts (the Pontifex armour about four hundred), each its own draw call. A limb's parts are now merged by colour into a handful of meshes (Federation and Imperia plate 18, Pontifex 37), with every bevel keeping its shade, so they look the same and cost far less. Repainting covers the whole outfit, each part at its own shade.
- **Faces load lighter on phones.** Instead of preparing all five faces at start-up, a phone prepares only the faces your wanderers and residents wear (and Hawthorne's, for the borrowed beard); any other face loads when you pick it.
- **Archamus' projection on a phone** is a little shorter, leaving more of the world on screen above the dialogue box.
- Checked on an emulated iPhone: the creator's Face and Outfit rows wrap and scroll, and the projection fits the dialogue box.

### Easter egg: Josiah Richards meets Archamus
- Bring **Josiah Richards** (Project BC) along in your party and speak to **Archamus** on Archiostal, in any of Chapters III–V, and a hidden conversation plays instead of his usual one: sixteen lines between the two of them. Josiah calls Archamus his son; Archamus tells him not to, and accuses him of tampering with the timeline ("One thread pulled in your world, and a hundred others unravelling to match it").
- Josiah lets slip, quietly and without naming either of them, that when he reset Laniakea he made two eggs, one of light and one of dark ("Every government needs a conscience and an opposition. I simply… filed them"): the Prime Good and the Prime Evil. He mentions Archamus' brother, never by name. It ends with Archamus warning you about him.
- Once per playthrough (`eggs.josArch`); afterwards Archamus talks as he normally would. Voiced by EGGJOSARCH1–16 once recorded (`data/josArchVoices.js`, script in `assets/audio/easter_eggs/JOSIAH_ARCHAMUS_SCRIPT.md`); subtitles until then.

### Easter eggs: Lord Sevirrus meets Hak, and Archamus
- **Sevirrus and Hak.** Bring **Lord Sevirrus** along and speak to **Hak Chompjak V** (in Karribassa in Chapter III, after you've met him; in Alphinos in Chapters IV and V) and the boy meets the emperor he becomes. Eighteen lines: Sevirrus mocks the spectacles and tells him to kneel; Hak tells him he wore that name for fifty years, that Arixal will break him at Alphinos in front of their mother, that the voice calling him its prince lied, and that he still says Damix's last words back to him every morning. "Everyone kneels. I said that on Carax. Then I knelt, and I am still kneeling." It ends on the glasses: "Every day. That is why I wear them."
- **Sevirrus and Archamus.** Bring Sevirrus to **Archamus** on Archiostal (Chapters III–V) and the Prime Good meets his brother's handiwork. Fifteen lines: Archamus calls him Hak Chompjak (the same person, three hundred years earlier); the Prince of Zark was never chosen, only available; Zark gave him a leash and painted it gold; and one day an old emperor in blue glasses will kneel in Archamus' garden and ask him to forgive a boy named Sevirrus. Archamus hasn't decided whether he will.
- All the hidden conversations now share one system: each plays once per playthrough, in place of that conversation. If you bring both Josiah Richards and Sevirrus to Archamus, Josiah's plays first and Sevirrus's the next time. Scripts in `assets/audio/easter_eggs/` (SEVHAK1–18, SEVARCH1–15); subtitles until recorded.

### Where Hak is: Karribassa, then Alphinos
- **Chapter III: Karribassa.** Hak used to stand before the Hall of Oaths only for his two story conversations. Once you've met him he now keeps court there for the rest of Chapter III (except while he's out fighting at your side in the blockade), with his guards, and greets you when there's nothing more to say: "Karribassa remembers its friends, and the Hall of Oaths keeps its doors open for you."
- **Chapter IV: Alphinos.** After the two years he stands on the steps of the Imperial Palace in the heart of Alphinos, on Aridaxx, facing the grand avenue, with two lines of his own (CH4HAKALPHINOS1–2, `data/hak4Voices.js`, script in `assets/audio/hak_ch4/ALPHINOS_VOICE_SCRIPT.md`; subtitles until recorded).
- **Chapter V: Alphinos.** As a leader he now stands on the palace steps too, instead of beside wherever you set down on Aridaxx (the spaceport).
- Land elsewhere on Aridaxx and you're told he's in Alphinos and to fly to the city. Bring Lord Sevirrus to him in any of these places for the hidden conversation.
- Fix: Hak's first spot in Alphinos was 40 m from the city's heart, which is inside the Imperial Palace (a ziggurat 140 m across); he now stands outside it, on its steps.

### Easter egg: Javek meets Hak
- Bring **Javek** along and speak to **Hak Chompjak V** on the steps of the Imperial Palace in Alphinos, in Chapter IV or V, and a hidden conversation plays: the last leader of the Grob, whom Hak's ancestor Shakhak broke at Steca, meets the emperor in matching glasses. They argue over whose glasses they are; Shakhak's "mercy" was arithmetic; Javek was at the back of Shakhak's funeral, and watched a boy on Carax before the crown ("I was almost proud." "Do not."); and by the law of the house of Chompjak they are still at war.
- **Two endings.** If Javek is still the fugitive, he offers a peace ("Two old monsters in matching glasses") and Hak lets him walk with you, with a warning about Steca. If he has fallen back into the machine-king, he refuses, and Hak answers with the law of Shakhak.
- Once per playthrough (`eggs.javHak`), sixteen lines. If Sevirrus is with you too, his conversation with Hak plays first. Script in `assets/audio/easter_eggs/JAVEK_HAK_SCRIPT.md` (JAVHAK1–19); subtitles until recorded. Hidden conversations can now be limited to particular chapters.

### Talking to residents: real conversations
- **Residents now hold a conversation.** Typed talk with residents (Ask something…, the zone chat, and /w whispers) used to give one answer per message and forget it; anything it didn't recognise got "I don't follow". Now each resident remembers, for a few minutes: what you were just talking about, the question they just asked you, what you've told them (your name, your mood, what you like) and what they've already said, so they don't repeat themselves.
- **Follow-ups work.** "why?", "really?", "what do you mean?" (they say it again, plainer), "and you?" / "hbu" (they answer the same question about themselves), "lol", "ok", "same", "true", "sorry", "I disagree", and a plain "yes" or "no" to whatever they just asked.
- **They ask you things back,** and listen to the answer: how you are ("not bad", "meh", "not much"), your favourite world, food, music or colour, what you do for fun, where you're from, your dream, what scares you, whether you explore, have a ship, a guild, pets, want another joke or a drink. "I'd say Malana, probably" is heard as "Malana". If they've just told you their favourite, a one-word reply is taken as yours.
- **About a hundred things they understand,** each with its own lines: greetings, how are you, what's up, their name, age, home, job, hobbies, favourites, food and hunger, drinks, music and singing, dancing, jokes (and "another one"), compliments, insults, swearing, love (kept friendly), friendship, "do you like me", "are you a bot", the meaning of life, dreams, fears, family, pets, weather, time, levels, gear, mining, ships, bases, guilds, money, gifts, being new, "I did it!", birthdays, being tired, goodnight, leaving and coming back, hugs, high fives, life advice, games, would-you-rather, secrets, belief, space, Earth, aliens, what they think of you or of another resident by name, and Orion, Nico, James, Darius, Vishara, Josiah and Javek. You can tell them your name ("call me Kai") and they'll use it, or tell them what you like or hate, or what you are.
- **When they don't know something** they pick up on it and ask ("Tacos? That sounds interesting. Tell me about it?"), then take your explanation in, instead of acting confused. Keyboard-mashing gets "did you sit on your keyboard?".
- **Over a thousand lines each way:** 1,086 spoken lines for face to face, 1,098 texting-style lines for the chat and whispers ("doing great ty! u?"), and 267 more in the questions they ask and their replies, by hero, neutral and villain (villains answer your answers in their own way). In the chat, residents who type like players use the texting lines for the whole conversation; the rest write properly. Their personality still colours everything (pirates, formal speech, catchphrases).
- Everything the game already answered stays as it was: places, bosses, species, the war, tips, trading, jobs, and anything about not being safe, which always goes straight to the support conversation.
- Lines: `data/resConvo.js` (loaded when residents are about), built from `nightmare/tools/res_convo/` (`python3 build.py`).

### Whispers: residents know real-world history
- **Whisper a resident a history question and they answer like an assistant.** “/w Vex who was Napoleon?”, “when did the Berlin Wall fall?”, “why is Magna Carta important?”, “tell me about the Incas”, “who invented the telephone?”, “fun fact about Cleopatra”. They give the gist first, the date if you asked when, why it matters if you asked why, and offer to go on.
- **Follow it up.** “tell me more”, “go on”, “what else” work through everything they know about that topic, a few facts at a time, and they tell you when they've run out; a bare “why?” or “when?” answers about the topic you're on. “teach me something” or “random fact” gets a fact from anywhere; “what do you know?” gets an idea of what to ask.
- **5,000 facts across 712 topics:** the ancient world (Egypt, Mesopotamia, Greece, Rome, Persia, China, India), the Middle Ages, the Renaissance and Reformation, exploration, the Enlightenment and revolutions, the 19th century, both World Wars and the Cold War, civil rights, decolonisation, presidents and leaders, scientists and inventors, the Space Race, artists, writers, composers and musicians, philosophers and religions, landmarks and wonders, countries, cities and geography, battles, prehistory and mythology, sport, and the modern world.
- **They don't make things up.** Ask about something they don't know (“who was Zorblax the Mighty?”) and they say they don't know rather than guess.
- **Framed by who they are:** heroes are warm (“Great question! Here's a quick overview:”), neutrals are matter-of-fact, villains condescend (“Knowledge is power. Here's some, free of charge:”), but the facts themselves are always said plainly, never cut short or restyled.
- Whispers only: face to face and in the open chat, residents are their usual selves. Safety still comes first, and in-game places, bosses and residents still get their in-world answers. The facts load with your first whisper (`data/resKnow.js`, built from `nightmare/tools/res_know/`).

### Archamus speaks: the meeting and the projection are voiced (Chapter IV)
- **Meeting Archamus in the gardens is now fully voiced:** all ten lines (CH4ARCHAMUSMEET1–10, `data/archMeetVoices.js`).
- **So is the projection of the Milky Way:** all twenty lines (CH4ARCHAMUSPROJ1–20, `data/archProjVoices.js`), from "Before you go. Look." to sending you to Earth to find Josiah Williams II.
- **He names your own homeworld out loud, whatever your species:** line 3 is recorded for Erisian, Chompy, Grek, Oilkoumene and Taredesiban as well as Human (CH4ARCHAMUSPROJ3_<SPECIES>, packed after the twenty main lines). Until now, non-human wanderers only saw that line as a subtitle.
- The recordings are kept in `assets/audio/archamus_ch4/`, and both voice scripts there are marked as recorded.

### Hak's rant at Karribassa is fully voiced (Chapter III)
- The missing line 11, "I will find you, Hawthorne. I will pursue you to Earth.", is recorded (HAKLOSESIT14) and fills its empty slot in `data/hakRantVoices.js`, so the rant no longer drops to a subtitle partway through.

### The Jewel of Archamus (Chapter IV)
- **Archamus gives you a ship.** Straight after the projection of the Milky Way he has five more lines, and gives you the **Jewel of Archamus**, the Grek's finest ship, built for him long ago and waiting beneath Archiostal. A save that has already seen the projection gets the gift the next time you speak to him. Fully voiced: CH4ARCHAMUSGIFT1–7 (`data/archGiftVoices.js`), all seven lines including the two about pets.
- **She replaces the pod**, and from then on she is your ship everywhere the Nostra was: landed on the ground, in orbit, in space, in a world's sky, and on the main menu. The prompt is now **Board the Jewel of Archamus**. She stays yours in Chapter V.
- **The best ship in the game:**
  - **Extremely fast:** over twice the Nostra's speed on the throttle (620 against 240) and on the pulse drive (19,000 against 9,000), and twice as fast in a world's sky.
  - **Extremely durable:** her hull and shields take under a quarter of the damage, and her shields come back twice as soon and over twice as fast.
  - **Hits extremely hard:** four gold cannons instead of two, firing faster (every 0.07 s) with faster bolts, each doing nearly four times the damage (42 against 11).
  - **Hyperdrive Mk III built in:** 25,000 ly of range without buying the upgrade.
- **Her look:** a long gold blade with black seams and stripes, five decks of lit windows down both flanks, mandibles past the needle nose, twin raked fins, four engines (two high on the tail, two on open-frame wings) and a main drive, her name in black on the nose, and a crystal of living light on her spine that breathes as she flies. Her own legs and ramp fold and lower like the Nostra's.
- **Five decks you can walk**, in ivory, white marble and gold, with candles in Grek alcoves:
  1. **Hangar bay:** the ramp, cargo, a little gold skiff hovering in its berth, and the crafting bench.
  2. **The Light Core:** a column of living light inside three turning gold rings (warp cells, hull and drive).
  3. **Crew deck:** bunks, the galley and the mess, where companions you've dismissed wait.
  4. **The garden:** a white tree of light on an island in a glowing pool, under a glass dome of stars, with flower beds and benches. Sit a while to restore your health, or light a candle to Archamus at the bow.
  5. **Bridge:** a great curved window, the pilot's seat, the holo-table and the captain's chair.
- The same lift, taps and saves as the Nostra. A save made aboard puts you back on the same deck of the same ship. Chapter III's scenes aboard the Nostra still use the Nostra.

### Cats and dogs, New London open again, and a crew that walks the Jewel (Chapter IV)
- **Archamus has two more lines** after giving you the Jewel (CH4ARCHAMUSGIFT6–7): there's room aboard for your animals, and any city on Earth has cats and dogs waiting to be taken in.
- **Cats and dogs in Earth's cities:** once you have the Jewel, strays wander the streets of New York, Paris, Tokyo, Beijing, Cairo, Kingston and Earth's other cities, plus New London and Ad-Nostra. There are always a few about you, and more turn up as you walk.
  - Seven cat coats (ginger, black, white, grey, tabby, calico, Siamese) and eight dog coats (golden, black, chocolate, white, grey, spotted, husky, beagle), in little, medium and big dogs with pointed or floppy ears. Dogs come over to see you; cats keep an eye on you.
- **Taming:** walk up to one and press **TAME**. It's yours, with its own name, and **there's no limit** to how many you can keep (they're saved with your wanderer).
- **On the ground,** the last few pets you tamed trot after you round town. **Aboard the Jewel,** every pet you own roams her five decks, the garden most of all. Walk up and press **PET** for a purr or a wag. (She shows up to 30 of them at once, 12 on phones; you keep the rest.)
- **New London is open again:** fly over it in Earth's sky and land in Parliament Square. The Jewel sets down on the lawn where the escape ship once stood. Walk Westminster with its music and its strays, then board her to leave. None of Chapter II happens again.
- **The crew walk the Jewel:** companions you dismiss no longer stand on the crew deck. Aboard the Jewel they wander all five decks, stopping when you come near and turning to you when you talk, and now and then they move to another deck while you're away from it. Talk to them wherever you find them.

### Josiah Williams II, too soon (Chapter III)
- **Josiah is already on Earth in Chapter III,** near wherever you land, standing alone (no grave yet). As with Archamus on Archiostal, it's too soon to meet him: speak to him and he sends you away, voiced (`data/josCh3Voice.js`, JOSIAH_WILLIAMS_CHAPTER_3).

### Jewel of Archamus fixes
- **Taking off:** the takeoff camera sits further back for the Jewel and picks an angle with a clear view of her, so it no longer ends up inside a city tower while she lifts off.
- **Flying in a world's sky (and in space):** the chase camera sits further back and higher, so she rides low in the frame and you can see where you're going. Her main engine glows a calm blue instead of flaring into a white blob in the middle of the screen.
- **Going into the sky:** no stutter the first time she appears in a new sky. She no longer carries a light of her own, which made every scene rebuild its shaders.
- **Boarding:** her keel no longer cuts through the ramp as a black block.
- **On the ground:** you can't walk through her any more. She has her own outline (hull, mandibles, wings and engine pods), not the smaller Nostra's, and the ramp under her stern stays open.

### Chapter IV objectives in flight
- **The objective in space and in a world's sky now follows Chapter IV's main quest,** like the list on foot, instead of staying stuck on the pod's "Survive · you're adrift" once you've woken on Archiostal or have the Jewel. It tells you where to fly for each step: Meet Archamus and Hear Archamus out (warp to Malana Prime, fly to Archiostal, land in the gardens), Find Josiah Williams II (warp to Sol, fly to Earth, land anywhere), then Bring Josiah back into the light. The pod's message shows only while you're adrift in it.

### Fix: stuck over a city after taking off again
- **Land, walk about, take off again: the ship no longer gets stuck** hovering over the ground, unable to climb out. Going into a world's sky never cleared the last landing, so the ship kept trying to finish it. When the pod was added, a comment had been written into the middle of that line, switching off the rest of it (clearing the landing, the flight timer, the camera shake and the messages). The Jewel is the first ship in Chapter IV that lands and takes off again, so it showed up with her.
- Two more lines had lost their ends the same way, and both work again: the colour grade in the nightmares and the death scenes (shadow and highlight tints, glow), and residents who die (they now respawn properly, their deaths are counted and it's saved).

### Fix: the flight camera after taking off again, and the Jewel's name in Chapters IV–V
- **Taking off again on any world (Earth, Archiostal, anywhere) now starts the chase camera fresh,** with any ship. Like the stuck-landing fix, the line that reset it at the start of each flight had been switched off by a comment written into the middle of it, so a second flight began with the camera still where the last one left it. The stuck-landing fix itself was already in the code every world shares, so it covers every planet, not only the Jewel's.
- Two more lines that had lost their ends the same way work again: the headstone's rounded top is back, and if the resident dialogue pack can't load, the game now notices and tries again later instead of never retrying.
- **From Chapter IV, once Archamus has given you the Jewel, the text says the Jewel of Archamus, not the Nostra:** the companion menu's Dismiss button, your companions' goodbyes, "waiting aboard…" messages, the location label aboard, "Another world · the Jewel of Archamus follows you", leaving a leader on the ship, and the camp message in Antarctica. The same goes for Chapter V.
- **Chapter IV's mission brief, before the time skip, no longer shows Chapter III's** ("Aboard the Nostra…"). It now has its own brief: adrift in the escape pod, with the Jewel of Archamus ahead.

### Orion Mascar, boss of the killed-Croxian path (Chapters IV–V)
- **If you killed Croxian, Orion Mascar becomes a boss.** From Chapter IV (after the time skip), wherever you land on Earth he waits for you under a crimson beacon. It's a **side quest, marked in red** everywhere: the objectives on foot and in flight, Earth's marker in space ("ORION MASCAR · SIDE QUEST"), and the galaxy map. The fight has three phases:
  - **Phase 1 · level 40, on foot.** Ten attack patterns: the **stasis hold** (he crosses his arms and a red ring of his magic rolls out; if it catches you, you can't move or dodge for about two seconds, and he opens fire), a rifle burst, a shoulder charge down a marked line, the rifle butt, a grenade, three homing balls of red light, a leap slam, a shockwave ring you dodge through, a telekinetic pull into a rifle-butt blow, and an orbital strike from Terra Imperia's fleet. Each pattern comes once, in a shuffled order, before any repeats.
  - **Phase 2 · level 45, in the Mascar Frame (yellow).** The Frame drops out of the sky and he climbs in. It flies a ring around you, with ten attacks, each played from the model's own animation: Piston Punch, Claw Sweep, Seismic Stomp (a shockwave ring), Shoulder Barrage (missiles), Arc Cannon, Jet Dash, Aerial Strafe, Dive Slam, Rotor Spin and Twin Hammer. Shoot him in the ring; your blade reaches him when he comes in low.
  - **Phase 3 · level 60, the Orbital Rampage.** The Frame's plating turns titanium and he takes off for orbit. In space **he never attacks**: he circles the system's main world and breaks away when you close in, and you have to shoot him down. Meanwhile he conquers star systems, one every 75 seconds of play, always moving on to the nearest one left, but **never while you're in the same system as him**. His systems are ringed in red on the galaxy map and fly "The Imperium of Orion Mascar", and his marker shows where he is and how long the current system has left.
  - Run more than 130 m from his beacon (or black out) and he goes back to wait, healed for that phase. The phase you reached is saved, and so is his health in orbit.
  - **Shoot him down and he's dead** (+5,000 XP, +2,500 units). Every system he took is free again.
- **The endings:** if he's still alive at the end of Chapter IV you get the neutral ending, and you can still fight him in Chapter V. The bad ending now needs all of this together: Orion left alive, Croxian, James and Malia killed, **and Nyrexia never recruited**.
- The models are in `assets/models/companions/mascar_frame.glb` and `mascar_frame_orbital_rampage.glb` (game packs `data/mascarFrame.js`, `data/mascarTitan.js`, loaded only when the fight needs them).
- Also: blacking out on a planet now says you came to by the Jewel of Archamus once you have her, not the Nostra.

### "Your actions will be remembered" now keeps score
- **After each of the final choices, the message changes with how you've been choosing.** The choices are: recruiting Nyrexia (or letting her quest fail), James, Croxian, Malia, and, only if Croxian died, killing Orion Mascar. That's four choices on the routes where Croxian lives (the Orion fight never happens there), five where he dies.
- After "YOUR ACTIONS WILL BE REMEMBERED" comes a second line with how many choices you've made. With none wrong it's encouraging ("Good call. Keep choosing like that and the galaxy might just make it."). One slip is forgiven ("One slip. Everybody gets one."). From the second wrong choice on, each line is snarkier than the last ("Three. Are you doing this on purpose?").
- **The last word comes on the path of no return:** the first time you warp to Sagittarius A* in Chapter IV, as the final battle approaches, "THE PATH OF NO RETURN" and "YOUR ACTIONS WILL BE REMEMBERED" come up, then the verdict on all your choices. If Orion is still alive by then, leaving him counts as a wrong choice.
- The verdict: no mistakes, "You got this, [your callsign], so save the world". Some mistakes, "You messed up slightly, but the galaxy is still worth saving. Try your best, okay!". All five wrong (only possible on the route where Croxian dies), "Good luck, you're going to need it :)".
- The good choices, as the endings count them: Nyrexia recruited, James, Croxian and Malia spared, Orion killed.

### Nostrapedia: lore events for Chapters III and IV
- **Nine new lore events, each written for the way you chose.** The facts, the line under the title and the closing paragraph change with your choices, and every Chapter III choice is marked "Made well" or "Made badly":
  - **The Princess Who Left Her Sisters** (Nyrexia recruited) or **The Princess Who Was Not Saved** (she stayed, and Alexia killed her).
  - **The Pontifex at the Station:** James Brown, drowned off the pier and remade by Terra Imperia, beaten at the Antarctic station, then spared or killed.
  - **The Blockade of Janira Prime:** the battle at Karribassa beside Hak, Darius and Vishara, and what you did with Croxian and Malia (both spared, both killed, or one of each).
  - **Close the Channel** (if Croxian died): Orion hears his son's last words over the Nostra's comms and leaves you for Hawthorne.
  - **The Loss of the Nostra:** the thing that came aboard, and the escape pod.
  - **The Jewel of Archamus:** Archamus' gift.
  - **Orion Mascar's Offensive** (if Croxian died): his three phases and his conquest, with live facts (systems fallen out of the galaxy's total, the system he's taking now, or how it ended).
  - **The Death of Orion Mascar**, if you shoot him down.
  - **The Path of No Return:** the warp to Sagittarius A*, with every choice listed and the verdict.
- Events that appear on their own (a choice, Orion reaching orbit) now get the "Nostrapedia · new lore event" toast too, once each and never just from loading a save.

### Phones: this update's new screens fit
- Checked everything new in this update on a phone (landscape, touch controls): the Orion Mascar fight, the stasis hold (the touch DODGE button escapes the ring before it closes, and is locked while you're held, as on desktop), the red side-quest lines, the remembered-actions messages, Orion in orbit and the galaxy map.
- **Whole-sentence messages** (the remembered-actions lines) now show in smaller type, higher up and narrower, so they no longer cover the minimap and the BUILD button. On desktop they're a little smaller too.
- **Orion in space** is tagged "ORION · LV 60" on a phone, not the full "ORION MASCAR · LV 60 · THE ORBITAL RAMPAGE" across half the screen.
- **On the galaxy map** his label is short on a phone ("ORION · LV 60", "HELD HERE" or the seconds left), and sits on whichever side of his marker has room.

### Nico's house, and the truth about Orion Brown
- **Nico's house is open, and it's on the Earth map.** "Nico's farmhouse" is a place on Earth, inland from Ad-Nostra. Fly to it from Earth's sky, or choose "Fly to Nico's farmhouse" at the helm when landed on Earth, and you're set down on the track to her door. From Chapter III on the door says **Enter Nico's house**: inside is the lamp-lit room from the night of the lions, where Daniel Brown now lives with the boy.
- **Bring Croxian Mascar and Nico together** and they reunite with Daniel. He calls Nico a deadbeat ("the mother who ran off to play soldier among the stars"). She answers with the truth: she met Croxian the summer Terra Imperia's garrison camped outside Ad-Nostra (that's how she knew his name at the trial), and **Orion Brown is Croxian's son**. She named him for the stars, not knowing it was his grandfather's name. Daniel refuses to give him up, Croxian won't take him, and asks only to know the boy if they live through the war.
- **Bring Orion Mascar too** and he's part of it all the way through. Daniel orders him out of the house and gets an apology for the table, "not for the rest of it". He warns Daniel off Nico, and stands up for his son when Daniel sneers at the Mascars. He's stung that Nico knew Croxian all along and never told him. Then he works out that he held his own grandson that first night, and tells Croxian not to make his mistakes as a father. Last, he gives Daniel the closest thing to an apology Daniel will ever get from him: "Anyone can be a father for a night. You've done it every night since." His lines are framed over Croxian's shoulder, with a warm light from the doorway so faces turned from the lamp still read.
- He has lines in the other visits too: asking Daniel how the boy is, telling him Nico came back and that counts for something, and taking the blame for the boy's temper once the truth is out.
- In Chapter IV it's two years on: the boy is a toddler asleep in the next room, and the lines say so.
- Other visits are short and different: Daniel alone ("If you came for Nico, she isn't here"), Daniel and Nico without Croxian ("Look who it is. The deadbeat." "Not today, Daniel."), and, once the truth is out, Daniel telling Croxian the boy kept pointing at the door after he left.
- A new Nostrapedia lore event, **The Boy in the Cradle**, unlocks with the revelation.
- **Fix: the New London teleporter works in Chapters IV and V.** The Parliament Square teleporter was listed in the network but couldn't be reached from your other bases. It now takes you to New London once the city is open to you again.

### The path of no return locks
- **Once you warp to Sagittarius A* in Chapter IV, you can't back out.** No warp out of the system, and no teleporter to anywhere outside it, until the final battle is over. The galaxy map says "No turning back" on every other system.
- **You're warned first:** before you go, the warp button for Sagittarius A* reads "Warp · the path of no return" in red, with the warning under it. You can't slip in by teleporter past the warning either: teleporting to a Sagittarius A* base before you've made the warp is blocked.
- **The final battle, for now:** the siege of Carax isn't built yet, so landing on Carax while locked in is where Chapter IV ends. "Storm the throne room" plays the ending your choices made, or choose "Not yet" and land again when you're ready. When the siege is built, it takes this over.
- After the good or neutral ending the lock lifts and the sandbox carries on (the neutral ending goes on into Chapter V). The bad ending ends the game, as before.

### Orion Mascar's boss fight, fully voiced, with its own music
- **New dialogue, all of it voiced.** The old lines are gone. Orion now has **10 lines on foot**, **15 in the Mascar Frame** and **30 in the Orbital Rampage**, plus his death line: "Croxian...? I can't hear the engines anymore. ... Is it quiet where you are?"
- **He talks through the whole fight.** Each phase's lines play in order, one every several seconds; once they've all been said they come round again in a shuffled order. A few lines are cued by what's happening the first time round:
  - **On foot:** "HOLD STILL! No—KEEP RUNNING!" when he casts the stasis hold, "Run, little hero!" when you have to dodge a charge or shockwave, "Listen to that gunfire!" with the orbital strike, and "That hurt!" when his health first drops.
  - **In the Frame:** he climbs in with "That was me getting into the DRIVER'S SEAT!". "Left claw! Right claw!" goes with the claws, "UP HERE!" with the aerial attacks, "I HAVE YOUR PRECIOUS GROUND TO BREAK!" with the stomp, and his health drops bring "You broke my armour", "Every dent has your name on it" and "If this frame comes apart, I'll crawl out of it!".
  - **In orbit:** he leaves with "MY SON IS DEAD! MY BODY IS BROKEN!" and "NOW YOU GET TO FIGHT HIM IN THE SKY!". When you find him: "You brought a spaceship to kill one man?!". As you shoot him down: "KEEP FIRING!", "Let the reactor split!" and "WHY DOES IT STILL HURT?!". While he's in your system he keeps talking over the cockpit's prompt line.
  - **Each conquest is a broadcast:** when he takes a system while you're elsewhere, he gloats about it ("Sol wasn't big enough to bury this!", "TELL THEM I'M COMING!", and others), on the ground or in space.
- **Music:** **The Vengeful Mascar** plays on Earth from the first shot until he leaves for orbit (phases one and two), and **Have I Heard This Before** plays in space whenever he's in your system. The area's music comes back when the fight ends or you leave.
- The voice packs are `data/omP1Voices.js`, `data/omP2Voices.js` and `data/omP3Voices.js` (loaded only when you get near him), and the themes are `data/thVengeful.js` and `data/thHeard.js`. Source MP3s are in `assets/audio/orion_mascar_boss/` (with `VOICE_SCRIPT.md`) and `assets/audio/leaders_themes/`.

### Test link: ?badchoices
- **`?badchoices`** loads a throwaway Chapter IV wanderer with every choice made the wrong way: Nyrexia's quest failed, James, Croxian and Malia killed, and Orion walked out to Hawthorne alive. That puts Orion Mascar's boss fight on Earth, and makes the bad ending the one the final battle plays.
- It starts after the two years, with the Jewel of Archamus, aboard in Sol (the next objective is finding Josiah on Earth), at level 40 or your own level if that's higher. It takes your active wanderer's look; press Continue to play.
- Like `?ch5allteam`, it's never saved: saving is refused while it's loaded, and the bad ending's game over can't erase a real slot.

### Orion Mascar's themes in the combat themes menu
- **The Vengeful Mascar** and **Have I Heard This Before** are in **Settings → Combat themes** on the main menu, available from the start like every other track there. They play after Wonders of Laniakea, then the leaders' themes as before.
- In play they're boss themes, like the leaders' themes and Terra Imperium: they only play in Orion Mascar's fight (The Vengeful Mascar on Earth, Have I Heard This Before in orbit). Ordinary fights still pick at random from the five combat tracks.

### Nico's house, voiced
- **The whole Nico's house scene is voiced, all 81 recordings:** Daniel Brown, Nico, Croxian Mascar and Orion Mascar. That covers the reveal that Orion Brown is Croxian's son, Orion Mascar's lines when he's with you, the later visits, the visit with Nico alone, and Daniel on his own.
- Lines that change in Chapter IV (the boy is two, asleep in the next room) and lines that change when Orion is there have their own takes.
- The pack is `data/nicoHouseVoices.js` (loaded when you go into the house). The source MP3s and `VOICE_SCRIPT.md` are in `assets/audio/nico_house/`.

### Malia confronts Nico
- **After the truth comes out at Nico's house, Malia de Toro goes after Nico.** The first time you board your ship afterwards (the Nostra, or the Jewel of Archamus once you have her), the scene cuts to the crew deck. Croxian told Malia everything on the walk back. She was in Terra Imperia's camp outside Ad-Nostra that summer, writing the patrol rosters and covering for him every night he wasn't where she'd put him.
- **It comes to blows.** When Nico admits she knew about her, Malia hits her, and it turns into a fistfight shouted through punches (with swearing, some of it in Spanish). Blows land with a thud, a flash and a shaking camera, and Nico goes down and gets back up. It's filmed like Hak's beating of Hawthorne. Croxian pulls them apart, takes the blame and asks Malia not to leave. She stays, for Hawthorne, she says, not for Nico, and Croxian sleeps in the cargo bay.
- **If you killed Croxian** (and spared Malia), there's no reveal at the house. Instead, the first time you're aboard after Karribassa (after Orion's scene, if that plays), Malia is going through Croxian's things at his bunk and finds a photo of him and Nico on the porch at Ad-Nostra, that summer (a real snapshot of the two of them, taken in-game from their own models, with the sun going down behind them). She never says a word: she walks over to Nico, holds it up, and hits her. Only Nico speaks through the fight. It ends with Nico on the floor telling her Croxian had a son, and Malia dropping the photo beside her and walking away.
- It plays once (`ch3.maliaNico`), and never if Malia was killed.
- **In Cutscenes:** **Where He Goes, I Go** (Chapter III) takes **Close the Channel**'s place on the main menu's Cutscenes list on the routes where Croxian lives (good and neutral). The only time both are listed is when Croxian was killed and Malia spared: Close the Channel, then the photo. It replays aboard whichever ship you have. Esc skips it, in the story and from the menu.
- Not voiced yet: the lines show as subtitles. The script for the 38 recordings is `assets/audio/malia_nico/VOICE_SCRIPT.md`; once recorded, they go in `data/maliaNicoVoices.js` as MALIANICO1–38.

### Malia confronts Nico, voiced (the fight)
- **The fight after the reveal at Nico's house is voiced:** all 30 lines, with Malia de Toro, Nico and Croxian Mascar (MALIANICO1–30). That covers everything from "Nico. A word." through the brawl to "Tonight, you sleep in the cargo bay."
- **The photo scene** (the route where Croxian was killed, Nico's lines 31–38) isn't recorded yet, so it still shows as subtitles.
- The pack is `data/maliaNicoVoices.js` (loaded when the scene starts). The source MP3s are in `assets/audio/malia_nico/`.

### Malia confronts Nico: the photo, voiced, and Orion's coda
- **The photo scene is voiced too:** Nico's 8 lines on the route where Croxian was killed (MALIANICO31–38), from "Malia? You've been down here for hours" to "…His name is Orion." All 38 lines of the scene are recorded now.
- **A coda, if Orion Mascar is still out there.** On the photo route, as Nico says the boy's name, it cuts away from the crew deck to Orion Mascar, alone at a viewport far from the Nostra, red light from a nebula on his face. He's laughing like something in him has broken, through two lines ("Do you hear that, Croxian? Nothing… It just gets LOUDER!" and "Run, little hero. Run as far as the stars go…"). When he finishes speaking, you're straight back in the game.
- It only plays if Orion went to Hawthorne and **is still alive**. Once you've shot him down, the scene ends on Nico, as before. It replays from Cutscenes with the photo scene, on the same terms. Esc / Skip skips it along with the rest of the scene.
- Orion's two lines aren't recorded yet, so they show as subtitles. They're in `assets/audio/malia_nico/VOICE_SCRIPT.md` as MALIANICO39–40, and once recorded they go on the end of `data/maliaNicoVoices.js`.
- **Update:** Orion's two coda lines are recorded (MALIANICO39–40), so the whole scene, coda included, is voiced: all 40 lines.

### Malia confronts Nico: the crew watches
- **The fight on the crew deck has an audience now** (the route where Croxian lives). Everyone else aboard or following you stands round the edges of the deck and watches: story companions and imported characters alike, on the Nostra or the Jewel of Archamus, whichever ship you have. They turn to follow the fight as it moves.
- **Orion Mascar is there in the background** if he's still on your side: back by the bunks, near his son. Once Croxian steps in to pull them apart, Orion watches Croxian, not the fight.
- Up to eight watch at once, with their weapons put away. They stand clear of the bunks, the mess table and the spot where Nico gets knocked back. Anyone who'd block the camera, by standing between it and the fight or right up against the lens, steps out of shot for that moment.
- The photo route (Croxian killed) is unchanged: Malia and Nico are still alone on the deck.

### The End of the Grand Imperarch: Sevirrus speaks
- **When Hak tells Hawthorne what he used to be called, it's Sevirrus talking.** From "Sevirrus." on, his lines are labelled **SEVIRRUS / HAK CHOMPJAK**, in blood red (with a dark halo, so they read against the red of the bunker). Once Hawthorne is dead and Sevirrus has let go, his last line ("He is yours to remember, wanderer…") is **HAK CHOMPJAK V** again, in his own gold.
- **Five new lines during the murder, all Sevirrus, all worse:**
  - By the throat: "Carax burned for three days, Thomas. I remember the smell. I remember that I liked it." Then, as the grip tightens: "My father begged too. Right at the end, with my hand where yours is now. They all sound the same."
  - After "Look at me.": "No. Keep your eyes open. I want to be the last thing your empire ever sees."
  - With the sword through him: "Twenty-six years in a cell, learning to be good. You undid all of it in one war. Feel that? That is every one of those years, coming back to you." Then, almost tender: "Shh. Shh. It is almost over. It was always going to end like this. With my hand on you." Then "Goodnight, Grand Imperarch."
  - Each has its own shot. The film's timing still runs off the voice clips' own lengths.
- The new lines aren't recorded yet, so they show as subtitles. They're CH3POSTFINALBOSS21–25, after the existing 20 in `data/hawDeathVoices.js`, so the old recordings keep their numbers. The script (new file) is `assets/audio/hawthorne_death_ch3/VOICE_SCRIPT.md`.
- **Update: Sevirrus is voiced.** The five new lines are recorded (CH3POSTFINALBOSS21–25), and "He never left…" (17) and "Look at me." (18) have new takes in Sevirrus' voice, so everything he says through Hak is in the same voice. The old takes of 17 and 18 are kept beside the new ones as `_PREVIOUS`.

### Orion Mascar's hunt starts on Charon
- **If you killed Croxian, Orion Mascar's boss fight now starts in Chapter III,** when you speak to Charon and Kizna for the War of Restoration (the talk on Charon just before the Siege of Sol). When the conversation ends, whether you take them aboard or tell them "not yet", a red side-quest notice says Orion Mascar is waiting for you on Earth. From then on he's under his crimson beacon wherever you land on Earth, through the rest of Chapter III and on into Chapter IV, as before.
- Nothing changes if Croxian lived, or if Orion is already dead.
- Saves that are already past that talk without it having fired still get him at the time skip in Chapter IV, as before.
- **His level scales with yours until the time skip.** When the hunt starts in Chapter III (or in Chapter IV before the two years), each phase is a step above you: your level +2 on foot, +5 in the Mascar Frame, +8 in the Orbital Rampage, never higher than 40, 45 and 60. His health and damage follow his level as before. After the time skip he's back to 40, 45 and 60. The Nostrapedia's *Orion Mascar's Offensive* shows the levels he's at for you, and says it began in 2125 when it started on Charon.

### Orion Mascar on the map
- **His crimson beacon is marked on the minimap and the big map** while he's waiting for you on Earth: a pulsing red diamond, in the same red as his side quest everywhere else. When he's off the edge of the minimap it sits on the rim, pointing the way. On the big map it's labelled "ORION MASCAR · LV … · SIDE QUEST" with the distance. Once the fight starts, the marker follows him.
- It's only there while the side quest is live on Earth: not if Croxian lived, not once Orion has gone to orbit or is dead.

### Orion Mascar: losing or leaving never costs you a phase
- **Beaten by him on foot or in the Mascar Frame, you face that phase again, not the whole fight.** Blacking out sends him straight back to his crimson beacon, healed for that phase, and he waits for you there in the same phase (on foot, or already in the Frame).
- **Leave Earth and come back, and he's still on the phase you reached.** Same as phase three, where he stays in orbit in whatever system he's taking, with his health and his conquests kept.
- **Fix:** beating a phase now saves the next one the moment his health hits zero. Before, phase two was only saved a couple of seconds into the cutscene where the Frame drops in, and phase three only once the titanium Frame had loaded, so leaving or blacking out at the wrong moment could put you back a phase. The XP for beating him on foot is given at that moment too.

### Orion Mascar's fight is at his house
- **He waits for you at his own house, in Cape Town,** under his crimson beacon in front of it: the house where he found you in Chapter II. He no longer turns up wherever you land on Earth. Landing anywhere else on Earth tells you where he is instead.
- **Getting there:** choose "Fly to Orion's house" at the helm when you're landed on Earth (it's there while he's waiting), or set down at **Orion's house**, a new place in Earth's sky beside Ad-Nostra and Nico's farmhouse. Its light is red while he's there. You're set down by your ship, about 40 m from him, with him and the house in front of you; the fight starts when you walk up to him.
- He's placed whenever you're there with the side quest live: flying in, loading a save there, or coming to after a blackout. The objectives, the notices and the map marker all point to his house.

### Hak in Alphinos, voiced
- **Hak Chompjak V's two lines in Alphinos (Chapter IV) are recorded:** "Two years, wanderer. They told me you were dead…" and "The Catharsis took every Grek world while you slept…" (CH4HAKALPHINOS1–2, `data/hak4Voices.js`).

### Easter egg voiced: Lord Sevirrus meets Hak
- **"Before He Was Hak" is fully voiced:** all 18 lines between Lord Sevirrus and Hak Chompjak V (SEVHAK1–18, `data/sevHakVoices.js`), from "So this is what the throne looks like, three hundred years on" to "Every day. That is why I wear them." Bring Lord Sevirrus to Hak in Karribassa (Chapter III) or Alphinos (Chapters IV–V).

### Easter egg voiced: Javek meets Hak
- **Javek and Hak Chompjak V's conversation on the palace steps in Alphinos is fully voiced:** all 19 lines, both endings (JAVHAK1–19, `data/javHakVoices.js`). That's the 13 they always say, then Javek offering peace if he's still the fugitive, or the machine-king refusing it if he's fallen back.

### Easter egg voiced: Lord Sevirrus meets Archamus
- **"The Prince of Zark" is fully voiced:** all 15 lines between Lord Sevirrus and Archamus on Archiostal (SEVARCH1–15, `data/sevArchVoices.js`), from "Wanderer. You walk with my brother's handiwork" to "…and not one of them has started."

### Companions talk in combat
- **Companions now speak in fights,** five lines each, one for each moment: when a fight starts, when they kill an enemy, when something hostile gets right up against them, when your health drops under 30%, and when the fight's won (only if anything died).
- **They have two sets of lines.** One while they're Hero or Neutral, and a darker one once they've become an **Awakened Villain** (their own alignment chart at −34 or below). They switch on their own as their alignment moves.
- Only companions travelling with you speak, one at a time, and each line has a cool-down so nobody repeats themselves. Once a companion has their own combat lines, those replace the old text-only kill remarks fallen companions made.
- **Orion Mascar and Nico are recorded**, both sets (COMBATORION1–5 / COMBATORIONEVIL1–5, COMBATNICO1–5 / COMBATNICOEVIL1–5; `data/cmbOrionVoices.js`, `cmbOrionEvilVoices.js`, `cmbNicoVoices.js`, `cmbNicoEvilVoices.js`). **Khazglar's lines are written** (his villain set is crueller and swears) and show as subtitles until recorded. More companions to come. The script is `assets/audio/companion_combat/COMBAT_VOICE_SCRIPT.md`.
- **Update: Khazglar is recorded too**, both sets (COMBATKHAZGLAR1–5 / COMBATKHAZGLAREVIL1–5; `data/cmbKhazglarVoices.js`, `cmbKhazglarEvilVoices.js`).
- **Update: Charon and Kizna join in, both recorded.** Charon is kind and sorry to the people he fights, and a sadomasochist as an Awakened Villain. Kizna is as apologetic as her brother, and goes mad as a villain (COMBATCHARON1–5 / COMBATCHARONEVIL1–5, COMBATKIZNA1–5 / COMBATKIZNAEVIL1–5; `data/cmbCharonVoices.js`, `cmbCharonEvilVoices.js`, `cmbKiznaVoices.js`, `cmbKiznaEvilVoices.js`).
- **Update: Nyrexia joins in, recorded.** A rebel royal who freezes them solid and teases her sisters; as an Awakened Villain, all royal contempt (COMBATNYREXIA1–5 / COMBATNYREXIAEVIL1–5; `data/cmbNyrexiaVoices.js`, `cmbNyrexiaEvilVoices.js`).
- **Update: Croxian Mascar joins in, recorded.** A disciplined soldier making up for the cause he served; as an Awakened Villain, the Terra Imperia killer from the ice again (COMBATCROXIAN1–5 / COMBATCROXIANEVIL1–5; `data/cmbCroxianVoices.js`, `cmbCroxianEvilVoices.js`).
- **Update: Malia de Toro joins in, recorded.** A general whose soldiers come home (and who swears in Spanish when she's hit); as an Awakened Villain, no prisoners (COMBATMALIA1–5 / COMBATMALIAEVIL1–5; `data/cmbMaliaVoices.js`, `cmbMaliaEvilVoices.js`). **James Brown's lines are written**, 15 in all: Chapter I James has one set of five, since his alignment never changes, and James of Terra Imperia has the usual two. They show as subtitles until recorded.
- **Update: James Brown is recorded, all 15.** Chapter I James has one set, since his alignment never changes (COMBATJAMES1–5, `data/cmbJamesVoices.js`). James of Terra Imperia has both (COMBATJAMESTI1–5 / COMBATJAMESTIEVIL1–5; `data/cmbJamesTiVoices.js`, `cmbJamesTiEvilVoices.js`).
- **Update: the Pontifex Maximus and the Sisters of Hawthorne join in, recorded.** Every Pontifex you anoint shares one voice and every Sister another, each speaking under their own name. They're evil by preference, so they start with their villain lines (a burning-hearted fanatic; a cruel, sweet-voiced zealot) and only use their Hero/Neutral lines once you've swayed them (COMBATPONTIFEX1–5 / COMBATPONTIFEXEVIL1–5, COMBATSISTER1–5 / COMBATSISTEREVIL1–5; `data/cmbPontifexVoices.js`, `cmbPontifexEvilVoices.js`, `cmbSisterVoices.js`, `cmbSisterEvilVoices.js`).
- **Update: Josiah Williams II joins in, recorded.** Nervous courage and a little of his grandfather Gareth's clumsiness; as an Awakened Villain, the Prime Secretary from his dreams coming through (COMBATJOSIAH21–5 / COMBATJOSIAH2EVIL1–5; `data/cmbJosiah2Voices.js`, `cmbJosiah2EvilVoices.js`).
- **Update: Javek and Tyrotaronus join the companion combat lines** (subtitles until recorded). Javek is a bored, courtly fugitive who still enjoys a fight more than he lets on; as an Awakened Villain, the machine-king of the Collective comes back. Tyrotaronus sides with no one and only wants to see you home; as an Awakened Villain, the old power that once held whole galaxies wakes up. **Tyrotaronus is now hard to corrupt.** He no longer drifts with your deeds the way other neutral companions do. Every deed, good or bad, only builds his influence, and his alignment drifts toward yours by a small share of it: up to 12% of each deed at full influence (other neutral companions take 35%), next to nothing while he barely trusts you, and never past your own alignment.
- **Update: Javek and Tyrotaronus are recorded.** Javek (COMBATJAVEK1–5 / COMBATJAVEKEVIL1–5; `data/cmbJavekVoices.js`, `cmbJavekEvilVoices.js`) and Tyrotaronus (COMBATTYROTARONUS1–5 / COMBATTYROTARONUSEVIL1–5; `data/cmbTyrotaronusVoices.js`, `cmbTyrotaronusEvilVoices.js`). Every companion now speaks in combat.
- **Update: Josiah Richards (Project BC) joins the companion combat lines** (subtitles until recorded). As Hero or Neutral he's the civil servant who spent decades keeping people safe, dry under fire and still grieving Emma; as an Awakened Villain he's the Prime Secretary, who treats a fight like an item on the agenda. **He starts as Lawful Evil, so his villain set is the one you hear first**, until your deeds pull him above −34. Recordings go in `data/cmbPbcJosiahVoices.js` (COMBATPBCJOSIAH1–5) and `data/cmbPbcJosiahEvilVoices.js` (COMBATPBCJOSIAHEVIL1–5).
- **Update: Josiah Richards is recorded** (COMBATPBCJOSIAH1–5 / COMBATPBCJOSIAHEVIL1–5; `data/cmbPbcJosiahVoices.js`, `cmbPbcJosiahEvilVoices.js`).
- **Update: Peter Chambers (Project BC) joins the companion combat lines** (subtitles until recorded). As an Awakened Villain, where he starts (Neutral Evil), he's Josiah's smiling deputy: happy to let you go first, fond of a clean shot from a distance, and already studying your blind spots. If your deeds pull him above −34, he's a man trying to make up for what he cost Emma and Josiah, watching someone's back for once. Recordings go in `data/cmbPbcPeterVoices.js` (COMBATPBCPETER1–5) and `data/cmbPbcPeterEvilVoices.js` (COMBATPBCPETEREVIL1–5).
- **Update: Peter Chambers is recorded** (COMBATPBCPETER1–5 / COMBATPBCPETEREVIL1–5; `data/cmbPbcPeterVoices.js`, `cmbPbcPeterEvilVoices.js`).
- **Update: Gareth Williams (Project BC) joins the companion combat lines** (subtitles until recorded). He starts as Neutral Good, so you'll hear his cheerful, clumsy set first: both pistols out, an injury form for every scrape, and real surprise when he doesn't trip. Drag him to −34 or below and he's just as cheerful, which is the frightening part: he files his kills in triplicate and wants you alive to sign his forms. Recordings go in `data/cmbPbcGarethVoices.js` (COMBATPBCGARETH1–5) and `data/cmbPbcGarethEvilVoices.js` (COMBATPBCGARETHEVIL1–5).
- **Update: Gareth Williams is recorded** (COMBATPBCGARETH1–5 / COMBATPBCGARETHEVIL1–5; `data/cmbPbcGarethVoices.js`, `cmbPbcGarethEvilVoices.js`).
- **Update: Kevin Murderhorn (Project BC) joins the companion combat lines** (subtitles until recorded). He starts as Chaotic Evil, so you'll hear the Black Mask at his worst first: over the top and sadistic, laughing at every kill, thrilled when he bleeds, and furious at the idea of anyone but him breaking you. Pull him above −34 and he's repentant: he fights because it keeps you safe, apologises to the dead, and knows he'll never pay back Chicago. Recordings go in `data/cmbPbcKevinVoices.js` (COMBATPBCKEVIN1–5) and `data/cmbPbcKevinEvilVoices.js` (COMBATPBCKEVINEVIL1–5).
- **Update: Kevin Murderhorn is recorded** (COMBATPBCKEVIN1–5 / COMBATPBCKEVINEVIL1–5; `data/cmbPbcKevinVoices.js`, `cmbPbcKevinEvilVoices.js`).
- **Update: Lord Sevirrus joins the companion combat lines** (subtitles until recorded), the last companion to get them. He starts as Chaotic Evil, so you hear the Usurper Prince at his very worst first: screaming that everyone kneels, sneering at the dead for not begging the way Damix did, bragging about butchering his cousin in front of his father, and calling on Lord Zark to watch. Pull him above −34 and he turns on Lord Zark: furious with the voice that made him and disgusted by it, he tells Zark to watch his prince fight for someone else, calls him a parasite and filth, and tells him to choke on the silence when the fight's over. Recordings go in `data/cmbSevSevirrusVoices.js` (COMBATSEVSEVIRRUS1–5) and `data/cmbSevSevirrusEvilVoices.js` (COMBATSEVSEVIRRUSEVIL1–5). Every companion now has combat lines, including the Project BC cast.
- **Update: Lord Sevirrus is recorded** (COMBATSEVSEVIRRUS1–5 / COMBATSEVSEVIRRUSEVIL1–5; `data/cmbSevSevirrusVoices.js`, `cmbSevSevirrusEvilVoices.js`). Every companion, the Project BC cast and Sevirrus included, now speaks in combat.
- **Companions no longer talk over each other's combat lines.** A new line used to cut off one that was still playing once 3.5 seconds had passed, so long lines (Sevirrus's, Charon's, Tyrotaronus's) could be stopped halfway. Now the next companion waits until the voice has finished.

### Companions don't spam
- **Far fewer combat lines, better spaced.** With a big crew, companions used to talk every few seconds: a line every 3.5 seconds was allowed, every kill could get one, and every little skirmish got its own opening and victory line. Now, by default:
  - at least 12 seconds between any two lines, and never more than three in a minute, however many companions you have;
  - the same companion waits 25 seconds before speaking again, and longer before repeating the same moment;
  - only some kills get a line;
  - an opening line at most once a minute, and a victory line only after a real fight (two kills, or twelve seconds of fighting), also at most once a minute;
  - never the same line twice in a row.
- **Settings → Companion chatter** (also in the pause menu's Options): **NORMAL**, **LESS** (at least 20 seconds apart, two a minute at most, and fallen companions' remarks less often) or **OFF** (no combat lines or fallen companions' remarks). It's remembered on this device.
- **Fallen companions' idle remarks** no longer come mid-fight or right on top of a combat line.

### Easter egg voiced: Josiah Richards meets Archamus
- **All sixteen lines are recorded** (EGGJOSARCH1–16, packed into `data/josArchVoices.js`; sources in `assets/audio/easter_eggs/`). The hidden conversation now plays out loud instead of as subtitles only. All four hidden conversations are voiced.

### Josiah Williams II at his father's grave, voiced
- **All nine lines are recorded** (CH4JOSIAHMEET1–9, packed into `data/josiahMeetVoices.js`, which the scene already loads; sources in `assets/audio/josiah_ch4/`). His last line, the one he repeats when you speak to him again, is voiced too.

### Bringing Josiah Williams II back into the light (Chapter IV)
- **The objective now has a scene.** At his father's grave, after his last line ("Go on. Leave me with him."), you answer him, on the first meeting and every time you come back until you reach him:
  - **"Archamus sent me. He says you know where the Catharsis are."** He shuts you out, as Archamus warned he would. Come back and try again.
  - **"I lost two years too. I slept through them."** He opens up: about his father, and then the dreams he wouldn't talk about. A man in a grey suit who looks like his great-grandfather Josiah Richards, called only by a title, opens the same file every night, and the lost ships are in it: not wrecked, but kept, on the first world the Catharsis ever had. He says goodbye to his father and comes with you.
- **Josiah Williams II joins your crew** (300 XP, `ch4.josiahLight`), takes the same five orders as everyone else, and fights with the combat lines he already has. He leaves the grave with you, so it's no longer placed on later landings.
- **New main quest: Explore the Catharsis world.** The objective names it, and in flight it tells you where to warp and where to land.
- **Voiced:** CH4JOSIAHNO1–3 (`data/josiahNoVoices.js`) and CH4JOSIAHLIGHT1–13 (`data/josiahLightVoices.js`), all recorded; sources in `assets/audio/josiah_ch4/`. The script is `assets/audio/josiah_ch4/LIGHT_VOICE_SCRIPT.md`.

### The Catharsis world, marked in gold, and the Jewel's warp cells
- **Explore the Catharsis world now points somewhere easy to reach: Tallax IV**, in the Tallax system. It's a lush, habitable world in one of the Catharsis' own first systems at the core, and the closest of them to both Earth and Archiostal: one jump from Sol in the Jewel (21,710 ly, 9 warp cells). It used to point at Ulmira I, which is too far for a single jump from Sol and the furthest of them from Malana.
- **Gold markers:** on the galaxy map, Tallax gets the gold diamond and its name shows at any zoom, like a side quest's system; in space, Tallax IV is marked in gold with *MAIN QUEST · LAND*. The flight objective points you to both.
- **The Jewel of Archamus comes with 100 warp cells.** Archamus gives them with the ship. A save that already has the Jewel gets them once, the next time you're in space.

### Phones: today's additions
- **The pause menu's Options:** a label and its value no longer run together ("COMPANION CHATTERNORMAL" on a 375-pixel-wide phone). Every row has a gap now.
- **Explore the Catharsis world** reads *Main quest · Explore Tallax IV* in the objective list on a phone, short enough for one line, and still says where.
- **The gold marker in space** reads *MAIN QUEST* and the distance on a phone (markers never wrap), and *MAIN QUEST · LAND* on a computer.
- **Josiah Williams II's two replies** are shorter on a phone: *Archamus sent me. Where are the Catharsis?* and *I lost two years too.*
- **Long subtitles** (over 90 characters, such as Sevirrus's combat lines) are a little smaller in the narrow strip at the top of a phone held sideways, so they stay a few lines long.
- Checked on phone-sized screens (320, 375 and 667 pixels wide): the title menu's Settings, with *Companion chatter* wrapping neatly onto two lines on the smallest, the pause menu's Options, Josiah's replies and a long subtitle.

### Tallax IV: the Catharsis base and the carapace rifle (Chapter IV)
- **A Catharsis base about 200 m from where you land** on Tallax IV, on the flattest dry ground nearby, its gate facing your ship. A gold beacon over the gate shows the way from the ship. It's a walled yard (36 × 28 m) of dark, spined walls, with crates and pillars for cover, and at the back, on a plinth, **the carapace rifle**.
- **Your companions wait at the ship.** Orion and the rest of your crew stay by her until it's over; only you go in.
- **One Catharsis guards it, and nothing you carry can hurt it.** It walks a loop round the yard. At each corner it looks one way, then the other, and sometimes turns back; halfway along each side it stops and looks across the yard.
- **Sneaking:**
  - Its **cone of sight** is drawn on the ground in violet, cut short by walls and cover. It turns orange, then red, as the guard grows suspicious, and a red light shows over its head.
  - Stay out of the light, or keep cover between you. It takes about half a second to be seen up close in the open, and a little over a second at the edge of its sight. Duck out in time and its suspicion fades.
  - **Walk to stay quiet** (C, or a light push of the stick on a phone). Running or sprinting within 7 m of it is heard, even behind its back.
  - **Seen, you're caught:** the screen goes dark and you wake just outside the gate, with the guard back on its round on the far side. Try again.
  - Shooting it with an ordinary gun only breaks your rounds on its shell, and it knows exactly where you are.
- **Take the rifle (E)** (400 XP). It goes straight into your hands, and the guard comes for you. **The carapace rifle** (45 m, locks on) is the one gun that goes through a Catharsis carapace: three shots break it (800 XP). If it reaches you first, you're caught and back at the gate.
- **Main quest:** *Sneak into the Catharsis base and take the rifle*, then *Break the Catharsis' carapace with the rifle*, then **Return to the Jewel** (see *The Catharsis aboard the Jewel*, below). The gold markers on Tallax go out once the guard is broken.
- Flags: `ch4.cathRifle`, `ch4.cathDone`. The new item is `riflec`; it can't be crafted or sold.

### The Catharsis speak, when you take the rifle
- **Taking the carapace rifle now darkens the screen, and the Catharsis speak ten lines**, starting with *"Vekh tal'khar. Naal orun vesh."* (*You lift the shell-breaker. We are watching.*) and ending with *"Tha naal'esh. Neth naal'esh. Catharsis."* (*The ship is ours. The flesh is ours. Catharsis.*). The guard holds still while they speak, then comes for you.
- **Two recordings of every line:** in the Catharsis' own language (CH4CATHARSIS1–10, `data/cathOutpostVoices.js`) and in English (CH4CATHARSISEN1–10, `data/cathOutpostEnVoices.js`). Sources and script in `assets/audio/catharsis_ch4/`.
- **Settings → Catharsis speech: CATHARSIS / ENGLISH**, also in the pause menu's Options, and as a *Voice · switch* button at the top of the dark screen, which changes over from the next line. In Catharsis, the subtitles show their words with the English in brackets; in English, just the English. Remembered on this device.

### Catharsis Spawn, and the Catharsis aboard the Jewel (Chapter IV)
- **Catharsis Spawn have a model of their own**: armoured reptilian predators, lean and tall (2.05 m), plated in gunmetal and crimson, with spiked shoulders, a glowing chest, a crested horned skull with burning red eyes and a maw full of teeth, long claws, and a spined tail with a blade at the tip. It's rigged on the same 18-bone armature as the alien settler, so it walks and strikes like the other rigged characters. Built by `nightmare/tools/build_catharsis_spawn.py`; packed in `data/cathSpawnGlb.js`. The crimson plates can take another colour, as a Pontifex's armour can. **The Catharsis Commander** is the same creature, bigger (2.6 m) and darker.
- **Breaking the guard on Tallax IV now sends you back to the Jewel**: *"Your ship has fallen quiet. Its doors are open."* The Catharsis are aboard. The main quest is **Return to the Jewel**, and in flight it tells you to leave the helm and walk her decks.
- **Board her, and you fight them up all five decks**, from the hangar to the bridge:
  - **Catharsis Spawn on every deck** (2 in the hangar, 3 at the Light Core, 3 on the crew deck, 4 in the garden), and on the bridge 2 more and **the Commander**. Alarms sound, red light throbs, and they close in round the furniture and claw at you.
  - **Only the carapace rifle hurts them.** Three shots bring a Spawn down; the Commander takes about ten. Other guns and your fists glance off. Med kits still work.
  - **The lift opens to the next deck once this one is clear**, and takes you down to any deck you've cleared. Leave the ship and come back, and the decks you cleared stay clear.
  - **Your crew are locked out** until it's over.
  - **Brought down**, you come to by the lift at 60% health, with the deck as it was.
  - **Clear the bridge** (1,500 XP, plus XP for every deck) and she's yours again. The main quest reads *To be continued* for now.
  - **Phones:** the ATTACK button shows aboard during the fight (the rest of the action pad stays hidden).
- **Anointing a Spawn:** one you bring down collapses. Walk up and anoint it (E), and it rises as yours to win: it slips away into the dark, to hunt you across Catharsis space until you beat it again. One Spawn can hunt you at a time; a Spawn you don't anoint crumbles after a while. Anointed Spawn are kept with your Pontifexes and Sisters (`wanderer.ponts`, kind `spawn`, state `shunt` while it hunts), with names in their own tongue (Orun-thar, Vekh-saal…), and they start Chaotic Evil. **Still to come:** their hunt in Catharsis space, beating them again to recruit them (your crew, Diplomacy, their Nostrapedia files and combat lines, residents), Spawn on Catharsis worlds, and Spawn empires whose guards can be anointed.
- Flags: `ch4.shipDeck` (decks cleared), `ch4.shipClear`.
- **The Jewel retaken, and the Catharsis speak again**: clear the bridge and the screen darkens, and they speak ten lines in English (they chose your language), in their demonic voice. *"What you just fought IS A FRACTION OF OUR TRUE POWER!"* No language switch in this scene. Voiced: CH4CATHARSISWIN1–10 (`data/cathWinVoices.js`).
- **Tallax IV is marked on the ground now:** the gold ◆ on the minimap and the navigation line (with distance and bearing) point to the Catharsis base's gate, then the rifle once you're inside, then the guard once you have the rifle, then back to the Jewel.
- **The guard at the Catharsis base is the same creature that boarded the Nostra** (`data/catharsisAlien`), not a robed trader figure: rigged, 2.9 m tall, it walks its round, sways its tail, and opens its jaw when it hunts you.
- **The Catharsis you fight across the Jewel's decks are that creature too.** The armoured Catharsis Spawn model is kept for the Commander on the bridge and for the Spawn you anoint, which you can still rename and recolour in Diplomacy → Crew.
- **You can fight aboard the Jewel.** F now works on the decks (the ship's keys used to swallow it), as does the ATTACK button on phones. A punch or swing can't crack the carapace, but it knocks a Catharsis back and staggers it, which buys you room; the carapace rifle is still what brings them down.
- **Lord Zark's nightmare (Chapter IV), voiced.** A few seconds after the brood's last words, it takes you where you stand aboard the Jewel, like the nightmare on the ice: you clutch your helmet, shaking, and your knees give way, then the dream: the throne room of Carax, with Lord Zark on the throne. He mocks you in 10 recorded lines (`data/nmZarkVoices.js`, CH4ZARK1–10), in the same blood-red subtitles as the nightmare on the ice, then rises and invites you to challenge him.
- **Zark's court in the nightmare.** Thomas Hawthorne, as the Catharsis made him (`tiHawC`), stands on Zark's left. If you shot Orion Mascar down in orbit (the aborted bad ending), he stands on Zark's right as a Catharsis alien (new model `data/orionCath.js`, from `assets/models/characters/orion_mascar_catharsis.glb`). If Orion is still rampaging, or is with you because you spared Croxian, he isn't there.
- **Hak Chompjak: the uplift (Chapter IV main quest).** Meeting Hak in Alphinos after Lord Zark's nightmare, he sets you a new task in 7 lines (voiced: CH4HAKSPECIES1–7, `data/hakUpVoices.js`): make five species in the Species Creator and uplift them. The objective counts them (n/5), and five completes it.
- **Tyrotaronus's house, and what he tells you (Chapter IV).** From his call on, Tyrotaronus lives in a small silver-stone house a short walk from where you land on Tamez Prime: its tall door faces your ship (green glow round the frame), with windows, a lamp on a stone table and his long bed along the back wall. You can walk in; the walls and the bed are solid. Inside he tells you, in 10 lines (recorded: CH4MEETTYROTARONUS1–10, `data/taroMeetVoices.js`), that there is one person who could help against Zark, someone who stood before him and walked away, but that he is a fugitive every empire is hunting, and that he won't speak his name. 
- **Javek, on Xonexi Station.** When you wake, the hooded figure who took you is standing by your ship, and a few seconds later he speaks (or talk to him; gold marker): he is **Javek**, once leader of the Grob Robotic Collective, now a fugitive. He apologises for taking you in the night, and explains: the Catharsis have built an outpost at the edge of Xonexi Station, the only door between the two galaxies, and if Zark holds it he holds the door. 9 recorded lines (CH4JAVEK1–9, `data/jvXoVoices.js`). Then **Javek joins you, at level 50** (rising with you after): the one companion who follows you on Xonexi. The main quest becomes **Reach the Catharsis outpost**: through a door in the far wall of the hangar (gold marker), down a 240 m corridor of black steel and failing red lights where something is growing on the walls, thicker the deeper you go, to a round chamber the Catharsis have made theirs: crimson spires, glowing pods and a membrane where the far wall was. On the way **the Catharsis speak to you again**, six lines whispered as you walk, in English this time (recorded: CH4CATHARSISXONEXI1–6, `data/cathXoVoices.js`). Reaching the chamber: *The Catharsis outpost*, then *To be continued*.
- **The Catharsis outpost: ten floors, level 40 (Chapter IV).** Once you reach the outpost on Xonexi Station, the main quest is *Through the membrane · clear the Catharsis outpost*. Walk up to the crimson membrane on the chamber's far side (gold marker; press E / tap GO THROUGH) and you go down into a lair of ten floors at level 40, with creatures from about level 35 on the first floor up to 38 on the tenth. Its creatures are **Catharsis thralls**, grown in the outpost's pods: dark, crimson-veined and glowing. At its heart waits **Vhorrask, Warden of the Outpost** (level 43). Progress is kept floor by floor like any lair, so you can leave through the stairs and come back to the floor you'd reached. Clear it and you decide the outpost's fate (see below). Javek, your only companion on Xonexi, goes down with you.
- **The outpost's fate, and the endings (Chapter IV).** When Vhorrask falls, you choose: **Destroy the base** (the pods burst and the spires crumble, so the Catharsis never use this door again) or **Take the base for yourself** (Xonexi Station flies your empire's name, on the ground, in menus and on the Xonexi Galaxy map). Either way you get 1,200 XP and the *Your actions will be remembered* tally, which now counts this as one of your choices. If you leave before deciding, the membrane offers the choice again. The main quest reads *Decide the outpost's fate*, then *To be continued*. Flag: `ch4.xoBase` (`'destroyed'` or `'taken'`).
  - **How it shapes the ending:** destroying the base keeps the good ending possible. Do everything else right (James, Croxian and Malia spared) and keep the base, and you get the neutral ending. Keeping the base on top of every other wrong choice (James, Croxian and Malia killed, Orion left alive, Nyrexia never recruited) gives the bad ending. With all those wrong choices, destroying the base pulls you back to neutral. Saves from before the outpost, and the `?badchoices` test, work as before.
  - **Colonising Xonexi later:** if you destroyed the base and still like the station's look, come back after beating the game (Chapter V). **Colonise** (in the pause menu) now works on Xonexi Station (150 units, or a Colony kit), and once it's colonised the station flies your empire's name like any colony. Xonexi can't be colonised in Chapter IV, and there's no need if you took the base, because it's already yours.
- **The outpost's theme: CATHARSIS.** Chapter IV's title-screen theme (`data/musicCh4.js`) now plays in the Catharsis outpost: in its chamber on Xonexi Station, on all ten floors and through Vhorrask's fight. It loops, the area music and combat music stay quiet under it, and it fades out when you walk back out of the chamber. **Once the outpost's fate is decided, the music follows it:** keep the base and CATHARSIS plays on; destroy it and **FREEROAM1** (from the space playlist, `data/sp7.js`) takes over, there and every time you come back.
- **Home through the Gateway (Chapter IV).** Once the outpost's fate is decided, Javek tells you it's time to go home, in 5 voiced lines (CH4JAVEKXONEXI1–5, `data/jvHomeVoices.js`; script in `assets/audio/javek_ch4/HOME_VOICE_SCRIPT.md`). The route he brought you by has closed. The way back is the **Xonexi–Milky Way Gateway**, the Xonexi Galaxy's second star system: a red dwarf, a dark gas giant (Vael) and, in orbit, a black ring around a portal of violet light. He gives you warp cells if you have fewer than two.
  - **Going through:** warp to the Gateway (2 cells), fly at the portal and through it. A violet warp carries you into the Milky Way, over Tamez Prime. The main quest goes from *Return to the Milky Way* to *To be continued*. Flags: `ch4.jvHomeSaid`, `ch4.xoHome`.
  - **Going back:** the Gateway has a Milky Way end too: a system of its own called the **Xonexi–Milky Way Gateway**, out on the rim beside Tamez (a red dwarf and a dark gas giant, Ossuel). It's always on the galaxy map, but its portal stays dark (*nothing answers from the other side*) until you know of Xonexi. Fly through its portal and you come out at the Gateway in the Xonexi Galaxy, two warp cells from Xonexi Station, so you can return, for example to colonise it in Chapter V.
  - **No warping between galaxies:** the galaxy map's warp button reads *Another galaxy* for a system in the other galaxy and says to use the portal. The Xonexi end of the Gateway counts as part of the Xonexi Galaxy, so no Milky Way residents, empires or traffic reach it.
- **Back to Tyrotaronus (Chapter IV).** Through the portal, the main quest is *Return to Tamez Prime · find Tyrotaronus* (gold marker to his house). What he says depends on what you did. There are five versions, all voiced (CH4TYROTATONUSPPOFNR1–27, `data/taroBackVoices.js`; script in `assets/audio/taro_ch4/BACK_VOICE_SCRIPT.md`):
  - **Base destroyed, every Chapter III choice right** (James, Croxian and Malia spared, Nyrexia recruited): he chooses, for once, to stand beside you.
  - **Base destroyed, otherwise mixed or wrong:** you haven't always chosen well, but this time you did, and the scales aren't fixed until the end.
  - **Base kept, every choice right:** he **breaks the fourth wall**. He lists everything you got right, then turns to *you*, the one holding the controls, and asks if it was the aesthetic. *Someone will remember.*
  - **Base kept, a mix:** he can still feel the outpost humming, and asks you to give him a reason to stay.
  - **Base kept, every choice wrong:** he's only still talking to you because he keeps no side, and whatever waits at the end, you built it yourself.
  - **Then he joins you at level 55** (rising with you after), and leaves his house with you; the house stays, empty. His Companions entry opens. Flags: `ch4.taroBack`, `ch4.taroBase`.
- **Fix: the screen glitching on Carax.** The Carax Bastion caused it. Its ledges were solid slabs running through every floor and fighting the floor slabs, so every ceiling flickered. Its huge double-sided walls cast shadows that striped themselves, and its extra light made the whole world's materials rebuild the moment you landed. The ledges are now a ring outside the walls, the walls cast no shadows, and the extra light is gone (the braziers and red slits light the halls).
- **Fix: the picture freezing (a beige screen on Carax).** If any one of the world's systems (companions, creatures, the weather, the sky and so on) hit an error during a frame, the whole frame stopped before it was drawn. The screen stayed frozen on its last picture, here the beige of Carax's sky as you came down, while the HUD carried on. Each of those systems now runs on its own: an error in one is logged once to the console and the world keeps drawing.
- **Fix: the screen washing out on Carax.** In the final battle, your residents followed as an escort, and the escort's spot is a couple of metres behind you, exactly where the camera sits. A big companion such as Archamus (first the giant Archiostal figure, now his rigged self) standing there did the same. The camera ended up inside their bodies and the whole view filled with them. Now on Carax your residents keep to a loose ring 7–12 m around you and fight on their own. And anywhere, a companion or resident whose body the camera is inside goes see-through until they step out of it.
- **Fix: the big gold Colonise button still showing.** It never had a style to hide it, so it stayed on screen whatever the game said. It's gone for good now; Colonise is in the pause menu.
- **The neutral ending has a villain's version.** Reach the neutral ending with your alignment at −34 or lower (the villain's road) and the same duel plays, Zark rising, Archamus coming down and driving him off through a rift, but with different words. Zark sees you came for his throne. Archamus tells you to step away from him, and ends with a warning: *become what he was, and I will come for you next.* Hero and neutral alignments keep the original words. Not voiced yet: `assets/audio/ending_ch4_neutral/VILLAIN_VOICE_SCRIPT.md` (CH4NEUTRALVILLAIN1–8). Preview: `?ending=neutralvillain`.
- **The final battle (Chapter IV).**
  - **No storms:** Carax's singularity storms stop while the final battle is on.
  - **The fourth floor:** a couple of seconds after you arrive, Thomas Hawthorne as the Catharsis made him (lv 55) comes for you, right there in the Bastion's hall, to the Final Boss theme. He has a boss bar, telegraphed blows, leaps onto where you stand, and bursts from his old rifle when you hang back. If you shot Orion down in orbit, the Catharsis Orion (lv 57) comes out of the dark behind him once Hawthorne falls. Orion keeps his distance, fires red bursts and blinks away when you close in. Each has his own words. Beat them and the stairs open. Die or leave the floor and they're waiting when you come back.
  - **The fifth floor:** no more Catharsis packs. Open the throne room's doors and Lord Zark himself (lv 60, bigger than life, to the Final Boss theme) comes out to you on the floor: *Kneel, and I will make it quick.* He strikes, leaps, and bursts darkness out of himself in a wide ring (watch the telegraph). Beat him and the ending plays.
  - **Voiced:** all three bosses' lines (as they attack, at half health, near the end and as they fall) are voiced: CATHARSISHAWTHORNEANDORION1–12 (Hawthorne 1–4, Orion 5–8, Zark 9–12; `data/bstBossVoices.js`, mp3s in `assets/audio/bastion_ch4/`).
  - **The leaders fight beside you:** Hak, Archamus, Vishara and Darius join your party when you warp into Sagittarius A* (so they're on the Jewel for the crew's scene, where Hak, Darius and Vishara speak) and follow you to the end, as at the siege of Janira Prime. They're level 55–70, rising with you, and go home once it's over. They take your orders exactly as at the blockade, from the same command box (HAK · ARCHAMUS · VISHARA · DARIUS): **Follow** (G), **Hold position** (H), and **Advance** (J), which sends them ahead up the avenue to the Bastion's door and then to each floor's stairs.
  - **Your residents follow you:** on Carax every resident who came for the siege keeps close, in a loose ring around you, and fights whatever comes for you, on the avenue and up the Bastion (not on the road to the bad ending, where none of them come).
- **The road to the throne: the Carax Bastion (Chapter IV).** Landing on Carax on the path of no return no longer jumps straight to the final battle. Now you fight your way to it.
  - **The Bastion:** at the heart of Carax's city, where the Grek kept their Temple of Archamus, stands a black tower of five floors. It has red light in its slits, a ledge at every floor, corner spikes, and a spire burning red on top. It's there in every chapter: in Chapters III and V (and Chapter IV before the end) it stands empty, so you can walk in and climb it, but the throne room stays sealed.
  - **Getting there:** land at Carax's spaceport (Carax is marked in gold) and fight up the avenue to its door. The Catharsis come at you in packs as you go, in the body of the creature that took the Nostra, with a big one guarding the door. Land away from the city and you're told to fly to it first.
  - **Climbing it:** five floors, each a pillared hall lit red. Every floor's Catharsis must die before its stairs open (E / CLIMB at the corner). The top floor adds a bigger guard before the throne room's doors. You can go back down the stairs too. Cleared floors stay cleared if you die or leave (`ch4.bstFloor`, `ch4.bstReached`).
  - **The throne room:** at the top, its doors (E / ENTER) give the final choice: storm the throne room and face Lord Zark, or not yet.
  - **Objectives:** *Land on Carax · fight your way to the Carax Bastion*, then *Climb the Carax Bastion · N of 5 floors cleared*, then *The throne room · Lord Zark*. The gold marker leads to the door, then each floor's stairs, then the throne room.
- **Out of the black hole: Lord Zark, through his own eyes (Chapter IV).** On the path of no return, a moment after you first warp into Sagittarius A*, a first-person cutscene plays from Zark's point of view, with his black, red-veined armoured arms at the bottom of the view.
  - **The flight:** he rises out of the black hole (pitch dark, then the blazing accretion disc and photon ring all around), over the disc, and tears across the core at speed, faster and faster, with streaks of light, the view widening and banking, until he dives into Carax's red sky (grey rock, glowing forge-cracks, red-lit cities).
  - **The fleets burn:** the galaxy's ships (Chompy gold, human steel, Erisian white, Grek green) are strung out along his way, firing blue at him and missing. Each one dies as he draws level: left, right and dead ahead, each with a beam, a fireball, a shock ring, flying wreckage and a jolt.
  - **Who flies with him:** Thomas Hawthorne as the Catharsis made him, off Zark's left shoulder with a red wake. If you shot Orion down in orbit, Orion as the Catharsis made him flies off the right. Each burns his own side's ships, and Zark's palms flare as he takes the ones dead ahead.
  - **What they say:** they gloat about ending all life, with red subtitles over the Final Boss theme. Zark has 10 lines (*I blinded that blue fool, and I will do it all over again. To all of you.*), Hawthorne 4 and Orion 4, so three voices, or two if Orion's alive. All voiced: CH4LORDZARK1–18 in speaking order (`data/zarkPovVoices.js`; script in `assets/audio/zark_ch4/CARAX_POV_VOICE_SCRIPT.md`). Orion's four are skipped when he isn't there.
  - **On the road to the bad ending:** a second cutscene follows. Orion Mascar, alive and still himself, comes on the comms from the deck of his flagship, its screens red with the systems he's taken. He gloats in 5 lines and ends with *Your fate is sealed* (voiced: CH4ORIONBADENDING1–5, `data/orionSealedVoices.js`; script in `assets/audio/orion_ch4/SEALED_VOICE_SCRIPT.md`).
  - **Your crew:** next, aboard the Jewel with Carax red in the viewport, every story companion in your party says one line. The camera goes to each in turn. Imported characters, Pontifexes and uplifted crew stand back and stay quiet. How they sound follows your road: **hopeful** on the way to the good ending (*Ha! A throne room full of things to hit. Best day of my life.*), **grim** on the neutral (*Big hammer, bigger enemy. Someone's going home in pieces.*), and **already beaten** on the bad, with heads down, the colour drained and the light low (*Even my hammer feels heavy today.*). Lines are written for 15 companions (James, Orion, Nico, Khazglar, Charon, Kizna, Nyrexia, Croxian, Malia, Josiah Williams II, Javek, Tyrotaronus, Hak, Darius, Vishara). On the bad road, James, Croxian and Malia (dead), Nyrexia (never recruited) and Orion (no companion of yours) have no line. All voiced: `data/crewCaraxGood.js`, `crewCaraxNeutral.js`, `crewCaraxBad.js` (CH4CREWGOOD1–15, CH4CREWNEUTRAL1–15, CH4CREWBAD1–10; script in `assets/audio/crew_ch4/CREW_CARAX_VOICE_SCRIPT.md`).
  - **Music:** the Final Boss theme plays from the black hole to the end of the crew's scene, at about half its usual volume so every line is heard clearly over it.
  - **After:** Skip (or ESC) works on every scene. Then the path-of-no-return notices follow as before.
  - **Preview it from the title screen:** `?finalboss=good`, `?finalboss=neutral`, `?finalboss=neutraloriondead` (the Catharsis Orion flies and speaks too, and Orion isn't among the crew) or `?finalboss=bad` (Orion's call, then the beaten crew). Tap once the menu is up. Every companion with a line on that road appears (6 on phones). Nothing is saved, and it ends on a clean title screen.
- **Your residents come for the siege of Carax (Chapter IV).** On the path of no return, your residents leave wherever they were and join you on Carax: up to 6 of them (3 on phones) stand with you when you land (*Your residents came for the siege of Carax*), and in the good and neutral endings they stand at the back of the throne room. On the road to the bad ending none of them come (*None of your residents came · not for this*), and they're not in that ending.
- **Colonise moves to the pause menu.** The big gold Colonise button on the game screen is gone. Pause on an unclaimed world you've landed on and a normal **Colonise** button sits in the pause menu's row (beside Species Creator), with the world's name and cost: 150 units, or *Colony kit* if you carry one. Tap it and the game resumes and colonises the world. Planting a Colony kit from the hotbar still works too.
- **Hak and the leaders: ready for Carax? (Chapter IV)** Next the main quest is *Return to Hak Chompjak in Alphinos* (gold markers: Steca, Aridaxx, then the palace steps). Archamus, Am-Grek, Darius Ancin, Vishara Erisconos and Timpur IV stand beside him, unless they're in your party; each has a line for you. Hak says one of two things (5 lines each, voiced: CH4HAKPONR1–10, `data/hakReadyVoices.js`; script in `assets/audio/hak_ch4/READY_VOICE_SCRIPT.md`):
  - **Orion Mascar is still rampaging:** *I don't think it's time to go into Carax.* Then you choose. **Hunt Orion down first** makes his hunt the **main quest** (its objective reads *Main quest* instead of *Side quest*), and killing him is the last chance to turn away from the bad ending. **Go to Carax anyway** leaves him loose, and if everything else went the wrong way, that's the bad ending.
  - **Anything else (good, mixed or neutral):** *I'm ready.*
  - **Then:** *When you're ready, warp to Carax with the Jewel* (Sagittarius A* is marked in gold; the warp there is still the path of no return). Flags: `ch4.hakWar`, `ch4.orbMain`.
  - **Carax stays shut until then.** In Chapter IV, after the two years, you can't warp to Sagittarius A* until you've spoken to Hak and the leaders. The galaxy map's button reads *Not yet* and tells you to see Hak in Alphinos first. This fixes Carax's final battle starting too early. A save that had already warped there before Hak's council is no longer locked in: it can warp out, and the path of no return comes back after the council.
- **Enemies fight your companions too, and companions can go down (everywhere).**
  - **Who they attack:** creatures that are hunting now go for whoever is nearest, you or one of your companions, and stay on that target for a few seconds before choosing again. That covers creatures in dungeons and lairs and on the surface. Lair and hall bosses (faction leaders included) also turn on a companion now and then. Their aimed blows, charges, sweeps and shots land on whoever they were aimed at, and their blasts hit everyone standing inside them.
  - **Companions have health,** 140 plus 9 per level. Out of a fight they heal slowly.
  - **Downed companions:** at 0 a companion is **down**: they lie where they fell and stop fighting. The nearest companion still standing runs over and gets them up in about 2.6 seconds, at half health. You can also revive them yourself: walk up and press E / tap REVIVE, which brings them back at 40%. If nobody revives them, they come round on their own about 10 seconds after the fighting near them stops.
  - **When you go down:** if a companion is still standing, you're **down, not out**. You lie on the ground (*You're down · your companions are coming*), unable to move or fight, while the enemies turn on whoever is still standing. The nearest companion runs to you and gets you up at 40% health.
  - **Defeat:** if you go down with no companion with you, if every companion is down too, or if nobody reaches you within 25 seconds, you are defeated: ***You were defeated · Come back and try again***. What happens next is unchanged: in a dungeon you're back at the stairs or the arena gate, elsewhere you black out. Story deaths (the betrayal, escapes) keep their own words.
- **Phones: the recent additions.** The Colonise button sits just above the hotbar on touch screens (smaller, a 44 px target) instead of at the top where it met the objectives; the galaxy map's *Xonexi Galaxy / Milky Way* switch moves below Diplomacy, Residents and Empires on phones (and up to their place on the Xonexi map, where they're hidden); the Species Creator's *Move here* button is shortened on phones.
- **The night on Tamez Prime, and Xonexi.** After Tyrotaronus's talk the main quest is to **sleep**: he has made up a bed for you on the far side of his house (gold marker; press E / tap SLEEP). *You drift into a dreamless sleep*, and then, in the middle of the night, with you and Tyrotaronus asleep on opposite sides of the room, a hooded, caped figure (Javek, though nothing says so yet) creeps in through the door, stands over your bed, lifts you over his shoulder and carries you out into the dark. You wake on **Xonexi Station**, in the **Xonexi Galaxy**: a small galaxy beside the Milky Way with a single star system, Xonexi, its only way into our galaxy. Nothing orbits the star but the station: two black habitat rings on a long gantry spine, a domed core, dark solar vanes and red running lights. Inside, you wake on its main hangar deck, nothing like Archiostal: a vast dark hall of black steel plating, ribbed bulkheads with red and amber ports, pillars banded in red, scattered crates, a black lattice overhead and a great hanging reactor ring that pulses red and now and then flickers, with one long viewport onto the stars. The hangar is sealed (walls all round, a black ceiling), so no ground or planet shows anywhere: there is no planet in the Xonexi system at all. Fly out of it and Xonexi Station keeps a gold waypoint (*fly in to dock*, with the distance) that stays on screen, pinned to the edge with a ◆ when it's off to the side or behind you. And Xonexi really is separate: no residents (on the deck or in space), no residents' chat, and no Milky Way diplomacy, empires, guilds or side quests, neither in the pause menu nor on the Xonexi galaxy map. Residents never travel to the Xonexi Galaxy at all, and while you're there nothing of theirs runs or shows: no figures, name tags, chat, CHAT button, empire wars, guild business or galaxy-map sightings. They're all back the moment you return to the Milky Way. Nothing there mentions Archiostal: the location card reads *aboard the station*, and residents talk about it as a station deck, not Archiostal's gardens. It has its **own galaxy map**: open the map in Xonexi and you see only the Xonexi Galaxy (a small two-armed spiral with its one system); open it anywhere in the Milky Way and Xonexi isn't on it. Once you've been there, a **XONEXI GALAXY › / ‹ MILKY WAY** button switches between the two maps, so you can pick a system in the other galaxy and warp. Because of how you got there, **no companions follow you on Xonexi**: not on the station, not in its system; your crew are back where you left them, and come with you again once you're back in the Milky Way. Then *To be continued*. (The Low-G Lounge stays on Archiostal; reference image `assets/xonexi_station_reference.webp`.)
- **Choose where an uplifted empire is founded.** Uplifting a species into an empire (Diplomacy → Crew → Uplift → Their own empire) now lets you pick its homeworld from every unclaimed world, nearest first, with the one you're standing on at the top. It becomes the empire's capital, and the galaxy map shows it straight away (the world and its system carry the empire's name and colour).
- **Colonies are cheaper.** Colonising a world now costs 150 units (was 500), from the Colonise button or Diplomacy → Colonies. A Colony kit still does it for no units at all.
- **Fixed: companions sent into a dungeon never came back.** A code comment placed mid-line in an earlier change of mine (the Catharsis base) had switched off three things every frame on the ground: dungeon crews returning, furnaces smelting, and leader halls. All three work again, so anyone stuck in a dungeon comes home the next time you're on foot (with their loot, if they won). New: **call them back** at any time: *0* or the new last entry in the companion orders menu, or Diplomacy → Crew → *Away in the dungeons* → Call them all back now. Anyone whose run is over reports as usual; the rest leave the lair unfinished.
- **Uplifted empires come back.** Your puppet empires are no longer wiped out for good. Annihilated or subjugated by another empire, they fight on as a resistance, and about five minutes later declare a war of Restoration on whoever took their worlds, with your backing (+25 power). If that empire is gone, they rise again on a free world. In Diplomacy → Crew → Uplift a fallen puppet shows *fallen, fighting to return*, with a free **Restore them** button to start it at once with a head start. Also fixed: winning a war of Restoration used to leave the winner marked as a resistance. Beating your puppet's ruler in their hall (or demanding it disband) no longer deletes it for good: it falls and can be restored the same way, and one that was deleted before this fix can be brought back with **Restore them** too (with a new sovereign if the old one has gone). Their worlds and systems are now labelled with just the empire's name, as the story factions are (no "resident empire of…" or "your puppet"). A colony governed by an uplifted species now carries their name on the map instead of your realm's (the new **Name of their state** field in the Species Creator, or *The <species>*), and so does its star system; a system shared between your colonies and your puppet takes the puppet's name. The main menu's "where you are" card follows suit: on a world your uplifted species governs it shows their state and their governor (e.g. *The Glorbian Hegemony · First Minister Varn Aldecott*), and on a world your puppet empire holds, the empire's name. Governors are named by their head of government title and leader's name everywhere. On the galaxy map your uplifted empires and the systems your uplifted species govern now wash in that species' own main colour (instead of a colour from the ruler's alignment, or plain purple), a story-faction system whose capital they govern flies their name, and the map updates the moment you uplift, found an empire or change a governor.
- **Fixed: building after Chapter I.** On any planet you'd landed on, placing a piece failed with an error (the game looked for Antarctica's station teleporter, which planets don't have), so you couldn't build a crafting table, or anything else, from Chapter III on. Building works everywhere now. The Colony kit can be crafted at a crafting table, aboard your ship, or within about 16 m of your ship on any world.
- **Species Creator: the six races, government and troops.** A species can now be one of the six prebuilt races (Human, Chompy, Erisian, Grek, Taredesiban, Oilkoumene) instead of a new creature, so you can uplift without designing one. Every species also gets a **Government** section: their leader's name, a head of state title and a head of government title (anything you like: Grand Imperarch, First Minister…), and their **troops**, always one of the six races (a created species can't field its own kind). Uplifted crew take the leader's name; a puppet empire's sovereign takes it too. Land on a colony your uplifted species governs and their governor waits near your ship with three troopers of their troop race; land on your puppet empire's capital and its head of state does the same. Talk to them.
- **Colonise where you stand.** On any unclaimed world you've landed on (Chapter III on), a gold **Colonise** button appears at the top of the screen. It costs 150 units (originally 500), or uses up a **Colony kit** if you carry one. The Colony kit is new: craft it at a crafting table (4 metal plates, 3 crystal, 3 cloth, 4 wood); select it on your hotbar and use it (attack) to plant it, or just press Colonise. Founding a colony gives 150 XP. Diplomacy → Colonies accepts a kit too.
- **Tyrotaronus calls (Chapter IV).** A few seconds after your fifth species is uplifted, a cutscene: Tyrotaronus on Tamez Prime, among the silver grass and crystal spires with ringed Tamez II low in the sky, asks you to come to him (5 recorded lines, CH4TYROTARONUS1–5, `data/taroCallVoices.js`). The main quest becomes *Meet Tyrotaronus on Tamez Prime*, with the galaxy map, space and ground markers; he waits near where you land. What he tells you there is still to come (one line for now, then *To be continued*).
- **Species are per save.** Species you make from the pause menu belong to that save only: other saves don't see them, and the title screen's creator (for adventures) keeps its own. Uplifting lists only this save's species. Species made in a save before this change were left on the main menu: opening the Species Creator from that save's pause menu moves the ones it has uplifted back at once, and **Move main-menu species here** (tap twice) moves the rest out of the main menu and into the save.
- **Species Creator in the pause menu.** Pause → Species Creator opens it over your game (Species tab only); Back returns you to the pause menu, so you never have to leave your game to make a species. No menu music plays while it's open, and it's plain black behind the species you're making (no game, no title-screen starfield), and the game's HUD, minimap, labels and chat are hidden until you go Back. Menu music now plays only on the title screen.
- **Uplift (Diplomacy → Crew).** Pick a species you made and one of three paths: **Crew** (a companion that fights at your side, walking and lunging on its own legs; rename it, bring it aboard, or make it a resident), **Governor** (it governs one of your colonies), or **Empire** (it founds a resident empire under a name you give it, on an unclaimed world, as your puppet; its sovereign lives in the world as a resident). The species is copied when uplifted, so editing or deleting it in the creator later changes nothing.
- **Governors, widened.** Colonies can now be governed by residents and uplifted species as well as companions or a name you type.
- **Next: meet Hak Chompjak in Alphinos.** You wake to *Lord Zark · he waits for you on Carax*, and the main quest moves on: warp to Steca Prime, fly to Aridaxx (gold marker), land in Alphinos and speak to Hak on the steps of the Imperial Palace (ground marker). Before the nightmare, the objective is to catch your breath aboard. Fixed: waking from it left the screen white (the waking flash never faded); you now come to on the deck where you fell.
- **The neutral ending is voiced, both versions.** `data/c4eNeutralVoices.js` holds CH4NEUTRALENDINGGOODORNEUTRAL1–8 (the hero/neutral duel at Carax) and `data/c4eNeutralVillainVoices.js` holds CH4NEUTRALENDINGEVIL1–8 (the villain's version). The source mp3s are in `assets/audio/ending_ch4_neutral/`.
- **The good ending is voiced.** `data/c4eGoodVoices.js` holds CH4GOODENDINGGOODORNEUTRAL1–11, one per line of the throne-room scene. The source mp3s are in `assets/audio/ending_ch4_good/`.
- **The good ending, as a villain lives it (Chapter IV).** Reach the good ending with a villain alignment (−34 or lower) and the throne room goes another way. Preview with `?ending=goodvillain`; `?ending=good` still plays the hero's version.
  - **The ring closes:** Archamus tells you to stand down, and Zark sees what you are. Darius calls the guards: HFOS soldiers come through the doors at the back of the hall, and your companions cut them down.
  - **Zark:** you walk up to him, raise your sword and run him through. He dies calling you his heir.
  - **The dark:** the lights fail. A failing red strobe and Archamus's glow are all that's left, and you take the leaders one at a time: Vishara, Am-Grek, Timpur IV (mid-sentence), Darius, and last Archamus, who sees you coming. Each kill cuts to black, then you're behind them; blood sprays and pools under the bodies.
  - **Hak alone:** the fires come back, low and red, and Hak, the last one standing, calls you sick and disgusting.
  - **Your answer:** a box: *"You of ALL PEOPLE should keep your mouth shut, SEVIRRUS."*
  - **Hak's fight:** Hak Chompjak V, once Lord Sevirrus, lv 62, in the throne room to his own theme, with a boss bar, telegraphed blows and leaps. If you fall, the throne-room doors take you straight back to him. When he falls: *Chapter IV · the good ending · The Catharsis falls · no one is left to stop you*.
  - **They stay dead:** the leaders leave your party and don't rejoin. The save records `ch4.goodVillain`.
  - **Voices:** `data/c4eGoodVillainVoices.js` holds CH4GOODENDINGEVIL1–17. Hak's three fight lines (18–20) are subtitles until they're recorded, then go in `data/c4eGoodVillainHakVoices.js`. Script: `assets/audio/ending_ch4_good/VILLAIN_VOICE_SCRIPT.md`.
- **No scream on the kills.** The villain's good ending no longer plays a scream as each leader dies; the blade and the thud are left.
- **Hak's fight, on its own page: `?hakchompjakbossfightevilgoodending`.** A throwaway test wanderer (a villain, at least level 60, never saved) lands on Carax with the throne-room scene already over, goes straight up to the top of the Carax Bastion, gets the "SEVIRRUS" box, and fights Hak. If you fall, it takes you back up to him. Reload to fight him again.
- **Hak says more in his fight.** He answers "Sevirrus" as the fight starts (*"Sevirrus. Yes. I was him…"*), then taunts you every 12–17 seconds: eight lines about his cell, his father, Archamus, Vishara and Aridaxx, on top of his half-health, near-the-end and falling lines. Voices: CH4GOODENDINGEVIL18–29 in `data/c4eGoodVillainHakVoices.js` once recorded; subtitles until then.
- **Hak's fight is voiced, and it's yours: Terra Imperium plays.** `data/c4eGoodVillainHakVoices.js` holds CH4HAKFINALBOSSFIGHT1–12, in the script's order (1–3: half health, near the end, falling; 4: his answer to "Sevirrus"; 5–12: his taunts). The fight's music is now *Terra Imperium*, not Hak's own theme: it plays for you, not for him.
- **After the endings: Chapter V, and who owns the galaxy.**
  - **The villain's good ending:** once Hak falls, the game goes on into **Chapter V** (*The great powers are gone · the galaxy is yours*). The Chompy Empire, the Grek Empire, the Erisian Empire, the Human Federation of Sol and the Republic of Timpur are **destroyed for good**, along with the Catharsis. Every world they held becomes your colony. Diplomacy lists them as gone, with no Restoration, and their leaders never appear or give quests again.
  - **The other endings (good and neutral):** those powers stay. Only the Catharsis lands are yours. The hero's good ending now goes on into Chapter V too (*A galaxy without the Catharsis*), as the neutral one already did.
  - **Giving the Catharsis lands back:** in the good and neutral endings, **Diplomacy → Colonies** has a card, *The Catharsis lands*, with **Give them back to the Grek Empire**. Every world the Catharsis held goes back to the Grek, except **Carax**, which stays yours. Archamus says so himself: *"…But Carax… Carax can stay with you. You climbed its tower and ended what sat in it. It is yours by right."* (Two lines, voiced: `data/cathBackVoices.js`, CH4GIVEGREKLANDS1–2.)
- **Chapter V opens the same way after every ending that goes on: *Explore the galaxy*.** The neutral ending no longer announces a hunt for Lord Zark; like the good ending and the villain's good ending, it leads into the open galaxy.
- **Out of the throne room after the ending.**
  - **Fixed: stuck in the Bastion.** A save loaded inside the Carax Bastion (or anywhere you ended up inside without coming through its door) no longer leaves you trapped between its walls: the game works out which floor you're on.
  - **Fixed: still Chapter IV.** A save that reached the good ending before the good ending went on into Chapter V is moved on to Chapter V when it loads.
  - **The leaders wait for you (good and neutral endings):** Archamus, Hak, Vishara, Darius and Am-Grek stand by the throne room's doors on the top floor. The objective is **Speak to Archamus to leave the throne room**, with the gold marker on him. He says two lines, then takes you out: a moment of black, and you're on the avenue outside the Bastion's door.
    - Good: *"It is over, wanderer. Truly over. Zark will answer, in chains, for every world he burned."* · *"Come. There is nothing left for us in this tower. The galaxy is waiting, and it is yours to explore."*
    - Neutral: *"He is gone, for now. We will not find him tonight, and the galaxy will not wait for us while we try."* · *"Come. There is nothing left for us in this tower. Go, wanderer. Explore what we saved."*
    - Then, after either: *"Andromeda has now opened up for us to explore. To get there, just go through the event horizon of Sagittarius A*."* (voiced: CH5ARCHAMUS5)
    - Voiced: `data/bstArchGoodVoices.js` (CH5ARCHAMUS1–2) and `data/bstArchNeutralVoices.js` (CH5ARCHAMUS3–4).
  - **The villain's good ending:** no one is left to talk to. The objective is **Leave the Carax Bastion**, and the throne room's doors take you straight out.
  - The doors no longer say *nothing waits behind them* after the ending. Taking the stairs down and out works too.
- **Today's additions on phones.**
  - **Boss bar and arrival banners:** short names on phones (*HAK CHOMPJAK V*, not *HAK CHOMPJAK V, ONCE LORD SEVIRRUS*), so they fit instead of being cut off. The same goes for Hawthorne, Orion and Zark in the Bastion.
  - **The villain's good ending:** half as much blood on phones, on top of the lighter cast it already had there (two guards, two companions). The reply box (*"…SEVIRRUS"*) is a tap, and the cutscene's Skip button works as before.
  - **The five leaders on the top floor** load one at a time on phones, so they don't all hit memory at once.
  - **Hak's test page** (`?hakchompjakbossfightevilgoodending`) and the Diplomacy card for giving the Catharsis lands back have shorter text on phones.
- **The Andromeda Galaxy (M31), Chapter V.** Archamus said it had opened up; now it has.
  - **The way in: the event horizon of Sagittarius A*.** From Chapter V, the black hole at the heart of the Milky Way no longer pushes you away. Fly into it. The hole turns your ship toward it and pulls you in, its photon ring (the light of every star behind it) swells until it fills the sky, a second ring opens the other way in the colours of where you're going, the dark closes to a pinhole while the colours bend through the whole spectrum and the picture stretches, *2,500,000 LIGHT-YEARS*, and then white. You come out of **M31***, Andromeda's own black hole, in a disc of violet fire: *The Andromeda Galaxy · 2.5 million light-years from home*.
  - **The way home:** fly into M31*'s event horizon and it brings you out of Sagittarius A*.
  - **121 systems:** M31* at the heart (with two worlds, Vigil and Vigil II), and 120 more on Andromeda's two great arms, every one uncharted and unclaimed, with 438 worlds and moons to land on, from lush and ocean worlds to lava, toxic and frozen ones. Generated from a fixed seed: the same galaxy on every device and in every save. Every system is within 10,000 ly of another (Hyperdrive Mk II or the Jewel).
  - **Its own map.** The galaxy map shows Andromeda alone, as we see it: a great spiral tipped nearly edge-on, a gold core, blue arms with dark dust lanes, and its two small companions. No Milky Way, no Xonexi. The map's switch button cycles through the galaxies you know (Milky Way, Xonexi, Andromeda).
  - **Its own galaxy:** no warp crosses between galaxies, and teleporters don't either. Residents stay in the Milky Way, Orion Mascar's conquest never counts it, and the Milky Way's maps (and the Nostrapedia's) leave it out.
  - **Test it:** `?andromeda` loads a throwaway Chapter V wanderer (never saved) in space at Sagittarius A*. Continue, then fly into the black hole.
- **Fixed: Archamus on the top of the Bastion.** The prompt by him said *Pick up · Speak to Archamus* and pressing it did nothing. It now says *Speak to Archamus · TALK*, and he says his lines and takes you out.
- **Export and import one save at a time.** *Export saves* and *Import saves* (which handled every slot at once, and an import wiped them all) are now **Export a save** and **Import a save**:
  - **Export a save:** tap Slot 1, 2 or 3 and that save downloads as its own file (`nostravector-save-1-<name>.json`), with its wanderers and any creations they use.
  - **Import a save:** tap the slot it should go into (tap again to confirm if it already has a save), choose the file, and it goes there. Your other slots stay as they are, and nothing reloads.
  - An older export of every slot still imports: you get the save from the same slot number in it (or its first save).
- **Andromeda's core world is Alt-Zerry.** The world circling M31* at the heart of the Andromeda Galaxy was Vigil; it's now **Alt-Zerry**, and the gas giant beside it is **Alt-Zerry II**. Same worlds, same places; saves keep them.
- **Croxian Mascar's Nostrapedia entries:** born in **Kaliningrad, Russia** (2094 AD) and **raised in England**; his mother is **Talina Mascar**. Updated in both of his entries (the general and your companion) and in Orion's.
- **Croxian's son in the Nostrapedia.** Once Nico has told him in the farmhouse, both of Croxian's entries list **Son: Orion Brown, born 2125 AD**. Before the reveal, there's no sign of him.
- **450 more star systems in the Andromeda Galaxy.** Andromeda now has **571 systems**: M31* at the heart and 570 on its two great arms and scattered between them, up from 120, with **2,006 worlds and moons to land on** (up from 438). The 120 you may already have visited are exactly where they were, with the same names and worlds, so saves keep them. The new ones carry on from the same fixed seed (the same galaxy on every device) and sit a little closer together, so no system is more than about 6,400 ly from its nearest neighbour.
- **The Magellanic Clouds, Chapter V.** The Milky Way's two companion galaxies, the **Large Magellanic Cloud** and the **Small Magellanic Cloud**, now open up alongside Andromeda.
  - **The way in: Sagittarius A*, again.** Fly close to its event horizon and a button shows where it will take you: **Andromeda Galaxy**, **Large Magellanic Cloud** or **Small Magellanic Cloud**. Tap it (or press **G**) to change, then fly in. The crossing takes the colours of where you're going (rose for the Large Cloud, sea-green for the Small), with its own distance (*160,000 LIGHT-YEARS*, *200,000 LIGHT-YEARS*) and arrival banner.
  - **The way home:** each Cloud has a black hole at its heart, **LMC*** and **SMC***. Fly into its event horizon and it brings you out of Sagittarius A*.
  - **150 systems each**, every one uncharted and unclaimed, with over a thousand worlds and moons between them (531 in the Large Cloud, 537 in the Small). LMC* has two worlds, **Nubecula** and **Nubecula II**; SMC* has **Tucana** and **Tucana II**. The Large Cloud has the **Tarantula**, the brightest nebula in our sky, lit by a blue giant. Generated from fixed seeds: the same Clouds on every device. Every system is within about 3,200 ly of another.
  - **Their own maps.** The Large Cloud is a barred irregular, with a long bright bar, a lopsided disc and one stubby arm, scattered with pink nebulae and the Tarantula glowing brightest. The Small Cloud is long and lumpy, with its Wing reaching back toward the Large. The map's switch button cycles through them once you've been.
  - **Their own galaxies:** as with Andromeda, no warp or teleporter crosses into or out of them, residents stay in the Milky Way, and Orion Mascar's conquest and the Milky Way's maps leave them out. Andromeda's systems are exactly as they were.
- **Residents travel between all five galaxies, and found empires there.**
  - **Their travels:** besides the Milky Way, residents now make trips out to the **Andromeda Galaxy** and the **Large and Small Magellanic Clouds** (from Chapter V, through Sagittarius A*) and to the **Xonexi Galaxy** (through the Gateway, once you know it and your time held there in Chapter IV is behind you). Out there they roam a while, from world to world, then head home or on to another galaxy. You meet them on those worlds and in those skies like anywhere else, and they show on each galaxy's map, crossing between galaxies at its edge (*LEAVING FOR ANDROMEDA*, *ARRIVING FROM MILKY WAY*). **RESIDENTS** on the map follows them into the galaxy they're in. Your guildmates stay near you in whichever galaxy you're in.
  - **The Xonexi Galaxy has a frontier now:** 40 uncharted systems along its two arms, round Xonexi and the Gateway, with 134 worlds and moons to land on, for residents (and you) to explore and claim.
  - **Empires in every galaxy:** a resident founds their empire in the galaxy they're in at the time, and it grows within that galaxy. The Resident empires panel says where each empire's worlds are.
  - **Carax is the way out.** An empire that wants to spread into another galaxy needs **Carax**, beside Sagittarius A*. If you hold it, they **ask you for it**: the request waits in the **Resident empires** panel (and the empire says so in the zone chat), and you can **hand Carax over** or **refuse**. Refused, they'll ask again some day, but they never attack you over it. If another empire holds Carax, they ask that empire instead, which may hand it over (a puppet always does) or refuse, and then they may go to war with it **for Carax** (shown on the war's row): win, and Carax is theirs. The empire holding Carax can spread into any galaxy.
  - **Carax comes back to you** if you handed it over and later no empire holds it (the empire disbanded, say). The panel always says who holds Carax.
- **Three more galaxies through Sagittarius A*: Triangulum, Chimaera and Cyrannus.** The button at the event horizon now cycles through six destinations (Andromeda, the Large and Small Magellanic Clouds, Triangulum, Chimaera, Cyrannus), and each crossing has its own colours, distance and arrival banner.
  - **The Triangulum Galaxy (M33): 750 systems**, 2,630 worlds and moons to land on. A loose, many-armed spiral tipped towards us, in pale blue. Its heart is **M33***, with **Deltoton** and **Deltoton II**.
  - **The Chimaera Galaxy: 1,000 systems**, 3,568 worlds and moons. Two galaxies still tearing into one another: a great core and a lesser one, a bridge of stars between them and two long tidal tails, in amber. Its heart is **Chimaera***, with **Bellerophon** and **Bellerophon II**.
  - **The Cyrannus Galaxy: 2,000 systems**, 7,043 worlds and moons, five galaxies from home: the Oilkoumene's own galaxy, where the Vectors came into being. A vast barred spiral with four great arms, in mint green. Its heart is **Cyrannus***, with **Primordia** and **Primordia II**.
  - **Obra-Spira**, near the heart of Cyrannus: the Oilkoumene's first world and the fortress of their empire, a city of black glass spires and hanging gardens. The scanner calls it a **Paradise Ecumenopolis · Perfect weather · no storms**: a true paradise. Land near its city and walk the avenue of mint-lit gardens among Oilkoumene townsfolk to the **Citadel**: a fortress ring of silver walls and bastions round a great spire of black glass twisting up into the sky, with hanging gardens on its terraces and mint-green fire at its crown. It shines on the Cyrannus map.
  - **Residents travel to all three** from Chapter V, found empires there, and need Carax to spread into them, like the other galaxies.
  - **Every resident empire would kill for Obra-Spira.** An empire that can reach it (worlds in Cyrannus, or Carax) lays siege to it every few minutes, and its fortress often holds. The first empire to take it **renames it Orbispira**, and the name sticks (the world and its system both). After that, other empires go to war with whoever holds it, *For Orbispira* (shown on the war's row); win, and it's theirs. They never move on it if it's yours. The Resident empires panel says who holds it.
  - **Faster with thousands of systems:** looking up a system or a world by its id is now indexed, and the new galaxies are laid out with a spatial grid, so the game builds them in a fraction of a second.
- **Obra-Spira or Orbispira, depending on who you ask.** Once an empire has taken it, the Oilkoumene still call it **Obra-Spira**, and the other five races (Human, Chompy, Erisian, Grek, Taredesiban) call it **Orbispira**.
  - **You:** an Oilkoumene wanderer sees Obra-Spira everywhere (the world, its system, the galaxy map, the empire log); any other wanderer sees Orbispira. Switch wanderers and the name switches with you.
  - **Residents:** each says it their own way, in the zone chat, speech bubbles, conversations and over the radio in space. An Oilkoumene ruler who takes it has their own lines (*"Let the others call it Orbispira; to us it is Obra-Spira, and always will be."*).
  - The Resident empires panel notes the other name (*the Oilkoumene still call it Obra-Spira*, or *the other races call it Orbispira; the Oilkoumene never will*).
- **Nostrapedia: The Conquest of Obra-Spira.** A new lore event, in **Lore events**, the moment anyone first takes Obra-Spira (*Nostrapedia · new lore event*).
  - **On its stage stands whoever took it:** your wanderer, as they look now, if it was you; otherwise the resident who took it, in their own looks and gear.
  - **The article:** when (Chapter, in the story's years), the conqueror, their race and empire, who it was taken from (or *no one: only its fortress, and its Warden*), its new name (*Orbispira, by every race but the Oilkoumene*), who holds it now and how many times it has changed hands. Then the story: what Obra-Spira was, how it fell (a siege of the Citadel's walls, a war, or a lone wanderer at the foot of the great spire), the renaming (an Oilkoumene conqueror gets their own telling), every conquest since, and who holds it today.
- **You can take Obra-Spira.** Inside the Citadel's walls, at the foot of the great spire, **Storm the Citadel** (STORM). If no empire holds it, you face **the Warden of Obra-Spira**, its last keeper (lv 100, an Oilkoumene in black and mint): *"Every empire that ever was has come for this city. None of them kept it. Neither will you."* If a resident empire holds it, you face its ruler. Win, and Obra-Spira is your colony, and no empire will move on it again. Chapter V only.
- **Phones: the new galaxies, the residents' empires and Obra-Spira.**
  - **Galaxy maps:** on a phone the system panel covers half the screen, and the map used to centre the system you'd picked right behind it. Now the map centres in the part you can see: above the panel held upright, left of it held sideways. This applies to every galaxy's map, the Milky Way's included.
  - **Fixed: the maps of the Magellanic Clouds, Triangulum, Chimaera and Cyrannus drew nothing** (not even their systems) after the last update, on every device.
  - **Lighter maps on phones:** the big galaxies' backdrops (Cyrannus especially) are drawn on a smaller canvas with fewer stars.
  - **Sagittarius A*:** the destination button sits clear of the shield and hull bars on a phone held sideways, and its names are short enough for one line (ANDROMEDA, LARGE CLOUD, SMALL CLOUD, TRIANGULUM, CHIMAERA, CYRANNUS).
  - **Obra-Spira on phones:** the Citadel's walls, battlements and hanging gardens are drawn as single batches, with fewer floating lanterns: about 840 draw calls at the foot of the great spire on a phone, down from about 1,000 (Alphinos is about 1,100). The **Storm the Citadel** prompt works with a tap.
  - Checked on a phone held both ways: the Resident empires panel (the request for Carax, Obra-Spira's line, wars *For Orbispira*) and the Nostrapedia's **Conquest of Obra-Spira** fit and scroll.
- **Residents keep to the Milky Way in Chapters I–IV.** No resident travels to another galaxy (the Xonexi Galaxy included, which used to open to them in Chapter IV once you were home from it), or founds an empire or spreads into one, until Chapter V. If you're in another galaxy before then, your guildmates wait for you in the Milky Way instead of following. From Chapter V they go to all of them, as before.
- **The evil main menu.** A villain wanderer (alignment −34 or lower) gets a main menu of their own, in every chapter (I–V).
  - **The world in their hands:** they stop wandering, turn to face you and hold a little Earth between their hands, spinning slowly in a violet glow. They stand alone: no companions on this menu.
  - **A conqueror's night:** a dark violet-and-crimson sky, violet aurora and drifting embers, the wordmark and logo glowing violet. On a world they've landed on, they stand on that world instead (never out in space: you see them, not their ship).
  - **100 vile quotes,** typed out one after another in their own voice and signed with their name (*"The world fits in my hands. It always did."* · *"Kneel. It saves time."* · *"Hold still, little world. This won't hurt me at all."*). None of them give anything away, so they fit every chapter.
  - **Blood red, stacked on it:** in Chapter IV after the two years (always), and in Chapter V with the menu style set to BLOOD RED, the blood-red menu lays itself over the evil one: the abyss, the red, the world in their hands bleeding red, and the voice in the dark still getting a word in (one of its taunts after every three of theirs). The ominous Chapter IV theme plays on the evil menu either way.
  - **On phones:** the quote sits under the menu held upright, and low on the right, under their feet, held sideways.
  - **Preview:** `?villain` shows the evil menu; add `&menu=ch4` (or `&menu=ch5` with BLOOD RED on) to see the red stacked on it.
- **The evil main menu turns into a slasher film.**
  - **Bigger:** the villain stands almost half as tall again, looming over the menu, and the world in their hands is bigger too. Only on this menu: leave it and they're their own size again, in the game and everywhere else.
  - **They twitch:** every second or few, a sudden jerk: snapped sideways, an arm flung up, and often the picture tears with it.
  - **They laugh at you:** every ten seconds or so they throw their head back and laugh, shoulders heaving, the world bouncing in their hands, as the camera lunges in. A low, ragged, distorted laugh plays (with sound on), and **HA HA HA** flickers beside them in split colours.
  - **The glitch:** scanlines, grain and a flicker over the whole scene, and every few seconds a burst of tearing: the picture sliced and dragged sideways, its colours split red and cyan, the frame jolting and over-contrasted, with a crackle of static.
  - In blood red (Chapter IV, or Chapter V with BLOOD RED on) all of it plays in red. Phones get the same, with the laugh across the top held upright.
- **The evil main menu speaks for its villain's race: 600 new lines, 100 for each.** A villain says their own race's hundred, signed with their name:
  - **Human:** measuring themselves against Hawthorne and mocking him and Darius Ancin (*"Hawthorne wanted Sol. I want everything Sol can see."* · *"Darius Ancin: a brave man in a coat too big for him."*).
  - **Chompy:** measuring themselves against Sevirrus and mocking Hak (*"Sevirrus broke the Empire in half. I'll break it into dust."* · *"Hak Chompjak the Fifth. Five tries, and they still haven't made a real emperor."*).
  - **Erisian:** their famous patience, silence and loyalty turned to ice, the Matriarch and their Chompy masters next (*"An Erisian gives their loyalty once. I gave mine to myself."*).
  - **Grek:** slow to anger no longer, turning on the Order of Archamus and its puppet emperor, Am-Grek (*"The Grek are slow to anger. I took my time. Now I'm angry."*).
  - **Taredesiban:** making Archamus's light a holy war (*"Archamus is the Prime Good. Everything I do in his name is good. Everything."* · *"I don't conquer. I convert. Some just convert into ash."*).
  - **Oilkoumene:** a galactic emperor, as Tyromairon and Obsidnia were before them, sworn to take Obra-Spira back (*"Obra-Spira waits for its rightful ruler. I am coming home."* · *"Bow, lesser galaxy. The Oilkoumene Empire has returned, and it wears my face."*).
  - All 100 come round in a shuffled order; in blood red the voice in the dark still gets a word in. **Preview:** `?villain=chompy` (or `human`, `erisian`, `grek`, `taredesiban`, `oilkoumene`).
- **The evil main menu is spoiler-free.** A villain only names people you've already met, the way the Nostrapedia opens, and places you already know of:
  - **Hawthorne** (and Terra Imperia) once you've met him, or from Chapter IV. **Darius Ancin** (and the Federation, the Resistance), **Hak**, **Am-Grek**, the Erisian **Matriarch** and **Timpur IV** once you've met them, or, for your own race's leader, after Chapter I's dream.
  - **Tyromairon, Tyronihlus, Tyrotaronus and Obra-Spira** (its Warden, its great spire) for an Oilkoumene once they've dreamt the Fall of Obra-Spira, or from Chapter IV; **Obsidnia** from Chapter IV (a Taredesiban knows the name from the start: it's in their people's oldest story).
  - **Sevirrus, Archamus and the Order** are in your race's own lore, so they're there from the start.
  - Lines that would name someone you haven't met yet are held back, and the general lines (which name no one) make up the hundred; as you meet people, their lines join in.
- **The evil main menu says where you are, without your ship.** The good and neutral menus are as before: your companions walking beside you, and your ship in orbit when you saved out in space. On the evil menu there's no ship in orbit and no companions, but where-you-are still names the world: saved in space, the villain stands on the planet you were near (Carax, say, holding the world above it), and the panel reads **CARAX** over its system (**Sagittarius A***), with no "aboard your ship". Over a gas giant or a station, they stand in the dark instead, and the panel still names it.
  - **Laid out round the panel:** the villain's quote sits in a column on the right just above where-you-are, and the laugh in the top-right corner. On a phone held upright the laugh flashes between where-you-are and the menu; held sideways, the quote is up top above their head and the laugh beside them.
  - **Fixed:** a quote could vanish mid-line when the menu changed while it was being typed (loading a save, say): the old line's fade-out used to land on the new one.
- **The evil main menu gets more violent.**
  - **They crush the world.** Every 10 to 18 seconds the villain's hands clamp in and they squeeze the little Earth: it buckles and shudders, flares, spins hard, then springs back. There's a crunch of cracking rock, the camera jolts, and **CRACK**, **CRUNCH**, **QUIET NOW**, **SQUEEZE** or **POP** flashes beside them.
  - **Harder, more frequent twitches.** They twitch every half second to two seconds, often twice in a row, and sometimes with the crack of a joint. The camera shudders with them.
  - **Six different laughs.** HA HA HA, HA HA HA HA, a shrill HE HE HE, HAHA HAHA HA, HA… HA… HAHAHA, and KYA HA HA HA. The laugh comes every 7 to 12 seconds, shakes the camera, and scatters little *ha*s round the screen.
  - **Things they say between the lines.** Every couple of seconds a short line flashes up round the villain in split colours, like the HA HA HA: 47 of them, including *KNEEL*, *NO ONE IS COMING*, *LOOK AT ME*, *TICK TOCK*, *I CAN SMELL YOUR FEAR*, *WHERE'S YOUR HERO*, *SAY PLEASE* and *WRONG ANSWER*. About one in four is instead **whispered**: small, lowercase and blurred in and out, with a breath of sound (*i can hear you breathing*, *don't look away*, *behind you*, *you can't turn me off*). None of them name anyone, so they fit every chapter.
  - **Claw marks.** Every 9 to 18 seconds three glowing red slashes tear across the screen at a random angle, with a slash of sound.
  - **A word in the dark.** Every 15 to 27 seconds the screen drops to black for a split second, with one huge word on it (*MINE*, *KNEEL*, *OBEY*, *NO ONE*, *BEG*, *DOWN*, *RUN*): violet, or blood red with the red stacked on.
  - **A heartbeat.** A low heartbeat plays under the menu, with a dark red pulse closing in from the edges of the screen on every beat. It quickens while they laugh or crush the world.
  - **Rougher glitches.** The tearing comes more often and tears further, and now and then the picture drops out to black for a moment. A VHS roll bar crawls down the screen.
  - **Phones:** held upright, the flashed lines stay in the band above the menu; held sideways, and on desktop, they stay on the right of the screen, round the villain.
  - **Reduced motion:** with *reduce motion* on in the device's settings, there are no blackouts or words in the dark, and the camera shakes much less. None of the new effects are bright full-screen flashes.
- **The evil main menu's laugh is silent.** The villain still throws their head back, the camera still lunges and the HA HA HA still flashes, but the laugh no longer plays a sound. The crunch, slashes, whispers, glitch static and heartbeat are unchanged.
- **The evil main menu's villain moves like a nightmare.**
  - **Never quite still.** They breathe heavily, with a quick fill and a long let-out that lifts their shoulders and chest. Their hands never stop shaking, and shake harder when they're tense. Their weight shifts slowly from foot to foot, and their head rests cocked to one side, sometimes the other.
  - **A neck of their own, on this menu only.** The head now moves separately from the body: it's put on a pivot at the base of the neck when the menu opens and put back exactly as it was when you leave or change species. (A body that bends its own way, such as a skinned custom model, keeps its head fixed, and the body carries a little of the movement instead.)
  - **Every few seconds they do something a body shouldn't:**
    - **The head rolls over** onto the shoulder, slowly, to an angle it shouldn't reach, holds there, then **snaps back** with a crack.
    - **The head turns, and keeps turning,** past where a neck can go, then snaps round to face you.
    - **They freeze dead.** Not a breath, not a tremor; the world in their hands stops turning and the heartbeat stops. Then they shudder back to life.
    - **They lean in at you,** slowly, chin down, staring up from under the brow, then pull back.
    - **Their knees give way.** They drop with a thud, head lolling, and pull themselves back up in jerks, a crack at each one.
    - **One hand lets go of the world and reaches out at you,** shaking, then snaps back.
    - **They crack their neck:** four sharp snaps, each to a different angle.
  - **Stop-motion.** The head roll, the head turn, the knees and the neck-crack play in held frames, 9 a second, like stop-motion, while the breathing and shaking stay smooth the rest of the time.
  - **The laugh doesn't fade; it's cut off.** When the HA HA HA ends they stop dead into a flat stare, head lowered a little, in silence (no heartbeat, no words), then shudder.
  - **Twitches snap the head** sideways about half the time now, instead of the whole body.
  - **The world goes where they go.** The little Earth is now held by the body itself, so it moves with them as they lean, sway, twitch and drop.
- **Fixed: the evil main menu's villain coming apart.**
  - **The head stays on.** It used to roll and turn up to about 95° on a pivot at the very base of the helmet, and because a head is a solid part sitting on a solid body, it came away from the neck and looked detached. Now it turns only as far as a neck goes (up to about 26° side to side, 43° round, and a little up and down), on a pivot lower in the neck, and the chest turns a little with it. The head roll is now a slow tilt towards the shoulder, and the over-the-shoulder look turns the upper body as well as the head.
  - **The head is checked when the menu opens.** If moving its parts onto the neck shifted them at all, or a part is stretched so it can't be moved without warping, or there's no head at the top of the body, the head is put back and stays fixed, and the body takes a little of the movement instead. The head now only takes parts that are small and high up, never anything that runs down the body.
  - **They bend at the hips, not the ankles.** Leaning in, leaning back to laugh, swaying and twitching used to tip the whole body from the feet like a plank. Now the body turns about the hips, and the legs stay upright and planted under them.
  - **"Knees giving way" is now "doubling over".** The bodies have no knees, so swinging the legs forward just stuck them out. Now they fold forward at the hips, head hanging, and pull themselves back up in jerks.
  - **Twitches stay in range:** a head twitch is a sharp sideways snap of the head, and a body twitch is a jolt from the hips, no longer a fall to one side.
- **Playtest the evil main menu as all six races.** With `?villain`, a **VILLAIN PREVIEW** switcher sits at the top of the menu (on a phone held upright, just above the quote): **◀ RACE n/6 ▶**, or the **[** and **]** keys. It cycles the villain through Human, Chompy, Erisian, Grek, Taredesiban and Oilkoumene, swapping both their body and their race's hundred lines, which start over straight away.
  - Your own wanderer is used when they're that race; otherwise it's that race's default look, under your wanderer's name.
  - `?villain=grek` (or any race) starts on that race.
  - **It only changes the menu.** Leave it (Continue, New game, the creator) and your wanderer is themselves again; nothing is saved. If something else dresses them first (the creator's draft, say), that's left as it is.
- **War with the resident empires, and the evil main menu for a hero at war with a villain.**
  - **Declare war on a resident empire** from Diplomacy → Factions: each empire's card has **Declare war on them** (tap twice). Your own puppets and resistances can't be targeted. Any companion serving them comes home first.
  - **Villains declare war on you.** While residents found empires (Chapter III on), a villain-led empire may declare war on you: a notice, an alarm and a line in the zone chat. You're never at war with more than two of them at once, and a new declaration waits at least ten minutes after the last.
  - **How it plays out:** every 15 seconds the war score moves with your level and number of colonies against their strength, with some luck. At **100** their empire falls and its worlds are unclaimed again (+600 XP). At **−100** they win: they take one of your colonies (never Carax, Obra-Spira or a world won at the siege), or some of your units if you have no colonies. **Challenge** their ruler and win to end the war at once. Their card shows the war score, and its ruler taunts you in the chat while it lasts.
  - **Peace:** **Make peace** ends a war you started at any time. A villain who started the war refuses until the score is past 25; heroes and neutrals always accept.
  - **The evil main menu for a good wanderer.** An Enlightened Hero (alignment 34 or higher) at war with a villain's empire gets the evil main menu, in any chapter, with **that resident** on it: their body and looks, their race's hundred lines (still spoiler-free from what you know), and every line signed with **their name**, not yours. The panel still shows where you are and your own alignment.
  - **Several villains at once take turns.** At war with more than one villain's empire, they share the menu, starting with the most recent war: each says two of their race's lines, then the picture tears hard (a moment's blackout, unless reduced motion is on) and the next villain is standing there holding the world, in their own body, saying their own race's lines under their own name. It works for any number of them, and when a war ends that villain simply drops out of the rotation.
  - **A villain wanderer's own evil menu comes first:** if you're a villain yourself, the evil menu is yours, under your name, war or no war. Neutral wanderers get the normal menu.
- **Appoint a deputy to run your empire.**
  - **Diplomacy → Colonies → YOUR DEPUTY:** pick a companion and tap **Appoint a deputy** (or **Appoint instead** to swap, **Relieve** to end it). Any of the fourteen story companions can take the job: Orion, Nico, James, Khazglar, Charon, Kizna, Nyrexia, Croxian, Malia, James the Pontifex Maximus, Josiah Williams II, Javek, Tyrotaronus, and any Pontifex Maximus or Sister of Hawthorne you've made. They stay in your crew.
  - **They expand it for you:** every three to five minutes they claim an unclaimed world near the ones you hold (up to 24), marked in Colonies as "claimed by your deputy".
  - **They go to war in your name** with resident empires, every five to nine minutes at most and never more than two wars at once. A good deputy only goes after a villain's empire; an evil one goes after anyone but your own puppets.
  - **The story factions need your word.** A good deputy never goes to war with them. An evil deputy, in Chapter V, asks your leave every eight to twelve minutes ("Yes: war on … / Not now"). Say yes and the war is declared, and their forces add to its score (+3 now and then) on top of yours.
  - Good and evil here is the companion's own alignment chart: evil from −15, the same line their written alignment turns at.
- **The evil main menu with a deputy.** If you're a villain and you have a deputy, they hold the world on the evil menu, whatever their alignment, and you stand behind them with your right hand on their shoulder: still, breathing slowly, no nightmare twitches. The VHS, glitches, flashed words and crushes carry on around you both. The tallest companions are scaled down a touch and stand further aside so you're still in the picture. A good wanderer's menu is unchanged.
- **Your deputy talks: 2,800 new lines** (data/depLines.js, loaded only when needed). For each of the fourteen companions (the Pontifex lines are shared by every Pontifex and Sister), 100 **reluctant** lines for when they're good, about running a villain's empire and hating what it's for, and 100 **devoted** lines for when they're evil, embracing it. Each is written in their own voice: Orion's stubborn old soldier, Nico's lost century and her son, Charon's dry robot logs, Kizna's precise loyalty, Nyrexia's royal scorn, Croxian's Terra Imperia past, Malia's paperwork, James's code and debt, the Pontifex's reactor heart, Josiah's grief, Javek's fallen machine-kingdom, Tyrotaronus's ancient courtesy, and the rest. None of them name anything you might not have reached.
  - **On the evil menu** they do the talking, signed with their name, with one of your own villain's lines after every three of theirs.
  - **On comms** now and then (every few minutes) while you're a villain.
- **The Project BC and Sevirrus characters can be deputies too.** Bring Josiah Richards, Peter Chambers, Gareth Williams, Kevin Murderhorn or Lord Sevirrus aboard (Diplomacy → Crew) and they appear in the deputy picker. They run your empire exactly as the story companions do, hold the world for you on the evil menu, and go good or evil by their own alignment charts (Josiah, Peter, Kevin and Sevirrus start evil; Gareth starts good).
  - **1,000 more lines** in data/depLines.js (3,800 in all): 100 reluctant and 100 devoted for each of the five.
  - **Josiah Richards** talks of the Brent Cross Government Complex in Hendon (in his universe, where the shopping centre stands, Britain's seat of government, a Downing Street 2.0), his Norwich roots and the Norfolk sky, Emma, and his golden chains of office. He calls his enemies heretics (or, when he's good, catches himself doing it), and when he's evil: "I did one timeline. Why not another?"
  - **Peter Chambers** talks of Brent Cross and Hendon too, his Kingston roots (the river, the Saturday market), being a deputy all over again, and Emma Richards.
  - **Gareth Williams** trips, falls and files injury forms from Uxbridge, with two pistols that somehow always land. **Kevin Murderhorn** is quiet behind the mask, with Camden, the life debt from 2004, Chicago and his black chains. **Lord Sevirrus** remembers Janira Prime, the father he overthrew, Damix, his decade of fear and Alphinos, with the black sword and the snapping neck.
- **Chapter III's menu: Thomas Hawthorne, in cyan.** The way the voice in the dark mocks you on Chapter IV's blood-red menu, Hawthorne has the main menu's last word all through Chapter III (from the escape from New London): 60 lines of his, plus 5 for each species (one after every two), typed out in cyan and signed **— Thomas Hawthorne**, beside your wanderer on the right (on a phone held upright, at the bottom where the footer was).
  - **On the evil menu** in Chapter III, he gets a word in, in cyan, after every three of the villain's lines (in violet).
  - **Gone after Mercury:** once he dies in his last stand on Mercury, his lines stop for good. They never appear in Chapter IV (before the time skip or after) or Chapter V.
  - **Spoiler-free:** he only talks about what Chapter III has already shown you: New London and the Commons, Mars, Terra Imperia hunting you through Sol, and the friends you're gathering.
  - `?menu=ch3` previews it.
- **Main menus for the faction leaders.** At war with a story faction in Diplomacy, the main menu is its leader, alone in their throne room (your wanderer isn't in the scene), speaking to you in lines signed with their name, in their own colours.
  - **Who, and where:**
    - **Hak Chompjak V:** his throne room in Karribassa, with its canals (Chapter III); seated on his throne in Alphinos (Chapters IV–V).
    - **Darius Ancin:** the House of Commons, on Earth: green benches, the despatch box and the Speaker's chair.
    - **Vishara Erisconos:** the throne room of the Citadel el Erisconos, all ice and crystal (Alexia, while she holds it in Chapter III).
    - **Archamus:** the throne room of Archiostal, under its great light, for the Order of Archamus (Chapter III); with **Am-Grek** beside him for the Grek Empire (Chapters IV–V).
    - **Am-Grek:** the Bastion of Carax (Chapter III).
    - **Timpur IV:** the throne room of Timpur Prime, the senate's benches behind the crown (Chapters III–V).
    - **Lord Zark:** on the Catharsis world, in the open (Chapter III only). In Chapter IV the menu is the regular one, his blood-red voice and all, as before.
  - **Their own UI:** each throne room has its own colours (Chompy amber, Alphinos gold and crimson, Federation blue and Commons green, Erisian pink and ice, Archiostal gold, Grek green, Timpur teal, Catharsis violet) for the title's glow, the logo and the quote, and the panel in the corner names the throne room and says who is at war with you. Only on their menu: the white menu and Chapter IV's blood red are untouched, and the blood red still takes over (Chapter IV after the time skip, Chapter V on BLOOD RED).
  - **About 280 lines** in all, 20–30 per leader: Hak's House of Chompjak, Darius in the Commons, Vishara's cold patience, Alexia's stolen throne, Archamus the Prime Good, Am-Grek's faith, Timpur's republic and crown, and Zark's hunger. Archamus and Am-Grek take it in turns.
  - **They come first:** over the evil menu, a deputy, a villain resident and Hawthorne's cyan. At war with several factions, the leaders take turns, three lines each.
  - The camera holds still in a throne room (just a slow sway) so the throne stays behind them.
  - `?leader=hak` (or `alphinos`, `darius`, `vishara`, `alexia`, `archamus`, `grek`, `amgrek`, `timpur`, `zark`) previews one.
- **Archamus sits on his throne** in Archiostal, for the Order (Chapter III) and for the Grek Empire with Am-Grek standing beside him (Chapters IV–V), as Hak sits on his in Alphinos. A seated leader's throne is now sized to them: a low seat at their knee height and a back that towers over them, so the seat no longer hides them. Fixed: Hak wasn't placed on his seat properly.
- **Seated leaders bend at the knee.** The leader models swing each leg from the hip in one piece, so on the menu they now get knees: the parts of each leg wholly below its middle move onto a knee joint (the menu's leaders only, so nobody walks any differently in the game). Sitting, their thighs go forward, their shins straight down and their feet rest on the floor, and the throne's seat is built right under their hips, measured from the pose itself. Which way a knee bends is tested once for each model, since some models' legs face the other way.
- **Archamus is hooded** on the menu in Chapters IV–V too, on his throne in Archiostal beside Am-Grek (he was unmasked there before), signed "Archamus, the Prime Good".
- **Higher-quality graphics, starting with the main menu.** A new **Settings → Graphics** option: **ULTRA** (the default on computers), **HIGH** (the default on phones and tablets) or **LOW** (the menu exactly as it was, for slower devices). On HIGH and ULTRA the main menu gets:
  - **A real sky:** a dome shaded from the horizon up to the zenith in each look's own colours, with a glow along the horizon that matches the fog, so the ground melts into the sky instead of meeting it at a hard line. Thousands of twinkling stars of different sizes and colours (the brightest bloom), and a faint Milky Way band. A bright sky (Mars by day) hides most of its stars.
  - **Light from that sky:** reflections and soft fill light come from the sky of the look you're in (the ice, the planet you landed on, the blood red, the evil menu's violet, a throne room), half-desaturated so a red sky doesn't paint everyone red, instead of a grey studio.
  - **Post-processing:** multisampled HDR, bloom (the crystals, the aurora, the brightest stars, the braziers and Archiostal's light, the world in a villain's hands, your ship's engines on the space menu), ground-truth ambient occlusion on ULTRA (glows and see-through things don't cast it), and a light film grade: a touch more contrast and colour, a soft vignette, a little chromatic split at the edges, fine grain.
  - **Sharper, finer ground:** shadows four times as sharp, a finer terrain (256 or 200 segments a side instead of 160) with fine relief and roughness so the snow, sand and rock catch the light (a few smooth specks glint), rocks with real faces that cast shadows, and brighter-glowing crystals and aurora.
  - If the post-processing can't load, the menu draws as before. The rest of the game is unchanged for now.
- **Higher-quality graphics on foot.** The same Graphics setting (now also in the pause menu's **Options**) covers exploring: the open world (Antarctica, Africa, London, every planet), Antarctica's station, your ship's decks, ship landings and take-offs, and fist fights. On HIGH and ULTRA:
  - **Light from the sky you're under:** reflections and fill come from the sky panorama you can see, with its night, dusk and storm laid over it, rebuilt every couple of seconds as the day turns, so the light warms at sunset, greys in a storm and goes dark at night. The sky's ambient light is turned down a little by day to make room (not at night). Inside a lair the light stays the lair's own.
  - **Post-processing:** the same chain as the menu. Bloom is tuned to the time of day (only the brightest things bloom in daylight; lamps, fires, emissives and stars glow more at night and in lairs), with a light grade. On ULTRA, ambient occlusion (at half resolution) settles things into the ground and into corners.
  - **Sharper shadows:** the sun's shadow map is 2048 (HIGH) or 4096 (ULTRA) instead of 1024, with less shadow acne.
  - **Finer ground:** fine relief and roughness on the terrain (2 m tiles), so it catches the sun and a few specks glint.
  - LOW is unchanged. Cutscenes and space flight are next.
- **Higher-quality graphics in space.** The Graphics setting now covers flying (and the space pause, and atmospheric entry). On HIGH and ULTRA:
  - **A richer sky:** stars of every size and brightness (steady, as they are in a vacuum, the brightest bright enough to bloom) over a faint Milky Way with dust lanes and soft nebulae, tinted a little differently in each system and turning with its sky. The old dots give way to it (and come back on LOW).
  - **Bloom tuned for space:** the star's disc and glow, your engine flames, lasers and explosions glow; the star's disc and the flames are pushed bright enough to bloom. Plus the same light grade. Ambient occlusion stays off out here: the distances are too vast for it.
  - **Light for your ship:** reflections come from the star where it really is, in its own colour (a black hole's light much dimmer), and from the world you're flying near, as large in your reflections as it is in your sky and lit or dark by which side of it you're on. It updates as you fly, so the Nostra's metal hull and gold trim catch the light.
  - LOW is unchanged. Cutscenes are next.
- **Higher-quality graphics in cutscenes.** The Graphics setting now covers the cutscenes too: the opening (the galaxy and the Earth), the prologue, the dreams, the farmhouse and Nico's house, Chapter II's intro, the travel and ferry scenes, the cantina, the trial, the escape, the flashbacks, Javek's night, the nightmares (and their shot from the ship), Hawthorne on Mars, the ship scenes, James's reveal, the Chapter IV endings, Lord Zark's arrival, Orion's seal and the crew at Carax. On HIGH and ULTRA they go through the same post-processing: multisampled HDR, bloom (fires, braziers, eyes, suns, the galaxy's core), the light grade, and on ULTRA ambient occlusion wherever the shot is close enough for it (never in shots framed for vast distances). Each cutscene's own shadow-casting lights get sharper shadow maps (capped so a scene full of lights can't run out of memory), and LOW puts them back. Hawthorne's death keeps its own hand-graded look, as before. The scenes in the world (the trial, the ferry, the flashbacks) also get the world's light from the sky.
- **Archamus and Lord Zark look like the gods they are.** Wherever their bodies appear (their boss fights, the leader menus, the Chapter IV endings and the nightmares, the cutscenes, the Nostrapedia), they're dressed the moment the model loads, on every Graphics setting:
  - **Archamus, the Prime Good:** true polished gold under a clear lacquer (it was flat, plastic yellow), brushed steel, cloth with a soft golden sheen, his eyes and gems blazing; a golden light along every edge of him; a **sunburst halo** turning slowly just behind his head (rings and rays, gently pulsing); a soft radiance behind him; **motes of light** drifting up around him; and a warm light that falls on whatever is near.
  - **Lord Zark, the Prime Evil:** **polished obsidian with an oily violet sheen** (it was matte grey), polished bone, dark crimson flesh; his embers and the molten fissure in his chest white-hot and flickering, his eyes burning; a crimson edge-light; **an eclipse behind him**, a black sun with a corona of red fire licking round it; **embers rising** and **shadow smoke** curling off him; a red glow at his feet and a red light on everything near.
  - On HIGH and ULTRA it all blooms. None of it counts toward their height (they stand exactly as tall as before), casts a shadow or catches ambient occlusion, and every copy of them animates from one clock.
- **Round particles.** Embers, sparks, dust, gore, debris and blood drops that were drawn as little squares are drawn as soft round dots now, everywhere (bloom had made the squares show). The starfields' pixel stars are left as they are.
- **Everyone else upscaled too: your wanderer, every species (and so every resident and every wanderer), the companions, the leaders, the crowds and the cutscenes' cast.** Every character body has its materials upgraded the moment it loads, keeping everything it had (colours, textures, faces), and reading each part by its name:
  - **Metal and gold** are real metal now, polished, with a clear coat; **glass, visors, lenses and eyes** have a deep gloss; **leather** a light polish; **cloth** (puffers, coats, gowns, undersuits, denim) and **hair** a soft sheen; **skin** a faint warm sheen; anything that glows (eyes, lights, screens, reactors) is bright enough to bloom.
  - **Fine relief** on HIGH and ULTRA, drawn on each part from its own shape so it moves with them: a weave on cloth, grain on leather, strands in hair and beards, a brushed finish on metal, a faint texture to skin. It fades out wherever it would be smaller than a few pixels, so it never turns to noise at a distance. LOW leaves it off.
  - **A cool edge-light** keeps every character readable against dark scenes.
  - Archamus and Lord Zark keep their own godly dress on top of all this.
- **The Project BC and Sevirrus characters, majestic.** On top of everyone's upscaled materials, each has a presence of his own wherever he appears (your crew, a deputy holding the world, the Nostrapedia, the cutscenes):
  - **Josiah Richards, the Prime Secretary:** a gold edge-light; **the seal of his office** turning on the ground beneath him, a golden clockwork dial with rings, hour marks and a sweeping hand (he reset time itself); golden motes circling him like clockwork; his golden chains of office polished to real gold.
  - **Peter Chambers, the Deputy:** a cold steel-blue edge-light; **a scope's reticle** turning slowly at his feet (he does his damage from a distance); faint cold motes and a low creeping smoke.
  - **Gareth Williams:** a warm edge-light; **luck, made visible:** four-pointed glints twinkling in and out around him.
  - **Kevin Murderhorn, the Black Mask:** a violet edge-light; **a pool of shadow** at his feet with a violet rim; black smoke curling off him; faint violet embers; his black chains glossy as obsidian.
  - **Lord Sevirrus, the Usurper Prince:** a crimson edge-light; **a crown of red light** hovering over his head, flickering, cracked, the one he stole; crimson smoke and red embers.
  - **Every character's weapons** (chains, rifles, pistols, swords) now get the upscaled materials too.
- **The imported characters at Archamus and Lord Zark's level.** Peter Chambers, Gareth Williams, Kevin Murderhorn and Lord Sevirrus, wherever they appear (your crew, a deputy holding the world, the Nostrapedia, the cutscenes):
  - **Brighter:** each carries his own colour along every edge, with a hotter, thinner line on the very rim. Reflections are deeper, whatever glows is brighter and breathes slowly, metal is polished under a clear coat, visors and glass have an oily sheen, and cloth and hair a sheen in their colour. Their weapons blaze with them.
  - **More presence:** Peter has a cold radiance behind him, Gareth a warm one, Kevin a violet crown of thorns over a violet glow, and Sevirrus a crimson glow at his feet.
  - **Simpler:** no glitter and no circles on the ground. Peter's reticle, his cold motes, Gareth's twinkling glints and Kevin's shadow pool are gone. Their smoke, embers and Sevirrus's crown stay.
  - Companions, residents and your wanderer keep the upscaled look they had, with no presence of their own.
- **Josiah Richards is a god.** The Prime Secretary who reset time itself, from the Earth to the edge of the Laniakea Supercluster, now stands as Archamus and Zark do:
  - **A clockwork dial of light** behind his head: rings, hour bars doubled at the quarters, minute ticks, a turning gear ring, three hands, and a second hand that ticks. Rays reach out past the rim.
  - **The seal of his office**, vast, at his feet. **Two orbits** circle him like an orrery, a bright body running round each.
  - **Golden motes that move only when the clock ticks**, and **the universe streaming in towards him**. A golden radiance glows behind him.
  - **His suit** is black silk-wool with a sheen of gold. Every seam is a thread of gold and the buttons are gold. His eyes are still his own, human, and his golden chains blaze.
  - His name and lines in chat and on comms are gold.
- **Fixed:** residents could stop the world drawing. Each resident's body has its own copy of its materials, and since the character upscale those copies carried their edge-light colour as a bare number, which the renderer couldn't use. Copies now rebuild their settings first.
- **Fixed:** effects that recolour every part of a character (a companion darkening as they turn, ghosts, flashes) could hit a god's or an imported character's aura and throw an error. Auras can now be recoloured harmlessly, and copies keep the shared clock instead of freezing. Auras can never catch a tap meant for the ground either.
- **Fixed:** Archamus's radiance showed its rectangle's edges. It now fades to nothing before the edge.
- **Fixed:** Josiah no longer carries a light of his own. He travels with you as crew, party and deputy, and a light arriving and leaving with him would have made every material in the scene rebuild each time, a stutter on phones.
- **The Archiostal Raceathon: hoverboard racing (Chapters III–V).** A racing ground in the gardens of Archiostal, across the landing pad from the Low-G Lounge. It has a gold gate under its sign, a grandstand in the factions' colours, a big screen showing the circuit with riders going round it, two boards on show, a ribbon of glowing track looping over it all, and a beacon you can see across the gardens.
  - **Talk to the race marshal at the gate:**
    - **Open race:** against the regulars, Archiostal's own pilots and the ones who fly in (Grek, Chompy, Erisian and human).
    - **A faction leader, or all of them at once:** whoever leads each faction now, as the leader halls know it. That's Hak; Vishara, or Alexia while she holds the Citadel; Darius; Timpur IV; Am-Grek; and Archamus, once you've met him (until then he watches from his throne). The Raceathon is holy ground under Archamus's law, so even a leader you're at war with comes to race. Never the Catharsis, and never the dead.
    - **Your companions:** everyone travelling with you, and anyone waiting aboard your ship. Not those lent to another faction or down a lair.
    - **Your records.**
  - **The Sanctum Ring Circuit:** 1.8 km of banked track over the gardens, climbing to 30 m. It has a long start straight, sweeping rights, a left-hand S and two hairpins, gold arches, five boost pads, the start gantry with its lights, and a grandstand with a crowd. The gardens below have a lake, trees and white-and-gold spires, with the ring of Archiostal arching over the horizon and Malana beyond.
  - **Hoverboards:** everyone rides standing on a board in their own colour (their real body: you, the leaders, your companions), arms out, leaning into the turns, with a glowing keel and thrusters and a trail of light behind. Name tags float over your rivals.
  - **Three laps.** The countdown lights go red, red, red, then green. Brake for the hairpins or hit the wall. The boost meter refills as you ride, and the boost pads fill it at once.
    - **Keyboard:** W / ↑ to go, S / ↓ to brake, A D / ← → to steer, Shift or Space to boost, Esc to pause.
    - **Phone:** your board goes on its own. Drag on the left half to steer, and hold BOOST or BRAKE on the right.
  - **Rivals ride by skill:** the best (Archamus, Josiah Richards, Hak) ride as fast as you can, and the regulars a little slower. They take the inside of each bend, brake in time and boost on the straights, and the pack stays close. Boards bump. Your rivals talk: a line at the start, when you pass them or they pass you, and at the end, in their own voices (Hak's pride, Josiah's time, Charon's protocols, Sevirrus's teeth…).
  - **The HUD:** your place, lap, time and best lap, the standings, a map of the circuit with everyone on it, your speed and the boost meter, and speed lines when you're flying. Pause any time to resume or retire.
  - **Prizes by place:** 260 / 130 / 60 units in an open race, 600 / 300 / 150 against leaders, 220 / 110 / 50 against companions, plus XP. Your best race and best lap are recorded, and the first time you beat each leader is remembered. The screen over the stand shows your best.
  - **Race again** with the same field, or **leave** and you're back in the gardens by the gate.
  - `?race` previews an open race from the title, `?race=leaders` every leader, and `?race=comps` a handful of companions.

### Performance: the same graphics for far less work

The picture is unchanged: every setting looks exactly as it did. Tested frame by frame, with the new paths on and off, the ambient occlusion comes out pixel-identical, and the final image differs by at most a rounding step in a few hundred pixels.

- **Shadows drawn once a frame.** The ambient occlusion pass (ULTRA) used to draw every shadow map a second time. It now reuses the ones from the scene pass.
- **Bodies merged for the passes that only need shapes.** Every character is built from hundreds of small parts. The shadow pass and the ambient occlusion pass (which ignore materials) now draw each joint's rigid parts (an arm, a head, a rifle) as one merged mesh. The colour pass is untouched, so every part keeps its material, detail and glow. Parts that move on their own, change shape, are see-through or cut out are drawn as before. A group whose parts keep changing stops being merged for a while, and merged meshes nobody has drawn for a while give their memory back.
- **Off-screen actors are skipped.** Cutscene actors and the crew were set to always draw, even behind the camera. They're now culled against bounds measured from their own shape, so nothing on screen can pop, and their shadows still fall correctly.
- **Less bookkeeping in the ambient occlusion.** One pass over the scene now replaces three each frame.
- **The screen's own multisampling is off on HIGH and ULTRA.** The post-processing already smooths the picture. LOW (if you started on it), the Species Creator, the Nostrapedia and the adventure studio still get smoothing through a small pass.
- **Music and voice packs load when first needed** (about 96 MB that used to load at start-up: the combat, Antarctica, Africa, Chapter IV menu and cantina-fight music, and every voice pack from Chapters I–II). The combat tracks and your region's music are fetched quietly in the background once the game is up. Models still load as before.
- **Faster unpacking** of the packs, with the browser's own base64 decoder where it has one.

Measured draws per frame on ULTRA (before → after):
- Africa, open world, sun shadows: about 9,700 → 1,800
- The ship with the full crew aboard: about 6,200 → 2,750
- Main menu: about 490 → 160
- Space: unchanged (it was already light)

### Auto-tune: ULTRA on any machine

HIGH and ULTRA now tune themselves to the machine, so even a slow laptop can stay on ULTRA with every effect on (bloom, ambient occlusion, shadows, the grade, the upscaled characters).
- **It watches real frame times.** When frames drop below about 50 a second, it eases the costliest work one step at a time. It never switches an effect off:
  1. The ambient occlusion takes 8 samples instead of 12, at quarter resolution.
  2. Multisampling goes from 4x to 2x.
  3. The post-processing draws at 85% resolution.
  4. The sun's shadow map is 2048 instead of 4096.
  5. The post-processing draws at 75%, then at 67% for the last step.
- **When there's headroom again, it gives the steps back** one at a time. A step that proves too much is left alone for a while, so the picture doesn't keep switching back and forth.
- **A fast machine never leaves full quality.** The step a machine settles on is remembered between visits, so a slow laptop starts where it left off instead of stuttering while it re-learns.

### Faction leaders' menus play their themes

When you're at war with a story faction and its leader holds the main menu in their throne room, the menu now plays that leader's own theme instead of the usual title music:
- **Hak:** Descendant of Shakhak.
- **Vishara:** The Child of Eris.
- **Darius:** The Guardian of Humanity.
- **Archamus:** The Light Egg (also with Am-Grek beside him). His fight still opens with The Prime Good.
- **Am-Grek:** Wonders of Laniakea (Combat).
- **Lord Zark:** The Prime Evil.

At war with more than one faction, the theme changes with each leader as their turn on the menu comes up. Alexia and Timpur IV have no theme of their own, so their menus keep the usual music. If a theme can't load, the usual menu music plays.

**Fixed:** with a save that was already at war, the original NOSTRAVECTOR theme kept playing over the leader's menu. The menu checks which leader it's showing every frame now, so the music follows as soon as the wars are read.

### Lord Zark's menu: the Chapter III menu and his blood red, clashing

At war with the Catharsis in Chapter III, Lord Zark's throne-room menu is now a fight between the Chapter III menu's ice-blue and Chapter IV's blood red, instead of its own violet:
- **The ice-blue holds the menu at first.** Then the red tears through in glitches, floods the panel, the logo, his words and the menu's highlights, and the blue claws it back. It repeats every 11 seconds.
- **The title never settles.** NOSTRAVECTOR carries both colours at once, split either side, and flickers and jitters the way the blood-red menu does.
- **His words are split in both colours too**, and his signature takes the blood red.
- **Preview:** `?leader=zark`.

### The Raceathon: pick your own field

The race marshal has a new option: **Pick your own field… (leaders and companions)**.
- **Mix any faction leaders with any of your companions.** Tap each to add them (✓) or take them off (+), then **Race!**.
- **The grid holds 7 rivals besides you.** If you pick fewer than 3, the regulars fill the grid; otherwise it's only who you picked.
- **Prizes:** if any leader rides, it pays like a leaders' race (600 / 300 / 150 units); if not, like a companions' race. Leaders you beat go on your record as usual.
- **Same rules as before:** Archamus still won't ride until he's ready, and a leader or companion who's no longer available drops out of your pick.
- **Race again** keeps the same field.
- **Preview:** `?race=mix` (Hak, Vishara, Orion and Nico).

### The Raceathon: the importables ride too

Your own field (**Pick your own field… (leaders, companions, importables)**) now also lists the importables: everyone in Custom Creations' characters, whether or not they travel with you.
- **The built-ins:** Josiah Richards, Peter Chambers, Gareth Williams, Kevin Murderhorn and Lord Sevirrus.
- **Your own uploaded characters.**

Each rides as their own model, rigged as in Custom Creations, and the built-ins bring their own racing lines and riding skill. Anyone already travelling with you as a companion is listed once, as a companion. The option is always at the marshal now, since the importables can always ride. `?race=mix` now adds Kevin Murderhorn and Lord Sevirrus to the preview field.

### Long choice lists scroll

A list of choices too long for the screen (the Raceathon's own field with every leader, companion and importable, for one) now scrolls inside the box, so nothing runs off the screen:
- **▲ and ▼ buttons** beside the list scroll it, and each greys out at its end of the list.
- **The mouse wheel and a swipe** scroll it too.
- **A list that redraws itself keeps your place:** ticking riders on and off in the Raceathon no longer jumps you back to the top.

Short lists look exactly as before: the buttons only appear when the list is too long to fit.

### Your enemies appoint deputies too (Chapters III–V)

Every ruler you're at war with now does what you do: they **appoint a deputy**, and the deputy holds a world against you.
- **Resident empires.** A resident ruler at war (with you or with another empire) picks the strongest deputy they can: **a companion you offered them** first (Diplomacy → Crew → Offer to a faction…), then **their highest-level guildmate**. The deputy holds one of the empire's worlds at the front (the one nearest your colonies, or nearest the empire they're fighting), never the capital.
- **The story factions.** At war with a faction, its leader (Hak, Vishara or Alexia, Darius, Archamus, Am-Grek, Timpur IV, Lord Zark, Hawthorne) makes **a companion you lent them** their deputy, or else one of **their own officers** (three or four each, e.g. Grand Marshal Kezrak and Admiral Thessa Vorn of the Chompy Empire, Vice President Amara Okafor of the Federation, Legate Marcus Vale of Terra Imperia). They hold a world that isn't the capital or the leader's hall, and stay off the story's own worlds (Mercury, Earth, Janira Prime, Eris, Charon, Mars) while anywhere else is left.
- **A smarter war.**
  - A resident deputy adds to their empire's strength (a companion counts for even more), **grows the empire** every four to six minutes as your deputy grows yours, and when you're winning (war score 45 or more) **rallies a counter-offensive** now and then (−10).
  - A faction deputy **goes to defend a world you bombard** (more often than not: they'll be waiting when you land), and every four to seven minutes may **lead a counterattack** that takes back a world you occupied (−12; bombard it again to retake it).
- **The invasion: beat their deputy.**
  - A story faction's deputy: **bombard their world from orbit and land**. They wait by your ship with two guards, in place of the governor (*Challenge · … their deputy on …*). Win and the world is occupied as usual, **plus 20 war score**.
  - A resident empire's deputy: **land on their world** (no bombardment needed). Win and **the world falls from their empire, plus 25 war score**.
  - A companion who was their deputy **comes home to your crew**. Anyone you beat as a deputy sits out the rest of that war.
  - **Then the ruler replaces them**, a minute or two later, with someone else **on another world**: their next guildmate (if they have one left) or their next officer. When nobody's left, they say so, and the ruler stands alone.
  - Diplomacy shows who holds what: the war card (*Their deputy: … holds …*), the resident empire's card and its row in the Resident empires panel, and a lent companion's card (*They're Hak's deputy now, holding …*).
- **The main menu: the leader's hand on their deputy's shoulder.**
  - **A faction leader's throne room**, when they have a deputy: the deputy stands in front, and the leader stands behind them with their right hand on the deputy's left shoulder, as you do with yours on the evil menu. Hak in Alphinos and Archamus in Archiostal **rise from their thrones** for it (the empty throne stays behind them). The deputy is sized against the leader, and the leader's arm reaches down or across to fit. The deputy speaks between the leader's lines, signed with their name.
  - **A villain resident's menu** (a hero at war with their empire), when they have a deputy: the deputy holds the world, and the resident stands behind them, hand on their shoulder. The deputy does most of the talking, about the ruler behind them; the ruler gets a word in after every two.
  - **Previews:** `?leader=hak&dep=orion` (any leader, any companion; `dep=off0` to `off3` for one of their officers) and `?villain&dep=croxian`.
- **Every companion has new lines for it: 838 in all** (`data/depLines2.js`, loaded only when needed). For each of the fourteen companions and the five imported characters (the Pontifex set is shared by every Pontifex and Sister), 10 lines each for **serving a resident's empire** and **serving a faction leader**, **good** (torn, holding the world for the people on it, still fond of you) and **evil** (relishing it). Each in their own voice, naming the ruler or leader they serve. Plus the residents' own deputy lines (hero, neutral and villain) and six for each faction's officers. They're heard on the menu, on comms when a deputy is appointed or posted, in the zone chat, and as the deputy's opening words when you fight them.
- **Fixed:** a faction governor (and the guards round them) could fail to appear on some species' worlds (the Chompy Empire's, for one), because their uniforms were dressed without any colours. They wear their faction's colours now.
- Saves: a story faction's deputy in `dip().fdep` on your wanderer; a resident empire's in its own entry (`resEmp.emp[id].dep`). `?depdebug` exposes the deputies to the browser console (`window.NV_ED`) for testing.

### Puppets answer the call, and you can set the factions on each other (Chapters III–V)

- **Who answers to whom.** The Republic of Timpur and the Erisian Empire are the Chompy Empire's puppets. While Alexia holds Eris in Chapter III, Eris is Terra Imperia's puppet instead, so it never fights for Hak then. In Chapter III the Grek are the Order of Archamus's puppet, and the Catharsis the Grek's, so the Order's wars reach all the way down to Lord Zark.
- **Your wars bring in the whole bloc.** Declare war on a faction and its puppets come in on its side, and theirs (the Order calls the Grek, and through them the Catharsis). A puppet's overlord comes to defend it too, so a war on the Republic of Timpur is a war on Hak and Vishara as well.
  - Each faction that joins has its own war: its own score, hall, governors and deputy.
  - Make peace with the faction you declared on, or beat it, and the ones it brought in stand down with it. You can also make peace with any of them on its own.
  - Diplomacy shows each faction's bonds (*Puppet of …*, *Puppets: …*), who would join if you declared on them, and who brought whom into your war.
- **Set two factions on each other** (Diplomacy → Factions → *Set them on each other*). Pick the attacker, the target and a casus belli: Vassalisation, Tribute or Conquest (take some of their worlds).
  - The factions never start wars with each other by themselves: only you can set them off.
  - Each side calls its own bloc in beside it.
  - **A faction set on its own puppet loses it.** The puppet breaks away, and "puppet of …" comes off its banner. The same goes for a puppet that turns on its overlord, or on another of its overlord's puppets.
  - Their wars play out over time, side's strength (worlds and leaders) against side's, with a bar for each.
  - **Outcomes:** Vassalisation makes the loser the winner's puppet (on its banner), Tribute makes it pay (on its banner), and Conquest takes up to three of its worlds. Those worlds fly the winner's flag (*taken from …*), and the winner's traders, fleet and wars go with them. A failed attack costs the attacker a world.
  - Worlds never change hands if they're a capital, a leader's hall, the story's own worlds (Mercury, Earth, Janira Prime, Eris, Charon, Mars), Archiostal, Carax or Aridaxx.
  - **Broker peace** ends any of them. In Chapters III and IV you're warned first, since their wars can move worlds and puppets the story relies on.
  - The Republic of Timpur's First Consul answers to whoever holds it now ("of a free Republic" once it breaks away).
- Saved on your wanderer, in `dip().fx`.

### Lord Zark takes the Bastion of Carax (Chapter III)

Set the Catharsis on the Grek in Chapter III (Diplomacy → Factions → *Set them on each other*), and it isn't a war like the others.
- **The dash.** The Catharsis breaks away from the Grek, and Lord Zark's fleet dashes from **Ulmira Hollow**, one of the Catharsis's first systems at the core, **to Carax**, to take the Bastion from Am-Grek himself.
  - It takes two and a half minutes. Nothing is decided until they get there.
  - On the galaxy map the fleet races along a crimson dashed line with its wake behind it, labelled *Lord Zark · The Catharsis fleet · Dashing to Carax* with a countdown. Comms report its progress.
  - Diplomacy says so too, and warns you before you set them off.
- **The siege.** When the fleet arrives, the siege of the Bastion begins: *Am-Grek holds*. The galaxy map rings Carax, and the dark at the gate pushes the war Zark's way.
  - If the Grek (and the Order, beside them) hold, the siege is broken and the fleet falls back.
- **The surrender.** If Am-Grek falls in his Bastion, **he surrenders his lands to Zark**.
  - Every world of the Grek, Carax with it, flies the Catharsis's flag: *surrendered by Am-Grek*, and Carax becomes *the Bastion of Carax, Lord Zark's court*.
  - The Grek Empire is gone from Diplomacy for the rest of Chapter III. Your war with the Grek ends, and whoever it brought into your war stands down.
  - **Lord Zark's hall moves to Carax.** At war with the Catharsis, you face him in the Bastion.
  - It's Chapter III only: Chapter IV's galaxy is the story's own.
- **His menu moves to the Bastion, darker and more sinister.**
  - At war with the Catharsis afterwards, Zark's leader menu is no longer out on the Catharsis world. He stands in the Bastion of Carax, in almost no light.
  - The braziers burn low and red, and a red glow pools where he stands. The Grek's green banners are torn short on the walls, and one lies trampled on the floor. Chains hang from the dark, and crimson and violet embers drift up.
  - **Am-Grek kneels beside him**, head bowed.
  - The menu's colours go crimson on near-black, with a slow heartbeat, a flicker in the title and a vignette closing in.
  - **12 new lines** for Zark in the Bastion come first ("I ran from Ulmira to Carax faster than their prayers. Remember that, wanderer."), then his own. Am-Grek breaks in now and then, signed *Am-Grek, kneeling* ("Forgive me, Prime Good. I could not hold the Bastion.").
  - **Preview:** `?leader=zarkbastion`.
- Saved in `dip().fx` (`zark`, `fell`).

### The two years remember who took Carax

If Am-Grek surrendered Carax to Lord Zark in Chapter III, Chapter IV no longer has Zark capture it a second time.
- **While you slept (the two years):** the map opens with Carax and every world of the Grek already in the Catharsis's red (the Order's Archiostal stays green).
  - Line two tells it as it happened: *"Before you fell, Lord Zark had already taken Carax. Am-Grek knelt in his own Bastion, and gave him every world the Grek had."* Carax pulses on the map rather than falling.
  - Line three becomes the Grek's uprising: *"In the chaos after your death, the Grek rose from Malana, and took back what their Hierarch had given away."* Their worlds turn green again, all but the core.
  - The rest plays as before, as the Catharsis takes the Grek's worlds back one by one until only Malana is left.
- **Waking on Archiostal:** Am-Grek's two lines about the Catharsis breaking its chains and Carax burning become *"…Then I knelt to Lord Zark in my own Bastion, and gave him everything."* and *"While you slept, my people rose and took back what I had given away. Carax, never. Then they took our worlds again, one by one."*
- The rewritten lines are subtitles only, since the recordings tell the other story. Every other line keeps its voice.
- **Previews:** `?ending=timeskipzark` and `?ending=amgrekzark`. `?ending=timeskip` and `?ending=amgrek` still play the usual telling.

### Hidden: Lord Sevirrus in Hak's court, or Zark's

Lord Sevirrus is Hak Chompjak as a boy, three hundred years before his redemption. Offer him to the Chompy Empire or to the Catharsis (Diplomacy → Crew → Offer to a faction…) and they have something to say about it.
- **When you offer him (once per playthrough for each):** Hak, or Lord Zark, calls in, and a conversation plays as soon as you're free. How it goes depends on whether Sevirrus is good or evil.
  - **Hak:** *"You have sent me the one soldier I can never trust. Myself."* A good Sevirrus asks the emperor he becomes for his first order ("Guard Janira's people. Every one of them. The ones you would have burned."). An evil one promises to learn every door of the palace ("Try. I locked them myself.").
  - **Zark:** *"My prince. My little crowned knife."* A good Sevirrus refuses him ("You found a frightened boy and painted his leash gold."). An evil one kneels, and Zark promises to show the old man in blue spectacles on Aridaxx what he was.
- **On their menu, at war with you while he serves them:** Hak or Zark talks about him before anything else, six lines each ("He looks at my spectacles the way I look at his sword." · "Hak wears spectacles so he never has to see what he was. I have the original, and he sees perfectly.").
- **As their deputy:** Sevirrus has his own lines for serving each of them, six good and six evil. They play on the menu, where Hak's hand on his shoulder is his own hand three hundred years on (or Zark's, cold), and when you come to fight him.
- **Spoiler-safe:** Hak's side waits until you've met Hak, as the Sevirrus and Hak Easter egg does.
- Lines in `data/depLines2.js` (`_sev`); subtitles only. **Previews:** `?leader=alphinos&dep=sev-sevirrus` and `?leader=zark&dep=sev-sevirrus` (or `zarkbastion`).

### Phones, and fixes (deputies, faction wars, the Bastion)

Every screen from the last few updates was checked on a phone (iPhone 13 size), held upright and sideways: the leader menus with a deputy, Zark's Bastion, the villain menu with a deputy, Diplomacy's faction cards and *Set them on each other*, the galaxy map's Catharsis fleet, the deputy waiting on the ground and the fight, and the two years after Am-Grek's surrender.
- **The Catharsis fleet's label on the galaxy map** sat right on top of the core's crowded names (Steca Prime, Sagittarius A*) and couldn't be read on a phone. It now sits on its own dark plate above the fleet, with a thread down to it, kept on screen.
- **Zark's Bastion menu:** the title and his words were too dark to read on a phone. Both are a little brighter now, still crimson.
- **Set them on each other:** the three pickers share the row evenly, and stack cleanly on a phone held upright.
- **Facing an enemy's deputy:** the choice now says who you're facing (*Their deputy · LV …*) rather than *Your reply*.
- **Fixed:** while you had set factions on each other, every world's flags were redrawn every ten seconds, even when nothing had changed hands. Now the score just ticks, and the flags are redrawn only when a war ends.
- **Fixed:** the notice when a war between factions ended cut its sentence off mid-word. It now says who won, and the whole outcome goes in the log.
- **Fixed:** if you paused or took off partway through the conversation with Hak or Zark about Sevirrus, the next part could pop up wherever you were. It now waits until you're back on your feet.

### What if Hak took everything? (Chapter III, and the two years)

Another branch for anyone who sets the factions on each other in Chapter III: set the **Chompy Empire on the Grek** (Diplomacy → Factions → *Set them on each other*). Diplomacy says what's at stake before you go ahead.
- **If the Chompy Empire wins, it takes every world the Grek hold.** That's Carax, Malana and the Grek's space, and also **Archiostal**, the Order of Archamus's garden station (its gardens with it), since the Order fights beside its puppet.
  - The worlds fly Hak's banners: *taken from the Grek*, *Carax, taken from Am-Grek*, *Archiostal, taken from the Order of Archamus*.
  - The Grek and the Order are gone from Diplomacy for the rest of Chapter III, and any war you had with them ends. The Catharsis, the Grek's puppet, answers to no one now.
- **Hak's menu** (at war with the Chompy afterwards, in Chapter III) opens with four new lines: "Archiostal flies my banners. I still kneel under its dome. Archamus has not said a word." · "Archamus will come for his station. When he does, I will not raise my sword to him."
- **The two years (Chapter IV) tell it the way it went.** It still ends on the same Chapter IV galaxy.
  - The map opens with all of the Grek's space, Carax and Archiostal in Chompy purple.
  - *"Before you fell, the Chompy Empire had already taken every world the Grek held. Even Archiostal flew Hak's banners."*
  - *"In the chaos after your death, Archamus came down from his light. He took Archiostal back, then Malana."* Malana's system turns green, with a pulse for each.
  - *"And while the Chompy and the Grek fought over what was left, the Catharsis turned on its masters, and took Carax."*
  - Then the two years as ever: the clashes, the Catharsis taking what the Chompy had won and the Grek had clawed back until only Malana was left, the Chompy holding their borders, you asleep. The map finishes on exactly the usual Chapter IV map.
- **Waking on Archiostal:** Am-Grek's two lines become *"Before you fell, the Chompy took everything we had. Even this station. Archamus came down himself to take it back."* and *"And while we fought the Chompy for our own sky, the Catharsis broke its chains and took Carax. Then they took our worlds, one by one."*
- The new lines are subtitles only; every unchanged line keeps its voice. If Lord Zark took the Bastion instead, his telling plays (the two can't both happen).
- **Previews:** `?ending=timeskiphak`, `?ending=amgrekhak`, and `?leader=hak&hakarch` for Hak's lines.
- Under the hood: the two years now play from a script per telling, so further what-ifs can rewrite any line, or what the map does under it.

### What if you set the whole galaxy at war? (Chapter III, and the two years)

The last of the what-ifs for *While you slept*: everyone against everyone.
- **In Chapter III, set the factions on each other until every faction still standing is at war with another, all at once.** At least two of those wars must be ones you started.
  - Puppets called in beside their overlords count.
  - So does the War on Sol: Terra Imperia's war on you, Eris and the Federation, with the Chompy and Timpur dragged in, covers the factions it involves.
  - When it happens: *"Every empire against every other · THE GALAXY IS AT WAR"*.
  - Diplomacy's *Set them on each other* card keeps count in Chapter III (*At war right now: 7 of 8 factions*), and says so once the whole galaxy is burning.
- **The two years tell it the way it went.** It still ends on the same Chapter IV galaxy.
  - *"Before you fell, you set the whole galaxy at war. Every empire against every other."* Every empire's space breathes, and the borders start to churn.
  - *"In the chaos after your death, no one could tell a friend from an enemy. Borders changed by the hour."* Dozens of systems change hands, each to whoever holds the nearest system that isn't theirs, until the map is a patchwork.
  - *"And while the empires bled each other dry, the Catharsis waited. Then it struck, and took Carax."*
  - The clashes play on with the borders still churning. Then: *"World by world, the Catharsis took what the others had torn from each other, until only Malana was left to the Grek."* · *"The Republic of Timpur and the Human Federation of Sol counted their dead, and held what was left."*
  - The map finishes on exactly the usual Chapter IV map.
- **Waking on Archiostal:** Am-Grek's line about the Catharsis breaking its chains becomes *"While you slept, the whole galaxy tore itself apart, every empire against every other. The Catharsis broke its chains in the noise, and no one heard it."*
- New lines are subtitles only; unchanged lines keep their voice.
- **If more than one what-if happened,** the conquests come first, since they're the bigger story: Lord Zark taking the Bastion, then the Chompy taking the Grek's worlds, then the galaxy at war.
- **Previews:** `?ending=timeskipwar`, `?ending=amgrekwar`.

### The two that don't go on: game over while you slept

Two endings to the two years that don't lead into Chapter IV. You wake to nothing: **GAME OVER**.
- **Orion Mascar's offensive.** On the road where Croxian died, Orion goes to orbit and takes a system every 75 seconds of play while you're somewhere else. Normally you shoot him down long before he's done. Leave him for the hours it takes to take **every system in the galaxy**, and the two years tell it his way, to *The Vengeful Mascar*:
  - *"Before you fell, one man had already taken the galaxy. Orion Mascar."* Sol turns his colour first.
  - His orange floods out from Sol, world after world, until every empire has knelt or burned. *"The Catharsis rose against him in the chaos after your death. He broke it at Carax, in a single night."*
  - Then the closing lines: *"504 star systems. One emperor. One flag."* · *"He searched every one of them for you."* · *"And when he found you, wanderer, he did not wake you."*
- **The Catharsis wins.** In Chapter III, set the Catharsis on the other factions (Diplomacy → Factions) until it has beaten **every empire still standing**: each one beaten in a war with it, or answering to it, however far down. A puppet of its puppet counts.
  - Diplomacy keeps count on the Catharsis's card in Chapter III (*Has beaten 3 of the 7 empires still standing*).
  - When the last one falls: *"THE CATHARSIS HAS WON · There will be nothing left to wake up to."*
  - The two years: its red floods out from Carax to the core, then the Chompy (*"The Chompy Empire fell at Aridaxx. The Republic of Timpur was never heard from again."*), then Sol, last of all (*"The Federation held Earth for eleven days."*).
  - It ends on *"Lord Zark sat in the Bastion of Carax, and the galaxy was quiet."* and *"…you slept. You will not wake."*
- **Then GAME OVER, as in the bad ending.**
  - The screen reads *The galaxy belongs to Orion Mascar* (in his orange: *He is still looking for you*), or *The galaxy belongs to the Catharsis* (in red: *No one will remember you were ever here*).
  - **The save slot you played to get here is erased**, and you go back to the title screen. The two years never pass, and there's no Chapter IV.
  - Replays from Cutscenes and the previews erase nothing.
- These two come before every other telling. If both happened, Orion's plays.
- **Previews:** `?ending=timeskiporion`, `?ending=timeskipcath`.

### The siege of Carax: an even fight

- **Fixed:** Lord Zark could never take the Bastion. The siege was decided by the whole Grek Empire's size against the Catharsis's: 124 worlds (with the Order beside them) against 27. Zark lost every one of 200,000 simulated sieges, which put his Bastion, Am-Grek kneeling, his telling of the two years and the Catharsis's road to winning everything out of reach.
- **Now the siege is fought at Carax itself:** Zark's fleet against Am-Grek's garrison in the Bastion, not against every Grek world. It's an even fight. **Zark takes the Bastion about one siege in two** (50.9% over 3,000 test sieges).
- A siege lasts about 5 to 7 minutes of play once the fleet arrives (most are over within 14). Comms report how it's going: *the Bastion holds, for now* · *the Bastion's walls are breaking* · *Am-Grek is driving the Catharsis back*. The galaxy map's siege readout shows the same.

### Phones: the two years' map, and the game over screens

Checked on a phone (iPhone 13 size), held upright and sideways: every telling of the two years (the usual one, Zark's, Hak's, the galaxy at war, Orion's offensive and the Catharsis's win), both GAME OVER screens, and Diplomacy's new lines.
- **Fixed: the empires' names on the two years' map ran off the edges of a phone screen** ("…PERIUM OF ORION MAS…", "…C OF TIMPUR"). This happened in the usual telling too, not only the new ones. Names are now a little smaller on a narrow screen, never wider than it, and always wholly on it.
- **They keep clear of everything else on screen:** the narration (at the top on a phone held upright, at the bottom otherwise), the year, the legend and Skip. Two names that meet are nudged apart. On a computer, the Republic of Timpur's name no longer sits on the year.
- The GAME OVER screens, the map's six-row legend for Orion's offensive and Diplomacy's counters (*At war right now: 6 of 8 factions*, the Catharsis's tally) all fit, upright and sideways.

### The two years, voiced in every telling

The rewritten lines of *While you slept* now have their own recordings, so every telling is voiced from start to finish, not just the usual one.
- **25 new recordings** (`data/skipNarrAltVoices.js`, CH4WYSALT1–25), in this order: Lord Zark taking the Bastion (2), Hak taking everything (4), the galaxy at war (5), Orion Mascar's offensive (7) and the Catharsis winning (7).
- A telling loads this pack only when it plays, so the usual two years load nothing extra. If the pack can't load, those lines show as subtitles, as before.
- Am-Grek's rewritten words when you wake on Archiostal are still subtitles only.
- **Previews:** `?ending=timeskipzark`, `?ending=timeskiphak`, `?ending=timeskipwar`, `?ending=timeskiporion`, `?ending=timeskipcath`.

### The two years, if you killed Croxian

One more telling of *While you slept*, and this one goes on into Chapter IV. If you killed Croxian in Chapter III and Orion Mascar is still alive, the two years tell his offensive too.
- It plays the usual telling, with three new lines:
  - After Carax and the core fall: *"Before you fell, you killed Croxian Mascar. His father did not forget."* The camera goes to Sol.
  - *"Orion Mascar took Terra Imperia from Hawthorne's corpse. Then he took the worlds around Sol, one by one, and gave them to the Catharsis."* The twelve worlds nearest Sol turn his orange, then the Catharsis's red. Earth holds.
  - Before the last line: *"Orion Mascar waited too. On Earth, for you."* This is where he waits for you in Chapter IV.
- The map finishes on exactly the usual Chapter IV map.
- **Waking on Archiostal:** Am-Grek knows what you did. His line about watching you on Mercury becomes *"I know what you did to Croxian Mascar, wanderer. So does his father. Orion Mascar has waited two years for you, on Earth."* If you'd shot Orion down: *"I know what you did to the Mascars, wanderer. The son, and then the father. I know what you are."* Unlike the narration, this goes with any telling, since Orion is waiting either way. Subtitles only. **Previews:** `?ending=amgrekcrox`, `?ending=amgrekcroxdead`.
- **If you had already shot Orion down,** it's the usual telling again, but it remembers him. After Carax and the core fall: *"Before you fell, you killed Croxian Mascar. Then you shot his father down in orbit."* Then *"The worlds Orion Mascar had taken were free again. For a while."* The worlds around Sol flash his orange and go back to their own colours. There's no line about him waiting on Earth.
- **Which telling plays:** this is the last of them. The two game overs, Lord Zark's Bastion, Hak taking everything and the galaxy at war all come first.
- The new lines are voiced (CH4WYSALT26–30, added to `data/skipNarrAltVoices.js`). **Previews:** `?ending=timeskipcrox` (Orion alive), `?ending=timeskipcroxdead` (shot down).

### Fix: new recordings that didn't play

- **Fixed:** after an update, the new lines of the two years could play silently. The browser (or itch.io / GitHub Pages) kept the old copy of the voice pack for a while, which didn't have the new recordings. The pack is now loaded by version (`DATA_VER` in `index.html`), so an updated pack is always fetched fresh. Bump its number whenever a pack changes.
- A big voice pack also gets longer to decode on a slow phone before the game gives up on it (4 seconds, plus a little more for each clip).

### Am-Grek, voiced in every telling

- Am-Grek's rewritten words when you wake on Archiostal now have their own recordings (`data/amGrekAltVoices.js`, CH4ALTAMGREK1–7), in this order: Lord Zark's Bastion (2), Hak taking everything (2), the galaxy at war (1), Croxian killed with Orion alive (1), Croxian killed and Orion shot down (1).
- The pack loads only when he has a rewritten line to say. The scene waits for each line to finish, as it does for his usual ones.
- **Previews:** `?ending=amgrekzark`, `amgrekhak`, `amgrekwar`, `amgrekcrox`, `amgrekcroxdead`.

### Am-Grek, crowned

- **Am-Grek, High Hierarch of the Grek, now dresses the part everywhere he appears:** waking on Archiostal, the leader menus, the Bastion, Zark's Bastion, his fight, the cutscenes and your party.
  - **Red armour** with gold trim, in place of the green.
  - **A gold crown,** with eight points (tall and short in turn) and a ruby on each tall one. It moves with his head.
  - **A black cape** from under his pauldrons to his ankles, gathered across his shoulders with two gold clasps.
- He's built in one place now (`amgRig` / `amgRegalia` in `index.html`). The crown and cape are fitted to the Grek model and scale with him. Grekicus keeps his green.

### Fix: the Grek's shimmering stripes

- **Fixed:** every Grek (townsfolk, wardens, Am-Grek, your own Grek wanderer, residents) shimmered with dark stripes that crawled over them as the camera moved.
  - The Grek model's triangles were all wound inside out, with its normals pointing out. Its double-sided materials hid that until a Grek was baked into one single-sided mesh. Then its outer skin counted as the back, which is the side drawn into the shadow map, so every Grek shadowed itself in stripes. Double-sided, it was also lit inside out.
  - The game now turns each triangle the right way round as soon as the model loads (`faceOut` in `index.html`), everywhere a Grek is built. The model file itself is unchanged.

### Fix: the same stripes on the Chompy, the Erisians and the Federation's soldiers

- **Fixed:** the Chompy, the Erisians and the Human Federation's soldiers had the same fault as the Grek, so the same self-shadow stripes could crawl over them. A third of the Chompy model's triangles were inside out, two thirds of the Erisians', and three quarters of the soldiers'. `faceOut` now turns them the right way round as they load, wherever they're built: your own wanderer, townsfolk, crowds, residents, market stalls and Federation infantry.
- The Human, Taredesiban and Oilkoumene models and the leaders' models were already the right way round, so they're untouched.

### Hak Chompjak, Prince of Zark: the second phase of Hak's fight

- **In the villain's good ending, Hak no longer falls the first time.** Beat him in the throne room of Carax and he goes down on one knee. Then a cutscene plays in the throne room itself:
  - Hak, kneeling among the dead, admits he kept two powers chained and starved for three hundred years: the voice in the dark and the cold light in the ice. *Then let me rot.*
  - He calls on **Lord Zark**. A red sigil burns into the floor under him, and Zark rises behind him as a silent ghost of red light.
  - He calls on **Archamus**. A gold sigil and a column of light come down from the ceiling, and Archamus rises on the other side, a silent ghost of gold.
  - The two Primes hang over him without a word, then pour into him, red from one side and gold from the other, while he rises off the floor.
  - A white blast and a shockwave, and **Hak Chompjak, Prince of Zark** lands where Hak knelt: Hak himself, grown to 2.5 m, his glasses gone and his eyes burning red, with a burning blade and the dark pouring off him. A title card names him, and the **Final Boss theme** starts on the blast.
  - His last line before the fight: *Everyone kneels, wanderer. I made a whole empire kneel once, one severed head at a time. You are just one more neck.*
  - The cutscene runs about 80 seconds with cinematic bars and its own camera. Skip (or Esc) goes straight to the fight. Your crew steps out of the shot and comes back for the fight.
- **The superboss:** level 150 and **1,125,000 HP**, with the health shown in numbers on the boss bar. You get your health back as the fight starts.
  - **Stage one, the Prince returns (100–66%):** two-blow sword combos, leaps onto where you stand, red crescents along the floor (dodge them, block them or jump them), and a blink that puts him behind you with his blade already coming down.
  - **Stage two, Zark's dark (66–33%):** three-blow combos, three crescents at once, the dark falling on you in rings, a nova around him, and two Catharsis stalkers now and then (*the dark has children*).
  - **Stage three, light and dark (33–0%):** five crescents, more falling rings in red and gold, and every leap rings out with light after it lands.
  - **Enraged (under 10%):** everything faster and harder.
  - **Twin Primes:** every half minute or so he rises over the middle of the room and can't be hurt. The floor goes off under you in turn, the middle and then the edge (two rings in stage one, three in stage two, four in stage three), so you have to keep crossing between them.
  - **The crown cracks:** survive Twin Primes and he drops to one knee for 8 seconds, taking **×20 damage**. The boss bar turns gold and counts it down. Almost all of the damage you do to him happens here.
  - Every blow is telegraphed, and a dodge roll avoids any of them. He's built to take around 8–10 minutes with the rail rifle at level 60, less at higher levels.
  - He talks while he fights, all in Hak's own voice and far more sinister than before: *How I'm treating you now is how I mercilessly killed that son of a bitch, Hawthorne. I ran him through and watched the light leave his eyes. Yours are next.*
- **A checkpoint:** once you've reached the Prince of Zark, dying sends you back to him, not to Hak. Storm the throne room again, answer him, and the fight starts straight away. Beat him and the good ending plays as before.
- **Preview:** `?hakprinceofzark` jumps straight to the cutscene and the Prince (a throwaway test wanderer, never saved). `?hakchompjakbossfightevilgoodending` now plays both phases.
- **Voices:** his new lines are written for `data/hakPrinceVoices.js` (HAKPRINCEOFZARK1–26; script in `assets/audio/hak_prince_of_zark/VOICE_SCRIPT.md`). All 26 are recorded and play in the cutscene and the fight.
- Code: `hakAscStart` / `hasTick` (the cutscene, state `hakAsc`) and `hakzSpawn` / `hakzTick` (the fight) in `index.html`. `damageFauna` learned three new flags: `noGap` (no level-gap scaling), `invuln` and `dmgMul`.

### Temperatures on every world (No Man's Sky style)

- **Every planet and moon you land on now has a temperature**, warmer by day and colder by night. It shows under your health bars as you explore (**❄ −82.4°C · FREEZING**, **🔥 145°C · SCORCHING**, **🌡 17.4°C · SAFE**). The scanner line (on the galaxy map, as you fly in and on the landing card) gives it too: *Frozen Planet · Raging blizzards · −74.5°C*.
  - **Sol's worlds are roughly as they really are:** Mercury 430°C by day and −180°C by night, Venus 465°C, the Moon 120°C / −173°C, Mars −5°C / −85°C, Titan −179°C, Pluto −218°C. Earth, Malana, Janira and the other lush worlds are mild.
  - **Every other world** gets its own from its type and seed, the same every time. Paradise and lush worlds are pleasant, oceans mild and deserts hot by day. Scorched and volcanic worlds burn and frozen ones freeze. Airless rocks and moons have scorching days and killing nights.
  - **Storms push it further:** a blizzard takes it down by up to 48°C, a firestorm puts it up by up to 75°C, and Carax's singularity storms add 110°C.
- **Hazard protection:** the suit bar now drains outside the safe band (−20°C to 42°C), faster the further out you are. That's about 1.5 minutes on a frozen world, 25 seconds in Mercury's noon or at Pluto. Storm hazards come on top.
  - **What helps:** armour takes up to 30% off the drain (the Nostra exo-armour), and the insulated lining takes a quarter off in the cold.
  - **Shelter stops it:** under your ship, in a shelter you built, in a vehicle, in a cantina or hall, under water (the water holds it between −2°C and 32°C), and by a camp heater (for the cold only).
  - **Thermal cell (new, craftable):** 2 frost crystals and 1 ice. It restores 50% hazard protection. Select it and use it like a med kit.
  - **Warnings** come as you step into the heat or the cold, at 50% and at 25%.
  - **Run out** and the heat or the cold burns through to your health, faster the worse it is, until you black out and come to by your ship.
- No temperature inside the mountain (it's warm), on Earth's Chapter I–II ground (Antarctica's blizzard keeps its own suit heat), or aboard.
- Code: `planetTemp` / `tempNow` / `tempDrain` / `tempHud` in `index.html`, on top of `wxHazard`.

### Timpur Prime, a paradise

- **Timpur Prime, the capital of the Republic of Timpur, is now a paradise world:** green land, blue seas and a blue sky, *Blissful Planet · Perfect weather · no storms*, 20°C by day and 11.9°C by night. The galaxy's dice had made it a scorched lava world (93°C by day) with ash storms, which cooked anyone standing in the Senate's streets.
- It's redressed after the galaxy is generated, so every other world, system, colony and resident stays exactly where it was. Bases you built on Timpur Prime keep their spots, but the ground under them is new.

### The galaxy map: Galaxy or Empires

- **A switch at the bottom of the galaxy map: GALAXY | EMPIRES** (or press **E** while it's open). It remembers which one you used last, and works on every galaxy's map (the Milky Way, Xonexi, Andromeda, the Magellanic Clouds and the rest).
  - **Galaxy** is the map as it always was: the spiral, the stars in their own colours, and a soft wash of colour behind claimed systems.
  - **Empires** is a political map. The galaxy dims, and every realm's territory is filled in its colour with a sharp border round the edge of its space. Its name is written across the middle of it, bigger the more it holds. Each star takes its owner's colour, and unclaimed ones are grey.
  - **The key** (bottom right) lists who holds the most of the galaxy you're looking at, and how many systems are held in all.
- **Every realm shows up:** the Chompy Empire, the Erisian Empire, the Grek, the Human Federation of Sol, the Republic of Timpur, Terra Imperia, the Catharsis and the Order of Archamus. It also shows your own realm (gold), your puppets and tributaries, systems your uplifted species govern, resident empires, Orion Mascar's conquests, and whatever wars have changed hands. All of them change with the chapter, as the rest of the map does.
- On phones held upright the switch sits under the other buttons. The key hides while a system's panel is open.

### The empire map, as territory

- **The empire map now shows how much land each realm holds, as in a strategy game.** Every patch of space belongs to the nearest system within reach (about 5% of the galaxy's width, more for the named systems) and is filled with its owner's colour. Neighbouring systems of one realm run together into one solid territory, with a bright border where it meets another realm or empty space. Unclaimed systems hold their own space too, so a realm can't spread across them.
- **The key** gives each realm's share of the held land and how many systems it holds (*The Chompy Empire · 34% · 123*), biggest first. Names sit over the middle of each realm's land.
- The territory is worked out once (about 25 ms) and again only when a system changes hands, so panning and zooming cost nothing extra. It turns and tilts with the galaxy.
- **Every realm is named on its land**, small ones in smaller letters, each over its own space (a crescent-shaped realm is named over its systems, not the empty middle).
- **Every flag shows, as the galaxy changes:** the Imperium of Orion Mascar (red) as he conquers, resident empires in their own colours (including contested systems), the Catharsis (violet) in Chapters III–IV and Former Catharsis space after it, your realm (gold), your puppets and tributaries, uplifted governors, Obra-Spira, the Oilkoumene exiles and the Gateway. Any realm the map has no colour for gets one of its own, the same every time.
- **Every galaxy has its own empire map:** the Milky Way, Xonexi, Andromeda, the Large and Small Magellanic Clouds, Triangulum, Chimaera and Cyrannus. Each shows only its own systems, with its own key. Away from the Milky Way most space is unclaimed, so what you'll see there is your colonies, the resident empires that have reached it and Obra-Spira.
- On the empire map the resident empires' old rings and labels make way for their territory.
- **New realm colours**, on the empire map, the galaxy map's washes and in Diplomacy:

  | Realm | Colour |
  |---|---|
  | The Chompy Empire | purple |
  | The Republic of Timpur | cyan |
  | Terra Imperia | turquoise (greener than Timpur's cyan) |
  | The Catharsis | red |
  | The Grek | green |
  | Human Federation of Sol | blue |
  | The Erisian Empire | pink |
  | The Order of Archamus | gold |
  | Resident empires | each its own |
  | The Imperium of Orion Mascar | orange (so it doesn't read as the Catharsis) |
  | Former Catharsis space | dark red |
- **Pick your own realm's colour:** **YOU** beside the Galaxy / Empires switch on the empire map, or **Colour** beside Rename in Diplomacy. It's saved with your wanderer, and your colonies, conquests and the systems you've taken take it straight away. Gold until you pick.

### Phones: the empire map, the temperature and the Prince of Zark

Checked on a phone held upright (390×844) and sideways (844×390):
- **The empire map's key** folds to the top three realms on a phone (*TAP FOR ALL 8*). Tap it to open it out, and tap it again to fold it. It remembers which way you left it. Held sideways it's smaller, so it leaves the map clear.
- **Realm names** on the map are a size bigger on a phone, so even the small ones can be read.
- **Colour pickers** (YOU on the map, Colour in Diplomacy) are big enough for a thumb. In Diplomacy, the realm row wraps onto two lines instead of running off a narrow screen.
- **Already fine, and left as they are:** the Galaxy / Empires switch (under the buttons when upright, at the bottom when sideways), the temperature readout under the bars, the Prince of Zark's boss bar with its health in numbers (a shorter name on phones), the cutscene's title card and subtitles, and his fight on the touch controls (DODGE and BLOCK are on the pad).

### Capturing enemy worlds, made simple

- **No more bombardment.** Every world of a faction you're at war with is now open to you: just fly down and land. You don't have to sit in orbit for 25 seconds fighting off their defenders first.
- **Land, beat the governor, and the world is yours.** The governor waits by your ship with two guards, under a beacon, as before. Beat them and the world is occupied (+15 war score, capital +25), or becomes your colony in Terra Imperia's war.
- **Governors are about a third as tough:** 1,600 HP plus 60 a level (2,400 plus 60 at a capital), down from 3,800 plus 150 (4,600 plus 150). A level-60 player now faces about 5,300 HP instead of 13,100.
- **Deputies work the same way:** if a faction's deputy holds a world, land there and they're waiting in place of the governor.
- The same goes for Mercury and Venus in Terra Imperia's war, and for worlds Terra Imperia seizes in its surge. Diplomacy, the war notices and the deputy messages all say *land and beat the governor* now.

### Losing worlds, but fairly

You can lose worlds again, but never out of the blue, and you can always stop it:
- **A warning first:** whoever wants one of your worlds announces it (*Terra Imperia is coming for Venus · land on Venus within 4 minutes to defend it*). The objectives show **Defend Venus · land there · 3 min** at the top, with more warnings at 90 and 30 seconds.
- **Defend it by landing there** within four minutes of play. They call it off, and you get 150 XP.
- **If you don't make it,** the world falls, and you take it back the usual way: land and beat its governor (or win a war with a resident empire).
- **Lose your last world and you're landless.** The game tells you so (*The Wanderer's Dominion · YOU ARE NOW LANDLESS*) and how to start again: colonise an unclaimed world for 500 units, or take one in a war.
- **Limits:**
  - Never Carax or Obra-Spira.
  - Only one world under threat at a time.
  - At most one loss every 15 minutes of play (7½ after you defend one).
- **Who comes for your worlds:**
  - Sol's land grab in Chapter III: Terra Imperia, or Alexia's Erisians.
  - A faction's deputy counterattacking a world you occupied: a 40% chance every four to seven minutes, now announced.
  - A resident empire that won its war with you: it comes for a world, or takes units if it can't.
- **Unchanged:** the story's own moment when Hawthorne takes Sol, Orion Mascar's conquests (they recolour the map, but your colonies stay yours), and a Restoration you paid for.

### Empire wars that take 20 to 30 minutes, and empires that grow

- **Every war between empires now lasts 20 to 30 minutes of play,** never seconds. That covers residents against residents, residents against the story factions, the story factions against each other (Chapter V, or earlier when you set them on each other), and a resident empire's war on you. It's longer the bigger the empires: two small empires fight for about 20 minutes, two great ones for about 30.
- **The stronger side usually wins,** decided as the war begins and weighted by strength. A much weaker side still wins about one war in eight. Fortunes swing along the way, with a run of good days and a run of bad, so the side that's ahead isn't always the one that wins.
- **Worlds change hands as the war goes:** the winner takes one of the loser's worlds when its front is a quarter of the way there, one at half and one at three-quarters, so the empire map changes while it's fought. The terms (annihilation, subjugation, vassalage, tribute, restoration) come at the end as before.
  - **Residents against the story factions:** the resident empire takes worlds as it advances, or the faction takes its worlds back as it does. Winning takes two more, and losing gives back everything that war won.
- War notices are rarer and tell you who's ahead and about how long is left (*The Chompy Empire and the Grek Empire at war · the Chompy Empire ahead · about 12 min to go*).
- **The story factions now claim unclaimed space:** every three to five minutes of play, one of them claims the nearest unclaimed star system on its border in the Milky Way, every world in it (*The Erisian Empire claims the Velmira system*). You'll see their territory grow on the empire map, and they can lose it in a war like any other. Systems you or a resident empire hold are never claimed. Resident empires already grew into unclaimed worlds, and still do.


### Apolinothanatus in the gardens of Archiostal

- **The Vector of Light now lives on Archiostal in Chapters III–V,** among the trees of the Sanctum Ring, across your landing spot from where Archamus stands. In Chapter IV he's there once you've woken from the two years. He has a soft halo, and three small lights drift round him (the lights the Grek see moving through the canopy at night). The first time you land in a chapter before speaking to him, a note says a light is moving among the trees.
- **He has his own words for each chapter.** The first time you speak to him in a chapter, he says that chapter's piece. He introduces himself if you've never met: the Vector of Light, once the Vector of Despair. After that he says one line at a time.
  - **Chapter III:** he apologises for his uncle (Archamus isn't ready to speak to you yet) and offers Archiostal as safe ground.
  - **Chapter IV:** you slept through the worst of the two years. Every sky is his father's red except Archiostal's, and he'll keep the light on until you come home.
  - **Chapter V:** he watched the red go out of the sky. He won't stop you hunting his father and won't help you find him, but asks you to tell Zark the light is on for him too.
  - **Chapter V after the villain's good ending:** you killed Archamus, and he knows. He won't raise a hand against you, because he knows where that road goes. But the light was his uncle's, not yours.
- **Who you are changes what he says:** an Oilkoumene already knows his name and what his brothers say about him. A villain (alignment −34 or lower) gets a warning in every chapter. If the Chompy Empire took Archiostal in Chapter III, he mentions Hak's banners over the gardens.
- His lines are subtitles only for now, with no recordings. The game remembers which chapters you've spoken to him in (`apol` on the wanderer), so this goes into your save.

### The Primes after the villain's good ending

- **Once you've won the good ending as a villain,** with Lord Zark fallen at Carax, the leaders and Archamus slain in the throne room and Hak beaten, the Nostrapedia's **Primes** show who holds those titles now:
  - **The Prime Good is Apolinothanatus.** When Archamus died, his light passed to his nephew, the Vector of Light. His new file covers how he came to carry it, his father and uncle both gone, and the Grek who now find him in Archiostal instead of a hooded figure. It ends with his promise not to raise a hand against you.
  - **The Prime Evil is you.** Your own wanderer stands where Lord Zark stood, as you look right now, sized like a Prime and lit in his red, with your name on the file. It records where you came from (collapsed on the Antarctic ice in 2125 AD), the throne room of Carax and the five you slew there, Hak's last stand, and the galaxy that answers to you. It follows your species, your identity (he, she or they) and your current alignment.
  - **The Prime Secretary is unchanged.** Before that ending, and in every other playthrough, the Primes are Archamus, Josiah Richards and Lord Zark as before.
- **Saves written by hand after that ending:** if a Chapter III–V save loads with the villain's good ending done but the fallen powers still standing (a save made outside the game, in `saves/`), their worlds become yours as they load, exactly as when Hak fell. New in `saves/`: `nostravector-save-evil-chompy-after-good-ending.json`, GRUUL in Chapter V, in orbit over Carax with the galaxy his.

### The Prime Evil, turned back: the wanderer's own words on the menu

- **Chapter V after the villain's good ending, if you've turned back to good** (alignment 34 or higher, an Enlightened Hero), the good main menu now has quotes of its own: your wanderer's words, typed out one after another and signed with your name, the way a villain's are on the evil menu.
  - **What they say:** you still hold Zark's title and every world the great powers held, and you know what you did in the throne room of Carax. The lines are about living with that: the five empty thrones, Archamus's light and Apolinothanatus keeping it, Hak, the Cult of Zark you've stopped answering, and ruling a galaxy you took by murder as well as you can (*"The title is a seat, not a heart."* · *"I took the galaxy by murder. I'm keeping it by feeding it."* · *"Mercy was a door I nailed shut. I'm pulling the nails out, one at a time."*). Some answer the evil menu's lines directly.
  - **84 lines:** 48 for every wanderer, and 6 more for each race (the Human Federation and Darius Ancin, Sevirrus and Hak, the Matriarch, Am-Grek and the Order, Timpur IV and the light, Obra-Spira and the old Oilkoumene emperors). They come round shuffled and follow the same spoiler rules as the evil menu.
  - **The look:** they sit where Hawthorne's lines did in Chapter III, in a warm pale gold with no jitter, signed in a faded version of Zark's red. On phones they take the footer's place, like the other menu voices. With the menu style set to BLOOD RED, the red look takes over and the voice in the dark gets a word in after every three of your lines.
  - **What comes first:** a faction leader at war with you, or a villain resident's empire at war with you, still takes the menu, as before. A neutral or evil wanderer after that ending gets the menu they had before.
- New in `saves/`: `nostravector-save-redeemed-chompy-after-good-ending.json`, GRUUL from the after-the-good-ending save, turned back to +60 (an Enlightened Hero). His crew is still at −90.

### The Primercer, Vector of Chaos

- **A sixth Oilkoumene Vector: the Primercer**, Vector of Chaos, a son of Lord Zark like his brothers. He's in the Nostrapedia's **Vectors**, after Tyromairon. Alignment: **Chaotic Neutral**.
  - **Who he is:** Tyromairon's arch-enemy since before the first stars cooled. He is the reason the Oilkoumene Empire fell: nobody saw him do it, but the Rim stopped paying, half of Cyrannus took up arms, and the fleets reached Obra-Spira before morning (what the Oilkoumene nightmare, The Fall of Obra-Spira, shows without ever naming who was behind it). He didn't take the throne and has never wanted one. Tyronihlus won't say his name aloud.
  - **His look:** green scaled skin, black armour with gunmetal rims, an acid-green glow, and jagged black spikes with glowing tips on his shoulders and spine, no two alike (`data/vcPrim.js`, also `assets/models/vectors/primercer.glb`). He's built on Tyronihlus's armoured body and stands at the same height as his brothers.
  - **When his file opens:** at the same time as Tyromairon's, once an Oilkoumene has dreamt The Fall of Obra-Spira, or from Chapter IV for everyone.
- **Tyromairon's file names him:** a new *Arch-enemy* line, and his empire was lost *to his brother and arch-enemy, the Primercer, who turned Cyrannus against him*.
- The Vectors page now says **six** brothers. Menu lines that name the Primercer follow the same spoiler rule as Tyromairon's.

### Am-Grek, Grekitan's descendant

- **Am-Grek is now a descendant of Grekitan,** warden of Archiostal in OBSIDNIA, the prequel. In the prequel Grekitan is the first Grek to take the field himself. In the Gardens of Archiostal he leads the Grek Empire out against Lord Zark with six wardens (Thessik, Ulmagrek, Orrovin, Kessavar, Vaalmok and Iruthek), though he has never seen Archamus's face.
- **The Nostrapedia:** Am-Grek's file has a new fact, **Ancestor: Grekitan, warden of Archiostal in the age of Obsidnia**, and a new paragraph after his birth. It says his family's line goes back to Grekitan some twelve billion years, in Taredesiba I's day. The priests of his family kept count of the generations and raised him on Grekitan's name and his faith without sight. His followers say he lives up to it. His critics point out that Grekitan defended the gardens and never took anyone's world.
- **His throne room:** three new lines among Am-Grek's own, in the Bastion of Carax (Chapter III) and beside Archamus on Archiostal (IV–V). *"My ancestor Grekitan held Archiostal against the Prime Evil himself. His blood does not yield."* · *"Grekitan never saw Archamus's face. Neither have I. We kept faith all the same."* · *"Grekitan led six wardens against Lord Zark. I lead an empire. You are less than either."*
- **Kneeling in Zark's Bastion:** one new line. *"Grekitan held the gardens against him. I could not hold one Bastion."*
- These are subtitles only, with no recordings. His voiced scenes (waking on Archiostal, CH4AMGREK and CH4ALTAMGREK) are unchanged.

### The villain's good ending, by species

- **The last leader standing is now your own people's.** In the good ending as a villain lives it, the lights still fail and you still take the leaders one by one in the dark, but who's left when they come back depends on the species you play. That leader gets the speech, your reply and the throne-room fight:
  - **Chompy: Hak Chompjak V.** Unchanged: "SEVIRRUS", his fight, then the Prince of Zark.
  - **Human: Darius Ancin.** He admits he's the reason you woke up on the Antarctic ice: his order, his signature, his plane. He wanted someone Hawthorne couldn't buy and Terra Imperia couldn't trace. Then he tried you for treason in the Commons and let you look at him like a stranger. *"You put me on the ice, ANCIN. Don't act surprised by what walked off it."*
  - **Oilkoumene: Archamus.** He found you in the ice, five galaxies from Cyrannus, and hid you on Archiostal hoping the dark in your blood would sleep with you. Zark's sons wear your people's bodies, and he hoped you'd be the one who didn't become his weapon. *"Your light, ARCHAMUS? Look around you. It's already gone out."*
  - **Taredesiban: Timpur IV.** The smallest crown in the room. He told the senate one of their own was already at the war, and the whole Republic was proud of you. *"You answer to a senate, TIMPUR. Who do you think they'll answer to tomorrow?"*
  - **Erisian: Vishara Erisconos.** She spoke to you in the cold on Earth's ice, and she forgave her sister everything. She won't forgive this. *"Save your song, MATRIARCH. There's no one left to hear it."*
  - **Grek: Am-Grek.** Grekitan's descendant and Archiostal's warden, who heard Archamus's last breath in the dark. *"Go on, AM-GREK. Pray. See who answers this time."*
- **Who dies in the dark changes with it.** Everyone but the last one dies, in this order: Vishara, Am-Grek, Timpur IV, Hak, Darius, and Archamus last (face to face, as before) unless he's the one left. When Hak dies in the dark he has a line of his own: *"I know that sound. Sevirrus hunted like this…"*
- **Their fights:** each one is level 62 with 24,000 HP, to Terra Imperium, on the throne room floor, with their own lines at the start, at half health, near the end and as they fall, plus eight taunts. Darius and Vishara keep their distance and fire, Archamus has Zark's nova, and Timpur IV and Am-Grek close in with leaps. Like Hak, each has a second phase (below).
- **Voices:** Hak's lines and the shared lines keep their recordings. The new lines play as subtitles for now. They're all in `assets/audio/ending_ch4_good/VILLAIN_VOICE_SCRIPT.md`, ready to record.
- **Previews:** `?ending=goodvillain&gvsp=human` (or `chompy`, `oilkoumene`, `taredesiban`, `erisian`, `grek`) plays that species' version. Without it, the preview follows your active wanderer's species. `?hakchompjakbossfightevilgoodending&gvsp=…` tests that species' fight on its own (Hak if you leave it out).

### Second phases for the other five

- **None of the last leaders falls the first time now.** Beat any of them once and they go down on one knee, a cutscene plays in the throne room, and they come back as a superboss, exactly as Hak does: lv 150, 1,125,000 HP, three stages and an enrage, their big attack and its ×20 damage window, to the Final Boss theme. A death in the second phase sends you back to it, not to the first fight.
  - **Darius Ancin, the Architect.** No Prime comes for him and he doesn't need one. He drops the act: he never regretted the ice, the trial or any of it. *"You've been doing my work since the day you woke up on that ice. And you never once knew."* He let James Brown find you and Terra Imperia chase you, watched you knock down every power that ever stood over Earth (and, tonight, his own allies), and he's wanted Carax, *"the crown jewel of the core"*, since before you were pulled out of the snow. His rings and blades burn a cold Federation blue. His big attack is **Checkmate**.
  - **Archamus, unmasked: god of balance.** He calls on his brother: Lord Zark, still dying on the floor a few paces away, gives up the last of his dark. Archamus comes back unmasked, holding light and dark at once, and stops talking like the Prime Good: *"No mask. No hood. No Prime Good. Only the balance, and the balance owes you nothing."* His big attack is **The Scales**.
  - **Timpur IV, Light of the Edge.** On his back like Taredesiba I, he prays the same words, *"Archamus! Prime Good, who answers the faithful at the edge of every dark!"*, and the light answers him even though you killed Archamus. Teal and gold. His big attack is **Taredesiba's Light**.
  - **Vishara Erisconos, the Last Song.** She calls on Archamus as the daughters of Eris always have, and the light meets the cold in her. Ice and gold. Her big attack is **The Last Song**.
  - **Am-Grek, Vessel of the Primes.** He calls on both, Zark and then Archamus, and takes them in the way Hak does. Red and gold. His big attack is **Twin Primes**.
  - **Hak** is unchanged: the Prince of Zark.
- **What's different between them:** their colours (the rings in the cutscene, the zones and blades in the fight), the Primes who rise over them, their title card, the names of their stages, attacks and boss bar, and their lines: a cutscene of their own, seven fight lines and eight taunts each. The dark-powered ones (Archamus, Am-Grek) bring the Catharsis' stalkers in, as Hak does. The light-powered ones (Timpur IV, Vishara) and Darius fight alone.
- **Their first fight no longer has a defeat line:** they never fall there. Their last words come at the end of the second phase.
- **Voices:** subtitles only for now, like their first fights. Every line is in `assets/audio/ending_ch4_good/VILLAIN_VOICE_SCRIPT.md`.
- **Preview:** `?hakprinceofzark&gvsp=human` (or `oilkoumene`, `taredesiban`, `erisian`, `grek`) goes straight to that species' second phase.

### Darius Ancin is voiced (the villain's good ending)

- **All 42 of Darius's lines are recorded** (`ANCIN1–42`, in `data/c4eGoodVillainDariusVoices.js`; the MP3s are in `assets/audio/ending_ch4_good/`). They cover the human version of the villain's good ending from start to finish: his six lines when the lights come back (1–6), his first fight (7–17: his answer to your reply, half health, near the end and eight taunts), the cutscene where he becomes the Architect (18–27), and his second fight (28–34: second stage, third stage, Checkmate, exposed, enraged, when you go down, defeated) with its eight taunts (35–42).
- **Hak's line in the dark is recorded** (*"I know that sound…"*, `CH4HAKDIES`, the 18th clip of `data/c4eGoodVillainVoices.js`). It plays for every species except a Chompy, when you find him in the dark.
- **How it's wired:** a pack per leader, listed in `HAS_PACKS` (`dar`). The ending's cutscene loads the last leader's pack beside its own, and its steps can name a clip as `['dar', slot]`. The first fight takes slots 6–8 and 9–16 from that pack. These slots are the same for every species, so the others need only their pack added once they're recorded. The second phase names each clip as it does for Hak.
- **Fixed: the Chapter IV endings now wait for each line.** The line that sets how long a cutscene step lasts had ended up inside a comment, so the good, neutral and bad endings skipped from step to step without waiting for lines to finish. It's back on its own line.
- **Still subtitles only:** Archamus, Timpur IV, Vishara Erisconos and Am-Grek in the villain's good ending.

### Archamus, Timpur IV, Vishara and Am-Grek: shorter

- **Their versions of the villain's good ending are cut from 40 lines to 21 each:** 3 when the lights come back, 5 in the first fight (their answer to your reply, half health, near the end, and 2 taunts), 5 in the second-phase cutscene, 5 in the second fight (second stage, third stage, the big attack, enraged, and their last words) and 3 taunts. Their cutscenes keep every beat: the kneel, the call, the Prime rising over them, the light pouring in, the change and the reveal. Only the lines in between are gone.
- **Gone from their second fights:** the lines when their guard drops after the big attack and when you go down. The boss bar still shows both moments.
- **Am-Grek too, the same way** (21 lines). His cutscene keeps both of his calls, to Zark and then to Archamus, and the three beats as the Primes rise over him. After the change he has one line, *"Both Primes in one Grek…"*, on the reveal. Darius (voiced) and Hak are unchanged.
- **When they're recorded:** the first fight now finds its clips straight after each leader's lights-back lines, however many there are. Darius's slots don't change. The script (`assets/audio/ending_ch4_good/VILLAIN_VOICE_SCRIPT.md`) lists the 21 lines for each, in recording order.

### Archamus is voiced (the villain's good ending)

- **All 21 of Archamus's lines are recorded** (`ARCHAMUS1–21`, in `data/c4eGoodVillainArchamusVoices.js`; the MP3s are in `assets/audio/ending_ch4_good/`). They cover the Oilkoumene version from start to finish: 1–3 when the lights come back, 4–8 his first fight, 9–13 the cutscene where he takes Zark's dark and unmasks, 14–18 his second fight and 19–21 its taunts.
- **Still subtitles only:** Timpur IV, Vishara Erisconos and Am-Grek.

### Timpur IV, Light of the Edge: the Confederation comes back

- **His second fight is a zealot's now.** Once the light fills him, Timpur IV stops talking like a king who answers to a senate and starts talking like the **Confederation of Timpur**, the Republic's predecessor, which demanded blood purges. He calls you a heretic, and he revels in the pain as much as he deals it: *"It burns. Oh, it burns! Good."* · *"Cut me again. Every wound is a verse of the purge…"* · *"Hurt me. Go on. Every drop of mine is a prayer, and every drop of yours is a cleansing."*
- **All eight of his second-fight lines are new:** second stage, third stage, Taredesiba's Light, enraged, his last words (*"…I was the last heretic all along… bless the blade… he answered…"*) and three taunts. His enraged boss bar reads *Enraged · the purge*.
- His cutscene and first fight are unchanged. The script is updated (`assets/audio/ending_ch4_good/VILLAIN_VOICE_SCRIPT.md`, lines 14–21 of his 21).

### Timpur IV is voiced (the villain's good ending)

- **All 21 of Timpur IV's lines are recorded** (`TIMPUR1–21`, in `data/c4eGoodVillainTimpurVoices.js`; the MP3s are in `assets/audio/ending_ch4_good/`), the zealot's second fight included. They cover the Taredesiban version from start to finish: 1–3 when the lights come back, 4–8 his first fight, 9–13 the cutscene where the light answers him, 14–18 his second fight and 19–21 its taunts.
- **Still subtitles only:** Vishara Erisconos and Am-Grek.

### Vishara Erisconos is voiced (the villain's good ending)

- **All 21 of Vishara's lines are recorded** (`VISHARA1–21`, in `data/c4eGoodVillainVisharaVoices.js`; the MP3s are in `assets/audio/ending_ch4_good/`). They cover the Erisian version from start to finish: 1–3 when the lights come back, 4–8 her first fight, 9–13 the cutscene where she becomes the Last Song, 14–18 her second fight and 19–21 its taunts.
- **Still subtitles only:** Am-Grek.

### Am-Grek is voiced: the villain's good ending is complete

- **All 21 of Am-Grek's lines are recorded** (`AMGREK1–21`, in `data/c4eGoodVillainAmGrekVoices.js`; the MP3s are in `assets/audio/ending_ch4_good/`). They cover the Grek version from start to finish: 1–3 when the lights come back, 4–8 his first fight, 9–13 the cutscene where he becomes the Vessel of the Primes, 14–18 his second fight and 19–21 its taunts.
- **Every species' version is now fully voiced:** Hak (Chompy), Darius Ancin (Human), Archamus (Oilkoumene), Timpur IV (Taredesiban), Vishara Erisconos (Erisian) and Am-Grek (Grek).

### The Nostrapedia: the Taredesibans' history

- **Two new Lore Events:**
  - **The Fall of the Taredesiban Empire** (c. 8,000,000,000 BC). One of the galaxy's few democracies goes to war to check the spreading Grob Robotic Collective. The same war splits it into a civil war over power, foreign policy and how far the faith of Archamus should rule. Within a few years it has fallen apart, but its democratic ideals, faith and scholarship live on in its successor.
  - **The Confederation of Timpur** (7,000,000,000 BC to shortly after 1000 AD). The empire's heir keeps its faith and loses its mercy: a state of zealots that demands blood purges. It is destroyed shortly after 1000 AD, and in 1900 AD the Taredesibans reorganise what remains into the Republic of Timpur. This is the Confederation that Timpur IV turns into in his second fight.
- **Timpur IV's file follows the new dates:** the empire, then the Confederation, then in 1900 AD Timpur the Elder, the last king, hands power to the senate and founds the Republic.
- **The Confederation inspired the Pontifex Maximus.** Its Lore Event has a new paragraph: long after the Confederation fell, a Taredesiban traveller brought a library of Taredesiban histories to Sol, and Thomas Hawthorne read it. He never forgot the purges, the unbending faith or the Confederation's priest-warriors, and when he built Terra Imperia he modelled its Pontifex Maximus on them. A new fact, *Inspired: The Pontifex Maximus of Terra Imperia*, sits in the file. As in the Third World War's entry, Hawthorne's name, Terra Imperia and the Pontifex stay blacked out until you've met him or reached Chapter III. This appears only in the Lore Events.


### Young Thomas Hawthorne: a model in the game's own style (for a companion)

- **New model: Thomas Hawthorne at sixteen** (`assets/models/terra_imperia/thomas_hawthorne_young.glb`, packed as `data/tiHawYoung.js`). It is the adult Terra Imperia model, in the game's own art style, dressed the way he looks in the Orion prequel (*ORION: The Third World War*, New London 2090):
  - **Armour:** rust-red plates with light red bevels and dark maroon edges, over a dark olive undersuit. Olive webbing, belt and pouches; brown boots; steel fasteners, cables and clasps. The cyan insignia, wrist lights and earpiece stay.
  - **Face:** a full head of short black hair (a new cap fitted to his own head, with its hairline on the forehead, above the ears and at the nape), black eyebrows, blue eyes, fairer skin. The beard, moustache, cheek scar, brow lines and three service bars are gone.
  - **Same parts, same names:** the geometry is otherwise untouched, so the game's `autoRig` rigs him exactly like the adult (`glbRig('tiHawYoung', 1.78, 'rifle', true)` loads him on demand), and `haw_rig.py` still works on him.
- **Built by `nightmare/tools/young_thomas.py`** (`python3 young_thomas.py assets/models/terra_imperia/thomas_hawthorne.glb assets/models/terra_imperia/thomas_hawthorne_young.glb`, then base64 it into `data/tiHawYoung.js`).
- He is not in the game yet: the model is ready for him to join as a companion.

### Thomas Hawthorne, importable from Orion

- **A new importable, like Sevirrus:** young Thomas Hawthorne is in Custom Creations → Characters with the others, under **Included · Project BC, Sevirrus & Orion**. His game reads **Orion** everywhere it's shown (the list, his page's eyebrow "Orion · character", the race and party pickers), as Sevirrus's reads Sevirrus. He's *The Apprentice*, from New London, United Kingdom, born 2074 AD, and he fights with a rifle.
- **His backstory:** born in 2074 and six when the Third World War began, he grew up in the shelters of a Britain under siege, then became the apprentice of British Command's youngest commander, Orion Mascar. At sixteen he fought through New London with Orion, then broke the Pact's beachhead at Dover alone. He followed Orion through Normandy and Kaliningrad, and in the spring of 2095 he **fought in the Battle of Harbin, in Manchuria, China**, against Marshal Yi Liang before the Church of Saint Sophia: the battle that ended the war. It closes with a nod to the man he becomes.
- **A companion like the rest of the importables:** bring him into your party and he follows and fights with you. He has an alignment chart (starts **Lawful Good**), a Companions file while he's in your crew (his facts, and the backstory), five combat lines as a hero and five as an Awakened Villain, race lines, and a fallen file if you walk him the other way: still by the book, only the book is his now.
- **His presence:** a soft warm-red edge-light and radiance, the red of his armour (gentle, so the armour still reads red).
- **His model loads only when he's first shown** (`data/tiHawYoung.js`, in `LAZY_GLB`); built-in characters now wait for a lazy model before they're read.
- Not yet: deputy lines (`data/depLines.js` has a hundred for each deputy), so he can't be made your deputy, and his lines aren't voiced.

### Young Thomas Hawthorne can be your deputy

- **A hundred deputy lines each way** (`data/depLines.js`, `orion-thomas`), for the evil main menu (he holds the world, your hand on his shoulder) and comms:
  - **Good (reluctant, Lawful Good):** he runs your empire by the book and hates what it's for. Orion's rules ("never shoot a man with his hands up"), the surrenders he keeps accepting, Harbin, Kaliningrad, Dover, and the man on the broadcasts he's afraid of becoming. *"If the Grand Imperarch is what I become, then every kind thing I do now is a vote against him."*
  - **Evil (devoted, Lawful Evil):** he becomes him early. *"Order. Discipline. Hawthorne. I've started saying it in the mirror."*
  - They never spoil the Grand Imperarch's story: only "the man I become", Terra Imperia, the broadcasts.
- **Chapter III, the evil menu: three voices.** Young Thomas talks; you get a word in after every three of his lines; and the Grand Imperarch, in cyan, cuts in too. He talks about the boy at your side first: *"Look at him, standing in front of you, your hand on his shoulder. That is my shoulder."* He has lines for the boy in your crew too, on the Chapter III menu (*"My younger self, in your crew. I would laugh, if I remembered how."*).
- **Signed "Young Thomas Hawthorne"** wherever a deputy is named, so his lines and the Grand Imperarch's are never mixed up on the same menu.
- **Serving other people** (`data/depLines2.js`): ten lines each way as a resident's deputy and as a faction leader's.
- **Lent to Terra Imperia, he serves his older self**, as Sevirrus serves Hak: once per playthrough the two of them meet over comms (*"Stand there, Thomas. Let me look at what I was."*), with a good and an evil ending to the exchange; while he holds a world for Terra Imperia he has six lines of his own each way (`_haw`), and on the Chapter III menu the Grand Imperarch talks about the boy guarding his front.
- Not voiced yet: subtitles only.

### Young Thomas Hawthorne: Janira Prime and Mercury

- **"Are you alright?"** If young Thomas is in your party when the blockade of Janira Prime begins, he takes you aside once the first wave is in. He saw you go down on the bridge in front of Hak, eyes open and nobody home, and he asks if you're alright. Three answers ("I'm fine", "A nightmare. I was awake for it", "No. I'm not"); he talks about Dover, the Tidebreaker and freezing in the House of Soviets. He never learns what you saw or who was in it: the most you can tell him is "Karribassa. Burning." He finishes with *"Whatever was in there with you, wanderer, it'll have to get through me first."* Once per playthrough (`ch3.twPanic`), subtitles only.
- **Mercury: the end of the Grand Imperarch.** If young Thomas is in your party when Hawthorne is beaten, he walks beside you through Hawthorne's death film, at your shoulder and half a step behind, rifle down, never saying a word. He's there when Hawthorne shouts back at you and when he looks back to find you right behind him, and he stands with you in the door at the end. Two extra shots: the boy's face, close, walking at him; then Hawthorne's, as he knows it and backs away.
- **Remembered for good** (`ch3.hawDeathTw`, saved the first time the scene plays): rewatching it from Cutscenes shows him exactly when he was there. If he wasn't with you, he isn't in it, even if you recruit him afterwards.

### Chapter V: young Thomas Hawthorne's quest, "The Grand Imperarch's Daughter"

- **Tama Hawthorne comes to NOSTRAVECTOR.** She's the Grand Imperarch's estranged daughter: the same Tama who goes to Ad-Nostra in the sequel, met here at eighteen.
  - **Model:** remade in NV's own style (`nightmare/tools/tama_hawthorne.py`, `assets/models/characters/tama_hawthorne.glb`, lazy pack `data/tiTama.js`), built from Malia de Toro's armoured model to match her Ad Nostra look.
    - Black plate armour over a black undersuit, with dim yellow seams.
    - Long straight black hair down past her shoulder blades, framing her face.
    - Pale skin, grey-blue eyes, a comms earpiece, and a torn cape with a grey lining.
  - **Her sword:** an energy greatsword built like Orion Mascar's (`makeTamaBlade`), its blade yellow ("The blue is his").
- **The quest:** with young Thomas in your party in Chapter V, he asks for a word. Since Carax, Darius Ancin has opened Terra Imperia's files, and Thomas has read his own. What the file says about the Hawthorne family:
  - **Edward Hawthorne:** his father, Royal Navy, lost in the Channel in the war's first winter (2080).
  - **Margaret Hawthorne:** his mother, who kept the shelter infirmary under Waterloo and lived to 2112, long enough to hold her granddaughter.
  - **Naomi Tamura:** his wife, a Federation surgeon he meets on the hospital ships after the war. They married in 2107. She left him in 2119, the year he became Head of Government, and took their daughter to Mars, where she died in 2122. He sent a wreath with the crest on it.
  - **Tama:** their daughter, born in New London in 2109. Her four-line letter at fifteen ("I'm not your daughter any more. Don't look for me.") is the only thing in his file that isn't a medal or an order. He kept it.
- **Earth: the Hawthorne grave**, Edward's and Margaret's, near wherever you land. There are fresh yellow flowers and a card from Tama to her gran: she's on Mars.
- **Mars: Tama.** Her father's face is in front of her, aged twenty-one. She talks about:
  - the lighthouse book he read to her every night;
  - feeling nothing when he died on Mercury, and being sick for a week when he died again at Carax;
  - her sword, made like Orion's on purpose.
- **Your last answer decides the ending:**
  - **Kind:** she tells him what not to become ("When anyone tells you the galaxy needs a master, walk away"). Heroic +5, and Thomas's influence rises.
  - **Cold:** she sends him away. Villainous −4.
- **Afterwards:** Tama stays on Mars with a word for you, and gets a Nostrapedia entry (on the Catharsis tab, beside her father).
- **Tracking:** the quest shows in your objectives and in flight, with gold markers on Earth and Mars and in Sol on the galaxy map. It's saved in `wanderer.twq`. Subtitles only.

## Combat lines for the Catharsis Spawn

- A Catharsis Spawn in your party now has its own combat lines (five good, five evil). Before, it borrowed the Pontifex's lines and voice.
- Voice packs `data/cmbSpawnVoices.js` and `data/cmbSpawnEvilVoices.js` load once they exist. Until then the lines show as subtitles.
- `assets/audio/companion_combat/VOICE_SCRIPT_TODO.md` lists the 20 combat lines still to record: young Thomas Hawthorne's 10 and the Spawn's 10.

## The Catharsis Spawn uses the Pontifex's combat lines again

- To save recording time, a Catharsis Spawn in your party speaks with the Pontifex's combat lines and voice. Its own set and the `cmbSpawn*` packs are gone.
- `assets/audio/companion_combat/VOICE_SCRIPT_TODO.md` now lists only young Thomas Hawthorne's 10 combat lines.

## Young Thomas and Tama: shorter scenes, ready for voice

- Cut the siege talk, young Thomas's quest and Tama's lines from 75 to 35. Branches that said the same thing are merged, and every story beat is still there: the family file, the grave and the card, the lighthouse book, the sword, and both endings.
  - The siege talk drops its second choice inside the "nightmare" reply.
  - The grave's two replies lead to the same lines.
  - Tama has one line afterwards for each ending.
  - If young Thomas isn't with you, Tama's single line is replaced by a notice.
- The scenes are wired for two voice packs: `data/twStoryVoices.js` (young Thomas, TWSTORY1–22) and `data/tamaVoices.js` (Tama, TAMA1–13). Any line without a recording shows as a subtitle.
- `assets/audio/companion_combat/VOICE_SCRIPT_TODO.md` lists all 45 lines still to record (young Thomas 32, Tama 13), in slot order.

## Darius Ancin's hair is black

- **He was born in 2085 AD, so he's 40 in 2125:** his hair and eyebrows are now black, not grey. The swept ridges of his hair keep a faint blue-black shine.
- Changed in his model, `assets/models/leader_darius_ancin.glb`, and in the copy the game loads, `data/leader_human.js`, so he's black-haired everywhere he appears.
- Wanderers who wear his face still get their own hair colour.
- **His codex entry gives his birth year as 2085 AD** (it said "2080s"), in both its Chapter I–II and Chapter III+ versions and in his biography.

## AFK mode

Your wanderer plays on their own while you're away, on foot out in the open world: Antarctica, Africa and the planets you land on. It's modelled on Ad Nostra's AFK mode.

- **Starting it:** press **K**, or tap **AFK MODE** under the minimap (on phones it's in the top row, beside the minimap). Choose what they do in the window, then **Start AFK**. Your choices are remembered.
- **Three jobs:**
  - **Hunt:** fights the hostile wildlife around where you started it: predators, seals, native species, and skuas if you carry a rifle. It leaves harmless and peaceful animals (penguins, gazelles, buffalo herds) alone, so your alignment never moves for it.
  - **Gather:** mines, chops and salvages, walking from one node to the next. It takes anything, or one kind (stone and ore, wood, ice and crystal, or salvage), and only what your best pickaxe can break.
  - **Grind:** hunts, and mines between kills.
- **How far they go:** **Stay close** (40 m) or **Roam** (110 m) from where you started it. The leash keeps them out of the story: they never walk into a story moment.
- **Fighting:** it uses your rifle if one is on the hotbar (locking on as you would), or else your best pickaxe or bare hands. It fights back against anything that comes for it or your companions, and raises its shield when a blow is on its way. Your hotbar goes back to what you were holding when you take over.
- **Looking after themselves** (each can be switched off):
  - **Eat and use med kits** under half health (the smallest that does the job).
  - **Use thermal cells** when hazard protection falls below 35% and it's draining.
  - **Run from danger:** from anything 25 or more levels above them (which would one-shot them), or from a fight when they're low on health with no food left. It sprints and dodge-rolls away.
  - **Rest by a heater** of yours when they're hurt and out of food.
  - **Carry on after blacking out:** they get up by the ship (or the station) and start again from there. With this off, AFK mode stops when they black out.
- **The panel** (bottom left; bottom right on phones) shows the job, what they're doing ("Hunting a lion", "Mining an iron vein", "Running from…"), how long it's been running, XP gained, level, health, kills, nodes mined and items picked up. A summary appears when it stops.
- **Taking over:** move (WASD, the arrows, Space, Q, block, or the touch stick), press **K**, or tap **Take over**. On phones the action buttons hide while it plays, and the screen is kept awake where the browser allows it.
- **It stops on its own** for any scene or cutscene, a conversation, getting in a vehicle, boarding a ship, or going somewhere else. It can't start inside a lair, during an escape or the betrayal, or in prison. The pause menu just pauses it.
- **It plays through your own controls:** it steers the movement stick, sprints, blocks, jumps and attacks exactly as you would, so stamina, tools, level gaps and armour all hold for it.
- **Saving:** like everything else, what it earns is kept only when you save the game. A browser pauses a hidden tab, so keep the game on screen.

## AFK mode: building and companion orders

- **A fourth job, Build:** your wanderer builds a base next to where you started AFK mode. It puts down a crafting table, then a one-room hut (a floor, three walls, a door and a roof), then a teleporter beside it. If a step doesn't fit or the ground is too steep, it skips that step.
  - **Materials:** a new row in the window picks what the hut is made of: **Auto** (whatever you have the most of, or can find nearby), **Stone**, **Wood** or **Ice**.
  - **Gathering:** when it runs short, it gathers what the next piece needs within the leash. For the teleporter it also crafts metal plates from salvage at the new crafting table. The panel shows what it's working on and what it still needs, e.g. "needs 2 crystals". Sometimes nothing it needs is within the leash, most often crystal and obsidian for the teleporter on **Stay close**. Then the panel says so and suggests **Roam**, and it grinds in the meantime.
  - **When the base is done,** it grinds around it. It goes in and out of the hut through the door.
  - **Remembered:** the base plan is saved with the area, so stopping and starting again carries on with the same base. The panel counts the pieces built.
  - **Chapter I:** in Antarctica, the crafting table and the teleporter finish the "make camp" objective, just as if you had built them yourself.
- **Companions (new option, on by default: "Give companions orders and revive them"):**
  - **Orders:** it gives your companions orders as the job needs. They're told to **follow** when it's fighting or running. Otherwise they go back to the job's order: **mine** while it gathers or builds, so they bring it materials, and **follow** while it hunts. It never reorders more often than every 8 seconds. Whichever companion you had selected stays selected.
  - **Revives:** when a crew companion goes down within 60 m, it walks over and gets them back on their feet, as pressing E would. The panel counts the revives.
- Crafting from the inventory now goes through the same code the AFK bot uses, so nothing changes there.

## Companions: houses, trading and armour

- **Build a house** (N, or **Build a house near me** in the companion menu):
  - The companions you've selected (one, or Everyone) put up a one-room hut near you: a floor, three walls, a doorway facing you, then a roof. Each piece takes a few seconds of hammering, and more hands make quicker work.
  - **Material:** the one you have selected in the build menu. Otherwise it's whichever of stone, wood and ice you and they have most of, or can find nearby.
  - **Paying for it:** each piece comes out of their own bags first, then yours. When there isn't enough, they dig up the rest from rocks, trees and ice around the house, each at their own rock, and put it in their bags.
  - **Running out:** if there's nothing left to dig within 100 m, they say so and come back to you. The plan is kept, so ordering it again carries on with the same house.
  - **When it's done,** you get a notice and some XP, and they come back to follow you.
  - It works anywhere outdoors where you can build.
- **Trade** (U, or **Trade · items and armour** in the companion menu):
  - A window shows your bag beside a companion's, with a button for each companion in your party.
  - Give or take materials, food, med kits and armour, one at a time or all at once.
  - Armour you hand over goes straight on if that slot is free, or if it's better than what's there. You can also put pieces on and take them off by hand.
  - The race-bound relic armour (Sevirrus, Lianna and the rest) stays yours.
  - What's in a companion's bag is saved with your wanderer.
- **Companion armour:**
  - Companions wear armour in the same slots you do: head, chest, legs and feet, or one whole suit.
  - **It shows on them:** a helmet band, a chest and back plate with shoulder guards, thigh plates and boot cuffs, in the set's colours. The pieces are sized to each companion's own body and move with their limbs.
  - **It protects the crew** (Nico, Khazglar and everyone who fights alongside you that way): it takes its share off every hit and adds its health, just as yours does.
  - James and Orion can't be hurt, so on them it's for looks.
- **Companions look after themselves:** a crew companion below 45% health with food or a med kit in their bag uses one. They pick the smallest that does the job, at most once every 6 seconds.
- The companion menu now scrolls on short screens instead of running off the bottom.

## Young Thomas in his older self's armour

- **Young Thomas (Orion Thomas Hawthorne) can wear the Armor of Thomas Hawthorne.** It's the one exception to race-bound relic armour staying yours: the boy who grows up to be Hawthorne can wear the Grand Imperarch's plate. He needs to be level 30 himself. Hand it over in **Trade** and it goes straight on; every other companion still can't wear it.
- **He wears the real thing, not plates:** his suit and armour turn into his older self's, part for part, with the service bars on the chest. His face, hair and neck stay young Thomas.
- It protects him fully, as it does you: 52% off every hit and +70 health. Take it back and he's in his own crimson plate again.

## The Armor of Thomas Hawthorne keeps its secret

- **The Armor of Thomas Hawthorne is navy and steel-blue now, as on Hawthorne himself.** Its description called it black-and-crimson, which gave the game away too early. The plates you wear (and the messages when you get it) are in his colours too.

## Every companion answers your orders in their own words

- **Everyone in your crew now has their own reply to each order** (Mine, Explore, Base, Wander, Follow and Build a house), just as James and Orion always have. Before, everyone but James, Orion and Nico spoke with James's lines.
- **One set each, whatever their alignment:** a companion who turns Awakened Villain still answers orders the same way.
- **Who has lines:** Khazglar, Charon, Kizna, Nyrexia, Croxian, Malia, Josiah Williams II, Javek, Tyrotaronus, Young Thomas, Lord Sevirrus, the four Project BC characters (Josiah Richards, Peter Chambers, Gareth Williams, Kevin Murderhorn), every Pontifex Maximus and Sister of Hawthorne you anoint (the Catharsis Spawn speaks with the Pontifex's lines, as in a fight), and Hak, Darius, Vishara and Archamus when they take your orders at the blockade and at Carax. Nico keeps the lines he had.
- **Recorded so far:** Nico, Khazglar, Charon, Kizna, Nyrexia, Croxian, Malia, Josiah Williams II, Javek, Tyrotaronus, Josiah Richards, Peter Chambers, Gareth Williams, Kevin Murderhorn, Young Thomas, Lord Sevirrus, Hak, Darius, Vishara, Archamus, Am-Grek, Timpur IV, the Pontifex Maximus and the Sister of Hawthorne (all six each; every Pontifex you anoint and the Catharsis Spawn share the Pontifex's, and every Sister shares the Sister's).
- **Voiced when the recordings arrive:** each companion's six lines load from `data/cmd<Name>Voices.js` (for example `cmdKhazglarVoices`, `cmdPbcJosiahVoices`, `cmdHakVoices`). Until a pack exists, the line shows as a subtitle. The script, with every file name, is `assets/audio/companion_orders/ORDER_VOICE_SCRIPT.md`.
- James as the Pontifex Maximus keeps James's own recorded lines. Imported or custom characters still use James's lines.
- **James and Orion's "build a house" replies are in the script too.** They have always shown as subtitles ("A roof over our heads. Leave it with me." and "A house? I built my own, you know. Stand back."), but their packs only hold the first five orders. Now recorded (CH1COMMAND6 and ORIONCOMMAND6, the sixth clip of `data/cmdVoices.js` and `data/orionCmd.js`), so both speak it when you order a house.

## Am-Grek and Timpur IV fight beside you at Carax

- **Six leaders now follow you into the final battle,** not four: Am-Grek, High Hierarch, and Timpur IV, First Consul of Timpur, join Hak, Archamus, Vishara and Darius when you warp into Sagittarius A*, and go home with them once it's over. A save that's already at Carax picks them up the next time you play.
- **Both are level 80,** stronger than the other four (who fight at your level plus three, from 55 to 70).
- They take the same orders as the rest: **Follow · Hold position · Advance** (G, H, J) along with the other leaders, and Mine, Explore, Base, Wander, Follow and Build a house from the companion menu.
- **Each has six order lines of their own, recorded** (`data/cmdAmgrekVoices.js`, `data/cmdTimpurVoices.js`; script in `assets/audio/companion_orders/ORDER_VOICE_SCRIPT.md`).
- Am-Grek wears his red armour and crown, as in the throne room; Timpur IV comes crowned, with his sword.
- In the villain's good ending they don't join, as with the other four.
- **Fixed: the leaders never actually joined.** A line break had gone missing in the code that adds them to your party, so it stopped with an error before adding anyone. Since then, warping into Sagittarius A* brought none of the six with you, and a save already at Carax never picked up Am-Grek and Timpur IV. Now all six join when you warp in, and a save already at Carax picks up whoever is missing as soon as you land at the capital. Tested in the browser with `saves/nostravector-save-evil-chompy-bad-ending-at-carax.json`: Am-Grek and Timpur IV join at level 80, spawn, follow you and take Follow and Hold position orders.

## Doors, stairs and windows · houses up to 128 × 128 · residents at your command

**New building pieces** (B, in every material):
- **Door:** a doorway with a door in it. It swings open as anyone walks up to it (you, your companions, residents), away from whoever's coming through, and shuts behind them. The **Doorway** (an open gap) is still there.
- **Stairs:** real steps, a storey (3 m) high, that you walk up and down. Their sides are solid, so you go up from the front. They snap like ramps, and to the top of walls and floors you've built, so you can climb to a second storey.
- **Window:** a wall with a glazed window, 1.4 m wide, from 1 m up to 2.1 m.
- **Railing:** waist-high, along an edge (the top of a wall, a balcony, a roof). **Pillar:** a post a storey high, on the corners of the grid. You can stand on top of it.

**AFK mode builds houses in eight sizes.** With the Build job, pick a **house size**: 1 × 1, 2 × 2, 4 × 4, 8 × 8, 16 × 16, 32 × 32, 64 × 64 or 128 × 128 (3 m cells, so 128 × 128 is 384 m across). The window shows what each costs.
- **1 × 1** is the one-room hut, as before.
- **2 × 2 and up** is a proper house: a stone foundation so the floor is level whatever the slope, steps up to the door when the floor stands above the ground, walls with a window every few cells, a **door** in the middle of the front, **stairs** in the back corner up through a gap in the roof, a roof, and a **railing** around the roof terrace. The crafting table and the teleporter stand out front either side of the steps.
- **Order of work:** it clears the ground first (anything it can break comes off, and what it mines goes towards the house), then lays the floor, the steps, the walls, the stairs, the roof and the railing, nearest piece first. It walks in and out by the door.
- **Cost:** floors and roofs go down in slabs of up to 8 × 8 cells, at the bulk rate of one tile's cost for every four cells. Walls and railings go up in runs of up to four cells. A 4 × 4 house is about 95 of your material, 8 × 8 about 230, 32 × 32 about 2,050 and 128 × 128 about 26,600.
- **Where:** for the small sizes, the nearest open, level spot near where you started it, its door facing you. For 32 × 32 and up, the flattest of the places it tries, up to a few hundred metres off, with its door on the side where the ground is highest if facing you would need tall steps. How far it goes to gather grows with the house.
- **One house at a time:** it finishes the house it has started before it begins another size. A finished house stays, and picking another size builds the next one somewhere else.
- **Shelter:** a finished house counts as shelter from the cold and the heat, however big it is (the stairwell counts as covered).
- When a house is finished: "Your house is finished · residents can move in".

**Residents, commanded from afar (AFK window, K → Residents).** Pick one, several, or ALL (there's a search box once you have more than eight), then give an order:
- **Follow me:** they warp in within a few seconds wherever they are, stay at your side wherever you go (the next world too), fight what comes for you, and fly with you in space.
- **Stay here:** they wait on the spot you were standing on.
- **Explore:** they roam this world far and wide, run, jetpack and call out what they find.
- **Mine:** they dig around here and **bring you what they get**, the same as you'd get from each node ("Brom mined you 3 Stone, 1 Scrap"). Their digging never runs a place dry. Set a few on Mine to feed a big house.
- **Become roommate:** once AFK mode has finished a house in this area, they move in and live there: pottering about inside, dancing, working, and coming over to say "welcome home" when you walk in.
- **Let them go:** back to their own lives and travels.
- Each answers in their own words, by alignment and personality, in the zone chat. Orders are saved with the game. The resident list and the Wanderers screen say where they are ("following you", "mining on The Moon for you", "living in your 4 × 4 house in The Moon"). Up to 6 come to you at once (3 on phones), orders first.

**Under the hood:** pieces made of many boxes (railings, windows, steps, door frames) draw as one mesh per material, shared between pieces of the same shape, so a 128 × 128 house is about 1,400 meshes, not 5,000. Shelter checks are cached until something is built or taken down. Pieces bigger than a cell (slabs, long walls, long flights of steps) collide and carry you across their whole length.

Tested in a headless browser on the Moon (`saves/nostravector-save-human-chapter-3-start.json`):
- Every new piece placed by hand. The stairs climb in 0.3 m steps to 3 m, their sides block you, the door opens for you and shuts again, and windows and railings block.
- A real AFK run of a 4 × 4 house built the table, floor, steps, door, walls, windows and stairs one by one.
- Sites were found for every size.
- A full 128 × 128 laid down at once: 1,036 pieces in about 40 ms, 16,384 sheltered cells with none open to the weather, the way in through the door straight up onto the floor, the stairs up to the roof.
- Three test residents: Follow, Mine (44 materials in three minutes of game time from one miner), Become roommate (seen through the window inside the house), and Let them go.

Not checked: frame rate on a real phone or GPU with a 64 × 64 or 128 × 128 house (the headless browser draws too slowly to judge), and an AFK build of a big house run to the end.

## Swap walls for doors and windows · undo · pick structures back up

**Doors and windows into walls you've already built.** Pick a Door, Doorway, Window or Wall in the build menu and aim at a wall: the ghost turns amber ("Swap this stone wall section for a stone door · F to swap"), and that one 3 m section is swapped out. The rest of a long wall stays up either side of it, so this works on the walls of the houses AFK mode builds too. The section you take out gives its material back, so a door in place of a wall of the same material costs nothing. A wall aimed at a door or window swaps it back. The same piece in the same material can't be swapped onto itself.
- AFK mode counts a wall as finished if every 3 m of it has a wall, a door or a window, so it won't build over your doors. If you take one of those doors down, it fills in just the gap.

**Undo.** Z while building (or **Undo last piece** in the build menu on a phone) takes back the last piece you put down, then the one before, everything refunded. A swap undoes back to the wall that was there. The TAKE / E prompt goes to what you've just put down first ("Undo · Crafting table").

**Picking things back up.** A crafting table, furnace or teleporter in the wrong place can go back in your bag:
- **Crafting table:** use it (E / CRAFT) and press **Pick up this crafting table**.
- **Furnace:** **Pick up this furnace** in its window. What was in it comes back too: the ore still queued, what's ready, and its fuel as coal.
- **Teleporter:** **Pick up this teleporter** in its menu. It leaves your network.
- While building, TAKE / E on any of them works as well ("Pick up · Furnace").

**Dismantling aims better.** TAKE / E now goes to the piece you're facing, not just the nearest middle of a piece: furniture first, then walls, then what you're standing on. Big floor and roof slabs can be taken down from anywhere on them.

Tested in a headless browser on the Moon (`saves/nostravector-save-human-chapter-3-start.json`): a door swapped into the second section of a 4-section wall (left 1 section, door, right 2 sections; door passable, wall still solid; AFK counted the wall as up), Z restored the 4-section wall, a wood window and then a stone wall swapped into the same section with the right refunds, an end section swapped for a doorway, the same wall refused, a crafting table undone with E, another picked up from its window, a furnace picked up with its queue, output and fuel returned, a teleporter picked up and gone from the network, and the build menu's undo. No errors.

Not checked on a phone: the amber ghost and the Undo button on a small screen.

## Residents build real houses

**Residents now build proper houses, piece by piece,** out of the same floors, walls, doors, windows, stairs, railings and roofs you build. You can watch them go up: the resident walks round to each piece, hammers at it, and it appears. When it's done they say so in the chat.
- **Size:** they pick their own by how strong they are: 2 × 2 under level 25, 4 × 4 from 25, 8 × 8 from 60 or if they lead an empire.
- **Material:** heroes build in wood, neutrals in stone, villains in obsidian.
- **Layout:** the same as AFK mode's houses: a level foundation, steps up to the door, a door in the front, windows, stairs in the back corner up through the roof to a railed terrace, and a crafting table out front (you can craft at it).
- **Real buildings:** the walls stop you, the door opens as you or they walk up, you can walk in, climb to the roof, and shelter inside. They're the resident's, so you can't dismantle them, swap their walls or pick up their table, and they aren't in your save.
- **While they're away** the house still goes up, a piece every 40 seconds.
- **Old camps:** a resident's old camp, house or fortress is rebuilt as a real house (4 × 4 at least for a fortress) the next time they work on it. If there's nowhere level enough nearby, the old one stays.
- The houses nearest you (up to 8, 4 on a phone, within 220 m) are in the world at a time. The rest are still there, and appear as you come near.

**New order: BUILD A HOUSE** (AFK window, K → Residents). Each resident you pick builds their own house near you, at the house size in the size row above it (2 × 2 to 16 × 16). Anyone not here warps in to start. They answer in their own words, the resident list says "building their 4 × 4 house on The Moon", and the order ends when the house is finished. A resident whose house here is already finished says so.

Also fixed: AFK mode's long steps up to a door (on steep ground) were built a single cell long.

Tested in a headless browser on the Moon with three test residents: Vexa built an ordered 4 × 4 wood house next to you, 32 pieces, finished in about 3 game-minutes, then told you so and the order ended. You can walk in through its door onto the floor, and it counts as shelter. Its walls can't be swapped, and none of it went into your save. Brom's house went up 5 pieces while he was away. Both houses came back after the area's pieces were rebuilt, and an old fortress was rebuilt as a 4 × 4 house. No errors.

Not checked: a resident choosing to build on their own in a real session (the same builder as the order, tested), frame rate with eight 8 × 8 resident houses nearby on a phone.

## Residents room together

**Residents move in with each other.** A resident who has no finished house of their own in an area can walk up to someone else's front door and ask for a room ("Vexa! Could I move in with you? I’ll do the dishes."). The owner answers, in person or in the chat if they're away.
- **Room:** a 2 × 2 house has room for one more, a 4 × 4 for three, an 8 × 8 for six, bigger for ten.
- **Who says yes:** a guildmate always gets a yes. Otherwise it's yes unless they're on opposite sides (a hero and a villain), and villains sometimes just don't feel like sharing. Turned down, they won't ask that owner again for half an hour.
- **Living there:** roommates (and owners) spend time at home, inside: walking about, idling, dancing and chatting about their housemates ("Vexa, I made tea!"). They're home more often when you're nearby, so you see it.
- The house's name tag shows how many live there ("Vexa’s 4 × 4 house · 3 live here"), and the resident list says "rooming with Vexa on The Moon".
- A roommate who finishes their own house in that area moves into it. If the owner's house is gone, so is the room.

**New order: ROOM WITH A RESIDENT** (AFK window, K → Residents). Each resident you pick moves into a resident's finished house here with a room free. Houses of the others you picked come first, so pick the owner plus their new housemates and they live together. Then the nearest house to you. They live inside, the same as roommates in your own house. **Let them go** ends the order, but they keep the room.

Tested in a headless browser on the Moon with four test residents and Vexa's finished 4 × 4 house: Lumi (hero) walked to the door, asked, Vexa said yes, and Lumi moved in. Skarn (villain) was turned down ("sorry, I don’t share with your sort") and won't ask again for a while. Brom, ordered from the AFK window, moved in and stayed inside the house throughout. The tag read "3 live here". When the house was taken away, the room went with it. No errors.

Not checked: a resident choosing to ask on their own during real play (forced in the test, because residents' travel kept taking Lumi to other worlds).

## Bios for your wanderers and your residents

**Every wanderer and every resident has a bio.** It's written fresh each time you open it, from what the game knows about them:
- **Origins:** their people and homeworld, from the species lore (a Human of Earth, an Erisian of Eris, a Grek of Archiostal...), and the job they had before the stars.
- **The road so far** (yours) or **Before the world** (a resident's): their own story, as far as they got. The Antarctic ice and James Brown, the Ross Sea pier, Orion in Africa, New London and the trial, the Nostra and the stars, the Catharsis, the hunt for Zark. It also says whether they're known as a hero, a villain or neither, who travelled at their side, and their level.
- **A life of their own** (residents): the day they left your roster and how long ago, their guild (and whether they lead it), the empire they rule, every house they've built and where, who they room with and who shares their house, and what they're doing now (your orders, or where they are).
- **Personality:** their temperament, what they love, and their catchphrase. For a resident, also what you wrote when you sent them out ("As you described them").
- **In their own words:** a backstory you write yourself (up to 1,200 characters), saved with the game. A memory, a secret, where they grew up.

**Where:** Wanderers → **Bio · their story** for the wanderer you're playing (as far as you've got). Tap a resident in the list for theirs, with **Personality…** to edit how they talk. In the world, talk to a resident → **Read their bio**.

Tested in a headless browser on the Moon: your wanderer's bio (Chapter III), saving your own words (they stay on the wanderer you're playing and their roster entry), Vexa's bio with her 4 × 4 house and Brom as her roommate, Brom's ("They room with Vexa on The Moon"), and Skarn's from the talk menu ("Right now, on your orders: following you"). No errors.

## People: named NPCs of all six species

**The world has people in it now.** 144 named people, 24 of each species: Human, Chompy, Erisian, Grek, Taredesiban and Oilkoumene. They're not you, your companions or your residents. Each has:
- **A name** that fits their people (Aisha Zhou, Arixal Zhorrax, Selexia Valtheon, Mor-Varn of the Transport Ward, Oresumen Ilvaren, Vell Saveth). No two are the same.
- **An age:** every one is an adult. The range fits the species: a Human is 21 to 78, a Chompy up to about 640, an Oilkoumene anywhere from 600 to 9,000.
- **A job,** like a hydroponics farmer, an imperial courier, a frost-farmer, a beekeeper of the Wards, a senate clerk or a star-reader.
- **A home:** most live on their people's worlds (the Moon, Mars, Africa or Antarctica for Humans, Aridaxx and Janira for the Chompy, Eris and Dysnomia, Archiostal and Malana, Timpur Prime, Tamez). About a quarter live elsewhere, such as Carax or Mars.
- **A heart:** good-hearted, neutral or cruel. Each also gets a personality (temperament, loves, a catchphrase) that colours how they talk.
- **Their own people:** about 40 couples (each drawn to the other), two or three friends each, and often a rival.

The cast is made once per save from its own seed and saved with it.

**Out in the world.** On the ground, up to five people (three on a phone) are out and about. Most are locals, and who's out changes every quarter of an hour. Now and then a visitor turns up from another world, and whoever you're dating or partnered with turns up far more often. They wander, idle, wave and dance, and come over to greet you: warmly if you're friends, coldly if you're not. Two who know each other meet and talk: friends catch up, rivals trade barbs, and partners hold hands. Their name tag shows their species and what they are to you, coloured green for friends, pink for romance and red for enemies.

People don't appear in New London or in Chapter I's Antarctica. They also stay away during cutscenes, boss fights, dungeons, prison, the rover, and on Xonexi.

**Talking to them** (E / TALK):
- **Chat**, **Tell me about yourself** (their job, home, age, partner, friends and rival), and **Their bio**.
- **Give a gift** from your bag. Food pleases a cook, ore a miner, and rare crystal a trader, at double the value.
- **Pay them a compliment** or **Tell a joke**. A grumpy one isn't flattered, and a proud one doesn't laugh.
- **Walk with me** (friends): they come along at your side for a while.
- **Romance:**
  - **Flirt** works only if they're drawn to who you are (each person has their own attraction), aren't with someone, and like you enough. If not, they say so kindly ("You know I’m with Zarira, right?").
  - Next comes **Ask them on a date**: they walk with you for two minutes and talk sweetly.
  - After two dates and a deep bond, ask **Will you be my partner?**
  - **Hold them close** gives a hug or holds hands. **It’s over between us** ends it.
- **Insult them**, **Let’s bury the hatchet** (rivals), or **I’m sorry** (enemies, who won't talk about anything else).

**Where you stand** runs from −100 to 100 and is kept per wanderer:
- **Stages:** stranger, acquaintance, friend (35), close friend (70), rival (−25), enemy (−60), and in love, sweet on you, dating, then partners.
- **Starting point:** a hero meeting a cruel one starts on the back foot, and two of a kind start warmer.
- **Pace:** the same kindness counts for less each time on the same day, so a friendship takes several days.
- **Breaking up:** drop below 20 while together and they end it.

The romance stage has room for engaged, married and children in a later update. Everything is safe for work.

**Pause → People** lists everyone you've met, with where you stand on a bar from enemy to close. Tabs: Everyone, Friends, Romance, Rivals & enemies. Tap someone for their bio:
- origins, life, the people in their life, you and them (when you met, gifts, dates), and personality;
- a **Your notes** box to write your own notes on them, saved with the game.

Tested in a headless browser on the Moon (Chapter III):
- **The cast:** 144 people, 24 of each species, with unique names and ages in range. Every partner link matches on both sides.
- **Who's out:** five people around you, four locals and a visitor from Tamez. Some came over to greet you. The TALK prompt showed.
- **Friendship:** over simulated days it went acquaintance, then friend on day 3 and close friend on day 6.
- **Romance:** flirted with someone free and drawn to you, went on a date (they walked with you, then "Dating, 1 date"), and became partners after a second date.
- **Refusals and enemies:** a taken person turned you down by their partner's name. Insults made an enemy, who offered only an apology.
- **Gifts:** a gift took a crystal from your bag.
- **Each other:** two friends met and talked.
- **Screens:** the People screen showed correct tabs and counts, and the bio pages were right.
- **Saving:** the cast, the seed, your standing, partners and notes all survived a save and reload, and people reappeared afterwards. Europe stays empty.

No errors.

Not checked: frame rate with five people plus residents on a phone; a date across a world change (the date ends if you leave).


## People's name tags no longer linger on the main menu

Going back to the main menu left the named people's name tags (and any speech bubble) floating over it, because they were only refreshed while the world was being drawn. Now:
- **Leaving for the main menu** sends the people home: their figures and name tags go, and anyone you were talking to lets you go.
- **Every frame, whatever is on screen,** the name tags are cleared if you aren't out on foot in the world (the main menu, space, cutscenes, the Character Creator), so they can't be left behind by any other route to the menu either.

They come back as before when you continue your game.

## A thousand lives: the cities are full of people with names

**Who they are.** Every playthrough now has its own cast of **1,000 named people**. The cast is made from the same seed as the terrain, so a new game has different people, and the **residents** are the only ones who carry over from one playthrough to the next. A save made before this keeps the 144 people it already had and gains 856 more the next time it's loaded.
- **Where they live:**

  | City | People |
  | --- | --- |
  | Ad-Nostra | 80 |
  | New London | 70 |
  | Earth's six cities (New York, New Kingston, New Tokyo, New Beijing, New Paris, New Cairo) | 30 each |
  | Alphinos | 140 |
  | Karribassa | 80 |
  | the Citadel el Erisconos | 90 |
  | Carax | 70 |
  | Malana | 60 |
  | Archiostal | 50 |
  | Timpur Prime | 80 |
  | Obra-Spira | 50 |
  | travelling traders | 60 |

  Carax's people are all Grek. From Chapter IV they live in Malana instead, and only Grek ever visit Carax.
- **Who they are made from:** each city is mostly its own people, with a few others among them (humans in Alphinos and Karribassa, Taredesibans in Archiostal, and so on).
- **Factions:** the Human Federation of Sol, the Erisian Empire, the Chompy Empire, the Republic of Timpur, pirates, or nobody's (the Grek and the Oilkoumene answer to no empire). Pirates mostly have a cruel streak and a pirate's job (smuggler, fence, ship-lock slicer). Their name tags show their faction.
- **Jobs:** more than before, from bus drivers and barbers to canal boatmen, perfumers and senate guards. A few people sleep rough. They sit in the street, and you can give them units.
- **Their web:** partners share a house, and some people share with friends or family. They have friends among their neighbours, and often a rival.

**Their days.** Everyone has a routine by the local clock:
- They get up, go to work, go out, go home and go to bed. A few work nights, and some have a day off.
- In the morning they come out of their own front doors. At night they walk home and go in.
- **Trips:** now and then they travel to another world for a while. Travelling traders are away most often, then pirates. A visitor shows up in that city's crowd, and the Moon, Mars, Dysnomia, Tamez and Ceres get visitors too. Trips run on a fixed schedule from the clock, so where someone is never contradicts itself.
- **Hurt, not killed:** if a named person is hurt or killed in the street, they're laid up for eight minutes, then they're back, and they remember who did it.
- None of them take a resident slot.

**They are the crowds.** In every one of those cities, the crowd is the people who live there, plus whoever is visiting.
- Far off, they wear a body shared by their species, in their faction's colours. The nearest few (up to eight, or four on a phone) wear their own faces. You can talk to them, and they greet you, pair off with friends, go on dates and walk with you as before.
- New London has its people now, once its story is over (after the escape).
- **Nobody appears next to you.** People come out of their own doors, or turn up out of sight behind the camera and well away from you. Outside the cities they're 45 to 75 m away, behind you.

**Their homes.** Each person's house is a real building in their city: a tower in the capitals, a house in Ad-Nostra, New London and Earth's cities. It has a lit door, the same one on every visit.
- **Knocking (E / KNOCK at the door):** whoever's home lets you in. Friends always do and strangers mostly do. Rivals sometimes don't, enemies never do, and a cruel stranger may not open up. If nobody's home it's locked, unless one of them is your friend, who gave you a key.
- **Every interior is its own,** made from the house and the playthrough's seed:
  - **Size:** bigger for a big household.
  - **Style:** each species has its own colours (warm wood for humans, purple and gold or teal for the Chompy, lilac crystal for the Erisians, green stone for the Grek, indigo for the Taredesibans, black glass and mint for the Oilkoumene). Walls and floors are panelled, tiled or boarded.
  - **Furniture:** a bed each (a double for a couple), a kitchen with a stove and sink, a table and chairs on a rug, a sofa, shelves of books (crystals for the Erisians), plants (lots for the Grek), a floor lamp and a ceiling light.
  - **On the walls:** windows on the city (blue sky by day, lit towers at night), pictures, and their faction's banner.
  - **The things of their trade:** a medicine cabinet, a workbench, planters or a hive, a desk and globe, an instrument, crates, an armour stand, a shrine, a model ship, pots and pans, a pirate's chest, or jars of void-moths.
- **Inside:** whoever's home walks about the room, and you can talk to them. Leave by the glowing door.

**A resident from among them.** A close friend or partner gets a new option, **Would you come with me? (become a resident)**. If they say yes, they leave their old life for good and become one of your residents, kept with the save in every playthrough. They keep their name and looks, and their bio says where they came from.

**Traders have names.** Every trader's stall is run by one of the travelling traders, for example "Thalhara Valtheon · Erisian trader".

**What they tell you.** "Tell me about yourself" now covers their faction, whether they're visiting, and their day ("up at 6 am, work from 8 till 4, in bed by 11 pm"). Their bio says which faction they belong to and what they're doing right now.

**Saves.** The cast isn't stored: it's made again from the seed, so saves stay small. Only what changes is kept with the wanderer: your notes, who became a resident, and who's laid up.

Tested in a headless browser:
- **The cast:** 1,000 people, all with unique names, made in 13 ms. Two playthroughs got two different casts, and the same playthrough always got the same one. An old save kept its 144 people (a friend among them still there) and gained 856.
- **The crowds, at noon:**

  | City | People | Out | Houses |
  | --- | --- | --- | --- |
  | Alphinos | 141 | 98 | 65 |
  | Ad-Nostra | 81 | 55 | 35 |
  | New London | 73 | 53 | 36 |
  | New York | 34 | 20 | 15 |

  Karribassa's crowd also worked.
- **Up close:** people near you turned into their own models, with name tags, and could be talked to.
- **Days:** about 90 people are out at 3 am, 900 at noon and 700 at 8 pm. At 10:30 pm people walked home and went indoors.
- **Carax:** 68 people in Chapter III. In Chapter IV it was empty, and Malana had 131.
- **Homes:** knocked with a friend's key and went in. Knocked at night and the household was home, walking about their purple-and-gold Karribassa flat, and could be talked to. Left, and was back at the door.
- **A resident:** a close friend in Ad-Nostra became a resident, left the cast and was saved as gone.
- **Getting hurt:** a hurt citizen was laid up for 8 minutes and became a rival.
- **Screens:** the People screen showed the right people.
- **Saving:** a save was about 1 KB, without the cast.

No errors.

Not checked: frame rate on a phone in Alphinos at noon; the Citadel el Erisconos, Timpur Prime and Obra-Spira on the ground (they use the same code as the capitals tested).

## Orion Mascar's friends in Ad-Nostra

Orion Mascar has lived on the coast by Ad-Nostra for years. **About a quarter of Ad-Nostra's people are old friends of his**, never the cruel ones; everyone else knows him only by sight. Which people are his friends is fixed for each playthrough, like the rest of the cast.
- **Do you know Orion Mascar?** Anyone who lives in Ad-Nostra can be asked. Most of them know him only to nod to, and say his friends would know better. His friends talk about him, and their answer follows his story:

  | Orion's story | What his friends say |
  | --- | --- |
  | At home on the coast | The war he never talks about, the roof he fixed for free, the Thursday card games where he cheats (badly). |
  | Travelling with you | They tease him, and ask you to look after him. |
  | In your crew, but not with you now | A message for him: he still owes them a drink. |
  | Gone | They're hurt he didn't say goodbye. |
  | Gone over to Hawthorne | They can't understand it. |
  | Dead | They mourn him, and lit a lamp for him at the quay. |

  Asking one of his friends about him warms them to you a little.
- **When he's with you,** his friends sometimes greet him first ("Orion! Where have you been?").
- **Their own words and their bio** say they're an old friend of Orion Mascar's, or were.

Tested in a headless browser on a Chapter III save:
- **Who knows him:** 19 of Ad-Nostra's 84 people are his friends, none of them cruel, and nobody outside Ad-Nostra.
- **Asking about him:** a friend and a stranger gave different answers. A friend's answer changed when Orion went over to Hawthorne, and again when he died.
- **Their words:** "Tell me about yourself" and the bio mention him.

No errors.

## The House of Chompjak: Hak's relatives among the people

Now and then you meet another Chompjak. About 1 Chompy in 20 belongs to the House of Chompjak, usually 6 to 9 in a playthrough, mostly in Alphinos and Karribassa. Who they are is picked from the playthrough's seed, like the rest of the cast.
- **Who they are:** each carries the Chompjak name (Zara Chompjak, Brixen Chompjak the Younger) and is related to Hak:
  - a distant cousin or second cousin (most often), or a cousin;
  - rarely, a great-nephew or great-niece;
  - more rarely, a nephew, niece or nibling.
- **Their side:** most are loyal to the Chompy Empire, and a few answer to nobody. Some are minor nobles of the House of Chompjak. A Chompjak who was already a pirate stays one: the family's black sheep.
- **"Related to: Hak Chompjak"** appears in gold on their name tag, after their name at the top of their bio, and on the People screen.
- **In their own words:** "I'm a distant cousin of Hak Chompjak. Yes, that Hak. No, I can't get you an audience." A pirate Chompjak says the family doesn't talk about them.

Tested in a headless browser on a Chapter III save:
- **How many:** 9 Chompjaks among 188 Chompy, and 6 to 9 in three other playthroughs.
- **Names:** every name in the cast is still unique.
- **Where it shows:** the bio header, the People screen and "Tell me about yourself" all say they're related to Hak.

No errors.

## Orion Mascar's house: you can go in

The house on the coast by Ad-Nostra, where you woke up from your fever, has a door you can use now (E / ENTER on the porch).
- **When it opens:** once Orion Mascar has died, or if you spared Croxian. Until then it's locked, and Orion has never asked you in.
- **What's inside:**
  - **His bed:** the one you woke up in, with the water glass still beside it.
  - **His table:** an old radio on it, two chairs, and a map of the coast on the wall, with Ad-Nostra circled in red and "home" written beside it.
  - **His rifle rack:** one old rifle left on it, a footlocker below, and his three medals from the Third World War in a case. He never wore them.
  - **The rest:** a kitchen, shelves of books, an armchair, windows on the sea and a ceiling fan.
- **The photograph** hangs over his armchair: Orion Mascar, his hair still black, and Croxian, in New London, looking out over Trafalgar Square.
  - **How it's made:** it's taken in the game with their own models, Croxian without his helmet or his scythe. The square behind them has Nelson's Column ringed with New London's light, the lions, the fountains and the National Gallery. It's printed warm and faded, with a white border and "New London" underneath.
  - **Look at it (E / LOOK):** on the back, in Orion's hand: "New London. Me and the boy." If Orion is dead, dust has settled on the glass. If not, it's been wiped clean recently.
- **Looking around:** the bed, the map and the medals can be looked at too.

Tested in a headless browser on a Chapter III save:
- **Locked:** the door stayed locked before Croxian was spared.
- **Inside:** once he was spared, the house opened. The photograph was taken and hung, and Orion (alive, following you) came in too.
- **Looking:** the four things to look at each showed their text.
- **Leaving:** put you back on the porch.

No errors.

## Romance: a man and a woman, or someone non-binary with a man or a woman

Relationships are now only between a man and a woman, or between a non-binary person (the middle ground) and a man or a woman. There are no same-sex couples, and no couples of two non-binary people.
- **Who they're drawn to:** a man is drawn to women, or to women and non-binary people. A woman is drawn to men, or to men and non-binary people. A non-binary person is drawn to men, women, or both.
- **The cast:** a cast made from a seed keeps the same people, names and homes as before. Only who's drawn to whom, and so the couples, the friendships and the rivalries, are worked out afresh.
- **You:** the same rule applies to your own wanderer. Flirting only works with someone you could be a couple with, and who's drawn to you.
- **Older saves:** the 144 people kept from before are put right when the save loads. Same-sex partners are no longer together, and attraction follows the rule. A romance your wanderer already had with someone of the same sex becomes a friendship. How much they like you is kept; only the romance ends.

Tested in a headless browser, in three playthroughs:
- **Couples:** about 185 man-and-woman, 50 man-and-non-binary and 45 woman-and-non-binary couples in each, and none of any other kind.
- **An older save:** two men who were partners are partners no longer. Someone drawn only to men (a man) is now drawn to women and non-binary people. A male wanderer's partner who was a man is a close friend now.
- **Flirting:** a man can't romance a man, and can romance a woman who's drawn to men.

No errors.

## Carax's people come home in Chapter V

Carax's 70 Grek spend Chapter IV in Malana, as before. In Chapter V they're back in Carax: its crowd, its houses and its doors are theirs again, and Grek visitors go there once more. Malana is back to its own people.

Tested in a headless browser:

| Chapter | Carax | Malana |
| --- | --- | --- |
| III | 65 | 66 |
| IV | 0 | 131 |
| V | 65 | 66 |

The exact numbers move a little with who's away on a trip. In every chapter, only Grek were in Carax.

No errors.

## Fixes: warm homes, the right arms, and the last three cities checked

- **Homes are warm inside.** In someone's home (or Orion's) it's 21 °C, whatever the world outside, and you count as sheltered, so your suit's heat recovers. No snow or storm falls indoors. Before this, a house on Eris was −232 °C inside and drained your suit.
- **The right arms for everyone.** Residents and named people used to take their arm pose (and the alignment tint meant for the spacesuit) from *your* body, not their own. A Chompy, Erisian or other non-human would get the spacesuit's lowered arms whenever you were playing a human, and a human in a spacesuit wouldn't when you weren't. Each of them now reads their own body.
- **Checked on the ground:** the three capitals that hadn't been visited yet.

  | City | People | Out at noon | Houses |
  | --- | --- | --- | --- |
  | the Citadel el Erisconos | 103 | 58 | 50 |
  | Timpur Prime | 88 | 52 | 46 |
  | Obra-Spira | 52 | 32 | 28 |

  In each one, someone nearby wore their own face and could be talked to, a house opened with a friend's key, and leaving put you back at the door.
- **The phone in Alphinos at noon:** the crowd capped at 70 people, with 3 shared bodies loaded, 1 person in their own face and 44 doors. The crowd took 1.2 ms of each frame and the named people 0.3 ms, measured on the test machine's slow processor. That's well inside a frame. The drawing itself wasn't measured, since there's no phone graphics chip here.

No errors.

## Factions remember your wars, and pirates come for your units

From Chapter III, the named people take their side's wars personally.
- **Who's loyal to whom:**
  - **Diplomacy factions:** the Human Federation of Sol's, the Chompy Empire's, the Erisian Empire's and the Republic of Timpur's own people side with their empire (the Federation's and the Erisians' also with their Resistance, while there is one).
  - **The Grek:** those of Carax, Malana and Archiostal side with the Grek Empire, and Archiostal's with the Order of Archamus while it stands.
  - **Nobody's:** independents, the Oilkoumene and pirates sit wars out.
- **At war with their side:**
  - **Meeting them:** they start off disliking you, 22 points down from where they'd otherwise begin. Their greeting is hostile ("You're at war with the Chompy Empire, and you walk our streets?").
  - **In the street:** they jeer as you pass ("Go home, warmonger." "*spits* That's for the Chompy Empire.").
  - **Name tags** say **At war with you** in red.
  - **Asking about them:** "Tell me about yourself" starts with the war.
  - **Doors:** they won't open up ("We're at war with you. Not in my house."). Only someone close to you (a close friend, someone sweet on you, someone you're dating, or your partner) lets you in: "Quick, come in, before the neighbours see."
  - **Reporting you:** in their own city, wherever the law is on, a loyal citizen sometimes reports you to the guards ("Guards! It's the enemy of the Chompy Empire!"). That's 12 heat, at most once every 45 seconds, so a few reports bring a star. Visitors don't report you in someone else's city.
- **Once you've conquered their side** (annihilated or subjugated it) they stay resentful. They start off disliking you (12 points down), their greetings are bitter ("You took everything from the Chompy Empire. Happy now?"), and most won't open their doors to you.
- **Pirates** answer to nobody and don't care about your wars:
  - **Heckling:** they heckle you as you pass ("Nice ship. Be a shame if it went missing.").
  - **Robbery:** now and then, at most once every four minutes and only if you carry 20 units or more, one walks up and demands about 8% of your units (15 to 250). You choose:

    | Your answer | What happens |
    | --- | --- |
    | Pay | They take the units and leave you be. |
    | No | They may back off (more often if you're above level 30). Otherwise a pirate in a crowd picks a fight, and one out in the wilds picks your pocket for half and runs. |
    | Fight them | A pirate in a crowd comes at you. |

Tested in a headless browser, in Alphinos at war with the Chompy Empire:
- **Who sides with whom:** 148 Chompy loyalists turned against you (106 of them in Alphinos), and the Republic of Timpur's people didn't.
- **Meeting them:** a newly met loyalist started at −22, with the war in their greeting and in "Tell me about yourself".
- **In the street:** one up close wore "At war with you", jeered, then reported you (12 heat).
- **A pirate's demand:** paying cost 80 of 1,000 units, and fighting turned them on you.
- **A door:** shut to a stranger, and opened by a close friend.

No errors.

## Moving in, marriage, a baby, and children

Romance goes further now, past partners. Your wanderer can move in with someone, marry them, and have children together.
- **Moving in:** with someone you're dating (or more) who likes you enough (60), ask **Shall we move in together?**
  - Their house becomes your home: its door is always open, and its label says "Home · with Jun".
  - Inside there's a double bed for the two of you. **Sleep** in it and you wake at 7 am, fully healed.
  - You can only live with one person at a time.
- **Marriage:** with a partner who loves you (85) after at least three dates, ask **Will you marry me?** If they say yes, you're engaged, and they're your fiancé or fiancée.
  - Then **Let's get married**: a wedding where you stand, with confetti, "JUST MARRIED", and vows ("Wherever you fly, I'll be at home, waiting. I do.").
  - They're your husband, wife or spouse from then on, with a full heart on their name tag and on the People screen.
  - Their greetings change ("There you are, my love. Welcome home.").
  - "I want a divorce" ends it, and you move out.
- **A baby:** living together as partners or married, and loved enough (80), ask **Shall we start a family?**
  - **Who carries the baby:** whichever of you is a woman. Between a non-binary person and a man, it's the non-binary one, whether that's them or you.
  - **How long:** the baby comes 45 real minutes later. You're told when you're halfway there, and you can ask how they're feeling. When it's due, you choose its name from three.
- **Children:**
  - **Who they are:** each takes after one of you (either parent's species, your colouring or theirs) and carries their other parent's family name.
  - **Where they live:** with their other parent, and they're at home when you visit. A baby sleeps in a cradle you can look at. Older children have their own small beds and walk about the house at their size.
  - **Growing up:** they grow a year every three real hours.
  - **Talking to them:** hug them, play with them, or ask how they're doing. The answers grow up with them, from "I drawed you a picture!" to "School's fine. Everything's fine. Stop asking."
  - **At 18:** they can become one of your residents.
  - Children are family only. Nothing romantic ever involves them, they're never in a crowd, and they never take sides in a war.
- **Pause → People → Family** lists your spouse (or whoever you live with) and your children, with their ages and who they live with. Your spouse's bio says when you married, that you live together, any baby on the way, and your children.
- **Saving:** your children are kept with your wanderer, like your standing with everyone.

Tested in a headless browser, as a man in Ad-Nostra with a woman drawn to men:
- **Moving in and marrying:** you moved in (her door then read "Home · with Jun"). She said yes, so she was your fiancée, and after the wedding your wife.
- **A baby:** starting a family made her the one expecting. When it was due, the naming choice came up ("It's a boy", three names), and Hiro Kowalski was born, a baby.
- **At home:** with a seven-year-old daughter added, home opened to you. The cradle and your bed were there, and your daughter was about the house at two-thirds size, with "Your daughter" on her tag.
- **Talking to your daughter:** her menu had hug, play, how are you doing, and bye.
- **Sleeping:** you woke at 7 am.
- **Screens:** the Family tab listed all three.

No errors.

## Your own pregnancy follows the story

When your wanderer carries the baby, it comes when the story says, not after 45 minutes. You carry it if you're a woman, or between a non-binary person and a man, if you're the non-binary one. When your partner is a woman, she carries it.

| When you become pregnant | What happens |
| --- | --- |
| Chapter III, before Thomas Hawthorne falls | You're pregnant for the rest of Chapter III. The baby comes shortly after Hawthorne's defeat: "THE BABY IS COMING SOON", then the naming about a minute later. |
| Chapter IV, on the good or neutral ending (hero or villain alike) | You go into labour during the siege of Carax, soon after you land: "YOU'VE GONE INTO LABOUR". The baby is born once Lord Zark falls. |
| Chapter IV, on the bad ending | You lose the baby after Hak Chompjak speaks to you in Alphinos. If he already had when you became pregnant, it happens when you land on Carax. Either way it comes before the end. |
| Chapter V (or Chapter III after Hawthorne has fallen) | The baby comes 45 real minutes later, like anyone else's. |

- **When a chapter's years pass:** a baby still on the way when a chapter's two years go by is born in them.
- **Before it comes:** your partner talks about it as months away, not minutes.
- **After a loss:** your partner's bio remembers it gently.
- **When your partner carries:** a woman you're with, or a non-binary partner if you're a man, has the baby 45 real minutes later.
- **Naming:** you choose from three names, each shown with its family name. The family name is your partner's if he's a man, and your own otherwise. Two examples:
  - As Ada Lovelace with Callum Kowalski, the choices were "Jun Kowalski", "Chiara Kowalski" and "Bea Kowalski".
  - As John Steel with a woman, they were "Mateo Steel", "Dario Steel" and "Jonah Steel".

Tested in a headless browser, as a woman with a man (and as a man with a woman):
- **Chapter III:** the baby waited through Chapter III, then came after Hawthorne's defeat.
- **Chapter IV, good ending:** labour started at the siege, and the baby came when Zark fell.
- **Chapter IV, bad ending:** the baby was lost after Hak spoke to you, or on landing at Carax if he already had.
- **Chapter V:** 45 minutes.
- **Your partner carrying:** a woman's baby took your family name.

No errors.

## A baby on the way shows

Whoever is carrying the baby, you or your partner, now has a bump, built like Nico Brown's in Chapter II.
- **What it's made of:** a rounded bump in the material of whatever covers the belly (the spacesuit, an outfit, armour), on the front of the body. It moves with them, and its colour follows theirs.
- **Its size:** from Nico's, about a sixth of the height across, standing out past the body. On a bulky spacesuit or armour it's a little bigger and stands further out, so it still shows past the arms.
- **It grows:** small at first, full by the end of the 45 minutes. When the story decides when the baby comes (Chapter III or IV), it grows over an hour and a half and stays full; it's full during labour.
- **When it goes:** at the birth (or the loss).
- **Copies of you:** residents and people made from your body never get your bump.

Tested in a headless browser:
- **On you:** a pregnant woman wanderer in a spacesuit got the bump on her front, below the chest unit, in the suit's own white. It showed clearly side-on with the arms out of the way.
- **On your partner:** a pregnant wife got her own bump.
- **Copies:** a resident made from your body while you were pregnant had none.

No errors.

## Residents can turn to Terra Imperia
- A resident's own bio decides it. A human resident whose personality or "in their own words" says they hate xenos (aliens, non-humans, the Chompy, Grek, Erisians…, "humanity first", xenophobic) or that they love Thomas Hawthorne joins Terra Imperia from Chapter III and turns villain. Rewrite the bio and they leave. Non-human residents never join.
- While Hawthorne lives they are sworn to him. Once he falls, the first xenophobe among them (or, with none, the first to love Hawthorne) takes Terra Imperia over as the new Grand Imperarch and moves it to the free world farthest from Sol in the Milky Way. It shows on the galaxy map in Terra Imperia's teal.
- The new Grand Imperarch appoints two deputies and three pontifexes: residents who joined after them first, then cruel humans from the cast. Every later xenophobe joins them.
- If Croxian died and Orion Mascar lives, Orion is Grand Imperarch and they serve as his deputies. On the bad ending that means Orion always leads. On the neutral path, the resident takes over only once Orion is dead.
- The Grand Imperarch and their resident deputies and pontifexes get Nostrapedia files in the Terra Imperia / Catharsis section, with their own figure, their words and the council. Resident name tags read "Terra Imperia", and their bios get a Terra Imperia section.

## The Terran Empire (Chapter V)
Terra Imperia's remnants aren't a story faction in Chapter V. Led by a resident Grand Imperarch, they're a resident empire at the far edge of the Milky Way, and now they can come back for Sol.
- **The war for Sol:** now and then (about once every twenty minutes of play, whether resident empires are switched on or not) Terra Imperia declares war on Darius Ancin's Federation: a war of **Annihilation**, **Vassalisation** or **the Conquest of Sol**. It plays out like any resident empire's war on a story faction.
- **If Terra Imperia wins**, it takes Earth and becomes **THE TERRAN EMPIRE**, with its capital at the House of Commons:
  - **Annihilation:** every Federation world is theirs and the Federation is gone (any war you had with it ends).
  - **Vassalisation:** Earth is theirs and the Federation is their puppet. Ancin is President in name only and governs from a seat in exile (Mars, while it's free). Its worlds read "Human Federation of Sol · puppet of the Terran Empire".
  - **Conquest of Sol:** every Federation world in Sol is theirs. Ancin keeps what's left beyond it.
  - It can't happen while the Federation is yours (a puppet, a tributary, conquered), or while Earth is yours or another empire's.
- **The Emperor:** the Grand Imperarch creates a new title, **Emperor of the Terran Empire**, after crushing Ancin and succeeding where Hawthorne failed. Their first deputy becomes **Grand Imperarch of Terra Imperia**. Name tags and bios follow.
- **Nostrapedia:** the Terra Imperia / Catharsis tab becomes **THE TERRAN EMPIRE**. Hawthorne, Draven and Lord Zark leave it, and the Emperor, the new Grand Imperarch, the deputy and the pontifexes come in. If Ancin is their puppet, he has a file there too: he secretly prays for the downfall of the Terran Empire and vows to restore the Federation. Tama (and Orion, if he's shown) stay.
- **Fighting them:** at war with the Terran Empire, the main menu shows the Emperor in the House of Commons, to Terra Imperia's theme. If Ancin is their puppet, he kneels beside them and mutters his own lines. You face the Emperor on Earth only: in the hall by your ship ("The House of Commons"), or challenged from Diplomacy while you stand on Earth.
- **When it falls** (it loses Earth to you or anyone, its empire is destroyed, or its Emperor leaves Terra Imperia), the tab is **THE CATHARSIS** again (Hawthorne, Draven and Zark back). The ex-Emperor is Grand Imperarch once more and their replacement is a deputy again. Terra Imperia goes back to the edge of the Milky Way, and the Federation worlds it took are free: Darius Ancin restores the Federation.

Tested with a script that ran each outcome (Annihilation, Vassalisation, Conquest) from the declaration through the fall: the right worlds changed hands, the ranks, Nostrapedia files and map labels were right, and everything reverted when the empire fell. Not yet played in the browser.

## The Plazith Rim
Once the Terran Empire stands (Chapter V), it can go after Carax, at the heart of the galaxy. If it conquers Carax, its Emperor renames the Milky Way **the Plazith Rim**: just "the Plazith Rim", not "the Plazith Rim Galaxy".
- **The war for Carax:** while another resident empire holds Carax, the Terran Empire goes to war with it for Carax now and then (about once every twenty minutes of play, whether resident empires are switched on or not). It never attacks you for it: if Carax is yours, it can only ask, like any empire.
- **What counts:** Carax has to be taken in a war: the war for Carax, or any war that ends with Carax in the Terran Empire's hands. Being handed Carax doesn't count, and nor does holding it already when the Terran Empire is formed.
- **The decree:** a notice ("THE MILKY WAY IS NOW THE PLAZITH RIM") and a line in the empires log name the Emperor who renamed it.
- **Where the new name shows:** the galaxy map's title and switch button, the Xonexi–Plazith Rim Gateway (both of its systems), the system panel, the map's subtitle, notices and messages, dialogue, what residents say, the Resident empires panel, the portal and the event horizon, and the Nostrapedia. The Emperor's file gains a **Renamed** fact and a paragraph about the decree.
- **How long it lasts:** only while the Terran Empire holds Carax. If Carax is recaptured, whoever takes it (you, another resident, good or evil, or another empire), the Milky Way gets its name back at once: a notice says who recaptured it ("THE PLAZITH RIM IS THE MILKY WAY AGAIN"), and so does the empires log. The Terran Empire has to conquer Carax again to rename it again. The name also goes back if the Terran Empire falls.
- **The Emperor's file remembers:** after a recapture, it says the Milky Way was the Plazith Rim for a while, who took Carax back, and that the Emperor means to have Carax (and the name) again.

Tested in a headless browser on the Chapter V Terran Empire save:
- **The war:** with another resident empire holding Carax, the Terran Empire declared a war for Carax. It didn't declare a second one while that war ran.
- **The rename:** winning the war gave the Terran Empire Carax and renamed the galaxy everywhere listed above. The rename survived a save.
- **No rename:** another empire taking Carax left the name alone.
- **Recaptured:** another resident empire took Carax back in a war, and the galaxy was the Milky Way again everywhere, with the notice, log line and Emperor's file to match. The Terran Empire conquered it again and the name came back. Then you took Carax, and it was the Milky Way again, while the Terran Empire still stood.
- **The fall:** when the Terran Empire fell, every name went back to the Milky Way.

No errors.

## The Dranvamus Galaxy
If the Terran Empire conquers **Alt-Zerry**, the frozen world circling M31* at the heart of Andromeda, its Emperor renames the Andromeda Galaxy **the Dranvamus Galaxy**.
- **Getting there:** the Terran Empire needs a way into Andromeda: Carax, or a world it already holds there. Then, about once every twenty minutes of play (whether resident empires are switched on or not), it takes Alt-Zerry if no one holds it, or goes to war for it with the empire that does. The war is for Alt-Zerry: winning it hands Alt-Zerry over, even if it's that empire's capital. It never attacks you for it: if Alt-Zerry is yours, it leaves it alone.
- **The decree:** a notice ("THE ANDROMEDA GALAXY IS NOW THE DRANVAMUS GALAXY") and a line in the empires log, naming the Emperor.
- **Where the new name shows:** everywhere Andromeda's name shows: the galaxy map's title, hint, switch button and system panel, the event horizon of Sagittarius A* and its messages, notices and messages, dialogue, what residents say, the Resident empires panel and the Nostrapedia. The Emperor's file gains a fact and a paragraph about the decree.
- **How long it lasts:** only while the Terran Empire holds Alt-Zerry. If anyone recaptures it (you, another resident, good or evil, or another empire), it's the Andromeda Galaxy again at once, with a notice and a log line saying who took it, and the Emperor's file remembers the lost name. Conquering Alt-Zerry again renames it again. It also goes back if the Terran Empire falls.
- **The two names are separate:** the Milky Way follows Carax and Andromeda follows Alt-Zerry, so either, both or neither can be renamed.

Tested in a headless browser on the Chapter V Terran Empire save:
- **No way in:** without Carax, the Terran Empire didn't reach for Alt-Zerry.
- **Unclaimed:** with Carax, it took the unclaimed Alt-Zerry, and Andromeda became the Dranvamus Galaxy everywhere listed above.
- **Recaptured:** another resident empire took Alt-Zerry back in a war, and the name went back.
- **War:** the Terran Empire went to war for Alt-Zerry, won, and renamed the galaxy again.
- **You:** you took Alt-Zerry, the name went back, and the Terran Empire didn't attack you for it.
- **Fall:** when the Terran Empire fell, the name went back.
- **Old log lines:** a log line saying the galaxy is "Andromeda again" kept saying so after the galaxy was renamed again.
- **Plazith Rim:** the Plazith Rim still worked alongside it.

No errors from the feature. The one error during the test came from the test itself: it jumped the ship to M31* without loading that system.

## Who holds the worlds round the black holes
The black holes at the hearts of the other galaxies (M31* in Andromeda, LMC*, SMC*, Triangulum, Chimaera and Cyrannus) each have two worlds, and their system panel said "no one has ever claimed them", even once someone had. Now it says how things stand:
- **Never held:** unchanged ("Two worlds circle it, and no one has ever claimed them.").
- **Held:** it names who holds each world, for example "Two worlds circle it, far out: Alt-Zerry, held by the Terran Empire; and Alt-Zerry II, a gas giant no one can land on." A world of yours reads "which is yours".
- **Lost again:** "…and no one holds them now." The save remembers which of these systems have ever had a world held.

Tested in a headless browser: M31* before and after the Terran Empire took Alt-Zerry, and after it lost it again; LMC* with Nubecula as your colony; and Cyrannus, never touched. No errors.

## Longer names
Wanderers and residents can have names of up to **28 characters** (it was 14), spaces included. The new limit applies when you create a wanderer, edit one, or edit a resident. Names already in your saves stay as they are; edit them to make them longer.
- **Allowed characters:** unchanged (A–Z, 0–9, spaces, full stops and hyphens).
- **Main menu:** a long name beside Wanderers wraps onto another line instead of widening the menu on small phones.
- **Cantina brawls:** a long name wraps inside its own half of the fight bar.

## Lip sync in every cutscene
Everyone who speaks on screen in a cutscene now moves their mouth, with a mouth made for their own model.
- **Why some had none:** cutscene voices never reached the code that moves the lips, Malia's and Nico's mouth parts were looked up under the wrong names, and many scenes and models had no lip sync at all.
- **In time with the voice:** each clip is analysed once, the first time it plays, for how loud it is and whether the sound is wide or round. The mouth opens on the words and shuts in the pauses. Lines without a voice clip move with the letters of the subtitle.
- **Made for each character:**
  - **Faces** (humans, Chompy, Erisians, Grek, Taredesibans and most of the cast): the lips part and the chin drops, with teeth and a tongue inside. Beards and cheeks stay in place.
  - **Models with a jaw joint:** the jaw itself moves.
  - **Dragons and beaked characters:** the snout or beak opens.
  - **Helmets and masks** (Croxian, Archamus hooded and the like): no mouth is drawn. The vents or lights pulse with the voice.
- **Who it covers:** the nightmares, the falls and deaths, the visions and dreams, the London flashback, the cantina arrest, the trial, every ending, and people you talk to in the world who use the same models.
- **Off camera:** voices with nobody in shot (radio calls, "A VOICE IN THE DARK", your own first-person lines) have no lips to move.

Tested in a headless browser: more than 30 scenes played through, logging whether the speaker's mouth moved on each line. Every speaker in shot moved. About 40 models were checked with the mouth shut, half open and wide open. With the real sound engine, the mouth followed the voice's loudness closely, at about 0.04 ms a frame. Not tested: touch controls, Ultra graphics, the ice-pier meeting with James, the pod landing, and most in-world conversations.

## A journal of your own
Your wanderer carries a paper notebook now. Make pages and type whatever you like: notes, plans, a diary, a story.
- **Opening it:** press **J** on foot, aboard your ship or in space, or choose **Journal** in the pause menu (the way in on phones). The game pauses while you write, and none of its keys do anything but type. Esc closes it. J keeps its other jobs: punching in a brawl, and sending the leaders forward when they're with you.
- **Pages:** each has a title and up to 20,000 characters, and there's room for 500. **New page** adds one at the end, the arrows turn them, and the list on the left goes straight to any page. **Tear out** removes one, and asks once more first.
- **The year:** every page is stamped with the year it was started, and the chapter and place you were in. It's **2125 AD** from the Prologue to early Chapter IV, and **2127 AD** after the two years, through Chapter V. Old pages keep their date.
- **One each:** every wanderer has a journal of their own.
- **Saving:** the journal is kept when you save the game, like everything else, and it's in exported saves. It says **Not saved yet** until you do, with a **Save game** button beside it.
- **On phones:** one page at a time, with **Pages** for the list, and the page shrinks to sit above the keyboard.

Tested in a headless browser: writing, new pages, tearing out, both years, saving, loading, two wanderers, editing a wanderer, opening it on foot and in space, and phone sizes both ways up. No errors. Not tested on a real phone with its own keyboard.

## A camera, sketches, and residents' diaries
**The camera.** Press **O** on foot, aboard or in space (or Pause → **Camera**). The world stands still, the HUD goes, and you frame a shot.
- **Framing:** drag to look, WASD to move, E and Q for up and down, and the wheel to zoom. On phones, drag with one finger, move and pinch with two, or use the pad. The lens stays within a short distance of you (further in space).
- **Face me** turns the lens round for a selfie (**Face the ship** in space), and **Hide me** takes you out of the shot.
- **Photos** go in your journal. **Put it on a page** gives the last one a page of its own; the rest wait under **Photo** in the journal until you stick them somewhere. Each can have a caption, and **Save picture** downloads it.
- **Room:** up to 120 photos for each wanderer. They're small (20 to 50 KB each in testing), and they're in your save and in exported saves.

**Sketches.** **Sketch** in the journal opens a drawing pad: six colours, three line widths, a rubber, undo and clear, with a mouse, finger or pen. It goes on the page when you're done, and you can open it later and keep drawing.

**Residents' diaries.** Every resident keeps a diary, written from what really happens to them: founding an empire, wars won and lost, houses, roommates, guilds, lairs, fights, arrests and deaths, and meeting you. On quiet days they write about other things. Each writes in their own voice, from their personality and alignment.
- **Asking:** talk to a resident on foot and choose **Can I read your diary?** They'll say yes once they trust you. Talking to them, trading with them and sharing a guild all help. Kind, cheerful, charming and loyal residents open up sooner; shy, proud and grumpy ones, and villains, later. War with their empire sets you back.
- **Sneaking a look:** they might catch you at once, and every page you turn is another risk. If they do, they trust you less, they write about it, and they keep the diary on them for ten minutes. You can apologise, flatter them, or make it worse.
- **Wanderers you sent into the world:** the journal you wrote as them is at the front of their diary, photos and sketches included. You can read it, but not change it.
- **Residents you already have** start with what's on record: the day they set out, and their empire, guild, house and roommates.

Tested in a headless browser: photos on foot and in space, on Low and High; selfies, hiding, captions, throwing photos away, saving and loading; drawing, rubbing out, undo and editing a sketch later; diaries from real wars, deaths, guilds and lair runs, asking, sneaking, getting caught and apologising; and phone sizes both ways up. The journal's own tests still pass. No errors. Not tested on a real phone, on Ultra, aboard your ship, or inside a lair.

## Throne rooms you can walk into
**The Bastion of Carax, white and gold.** In Chapter III the Bastion is white stone with gold trim, gold braziers and a gold spire light, until the Catharsis takes it (then it's black and red, as in Chapters IV and V). Climb to the top floor and the doors open on **Am-Grek's throne room**. He receives you in front of his throne. He's there in Chapter III only.

**Every seat of power has an interior.** Walk up to the gate at the front of each capital (press E / tap ENTER):
- **Alphinos, Aridaxx:** Hak Chompjak. In Chapter III he's at Karribassa and in Chapter IV on the palace steps, as the story needs, so the hall is empty then.
- **The Citadel el Erisconos, Eris:** Vishara before the coup and after the restoration; Alexia while she rules.
- **Archiostal:** Archamus and Am-Grek in Chapter V (and Am-Grek in Chapter IV after the two years). In Chapters III and IV Archamus stays out in the gardens, where you fight him.
- **Timpur, Timpur Prime:** a new capital city, with **Timpur IV** on his throne. Ask him about his history: the Taredesiban Empire, its fall, the Confederation and the Republic.
- **The House of Commons, New London:** from Chapter III the Parliament door opens on the chamber, with its green benches. **Darius Ancin** sits there in Chapter V. Chapter II's trial is unchanged.

**Talking to them.** Their lines are written, not voiced. The first time each chapter they greet you by how things stand (allies, at war, conquered), then: **Ask anything…** (type a question and they answer from what they know: themselves, their people, the war, the other leaders, the places you name), **Is there anything I can do for you?** (their side quests), their own story, and farewell. Anyone dead, defeated or driven out isn't there.

**Side quests move inside.** In Chapter V the leaders with a hall (Hak, Vishara, Archamus, Am-Grek, Timpur IV and Darius) give and take their quests there, not on the street. Quests from Darius are handed in on Earth.

Tested in a headless browser with a Chapter III save (the white Bastion, the climb, Am-Grek, questions, leaving back to the top floor) and a Chapter V save (every gate, every leader, their quests, Timpur IV's history, and the Commons). No errors. Not tested on a real phone or in Chapter IV.

## Challenging a leader in their throne room
At war with a leader who has a throne room, under any casus belli (Annihilation, Subjugation, Vassalisation, Tribute or Restoration), you challenge them there. The hall by your ship with the gold beacon is gone for them; landing tells you where they are instead.
- **Who and where:** Hak in Alphinos; Vishara, or Alexia while she rules, in the Citadel el Erisconos; Timpur IV in Timpur; Archamus in Archiostal at war with the Order; Am-Grek at the top of the white Bastion in Chapter III, and in Archiostal after that, with Archamus stepping in when he falls; Darius Ancin in the House of Commons when the Federation's capital is Earth and New London is open to you.
- **They wait for you:** while you're at war they sit in their hall whatever the story says (Hak isn't away at Karribassa, Archamus isn't in the gardens).
- **The challenge:** talk to them and choose **Challenge … · win the war**, which names the casus belli, then confirm. The fight is in their own throne room, in its own colours, with the same carpet, pillars, braziers, banners and throne, at full size for a fight. Walk up the carpet and they come down to meet you.
- **After:** through the doors and you're back in the throne room. If you won, whoever is still in charge is there. Withdraw through the doors partway and you can challenge them again. A save made mid-fight puts you outside the city gate (outside the Bastion's door for Am-Grek).
- Zark, Hawthorne, resident rulers, the Terran Emperor and companions you put on a throne still fight you in their halls as before.

Tested in a headless browser: Hak (Subjugation), Vishara (Tribute, then withdrawing and challenging again), Am-Grek and Archamus in Archiostal, Timpur IV, and Am-Grek in the white Bastion in Chapter III (Vassalisation), through the menu, the fight, the win and back into the hall. No errors. Not tested: Alexia, Darius in the Commons, Restoration and Annihilation wars, or a real phone.

## Difficulty
Six difficulties, one per wanderer. Saves from before this count as **Normal**.

| | Enemies' damage | Your damage | Storms, heat and cold (Hell = as before) | Out of air | XP |
|---|---|---|---|---|---|
| **Narrative** | ÷ 3 | × 2.5 | × 0.08 (five times gentler than Normal) | ÷ 5 | × 2 |
| **Easy** | ÷ 2 | × 1.25 | × 0.13 (three times gentler than Normal) | ÷ 3 | × 1.25 |
| **Normal** | × 1 | × 1 | × 0.4 | × 1 | × 1 |
| **Hard** | × 1.25 | × 1 | × 0.6 | × 1 | × 0.85 |
| **Brutal** | × 1.75 | × 1 | × 0.8 | × 1 | × 0.35 |
| **Hell** | × 2.5 | × 1 | × 1 | × 1 | × 0.5 |

- **Changing it:** pause → Options → Difficulty, or main menu → Settings → Difficulty. It takes effect at once, belongs to the wanderer you're playing, and is kept when you save.
- **Starting difficulty:** pick it in the character creator (Identity), or set what new wanderers begin on in Settings → Starting difficulty.
- **Enemies' damage** covers wildlife, bosses, guards, brawls, the creatures aboard your ship and ships in space, against you, your companions and your ship. **Your damage** is your own blows, rifles and ship's guns, not your companions'.
- **Weather** covers how fast storms, heat and cold drain your hazard protection, the burning or freezing after that, the singularity storm's radiation and falling debris, and Antarctica's super blizzard (about 90 seconds in the open on Hell, nearly four minutes on Normal).
- **Not affected:** custom adventures, which have a difficulty of their own.
- **Fixed on the way:** taking damage from running out of air no longer breaks your movement speed.
- The numbers are all in one table, `DIFFS`, near the top of the game's script.

Tested in a headless browser: every difficulty's storm times on Vey, Carax, Nadir and in the blizzard (Hell matches the old game exactly), damage both ways, ship damage and XP; choosing it in the creator, Settings and Options; editing, saving and reloading; old saves loading as Normal; and phone sizes both ways up. No errors. Not tested: a full fight or a whole chapter played through on each difficulty, or a real phone.

## Export a wanderer as a .glb
**Wanderers → Export GLB** downloads the active wanderer's 3D model as one file (`nostravector-<name>.glb`) for Blender, Unity, Godot or any other 3D program. Tap a resident on the Wanderers screen for the same button at the bottom of their bio.

- **As they look now:** species, face, hair, beard, outfit, colours, visor and how far your alignment has darkened them. Uplifted species, Pontifexes and Sisters export too.
- **Ready to use:** in metres, feet on the ground, in the model's rest pose. A wanderer's limbs turn on parts named `RightArm`, `LeftArm`, `RightLeg` and `LeftLeg`. There is no skeleton or animation in the file, because the game moves the limbs in code.
- **Not in the file:** armour and weapons you've equipped, and what only the game can draw (the edge-light, fine surface relief, auras).
- **Internet:** the exporter is part of Three.js and loads from the same CDN the first time you use it.
- **Fixed on the way:** on short desktop windows the Wanderers screen ran off the bottom, with Back out of reach. The list now shrinks to fit.
- The code is one section of the game's script, "export a wanderer", after the Wanderers screen.

Tested in a headless browser by clicking the buttons: all six species, every outfit, the residents and uplifted species in two saves, a Pontifex and a Sister, on the ordinary and the villain menu; with the exporter unreachable, then trying again; and phone sizes both ways up. The files pass the Khronos glTF validator with no errors. Not tested: a real phone, itch.io, residents made Taredesiban with the old button, or importing into Blender, Unity or Godot.

## Ad-Nostra is at Cape Town
Ad-Nostra has moved from Kenya's coast to **Cape Town, South Africa** (33.92°S, 18.45°E). Orion's house and Nico's farmhouse moved with it and sit just inland, to the east.

- **On the globe:** all three are marked at Cape Town, on dry land, with the Atlantic to the west as it is in the town itself. The map's coordinates in Ad-Nostra match.
- **In the text:** the helm, notices, quest text, Nostrapedia and the map in Orion's house say Cape Town instead of East Africa.
- **Not changed:** the town, its people, the savanna and its wildlife.
