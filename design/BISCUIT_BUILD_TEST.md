# The Biscuits' strongest party (2026-12-26)

Four Biscuits (subagent playtesters, `sessorach/biscuit`) were asked to build the strongest Level 3 party they could, scored by how many adventuring days it lasts. This is what came of it, for balance work. The prices are Claude's, by THE TABEL. Nothing here has changed a rule or a CSV; every option is the designer's call.

**Worth re-evaluating, in this order:**

| | What | Now | Without it, 55 days becomes | Recommended |
|---|---|---|---|---|
| 1 | Mind and Body Unbroken (T021) | Level 5, a card a save, no limit | 11 | Make it an Encounter Technique |
| 2 | Viper's Sting (F015) on a Level 3-4 Battle Maneuver | 3 points | 28 | Test it at 5 points there; leave Level 1 alone |
| 3 | Ascended Blade (F017), and Elemental (F014) with it | 2 points each | 27 | Give some enemies more elemental Resist first, then reprice |

Flurry was on the first list of suspects. Tested on its own it isn't one.

## What was tested

- **Budget:** 145 combat XP (175 composite) and 20 Gold each.
- **A day:** two fights, care after each, a night's rest (`day_sim.py`). The score is days won before the first lost fight, stopped at 100.
- **Enemies:** the Level 3 encounters built two Levels up. At their own Level these parties never lost.
- **The party to beat:** Beornhard, Felix, Jackal and Sable from `hall_of_fame/runs_levelup/`, the best the optimizer found.
- **Two rounds:** the Biscuits built once blind, then revised with three simulator tries each.

| Party | First formation tested, typical days | Average of all 24 formations | Best formation, typical days |
|---|---|---|---|
| Biscuits, blind | 3.5 | 9.5 | 18 |
| Biscuits, revised | 18 | 55 | 100 (the cap) |
| Optimizer's best | 25 | 37 | 34.5 |

With every enemy hit 1 harder, the best formations read 9, 100 and 15.

