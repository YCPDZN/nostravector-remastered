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

## The other five species

**Recorded:** Darius Ancin (all 42 lines, `ANCIN1–42.mp3` in this folder, numbered top to bottom through his section below, in `data/c4eGoodVillainDariusVoices.js`) Archamus (all 21 lines, `ARCHAMUS1–21.mp3`, in `data/c4eGoodVillainArchamusVoices.js`), Timpur IV (all 21 lines, `TIMPUR1–21.mp3`, in `data/c4eGoodVillainTimpurVoices.js`), Vishara Erisconos (all 21 lines, `VISHARA1–21.mp3`, in `data/c4eGoodVillainVisharaVoices.js`), Am-Grek (all 21 lines, `AMGREK1–21.mp3`, in `data/c4eGoodVillainAmGrekVoices.js`), and Hak's line in the dark (`CH4HAKDIES.mp3`, the 18th clip of `data/c4eGoodVillainVoices.js`).
**Every line of the villain's good ending is now recorded.** If you record one, number their lines the same way, from 1 at the top of their section to the bottom.

Those four were cut down to 21 lines each: 3 when the lights come back, 5 in the first fight (answer, half health, near the end, 2 taunts), 5 in the second-phase cutscene, 5 in the second fight (second stage, third stage, big attack, enraged, defeated: no lines when their guard drops or when you go down) and 3 second-fight taunts.

The last leader left standing depends on the species you play: a Chompy faces Hak (everything above), a Human Darius Ancin, an Oilkoumene Archamus, a Taredesiban Timpur IV, an Erisian Vishara Erisconos and a Grek Am-Grek. Everyone else dies in the dark. Archamus always dies last when he's one of them, and Hak dies among the others (after Timpur IV, before Darius) when he isn't the last.

Like Hak, none of them falls the first time. Beat them once and they go down on one knee, a cutscene plays in the throne room, and they come back as a second-phase superboss (lv 150, 1,125,000 HP, three stages and an enrage, to the Final Boss theme), each in their own way.

Preview a species' version: `?ending=goodvillain&gvsp=human` (or `chompy`, `oilkoumene`, `taredesiban`, `erisian`, `grek`). Its first fight on its own: `?hakchompjakbossfightevilgoodending&gvsp=human`. Straight to its second phase: `?hakprinceofzark&gvsp=human`.

Lines 1–11 above are reused wherever the same person says the same thing. When Hak dies in the dark, he gets a new line:

- Hak Chompjak V (in the dark, before he dies; recorded as `CH4HAKDIES.mp3`): I know that sound. Sevirrus hunted like this, in the dark, one throat at a time. I MADE that sound once. Who taught you to—

### Human: Darius Ancin (recorded: ANCIN1–42)

ANCIN1–6 when the lights come back, 7–17 the first fight, 18–27 the second-phase cutscene, 28–34 the second fight's lines, 35–42 its taunts.

**When the lights come back (in place of lines 12–17):**

1. Darius Ancin: Vishara. Hak. Am-Grek. Timpur. Archamus. I read every one of their names to the Commons when I asked them for this alliance. Every one.
2. Darius Ancin: Look at me. No. LOOK at me. You don't get to stare at the floor. Not after what you put on it.
3. Darius Ancin: You never did find out how you ended up on the ice, did you? I'll tell you. It was me. My order, my signature, my plane. I had you left at the bottom of the world.
4. Darius Ancin: I needed someone who would never break before Earth did. Someone Hawthorne couldn't buy and Terra Imperia couldn't trace. So I put you in the snow and told myself the cold would make you strong.
5. Darius Ancin: Then I stood in the House of Commons and tried you for treason, and you looked at me like a stranger, and I let you. I told myself I was protecting you.
6. Darius Ancin: I made you, wanderer. I left you in the ice, and the ice gave me back THIS. So I'll be the one to finish it.

**Your reply, in a box:** “You put me on the ice, ANCIN. Don't act surprised by what walked off it.”

**The first fight (music: Terra Imperium):**

