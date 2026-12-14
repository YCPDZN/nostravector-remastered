# The good ending, as a villain lives it · voice script

Plays when you reach the good ending with a villain alignment (−34 or lower). Preview: `?ending=goodvillain`.

**Cutscene: `data/c4eGoodVillainVoices.js` (CH4GOODENDINGEVIL1–17, in this order)**

1. Archamus: Wanderer. Stand down. He is beaten. He answers to the worlds he burned, not to your blade.
2. Lord Zark: Look at its eyes, Archamus. You did not bring a champion into my hall. You brought my replacement.
3. Darius Ancin: Guards! Seal the doors! Wanderer, drop the sword. That is an order!
4. Lord Zark: Go on, then. Do what I would have done. The dark will remember you kindly.
5. Lord Zark (run through): Heir… at last…
6. Vishara Erisconos: The lights… where did they go? I can't see them. Darius? Darius, answer me!
7. Am-Grek: Archamus, guide me! Archamus… why won't you answer me?!
8. Timpur IV: No, no, no! Timpur never wronged you! We came here at your side! We came—
9. Darius Ancin: A hundred years running from one monster… and I walked another one right into the room.
10. Archamus: I pulled you out of the ice. I set you on this road. Is this… what I made?
11. Archamus (dying): The light… does not… go out…
12. Hak Chompjak V: Archamus. Darius. Vishara. All of them, in the time it takes to breathe.
13. Hak Chompjak V: Look at you. Standing in their blood like it's nothing. Like it's warm water. You're sick. Do you hear me? You are sick.
14. Hak Chompjak V: They fought for you. Darius put his name to yours in front of the whole Federation. Vishara sang for you on the way here. Archamus pulled you out of the ice with his own light. And you cut them down like animals.
15. Hak Chompjak V: I told you it wasn't time. I should have told you it was never time. I should have left you in the snow to freeze.
16. Hak Chompjak V: Zark at least had the decency to call himself a monster. You let us call you a hero. You let us hope. That's what makes you disgusting.
17. Hak Chompjak V: Come on, then. I'm the last one standing on this floor, and I won't go down on my knees like he did.

**Then a box, your reply:** "You of ALL PEOPLE should keep your mouth shut, SEVIRRUS."

**The boss fight: `data/c4eGoodVillainHakVoices.js` (recorded as CH4HAKFINALBOSSFIGHT1–12, the 12 lines below in order; music: Terra Imperium)**

18. Hak (half health): Is that all? Zark hit harder, and Zark is dead.
19. Hak (near the end): For Aridaxx! For every one of them!
20. Hak (defeated): Then it's yours. All of it. Gods help whoever's left to live in it.
21. Hak (his answer to "SEVIRRUS", as the fight starts): Sevirrus. Yes. I was him. I killed my own father, and I spent fifty years learning what that costs. You learned nothing in one night.
22. Hak (taunt): I spent twenty-six years in a cell for what I did. You won't live long enough to see one.
23. Hak (taunt): Every one of them would have died for you. You didn't even let them.
24. Hak (taunt): Archamus saw something in you. I'll cut out whatever it was and bury it with him.
25. Hak (taunt): You fight like Zark taught you. He taught me too. It took me fifty years to unlearn it.
26. Hak (taunt): My father begged me, at the end. I still hear him. If you live, you'll hear all of them. Every night.
27. Hak (taunt): Vishara sang their names all the way here. Now someone will have to sing hers.
28. Hak (taunt): Stay down! Stay down, you sick animal!
29. Hak (taunt): Aridaxx will know what you did tonight. Every world will know.

The taunts come one at a time, every 12–17 seconds while you fight, in this order.

Line 20 no longer plays when he's beaten the first time: he goes down on one knee and becomes Hak Chompjak, Prince of Zark (the second phase; script in `assets/audio/hak_prince_of_zark/VOICE_SCRIPT.md`).

Test the fight on its own: `?hakchompjakbossfightevilgoodending`. Straight to the second phase: `?hakprinceofzark`.

---

## The other five species (not recorded yet: these play as subtitles only)