**What they ended on:** three nearly identical archers and a healer. Each archer has Doubleshot, Perfect Strike, two Level 4 Battle Maneuvers (Flurry, Viper's Sting, Ascended Blade, Hamstring) and two or three Level 1 ones with Viper's Sting. The healer has Lifeline, Healing Magic, Mind and Body Unbroken, Toughened Resolve, Lifeward and Spectral Spiderwebs. Opening fights averaged 1.6 rounds.

### How far to trust it

- **Formation matters as much as the build.** 22 of the sim's 32 monsters attack the closest PC, so a healer in front soaks nearly everything. A GM would walk around them. Any case that leans on this needs a table test.
- **Days until a wipe exaggerates.** Small changes in the odds of losing a fight become big changes in days. Use the sizes below to rank things, not as prices.
- **It's one party, two Levels up.** What reads as strong here may be ordinary elsewhere, as Mind and Body Unbroken shows.
- **The Biscuits all run on one model,** so four of them agreeing is closer to one opinion.

## The parts, taken off one at a time

The healer plays each of the four seats, 50 runs a seat. The whole party averages 55 days. Give or take about 4 days on the larger numbers, less on the small ones. The XP or points aren't refunded unless the row says what replaced them.

| Change | Days |
|---|---|
| Nothing | 55 |
| No Mind and Body Unbroken | 11 |
| A second Toughened Resolve in its place (same 10 XP) | 14 |
| Mind and Body Unbroken once an encounter | 27 |
| No Viper's Sting on the Level 4 Maneuvers | 28 |
| Half Guard 3 in its place (same 3 points) | 36 |
| No Viper's Sting anywhere | 18 |
| No Ascended Blade | 27 |
| Half Guard 2 in its place (same 2 points) | 36 |
| No Flurry | 50 |
| No Flurry or Doubleshot | 43 |
| No Doubleshot | 57 |
| No Level 1 Maneuvers | 55 |
| No Lifeline | 48 |
| No Toughened Resolve | 50 |
| No Lifeline or Toughened Resolve | 46 |

## Cases to re-evaluate

### 1. Mind and Body Unbroken (T021, Level 5, 10 XP)

**Why:** it's the largest single drop in the table, and the same 10 XP in Toughened Resolve doesn't come close. It's the only way in this party to refuse a Down as often as the cards allow. All four Biscuits called it too good while building blind, before they had a score.

**By the book it looks weak.** A save leaves 1 Shallow and 1 Deep, worth 4 + 5 = 9. The card comes off Value: 0.8 as a card sink or 2.7 as a full Card, so a save is worth 6.3 to 8.2. Against a Target of 10 it needs 1.2 to 1.6 saves an encounter. It made 0.23.

**Where the price goes wrong:** the weights have no term for stopping a Down, which is already an open question (DESIGNER_NOTES, "Weights from the mechanic baseline"). A Down also costs the turns lost and the ally's AP and card to undo it. Here the saves pile up in the few fights that would have ended the run.

**Against that:** given free to one member of the optimizer's party (average 33 days), it adds little: Beornhard 35, Sable 35, Felix 42. The 2026-12-02 decision to leave it at Level 5 was measured on Felix too. It's ordinary on most characters and far stronger on the one everybody attacks.

**Options:**
- **Make it an Encounter Technique** (recommended). It still gives 27 days against 14 for Toughened Resolve, so it stays worth 10 XP.
- Each save after the first in an encounter costs one more card. Not tested.
- Leave it, and see whether a GM who targets sensibly makes the problem go away.

### 2. Viper's Sting (F015, Basic, 3 points)

**Why:** taking it off two Level 4 Maneuvers halves the party's days, and another 3 points of Features doesn't make up for it.

**By the book it's fair.** 1 AP saved is 2.75 for 3 points, 0.92 a point against the working target of about 1.0.

**Where the price goes wrong:** 2.75 is half a plain attack, averaged over a 5-round encounter. These fights are nearly over in two rounds, so what limits the archers is AP in the opening turns, and the AP saved there buys a whole extra Maneuver or a Doubleshot Repeat. A Repeat of a Level 2 Technique for 1 AP is priced at 8.75 (balance_weights_notes, "Repeat pricing corrected"). That's Claude's reading of the result; the sim shows the size, not the reason.

**What isn't the problem:**
- **Level 1 copies.** By the book a 2 XP Maneuver with only this Feature is 2.75 against a Target of 2, about 138%. Dropping all of them changed nothing here (55 and 55).
- **Flurry with it.** Without Flurry the party keeps 50 of its 55 days. Part of that is Doubleshot covering for it, since neither can Repeat a Repeat. Without both it's 43.

**Options:**
- **Try 5 points on a Level 3-4 Maneuver, 3 on Level 1-2** (recommended, untested). At 5 the archers' 12-point Maneuver no longer fits Flurry and Ascended Blade as well.
- Make it Advanced. That takes it off Level 1 and 2, where nothing's wrong.
- Leave it at 3 and accept that short fights reward it.

### 3. Ascended Blade (F017, Advanced, 2 points)

**Why:** 2 points halve or double the party's days.

**By the book:** the 33 enemies in these encounters have 1.33 more physical Resist than elemental on average, so it adds about 1.33 damage before the hit chance. At Damage 2 that's 2.7 an attack, 1.3 a point: a little hot. The Repeat from Flurry benefits from every Feature, so on these Maneuvers it counts twice, 5.3 for 2 points. (The locked weapon Elemental Conversion weight says 2 an attack, which assumes a difference of 1.)

The archers' whole Maneuver then comes to about 14.6: Flurry 5.5, Viper's Sting 2.75, Ascended Blade 5.3, Hamstring 1.1. That's against a Target of 8. Without Ascended Blade it's about 9.3.

**The cause may be the enemies, not the Feature.** In `monster_manual.csv` every Level 3-5 monster has exactly 5 elemental Resist, and physical Resist from 5 to 8. Brilliant is never the worse choice, so "you may" is always yes. Elemental (F014, Basic, 2 points) does the same with Fire, Frost or Shadow and should move with it.

**Options:**
- **Give some monsters more elemental Resist than physical** (recommended first). Then it's a choice, and the 2 points may be right. Rerun this table afterwards.
- Raise both Features to 3 points: 0.9 a point alone, 1.8 with Flurry.
- Have a Repeat not copy a change of damage type. It fixes the doubling but adds an exception to a clean keyword.

## Evidence for questions already open

- **Lifeline and Toughened Resolve as a pair** (DESIGNER_NOTES, "Open questions"). In this party both off costs about 9 of 55 days for 16 XP, barely more than Lifeline alone. That agrees with the 11-01 finding that they matter much less in an optimized party than next to stand-ins. No change suggested.
- **Doubleshot** (T177, Level 5). The 2026-12-04 decision said to recheck it with stronger builds. Here it adds nothing next to Flurry (57 without it) and perhaps 7 days if Flurry's gone. It may be overpriced for an archer whose Maneuvers already have Flurry.
- **Who enemies attack** (ENEMY_ENCOUNTER_DESIGN, "Battle Tactics in the sim"). 22 of the 32 monsters go for the closest PC (Hit Whatever and Kiting), which is what makes the healer in front work. Before the next contest, rerun with more of them on Assassin or Hold the Line.

**What the Biscuits said, not tested:** Cloak of Awe looked weak. Their tanky monk did 4% of the party's damage and was scrapped. All four thought the winning party would be dull to play.

## Pricing reference

The past decisions that bear on these cases. The full rules are in DESIGNER_NOTES, "Balance design".

| Rule | Used here for |
|---|---|
| `Net = Value × Rate of Use − Target`. A Technique's Target is Level × 2 an encounter, a Style's is Level × 2.4 | Every price above |
| 1 AP = 2.75, a granted attack = 5.5, Damage before the hit chance = 2, certain Health = 4 Shallow or 5 Deep | Viper's Sting, Flurry, Ascended Blade, Unbroken |
| About 1.0 Value a Feature point, assuming moderate synergy and not the best combo | The three Features |
| A cost paid each use comes off Value. A card sink's card is 0.8, a full Card 2.7 | Unbroken |
| A 1 AP Repeat nets 2.75 on a plain attack, 8.75 on a Level 2 Technique | Viper's Sting, Doubleshot |
| Trim the effect before adding a cap. Keep a cap only when the uncapped version breaks | Unbroken: the case for a cap is that it breaks |
| Measure the moment as well as the whole fight | Unbroken and Viper's Sting, whose value sits in a few turns |
| Score builds in parties first, stand-ins as a check | This whole test |
| The sim checks the model; THE TABEL still prices | Days here rank the cases. They don't set a number |

## For the table

The sim can't settle these, and a GM with four Biscuits could:

1. **Unbroken with a thinking GM.** The healer in front, enemies free to go for the archers. Does it still decide fights? Play it as written and once an encounter.
2. **Viper's Sting at 3 and at 5 points,** the same archer and the same fight. Count what the saved AP bought.
3. **Ascended Blade against a monster with high elemental Resist.** Does the player ever choose not to use it?

## Rerunning it

Everything's in `sessorach/biscuit`, `projects/flagonquest/power/`: `arena.py` builds and scores, `seats.py` tries every formation, `gaps.py` takes parts off. The builds and the raw numbers are in `2026-12-26/`.