1. Darius Ancin (the answer to your reply, as the fight starts): Surprised? No. I knew exactly what I was making. I just thought I'd be the one holding the leash.
2. Darius Ancin (half health): Federation! To me! …There's no one left to come, is there.
3. Darius Ancin (near the end): FOR EARTH! FOR EVERY ONE OF THEM!
4. Darius Ancin (taunt): The Exploration Division had one name on its list. Yours. I signed it myself.
5. Darius Ancin (taunt): I sent you to the bottom of the world because I thought nothing down there could break you. I never once asked what you would break.
6. Darius Ancin (taunt): Hawthorne wanted you. Terra Imperia wanted you. So I hid you in the one place nobody ever looks.
7. Darius Ancin (taunt): I put my name to yours in front of the whole Federation. I'm taking it back.
8. Darius Ancin (taunt): You were meant to be humanity's answer. You're just another war we'll spend thirty years rebuilding from.
9. Darius Ancin (taunt): Vishara trusted you because I did. I killed her the day I signed your orders.
10. Darius Ancin (taunt): Stay down! That is an ORDER!
11. Darius Ancin (taunt): Earth will hear about tonight. I'll crawl there and tell them myself if I have to.

**Beaten once: the second phase.** Title card: *DARIUS ANCIN · THE ARCHITECT* (NO MORE PRETENDING · IT WAS HIM ALL ALONG). From the change on, the subtitles name them ANCIN, THE ARCHITECT.

Cutscene, in order (— marks a beat with no words, ✦ the change):

1. Darius Ancin: Ha. Hahaha… Oh, that's good. That's very good. Look at you, standing there, waiting for me to beg.
2. Darius Ancin: Regret? You think I regret the ice? I have never regretted a single thing in my life, and I'm not starting now, on my knees, in front of you.
3. Darius Ancin: You want the truth, wanderer? You've been doing my work since the day you woke up on that ice. Every step of it. And you never once knew.
4. Darius Ancin: Who do you think told James Brown where to look? Who let Terra Imperia chase you just hard enough to keep you running the way I wanted?
5. Darius Ancin: Hawthorne. Zark. The Chompy Empire. Eris. The Order. Every power that ever stood over Earth, and you knocked them down for me, one at a time.
6. Darius Ancin: Tonight you even dealt with my allies. Vishara. Hak. Archamus. I could never have ordered that. I didn't have to. I only had to put you in the room.
7. Darius Ancin: And Carax. The crown jewel of the core. The richest world this side of Sagittarius A*. I have wanted it since before anyone pulled you out of the snow.
8. Darius Ancin: Earth was never going to be safe while someone else held the heart of the galaxy. So I sent the one weapon no one would ever trace back to me. You.
- ✦
9. Darius Ancin, the Architect: No more speeches to the Commons. No more pretending I lose sleep. This is the man who held humanity together for thirty years.
10. Darius Ancin, the Architect: You did beautifully, wanderer. Now the weapon goes back in its box, and I take my jewel.

The second fight:

1. Darius Ancin, the Architect (second stage): Look at all those empty thrones. I drew the plans for this room thirty years ago. You just did the building.
2. Darius Ancin, the Architect (third stage): Do you know what a crown jewel is, wanderer? The one stone you never let anyone else touch. Carax is mine. You are the dust on it.
3. Darius Ancin, the Architect (their big attack): Checkmate. You never even saw the board.
4. Darius Ancin, the Architect (exposed after it): No. No, this is not how it ends. I WROTE how it ends!
5. Darius Ancin, the Architect (enraged, under 10%): I have buried better weapons than you. I'll bury you under this Bastion and plant the Federation flag on top.
6. Darius Ancin, the Architect (when you go down): There. On your knees, where I always kept you. You just never noticed.
7. Darius Ancin, the Architect (defeated, for good): Carax… was supposed to be… mine… I planned… everything…
8. Darius Ancin, the Architect (taunt): I don't regret the ice. I don't regret the trial. I don't regret one of them. Regret is for people who lose.
9. Darius Ancin, the Architect (taunt): You thought you were choosing. Every door you ever walked through, I left open.
10. Darius Ancin, the Architect (taunt): Hawthorne thought he was using you. Zark thought he was using you. They were both working for me, and so were you.
11. Darius Ancin, the Architect (taunt): The trial was theatre. I needed you to hate me just enough that you'd never look any closer.
12. Darius Ancin, the Architect (taunt): Thirty years after the war, Earth had nothing. Now it has the heart of the galaxy. You're welcome.
13. Darius Ancin, the Architect (taunt): Vishara trusted me with her life. Hak trusted me with his worlds. Trust is just a door someone forgot to lock.
14. Darius Ancin, the Architect (taunt): Keep swinging. Every blow you land goes in the report about the monster I put down.
15. Darius Ancin, the Architect (taunt): They'll build a statue of me on Carax. You'll be the footnote underneath it.

### Oilkoumene: Archamus (recorded: ARCHAMUS1–21)

ARCHAMUS1–3 when the lights come back, 4–8 the first fight, 9–13 the second-phase cutscene, 14–18 the second fight's lines, 19–21 its taunts.