The last leader left standing depends on the species you play: a Chompy faces Hak (everything above), a Human Darius Ancin, an Oilkoumene Archamus, a Taredesiban Timpur IV, an Erisian Vishara Erisconos and a Grek Am-Grek. Everyone else dies in the dark. Archamus always dies last when he's one of them, and Hak dies among the others (after Timpur IV, before Darius) when he isn't the last.

Preview a species' version: `?ending=goodvillain&gvsp=human` (or `chompy`, `oilkoumene`, `taredesiban`, `erisian`, `grek`). Its fight on its own: `?hakchompjakbossfightevilgoodending&gvsp=human`.

Lines 1–11 above are reused wherever the same person says the same thing. When Hak dies in the dark, he gets a new line:

- Hak Chompjak V (in the dark, before he dies): I know that sound. Sevirrus hunted like this, in the dark, one throat at a time. I MADE that sound once. Who taught you to—

### Human: Darius Ancin

**When the lights come back (in place of lines 12–17):**

1. Darius Ancin: Vishara. Hak. Am-Grek. Timpur. Archamus. I read every one of their names to the Commons when I asked them for this alliance. Every one.
2. Darius Ancin: Look at me. No. LOOK at me. You don't get to stare at the floor. Not after what you put on it.
3. Darius Ancin: You never did find out how you ended up on the ice, did you? I'll tell you. It was me. My order, my signature, my plane. I had you left at the bottom of the world.
4. Darius Ancin: I needed someone who would never break before Earth did. Someone Hawthorne couldn't buy and Terra Imperia couldn't trace. So I put you in the snow and told myself the cold would make you strong.
5. Darius Ancin: Then I stood in the House of Commons and tried you for treason, and you looked at me like a stranger, and I let you. I told myself I was protecting you.
6. Darius Ancin: I made you, wanderer. I left you in the ice, and the ice gave me back THIS. So I'll be the one to finish it.

**Your reply, in a box:** “You put me on the ice, ANCIN. Don't act surprised by what walked off it.”

**The fight (no second phase; music: Terra Imperium):**

1. Darius Ancin (the answer to your reply, as the fight starts): Surprised? No. I knew exactly what I was making. I just thought I'd be the one holding the leash.
2. Darius Ancin (half health): Federation! To me! …There's no one left to come, is there.
3. Darius Ancin (near the end): FOR EARTH! FOR EVERY ONE OF THEM!
4. Darius Ancin (defeated): I put you on the ice… God forgive me… I put you on the ice…
5. Darius Ancin (taunt): The Exploration Division had one name on its list. Yours. I signed it myself.
6. Darius Ancin (taunt): I sent you to the bottom of the world because I thought nothing down there could break you. I never once asked what you would break.
7. Darius Ancin (taunt): Hawthorne wanted you. Terra Imperia wanted you. So I hid you in the one place nobody ever looks.
8. Darius Ancin (taunt): I put my name to yours in front of the whole Federation. I'm taking it back.
9. Darius Ancin (taunt): You were meant to be humanity's answer. You're just another war we'll spend thirty years rebuilding from.
10. Darius Ancin (taunt): Vishara trusted you because I did. I killed her the day I signed your orders.
11. Darius Ancin (taunt): Stay down! That is an ORDER!
12. Darius Ancin (taunt): Earth will hear about tonight. I'll crawl there and tell them myself if I have to.

### Oilkoumene: Archamus

**When the lights come back (in place of lines 12–17):**

1. Archamus: Five crowns. Five peoples. Five lights I swore to keep burning. And you put them out in the time it takes a star to blink.
2. Archamus: I knew what you were the night I found you. An Oilkoumene, alone, five galaxies from Cyrannus, half frozen in the ice of a world that had never seen your kind.
3. Archamus: Zark's sons wear your people's bodies. I have watched the Oilkoumene become his weapons since before this galaxy had a name, and I told myself you would be the one who did not.
4. Archamus: So I carried you to Archiostal and let you sleep among my Grek, and I prayed. I, who am prayed to. I prayed that the dark in your blood would sleep with you.
5. Archamus: It did not sleep. It waited. Just as he taught it to.
6. Archamus: I will not ask you to kneel. I have asked enough of you. Come, child of Cyrannus. Let the light finish what it should have finished on the ice.

