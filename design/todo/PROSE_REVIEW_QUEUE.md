# Prose review queue

`rulebook.md`/`glossary.md` sections written or edited during an
AI-assisted session, so a later full read-through can find them without
combing the whole book looking for what changed. This is a checklist,
not a permanent record — **delete an entry once you've reviewed it**
(git history is the permanent record; `git log -p -- scripts/rulebook.md
scripts/glossary.md` or the commit hash(es) noted below gets you the
exact diff for any entry here). Backfilled once, covering every commit
on `claude/flagonquest-rules-overhaul` since it branched from `main`
(back through `2914efb`) — new entries append going forward per
`CLAUDE.md`'s note.

Ordered by where each section falls in the book (top to bottom), not by
when it was touched, so a front-to-back read-through can just check
things off in order.

## rulebook.md

- **`# Quick Start Guide`** (new section) — added, leading the book with
  a one-page overview before Character Creation. Commit `e2156ca`.
- **`## Spending Experience`** — moved next to Character Creation, fixed
  an XP-cost ambiguity, documented the 5-rank Stat/Skill cap, then
  simplified that cap note; later "thrice the Level" reworded to "three
  times the Level" as part of a project-wide sweep. Commits `d01e193`,
  `3cd85d9`, `45215d0`, `60c5cff`.
- **`### Learning Techniques`** — moved along with the Basics/Character
  Creation reorder. Commit `697cc2e`.
- **`## Building a Character`** — reordered next to Spending Experience.
  Commit `d01e193`. Its three starting-equipment mentions (the main
  bullet plus both Quick Creation guide equipment lines) updated from
  "an Adventurer's Kit" to "a Camping Kit, a coil of Rope, and a
  Firestarter," following Adventurer's Kit's retirement. Commit
  `ab2f59f`.
- **`## Calculated Statistics`** / **`### Moving`** — movement reworked
  into a shared Athletics budget, reach clarified, a rounding rule
  added; the running-start rule later removed. Commits `6e038d4`,
  `2914efb`.
- **`# The Basics`** — promoted to lead section (after Quick Start/
  Character Creation) as part of the reorder. Commit `697cc2e`.
- **`### Successes`** — split out from the old combined Gambling/Extra
  Success section; suit-matching folded in as an Extra Success source.
  Commits `e668e91`, `e2156ca`.