**When the lights come back (in place of lines 12–17):**

1. Archamus: I knew what you were the night I found you. An Oilkoumene, alone, five galaxies from Cyrannus, half frozen in the ice of a world that had never seen your kind.
2. Archamus: Zark's sons wear your people's bodies. I have watched the Oilkoumene become his weapons since before this galaxy had a name, and I told myself you would be the one who did not.
3. Archamus: I will not ask you to kneel. I have asked enough of you. Come, child of Cyrannus. Let the light finish what it should have finished on the ice.

**Your reply, in a box:** “Your light, ARCHAMUS? Look around you. It's already gone out.”

**The first fight (music: Terra Imperium):**

1. Archamus (the answer to your reply, as the fight starts): I have heard prayers from every world in this galaxy. Not one of them ever asked me to stop someone like you. They never imagined they would need to.
2. Archamus (half health): You fight like his sons. You even wear their faces.
3. Archamus (near the end): I AM THE PRIME GOOD. I DO NOT GO OUT.
4. Archamus (taunt): Zark called you his heir. Do not let him be right about one more thing.
5. Archamus (taunt): Vishara sang for you. Am-Grek prayed for you. Hak trusted you. I see all of them on your blade.

**Beaten once: the second phase.** Title card: *ARCHAMUS · GOD OF BALANCE* (UNMASKED · NO LONGER THE PRIME GOOD). From the change on, the subtitles name them ARCHAMUS, UNMASKED.

Cutscene, in order (— marks a beat with no words, ✦ the change):

1. Archamus: Light. Always the light. For longer than your stars have burned I gave, and I gave, and I asked for nothing. And this is what the light has bought me.
2. Archamus: Brother. You always wanted what I had. Then give me what you have. All of it. Give it to me before it goes out.
- —
3. Archamus: Good was never the point. Good was the half of the scale I chose to hold. Now I will hold both.
- ✦
4. Archamus, unmasked, god of balance: Look at me. Few ever have. No mask. No hood. No Prime Good. Only the balance, and the balance owes you nothing.
5. Archamus, unmasked, god of balance: Mercy was a weight I carried for the Grek. I have put it down. Come, child of Cyrannus. Let us see which way the scales fall.

The second fight:

1. Archamus, unmasked, god of balance (second stage): My brother's dark. I had forgotten how warm it is.
2. Archamus, unmasked, god of balance (third stage): Light in one hand, dark in the other. The scales are level. Now let us see what you weigh.
3. Archamus, unmasked, god of balance (their big attack): The scales. Stand on either side, and they will tip against you.
4. Archamus, unmasked, god of balance (enraged, under 10%): There is no good. There is no evil. There is only what is left standing, and it will not be you.
5. Archamus, unmasked, god of balance (defeated, for good): The light… does not… go out… It only… changes hands…
6. Archamus, unmasked, god of balance (taunt): I wore the hood so the Grek would never see this face. Look well. You are the last who ever will.
7. Archamus, unmasked, god of balance (taunt): Zark is laughing in my chest. For the first time since the dawn, I am laughing with him.
8. Archamus, unmasked, god of balance (taunt): Kneel, or do not. The balance does not care.

### Taredesiban: Timpur IV (recorded: TIMPUR1–21)

TIMPUR1–3 when the lights come back, 4–8 the first fight, 9–13 the second-phase cutscene, 14–18 the second fight's lines, 19–21 its taunts.

**When the lights come back (in place of lines 12–17):**

1. Timpur IV: Archamus. Hak. Darius. Vishara. Am-Grek. All of them, and the one still standing is me. The smallest crown in the room.
2. Timpur IV: A child of Timpur. Born on Timpur Prime, at the very edge of everything. One of the few of us ever to reach Sol, and the whole Republic was proud of you.
3. Timpur IV: The Republic will vote on many things after tonight. Your name will not be one of them. Come, then. Let us see which of us the edge of the galaxy remembers.

**Your reply, in a box:** “You answer to a senate, TIMPUR. Who do you think they'll answer to tomorrow?”

**The first fight (music: Terra Imperium):**

1. Timpur IV (the answer to your reply, as the fight starts): To no one. There will be no senate tomorrow if you leave this room. So you will not leave it.
2. Timpur IV (half health): Taredesiba I was thrown on his back too. Then the light came.
3. Timpur IV (near the end): FOR THE REPUBLIC! FOR TAREDESIBA!
4. Timpur IV (taunt): I told you never to let anyone pull your strings. I never thought you would cut everyone else's.
5. Timpur IV (taunt): Twelve billion years of kings, and not one of them ever had to fight one of their own.