**Your reply, in a box:** “Your light, ARCHAMUS? Look around you. It's already gone out.”

**The fight (no second phase; music: Terra Imperium):**

1. Archamus (the answer to your reply, as the fight starts): I have heard prayers from every world in this galaxy. Not one of them ever asked me to stop someone like you. They never imagined they would need to.
2. Archamus (half health): You fight like his sons. You even wear their faces.
3. Archamus (near the end): I AM THE PRIME GOOD. I DO NOT GO OUT.
4. Archamus (defeated): The light… does not… go out… It only… changes hands…
5. Archamus (taunt): Tyrotaronus kept the scales level for an age. You tipped them in a single night.
6. Archamus (taunt): I watched Obra-Spira fall. I did not weep for it then. I weep for it now, because it made you.
7. Archamus (taunt): Every Grek on Archiostal sang over you while you slept. Every one of them.
8. Archamus (taunt): Zark called you his heir. Do not let him be right about one more thing.
9. Archamus (taunt): Your people ruled a galaxy once, and lost it to their own pride. You are losing yours faster.
10. Archamus (taunt): Vishara sang for you. Am-Grek prayed for you. Hak trusted you. I see all of them on your blade.
11. Archamus (taunt): Kneel! Kneel, child, and let it end!
12. Archamus (taunt): My nephew will carry my light when I fall. And he will never forget your name.

### Taredesiban: Timpur IV

**When the lights come back (in place of lines 12–17):**

1. Timpur IV: Archamus. Hak. Darius. Vishara. Am-Grek. All of them, and the one still standing is me. The smallest crown in the room.
2. Timpur IV: When the senate asked why Timpur should cross the whole galaxy for this war, do you know what I told them? One of ours is already there. We will be fighting beside our own.
3. Timpur IV: A child of Timpur. Born on Timpur Prime, at the very edge of everything. One of the few of us ever to reach Sol, and the whole Republic was proud of you.
4. Timpur IV: Taredesiba I called on the light at the edge of the dark, and it answered him. Twelve billion years we have told our children that story. You just cut the light's throat in front of me.
5. Timpur IV: I wear a king's crown and answer to a senate. I told you once that power can be held lightly. You have never held anything lightly in your life.
6. Timpur IV: The Republic will vote on many things after tonight. Your name will not be one of them. Come, then. Let us see which of us the edge of the galaxy remembers.

**Your reply, in a box:** “You answer to a senate, TIMPUR. Who do you think they'll answer to tomorrow?”

**The fight (no second phase; music: Terra Imperium):**

1. Timpur IV (the answer to your reply, as the fight starts): To no one. There will be no senate tomorrow if you leave this room. So you will not leave it.
2. Timpur IV (half health): Taredesiba I was thrown on his back too. Then the light came.
3. Timpur IV (near the end): FOR THE REPUBLIC! FOR TAREDESIBA!
4. Timpur IV (defeated): Archamus… I called… and no one… answered…
5. Timpur IV (taunt): I told you never to let anyone pull your strings. I never thought you would cut everyone else's.
6. Timpur IV (taunt): Our smiths engrave every plate of our armour by hand. I will see yours melted down.
7. Timpur IV (taunt): Timpur sits at the edge of every map. No one ever looked our way. You should have kept not looking.
8. Timpur IV (taunt): Obsidnia offered Taredesiba I the same thing Zark offered you. He said no.
9. Timpur IV (taunt): The senate will remember you as a warning, and nothing more.
10. Timpur IV (taunt): Archamus answered Taredesiba at the edge of the dark. I am at the edge now. ANSWER ME!
11. Timpur IV (taunt): Stay down! A child of Timpur kneels when they are beaten!
12. Timpur IV (taunt): Twelve billion years of kings, and not one of them ever had to fight one of their own.

### Erisian: Vishara Erisconos

**When the lights come back (in place of lines 12–17):**