- **`### Gambling`** — reframed as a bet declared before the flip, not a
  GM-gated option, as part of the same split; later Carrick's example
  reworded "Gambles thrice" to "Gambles three times" as part of a
  project-wide sweep. Then added one sentence making explicit that, for
  damaging attacks, only weapon attacks can be Gambled on (spell
  attacks can't). Intended all along but never written down. Commits
  `e2156ca`, `60c5cff`, `7717cec`.
- **`### Supporting`** — reframed away from a skill-deficit fallback.
  Commit `038f203`.
- **`### The Suit Pool`** — added the Skill→Suit bullet list and a
  matching-suit example; Hearts' flat attack-damage bonus dropped in
  favor of suit-matching generally. Commits `e668e91`, `8fe1b09`.
- **Every `#### <Skill>` entry under Stats and Skills** (all 25 skills,
  `Acrobatics` through `Theurgy`) — each gained a trailing sentence
  naming its governing suit, for redundancy alongside the Suit Pool
  list. Commit `e668e91`.
- **`#### Persuasion`** — additionally touched by the Social Contests
  rework (its "governed by" framing adjusted alongside Presence/Rapport
  becoming the fixed Statement skills). Commit `78ec143`. "Social
  contest" → "social encounter" as part of the wider rename below.
  Commit `8e7e60d`.
- **`#### Masquerade`** — new rule + worked example added: attempting a
  disguise with nothing to back it up gives Bad Luck, a Disguise Kit
  clears that penalty for an everyday disguise, and a specific prop
  matched to exactly who you're impersonating grants Good Luck instead
  — resolving where the Disguise Kit item itself lands relative to a
  clever, situational prop. Commit `5838e7e`.
- **`## Techniques`** — gained "Techniques can override the baseline
  rules" line; Prerequisites sentence's missing subject fixed; reordered
  alongside Spending Experience. Commits `d01e193`, `ffe0aff`, `6eb02a5`.
- **`## A Full Night's Rest`** — clarified that "once per day" resets on
  the next full night's rest, not a literal 24-hour clock; later the
  three resting steps renamed to Cycles (Discard/Recovery/Draw) with a
  default ordering rule for Cycle-hooking effects. Commits `0e23cd2`,
  `93efdc2`.
- **`## Food and Exhaustion`** — moved to Health and Resources,
  generalized beyond Exploration (no longer travel-scoped). Commit
  `14930ef`. New rule added: a character only benefits from the first
  special-effect meal (Power Snack, Hearty Meal, and the like) they eat
  in a day, closing a stacking gap the once/day Food Target formula
  assumed but never actually enforced. Commit `29ff816`.
- **`## Costs and Commitment`** — new paragraph defining "spend" as plain
  cost wording (what you spend is paid and gone, spent Bleeding causes no
  Health loss, "for each" counts only what you actually spend), with a
  Beornhard example. Commit `47261bc`.
- **`# Adventuring`** — intro sentence's stale "combat/exploration/
  social all share turns and AP" claim fixed to correctly scope turns/AP
  to combat only. Commit `6eb02a5`.
- **`### Making an Attack`** — fleshed out as a check like any other;
  Hearts' flat damage bonus removed in favor of general suit-matching.
  Commits `8fe1b09`, `a847d86`.
- **`## Traveling and Exploration`** / **`### Legs of a Journey`** /
  **`### Scout`** / **`### Search`** / **`### Pushing the Pace`** —
  reworked around one check per leg, generalized Pushing the Pace.
  Commits `a08b24e`, `14930ef`.
- **`## Social Challenges`** / **`### Social Contests`** /
  **`### Pressure`** — social contests replaced with an extended check
  plus the new Pressure mechanic (no more separate team-check subsystem,
  Concessions, or front/back positioning). Commit `78ec143`. Renamed
  "Social Contests"/"Contest" to "Social Encounters"/"Encounter"
  throughout the section (headers and inline text), per the designer's
  move away from the "Contest" framing; Pressure section gained two new
  paragraphs — its Bad Luck explicitly applies to Support checks too,
  and a new ignore-vs-remove-Pressure distinction (ignoring softens the
  Bad Luck but Pressure still climbs toward the failure clock; removing
  actually clears it). Commit `8e7e60d`.
- **`#### Disrespect`** (Results of a Social Contest) — fixed a
  reference to "Persuasion, Diplomacy, or Intimidate" (the latter two
  aren't Skills in this game) to the three real social Skills. Commit
  `6eb02a5`.
- **`#### Materials`** / **`#### Time`** (Creating Items) — rewritten for
  the unified crafting formula, then Time simplified into two
  GM-adjustable baseline buckets. Commits `413f9b3`, `0799328`. New
  rule + worked example added for the "several Main Types, no
  alternatives" case (need one of each Type, not just any single one)
  — Robes of the Elemental Lord's own Main Materials had exactly this
  gap. Commit `1f012e7`.
- **`## Material Types`** — Food bullet gained a size-based
  harvest-yield sentence (rodent/fish/bird = 1, person-sized = 5,
  larger beast = 10+), generalizing a number the Goblin Game chapter
  already had for its own "adult Goblin" case into base-game guidance,
  surfaced while pricing Preserving Larder's spoilage-prevention
  credit. Commit `f3e854b`.
- **`## Examples`** (Creating Items) — rewritten alongside the
  Materials/Time changes; also touched during the Quick Start Guide add.
  Commits `e2156ca`, `413f9b3`.

## glossary.md

- **`#### Burst (X)`** (new entry, `# Keywords`) — added to name "this
  space, plus every space within X meters of it" for area effects, used
  going forward instead of ad hoc "adjacent to"/"within X meters of"
  phrasing. Commit `4ab9a21`.
- **`#### Counterattack`** (new entry, `# Keywords`; since renamed
  Opportunity Attack, see below) — a weapon attack,
  or a Technique of up to 2 AP that makes a weapon attack against only
  that creature. First used by Eternal Riposte. Replaced the unused
  `#### Countered` entry, which moved to **`#### Negated`** (same text,
  new name, so it doesn't read as related). Commit `3f37c96`.
- **`#### Range`** (`# Keywords`) — added a sentence saying a Range
  increase also works on effects that target something adjacent (they
  can target something adjacent to your chosen point instead). Came up
  pricing Placeholder's Lengthy Ley-weaving. Commit `315d5ea`.
- **`#### Vigor`** (new entry, `# Keywords`) — added to name the
  pay-a-Technique's-Level-to-refund-it mechanic, unifying Soul Soup's
  "Nutrition points" and Solemn Covenant's "Covenant points" (two
  bespoke names for the exact same thing) under one shared term. Commit
  `304ab66`.
- **`#### [Poison]`** (Rules Tags) — duration changed from "1 hour or
  until it exposes a creature" to "until it exposes a creature or the
  wielder gets a full night's rest," resolving a previously-flagged
  open question (a poison applied too early used to risk expiring
  unused before it mattered). Surfaced while designing Poison Needle
  (Ring), which wants to let the wearer hold a loaded dose indefinitely.
- **`#### [Form]`** (Rules Tags) — renamed from `[Stance]`. Commit
  `4016fe0`.
- **`#### Bleeding [Fleeting]`** — Coat of Knit Flesh's interaction
  reworked into a once-per-day prevention; wording tightened to scope
  the prevention to natural decay specifically, not removal by any
  means. Commit `290a5d0`.
- **`#### Protected [Fleeting]`** — wording tightened for a mandatory
  "instead" substitution (no rules change), as part of the Ward rework
  below. Commit `106d064`.
- **`#### (Fire/Frost/Brilliant/Shadow) Ward [Fleeting]`** — reimagined
  as a flat +2 Resist bonus (up from +1) plus a self-limiting typed
  Protected-style absorption charge per stack, avoiding the immunity
  risk a further flat-bonus raise would have created. Commits `ed66572`,
  `106d064`.
- **`#### [Fleeting]`** (Rules Tags) — fixed a same-turn-grant snag: a
  Fleeting effect now skips its next decay when going from 0 stacks to
  some, instead of losing a stack the instant it's granted. Commit
  `5e103d2`.
- **`#### Pressure`** (Common Terms) — added alongside the Social
  Contests rework. Commit `78ec143`. "Social contest" → "social
  encounter", plus condensed versions of the two new Support-inclusion
  and ignore-vs-remove Pressure clarifications added to rulebook.md's
  fuller Pressure section, so the two stay consistent. Commit `8e7e60d`.
- **`#### [Social]`** (Rules Tags) — "social contest" → "social
  encounter". Commit `8e7e60d`.
- **`#### Repeat`** (glossary.md, Keywords) — new keyword: make an
  attack again against the same target, applying its Technique's
  effects; AP, Encounter use and self-effects happen once; Grenades are
  used up per attack. Commit `ac08d16`.
- **`#### Opportunity Attack`** (glossary.md, Keywords) — renamed from
  Counterattack and moved to its alphabetical spot; the 2 AP cap now
  covers the plain weapon attack too, and extra AP spent on top doesn't
  count toward it. Commit `3fbe5d3`.
- **`#### [Fleeting]`** (glossary.md, Rules Tags) — new sentence: in
  social encounters, remove 1 stack after each Statement your party
  makes. Commit `4621cd6`.
- **`#### Frightened`, `#### Taunted`** (glossary.md, Common Effects)
  — new paragraph each: in a social encounter they cover the checks one
  side makes to add Pressure to the other. Commit `4621cd6`.
- **`#### Play`** (glossary.md, Card Terms) — "Pitch a card from your
  hand" → "Discard a card from your hand", matching every Technique's
  card costs. Commit `5f5cb85`.
- **`#### Play`** (glossary.md, Card Terms) — rewritten to match the
  rulebook, per the designer: a played card either replaces one of the
  flipped cards (its suit joins the pool too) or just adds its suit to
  the pool; the old "+1 to that flip's card" is gone. Commit `c73f600`.
- **`#### [Fleeting]`** (glossary.md, Rules Tags) — the skip is now just
  "gain it during your own turn from zero, skip that turn's removal", with
  no exceptions listed in the tag. Commit `f5468f5`.
- **`#### Bleeding`, `#### Harried`** (glossary.md, Common Effects) — each
  gets a sentence saying it still comes off at the end of the turn you
  gained it (Bleeding loses a stack, Harried clears). Commit `f5468f5`.
- **`#### Bleeding [Fleeting]`** (glossary.md, Common Effects) — per the
  designer, Bleeding now loses half its stacks, rounded up, each time it
  decays, and you lose that much Health; still tied to decay so cleanses
  don't hurt, and it still decays on the turn you gained it. Commit
  `d1c8364`.
- **The Basics** (rulebook.md) — "The most specific rule always wins"
  gets a second sentence: rules cover the general case, and an ability,
  item or effect that says it works differently does. Commit `f5468f5`.
- **Masquerade example** (rulebook.md, Skills) — Jackal's disguise
  example used he/him; now she/her, per the designer. Commit `db616e7`.
- **`#### [Potion]`** (glossary.md) — new sentence: instead of drinking
  it yourself, you may feed a Potion to a willing or Downed creature
  adjacent to you, and it gets the effect. Commit `27244b1`.
- **`#### Athletics` and `#### Stealth`** (Stats and Skills) — Athletics
  is "athletic exercises... training and conditioning" in place of
  "raw strength" (that's Might); Stealth names sleight of hand, with
  "palm a coin or lift a purse" as the example. 2026-11-15, the commit
  "Skill descriptions: Athletics and Stealth match their identities".
- **`## Combat`** (new heading) and **`### Making an Attack`** (rewritten)
  — the eight combat sections (Taking Turns through Combat Maneuvers)
  moved out from under Encounter Basics to their own Combat heading,
  with a one-sentence lead-in. Making an Attack is the same rules laid
  out as three sub-headings (Declaring the Attack, Making the Flip,
  Hitting and Missing) with bullets; the Harried rule moved into the
  flip step and the multiple-targets rule got its own bullet.
  2026-11-16, the commit "Rulebook: a Combat heading, and Making an
  Attack laid out in steps". The designer approved the draft in chat
  and asked to read it over again later.
- **`### Actions on a Turn`** (rulebook) and **`#### Interrupt`**
  (glossary) — one new sentence each: a triggering action gives you one
  chance to use a given Interrupt. The "at any time" sentence in the
  rulebook says it isn't limited that way. 2026-11-16, the commit
  "Interrupts: one use per trigger is a general rule now".
- **`#### [Mutagen]`** (glossary, new, after [Potion]) — a Potion only a
  creature who knows Mutagenesis can make, and only its maker can drink
  (designer's change, 2026-11-20); lasts 1 hour (designer, 2026-11-21); one at a time. The designer approved the structure in chat
  (2026-11-20); this exact wording is mine. Commit "Mutagens: the
  Mutagenesis Technique and the [Mutagen] keyword".
- **`#### Wounded`** (glossary) and the rulebook's Health section —
  "-2 to all Defenses and Speed" is now "-2 to all Defenses" (designer,
  2026-11-23). Made on main and merged here.
- **`#### [Trap]`** (glossary, new, after [Subtle]) — a Trap triggers
  when disturbed and attacks Vigilant Defense; spot 8 (was 7 until
  2026-11-27) + the setter's
  Stealth Skill Total, Accuracy 3 + Level, disarm 7 + twice Level with
  Craft (a failure triggers it); a minute to set; can be set again
  after triggering or being disarmed (designer, 2026-11-24). Expanded
  to full sentences with the flat-footed intro at the designer's ask. Structure and numbers
  are the designer's (2026-11-24); wording mine. Commit "Traps: the
  [Trap] keyword".
- **`#### Teleport`** (glossary) — expanded: see the space, not the
  ground (a space in the air means you fall); teleporting isn't moving,
  so grapples and Snares are left behind; you bring what you wear or
  carry, minus anything you leave, plus willing creatures you carry
  (designer, 2026-11-24, carrying only). Wording approved in chat.
  Commit "Teleport: what it leaves behind and what it brings".
- **`#### [Poison]`** (glossary, rewritten) — exposure (a wound, eating
  or drinking it, or something saying so), attack at 3 + Level against
  Vital, no re-exposure while suffering it; preparing takes a minute and
  holds until the end of the first fight or a night's rest; poison
  stacks come off hourly, and only an effect that removes poison stacks
  can take them off (designer, 2026-11-25). Approved in chat 2026-11-25. Commit "Poisons:
  prepared ahead, one keyword, strength by Level".
- **`#### [Trap]`** (glossary) — a new closing paragraph: mundane objects
  (a door, a wagon wheel) can be rigged as Traps under the same rules,
  and might fall over, fall apart or stop working when they trigger.
  The designer's shape and examples, 2026-11-26; the sentences are mine.
  Commit "Traps: sabotage is rigging an object as a Trap".
- **`#### [Poison]`** (glossary) — a new closing paragraph: anyone can
  treat a Poison with ten minutes, a Medicinal Supply and a Medicine
  check against 8 + twice its Level, removing a stack plus one per extra
  success. The designer's rule and numbers, 2026-11-29; wording mine.
  Commit "Poisons: anyone can treat one with a Medicine check".
- **Medicine and Resilience** (rulebook Skill descriptions) — "disease"
  dropped from both, since diseases were cut (designer, 2026-11-29).
  The [Poison] treating paragraph now says the Medicinal Supply is used
  up. Commit "Practiced Physician; disease phased out of the Base Game".
- **`## Social Challenges`** (rulebook, rewritten) — Statements, the
  three endings and the three results are gone: a social encounter is an
  extended check against a GM-set difficulty, with Pressure as Bad Luck
  and a short How It Ends; new example with Carrick and Ashleigh. Plus
  glossary **[Fleeting]** (no social clause), **Pressure** (reworded)
  and **[Subtle]** ("a persuasive remark"). Approved in chat
  2026-12-02; the card rewordings (One of Many Faces, Favorite Face,
  Rumormonger, Dominate Mind, Straight Face, Stoic Collar) are mine.
  Commit "Social encounters: plain checks, no Statements".
- **`### Pressure`** (rulebook) — one added sentence defining a rival
  (anyone at the scene other than the person being convinced who speaks
  against the party; each time, the GM can add 1 Pressure). Approved in
  chat 2026-12-02. Commit "Rivals in social encounters, and Exert
  Pressure's stare-down".
- **`## Spending Experience`** (rulebook) — a Technique now costs twice
  its Level (was three times), and the example is Beornhard learning
  Warmage's Reserves at Level 3 for 6 XP (the old Flame Lance no longer
  exists). Designer's decision 2026-12-02. Commit "Techniques cost 2 XP
  a Level".
- **`# Common Effects`** (glossary) — Crippled is Bad Luck on attacks
  while you have any stacks; Vulnerable is Good Luck on attacks against
  your Vital, Mental and Vigilant Defenses while you have any; Harried
  is Good Luck once a stack on attacks against your Dodge and Parry, no
  cap; Hasted is one move action a turn without spending AP while you
  have any; Slowed can reduce Speed to 0, which Difficult Terrain can't;
  new (Fire/Frost/Brilliant/Shadow) Weakness, -2 Resist while you have
  any, cancelling with Ward of the same type one for one. Designer's
  decisions 2026-12-04/05. Commit "Common Effects become switches".
- **`#### Wounded`** (glossary) and the Wounded paragraph under Health
  (rulebook) — Bad Luck on all flips, and attacks against you have Good
  Luck (was -2 to all Defenses). Same commit.

## Prose pass with the voice repo (2026-12-14, branch only)

The designer is reading every entry above again, tightened against the
writing-voice repo (`sessorach/spark-of-divinity`), one section at a
time. Entries above stay in the queue. Main is left alone for now.

- **`### Supporting`**, **`## Costs and Commitment`**, **`#### Masquerade`**
  (rulebook) — the three trial rewrites the designer approved in chat:
  selling lines and doubled rules cut, "just"/"simply" and dash asides
  gone, the Support example's arithmetic stated right. **`### Gambling`**'s
  example names the noble the party distracts ("him" read as Carrick).
  Commit "Prose pass: Supporting, Costs and Commitment, Masquerade".
- **`# Quick Start Guide`** (rulebook) — rewritten and approved in chat:
  25 Skills, five under each Stat (it said "five Skills"); AP is for
  fights only; the suit bullet says a matching suit earns an Extra
  Success; new Good and Bad Luck bullet; Wounded and Downed spelled out.
  Commit "Prose pass: Quick Start Guide".
- **`## Spending Experience`** (rulebook) — rewritten and approved in
  chat: the cost rules in one paragraph, no parenthetical asides, "points"
  throughout (was "ranks" once), examples without the "2 x 2" sums. No
  rules change. Commit "Prose pass: Spending Experience".
- **`### Learning Techniques`** (rulebook) — rewritten and approved in
  chat: one rule a sentence (the Encounter sentence had three joined by
  commas), "you may learn" for "are able to be learned". No rules change.
  Commit "Prose pass: Learning Techniques".
- **`## Building a Character`** (rulebook) — rewritten and approved in
  chat: "To make a character:" for "The basics... are simple:", no
  "and/or" or "simply", "points" for "ranks". The designer confirmed any
  two backgrounds (two General is fine), and the Builder now allows
  that. Commit "Prose pass: Building a Character; any two backgrounds".
- **`## Calculated Statistics`** (rulebook) — rewritten and approved in
  chat: Cards Per Day says twice the total of Cunning and Mind (as the
  site computes it), every bullet a full sentence, no "five (5)". Still
  open: the rulebook says Rest Health, the sheet says Resting Health.
  Commit "Prose pass: Calculated Statistics".
- **`### Quick Creation References`** and both quick-creation guides
  (rulebook) — mostly the designer's own text, so wording kept; updated
  for 2 XP a Technique Level (the table said 3/6/9/12/15) and 9 Levels
  of Techniques instead of 6, so the guide still spends all 75 XP
  (Skills 29 + Stats 28 + 18); "ranks" made "points". Approved in chat.
  Commit "Quick creation: Techniques at 2 XP a Level, 9 Levels to spend".
- **`# The Basics`** (rulebook) — the two paragraphs Claude wrote (what a
  TTRPG is; Stats and Skills) rewritten and approved in chat; the rest of
  the section is from the designer's original rules doc and was left
  alone. Commit "Prose pass: The Basics".
- **`### Successes`** (rulebook) — rewritten and approved in chat: you
  want more than a bare pass, not the flip "calling for" it. Commit
  "Prose pass: Successes".
- **`### Gambling`** (rulebook) — rule paragraph rewritten, with the
  designer's own first sentence ("chosen **before** you flip the card");
  the Carrick example is from the original rules doc and kept. Commit
  "Prose pass: Gambling".
- **`### The Suit Pool`** (rulebook) — Claude's paragraph and the Hilde
  example rewritten and approved in chat; "Slowed always scales with
  Spades" was stale (the designer's own Browndog example below slows per
  Club). The opening paragraph and Browndog example are the designer's,
  kept. Commit "Prose pass: The Suit Pool".
- **`#### Persuasion`** (rulebook) — "targets Vigilant Defense in a
  social encounter" was stale since social encounters became checks
  against a GM difficulty; now lying is an attack against Vigilant
  Defense, per the adversarial-checks rule. Approved in chat. The 25
  "X is governed by [suit]" lines were checked against the Suit Pool
  list and the site: all agree. Commit "Prose pass: Persuasion".
- **Every `#### <Skill>` entry** (rulebook) — the "X is governed by
  [suit]" sentence is now its own paragraph, per the designer. Commit
  "Rulebook: each Skill's suit on its own line".
- **`## Techniques`** (rulebook) — the "Techniques can override the
  baseline" paragraph rewritten and approved in chat; "ranks" → "points"
  in the designer's Prerequisites paragraph. Commit "Prose pass:
  Techniques".
- **`## A Full Night’s Rest`** (rulebook) — the once-per-day paragraph
  rewritten and approved in chat; Draw Cycle wording matches Calculated
  Statistics. Commit "Prose pass: A Full Night's Rest".
- **`## Food and Exhaustion`** (rulebook) — the opening and bonus-meal
  paragraphs rewritten and approved in chat. Open: exhausted is still a
  flat -2 to flips, Speed and Defenses, unlike Wounded's Luck since the
  Common Effects pass; left for the designer. Commit "Prose pass: Food
  and Exhaustion".
- **`# Adventuring`** (rulebook) — Claude's second sentence replaced with
  the designer's wording ("In Combat, everyone takes turns acting, and
  measures their actions with Action Points.") and the semicolon split.
  Commit "Prose pass: Adventuring intro".
- **`### Making an Attack`** (rulebook) — intro without its dash aside,
  and the example moved from Jackal (no Melee points, a thrown weapon)
  to Browndog at her Level 1 Melee Skill Total of 6. Steps unchanged.
  Approved in chat. Commit "Prose pass: Making an Attack".
- **`## Traveling and Exploration`** and its subsections (rulebook) —
  rewritten and approved in chat: eight em-dashes gone, the example no
  longer wrapped in *asterisks* (the page showed them and missed the
  Example styling), Hanforth Scouts (Felix has no Survival). Open: how
  much more ground Pushing the Pace covers. Commit "Prose pass:
  Traveling and Exploration".
- **`## Social Challenges`** and its subsections (rulebook) — four dash
  asides and a semicolon out, example punctuation fixed, numbers
  rechecked. Approved in chat. The old `#### Disrespect` entry above no
  longer applies (that heading went in the social rework). Commit
  "Prose pass: Social Challenges".
- **`#### Materials`** / **`#### Time`** (rulebook) — rewritten and
  approved in chat; the several-Main-Types example is Carrick making
  Deft Gloves (Level 2, Metal and Precious; her Craft 6 is just enough)
  instead of the Level 5 Robes of the Elemental Lord, which need Craft
  10. Commit "Prose pass: Materials and Time".
- **`## Examples`** (Creating Items) — Enith's Level 3 Shadow
  Elemental-Forged Weaponry broke two rules (Shadow needs Level 4; Level
  3 needs Craft 8, she has 4). Now Carrick enhances her throwing knife
  with Shadowdraw (Level 1, Craft 4), final wording the designer's.
  Commit "Prose pass: Creating Items examples".
- **Bulk pass, Claude's own text** (designer, 2026-12-16: rewrite
  anything Claude wrote without their input). Glossary: Play, Opportunity
  Attack, Range, Repeat, [Fleeting], [Potion], [Mutagen], Protected,
  Ward, Weakness, Wounded, Interrupt; the social-encounter paragraphs in
  Frightened and Taunted removed (they described sides adding Pressure to
  each other, gone since the social rework). Rulebook: Moving (and its
  examples' numbers: Hilde's Athletics 8 both times, and Felix's
  impossible Athletics 12 replaced by a Slowed Hilde), Wounded, the Food
  harvest line, the one-use-per-trigger Interrupt sentence. Commit "Prose
  pass: bulk rewrite of Claude-only glossary and rulebook text".
- **`#### [Poison]`, `#### Pressure`, `#### [Trap]`, `#### Teleport`**
  (glossary) — the entries the designer had shaped, reviewed together and
  approved with their edits: the Trap's attacks "are made against the
  target's Vigilant Defense", and Pressure drops the remove-versus-ignore
  sentence ("the Rulebook I try to write for... what a player needs to
  understand to play the game"). Commit "Prose pass: Poison, Pressure,
  Trap, Teleport". This finishes the queue's pass; every entry above
  stays for the designer's own read-through.
- **The open items, settled by the designer (2026-12-16):** the sheet's
  name **Resting Health** is now the rulebook's too. **Wounded and
  exhausted are one condition, Exhausted** (glossary, rulebook Health and
  Food and Exhaustion, Quick Start, the sheet's badge, and every card
  that named Wounded): Bad Luck on all flips and Good Luck on attacks
  against you, from running out of Shallow Health or going without rest
  or food, not worse for having both. **Pushing the Pace** covers half
  again as much ground, pencilled in until the travel review. Commit
  "Exhausted replaces Wounded; Resting Health; Pushing the Pace".
- **Building a Character, Equipment** (rulebook) and **`[Spell]`**
  (glossary), 2026-12-25: one bullet on making items before the game
  begins, a short paragraph on ammunition, and two sentences on what a
  spell attack flips. The rulings are the designer's, the wording's mine.
  Commit "Rules: four answers from the Biscuits' questions".