**Beaten once: the second phase.** Title card: *TIMPUR IV · LIGHT OF THE EDGE* (ANSWERED · AS TAREDESIBA WAS ANSWERED). From the change on, the subtitles name them TIMPUR IV, LIGHT OF THE EDGE.

Cutscene, in order (— marks a beat with no words, ✦ the change):

1. Timpur IV: Down. Like Taredesiba, on his back in front of his whole host. I always wondered what he saw, lying there.
2. Timpur IV: Archamus! Prime Good, who answers the faithful at the edge of every dark! I am at the edge! Lend me your light!
- —
3. Timpur IV: Then give me all of it. Everything you gave Taredesiba, and everything you never gave anyone. FILL ME!
- ✦
4. Timpur IV, Light of the Edge: Do you see it, wanderer? This is the light our children sing about. It never once failed us. It will not fail me now.
5. Timpur IV, Light of the Edge: In the name of the Republic, and of every king who wore this crown before me: you are finished.

The second fight (he fights like the old Confederation of Timpur, the Republic's predecessor: a zealot of the blood purges who revels in the pain he takes as much as the pain he gives):

1. Timpur IV, Light of the Edge (second stage): It burns. Oh, it burns! Good. The Confederation taught us the light is paid for in blood, and I have bled so beautifully tonight.
2. Timpur IV, Light of the Edge (third stage): Cut me again. Every wound is a verse of the purge, and I have so many verses left to sing.
3. Timpur IV, Light of the Edge (their big attack): Taredesiba's light! Kneel in it and burn, heretic! The purge has come back to Timpur!
4. Timpur IV, Light of the Edge (enraged, under 10%): MORE! Bleed me and I will bleed you! For the Confederation! For the purge! For every heretic still breathing!
5. Timpur IV, Light of the Edge (defeated, for good): Yes… yes… this is the purge… I was the last heretic all along… bless the blade… he answered…
6. Timpur IV, Light of the Edge (taunt): The senate calls the Confederation our shame. The senate is soft. Tonight, Timpur is the Confederation again.
7. Timpur IV, Light of the Edge (taunt): Hurt me. Go on. Every drop of mine is a prayer, and every drop of yours is a cleansing.
8. Timpur IV, Light of the Edge (taunt): The Confederation burned whole worlds clean in Archamus's name. I only need one throne room.

### Erisian: Vishara Erisconos (recorded: VISHARA1–21)

VISHARA1–3 when the lights come back, 4–8 the first fight, 9–13 the second-phase cutscene, 14–18 the second fight's lines, 19–21 its taunts.

**When the lights come back (in place of lines 12–17):**

1. Vishara Erisconos: Darius? Darius, answer me… No. He won't, will he. None of them will.
2. Vishara Erisconos: A child of Eris. I felt you in the cold the night you fell on Earth's ice. I spoke to you there. An Erisian gives their loyalty once, I told you, and keeps it for life.
3. Vishara Erisconos: Come, then. I have one more name to add to the song, and I would rather sing it over you than over them.

**Your reply, in a box:** “Save your song, MATRIARCH. There's no one left to hear it.”

**The first fight (music: Terra Imperium):**

1. Vishara Erisconos (the answer to your reply, as the fight starts): Then I will sing it to the cold. The cold has always listened. It is listening to you now.
2. Vishara Erisconos (half health): A billion years I have kept Eris. I will not lose it to you.
3. Vishara Erisconos (near the end): ERIS ENDURES! ERIS REMEMBERS!
4. Vishara Erisconos (taunt): Alexia stole my throne and I forgave her. Beside you she looks like a saint.
5. Vishara Erisconos (taunt): Darius held my hand on the stairs. He was afraid. He came anyway.

**Beaten once: the second phase.** Title card: *VISHARA ERISCONOS · THE LAST SONG* (THE LIGHT ANSWERS · THE LAST SONG OF ERIS). From the change on, the subtitles name them VISHARA, THE LAST SONG.

Cutscene, in order (— marks a beat with no words, ✦ the change):

1. Vishara Erisconos: The cold… it has me again. I can feel it in my knees. A billion years, and I had forgotten how heavy it is.
2. Vishara Erisconos: Archamus! Hear the daughters of Eris! I sang your name at the edge of every winter. Sing back to me now!
- —
3. Vishara Erisconos: Then give me the light, and I will give it the cold. Let them meet in me, the way they never could on Eris.
- ✦
4. Vishara Erisconos, the Last Song: Listen, wanderer. That is the last song of Eris. Every note of it is your name, and every note of it is a blade.
5. Vishara Erisconos, the Last Song: Darius. Hak. Am-Grek. Timpur. Archamus. I will sing them all to sleep tonight. You first.

The second fight:

1. Vishara Erisconos, the Last Song (second stage): Do you hear it? The cold, singing. It was always on my side.
2. Vishara Erisconos, the Last Song (third stage): Light and cold, together. Eris dreamed of this for a billion years.
3. Vishara Erisconos, the Last Song (their big attack): The last song. Every verse a winter. Live through it, if you can.
4. Vishara Erisconos, the Last Song (enraged, under 10%): ERIS ENDURES! ERIS REMEMBERS! ERIS DOES NOT FORGIVE!
5. Vishara Erisconos, the Last Song (defeated, for good): Darius… I can see the lights again… Darius…
6. Vishara Erisconos, the Last Song (taunt): Every snowflake on Eris knows your name now. They will bury you in it.
7. Vishara Erisconos, the Last Song (taunt): Archamus sang with me on the stairs. He is singing now. Can you hear him?
8. Vishara Erisconos, the Last Song (taunt): The cold remembers everyone who crossed it. It will remember you lying still.

### Grek: Am-Grek (recorded: AMGREK1–21)

AMGREK1–3 when the lights come back, 4–8 the first fight, 9–13 the second-phase cutscene, 14–18 the second fight's lines, 19–21 its taunts.

**When the lights come back (in place of lines 12–17):**

1. Am-Grek: There he lies. The Prime Good, face down in the blood of five crowns. And you stand in it, child of Archiostal.
2. Am-Grek: Grekitan held the gardens against Lord Zark himself, so that the dark would never walk Archiostal. I am his blood. I am its warden. And the dark walked in wearing one of our faces.
3. Am-Grek: No more guidance. No more prophecy. A Grek and a blade, as it was before Archamus ever found us. Come.

**Your reply, in a box:** “Go on, AM-GREK. Pray. See who answers this time.”

**The first fight (music: Terra Imperium):**

1. Am-Grek (the answer to your reply, as the fight starts): No one. So I will answer for him.
2. Am-Grek (half health): Grek! The faithful stand with me! …The faithful are dead. Then I stand alone.
3. Am-Grek (near the end): BY ARCHAMUS'S WILL! BY GREKITAN'S BLOOD!
4. Am-Grek (taunt): Archiostal raised you. Archiostal will bury you.
5. Am-Grek (taunt): Every Grek tends the garden. You are the rot in it.

**Beaten once: the second phase.** Title card: *AM-GREK · VESSEL OF THE PRIMES* (BOTH PRIMES · LIGHT AND DARK IN ONE VESSEL). From the change on, the subtitles name them AM-GREK, VESSEL OF THE PRIMES.

Cutscene, in order (— marks a beat with no words, ✦ the change):

1. Am-Grek: Down. On the floor of the Bastion, with the faithful dead around me. Grekitan never knelt. Not once.
2. Am-Grek: ZARK! You hunted my blood for twelve billion years! Here it is! Come and fill it!
- —
3. Am-Grek: And you, Prime Good. I never saw your face. I kept faith all the same. Show me now what that faith was worth!
- —
- —
4. Am-Grek: Light and dark. Prophecy and ruin. Both of you, all of you, INTO ME!
- ✦
5. Am-Grek, Vessel of the Primes: Both Primes in one Grek. Grekitan would weep to see it. Let him. Come, child of Archiostal, and be pruned.

The second fight:

1. Am-Grek, Vessel of the Primes (second stage): Zark's dark in my veins. Grekitan, forgive me. No. Do not forgive me. Watch.
2. Am-Grek, Vessel of the Primes (third stage): Now the light. Archamus wanted it to guide. I will use it to judge.
3. Am-Grek, Vessel of the Primes (their big attack): Twin Primes. Prophecy and ruin. Choose.
4. Am-Grek, Vessel of the Primes (enraged, under 10%): NO GARDEN! NO GUIDANCE! ONLY THE PRIMES!
5. Am-Grek, Vessel of the Primes (defeated, for good): Forgive me… Prime Good… I could not… keep the garden…
6. Am-Grek, Vessel of the Primes (taunt): Grekitan held the gardens against the dark. I am the dark now, and the gardens are ash.
7. Am-Grek, Vessel of the Primes (taunt): Seek guidance? I AM the guidance now.
8. Am-Grek, Vessel of the Primes (taunt): Twelve billion years of Grek prayers, all answered at once. In me.