1. Vishara Erisconos: Darius? Darius, answer me… No. He won't, will he. None of them will.
2. Vishara Erisconos: I sang their names on the way here. Every world Zark burned. I thought that was the longest song I would ever have to sing.
3. Vishara Erisconos: A child of Eris. I felt you in the cold the night you fell on Earth's ice. I spoke to you there. An Erisian gives their loyalty once, I told you, and keeps it for life.
4. Vishara Erisconos: My sister took my throne, and I forgave her. She sold Eris to Hawthorne, and I forgave her. I have forgiven everything, for a billion years.
5. Vishara Erisconos: Not this. The cold remembers everyone who crossed it, and it will remember you as the one who broke the word of Eris.
6. Vishara Erisconos: Come, then. I have one more name to add to the song, and I would rather sing it over you than over them.

**Your reply, in a box:** “Save your song, MATRIARCH. There's no one left to hear it.”

**The fight (no second phase; music: Terra Imperium):**

1. Vishara Erisconos (the answer to your reply, as the fight starts): Then I will sing it to the cold. The cold has always listened. It is listening to you now.
2. Vishara Erisconos (half health): A billion years I have kept Eris. I will not lose it to you.
3. Vishara Erisconos (near the end): ERIS ENDURES! ERIS REMEMBERS!
4. Vishara Erisconos (defeated): Darius… I can see the lights again… Darius…
5. Vishara Erisconos (taunt): I spoke to you in the cold. I warned you not to mistake kindness for loyalty. I should have warned them about you.
6. Vishara Erisconos (taunt): Alexia stole my throne and I forgave her. Beside you she looks like a saint.
7. Vishara Erisconos (taunt): The daughters of Eris will sing of tonight. Not your name. Only what you did.
8. Vishara Erisconos (taunt): Our guardians bring Earth silence. You brought it into this room.
9. Vishara Erisconos (taunt): An Erisian gives their loyalty once. You gave yours to him.
10. Vishara Erisconos (taunt): Darius held my hand on the stairs. He was afraid. He came anyway.
11. Vishara Erisconos (taunt): Stay down! Stay in the cold where you belong!
12. Vishara Erisconos (taunt): Eris will never kneel to you. Not while one of us remembers the song.

### Grek: Am-Grek

**When the lights come back (in place of lines 12–17):**

1. Am-Grek: Archamus guided us to this floor, to this hour. I said I had never been so certain of anything. I was certain. Archamus help me, I was certain.
2. Am-Grek: There he lies. The Prime Good, face down in the blood of five crowns. And you stand in it, child of Archiostal.
3. Am-Grek: You grew up in our gardens. You walked the Sanctum Ring. You sought his guidance before every journey, as we all do. I watched you do it.
4. Am-Grek: Grekitan held the gardens against Lord Zark himself, so that the dark would never walk Archiostal. I am his blood. I am its warden. And the dark walked in wearing one of our faces.
5. Am-Grek: I called his name in the dark, and he answered me with his last breath. The light does not go out, he said. Look around you. It has.
6. Am-Grek: No more guidance. No more prophecy. A Grek and a blade, as it was before Archamus ever found us. Come.

**Your reply, in a box:** “Go on, AM-GREK. Pray. See who answers this time.”

**The fight (no second phase; music: Terra Imperium):**

1. Am-Grek (the answer to your reply, as the fight starts): No one. So I will answer for him.
2. Am-Grek (half health): Grek! The faithful stand with me! …The faithful are dead. Then I stand alone.
3. Am-Grek (near the end): BY ARCHAMUS'S WILL! BY GREKITAN'S BLOOD!
4. Am-Grek (defeated): Forgive me… Prime Good… I could not… keep the garden…
5. Am-Grek (taunt): The gardens will grow over this hall one day. Nothing will ever grow over you.
6. Am-Grek (taunt): Seek guidance before you seek answers, he taught us. You never sought anything but blood.
7. Am-Grek (taunt): Archiostal raised you. Archiostal will bury you.
8. Am-Grek (taunt): Grekitan held the gardens so the dark could never reach us. You carried it in through the front door.
9. Am-Grek (taunt): Every Grek tends the garden. You are the rot in it.
10. Am-Grek (taunt): He walked beside you, never upon you. You walked upon all of us.
11. Am-Grek (taunt): Stay down, rot! Stay DOWN!
12. Am-Grek (taunt): The Spire of Archamus goes dark tonight. I will make sure you watch it go.
