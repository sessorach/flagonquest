# THE TABEL weights — an audit

> **Note (2026-11-03):** the decisions in these notes are summarized in `design/DESIGNER_NOTES.md`. Mentions of `RULES_DESIGN.md` here point to `archive/design_docs_2026-11-03/RULES_DESIGN.md`; `GM_GUIDE_NOTES.md`, `IDEAS_BACKLOG.md` and `PROSE_REVIEW_QUEUE.md` are in `design/todo/`.

Where each of THE TABEL's 19 per-mechanic values actually comes from, one
by one. Companion to `balance.md` (aggregate balance notes and completed
passes), `archive/flagonquest_balance_notes_model.md` (what the Baseline/THE
TABEL/BALANCE tabs compute), and `balance_weights.csv` (a fast-lookup
index of the current value/status for every weight derived below, for
reference without scanning this file's prose) — this file is narrower and
more skeptical: for each weight, does the workbook actually show its
derivation, or is it just typed in? Started because the alchemy balance
pass leaned on these numbers without ever checking where they came from.

**Status key:**
- **Locked** — has a real derivation (a formula, or an explicit reasoned
  line in the workbook) that's been checked and holds up. Safe to keep
  using without revisiting.
- **Pencil** — reasoned out fresh this pass (not from the old workbook),
  agreed provisionally, but not battle-tested against real items yet.
  Comes with the actual math so it can be re-derived if the underlying
  assumptions change.
- **Plausible, not confirmed** — a reasonable reconstruction exists (the
  numbers line up with something real in Baseline), but the workbook
  never states the reasoning outright, so treat it as a good guess, not
  a fact.
- **Unexplained** — no formula, no reasoning line, nothing. A bare
  literal someone typed in.

**Before combining two weights (or applying a situational multiplier
from `balance_weights.csv`'s Situational Multipliers section) to derive
a new number, check both source rows' `Discount Baked In` columns
first.** If either one already reflects a probability discount (hit
chance, realization, frequency), don't apply that same dimension again
on top of it. This is exactly the bug the Resist correction below was
born from: Resist's formula multiplied an already-landed-hit count
(hit chance already resolved) by Damage's own rate (hit chance *also*
baked in) — the same discount counted twice. `balance_weights.csv` now
carries a `Derived From` column precisely so a check like that is a
quick lookup, not a re-derivation from scratch.

## Locked

- **Fudge Value = 1.** The anchor itself, by definition — 1 value ≈ +1
  to a flip.
- **Acc/Def = 1.** Not independently derived, doesn't need to be: a flat
  Accuracy or Defense bonus *is* a +1-to-a-flip effect, which is
  literally what Fudge Value means. The most self-evident number in the
  whole table.
- **Health = 4.** `Baseline!C5`, an explicit formula: `Damage(2) ÷
  average hit chance(0.5) = 4` — "if damage is worth 2, and the average
  attack misses half the time, confirmed health loss is twice that."
- **Debuff = 1.** Traces to `Baseline!C17`, "Harried value" = 1.0,
  reasoned explicitly: "Harried reducing defense against 1 attack to
  follow, OR alternate defense being ~1 lower." Harried became the
  calibration point for the whole generic Debuff bucket every other
  stacking status effect (Crippled, Slowed, Vulnerable, Bleeding,
  Necrotic, ...) gets lumped into. Worth remembering this bucket is
  coarse — see the alchemy ledger's notes on Bleeding/Necrotic for where
  that coarseness actually mattered.
- **Gold = 1.5.** Reciprocal of `Baseline!C43`, "Value / Gold ratio" =
  2/3 → 1 ÷ (2/3) = 1.5 exactly. This is a real, checked match, but only
  pushes the question back one level: nothing in the workbook explains
  where 2/3 itself comes from either. Locked as "internally consistent,"
  not as "independently justified from first principles."
- **Damage = 2.** Confirmed directly: it's Health(4) × average hit
  chance(0.5) exactly — the same formula that derives Health, just run
  in reverse. Also confirmed on intent, not just arithmetic: Damage
  prices a *contingent* point of harm (an attack that has to land, ~50%
  baseline), always **before** Resist — Resist is a separate, later
  reduction applied at the point damage resolves, not something baked
  into the granting item's own value. **A guaranteed point of harm that
  bypasses the attack roll entirely prices at the full Health rate (4),
  not Damage's discounted rate (2)** — same idea as pricing it as
  negative Shallow Health. Two different weights for "a point of harm,"
  depending on whether a roll stands between it and the target; picking
  the wrong one is the most likely way to mis-score a new item.
- **Autoswing = 5.5.** Confirmed directly: not a "hit-chance discount
  removed" mechanic at all (the earlier "guaranteed hit" reading was
  wrong) — it's the bundled credit for a Technique or item that *grants
  an attack as part of a larger effect* (Battle Maneuver's base "make a
  weapon attack," before any chosen Features add more on top, is the
  live example — this weight is not a leftover with nothing depending
  on it). Equals `Baseline!C16 + C17` exactly: the value of one typical
  attack (damage, discounted for the normal ~50% hit chance) plus the
  Harried stack any attack applies against a target who Parries or
  Dodges it — "basically just the value of an attack... plus a stack of
  Harried," in the designer's own words. Doesn't change the earlier call
  to drop this credit from current Grenades (they don't grant a *bundled
  extra* attack, the Grenade *is* the attack, already priced through
  Damage directly).
- **1 AP = 2.75** (down from the old sheet's unexplained 3). Confirmed
  on the underlying logic, not just the arithmetic: "AP is a restriction
  on everything you can do in combat... very few things grant AP
  directly, as is intended; so this value is used to basically just say,
  how valuable does this need to be considering I could just attack" —
  in the designer's own words. That's a direct statement of the
  opportunity-cost framing: 1 AP's value is what you gave up by *not*
  spending it toward another attack. Attacks come in whole 2-AP chunks
  (you can't attack a fraction of a time — a turn free of movement needs
  can go all-in on 2 attacks, which is exactly why ranged characters who
  don't need to close distance can be so consistent), so the rate is
  `(value of one attack, 5.5) ÷ (its AP cost, 2) = 2.75` — the most
  direct reading of "what does 1 AP cost me if I spend it elsewhere
  instead of attacking." The whole alchemy ledger (every Potion/
  Grenade/Poison, all costed at `AP:-2`) has been recomputed under this
  — a uniform +0.5 Value/Net shift across 32 rows, since only the AP
  term changed.
- **Protected = 3** (`= 4 × 75%`), promoted from "asserted" to confirmed.
  First had to resolve a real mechanical ambiguity: the rule text
  ("prevent 1 Health loss for each stack... then remove that many
  stacks") could be read as burning *all* current stacks on the first
  Health-loss event regardless of size, or as banking the unused
  remainder. Confirmed by the designer: it's the latter — a Health-loss
  event only consumes `min(stacks, incoming loss)`, leaving the rest for
  a future hit, and it applies to *any* Health loss (Bleeding ticks
  included, not just attacks). That makes Protected behave like a real
  banked shield, not a use-it-or-lose-it burst. Simulated the actual
  mechanic across a full 5-round encounter (Baseline's own enemy taper/
  attack-rate, ~2.25 avg damage/hit, 0.5 hit chance) at three targeting
  assumptions — how much of the party's total incoming hit volume lands
  on the Protected-holder specifically:
  - Generic/untargeted (1/4 share, same as any other party member):
    49-61% of granted stacks' value realized, depending on stack count.
  - Moderately focused (1/2 share — roughly double an average party
    member's hits, matching a tank/Taunt-adjacent build): 74-84%.
  - Fully taunted (100% share): 93-97%.

  Real grants run 1-4 stacks per use (Brace = 3, Fortifying Concoction =
  4, Strength from the Slain = 3, Skin of Stone scales with Meditation),
  and per the designer's own recollection — "I was estimating a
  character using Protected would take more hits than average, in the
  same vein of assuming some synergy or strategy" — the intended
  baseline was the moderately-focused case, which lands at 74-84% across
  that realistic stack range: an almost exact match to the workbook's
  original 75%. The number holds up under an actual simulation of the
  real (bank-partial) mechanic, not just an asserted split.

## Shallow/Deep HP and Heal — Locked, but easy to get backwards

The `Health` tab has real prose reasoning that never made it into
`archive/flagonquest_balance_notes_model.md`, and the relationship *inverts*
between max-HP and healing — worth its own callout since it's a genuine
trap:

- **More max Deep HP = 4/point.** "1 Max Deep HP is worth 4, it's sort
  of an effective point of healing and it doesn't need to be healed to
  be effective at first, and you save a card."
- **More max Shallow HP = 5/point** — worth *more*, not less, than Deep,
  because it's easier to top back up at rest: "it's a bit easier to heal
  up with end of day healing so it has less of a restraint on your
  cards."
- **Healing Deep Health = 5/point, healing Shallow = 4/point** — the
  *opposite* ranking from the max-HP case, since Deep Health is the
  scarcer resource to actually restore: "Health is worth 4, but if it's
  Deep Health in addition to being a bit restricted we tack like an
  extra 1 value on that."

So: bigger Shallow pool > bigger Deep pool, but healing Deep > healing
Shallow. Both directions are reasoned, just easy to mix up if you're not
looking at the actual quote — flagged here so nobody has to re-derive it
under pressure mid-pass the way the alchemy ledger almost did.

## Pencil (reasoned fresh this pass, not from the old workbook)

- **Good Luck = 2.2.** Rulebook: Good Luck flips an extra card and keeps
  the higher. Exact expectation of 2-card-take-highest, drawing from a
  real 52-card deck (13 ranks × 4 suits, without replacement): **9.196**,
  against a 1-card baseline of 7 exactly — a marginal of **2.196**,
  rounded to 2.2. Checked against 55 actual "Good Luck" grants across
  `items.csv`/`techniques.csv`: only 4 (~7%) grant more than one stack at
  once, so pricing the *first-stack* marginal is the representative case,
  not some blend across the full (steeply diminishing — 2.2 → 1.1 → 0.66
  per successive stack) curve. A flat per-stack rate is already
  structurally generous toward the rare multi-stack grants (it prices
  them linearly, but the real curve is concave), so 2.2 already leans
  slightly generous on its own without needing a separate round-up.
  Lands within ~10% of the model's own Extra-Success anchor (2, fixed by
  Gambling's cost) — a decent independent cross-check.

  ### Correction: Good Luck = 2.4, crediting the Suit Pool

  The 2.196 above only prices the numeric "keep the higher card" benefit
  and misses a second real effect: per the Suit Pool rule ("any cards
  flipped for Good or Bad Luck... combine to determine the total suit
  pool"), **both** cards drawn for a Good Luck flip count toward the
  suit pool, not just the kept higher one. With 2 cards drawn without
  replacement from a 52-card deck, `P(at least one matches a given
  suit) = 1 − (39/52)(38/51) ≈ 44.1%`, versus 25% (13/52) for a single
  card — a **+19.1 percentage point** jump in the odds of an Extra
  Success from a suit match. Since Extra Success is the model's own
  Locked anchor (2 value, fixed by Gambling), that's worth
  `0.191 × 2 ≈ 0.38` additional expected value per flip, *if* the flip
  is one where Extra Successes actually matter.

  They don't always: Extra Successes only do something on flips that
  "call for more than a bare pass" — attacks (bonus damage) and
  extended-effort checks — not a plain pass/fail check, where a suit
  match is wasted. There's no way to derive the real split precisely,
  so this applies a **50% discount** to the raw 0.38 credit (the same
  kind of judgment call as Card's premium below, or Harried's "on
  average one extra attack benefits" reasoning) — `0.38 × 0.5 = 0.19`.

  **Good Luck = 2.196 + 0.19 = 2.39, rounded to 2.4.**

  This barely moves the 51 existing single-instance Good Luck grants
  (Technique-level, usually exactly one flip), but matters more for
  long-duration grants covering many flips over their active window
  (e.g. Liquid Charisma) — those get re-priced as `(relevant flip
  count) × 2.4`, not a flat per-grant bump.

  Two follow-ups this surfaces but doesn't resolve:
  - **Pressure/Bad Luck (2.2, mirrored off Good Luck)** should, by the
    same logic, move the *other* way: both cards from a Bad Luck flip
    also feed the *target's own* suit pool, so the same probability
    bump partially offsets the imposed penalty rather than adding to
    it. Not re-priced here — flagged for a dedicated pass.
  - **Card (2.7)** is floored on Good Luck's old marginal, and a hand
    card played for a flip also joins that flip's suit pool the same
    way, so its floor likely deserves the same bump (~2.9). Not applied
    here since nothing downstream needed it yet.
- **Card (drawn/from hand) = 2.7.** Floor is Good Luck's own marginal
  (2.2): playing a hand card to replace an already-flipped result, on
  your own flip, immediately, is mechanically identical to Good Luck's
  "flip an extra, keep the better" — same expected-value math, just with
  full information instead of blind. Above that floor, a hand card
  carries real option value Good Luck doesn't: timing (save it for
  whichever future flip actually needs it), targeting (spend it on an
  ally instead), and a Suit Pool fallback if it never gets used as a
  replacement at all. That premium isn't a computed number — genuinely a
  judgment call — landed on 2.7 (a ~23% premium over the 2.2 floor) as a
  middle point between the bare floor and the old sheet's unexplained
  3.05.
- **Turn-order adjustment = 1.0/place shifted.** New this pass — several
  existing Techniques already shift a creature's position in turn order
  (`Backfoot`, `Alacrity`, `One Eye Behind You`, `Heroic Inspiration`),
  but none were ever priced against THE TABEL. The mechanic doesn't
  create a beneficial window on its own; it lets you choose *who* gets
  to act inside one that's already open (a debuff just landed, an enemy
  about to go down, denying an enemy a reaction before the board
  reshapes) — the same fundamental shape Harried's own value already
  covers, where the payoff depends on whichever attack happens to land
  inside the window, not a guaranteed numeric swing. Priced as a
  judgment call at roughly half of Good Luck's revised marginal (2.4),
  reasoning it as "sometimes decisive, often marginal" — Good Luck
  improves the flip it's attached to every single time, a turn-order
  shift only pays off when an exploitable window actually exists.
  Deliberately left **linear and uncapped** for now — a real cap almost
  certainly exists once a shift is large enough to guarantee "first in
  the round" for a typical party+encounter size, but per the designer,
  worth seeing how the flat rate reads across a few more real items/
  Techniques before deriving one from first principles rather than
  guessing. Guaranteed: Yes (nothing gates the shift itself on a flip).
- **Concession/Pressure = 2.2 (matches Good Luck).** Current rules:
  "party has Bad Luck on Statements equal to their current Pressure" —
  Pressure literally *is* imposed Bad Luck, not a separate mechanic. Bad
  Luck flips an extra card and keeps the *lower* one. Checked the
  combinatorics: `E[min of 2 draws]` = 4.804, and `7 − 4.804 = 2.196` —
  **exactly** the same magnitude as Good Luck's own marginal (2.196), not
  approximately — the uniform 1–13 distribution is symmetric around 7, so
  the harm from taking-the-worst-of-2 and the benefit from
  taking-the-best-of-2 are identical by construction. The old sheet's
  `=5/2` (2.5) was close but had no stated reasoning; this pass replaces
  it with the same number as Good Luck, on a real derivation rather than
  a coincidence of proximity.
- **Sift = 0.60/card** (down from a naive first pass at 1.62 — see
  below for why the two differ). Sift's rule ("look at X cards, send
  each to the bottom of your deck or the discard, then shuffle") looked
  like it shouldn't do anything at first — you're not choosing to keep a
  good card on top, every viewed card gets moved. The key detail: "then
  shuffle your deck" means a card sent to the bottom doesn't stay there,
  it gets reshuffled randomly back in. So the real choice per card is
  binary — discard it (removed until the discard pile eventually
  reshuffles back in) or let it rejoin the deck at random — which is
  exactly the "stack the deck" mechanism: discard the low cards
  (confirmed by simulation that "discard ≤ 7" is within noise of
  optimal, matching the stated player heuristic exactly), keep the high
  ones circulating. Simulating that (500k trials, discarding ≤7 and
  reshuffling the rest) gives a **true long-run value of ~1.62/card** —
  the total bonus delivered across every future draw until the
  post-Sift deck is fully exhausted, which holds constant (1.61–1.62)
  regardless of how deep into the deck you already are, and only decays
  gently under repeated back-to-back use (1.62 → 1.42/card by the 5th
  consecutive application, thanks to each rank having 4 copies in a real
  deck — much gentler than Good Luck's stacking curve).

  But 1.62 is a *lifetime-of-the-deck* number, and THE TABEL's default
  scoping is per-encounter (or per-day for daily-cadence effects, see
  `balance.md`'s corrected Target convention) — not "eventually, however
  many days that takes." Rescoping to what actually lands within one
  adventuring day (~18 draws — 1.5 attacks/turn × 5 rounds × ~1.55
  combats/day from Baseline, plus Reflex/defensive/misc flips) gives
  **~0.60/card**, verified by simulation rather than estimated. That's
  the number to actually use in the ledger for anything gated to a
  daily cadence; a Sift effect with a different natural window (e.g.
  gated to a specific in-combat condition) would need this same
  simulation re-run for whatever window applies to it instead — this
  isn't a universal constant the way Damage or Health are.
- **Hand Filtering (draw + discard) = 1.66/card.** New this pass,
  surfaced while designing Worry Token's (Neck) Spades effect: "draw 1
  card, then discard the worse of it and your current worst hand card."
  Not the same mechanism as Sift (there's no reason to ever choose
  "bottom" over "discard" once a card is already sitting in your hand
  and known to be bad — Sift's bottom-vs-discard choice only matters for
  an unseen top-of-deck card you're trying to bias for the future), so
  this gets its own rate rather than reusing Sift's.

  The real question is what a "hand card" is actually worth holding for
  future use, and per the designer, that isn't a flat average across
  1-13: below rank 9, a card only really serves as generic
  Technique-discard fuel, and any card works equally well for that — so
  gaining "another" sub-9 card has no marginal value at all, since you
  already have plenty of interchangeable fuel. Only rank 9+ is a card a
  player would actually hold and look for a chance to sub into a flip.
  That's `5/13` of draws (ranks 9-13, 4 copies each, 20 of 52 cards).

  Below that threshold, drawing and discarding is a pure wash — you'd
  just discard the useless draw and keep your hand exactly as it was,
  no cost either way. At/above it, you get a card worth holding — but
  its value isn't simply "the rank-9-13 average (11) minus the 7
  baseline" (a naive +4), since you don't just blindly sub it into your
  *next* flip regardless — you keep whichever is higher, the held card
  or your natural flip, same "keep the max" logic as Good Luck/Card. So
  the real marginal value is `E[max(held card, natural flip)] − 7`,
  computed exactly against a real 52-card deck (the held card removed
  from the pool) for each possible held rank:

  | Held card | E[max(held, natural flip)] |
  |---|---|
  | 9 | 9.78 |
  | 10 | 10.47 |
  | 11 | 11.24 |
  | 12 | 12.08 |
  | 13 | 13.00 |

  Averaging across the 5 equally-likely held ranks (conditional on
  clearing the ≥9 bar) gives **11.31**, so the marginal value of holding
  a known rank-9-13 card is `11.31 − 7 = 4.31` — a touch above the naive
  +4, since a held 9 or 10 still occasionally rides along "for free" on
  a better natural flip rather than ever actively costing you anything.

  **Full rate: `Value = (5/13) × 4.31 ≈ 1.66/card`.** This is a general,
  reusable benchmark for any "draw + discard" hand-filtering mechanic,
  not just Worry Token — record it in `balance_ledger.csv`'s `Grants`
  column as `HandFiltering:N` (N = cards drawn-and-filtered), same
  convention as `Card:N`/`GoodLuck:N`. Re-derive the threshold/marginal
  if a mechanic ever changes the "won't sub in below rank X" cutoff or
  the card range itself.
- **Speed = 0.55/point** (Agility 3, i.e. Speed 4, agreed as the
  representative baseline for most movement). Not a mechanic THE TABEL
  currently has a row for at all, despite real items granting flat Speed
  (Feathered Sandals, Slipstream Sandals, and others) — added here since
  Push and Difficult Terrain both turn out to be priced off of it.
  Derivation: 1 Move action costs 1 AP and covers up to Speed meters, so
  the value of +1 Speed is the AP saved covering the same ground —
  `(1 AP's value) ÷ (Speed + 1) = 2.75 ÷ 5 = 0.55`. (Corrected from an
  earlier pass's 0.6 — that used 1 AP's *old*, pre-correction value of 3;
  nobody re-ran this formula after 1 AP itself got Locked at 2.75. Caught
  during the buff/debuff review below, since Hasted/Slowed both mirror
  this rate.)
- **Push = 0.55/meter.** Directly Speed's own per-point rate — a Push is
  forced movement, priced the same as any other meter of movement.
- **Difficult Terrain — non-linear, hard-capped at 2 degrees (Agility
  3/Speed 4 baseline), not 0.55/degree.** The original derivation
  treated each degree as flatly adding 1 extra meter of Speed cost,
  priced at Speed's own per-point rate — but that misses the rule's
  actual floor: "a character can still move at least 1 space [crossing
  Difficult Terrain]... no matter how many degrees of Difficult Terrain
  there are" (`glossary.md`). A move action covers `floor(Speed /
  (1 + degrees))` meters, minimum 1 — at the Speed-4 baseline that
  bottoms out at exactly 1 meter/move action once degrees reach 2, and
  stays there for any higher degree, the same hard-cap shape every
  stacking Debuff-bucket keyword below ended up with. Re-derived as the
  AP-equivalent cost of covering the same ground a free move action
  would have: `value(degrees) = (Speed ÷ throughput(degrees) − 1) ×
  1 AP's value (2.75)`.

  | Degrees | Meters/move action | Value |
  |---|---|---|
  | 0 | 4 | 0 |
  | 1 | 2 | 2.75 |
  | 2 | 1 | 8.25 |
  | 3+ | 1 | 8.25 (capped) |

  **Guaranteed: Yes** — unlike Damage or Push, nothing gates this on an
  attack roll; a placed hazard just sits there, so no hit-chance
  discount applies. Whether a given creature actually crosses it during
  the encounter is a separate, item-specific question — same shape as
  Necrotic's own "does the trigger condition come up" uncertainty —
  handled through each granting item's own Rate of Use, not folded into
  the weight itself. Difficult Terrain is still usually granted as a
  *zone* effect that can catch more than one creature, so the per-degree
  Value above gets multiplied by however many creatures the item's own
  estimate assumes get caught — same AoE-estimation uncertainty flagged
  for Hellfire Bomb/Thunderclap, now compounded with a curve that can
  swing by 3x between one degree and the next, so that creature-count
  estimate matters more here than it did under the old linear rate.
- **Resist — a different value per damage type, not one shared rate.**
  THE TABEL never had a Resist row at all, despite 7 current Masterwork
  items granting it. This is explicitly out of scope for base weapon/armor
  Resist — those are "designed to fit the assumptions" directly and don't
  get run through this model — it's only for *bonus* Resist a Masterwork
  item or consumable grants on top of that.

  Resist prevents 1 point of damage on *every* future hit of that type
  for as long as it's active (not a one-shot like Protected), so its
  value is `4 (the guaranteed-harm rate, matching Health's own — see the
  correction note below) × how many hits of that type actually land`.
  "How many hits of that type land" needed two inputs with no existing
  derivation: **how often each damage type shows up**, and **total hits
  landed per player per encounter** — worked out from Baseline's own
  existing combat math (10 enemy-rounds/fight × 1.5 attacks/round, split
  across a 4-player party, at 50% hit chance ≈ **1.875 hits/player/
  encounter, any type**) rather than a new guess.

  The first input went through a real correction. The initial pass used
  the designer's *enemy headcount* rule of thumb directly as a stand-in
  for damage share: 3 in 4 enemies Physical-only, 1 in 4 elemental, Fire
  twice as common as Frost/Brilliant/Shadow individually (Fire 10% of
  all enemies, each other element 5%). On review, that overstates
  Physical and understates the elements — an elemental-relevant fight
  isn't split evenly by headcount, because the elemental-damage enemy
  tends to be the fight's actual main damage dealer (a mage lobbing
  fireballs), while the physical enemies alongside it skew tank/
  disruptor and contribute comparatively little. Corrected model, per
  the designer: an encounter is elemental-relevant about half the time
  (unchanged), Fire is twice as likely as each other element *within*
  that half (unchanged), but *within* a relevant encounter, that element
  now accounts for **two-thirds of the fight's total damage**, not just
  its headcount share. Averaged across all encounters (elemental and
  not), that resolves to exact clean fractions: **Physical 2/3 of all
  damage, Fire 2/15, Frost/Brilliant/Shadow 1/15 each** (down from
  Physical's old 3/4, up from Fire's old 1/10 and the others' old 1/20).

  Combining those with the same formula (using the corrected guaranteed-
  harm rate of 4, not the hit-gated Damage rate of 2 — see the double-
  discount correction below): **Physical Resist = 5.0/point**, **Fire
  Resist = 1.0/point**, **Frost/Brilliant/Shadow Resist = 0.5/point
  each**. Physical is worth **5×** Fire and **10×** a non-Fire element —
  still clearly the better overall pick (per the designer: "that doesn't
  mean physical resist isn't still better" — it's relevant in *every*
  fight, not just the ones featuring that specific element).

  **Correction: Resist was double-discounting the hit-chance, exactly
  the bug the Damage-weight clarification below exists to prevent.**
  The formula above originally used `Damage's own weight (2, mirroring
  granting vs. preventing a contingent point of harm)` as the
  per-hit-landed multiplier — but "hits landed" (the 1.875 figure) is
  *already* a landed-hit count, with the 50% hit-chance discount baked
  in at derivation time (see below). Damage's own weight of 2 is
  *also* a hit-chance-discounted rate. Multiplying an already-landed-hit
  count by an already-discounted per-point rate discounts the same miss
  chance twice. Caught by the designer directly: once an attack has
  landed, a point of Resist prevents a *guaranteed* point of Health
  loss, priced at the guaranteed rate (4) — not Damage's contingent rate
  (2), which is for uncertain-whether-it-hits situations "hits landed"
  has already resolved. Every Resist rate above doubles cleanly as a
  result (the share and hit-count terms are untouched, only the
  multiplier changes) — previously Physical 2.5, Fire 0.5,
  Frost/Brilliant/Shadow 0.25 each.

  This ripples through every already-priced Resist-granting item in the
  Torso Masterwork pass — see `balance_ledger.csv` and `balance.md`'s
  Torso pass section for the corrected Nets (Elemental-Resistant Armor,
  Robes of Resilience, Robes of the Elemental Lord) — and through Ward,
  whose flat-Resist component inherits this rate directly (Elemental-
  Attuned Tincture, Spellblade's Sipper, Elemental Warding Band), all
  recomputed in the same pass. The open question about *why* Resist
  read as underpowered even before this fix still stands, separately: it
  might mean these items are genuinely under-leveled for what they
  deliver, or it might mean a pure expected-hits model is missing
  something real about Resist's value (burst/spike protection in a
  single big hit, not just average damage over time) — worth revisiting
  now that the more mundane double-discount explanation is resolved.

  This same correction feeds directly into **Ward** (Fire/Frost/
  Brilliant/Shadow Ward) — see its own writeup below in the Debuff
  bucket section for the full derivation, including a rule change (the
  flat bonus doubled from +1 to +2 Resist) made alongside this fix. The
  burst/spike-protection blind spot flagged just above applies to Ward
  too, since it inherits Resist's rate directly — still genuinely open,
  unlike Ward's other two questions (magnitude scaling, per-application
  value) which are now resolved.

  **Clarification, caught during the Potion buff-cluster pass (and the
  origin of the Resist fix above):** the `2` in "Damage's own weight (2,
  mirroring granting vs. preventing a contingent point of harm)" is
  already the price of a *hit-gated* point of damage — it has the ~50%
  on-hit discount baked directly into the rate itself, not applied
  separately at the aggregate "how many hits land" step. A
  **guaranteed, unconditional** point of harm (no attack roll gating it
  at all) prices at double that — **4**, matching Health's own full rate
  (same reasoning Bleeding's guaranteed per-tick Health loss uses to
  justify pricing at 4, not 2). Don't discount the `2` rate a second
  time for "this only matters on a hit" — that's already priced in.
  (First got this wrong pricing Warmage's Draft's elemental-conversion
  effect — walked it back once caught there, but didn't retroactively
  check Resist's own formula for the same mistake until the designer
  flagged it directly while reviewing a new Torso item.)

## Pricing a fresh attack from scratch (Grenades, Battle Magic, and similar) — Resist placeholder + universal Harried + Autoswing as cost

Distinct from the Locked "Damage is priced before Resist" rule above —
that rule governs *modifying* an existing attack (Extra Success and
similar), where a real weapon's own baseline already implicitly clears
Resist. A standalone attack built from scratch (a Grenade, or a spell
like Battle Magic) has no such implicit weapon baseline, so it needs a
different anchor:

- **Resist placeholder**: assume the target's relevant Resist equals the
  granting character's own investment in the matching stat — **Body 3**
  (the same representative baseline used everywhere else this session)
  for a fixed/non-scaling item, or the caster's actual stat for
  something that scales with it. Physical damage assumes the full
  baseline (**4** = Body 3 + 1 armor); elemental damage skips the armor
  term (**3** = Body 3 alone) — the same "+1 elemental credit, assuming
  ~1 Physical Resist from armor that elemental typically bypasses"
  convention as before, just expressed as a smaller subtraction rather
  than a bonus addition. `margin = raw Damage − Resist placeholder`,
  priced at Damage's own rate (2/point) — **not** discounted again for
  hit chance, since Damage's own weight already has that baked in.
- **Universal Harried credit**: any attack against Dodge/Parry applies
  Harried once, "regardless of the attack's result" (`rulebook.md`) — so
  a fresh attack gets **+1**, flat and guaranteed (not hit-gated), same
  as Autoswing already bundles into its own definition for a *granted*
  attack.
- **Autoswing (5.5) subtracted as the flat opportunity cost** of not
  just attacking normally instead — this replaces a flat AP charge for
  anything that's genuinely a stand-in attack (not doubled for AoE,
  since you only gave up *one* attack regardless of how many targets the
  substitute effect hits).
- **AoE doubles the margin** (not the raw Damage before subtracting the
  Resist placeholder), and doubles the universal Harried credit too
  (each assumed target rolls their own Defense) — but does **not**
  double Autoswing, which stays a flat, single opportunity cost.

Confirmed against the full Grenade batch (see `balance_ledger.csv`, IDs
I028-I036 and I207) — every item in that category was recomputed under
this model this pass. Any bespoke debuff a fresh attack grants on top of
Damage still uses its own per-keyword curve from the Debuff bucket
below, discounted ×0.5 if it's delivered via that same attack roll
(guaranteed value once landed, same convention as everywhere else) —
separate from Damage's own already-baked-in discount, and never applied
to Autoswing.

### Harried = 1/stack, linear, hard-capped at 6 — no multi-turn accrual, decays all-at-once

"For each stack of this, you suffer a -1 penalty to Dodge and Parry
Defense. At the end of your turn, remove all stacks of Harried you
have" (`glossary.md`) — structurally closer to Vulnerable than to
Crippled/Bleeding (both push the *attacker's* hit chance toward 100% by
knocking down a Defense; Vulnerable hits Vital/Mental/Instinct, Harried
hits Dodge/Parry), so it shares Vulnerable's exact saturation point: a
flat -N zeroes the gap to 100% against the baseline ~53.8% hit chance
at **6 stacks**.

But the decay itself is genuinely different from every other keyword in
this bucket — a flat magnitude that lasts until the *afflicted
creature's own next turn ends*, then wipes entirely, not a 1-per-turn
taper. More stacks buy **zero extra duration**, only a deeper Defense
penalty during one fixed window — so there's no multi-turn window to
sum over, and none of Crippled/Vulnerable's peak-then-decline per-stack
shape (that shape is an artifact of their multi-turn accrual, which
doesn't apply here).

That window realistically covers about **1 follow-up attack on
average**, per the designer — "any time someone applies Harried that
one extra attack gets to benefit from it... sometimes it's 2, sometimes
they're the last person to attack" — which matches the original
Debuff=1 single-stack calibration exactly (Baseline's own "reducing
defense against 1 attack to follow"). With no multi-turn accrual to
bend the curve, this stays **linear** straight to the cap:

| Stacks | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
|---|---|---|---|---|---|---|---|
| Value | 1 | 2 | 3 | 4 | 5 | 6 | 6 (capped) |

Checked against the two current Grenades granting *bonus* Harried on
top of the universal on-attack credit: Thunderclap-in-a-Jar's 4
post-AoE stacks and Quartz Tincture's 2 stacks are both well under the
6-stack cap, so this curve doesn't actually change either item's
existing numbers — it's numerically identical to the flat rate they
were already using in that range. What it does resolve: confirms
there's a real ceiling (value 6, or 3 once halved for the standard
on-hit contingency) on how much *any* item can extract from Harried
alone. That's well short of what a whole item's budget needs even at
Level 1-2, so a genuinely "Harried-forward" item (Quartz Tincture's
planned redesign) still needs a real Damage or other component to carry
most of its budget, with Harried as a secondary, flavorful lever rather
than the primary one — not a flaw in the curve, just a hard limit on
what a defense-penalty-only mechanic can be worth on its own.

## Pricing a menu of stacking-debuff Features — assume reasonable concentration, not a uniform spread

A distinct question from any single keyword's own curve above: several
Techniques (Battle Maneuver `T072`, War Magic `T120`, Social Maneuver
`T057`, and any future one shaped the same way) hand the player a pool
of Feature points to freely divide across a menu of options, several of
which stack the *same* keyword the harder you invest in them (Battle
Maneuver's Hamstring grants Slowed X + suit, where X is however many
points went in). Pricing that menu by checking "what's 1 point worth in
isolation" understates it — per the designer, a player looking at this
menu doesn't spread evenly across every option, they see an attack that
can Slow someone and put a *real* number of points there, because
that's the obvious, intuitive move, not a min-maxed one. **Price the
menu assuming that — a player concentrating a reasonable few points
into one synergistic option — not a uniform 1-point-per-feature spread,
and not a maximally-optimized dump into whichever single option has the
highest ceiling either.**

Concretely, using the ×0.5 hit-discount from the fresh-attack model
above plus each keyword's own `value(n)` curve (n = points spent + an
assumed 0.25 expected suit bonus), realized Value per point spent looks
like this at a few different concentration levels:

| Feature (keyword) | 1 pt | 2 pt | 3 pt | 4 pt | 6 pt |
|---|---|---|---|---|---|
| Wing Clip (Crippled) | 1.12 | 1.41 | 1.75 | 2.06 | 2.38 |
| Hamstring (Slowed) | 0.82 | 1.03 | 1.28 | 1.48 | 1.39 |
| Battering (Bleeding) | 2.50 | 2.12 | 1.71 | 1.39 | 0.98 |
| Distracting (Taunted) | 1.38 | 1.24 | 1.19 | 1.17 | 1.10 |
| Harrying (Harried) | 0.62 | 0.56 | 0.54 | 0.53 | 0.50 |

**These shapes aren't interchangeable, and "concentrate" doesn't mean
the same thing for each one** — this is the real payoff of checking
each keyword's own curve instead of applying one flat multiplier:
- **Crippled/Slowed/Taunted compound** (continuously-active,
  multi-turn-window keywords) — per-point value *rises* with
  concentration, up to each one's own saturation point (Slowed peaks
  around 4 points, right where its own hard cap sits; Crippled keeps
  climbing all the way past 7). A player who wants to invest in one of
  these is *rewarded* for going a few points deep rather than spreading
  thin.
- **Bleeding tapers the opposite way** — its own stacking cap (~12
  total, geometric taper past 2 stacks) means concentration actively
  *hurts* per-point efficiency. The intuitive move here is the
  shallow one (1-2 points), not a deep dump.
- **Harried stays flat and low regardless of concentration** — it has
  no compounding shape to reward investment in the first place (a
  previously-known limit, see its own section above), so no amount of
  "reasonable concentration" rescues Harrying's own per-point rate.

**Working target: ~1.0 realized Value per Feature point**, landing
roughly in the middle of what a player reasonably investing 2-4 points
into one compounding option (Crippled, Slowed, Taunted) actually
realizes — not the isolated 1-point number, and not the fully-optimized
ceiling either. Use this table (or the same method applied to whichever
keyword is actually in question) as the working check for any Feature's
own point cost, rather than assuming every Cost-1 Feature is
interchangeable — Harrying's flat ~0.5-0.6 across the board and
Battering's inverted taper are both real, keyword-driven deviations
from the target, not review misses to force back to 1.0 by re-costing
alone.

## Cover — priced as the cost of avoiding it, not the raw penalty

Heavy Cover "gives Bad Luck twice on attacks against Dodge or Parry, as
well as flips to see you" (`rulebook.md`). Bad Luck's single-instance
value is already Locked at 2.2 (worst-of-2-draws card math); Heavy
Cover's "twice" is the marginal value of a *second* application on top —
worst-of-3-draws instead of worst-of-2, same real 52-card-deck math:
`E[min of 3] = 3.706`, against the same 7 baseline, giving **3.29/
instance** (up from 2.2, but not dramatically — most of Bad Luck's own
bite is already in the first application).

That per-instance number is a **ceiling, not the actual price**. Heavy
Cover from a persistent zone effect (a smoke cloud, not a one-shot
attack) applies to *every* attack and *every* perception flip against
the covered target for as long as the zone lasts — eating that
repeatedly, every turn, for a whole encounter is obviously worse than
just repositioning once to get a clean shot/view. A rational target
always takes the cheaper option, so the value the party actually
extracts is **the cost of that one relocation**, not the underlying
penalty's own math — same "compulsion with an escape hatch, priced at
whichever is cheaper" logic as Taunted/Frightened above, just with
movement as the escape hatch instead of a different attack target.

There's no formal in-system rule for "cost to route around an obstacle
of size X," so the relocation cost is a judgment call per use case (same
footing as Card's premium-over-Good-Luck's-floor) — priced in AP-
equivalent terms (1 AP = 2.75) based on how disruptive the specific
zone's size/duration realistically is. Confirmed against Smokejar (a
wide, ~3-meter-radius cloud that lingers for the whole scene): the
designer's own estimate is **at least one enemy loses 2 move actions**
repositioning to stay in effective range, so **5.5** (2 × 2.75) is the
number used there — comfortably under the 3.29-per-instance ceiling
(and its per-turn repeated cost, which is far higher still), consistent
with "so strong it basically never actually applies." A smaller or
shorter-lived Cover zone would need a smaller relocation estimate, the
same way Sift's value changes with its actual usage window.

## AoE multiplier — 2x enemies-hit assumption, ×0.8 realization discount, net 1.6x

The designer balances area-effect Grenades (Hellfire Bomb,
Thunderclap-in-a-Jar) assuming **2 enemies hit** — deliberately bad
value against a single target, above-rate against 3+ — a real,
confirmed calibration point, not re-litigated here. But taking that at
full, undiscounted face value ignores a genuine tactical cost pure
single-target damage doesn't have: an area effect is unconditional (it
can't be aimed to skip an ally standing in the blast) and inherently
harder to land a clean 2-enemy cluster with than simply pointing a
weapon at one chosen target. That's a real downside with no cost
attached anywhere in the model, the same kind of gap a realization
discount already fixed for Protected (the ideal scenario doesn't always
materialize in play).

**Applied as a ×0.8 realization discount on top of the 2x
assumption — net 1.6x** — to the AoE-doubled portion of Value only
(Damage margin, any debuff curves, the universal Harried credit).
Autoswing stays a flat, undiscounted subtraction regardless, same
reasoning as always: it's the opportunity cost of not just attacking
instead, unrelated to how the throw itself plays out.

```
Value = (DamageComponent + DebuffComponent + Harried_universal) × 1.6
        − Autoswing (undiscounted)
```

Checked against both AoE Grenades that existed at the time — both were
flagged overpowered under the old undiscounted 2x, and both landed
cleanly within their Level threshold at 1.6x, independently (not fit to
match, a genuine confirmation the number is in the right neighborhood):
Hellfire Bomb Net +0.1, Thunderclap-in-a-Jar Net +0.175 (at the time —
see the correction below for why Thunderclap's own number has moved
since).

### Correction: curves need `curve(N) × 2`, not `curve(2N)`, for AoE debuffs

The "AoE-doubled portion" language above was ambiguous about *how* to
double a non-linear debuff curve, and the first two AoE items to use
one (Thunderclap's Bleeding and bonus Harried) picked the wrong reading:
doubling the *stack count* fed into one curve evaluation
(`curve(2N)`), rather than evaluating the curve once per target and
doubling *that* (`curve(N) × 2`). These are only equivalent for a
linear mechanic (Damage's margin, the flat universal Harried credit) —
for anything with a shaped curve, they diverge, because the curve
represents the value delivered to **one** target, and AoE means that
same experience happens to two **independent** targets, not one target
receiving a doubled dose.

Which direction this moves a given item's Value depends on the shape
of that specific curve near the stack count in question:
- **Crippled/Slowed** (rising marginal value approaching their caps —
  higher starting stacks buy more turns at the capped per-turn
  contribution before decaying below it) were being **over-credited**
  by the old method: concentrating a doubled stack count on one
  hypothetical target extracts more value from a still-climbing curve
  than genuinely splitting the same total across two independent
  targets.
- **Bleeding** (the opposite shape — a geometric taper past 2 stacks,
  diminishing not rising) was being **under-credited**: spreading a
  small stack count across two independent targets, each getting the
  full un-tapered value, beats concentrating it on one target where
  the back half of the stacks fall into the taper.
- **Harried** (linear straight to its cap) is unaffected as long as
  neither the base grant nor its doubled reading crosses the cap —
  true for every current item using it.

Fixed at the point of use rather than retroactively auditing every
prior AoE computation in isolation — see Thunderclap-in-a-Jar's own
recomputation in `balance_ledger.csv` for the corrected numbers, and
apply `curve(N) × 2` (not `curve(2N)`) to any future AoE item using a
shaped debuff curve.

## What's still open

Every weight that started this audit unresolved (Sift, Push, Difficult
Terrain, Resist) now has a Pencil derivation, and Damage, Autoswing, and
1 AP are fully Locked. What's left, if anyone wants to push further:
- Sift's ~0.60/card figure is calibrated to a once-per-day window
  specifically — a Technique that grants Sift on a different trigger
  (e.g. a combat-conditional one, which is how the design intentionally
  keeps Sift from being freely spammable — an unconditional, on-demand
  Sift really would be strong, given how gently its value decays under
  repeated use) would need the same simulation re-run for its own actual
  window, not a reused constant.
- Difficult Terrain's own per-degree rate is now resolved too (see the
  non-linear, hard-capped derivation above, replacing the old flat
  0.55/degree) — it still uses the same "2 enemies" AoE/zone-effect
  scope assumption as Grenade AoE for how many creatures a given item's
  zone catches, and that creature-count estimate now matters more than
  it used to, since the per-degree curve itself can swing 3x between
  1 and 2 degrees.
- The Resist finding — every existing elemental-Resist item reading
  underpowered — is a real pattern to act on during the Masterwork pass,
  not a loose end in the weight itself. The weight's own derivation is
  solid (built entirely from already-Locked/confirmed pieces: Damage's
  weight, Baseline's own combat-frequency math, and the designer's
  directly-stated enemy-type mix); what's undecided is what to *do*
  about the items it exposes as under-tuned.

Protected's 75% discount (the last core THE TABEL weight with no
confirmed reasoning behind it) is now resolved too — see the Locked
section above. Every core weight has either a real derivation, a
confirmed designer intent, or a fresh Pencil one built and reasoned
through this pass. What's left is the buff/debuff bucket's own
per-keyword curves, below.

## The Debuff bucket, broken out — per-keyword curves (Pencil)

THE TABEL's generic `Debuff = 1` bucket lumps every stacking status
effect (Bleeding, Crippled, Frightened, Harried, Hasted, Necrotic,
Slowed, Taunted, Vulnerable — the "Common Effects" glossary keywords)
into one flat per-stack rate. Going through them individually instead —
these are **not flat rates**, most of them are genuinely non-linear in
stack count, for real mechanical reasons specific to each one, not a
shared curve applied uniformly.

**General principle, stated by the designer:** a build that specifically
opts into and stacks one of these is expected to have other abilities
synergizing with it — the numbers below assume *moderate* synergy (the
mechanic gets built around a little), not the theoretical maximum-power
combo. This is why the compounding curves below aren't flattened down to
match a flat, incidental-use rate.

**Two survival assumptions do most of the work here**, both grounded in
the same design fact: the party's baseline strategy is to focus-fire
down one enemy at a time, which cuts directly against any effect that
needs its *target* to keep existing for its value to land.
- **Bleeding/Necrotic-shaped effects** (resolve via a discrete event when
  a stack decays, one stack per turn) get a **hard-ish cap**: real play
  experience says only ~1-2 stacks of Bleeding actually get a chance to
  resolve per enemy before it dies. Modeled as a geometric taper — full
  value for the first 2 stacks, each stack beyond that worth half the
  previous one — rather than a hard cutoff, so it degrades gracefully
  instead of creating a cliff.
- **Crippled/Vulnerable-shaped effects** (a continuously-active modifier
  that applies in full to everything relevant while any stacks remain,
  decaying 1/turn) get a **2-turn realistic-survival window** instead —
  shorter than their full theoretical decay-to-zero, same focus-fire
  logic, but these compound differently under stacking (see below) since
  concentrating stacks makes *every* remaining turn in that window hit
  harder, not just adding one more discrete future tick.

### Bleeding = 4/stack, capped (geometric taper beyond 2)

Removed 1 stack per turn (the standard Fleeting decay), each removal
causing 1 guaranteed Health loss — no roll involved once applied, so it
prices at Health's full rate (4), the same "guaranteed harm bypasses the
attack roll" rule that governs Damage vs. Health elsewhere in this
audit. `value(n) = 4 × min(n, 2) + 4 × Σ 0.5^k` for stacks beyond 2 —
asymptotically caps at **12 total**, no matter how large n gets:

| Stacks | 1 | 2 | 3 | 4 | 6 | 10 | 20 (max-Level Bloody Poison, ingested) |
|---|---|---|---|---|---|---|---|
| Value | 4 | 8 | 10 | 11 | 11.75 | ≈12 | ≈12 |

A 20-stack application (the extreme case — Bloody Poison's ingested
variant at max Potency) reads as worth about 3 realistic stacks, not 20
— by design, so an ability can't just pile on Bleeding for unbounded
scaling. This is the standout finding from the whole breakout: Bleeding
has been scored at the generic Debuff rate (1) everywhere in the current
data (16 mentions across items/techniques) — a 4× miss even before the
stacking cap is applied.

**Correction: the taper is an enemy-targeting assumption, not a
universal one.** The cap exists because Bleeding is normally something
the party inflicts on an *enemy* — a target whose continued presence in
the fight is genuinely uncertain (it might die to other damage, or the
encounter might just end, before every stack finishes decaying), so
stacking past ~2 buys a shrinking chance of ever actually cashing out.
That uncertainty doesn't apply the same way to a **player character**
carrying Bleeding — the wearer is the one still standing at the table
for the whole encounter (and the rest of the day), so every stack they
pick up really does eventually tick down and cost Health, without the
"might not live to see it" discount. Pricing an effect that removes or
prevents Bleeding **from a player** (Coat of Knit Flesh, or anything
like it in the future) should use the full linear rate — 4/stack,
uncapped — not this tapered `value(n)` curve, which stays reserved for
pricing Bleeding as something the party deals out.

### Crippled = 1.5/stack base, 4-turn window, hard-capped at 42

"-1 to your own attacks" per stack — reduces the *afflicted creature's
own* future attack rolls, all current stacks apply to every attack made
while any remain (not one discrete event per stack, unlike Bleeding).
At Baseline's 1.5 attacks/turn, a single stack is worth 1.5 (not 1 —
the earlier "same as Harried" guess undercounted this).

Revised twice more this session. First, the survival window widened
from 2 turns to **4**, matching a second real tactical pattern besides
simple focus-fire death: a creature Crippled hard enough stops being a
threat and gets *left alive on purpose* while the party deals with
bigger problems first, so the debuff keeps paying off for longer than
"it dies in 2 turns" assumes — the same "establish it turn 1, it runs
the remaining 4 of a 5-round Baseline encounter" logic used everywhere
else in this pass now.

Second, and more importantly: the curve needed an actual **ceiling**,
not just a wide window. A flat -N penalty against the flip mechanic
(baseline ~53.8% hit chance, uniform 1-13 flip) hits **0% at exactly 7
stacks** — the attack mathematically cannot land past that, so a stack
count beyond 7 is pure waste on whichever turn already has 7+ up.
Capping each turn's contribution at 7 (not the *starting* stack count,
the *current* one that turn, since decay still runs 1/turn) gives a
real hard ceiling instead of the old formula's smooth-but-unbounded
convergence:

| Stacks | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12+ |
|---|---|---|---|---|---|---|---|---|---|---|
| Value | 1.5 | 4.5 | 9 | 15 | 21 | 27 | 33 | 37.5 | 42 | 42 |
| Per-stack | 1.5 | 2.25 | 3 | 3.75 | 4.2 | 4.5 | 4.71 | 4.69 | 4.2 | falling |

Per-stack value actually *peaks* right at the saturation point (n=7,
~4.71/stack) and *declines* past it, since extra stacks just get wasted
on turns where the cap's already hit — a genuinely different shape from
every other keyword in this bucket, and a clean, mechanically-grounded
one: the formula's own ceiling lines up exactly with the point the game
mechanics themselves stop caring about more stacks, not an arbitrary
survival-window guess.

### Vulnerable = 1/stack base, 4-turn window, hard-capped at 24

"-1 to Vital/Mental/Instinct Defense" per stack — same shape as
Crippled (continuously-active, 1/turn Fleeting decay), calibrated to a
different base rate: these three Defenses see real use but are
individually rarer than Dodge/Parry, which is explicitly *why*
Vulnerable hits all three at once, to land on par with Harried's
single-Defense relevance. Same two revisions as Crippled, mirrored on
the *defender's* side of the same flip mechanic: 4-turn window, and a
hard cap at exactly **6 stacks** — that's where a baseline ~53.8%
attacker's hit chance against this target reaches 100%, so nothing past
6 makes an attack any more likely to land:

| Stacks | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10+ |
|---|---|---|---|---|---|---|---|---|
| Value | 1 | 3 | 6 | 10 | 14 | 18 | 23 | 24 |
| Per-stack | 1 | 1.5 | 2 | 2.5 | 2.8 | 3 | 2.875 | falling |

Same peak-then-decline shape as Crippled, just at a lower absolute
ceiling (24 vs. 42) since Vulnerable's base rate (1) is Harried's own
narrower incoming-threat rate rather than the target's full attack
output.

### Necrotic = 3/stack when it actually resolves, but priced through Rate of Use, not a stacking curve

Necrotic doesn't fit the same non-linear-stacking treatment as the other
three, because its two real uses in play aren't gated by focus-fire
survival or decay compounding — they're gated by whether the target ever
does the one specific thing Necrotic punishes at all. Per the designer:

- **Player-applied, vs. an enemy that heals or shields itself.** "Either
  tank characters or heal/support ones will apply Protected to people
  likely to be focused by attacks, and the point is that Necrotic
  cancels those out before the attack deals damage." That cancellation
  ("at any time if you have stacks of both Necrotic and Protected,
  remove 1 stack of each") is unconditional — no attack roll, no hit
  chance, it just fires the instant both are present. So *when it
  resolves*, 1 stack of Necrotic is worth exactly what the Protected
  stack it deletes was worth: **3** (Protected's own Locked value).
  Same logic against a straight self-heal: it blocks 1 point of
  whatever Heal weight applies (4 Shallow / 5 Deep), landing in the same
  ballpark. Call it **3/stack**, Protected's rate, as the representative
  number for this role.
- **Enemy-applied, vs. a player's own healing.** Here the designer's
  framing is different: "players will know they have Necrotic, so it's
  more of a hedge against them healing until it goes away." A player who
  sees the stacks won't feed a heal into them and eat the block — they
  wait the (generic 1/turn Fleeting) decay out. So the mechanical
  "block 1 Health of a heal" clause rarely actually fires; what actually
  happens is closer to a **stacks-count-many turns of denied access to
  healing** (can't clear Wounded penalties, can't top back up) — a
  tempo-denial effect, not a Health-point-denial one. Nothing else in
  THE TABEL prices "delay X for N turns" directly, so this role doesn't
  reduce to a clean per-stack number the way the other three did.

The honest way to handle this: price Necrotic at **3/stack for when it
resolves** (Guaranteed: Yes — no attack-roll gate, unlike Damage/Push),
same as Bleeding, but don't try to build a stacking curve for it — its
contingency isn't "does the target survive/keep attacking," it's "does
the target's specific trigger condition ever come up at all," which
varies per use case (every-few-fights for the anti-Protected/anti-heal
role, per the designer's own estimate) rather than following a
mechanical decay shape. That belongs in each Necrotic-granting item's
own **Rate of Use** column in `balance_ledger.csv` — same place Sift's
and Food's own realistic-cadence discount already lives — not in a
second universal weight. If a Necrotic item's computed Net reads low
under a conservative "every few fights" rate, the designer's own
preferred fix is bumping how often enemy Protected-users/healers show
up in encounter design, not inflating the per-stack weight.

### Taunted / Frightened = 2.2/stack, linear — not a taper or a compound

Structurally different from all four keywords above: both gate on
"**while you have any stacks**" — the compulsion (Bad Luck on some set
of actions) doesn't get stronger with more stacks, it's a flat on/off
switch. Extra stacks buy nothing but *duration* against the generic
1/turn Fleeting decay both use unconditionally (no "if unused" carve-out
the way Protected has). So unlike Bleeding/Necrotic's taper or
Crippled/Vulnerable's compounding, this one is genuinely **linear**:
`value(n) = n × (per-turn value)`.

Pricing the per-turn value: both effects are a compulsion with a
built-in escape hatch — comply with the redirect, or eat Bad Luck on
the disallowed action. Bad Luck's own card math is already Locked at
**2.2**, exactly mirroring Good Luck/Pressure (worst-of-2 is symmetric
to best-of-2). That sets a hard **ceiling**, not just a floor: a
rational target never accepts an outcome that costs more than 2.2 in
expected value, since eating the Bad Luck penalty is always sitting
right there as the cheaper alternative once things get worse than that.
So whichever an enemy actually picks, the value the party extracts per
turn can't exceed ~2.2 — the mechanic's own escape hatch caps itself.

Both land at the same **2.2/stack, linear** number, but the two clauses
differ in how *tight* that ceiling actually is in practice — a real
usage distinction worth keeping straight even though the value is
identical:
- **Taunted** restricts *any non-friendly action that doesn't target
  the taunter* — there's no free escape route, so complying (attack the
  taunter) or defying (eat Bad Luck on literally anything else hostile)
  are the only two options. The 2.2 ceiling is usually actually
  realized. This is genuine whole-field control: every attacker who
  complies gets funneled onto one target, protecting the rest of the
  party at once — matching the designer's read of Taunted as a
  foundational tanking tool. Realizing the full value still needs the
  taunter to actually be a viable target to attack (no worse than
  eating Bad Luck) — a squishy character self-Taunting to bait a
  killing blow wouldn't realize this the same way a real tank build
  would.
- **Frightened** only restricts *actions targeting the frightener
  specifically* — attacking anyone else costs the enemy nothing at all.
  So its 2.2 ceiling is loose and often *not* realized outside a
  1-enemy-remaining fight or a genuinely no-good-alternate-target
  situation; most of the time a Frightened creature just walks away and
  attacks someone else for free. It's a narrower tool — protects one
  specific relationship (usually yourself, or whoever cast it), not the
  field — even though the underlying per-turn math is identical to
  Taunted's.

Same realistic-window caveat as Bleeding/Crippled applies to the
*linear* stacking itself, just aimed at a different failure mode:
stacks beyond however many rounds the fight (or the taunter, if it's
the Taunted creature's own survival that matters) realistically has
left are wasted, since there's no more time left for the "any stacks"
trigger to matter. Baseline's own 5-round encounter length is the
natural ceiling to check a big grant against, same as it was for the
survival-window keywords above.

### Hasted = 0.55/stack base, rising toward ~2.2/stack; Slowed = 1.1/stack base, hard-capped at 17.6

A late catch during review: both were originally waved off as "flat
continuously-active modifiers, no decay event to make them non-linear" —
that reasoning was wrong. They *are* continuously-active with the same
generic 1/turn Fleeting decay Crippled/Vulnerable use, applying full
current magnitude to Speed every turn they're up. That's exactly the
shape that made Crippled/Vulnerable compound, not the shape that keeps
Harried/Ward flat (Harried clears *all* stacks at end of turn instead of
decaying 1-at-a-time; Ward's "+1 Resist while any stacks" is boolean the
same way Taunted/Frightened are, not magnitude-scaling). Same formula as
Crippled/Vulnerable — `value(n) = rate × Σ(stacks remaining each turn of
the survival window)` — with the base rate corrected alongside Speed's
own fix above (0.55/point, not the stale 0.6).

The two get *different* windows, though, because what caps them is
different:
- **Slowed** (debuff, applied to an enemy) got the same second revision
  Crippled/Vulnerable did: a 4-turn window (not 2 — a heavily-Slowed
  creature that can't reposition or flee is also a "left alive on
  purpose" case, same logic as Crippled), and a hard cap, since Speed
  saturates too — zero is zero, a creature that already can't move
  doesn't get more immobile. Capped at **4 stacks**, matching the
  session's own baseline Speed (Agility 3 → Speed 4).

  A third revision doubled the base rate itself. Speed's own 0.55/point
  is priced against *one* movement need per turn — but a Slowed
  creature realistically needs to cover ground twice in a typical turn
  (reposition, then act, or simply that a single Move action's worth of
  distance rarely covers everything a turn wants), and both movement
  needs get hit by the exact same flat -1 penalty. That's a direct
  doubling at the rate level, not a change to the window or the cap —
  those are about how long the effect stays relevant and where Speed
  physically bottoms out, neither of which depends on how many times
  per turn the penalty actually bites: **1.1/stack**, not 0.55/stack.

  | Stacks | 1 | 2 | 3 | 4 | 5 | 6 | 8+ |
  |---|---|---|---|---|---|---|---|
  | Value | 1.1 | 3.3 | 6.6 | 11 | 14.3 | 16.5 | 17.6 |
  | Per-stack | 1.1 | 1.65 | 2.2 | 2.75 | 2.86 | 2.75 | falling |

  Hard ceiling at 17.6 (double the pre-revision 8.8), now in the same
  ballpark as Vulnerable's own ceiling (24) rather than sitting well
  below it — matching the read that Slowed had been underrated relative
  to the other three. Peak per-stack still lands right at the cap
  (n=4, 2.75/stack). A target with higher Agility needs proportionally
  more stacks to zero out (the cap is target-Speed-dependent, same
  "representative baseline" caveat as everywhere else Agility 3 gets
  used), and the same caveat as before still applies on top: realization
  also depends on whether movement is actually contested in a given
  fight — an enemy that just stands and swings never feels it, unlike
  an Accuracy/Defense penalty that bites on every attack roll regardless
  of scenario.
- **Hasted** (buff, applied to your own side) doesn't have a "target
  might die" cap — the party doesn't get whittled down like enemies do
  in the Baseline model, so the real limit is just how much of the fight
  is left when it's cast. Per the designer: "sometimes longer,
  realistically you're using it early on into a fight and getting a good
  3-4 turns out of it if you apply enough" — a 4-turn window:

  | Stacks | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
  |---|---|---|---|---|---|---|---|---|
  | Value | 0.55 | 1.65 | 3.3 | 5.5 | 7.7 | 9.9 | 14.3 | 18.7 |
  | Per-stack | 0.55 | 0.83 | 1.1 | 1.375 | 1.54 | 1.65 | 1.79 | 1.87 |

  Converges toward 2.2/stack (4 × 0.55), unbounded — unlike Slowed,
  Hasted has no saturation point to cap against (Speed climbing has no
  probabilistic ceiling the way hit chance does), so it keeps this
  smooth per-stack convergence rather than the hard wall Slowed's own
  revision added.

### Speed (permanently-worn) = 2.54375/point — the single-instance rate was never re-scoped for gear

Same class of gap as the Hasted/Slowed correction above, caught while
pricing the Feet slot. Speed's 0.55/point rate (`balance_weights.csv`)
was derived from a single move action's AP savings — it prices *one
use*, the same basis Push and Difficult Terrain correctly use, since
those really are one-shot effects. But several Feet items grant a
*permanent, continuously-active* Speed bonus (Lightfoot Shoes and
others), live for the whole encounter the same way Resist or
Hasted/Slowed are — and unlike those two, Speed's rate never got the
"sum across every turn it's up" treatment.

**Deriving how many move actions that permanent bonus actually pays out
over an encounter**, from the game's own AP economy rather than a
guess: a player turn is 4 AP (`rulebook.md:436`), an attack costs 2 AP
(`rulebook.md:438`), and Baseline's own established average is 1.5
attacks/turn (already used for the Resist and card-draw derivations
above). Since attacks come in whole numbers, that average isn't a
smooth "1.5 attacks, 1 AP left over every turn" — it's a blend of two
turn shapes:

- **Half of turns**: a well-positioned or ranged character spends the
  full 4 AP on 2 attacks — 0 AP left for movement.
- **The other half**: 1 attack (2 AP) leaves 2 AP, split — per the
  designer — roughly **85/15** between moving twice (both leftover AP
  spent on a second move action) and moving once (the last AP wasted,
  or spent on a 1-AP utility technique/Interrupt instead of a second
  move).

Average moves/turn = 0.5 × 0 (double-attack turns) + 0.5 × (0.85×2 +
0.15×1) = 0.925. Over Baseline's 5-round encounter: **4.625
moves/encounter**.

`Value = 0.55 (single-instance rate) × 4.625 = 2.54375/point` — this is
Speed's rate for anything **permanently worn or continuously active**
(gear, a passive technique bonus). Push and Difficult Terrain stay on
the original 0.55/point single-instance rate, since they're genuinely
one-shot — this correction only applies to an effect that's live for
the whole fight, the same distinction Hasted/Slowed drew from
Taunted/Frightened above.

Worked check against Lightfoot Shoes (flat `+Level` Speed, Feet slot,
`Target = Level × 3`):

| Level | Value (Level × 2.54375) | Target | Net |
|---|---|---|---|
| 1 | 2.54 | 3 | −0.46 |
| 2 | 5.09 | 6 | −0.91 |
| 3 | 7.63 | 9 | −1.37 |
| 4 | 10.18 | 12 | −1.82 |
| 5 | 12.72 | 15 | −2.28 |

Lands at a flat ~85% of Target every Level — a modest, consistent
shortfall rather than the catastrophic one the uncorrected
single-instance rate implied (was −2.45 to −12.25 across the same
Levels). Worth the same kind of "accept below Target" allowance the
Torso Resist items got, on its own grounds this time — see the Torso
Masterwork pass note above on why that precedent doesn't transfer
wholesale (Resist's allowance came from a felt-value cross-check
finding a gap the raw economy missed; Speed's 0.55 base rate already
*is* the felt-value number, so there's no equivalent hidden gap here —
this is a real, if modest, shortfall being knowingly accepted, not a
pricing-model blind spot like Resist's was).

### Range breakpoints — how far a Speed 4 (Agility 3) attacker can close and still act

A companion tool to the Speed correction above, for tuning weapon/ability
ranges deliberately rather than by feel: given a distance `D` and a
would-be closer's Speed, the moves needed to *cross* it isn't `D /
Speed` — closing a gap only means covering ground down to melee range
(1m, "close range" per `glossary.md`), not all the way to 0. Corrected:

`moves_needed(D, Speed) = ceil((D − 1) / Speed)`

(An earlier pass here divided the raw distance by Speed directly,
missing the −1; caught by cross-checking the grenade/thrown-weapon
range below, which the uncorrected formula misclassified — see the
worked check further down.)

Since a standard turn is 4 AP and a standard attack costs 2 AP,
**closing the gap and still attacking the same turn requires
`moves_needed ≤ 2`** — the same 2-move ceiling the Speed correction
above derived directly from Baseline's own attack economy (half of
turns spend the full 4 AP on 2 attacks; the rest split 2 AP between
movement and either a second move or something else). Solving that
ceiling for `D` gives the single most useful number here:

**The "still attacks" ceiling is `D ≤ 2×Speed + 1`; the "costs you the
attack" floor is `D ≥ 2×Speed + 2`.** At the session's baseline Speed
4, that's **9m vs. 10m exactly** — the line where a target goes from
"reachable and punishable this turn" to "reachable only by giving up
the attack." This is the breakpoint worth designing weapon/ability
ranges around most deliberately, more than the outer full-turn edge
below: it's the first point where range actually buys the wielder
something (a free turn without melee retaliation), not just a
theoretical "eventually out of reach."

The rest of the tiers, at baseline Speed 4:

| Breakpoint | AP story | Distance | Meaning |
|---|---|---|---|
| **Melee/Reach** | Weapon-defined, not movement-derived | 1m ("close range," per `glossary.md`) | Already in range; not a movement question |
| **Short** | 1 move (1 AP) | up to 5m | Closable for the cheapest possible action |
| **Medium** | 2 moves + attack (4 AP, full turn) | up to 9m | Closable **and still punishable** in melee this turn |
| *(the 10m line)* | 3 moves (3 AP), 0 AP left for an attack | 10m–13m | Costs the wielder's attack to close — "most of a turn," per the designer |
| **Long** | 4 moves, 0 AP left (full turn) | 14m–17m | Closable in one turn, but the whole turn — no attack, no AP to spare |
| **Extreme** | \>4 moves | \>17m | Can't be closed in a single turn at all |

These aren't snap points every range value has to land on exactly —
they're landmarks to test a proposed range against: does crossing it
cost an attacker their attack that turn, their whole turn, or is it
simply out of reach for a turn entirely?

**Cross-checked against the weapons already in `items.csv`** (Body's
own baseline is 3, per the Fresh-attack Resist placeholder note above,
so `3 × Body` = 9m):

| Weapon | Range | Moves needed (Speed 4) | Tier |
|---|---|---|---|
| Melee (any) | Close (1m) | 0 | Melee/Reach |
| Thrown weapons / Bombs | 3 × Body (9m) | 2 | Medium — sits exactly at the "still attacks" ceiling |
| Handgun | 10m | 3 | First weapon past the ceiling — costs the attack |
| Light Bow / Blunderbuss | 15m | 4 | Long, right at the edge — 0 AP left over |
| Heavy Bow / Musket | 20m | 5 | Extreme — can't be closed in one turn |

Reads as more intentional than gut-estimated, on inspection, and
sharper than the uncorrected pass made it look: thrown weapons/Bombs
land exactly on the "still punishable in melee" line rather than past
it, Handgun is the *first* weapon that reliably buys a full turn of
safety from a baseline-Speed melee attacker, and Light Bow/Blunderbuss
sit right at the outer edge of what a single committed turn can cross
at all — a clean progression that already tracks the breakpoints
without having been designed against them explicitly.

**This shifts with the closer's actual Speed**, which matters most for
calibrating against non-baseline creatures (a fast monster, a Hasted
ally) rather than the player-facing weapon numbers themselves: a Speed
5 closer brings the Handgun's 10m back under the 2-move "still attacks"
line (`ceil((10−1)/5) = 2`), and even Heavy Bow/Musket's 20m only takes
4 moves at Speed 5-6 (`ceil((20−1)/5) = 4`, `ceil((20−1)/6) = 4`) —
still the full turn, but no longer safely uncrossable the way it is at
baseline. Worth checking any new range value against a faster baseline
too (Speed 5-6), not just the default 4, before calling it safely in a
given tier.

### Slipstream Sandals = 5.5 — a once/encounter movement item priced as an attack-enabler, not raw movement

Once/encounter, 0 AP, Teleport 3 meters (Feet, Level 2). The first pass
priced this against Push's marginal per-meter rate (`3 × 0.55 = 1.65`)
and flagged it as probably wrong — Push's rate prices incremental
Speed, appropriate for an on-hit rider, but this is a single
once-per-encounter effect with a completely different use pattern: per
the designer, "you only use them if you need the extra to hit a
breakpoint" — this item does nothing on a turn where you were already
in range, and does nothing if you're too far out for even the extra 3m
to matter. Its entire value lives in the turns where it's exactly the
difference between closing-and-attacking and wasting the turn just
approaching.

**Model: `Value = (value of landing the attack it enables) × (how
often it's actually the deciding factor)`.** The payoff side uses the
same AP-cost basis as everywhere else in this document rather than a
weapon-specific damage number (this is a generic item, not tied to any
one weapon): landing an attack costs 2 AP, so its value is `2 × 2.75 =
5.5`. Per the designer, a player who takes this item is assumed to
find a way to use it to good effect basically every fight — **frequency
= 100%** — so `Value = 5.5`.

`Target = 6` (Level 2 × 3). **Net = −0.5** — effectively at Target, no
additional rider needed.

**Why 3 meters specifically**, not some other distance: anchored to
Slowed's own already-derived rate (`balance_weights.csv` row "Slowed"),
not a hand-wavy "some obstacle." Slowed reduces Speed by 1/stack,
hard-capped at 4 stacks — at baseline Speed 4, 4 stacks zeroes movement
out completely. 3 meters is exactly *one stack short* of that full
cap: the item guarantees your one crucial move still gets through even
under near-maximal Slowed, without fully trivializing a fully-capped
Slowed. A deliberate, checkable design constraint ("Slowed-cap minus
one") rather than an arbitrary flavor number — worth reusing as a
reference point for any future item whose whole point is "still lets
you act despite a debuff."

**This is also a direct, concrete application of the range breakpoints
above**: spending the teleport plus a normal turn's 2 leftover move
actions covers `3 + 2×4 = 11m` before the attack's 2 AP, which
functionally extends the "still attacks" ceiling from 9m to 12m for
one turn per encounter — a Feet item literally moving the breakpoint
line rather than granting movement in the abstract.

Same "attack-enabler, priced via the AP-cost basis, discounted by how
often it's the deciding factor" model checked against Vaulting Boots
and Greaves of the Warlock King below, since both are also
once-per-encounter/turn movement effects rather than continuously
active ones.

### Vaulting Boots = 9.3 — rebuilt after the running-start rule was cut outright

Once/encounter, 1 AP, jump up to 10m in any direction (Feet, Level 3).
The first pass split this into an attack-enabler component (5.5, same
basis as Slipstream Sandals) plus a **flip-guarantee** component
(2.75, `50% × 5.5`), reasoning that the item's own wording ("without
requiring a running start or a flip") implied a mundane jump this size
would normally need a flip with a real chance of failure, and that
guaranteeing success was worth crediting.

**Per the designer, the running-start mechanic wasn't just stale
here — it's gone from the game entirely.** There used to be a rule
requiring you to cover a certain amount of ground before you could
long-jump (combining move actions' Speed toward one big jump/climb/
swim, per `rulebook.md:456-470` — Felix's chasm example is the clearest
illustration), cut outright for being more complicated than it was
worth. `rulebook.md`'s Moving section still describes it and needs a
rewrite to match — a separate rules-text pass, not done here.

The item itself is simplified to match, replacing the old flip-related
wording with a **Good Luck** grant instead of an outright guarantee —
you can still be asked for a flip on an unusually complicated jump, you
just get help on it:

> Once per encounter you may spend 1 AP to make a jump up to 10 meters
> in any direction. You have Good Luck on any flips related to the
> jump, and if you fall as part of the jump you ignore up to 10 meters
> of distance for the purpose of determining fall damage.

(`items.csv` `I111`, regenerated into `data/items.json`. The original
draft still referenced an "Acrobatics flip to avoid falling damage" —
per the designer, fall damage is a flat calculation now, not a flip,
so the wording is trimmed to just "determining fall damage.")

Repricing component by component:

- **Attack-enabler**: unchanged, `5.5`.
- **Fall-safety**: unchanged flat credit, `1`.
- **Vertical-jump flexibility**: the Athletics budget's standing 2-per-
  space vertical cost (`rulebook.md:456`, untouched by the running-start
  cut — a separate mechanic) means a mundane 10m *vertical* climb/jump
  needs a budget of 20 (Athletics Skill Total ≥ 40), a bar most
  characters never clear, versus 10 for the same distance horizontally.
  A flat "10m, any direction, no check" item bypasses that gate
  entirely in the harder direction, not just the easy one — a modest
  flat rider, one step above fall-safety's own +1 given it's bypassing
  a budget most characters can't reach at all: **+2**.
- **Good Luck on jump-related flips**: Good Luck's own established rate
  is `2.4/instance` (`balance_weights.csv`). Since most jumps under the
  simplified rules won't call for a flip at all — this only matters on
  the rare complicated case — it's priced at the **1/3 "rarer than
  daily, narrow single-use-case" tier**: `2.4 × ⅓ = 0.8`.

`Value = 5.5 + 1 + 2 + 0.8 = 9.3`. `Target = 9` (Level 3 × 3). **Net =
+0.3** — lands close to Target on its own, no accept-below-Target
allowance needed this time.

### Greaves of the Warlock King = 16.5 — a two-mode once/turn engine, not a single flat rate

Once/turn, 1 AP, Teleport `2 × Speed` meters (Feet, Level 5) — 8m at
baseline Speed 4. Unlike the once/encounter items above, this is
repeatable up to 5 times across a Baseline encounter, so "how often
does it matter" isn't a single yes/no — it's two distinct payoffs
depending on the gap it's used against:

- **Gap ≤ 9m** (already inside the normal "still attacks" range):
  doesn't enable anything new, just does the same job for less AP — 1
  AP instead of the 2 AP ordinary movement would cost to close the
  same ground. Backpack-precedent AP-savings: `1 AP saved × 2.75 =
  2.75/use`.
- **Gap 10-13m** (the "costs the attack" zone from the range
  breakpoints above): 1 AP on the 8m teleport, 1 remaining move action
  covers up to 4 more meters, 2 AP left for the attack — `8 + 4 + 1
  (melee range) = 13m`, exactly the full width of that zone. Full
  attack-enabler value: `5.5/use`.

Per the designer: a player who takes this item finds ways to make the
extra margin count, landing at **2 rescue uses + 2 cheap-saver uses
per encounter** — a player expanding what they can do with a
repeatable tool, same framing as Slipstream Sandals' "will find a way
to get value every fight," just split across two use-modes instead of
one.

`Value = 2×5.5 + 2×2.75 = 11 + 5.5 = 16.5`. `Target = 15` (Level 5 ×
3). **Net = +1.5**.

### Greaves of the Stalwart Guardian = 5.5 — redesigned down to Level 2 after Push/Slowed turned out to be common, not niche

Originally Level 5, three components (immovability, ignore 3 degrees
of Difficult Terrain, 5 charges/encounter to negate a stack of
Slowed), landing at a guessed ≈15.55 against Target 15 — flagged from
the start as the most guesswork in the batch. Reworked from scratch:

- **Difficult Terrain dropped entirely.** Its own rate is hard-capped
  at degree 2 (`0/2.75/8.25/8.25` for degrees 0/1/2/3+) — the rule
  itself floors movement throughput at 1m/action once terrain hits
  degree 2, so degree 3 is no worse than degree 2 to a mover. Ignoring
  3 degrees protects no more than Surestride Boots' 2 already does, and
  duplicating Surestride's whole job on a second item added nothing.
  Per the designer, this also lets the item concentrate its full budget
  on one coherent "unshakeable" identity instead of splitting across a
  third, unrelated axis.
- **Slowed-negation replaced with outright immunity**, dropping the
  5-charges tracked-resource mechanic (hard to price rigorously — no
  clean anchor, and "you choose which stack to block" added real but
  unquantifiable strategic value) for something that reads clean
  against Slowed's own established curve.
- **No knockdown/recovery credit.** Prone isn't a mechanic in this
  game — "unwillingly knocked over" is flavor for how the forced-
  movement immunity manifests, not a separate priced component.

**Frequency was the real correction, and it went the opposite
direction from the first guess.** Initially assumed Push/Shift/
Teleport effects were rare, based on `\bpush\b` across `techniques.csv`
finding only one hit (Spellblade, `T100` — itself flagged as "not
priced against this model at all yet," so not a trustworthy magnitude
reference either). That search missed `features.csv` entirely: Push
and Slowed are both cheapest-tier **Basic** Features on the two most
generic, broadly-available Buildable techniques in the catalog —
**Lodestone** (`F010`, Battle Maneuver, 1 point — Push `2×[X+Spades]`
meters on hit/Parry) and **Kinetic** (`F070`, War Magic, 1 point — Push
up to `[4×X]+Spades` meters on hit), with **Hamstring** (`F008`) and
**Frigid** (`F071`) doing the same for Slowed. Any ordinarily-built
martial or caster enemy could plausibly carry one — not niche at all.

Per the designer: rather than pricing each trigger as its own
independent ½-tier event (which implies *something* relevant in 75% of
fights, `1 − 0.5×0.5`), the two triggers split one shared "about half
of fights feature either a Push- or a Slow-relevant threat" — 25% each
if split evenly, no signal either is more common than the other:

- Immovability: representative hit ≈ `8m × 0.55/meter = 4.4` (still a
  constructed placeholder — Spellblade's own number is unreliable,
  and neither Lodestone nor Kinetic resolve to one fixed "typical"
  distance since both scale with X and a suit flip), realized 25% of
  fights: `4.4 × 0.25 = 1.1`.
- Slowed immunity: full cap `17.6`, realized 25% of fights: `17.6 ×
  0.25 = 4.4`.

`Value = 1.1 + 4.4 = 5.5`. Per the designer, a reactive, niche item
shouldn't be pushed to fit a bigger Level than it earns — **dropped to
Level 2** (`Target = 6`) rather than stretched to justify staying at
Level 5. **Net = −0.5**, the same modest-shortfall shape as Surestride
Boots' own −0.75.

Effects text simplified to match (`items.csv` `I112`, regenerated into
`data/items.json`): "You cannot be unwillingly knocked over, Pushed,
Shifted, Teleported, or otherwise moved unless they wish to be. You
are immune to Slowed." Cost dropped from 100 Gold (Level 5) to 40 Gold,
matching this slot's flat Level × 20 Gold convention.

### Feathered Sandals = 4.0 — moved off Narrative Utility once fall damage turned out to be a real, guaranteed-harm anchor

Originally priced as plain Narrative Utility (`Value = ⅓ × 3 = 1`, Net
−2), on the reasoning that it had "no clean AP/frequency anchor" — but
its own wording was stale first: "automatically succeeds on flips to
avoid damage when falling 10 meters or less" describes a fall-damage
flip that doesn't exist anymore (fall damage is a flat calculation:
reduce distance by Essence or half Acrobatics Skill Total, lose Health
for the rest — same correction already made to Vaulting Boots).
Reworded to match, and made unconditional rather than gated to a
specific ability (`items.csv` `I108`): "The wearer ignores up to 10
meters of distance for the purpose of determining fall damage, from
any fall."

Once it's read as "ignores 10m of distance" rather than "avoids a
flip," the old "no clean anchor" reasoning stops being true — this
prevents *guaranteed* Health loss (no attack roll involved, same shape
as Resist), which is exactly what Health's own guaranteed-harm rate
(4/point) already prices. No baseline Essence or Acrobatics Skill
Total exists anywhere in this document the way baseline Speed (4) or
Body (3) do, so a representative case has to be constructed rather
than derived: a **6m fall** (a real, moderate, plausible fall — not an
extreme case) against a **baseline reduction of 3** (matching the
"baseline stat = 3" pattern used for Body/Agility elsewhere).
Unmitigated damage `= max(0, 6−3) = 3`; with the item, effective
distance drops to 0, fully negating it. `Prevented = 3 × 4 = 12` raw.

Checked `features.csv`/`techniques.csv` for anything that forces a
fall as a combat consequence, the same way Push/Slowed got checked —
found nothing (`Bound Across Mountains`/`Falling Tumble` both just let
you substitute a different stat into the existing reduction formula,
not create new fall scenarios). Unlike Push/Slowed, there's no reason
to think falling is more common than it looks, so it stays on the
**⅓ "rarer than daily, niche" tier**: `12 × ⅓ = 4.0`.

`Target = 3` (Level 1). **Net ≈ +1.0**. The 6m/reduction-3 case is a
constructed placeholder, not a firm derivation the way Speed's rate
or Slowed's curve are — flagged as a first stab, open to a different
representative fall if a better anchor turns up later.

### Shadowcat Slippers = 4 — the softest number of the batch, likely still wants a redesign pass

Wall-running, unconditional, for the whole encounter. Structurally the
same shape as Vaulting Boots' vertical-jump flexibility rider (+2,
bypassing the Athletics budget's 2-per-space vertical cost — the same
steep bottleneck) — but continuously available rather than gated to
one guaranteed use, the same permanent-vs-single-use distinction that
required multiplying Speed's rate by moves/encounter for Lightfoot
Shoes.

Unlike that derivation, this one isn't built on a hard per-meter or
per-move rate — Vaulting Boots' own +2 was already a soft, constructed
flat credit, not a firm number. Multiplying a soft flat guess by an
assumed frequency compounds uncertainty rather than resolving it, so
treat this accordingly: assuming roughly **2 meaningful uses/encounter**
where vertical mobility actually matters (same order of magnitude as
Greaves of the Warlock King's own "2 uses" figure), `Value ≈ 2 × 2 =
4`. `Target = 6` (Level 2). **Net ≈ −2** — better than the original
Narrative Utility −4, but this is the least-grounded number of the
three Feet-slot items revisited this pass. Probably wants the same
kind of redesign conversation Greaves of the Stalwart Guardian got,
rather than being treated as settled.

Per the designer, the wording was ambiguous about whether wall-running
happened at the wearer's normal Speed or something slower — clarified
rather than changed (`items.csv` `I155`, regenerated into
`data/items.json`): "The wearer can run up walls and other vertical
surfaces at their full Speed, but must end their turn on a stable
surface or fall." This was already the assumption behind the Value
derivation above, so it doesn't move the number.

### Swim Flippers (formerly Cobblestone Boots) = 1 — renamed and simplified, Net unchanged

The original mechanic (full-Speed underwater walking, no buoyancy) was
checked against the same vertical-budget-bypass lens that helped
Vaulting Boots/Shadowcat Slippers and didn't hold up: swimming only
costs 1/space from the Athletics budget — the same gentle *horizontal*
rate as jumping, nothing like vertical's steep 2/space wall. Most
reasonably-built characters can likely already swim at full Speed
without this item, so there was no real bypass value to price beyond
Narrative Utility's flat credit.

First redesigned to add a no-need-to-breathe-underwater guarantee, then
walked back — per the designer, water-breathing belongs to a different
slot's job, not this one. Settled (`items.csv` `I107`, regenerated into
`data/items.json`): "The wearer may swim with no penalty, at their full
Speed." A plain swim-Speed item, renamed off the old "walk the
seafloor, immune to buoyancy" framing since that's an oddly specific
niche for a boot enchantment, on the "Leather" material tag flippers
actually call for rather than the old "Metal."

Still no clean economic anchor (swim distance isn't gated by AP spend
or hit chance any more than the old buoyancy effect was), so it stays
on the plain **Narrative Utility** formula: `Value = ⅓ × 3 = 1`.
`Target = 3` (Level 1). **Net = −2**, unchanged from the original
Cobblestone Boots throughout every version of this item — the formula
is Level-based, not effect-based, so this was always going to land
here regardless of which specific water-themed flavor it settled on.

### Surestride Boots = 8.25 — simplified to "ignore all," Net unchanged

Was "ignores 2 levels of Difficult Terrain," the cleanest, most
directly-derived number in the whole Feet slot — Difficult Terrain's
own rate hard-caps at degree 2 (`0/2.75/8.25/8.25` for degrees
0/1/2/3+), so ignoring 2 degrees already sat at the full capped value,
`Value = 8.25` with no construction or guesswork needed.

Per the designer, simplified to "ignores all Difficult Terrain"
(`items.csv` `I188`, regenerated into `data/items.json`) — Difficult
Terrain beyond degree 2 doesn't exist in a meaningfully different way
mechanically (the rule itself floors movement throughput at 1m/action
once terrain hits degree 2, so degree 3+ was never worse to a mover
than degree 2 already was, the same reasoning that let Greaves of the
Stalwart Guardian's "ignore 3 degrees" get cut without losing anything
real). Ignoring "all" therefore grants exactly the same practical
protection "ignore 2" already did — a pure wording simplification, not
a power change. `Value` stays `8.25`, `Target = 9` (Level 3 × 3),
**Net = −0.75**, unchanged.

**Wording updated again** during the immunity/prevention phrasing
standardization pass below: "ignores all Difficult Terrain" →
"ignores the effects of Difficult Terrain," matching the "ignores the
effects of X" template for non-stacking mechanics. Still no power
change — same `Value = 8.25`, `Net = −0.75`.

## Head slot — first pass

### Confident Cap, Cap of Smug Confidence, Stoic Skullcap, Sympathetic Hat — consolidated from four defensive items into three offensive Skill hats

Started as a quick value-model sanity check across all ten Head Masterwork
items, which flagged these four as needing attention before pricing —
`I060`/`I168` share near-word-for-word fluff ("simple but impressively
crafted, designed in an understated fashion but woven with silver
threading...") under different names, the exact same gap-fill-batch
duplication pattern that produced Attuned Shroud in the Torso pass.

**Confident Cap turned out to be worse than a duplicate — its whole
mechanic is built on defunct rules.** Its text ("Whenever you are in
the front in a social contest and your party would gain a Concession...")
references "front" and "Concession," neither of which exist in the
current Social Contests rules (`rulebook.md:579-629`): the actual
system is Statements (a Presence/Rapport/Persuasion flip against
Mental/Instinct Defense) and Pressure (an accumulating Bad Luck stack
on Statements) — already noted elsewhere in this document ("Pressure
literally *is* imposed Bad Luck, not a separate mechanic"). Confident
Cap was the most antiquated item found in the Head slot audit.

**Redesigned as three Level 1 items, one per social Skill** (Presence,
Persuasion, Rapport), each granting Good Luck on that Skill's flips
**outside of a social contest** — a single flat-difficulty check,
Support, or any other narrative use, rather than the contested
Statement itself. Worded to avoid the term "Statement" entirely
(per the designer, that framing is being reworked into something else,
not yet reflected in `rulebook.md`) — scoping instead to "other than
those made as part of a social contest," which stays correct regardless
of what the contest-check ends up being called.

Repurposed existing IDs/flavor rather than creating new ones, matching
each hat's fluff to the Skill it already suited best:

- **`I060` Confident Cap → Persuasion** ("every expert negotiator can
  be seen sporting one"). Fluff trimmed — the original justified two
  different effects via "the styling of the hats varies," which no
  longer applies now that the family is split one-Skill-per-hat.
- **`I168` Cap of Smug Confidence → Presence** (the more generic of
  the four fluff-wise; kept largely as-is).
- **`I170` Sympathetic Hat → Rapport** ("helps attune the emotions of
  the wearer with those around them... understand the feelings that
  drive others") — already read as Rapport almost exactly as written,
  no rework needed.
- **`I169` Stoic Skullcap → retired**, doesn't map cleanly to an
  offensive Skill-buff (its flavor — resisting *others'* persuasion —
  is defensive, not offensive). Per the designer, its name/flavor is
  reserved for a future Neck-slot item that deals with Pressure
  directly, not reused here. Row deleted from `items.csv`.

**Pricing**, identical shape for all three: Good Luck's own rate (2.4)
at the **½ "genuine recurring demand"** tier — the standardized tiers
doc's own worked example for exactly this case ("a Skill Good Luck
tied to genuine recurring demand, e.g. Techniques that call for
Medicine flips"). `Value = 2.4 × 0.5 = 1.2`.

Checked against real precedent before finalizing the Level: three
existing Hands-slot items already do this exact "Good Luck on one
Skill's flips" shape — Field Surgeon's Handwraps (`I153`, Level 2,
unconditional Good Luck on Medicine), Deft Gloves (`I076`, Level 2,
Good Luck on Craft plus a tool-replacement clause — nearly identical
in structure to these hats), and Nimble Fingers (`I225`, Level 2,
Good Luck on Stealth for theft specifically). All three sit at Level
2, not Level 1 — and while the derived `Value = 1.2` actually fits
Level 1's `Target = 3` (`Net = −1.8`) better than Level 2's `Target =
6` (`Net = −4.8`) under this model, those three items predate this
balance pass and were never run through it (the same risk `balance.md`'s
Open balance work section already flags across the untouched
Masterwork list generally). Per the designer, pegged to **Level 2**
anyway for consistency with what's already live, rather than trusting
the model over existing precedent here — `Target = 6`, **Net = −4.8**
for all three. `items.csv` `I060`/`I168`/`I170` updated (Level 1→2,
Cost 20→40 Gold), regenerated into `data/items.json`. Field Surgeon's
Handwraps/Deft Gloves/Nimble Fingers themselves are flagged as
candidates to re-examine once the Hands slot gets its own pass.

### Hat of Disguise = 1.2 — a new fourth Skill hat, same family as the three above

New item (`I226`), added rather than found during the audit — a D&D-
"Hat of Disguise"-style pitch, checked against real support before
drafting: Masquerade (`rulebook.md:272`) is disguising yourself and
acting in character, already backed by a mundane Disguise Kit
(`I015`) and several Masquerade-focused Techniques (Practiced Persona,
Ventriloquy, Air of Mystery, One of Many Faces). Confirmed Masquerade
targets Insight Defense and isn't one of the three Skills a Statement
uses (Presence/Rapport/Persuasion) — a genuinely separate mechanic,
not a fourth flavor of the same thing.

"The wearer has Good Luck on Masquerade flips, and does not need a
Disguise Kit to attempt a disguise." Same pricing shape as the three
social hats: `Value = 2.4 (Good Luck) × 0.5 (½ tier) = 1.2`. Pegged to
**Level 2** for the same reason as the other three (matching existing
Hands-slot precedent over the model's own preferred Level 1 — see
above): `Target = 6`, **Net = −4.8**, matching the other three
exactly. The
"no Disguise Kit needed" clause is left unpriced — kits are cheap and
common, so this is a flavor-consistent convenience (the classic "the
hat alone handles it" trope) rather than a real value swing, the same
call made for Difficult Terrain's "ignore 2" vs. "ignore all" not
moving Surestride Boots' price.

### Cowl of Tranquility = 5.5 — cut from a Level 1-5 range down to a fixed Level 2, charges converted to outright immunity

Was `1-5`, "starts each encounter with `[Level]` charges," negate a
stack of Taunted or Frightened per charge. Checked `features.csv` the
same way Push/Slowed got checked for Greaves of the Stalwart Guardian:
**Taunted is just as common** — "Distracting" (`F004`, Battle
Maneuver, Basic, 1 point) inflicts it on hit/Parry, the same
universal-technique-Basic-feature pattern as Push/Slowed — but no
Frightened-inflicting feature was found (only `F043` Embolden, which
*removes* it), so Frightened doesn't get the same confidence boost.

**The structural problem**: charges scale `1× Level`, but Target
scales `3× Level`, and per the designer a single relevant attack only
ever grants 1-2 stacks — realistic usage caps out low regardless of
how many charges a higher Level buys, so the shortfall only gets worse
with Level, not better (unlike Lightfoot Shoes' proportional gap, this
one is absolute and flat while Target keeps climbing). No Level fixes
this on its own; it needed the same "right-size the Level, don't
stretch the effect" move Greaves of the Stalwart Guardian got.

**Solved for the charge count a fixed Level 2 (`Target = 6`) would
need**: `charges × 2.2 (Taunted/Frightened's own rate) × 0.5 (½
"genuine recurring demand" tier, matching the Head slot's social hats
above) = Target` → `charges ≈ 5.45`. 5 charges lands at `Value = 5 ×
2.2 × 0.5 = 5.5`, `Net = −0.5` — but per the designer, 5 charges
already covers realistic Taunted/Frightened exposure in a fight so
completely that tracking them as a resource is pointless theater —
functionally equivalent to outright immunity. Simplified to match,
same move as Greaves of the Stalwart Guardian's Slowed-charges → Slowed
immunity, and Surestride Boots' "ignore 2" → "ignore all": a wording
simplification once the charge count already covers the realistic
ceiling, not a power change. `Value` stays `5.5`, `Net` stays `−0.5`.

`items.csv` `I057`, regenerated into `data/items.json`: fixed at
**Level 2** (was `1-5`), Cost fixed at 40 Gold (was Level × 20 via
`Value Per Level`, no longer applicable to a fixed-Level item),
Effects simplified to: "You cannot gain stacks of Taunted or
Frightened." (Wording updated again in the standardization pass below
— was "You are immune to Taunted and Frightened" at first.)

### Immunity/prevention wording standardized across items.csv and techniques.csv

Audited every "immune to"/"cannot gain"/"ignored instead"-style clause
in both files — four genuinely different patterns had accumulated:
full unconditional immunity ("You are immune to X"), count-limited
prevention ("the next/first N stacks... instead you don't" vs. "...are
ignored instead" — two different verbs for the same mechanic), a
hedged partial immunity (Pranic Nourishment's "effectively immune,"
deliberately not full since it still allows intoxication), and
Difficult Terrain's own non-stacking "ignores" phrasing.

Per the designer, standardized to two templates:

- **Full immunity to a stacking debuff**: "cannot gain stacks of X."
  Applied to Cowl of Tranquility (`I057`) and Greaves of the Stalwart
  Guardian (`I112`), both "You are immune to X" → "You cannot gain
  stacks of X."
- **Full immunity to a non-stacking mechanic**: "ignores the effects
  of X." Applied to Surestride Boots (Difficult Terrain, see above)
  and Corrupted Blood (`T090`, Technique) — poison isn't stack-based
  (Concentration/Potency instead), so "cannot gain stacks of" doesn't
  literally apply; "You are immune to this poison" → "You ignore the
  effects of this poison" fits the non-stacking template instead.
- **Count-limited prevention**: "ignore the first N stacks of X you
  would gain," replacing both older verbs. Applied to Muscular Feast
  (`I026`), Kiss of the Earth (`I204`), Predator's Cry (`I205`), and
  Coat of Knit Flesh (`I070`) — the latter's old "...are ignored
  instead" was the specific inconsistency that started this audit.
  Any trailing mechanical clauses (Muscular Feast's "choose which
  stacks to prevent" for simultaneous effects; Kiss of the
  Earth's/Predator's Cry's "if you already have stacks, remove them
  and count them against the total") are unchanged — only the lead-in
  verb moved.

Pranic Nourishment (`T085`) deliberately left alone — it's genuinely
partial (doesn't prevent intoxication), not a full-immunity case
either template fits.

No pricing changes from any of this — every edit here is a wording-
only pass, not a mechanical one. All regenerated into `data/items.json`
and `data/techniques.json`.

### Mask of Night = 2.2 — priced off Heavy Cover's Bad-Luck-twice rule

Level 1. "When the mask is in place it grants its wearer perfect
vision in darkness, negating any penalty to sight due to a lack of
light. Smoke or anything else that physically obscures sight is not
negated, however."

Real anchor: total darkness counts as Heavy Cover (`rulebook.md:512`),
which gives Bad Luck twice on "flips to see you" *and* on attacks
against Dodge/Parry. This item negates the wearer's own side of that —
their sight-related flips while in darkness — not the
attacker's-difficulty-seeing-them side, which is a different
beneficiary this item doesn't touch. `Value = 2 × 2.2 (Bad Luck's
rate, mirrors Good Luck) × 0.5 (½ "genuine recurring demand" tier,
same as the social hats and Cowl of Tranquility above) = 2.2`. `Target
= 3` (Level 1). **Net = −0.8**.

### Headband of Telepathy = 1 — confirmed as-is, no numeric anchor exists or is being sought

Level 1. "The wearer can communicate telepathically with one creature
they can see within 20 meters, for the rest of the scene." Pure
Narrative Utility, `Value = ⅓ × 3 = 1`, `Net = −2`, same formula as
Feathered Sandals originally and Swim Flippers. Per the designer,
confirmed deliberately rather than reworked further — this is a "gut
feeling, niche, and that's fine" item, not one meant to ever get a
harder numeric anchor. Left as Level 1 with no changes.

### Lens of Daybreak = 1.2 — confirmed at the ½ tier, same as Mask of Night

Level 2. "The wearer has Good Luck on Awareness flips that
specifically involve sight." Per the designer, sight-based Awareness
checks are genuinely common (spotting stealthing enemies, general
perception) — but the value per success is soft/narrative ("succeeding
on them can give the party great ways to move forward") rather than a
guaranteed hard payoff, so this confirms the ½ "genuine recurring
demand" tier rather than pushing to the full "every encounter" one —
matches Mask of Night's own reasoning exactly, just for a different
sight-related trigger. `Value = 2.4 (Good Luck) × 0.5 = 1.2`. `Target =
6` (Level 2). **Net = −4.8** — the biggest shortfall of the Head slot
items reviewed so far, since Awareness-specifically-sight is a
narrower Skill-use than Mask of Night's broader darkness-negation.

### Wizardly Hat of Tam the Tipsy = a real per-use accounting, using Gold's own established rate for the first time

Level 3. "Whenever the wearer drinks Alcohol, they may regain the use
of an Encounter Technique with a Level equal to or lower than the
Alcohol's own Level." No established rate exists for "the value of
regaining an Encounter Technique use" — Techniques generally haven't
been run through this Value/Target model at all (Spellblade's own
writeup flags it as unpriced). Per the designer, this item predates a
planned suite of Alcohol-cost Techniques and stays as a fun legacy
item for now rather than getting formalized — but the accounting
below is worth keeping for whenever that suite gets priced, since it
establishes real anchors this document didn't have before.

**Gold has an established conversion this document hadn't used until
now**: `Gold = 1.5` (Locked, `balance_weights.csv`, "reciprocal of
Baseline's Value/Gold ratio"). Alcohol (`I195`-`I199`, 1-5 Gold across
Levels 1-5) is therefore worth `1.5 × Level` in raw Value with no
construction needed. A technique-refresh's own value has no established
anchor, so — per the designer's working assumption, not a verified
fact — it's treated as worth the same `Level × 3` a same-Level item
would be, on the reasoning that a Level-N technique should deliver
comparable power to a Level-N item. That gives a clean, level-invariant
finding: **a technique refresh is worth exactly double what that
Level's Alcohol costs** (`3N` vs. `1.5N`), so net benefit per matched-
Level use is just Alcohol's own Value again (`1.5 × Level`).

**First pass (2 AP to drink, matching a Potion's cost) read badly.**
Subtracting the 2 AP opportunity cost (`2 × 2.75 = 5.5`, the same
"AP has a real, comparable-value alternative — an attack" basis the
attack-enabler items use) alongside Alcohol's own cost:

| Level | Technique value (3N) | Alcohol cost (1.5N) | AP cost | Net/use |
|---|---|---|---|---|
| 1 | 3.0 | 1.5 | 5.5 | −4.0 |
| 2 | 6.0 | 3.0 | 5.5 | −2.5 |
| 3 | 9.0 | 4.5 | 5.5 | **−1.0** |
| 4 | 12.0 | 6.0 | 5.5 | +0.5 |
| 5 | 15.0 | 7.5 | 5.5 | +2.0 |

At the hat's own Level, triggering it was a net *loss* compared to
just attacking that turn — only break-even to positive at Level 4-5
Alcohol/technique pairs. More uses didn't accumulate toward Target the
normal way, since each individual use below Level 4 was itself
negative.

**Redesigned per the designer**: the hat holds its own Alcohol supply
(up to twelve doses) and drinking from that stock costs **0 AP** as
part of using it — removing the AP-opportunity-cost term entirely.
Net benefit per matched-Level use reverts to `1.5 × Level` (1.5, 3.0,
**4.5**, 6.0, 7.5 for Levels 1-5) — positive at every Level now, not
just 4+. At Level 3, **2 uses in a single encounter exactly hits
Target** (`2 × 4.5 = 9`, `Net = 0`) — clean, though every use is
scoped to *within* one encounter specifically, never between them
(an Encounter Technique refreshes for free at the next encounter
regardless, so recovering one between fights is worthless — the
ability only ever does something real when it recovers a technique
already burned earlier in the *same* fight).

Flagged, not resolved: with 0 AP cost and a dozen-dose reserve, the
real ceiling on uses/encounter isn't anything this item controls
anymore — it's just however many Encounter Techniques the wearer
knows and burns in one hard fight. A character cycling through 3-4
Techniques in a tough encounter could plausibly trigger this 3+ times
(`Value` 13.5+, `Net` +4.5 or more), meaningfully over Target. Left
as-is per the designer rather than fixed now, since this stays a
legacy item pending the future Technique suite, not something being
actively rebalanced today.

Effects text updated to match (`items.csv` `I171`, regenerated into
`data/items.json`): "The hat can hold up to twelve doses of Alcohol,
and drinking Alcohol stored this way costs 0 AP. Whenever the wearer
drinks Alcohol, they may regain the use of an Encounter Technique with
a Level equal to or lower than the Alcohol's own Level."

### Crown of Glory — set aside, not resolved

Level 5. "Once per day, for 0 AP, the wearer may have themselves and
up to 4 allies who can see them each draw a card." Priced at `Value =
5 × 2.7 (Card) = 13.5` against the once/day `Target = Level × 6 = 30`,
**Net = −16.5** — the largest raw gap in the Head slot. A "wearer +
up to `2 × Level` allies" scaling formula was worked out as a possible
fix (lands Net from +2.1 at Level 1 down to −0.3 at Level 5 — a tight
fit), but per the designer, the deeper concern isn't the Level-scaling,
it's whether a Head-slot item should be generating extra cards at all
— generic party-wide card generation reads as more of a capstone-tier
effect than a normal equipment-slot one. Set aside rather than fixed;
the designer wants to work out the rest of the slot first, then
revisit what a new capstone-appropriate design should look like here,
rather than patch the current mechanic's numbers.

### Third Eye = ~1.0, follow-up pass — three of four backlog candidates resolved by checking what actually exists to hook into

Level 1, 20 Gold, Brilliant. Last of four Head-slot candidates sitting
in `IDEAS_BACKLOG.md` since the original Head-slot pass. The other
three (True-Seeing Lenses, Circlet of Clarity, Comprehend Languages
Circlet) all got cut outright on the same root problem, caught one
after another: each reached for a mechanic — Invisibility/illusion
magic, a distinct Charm/domination keyword, a language system — that
simply doesn't exist anywhere in this ruleset, so there was nothing
real for the item to interact with. Worth remembering as a pattern:
check whether the thing an item claims to detect/pierce/resist is an
actual live mechanic before drafting it, not after.

This one grounds out in two real things. Per the designer, built as a
weaker, universally-accessible cousin of **Artisan's Eye** (`T046`,
Level 3 Technique, gated behind Craft/Mixology/Survival 4 + Academics
2) rather than a duplicate of it:

1. **Reduces the baseline "examine a Masterwork item for an hour" rule**
   (`rulebook.md`'s Equipment section) down to 10 minutes. Pure
   downtime convenience, no combat relevance — the model has no real
   way to price this (same reasoning as the Narrative Utility
   convention, though this is one component of a two-part item rather
   than the item's whole basis).
2. **Good Luck on any flip made to identify or make sense of an
   unfamiliar magical effect or phenomenon** — broadened per the
   designer from an initial Academics-only draft, since Sorcery or
   Theurgy will often be the actually-relevant Skill depending on what's
   being identified, not just Academics. Standard niche-tier Good Luck:
   `2.4 × ⅓ = 0.8`.

Combined estimate **~1.0 Value**, `Target = 3` (Level 1), **`Net ≈
−2.0` (33% funded)** — the same modest tier as Cloak of Caches/Diver's
Necklace/Watcher's Mantle, consistent with a flavorful niche-utility
item rather than a combat-relevant one.

**Flagged, not fixed**: Artisan's Eye's own Effects text references
"as though you had flipped a 13 to analyze it," but no "analyze" check
is documented anywhere in `rulebook.md` — the only baseline rule found
is a plain, rollless "examine for an hour" line. This suggests Artisan's
Eye's real value-add is purely collapsing that hour down to instant,
not removing some failure chance that may never have existed in the
first place. Worth a look whenever Techniques get their own review pass.

## Neck slot — first pass

### Cloak of Caches, Diver's Necklace = 1 each — plain Narrative Utility

Both Level 1, no combat mechanic to anchor to, same formula as
Feathered Sandals originally and Swim Flippers: `Value = ⅓ × 3 = 1`,
`Target = 3`, **Net = −2** each.

- **Cloak of Caches**: produces mundane adventuring gear (rope, flint
  and steel, a bowl, twine, and similar) on demand, one of each at a
  time.
- **Diver's Necklace**: breathe water perfectly.

Diver's Necklace is worth noting as a direct confirmation of an
earlier call: Swim Flippers (Feet slot) originally had a
water-breathing clause added, then cut per the designer since "that
would be a different slot's job" — this is that slot, already live
with exactly that effect, at exactly this Narrative Utility price.

**Choker of Silent Whispers cut entirely** (`I062`, removed from
`items.csv`, regenerated into `data/items.json`) — checked against
Headband of Telepathy (Head, also Level 1) and found to be a strictly
*worse* version of the same idea rather than a genuine alternative:
half the range (10m vs. 20m), a single message instead of a standing
"rest of the scene" channel, and a visible tell Headband of Telepathy
doesn't have ("will be able to tell... if they see the wearer
whispering"). Per the designer, this kind of remote-communication
effect belongs on Head, not Neck — Headband of Telepathy is the
correct version of the idea, this was a redundant, strictly-inferior
reskin of it on the wrong slot.

### Shroud of Shadowy Stillness = 1.2 — dropped to Level 1

Same Good-Luck-on-a-Skill shape as the Head hats: "While wearing the
shroud and not moving, the wearer becomes very hard to perceive, and
has Good Luck on Stealth flips as long as they remain still." `Value =
2.4 × 0.5 (½ tier) = 1.2`, unchanged. Per the designer, dropped from
Level 2 to **Level 1** rather than matching the Head hats' Level-2 peg
— unlike those, there's no existing same-shape item elsewhere in the
catalog pulling this one toward Level 2, so it stays on the model's
own preferred fit: `Target = 3`, **Net = −1.8**. `items.csv` `I148`
updated (Level 2→1, Cost 40→20 Gold), regenerated into
`data/items.json`.

### Watcher's Mantle = 2 — confirmed at Level 2, wording clarified

No combat mechanic — pure Narrative Utility, `Value = ⅓ × 6 = 2`,
`Target = 6` (Level 2), **Net = −4**. Per the designer, confirmed at
this Level/tier rather than dropped to Level 1 like Shroud of Shadowy
Stillness — "never sleep, rest on your own schedule" reads as enough
of a step up from the Level 1 utility items to stay where it is.

Wording clarified rather than the mechanic changed (`items.csv` `I149`,
regenerated into `data/items.json`): the old "worn the mantle
continuously for a full day" was ambiguous about whether that meant a
literal 24-hour timer or specifically passing through a night's rest.
Now explicit: "This only begins functioning after the wearer has worn
the mantle through a full night's rest, without receiving its benefits
during that rest" — the mantle needs one full rest cycle to activate,
during which its own benefits don't apply yet.

### Shawl of the Land = 5.5 — a real anchor for "doesn't need to eat," not just Narrative Utility

Two components. The **+1 Health from a full night's rest** piece uses
Health's own guaranteed-harm rate (4/point, the same basis as Feathered
Sandals' fall-safety re-derivation) directly: `Value = 1 × 4 = 4`.

The **"doesn't need to eat or drink"** piece got a real anchor instead
of the usual Narrative Utility fallback: Travel Rations (`I023`, the
plain, no-bonus Level 1-5 Food item — "enough food for a single person
for an entire day," nothing else) needs `Total Materials: 1` with no
type specified, and this project's own crafting convention is "a
material is baseline worth its Level in Gold" (`convert.py:339`). At
Level 1 that's **1 Gold** — through the established `Gold = 1.5` rate,
**1.5 raw Value**. Per the designer, that's the credit for this piece:
the value of the basic Level 1 food item this shawl makes unnecessary.

`Value = 4 + 1.5 = 5.5`. `Target = 6` (Level 2). **Net = −0.5** — a
clean, close fit.

Wording clarified the same way as Watcher's Mantle (`items.csv` `I150`,
regenerated into `data/items.json`): "worn continuously for 24 hours"
→ "This only begins functioning after the wearer has worn the shawl
through a full night's rest, without receiving its benefits during
that rest."

**Known inconsistency, kept deliberately.** Both components here are
daily-cadence (once/rest), not per-encounter — under the once/day
`Target = Level × 6` convention used elsewhere (Crown of Glory,
Choker of Defiance below), this should really be checked against
`Target = 12`, not the standard `Target = 6`, which would make it read
as badly undervalued rather than a clean −0.5 fit. Per the designer,
left as-is anyway — Shawl of the Land is accepted as a deliberate
exception to the once/day Target convention rather than rescoped to
match it, since compared against the standard per-encounter Target the
number already lands well. Worth remembering if this item ever gets
revisited: the −0.5 Net is real only under the standard Target, not
the once/day one this item's own cadence would technically call for.

### Cape of Many Pockets — cut, duplicates existing Belt items

Level 3. "The cape has 12 pouches, each an easily-accessible container
that can hold an object no larger than 1 meter in any dimension.
Stored items are weightless and cannot be damaged." Checked against
Belt's own lane ("carrying items," `RULES_DESIGN.md:129`) and found
to be a clean duplicate, not just a thematic overlap — two existing
Belt items already do this exact job: **Placeholder's Bottomless
Belt** (`I189`, Level 1, 20 pouches for small objects — the same
"many pouches" shape, more pouches, a third the Level) and **Sash of
Deep Pockets** (`I105`, Level 3, 20 cubic meters of capacity-gated
storage — bigger and more flexible at the same Level). Nothing about
Cape of Many Pockets carved out real space between those two. Per the
designer, cut entirely rather than ported to Belt, since Belt already
covers this ground better. Removed from `items.csv` (`I174`),
regenerated into `data/items.json`.

### Snowfall Drape = 8.25 — redesigned to a fixed Level 3, fixed 2 degrees, Burst 1 footprint

Originally Level 1-5, "leave snow in the first 3 spaces you move from
that action. Those spaces each gain `[Level]` degrees of Difficult
Terrain." Difficult Terrain's own rate is non-linear and hard-capped at
degree 2 (`0/2.75/8.25/8.25` for degrees 0/1/2/3+, per the Speed-4
baseline derivation above) — so this had the same plateau shape Cowl of
Tranquility had before its fix, except landing the opposite way: priced
per-creature-caught against a "clever player really bogging down
enemies" framing (2-4 creatures caught across an encounter), even the
most conservative case already blew past Target at Level 2 and got
worse at every Level above it. Reworked from scratch rather than patched:

- **Footprint changed from a 3-space line to Burst 1**, centered on the
  space the wearer moved from (see the new `Burst (X)` keyword,
  `glossary.md`) — a deliberate nerf as well as a terminology cleanup.
  A straight 3-meter line forces a full 3-meter crossing on anyone
  walking its length; Burst 1 is a circle of diameter 2m, so the
  worst-case straight-through crossing drops to 2 meters.
- **Degrees fixed at 2**, no longer scaling with Level — Level 3-5
  bought nothing extra under the old `[Level]` scaling anyway, since
  degree hard-caps at 2, so tying the item's own Level to that number
  was always going to either underdeliver (Level 1) or plateau
  (Level 2+). Fixed magnitude, Level now just sets where it sits
  against Target.
- **Crossing cost is stepped, not linear** — a single move action
  already covers up to Speed (4m baseline) for free, so terrain cost
  only bites once the ground covered exceeds what one action would
  normally take: crossing 1m of degree-2 terrain costs the same 1
  action a clear-ground move would (0 extra); crossing the full 2m
  diameter costs 2 actions against a normal 1 (**1 extra action**,
  `Value = 1 AP's value (2.75)`). No partial-action credit for "half a
  space" — the cost is 0 or 2.75 per space actually crossed, nothing
  between.
- **Priced at 3 creatures caught, each crossing the full diameter**:
  `Value = 3 × 2.75 = 8.25`. Against `Target = 9` (Level 3), **Net =
  −0.75** — a clean fit, and a more defensible creature-count than the
  old line-footprint's "chokepoint catches everyone forced through,"
  since a round Burst can be approached (and partially dodged) from any
  direction rather than only blocking one lane.

`items.csv` (`I065`) updated: Level `1-5` → fixed `3`, Cost blank/`Value
Per Level: 20` → fixed `60 Gold` (matching the existing 20-Gold/Level
convention), Effects reworded to "Once per encounter, when you move,
you may ruffle the cloak and leave snow in Burst 1 of the space you
moved from. Those spaces each gain 2 degrees of Difficult Terrain that
last for the encounter." Regenerated into `data/items.json`.

### Choker of Defiance = 5.4×Level — Sift's suit-pool credit derived, locking clause kept

Originally `[twice Level]` charges, "spend X charges to Sift X cards and
add their suits to the suit pool" before a flip. Reworked in three ways:

- **Timing moved to an Interrupt after a flip** — it adds the sifted
  cards' suits to *that flip's* suit pool, so it needs to resolve
  before the flip's effects land, same window `Play` from hand already
  uses to feed a suit pool reactively. "Before making a flip" didn't
  actually support that.
- **Suit-pool credit properly derived**, not folded silently into
  Sift's plain 0.60/card rate (which only covers the "stack the deck"
  future-draw benefit, not this). Per the designer's correction, each
  matching-suit card grants its *own* Extra Success (not just "does at
  least one match" — the model Good Luck's 2.4 correction used), so the
  right measure is **expected number of matches**, linear via
  expectation: each card is an independent 13/52 = ¼ chance to match a
  given suit, worth `¼ × 2 (Extra Success) × 0.5 (not every flip cares)
  = 0.25/card` at the naive floor. Bumped to **0.30/card** (designer's
  judgment call, same shape as Card's premium over Good Luck's own
  floor) to credit suits sometimes triggering more than a plain Extra
  Success. Combined per-card value: `0.60 (stack the deck) + 0.30
  (suit pool) = 0.90/card`.
- **Locking clause kept deliberately** (not dropped even though a flat
  charge cap alone would have worked) — spending a charge locks the
  choker until it unlocks during the Discard Cycle of the wearer's next
  full night's rest, at which point the wearer shuffles their discard
  pile into their deck. Destroying it is the only way to remove it
  early. Per the designer: this stops a clever player from using it to
  freely stack the deck for the next adventuring day — "use it or lose
  it."

**Pricing**: `2 × Level` charges, each spending 1 to Sift 3 cards:
`Value = 2 × Level × 3 × 0.90 = 5.4 × Level`. Against the once/day
`Target = Level × 6` (confirmed: this is exactly `Level × 3`
per-encounter × the standing 2-encounters/day assumption, not a
separate constant), **Net = −0.6 × Level** — a clean, consistent 90%
funded at every Level 1-5, not just one sweet spot. `items.csv` (`I151`)
Effects updated, regenerated into `data/items.json`.

### Cloak of One Thousand Feathers = 6.0 — three components, not one blown-up fall-damage number

Level 2, 40 Gold. "Whenever the wearer would fall, instead they glide —
moving 5 meters toward the ground and 5 meters horizontally, as they
choose — ignoring any effects of falling from a height regardless of
distance. This takes no action to do." Structurally different from
Feathered Sandals (`Value = 4.0`, ignores *up to* 10m): this has no cap
at all, and the rulebook's own fall rule has no ceiling either, so a
naive "construct a representative extreme fall and price the full
guaranteed-harm prevention" approach could land almost anywhere
depending on how tall a fall gets picked — tried a 20m case first
(`Net ≈ +16.67` at Level 2), which only showed the question was
underspecified, not that the item was actually that strong.

Per the designer: the big-fall framing has it backwards. Falls large
enough to matter as *damage prevented* are rare and not really the
point; the real benefit is the **opportunity** the item creates — jump
off something as a deliberate way to solve a traversal problem (skip
climbing down, rappelling, or finding a longer route) — plus the
diagonal glide (5m down *and* 5m horizontal, wearer's choice) meaning
the movement isn't wasted the way a straight fall would be. Repriced as
three separate components instead of one number:

- **Base fall-damage prevention**, anchored to the same modest,
  plausible case Feathered Sandals used (not an extreme height, per the
  designer's framing above) — 6m fall, baseline reduction 3:
  `(6−3) × 4 (Health's guaranteed-harm rate) × ⅓ (niche tier) = 4.0`.
- **Uncapped tail-risk bump**: a small premium over Feathered Sandals'
  own 10m cap, since a fall beyond that is unlikely but does still fully
  resolve here where Feathered Sandals wouldn't help at all. Kept
  deliberately modest per the designer's read that this isn't the main
  event: **+1.0**.
- **Movement/traversal utility**: the actual headline benefit — no
  combat-mechanic anchor, so priced at the same Narrative Utility
  niche-convenience rate used elsewhere this pass (Cloak of Caches,
  Diver's Necklace: `⅓ × 3 = 1`): **+1.0**.

`Value = 4.0 + 1.0 + 1.0 = 6.0`. Against `Target = 6` (Level 2), **Net =
0** — confirmed by the designer. No changes to `items.csv` (`I173`) —
Level, Cost, and Effects text were already correct; only the pricing
derivation needed resolving.

### Cloak of Faces — cut, was never meant to be in the main list

Level 5, 100 Gold. "Placed over the face of a recently-deceased
humanoid, after a full round the cloak steals the corpse's face...
after wearing the cloak for a full day, the wearer becomes attuned to
it... for 2 AP, the wearer may raise the hood and replace their face
with any face the cloak has stolen — this actually changes their
features, not an illusion." Per `RULES_DESIGN.md`'s "explicit judgment
calls" note from the original drafting pass: this item was sitting in
the old design doc's "THE BIN" (a rejected-ideas dump), not the main
item list, and only got drafted into `items.csv` by a broad "draft up
entries for all of those items" instruction that didn't distinguish the
bin from the real list — flagged at the time as possibly intentionally
shelved, never resolved either way until now.

Mechanically it would have been a real outlier too: every existing
Masquerade-family effect (Practiced Persona, One of Many Faces, Hat of
Disguise) is a disguise check — Good Luck on it, or an auto-success —
still beatable by an opposed Insight check. This was an unconditional,
undetectable-by-any-check actual transformation, with no real precedent
to price against. Per the designer: bin it — Hat of Disguise is the
right analogue for this design space already, and Cloak of Faces was
"just a fun idea that didn't pan out." Removed from `items.csv`
(`I152`), regenerated into `data/items.json`. Nine items remain in the
Neck slot: Cloak of Caches, Diver's Necklace, Snowfall Drape, Shroud of
Shadowy Stillness, Watcher's Mantle, Shawl of the Land, Choker of
Defiance, Cloak of One Thousand Feathers, and Worry Token — the last of
which is still open (see next).

### Worry Token = suit-keyed Sift, Level 2/4

Originally a GM-secret random table (3 charges/day, "more often than not
nothing happens," otherwise one of six effects — a flat +2 to "the
second flip within 2 hours," a vague social nudge, a confusingly-timed
Defense bonus, plus three usable ones: heal, ignore Physical Resist,
draw a card after 6 hours). Reworked from scratch — the vague/broken
effects had no real anchor, and GM-fiat selection doesn't fit a game
this card-driven.

**Resolution mechanism**: spend 1 charge to Sift 1 card, and the suit
determines the effect — reusing the established `Sift` mechanic
directly (Sift's own 0.60/card value applies to every activation,
regardless of which branch fires) rather than inventing a new reveal
mechanism. Each suit's effect is built from that suit's own established
identity (`RULES_DESIGN.md`'s Suit portfolio table and archetype notes),
not an arbitrary pick:

- **♥ Hearts — heal 1 Shallow Health (4.0).** Hearts' clearest
  "why hand me cards" hook is already healing-scales-with-Hearts
  (confirmed real per the archetype notes); Health only comes in whole
  points, so this is the smallest possible unit, not an attempt to match
  the other three branches' magnitude.
- **♣ Clubs — you are Hasted three times (3.3, 3-stack rate).** Clubs'
  established defensive identity ("Fire Ward, Hasted, Shift"). Bumped
  from an original 1-stack proposal (0.55) to 3 stacks specifically to
  close the gap with Hearts' fixed 4.0, since Hasted (unlike Health) can
  flex to hit a target magnitude.
- **◆ Diamonds — your next two attacks this encounter deal Shadow
  damage instead of their normal type (4.0).** Diamonds' own element is
  Shadow (established suit↔element mapping), so this is the "generic
  elemental conversion" every suit gets for free. Priced off an assumed
  **average 1 point of Physical soak per hit** (the designer's own
  estimate) — bypassing it is worth `1 × 2 (Damage's hit-gated rate,
  Locked) = 2.0/attack`, `× 2 attacks = 4.0`. Scoped to "this encounter"
  (not "this hour") to match the other three branches' combat framing.
- **♠ Spades — draw 2 cards, then discard 2 from your hand (3.32, using
  the new Hand Filtering rate above, linear for 2 cards).** Checked
  against `RULES_DESIGN.md`'s suit archetype notes before finalizing:
  Spades is explicitly "the precise-combatant/**analyst** suit," a
  direct match for calculated hand-filtering — a stronger fit than
  Diamonds' "generalist/skill-monkey" archetype, which was briefly
  considered instead before this check.

**Pricing**: `Value/charge = 0.60 (base Sift, every activation) +
avg(4.0, 3.3, 4.0, 3.32) = 0.60 + 3.655 = 4.255`. Following
`items.csv`'s existing non-contiguous-Level convention (same shape as
Coat of Knit Flesh's `Level: 2, 4`): **3 charges at Level 2** (`Value =
12.77` against `Target = 12`, **Net = +0.77**) and **6 charges at Level
4** (`Value = 25.53` against `Target = 24`, **Net = +1.53**) — both
land at the same ~106%-funded ratio, since charges and Target both
scale directly with Level. `items.csv` (`I211`) updated: Level `2` →
`2, 4`, Cost `40 Gold` → blank/`Value Per Level: 20` (matching the
20-Gold/Level convention), Effects rewritten for the suit-keyed
mechanic. Regenerated into `data/items.json`.

**Later swapped to Ring** (see Fate's Grasp below, priced right after
this) — Worry Token's own math is untouched by the swap, only its Slot
field moved.

**The rule itself changed.** Scaling magnitude per stack (Hasted's
shape) was considered and rejected: Resist reduces damage 1-for-1 per
point with no upper bound, so an unbounded per-stack scale would let a
character with enough Ward stacks become functionally immune to a
damage type for as long as the buff lasts — several existing effects
already grant enough stacks to make that a real risk, and trivializing
a fight built around a specific element is exactly the failure mode to
avoid. Instead, per the designer: **Ward's flat bonus doubles, from +1
to +2 Resist**, keeping the boolean "any stacks → this flat bonus"
shape — stacks still only ever buy *duration*, never a growing wall.
`scripts/glossary.md` and the regenerated `data/*.json` now say +2.

**The value derivation**, now that the magnitude is fixed: unlike
Taunted/Frightened's flat 2.2/turn (a per-flip penalty with no
encounter-timing dependency), Ward's payoff rides on Resist's own
already-derived rate, which is an *encounter-aggregate* built from
Baseline's round-by-round taper (enemies active, and therefore hits
landing, are front-loaded — round 1 sees roughly 9× round 5's hit
volume). Ward decaying 1/turn while covering the *early*, hit-dense
rounds is worth a lot more per stack than the same stack count spent
covering the quiet tail — the opposite shape from Hasted/Slowed's
compounding, and different again from Taunted/Frightened's flat
linear rate. Assuming (same logic as Hasted, a proactive buff on your
own side) it's applied at the start of a fight against a known or
suspected threat, so stack 1 covers round 1, stack 2 extends into
round 2, and so on:

| Stacks (rounds covered) | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Fire — Value | 0.72 | 1.28 | 1.68 | 1.92 | 2.00 |
| Fire — Per-stack | 0.72 | 0.64 | 0.56 | 0.48 | 0.40 |
| Frost/Brilliant/Shadow — Value | 0.36 | 0.64 | 0.84 | 0.96 | 1.00 |
| Frost/Brilliant/Shadow — Per-stack | 0.36 | 0.32 | 0.28 | 0.24 | 0.20 |

(Doubled straight through following the Resist double-discount
correction above — the curve's shape is untouched, only the per-point
rate it's built on changed.) Both cap at exactly `2 × Resist's own
per-point rate` (2.0 Fire, 1.0 others) at 5 stacks — a full Baseline
encounter's worth of coverage,
matching the same realistic-window cap every other keyword in this
bucket uses. Genuinely **diminishing** returns per stack, the third
distinct shape in this whole bucket (alongside Bleeding/Necrotic's
capped taper and Crippled/Vulnerable/Hasted/Slowed's compounding) —
worth stacking up to cover a fight's opening, but each additional
stack buys less than the last, exactly the opposite incentive from the
immunity-risk shape that got rejected.

### Dryad's Mantle = 6.0, follow-up pass — an avoided hit priced the same way as Pillar Ring's protection, at a higher realization rate

Level 2, 40 Gold, Neck. The third and final dice-game Charm
translated this pass (same source as Pillar Ring/Ring of Comets
above) — picked for Neck on mechanical/flavor fit rather than a
Material Type gap, since Precious was already closed out by the other
two.

**Mechanic**, once per encounter for 1 AP: plant a sapling in an
empty space within 10 meters; while within 10 meters of it, Interrupt
an attack that would hit you, for 0 AP, to Shift into its space,
remove it, and the attack misses instead. Reworked from the original
"still take the hit, heal 1 Health after" — per the designer, no heal
at all, which meant the mechanic needed to actually resolve *something*
in exchange, not just lose its only payoff. Landed on the stronger
escape-valve reading (the attack never lands, rather than landing and
then getting patched up) since a Technique-style Interrupt on "would
hit you" naturally sits *before* the triggering action's effects
resolve (`rulebook.md`'s own Interrupt rule), and because a pure
reposition-after-eating-a-hit version would have nothing left to price
at all once the heal was gone.

**Value**: same anchor as Pillar Ring's own protection component — a
fully avoided hit is worth the old balance spreadsheet's descriptive
"Average Health lost per hit: 2.25" × Health's guaranteed-harm rate
(4) = 9.0. Per the designer, this fires in about **⅔ of combat
encounters** — notably more reliable than Pillar Ring's own ⅓ niche
tier, since staying within 10 meters of a sapling you planted yourself
is a much easier bar to clear than the battlefield geometry Pillar
Ring's line-of-sight protection depends on: `9.0 × ⅔ = 6.0`. `Target =
6` (Level 2), **`Net = 0`** — an exact fit, the third of these three
translated Charms to land exactly on Target.

**Base Item Options set to `I002,I003`** (Basic Clothing or Basic
Jewelry), not a bespoke standalone material — per the designer, every
Masterwork item should tie back to a real Base Item, with its own
flavor Main Materials layered on top rather than floating free. This
wasn't a new rule invented for this item: every one of the 10 other
existing Neck items already uses exactly this pattern (`I002,I003`
together), letting the physical form — cloak or necklace — stay the
crafter's choice rather than something the designer pre-decides per
item. This item just hadn't been checked against that existing
convention until the designer raised it explicitly; Main Materials
`Wood` (sapling/nature flavor) sits on top of that base, same as
Shawl of the Land's own Wood or Clarion Cord's own Precious already do.

## Social Encounter Baseline — the combat Baseline's counterpart, built from scratch

Surfaced while trying to price Stoic Collar (below): unlike combat,
which has real numeric anchors throughout (`rulebook.md`'s own worked
examples, `50% avg hit chance`, `1.875 hits/player/encounter`, etc.),
Social Contests — retermed **Social Encounters** going forward, per the
designer's own move away from the old "Contest" framing — had nothing
equivalent. `rulebook.md` deliberately leaves successes-needed and
Pressure's accrual rate to GM judgment, so pricing anything that
touches Pressure meant constructing a representative baseline from
scratch, the same project the old archived spreadsheet's `Baseline` tab
did for combat. Everything below is a new, explicit estimate — not
derived from existing rules text the way combat's numbers were — and
should be revisited if actual play shows it's off.

**Why build this at all, rather than eyeball Pressure item pricing the
way Narrative Utility items get a labeled guess:** Pressure interacts
with itself nonlinearly (Bad Luck stacking, a hard failure threshold,
Support's success chance collapsing as it stacks) in a way that no
flat per-point rate can capture honestly. The first attempt at pricing
Stoic Collar's mechanic using just the already-Locked `Concession/
Pressure = 2.2/point` rate landed on a plausible-looking but untested
number — building the actual round-by-round model is what caught that
it was wrong by a wide margin once checked against real dynamics (see
Stoic Collar's own writeup below).

### The assumptions, and why each one was picked

- **Party composition**: one character built for social checks (+6
  Skill Total) leading Statements, three others Supporting (+4 each).
  Not derived from anything — the designer's own estimate of "a
  reasonably-built party, not a specialist min-max," picked as the
  representative case to price against rather than either extreme.
- **Difficulty 13**, giving the main character success on a card **≥7**
  and Supporters success on **≥9**. **Known discrepancy, flagged rather
  than silently resolved**: `rulebook.md`'s actual Supporting rule uses
  a **flat difficulty of 11** for every Support check, regardless of
  what's being supported — not derived from the specific Statement's
  own difficulty the way this baseline assumes. Under the real rule, a
  +4 Supporter would succeed on **≥7** (`11−4`), meaningfully easier
  than the ≥9 this baseline uses. This baseline keeps the designer's
  own stated numbers as given (a deliberate simplification for this
  exercise), but real play following the literal Supporting rule should
  see Support hold up better than everything below suggests — worth
  reconciling in a future pass, either by adjusting this baseline or by
  reconsidering whether Support really should scale with the specific
  check's difficulty for Social Encounters specifically.
- **5 successes needed**, 1 per successful Statement plus 1 per Extra
  Success (suit-pool match). Per the designer, representing a
  "prolonged, not one-off" Encounter — the kind that actually calls for
  tracking Pressure at all, as opposed to the single-check case
  `rulebook.md` says most social interactions resolve as.
- **Pressure +1 after every round**, applying its Bad Luck to **both**
  the Statement and every Support check made that round. Per the
  designer, this needs its own `rulebook.md` clarification (added
  below) — the current text only says Pressure hits "Statements," and
  a Support check is textually a separate flip, not a Statement itself.
- **Fail at Pressure 5** (checked against fail-at-4 too; 5 fits the
  designer's own described shape — "some parties finish in 2 checks
  with good luck, others drag to 4" — much better, since fail-at-4
  leaves almost no room for a 4-round encounter to still be winnable).
- **All cards drawn from a Good/Bad Luck flip count toward the Suit
  Pool**, not just the one used for the pass/fail result — per the
  designer: "if they have 2x good luck and flip 3 clubs... they'd get 4
  total successes." This is a real interpretation of the existing Extra
  Success rule (`rulebook.md`'s Making an Attack section: "an Extra
  Success for each card in your suit pool matching") that isn't
  currently spelled out for the multi-card Good/Bad Luck case — also
  flagged for a `rulebook.md` clarification, though not yet added
  (affects every Good/Bad Luck check in the game, combat included, so
  it's a bigger, separate change than this pass's scope).
- **Card-spending rescue, assumed available "most of the time."** Per
  the designer, a party is assumed to have a suitable card free for
  their main Statement-maker more often than not. Modeled precisely as
  two cases: **net Good Luck or neutral** (Support successes ≥
  Pressure) — *any* failure is rescuable, since failing there means
  zero of the drawn cards cleared the difficulty, and one more
  (assumed-high) card always fixes that — so this case becomes a
  **guaranteed success** under the assumption. **Net Bad Luck**
  (Pressure > Support successes) — only rescuable if *exactly one*
  drawn card was the spoiler; two or more low cards can't be fixed by
  swapping just one, so this stays probabilistic:
  `P(success) = (7/13)^n + n·(6/13)·(7/13)^(n−1)`, `n` = cards drawn.
  This assumption turned out to be the single biggest lever in the
  whole model — see the isolation check below.

### Methodology: exact combinatorics, not Monte Carlo

Every number below comes from an exact dynamic-program over the
distribution of "successes so far," advancing one round at a time
(convolving in that round's exact successes-gained distribution,
itself computed via closed-form order statistics on the uniform 1-13
deck — `P(max of n ≥ T) = 1-((T-1)/13)^n`, `P(min of n ≥ T) =
((14-T)/13)^n`), rather than sampling. Cross-checked against a
200,000-trial Monte Carlo run of the same rules (before the difficulty
tweak/card-rescue were added) — 8.32% exact vs. 8.3% simulated for the
same configuration, confirming the exact model is correct.

### The locked baseline: 57% win rate

Final configuration (party +6/+4, difficulty 13, 5 successes, Pressure
every round hitting Statement + all 3 Supports, fail at Pressure 5,
card-rescue assumed available):

| Round | Pressure | Support success % | E[successful Supports] | Main flip success % | E[successes this round] | Cumulative win % |
|---|---|---|---|---|---|---|
| 1 | 0 | 38.5% | 1.15 | 100.0% | 1.54 | 0.02% |
| 2 | 1 | 14.8% | 0.44 | 86.8% | 1.22 | 4.36% |
| 3 | 2 | 5.7% | 0.17 | 59.7% | 1.01 | 29.04% |
| 4 | 3 | 2.2% | 0.07 | 38.5% | 0.76 | 47.32% |
| 5 | 4 | 0.8% | 0.03 | 24.3% | 0.54 | **57.03%** (43.0% loss) |

**57.03%** sits where the designer wanted it — "closer to 50% than
75%," within the originally-stated 50-66% target band. Note this was
reached by testing several configurations (successes needed 3/4/5,
Pressure every round vs. every-other-round) before landing here; the
other tested combinations ran from 6.7% (harshest: every round, 5
successes, no card-rescue, support needing 10+) up to 98.7%
(gentlest: Pressure only every other round, full card-rescue) — see
git history for the intermediate passes if any of those numbers are
useful reference points later.

**The isolation check that mattered most**: with the exact same
difficulty tweak but card-rescue turned off, the same configuration
only wins 9.72% of the time — confirming the card-spending assumption,
not the difficulty numbers, is what does most of the work getting this
into a sane range. Any future change to how freely available cards are
assumed to be should expect a large swing in these numbers, not a
minor one.

### Stoic Collar = ~3, priced against the real Social Encounter Baseline instead of the abstract Pressure curve

Level 1, 20 Gold, Neck (`I2XX` — see item entry). Retired from the Head
slot's social-hat consolidation as "Stoic Skullcap," renamed since a
skullcap can't be a Neck item (that name only made sense back when
this was Head). Once per encounter, for 1 AP: ignore 1 Pressure the
party would otherwise apply this round.

**First pass used the abstract stacking-curve math** (`Concession/
Pressure = 2.2`, the multi-stack Good/Bad Luck table from Thrumming
Focus's own derivation) and landed on a plausible-sounding
`Value ≈ 1.3-2.8` depending on the exact wording tried. Once the actual
Social Encounter Baseline existed to check against, this turned out to
be unreliable in both directions:

- An **always-on** "ignore N Pressure every round" version, run through
  the real model, comes out wildly overfunded — `ignore 1` alone lifts
  the baseline's 57.03% win rate to **78.48%** (+21.45pp), pricing out
  at raw Value **~15.76** (weighted by how often each round is actually
  reached, using the same stacking-curve rate across all 4 checks/round
  it touches) — far past what any reasonable Level should carry.
- A **single-use, one-round** version (the one actually shipped) lifts
  the win rate by **+5.99pp** at its best timing (round 2 or 4) — a
  real, modest effect, not nothing, but nowhere near the always-on
  version's power.

**Why the always-on version blew up**: the card-rescue assumption in
the Baseline makes any round with "net Good Luck or neutral" (Support
successes ≥ Pressure) an automatic success. Reducing Pressure doesn't
just soften a linear penalty here — past a certain point it flips
rounds across that guaranteed-success line entirely, which the flat
per-point stacking curve has no way to see. This is the same
spiral-breaking dynamic noted in the Baseline's own card-rescue
isolation check, just showing up again from the item-pricing side.

**Landed on Value ≈ 3** for the single-use version as a considered
judgment call, not a clean formula output: converting the win-rate
delta into raw Value the same way as the always-on case (stacking-curve
harm removed × 4 checks that round) gives inconsistent numbers
depending on which round is assumed (`2.62` at round 4's Pressure
level, `8.78` at round 2's) despite both producing the *same* empirical
win-rate delta in the exact model — a sign the simple per-check-harm
approximation doesn't cleanly capture a one-time rescue's real
value the way it captures the always-on case's per-round tax. Given
that spread, `Value = 3` was picked as a defensible middle ground
rather than over-trusting either endpoint: `Target = 3` (Level 1),
`Net ≈ 0`. Flagged as a labeled judgment call, same as any Narrative
Utility item's own honest-guess convention — revisit if actual play
suggests this reads stronger or weaker than intended.

### Correction: Ward reimagined as flat Resist + a self-limiting absorption charge

Even after the +1→+2 fix above, Ward still read as chronically
underpowered — every existing Resist-granting item (this element's own
Masterwork gear included) came back meaningfully negative against its
own Target. Raising the flat Resist bonus further was already ruled
out (see above: unbounded magnitude risks eventual immunity to a whole
damage type). The fix instead adds a **second, self-limiting**
component rather than a bigger first one: each Ward stack can now also
directly absorb 1 Health loss from that damage type — the exact same
mandatory-substitution rule Protected uses (`glossary.md`'s Protected
entry was tightened to the same "instead" wording this pass, value
unchanged), just restricted to one damage type. This can't
create an immunity risk the way scaling the flat bonus would, since
it's consumed on use, not a permanent multiplier — the same reason
Protected itself was always safe to price at a real rate.

**Pricing the new component**: Protected's own rate is Locked at
3/stack (blocks any Health loss, unconditionally). A type-restricted
version only fires against one damage type — scaled by the same
damage-share logic Resist's own derivation already established:
*within a fight where that element is actually relevant* (the assumed
context for any item built around a known threat), roughly two-thirds
of incoming damage is that element. `(2/3) × 3 ≈ 2.0/stack`, uniform
across all four elements — the Fire-vs-other asymmetry lives entirely
in *whether* a fight becomes elemental-relevant at all (already
resolved to yes by the item's own premise), not in how concentrated
the damage is once it does. This is an **additive approximation**, not
a full joint-probability model — a stack that gets consumed early by
absorbing a hit can no longer also be sitting there extending the flat
Resist bonus's own duration, so treating the two components as
independently additive is mildly generous. Not worth a more exact
model yet given this is a first pass; revisit if it reads too strong
in play.

**Ripple**: this makes Ward's *universal* definition stronger, not
just a special case for one item. First estimated this at "7
Masterwork items, 12 Techniques" — a stale count from an earlier,
imprecise substring search that was actually matching "Resist," not
the Ward keyword itself. Grepping for `\bWard\b` directly found the
real scope is much smaller: only **Warmage's Draft** (fixed in this
same pass — see `balance_ledger.csv`, its own 5-stack Ward grant went
from Net 0.0 to roughly +10 before the trim) and **Spellblade** (`T100`,
a Technique, not priced against this model at all yet) actually grant
Ward. The larger set of items that looked like they should be affected
(Attuned Shroud, Elemental-Resistant Armor, Fortified Armor, Robes of
Resilience, Robes of the Elemental Lord, Charcoal, Elemental Warding
Amulet, Worry Token) grant a flat Resist stat bonus directly, not
Ward — unaffected by this change, and still the separate systemic
issue flagged in `balance.md`'s Open balance work.

Checked against the only two things in the catalog that currently grant
Ward: **Spellblade** (`[3×X]+1+[Hearts]` stacks — 4 to 17 at Level 1
depending on the card flip) massively over-grants relative to the
5-stack realistic ceiling, so most of a typical cast is already wasted
overkill under this model, independent of the rule change — a real
finding for whenever Spellblade itself gets balanced. **Elemental-
Attuned Tincture** grants Ward "that lasts for 1 hour" instead of a
stack count — a full hour comfortably outlasts a single 5-round
encounter, so that item doesn't decay mid-fight the way a normal
stacked grant does; it should just be priced at the flat full-encounter
rate (2.0 Fire / 1.0 others, doubled per the Resist correction above)
with no duration discount, not run through the stacking table above.

### Lifeforce Plate — refill-frequency framing, not a new per-stack rate

Lifeforce Plate (`I072`, Masterwork Torso) doesn't grant Protected
directly — it refills the wearer to 1 stack (Level 3) or tops back up
to 2 stacks (Level 5) whenever they'd otherwise be sitting at 0 or
under. Protected's own per-stack rate (3, Locked) isn't in question
here; the only real unknown is *how often* "the wearer has no/too few
stacks" actually comes up in a real fight — a refill-frequency
question, not a new mechanic to price from scratch.

Two framings were considered:

- **Strict**: reuse Resist's own "1.875 hits/player/encounter" anchor
  (10 enemy-rounds/fight × 1.5 attacks/round ÷ 4 players × 50% hit
  chance) as the refill count, treating every one of those hits as an
  instance where this item's Protected was up and got consumed. This
  collapses to Value = 1.875 × stacks × 3 — L3: 5.625 (Net −3.375), L5:
  11.25 (Net −3.75).
- **Broad** (adopted): Lifeforce Plate's actual trigger ("0 stacks of
  Protected") is looser than Resist's "a guaranteed major hit" —
  it also catches incidental chip damage, not just the big swing that
  anchor was built around. Estimated at ~2.5 "relevant empty moments"
  per encounter instead. Value = 2.5 × stacks × 3 — L3: 7.5 (Net −1.5),
  L5: 15 (Net exactly 0).

Went with the broader read: the item's own wording doesn't gate on
"took a hit," it gates on "currently has 0 stacks," which is a wider
net than 1.875 was ever meant to capture. Landed with L3 still a bit
under Target and L5 an exact fit — both accepted, consistent with the
rest of this Torso cluster's below-budget Masterwork allowance.

### Storage capacity — priced as AP saved on a realistic-use cap, not raw pouch count

First applied to the Belt slot's three Storage items (Sash of Deep
Pockets, Smuggler's Belt, Placeholder's Bottomless Belt) — reusable for
any other Storage-archetype item (7 total in the catalog). `rulebook.md`'s
Retrieving Items rule is the key fact: a belt pouch is already an "easy"
1-AP location, with no stated mundane capacity limit, so a Storage item
isn't saving AP over a normal pouch — it's converting a soft,
GM-adjudicated "sure, you can probably fit that" into a hard mechanical
guarantee. That means raw pouch count (5, 12, or 20 across the three
Belt items) isn't the right thing to price directly: a character rarely
wants more than a handful of consumables in easy reach beyond what a
normal belt already plausibly holds, so pouches past that point buy
headroom against GM pushback, not new mechanical value.

**Model**: cap the "genuinely extra slots used" at **3** regardless of
an item's nominal pouch count, value each at the AP saved retrieving
from it (1 AP, 2.75/point per `1 AP,2.75,...` in `balance_weights.csv`),
realized at the niche/rare trigger frequency (⅓, the new Situational
Multiplier) — a capacity crunch big enough to matter isn't an everyday
occurrence. `Value(capacity) = 3 × 2.75 × ⅓ = 2.75`, the same for every
Storage item regardless of pouch count, unless it has a real qualitative
differentiator worth pricing separately (Sash of Deep Pockets' pouches
fit 1-meter objects, not just small ones — credited 1 more slot at the
same rate, +0.917). A Level difference (Bottomless Belt's L1 vs. the
other two's L2) is the correct way to differentiate otherwise-similar
Storage items, not inflating the capacity component itself.

**Secrecy** (Smuggler's Belt): its "automatically fails to discover"
guarantee modeled as Good Luck-tier (2.4, a near-certain success — not
a modest edge) on a Stealth-adjacent concealment check, at the same ⅓
frequency: `2.4 × ⅓ = 0.8`, additive on top of the capacity component.

All Storage pricing scopes per-encounter (`Target = Level × 3`, `Rate
= 1`), same as everything else in this model, and assumes optimal use
throughout (the owner actually carries useful items in the extra
slots, or has something worth hiding when it matters) — the same
"rational player" convention used for elemental Resist picks elsewhere
in this model. [Corrected from an earlier once/day scoping (`Target =
Level × 4`) — see `balance.md`'s Belt Masterwork pass: capacity's real
value is the everyday convenience of freeing up 1-AP-reach slots every
single fight, not an occasional once-a-day crunch, so it belongs on
the same per-encounter footing as the rest of THE TABEL, not its own
daily window. This paragraph originally went stale after that
correction landed elsewhere and was never updated to match — caught
reviewing the full Storage item family together.]

**Large-object slot rate, now its own row.** The "+1 slot at the same
per-slot rate" mentioned above (Sash of Deep Pockets' 1-meter-object
pouches, Spacious Satchel's full 3-slot credit) is `2.75 / 3 = 0.917`
per slot — previously only stated in this prose, now also given its
own `balance_weights.csv` row ("Storage capacity component
(large-object slot)") since it's been reused across multiple items
without ever being formally tabulated.

### Preserving Larder = 5.0 — a money-saved-from-spoilage anchor, not the capacity model

Level 3, "Other" (no equipment Slot). Reviewed alongside the rest of
the Storage family per the designer's request, and it turned out *not*
to fit the capacity model above at all, rather than just needing its
placeholder Narrative Utility pricing (`Value = 3`, PENCILED IN)
swapped for the real thing. The capacity model's whole basis is AP
saved on retrieval — converting a belt pouch's soft "sure, you can
probably fit that" into a hard guarantee, scoped per-encounter because
that convenience recurs every fight. None of that holds for a bag that
can only ever hold Food: nobody is digging for rations mid-combat, so
there's no AP-retrieval story to price here at all, borrowed from
Spacious Satchel or otherwise.

**Per the designer**, the item's real value is what it saves the party
from *wasting* — food that would otherwise spoil a week after
gathering (`rulebook.md`'s Material Types section) gets preserved
instead, either to actually eat later or, less directly, to not need
to re-gather. That's the same shape as Shawl of the Land's own
"doesn't need to eat" credit (Neck slot, above): a real Gold number run
through the established `Gold = 1.5` conversion (`balance_weights.csv`,
"reciprocal of Baseline's own Value/Gold ratio"), rather than the usual
Narrative Utility fallback.

That needed a real number for "how much food does a kill actually
yield," which `rulebook.md` didn't have at the base-game level — only
a vague "larger kills have many more units, depending on their size"
line, and that line lives in the Goblin Game chapter specifically (its
own concrete anchor, "an adult Goblin has 5 Food worth of meat," is
scoped to that supplement, not Base Game). Generalized the Goblin
anchor into a base-game size table instead of inventing new numbers:
a rodent/fish/bird/insects-sized kill is good for 1 Food, a
person-sized kill for about 5 (reusing the Goblin figure directly),
and a larger beast (boar, elk, bear) for 10 or more. `scripts/
rulebook.md`'s Food bullet updated to match, regenerated into
`data/rulebook.json`.

**The math**: a large-beast kill (10 Food, Level 1 by default — most
mundane game is Level 1 baseline per "higher-quality materials can be
hard to find") is worth 10 Gold nominally (Materials are worth Gold
equal to their own Level) → `10 × 1.5 = 15` raw Value at the Gold
rate. A windfall big enough to actually risk spoiling waste — more
food than the party can eat or otherwise use inside the one-week
clock — isn't an every-fight or even every-day occurrence, so this
takes the standard **⅓ niche tier**, same as Smuggler's Belt's Secrecy
or Shadowdraw's concealment: `15 × ⅓ = 5.0`.

`Value = 5.0`, `Target = 9` (Level 3, unchanged), **`Net = −4.0` (56%
funded)** — lands in the same band as its Storage-family peers
(Spacious Satchel 61%, Sash of Deep Pockets 51%), not forced to fit,
just landing there. `design/balance_ledger.csv`'s `I254` row updated
to match.

**Distant Scroll Cases (`I114`) reviewed alongside this and left
unchanged.** Its own mechanic — two cases sharing a small pocket of
space across arbitrary distance, sized for documents specifically, not
a bag's worth of gear — was never really a capacity item either; it's
a narrow logistics/communication effect, correctly priced via
Narrative Utility already (`Value = ⅓ × 6 = 2`, `Net = −4`, 33%
funded). No change needed.

### Trigger frequency tiers, standardized — and a labeled-guess convention for Narrative Utility items

Surfaced pricing the Hands Masterwork slot, where several items needed
a "how often does this actually trigger" discount with no combat-
frequency anchor to lean on (unlike Resist's own 1.875-hits/encounter
derivation). The ad hoc "~⅓, niche" example used loosely across
earlier passes (Poisons, Dauntless Wrap, Storage capacity, secrecy
checks) is now **three fixed tiers**, per the designer — deliberately
no finer gradations than this:

- **1 (every encounter)** — something used almost every fight (an
  Encounter-style power, or a draw-speed saving that happens each
  combat, e.g. Armory Gauntlets' weapon-conjure). No discount.
- **½ (once/day)** — real, roughly-daily regularity, but not every
  single fight (a Skill Good Luck tied to genuine recurring demand —
  Field Surgeon's Handwraps' Medicine, once the designer pointed out
  several Techniques actually call for Medicine flips; Deft Gloves'
  broadened Craft).
- **⅓ (rarer than daily)** — the old catch-all "niche" bucket:
  Poisons, Dauntless Wrap's Down-threatening hit, Lifeforce Plate's
  "empty moments," a narrow single-use-case Skill bonus (Nimble
  Fingers' steal-specifically), someone actually searching you
  (Smuggler's Belt/Armory Gauntlets' secrecy).

Don't try to calculate a more precise rate for "comes up every other
day" or similar in-between cadences — per the designer, an item that
lands underpowered at the ⅓ tier needs redesigning, not a fancier
discount. That's a deliberate simplicity choice: these frequencies
were never going to be measured precisely anyway, so a small fixed set
beats an ever-growing pile of one-off fractions.

**Narrative Utility items** — a second, separate convention for
effects the model genuinely has no way to price at all (exploration/
puzzle value, not combat): `Value = ⅓ × the item's own Target`.
Explicitly **not** a derived discount the way the frequency tiers are
— it's a flat, labeled guess, formalized only so the whole category
(Placeholder's Grasping Gloves, Gloves of Spatial Distortion) gets one
honest, consistent number instead of a different ad hoc pick per item.
Any item using this convention should say so plainly in its own
pricing note, the same way every other flagged judgment call in this
file gets called out rather than presented as more rigorous than it
is.

## Ring slot — first pass

15 items. Two flagged as possibly mis-tagged before pricing started —
checked against the archive source docs (`archive/flagonquest_site_other.md`):
**Elemental Warding Band** (`I208`, then "Elemental Warding Amulet")
was always `Slot: Ring` in the original doc despite its amulet/pendant
flavor text — not mis-tagged, just oddly named. Renamed and reflavored
to actually describe a ring. **Mendicant's Cord** (`I209`) was
originally `Slot: Waist`, an old slot that doesn't exist anymore — most
likely folded into the modern Belt, but Belt's established design lane
(`RULES_DESIGN.md:129`) is narrowly "carrying items," while Ring's is "a
specific active ability, or an augment to a specific skill/ability" —
a much better fit for Mendicant's Cord's active Defense-shifting effect.
Left on Ring; the stale "sash" fluff still needs a rewrite when that
item comes up.

### Elemental Warding Band = 2.72-5.28 (Fire) / 2.36-4.64 (other) — reused Ward's already-Locked rate directly

Level `1, 2`, `20/40 Gold`. "When this enhancement is created, choose
Fire, Frost, Brilliant, or Shadow. Once per encounter, you may grant 1
stack of Ward of the chosen type (2 stacks if Level 2) to yourself or a
willing creature you touch." Renamed from "Elemental Warding Amulet"
and reflavored to describe an actual ring (see the slot-check note
above) — no mechanical change from that alone.

Quick to price since Ward's rate is already fully Locked from the
Torso pass — no new derivation needed, just look up the table:

| Stacks | Fire (flat Resist + absorption) | Frost/Brilliant/Shadow |
|---|---|---|
| 1 (Level 1) | `0.72 + 2.0 = 2.72` | `0.36 + 2.0 = 2.36` |
| 2 (Level 2) | `1.28 + 4.0 = 5.28` | `0.64 + 4.0 = 4.64` |

Against the standard once/encounter `Target = Level × 3` (Level 1 = 3,
Level 2 = 6): **Net −0.28 Fire / −0.64 other** (Level 1), **Net −0.72
Fire / −1.36 other** (Level 2) — all four cases modestly under budget,
same shape as most other Pencil items in this pass.

**Added "or a willing creature you touch"** per the designer, for
flexibility (buff an ally instead of only yourself) — doesn't change
Ward's own raw value, but carries real option value the same way
Card's premium over Good Luck's floor does (timing/targeting
flexibility). Applied a modest, explicitly-judgment-call **+15%**
bump rather than a derived number: `2.72 × 1.15 ≈ 3.13` (Fire, Level
1), landing almost exactly on Target — a side benefit of the change,
not a target forced backward into the math.

**Considered extending to Level 5** (continuing the existing "stacks =
Level" pattern) — verified this doesn't hold up:

| Level | Stacks | Value (Fire) | Value (other) | Target | Net (Fire) | Net (other) |
|---|---|---|---|---|---|---|
| 3 | 3 | 7.68 | 6.84 | 9 | −1.32 | −2.16 |
| 4 | 4 | 9.92 | 8.96 | 12 | −2.08 | −3.04 |
| 5 | 5 | 12.00 | 11.00 | 15 | −3.00 | −4.00 |

The gap widens every Level rather than staying flat, because Ward's
flat-Resist component has diminishing per-stack returns that cap at 5
stacks, while Target keeps climbing a flat +3/Level regardless — a
structural mismatch, not something a flat bonus could patch. Per the
designer: kept capped at Level 1-2 as originally structured, rather
than stretched to a range that doesn't actually scale. `items.csv`
(`I208`) updated (Name, Fluff, Effects), regenerated into
`data/items.json`.

### Mendicant's Cord = 1.375-4.125 (context-dependent), Level 2 accepted below budget — Good Luck/Bad Luck instead of point-shifting

Level 2, 40 Gold. Originally "As a Move, you may touch yourself or a
willing adjacent creature and shift up to 2 points from one of their
Defenses to another — the raised Defense can't end up higher than the
lowered one's new value." Reworked entirely — moving discrete Defense
points didn't feel good to the designer, and the underlying value
question (is the reallocation actually useful) is the same either way,
so a cleaner mechanic was worth finding rather than pricing the
original as-is.

**New mechanic**: "On your turn, for 0 AP, you may choose either your
Dodge and Parry Defenses or your Vital, Mental, and Instinct Defenses.
Until you do this again, attacks against the chosen group have Bad
Luck, and attacks against the other group have Good Luck." Self-only
(the "or a willing adjacent creature" targeting was cut). The two
groups match Harried's and Vulnerable's own established Defense
pairings exactly (`glossary.md`: Harried hits "Dodge and Parry
Defense," Vulnerable hits "Vital, Mental, and Instinct Defenses") —
reusing an existing split rather than inventing a new one, and
simplifying what was originally going to be a "pick one Defense from
each group" sub-choice down to just picking which whole group gets
hardened.

**Pricing**: Good Luck and Bad Luck are priced identically (`2.2`
each), so protecting one group while weakening the other nets to
`Value = 2.2 × D`, where `D` = the net number of extra hits landing on
the protected group versus the weakened one over the encounter — a
direct consequence of Bad Luck/Good Luck's symmetry, not a new
derivation. Using the established `1.875 hits/player/encounter`
baseline (the same one Resist's own derivation uses) as the ceiling on
total hits, `D` maxes out at 1.875 (every single hit lands on the
protected group) — meaning the absolute best case is `Value = 2.2 ×
1.875 = 4.125`.

That ceiling **cannot reach Level 2's Target (6)** under any
circumstance, not just an unlucky one — a hard structural cap from the
encounter's own combat math, not a judgment call. Realistic cases
range from `≈1.375` (a genuinely mixed encounter, no reliable read,
using Resist's own Physical/elemental damage-share split — 2/3 vs
1/3 — as the read-accuracy proxy) up to close to the `4.125` ceiling
(a well-read, consistently lopsided encounter — a tank correctly
clocking "this room is all melee" and staying toggled that way the
whole fight). Per the designer: accepted at Level 2 anyway, on the
same "identity over hitting the exact number" basis as Acidic
Flask/Reeler earlier in this pass — many real encounters *are*
consistently lopsided rather than an even mix, so the realized value
skews well above the pessimistic blended estimate even though it can
never fully close the gap.

**Reflavored as an actual ring** while keeping the name: mendicant
orders (Franciscans, most notably) are historically defined by a
knotted cord/cincture worn as a vow-symbol, so "Mendicant's Cord" as a
name already has a real anchor independent of which slot it's worn on
— reworked to a ring shaped like a small knotted cord rather than
inventing an unrelated ring concept. The sacrifice-based mechanic
(harden one thing at the cost of another) also fits a mendicant's
core ethos — voluntary sacrifice in one place for protection
elsewhere — better than the original flat point-shift did. `items.csv`
(`I209`) updated: Name kept, Fluff and Effects rewritten, Base Item
Options corrected from `I002` (Basic Clothing, a leftover from the old
"Waist" slot) to `I003` (Basic Jewelry, matching Ring/Neck's
established convention). Regenerated into `data/items.json`.

### Mendicant's Cord, follow-up — the "genuinely mixed encounter" case may not be reachable yet

Checked directly against `design/enemy_sim/`'s real enemy-Action catalog
(not just the pricing math above): none of the five Combat Actions
(`tunables.ACTIONS`) target Bodily or Mental Defense — Defensive Melee/
Offensive Melee/Ranged Weapon all route to Parry/Dodge, Melee Spell/
Ranged Spell route to Dodge. Checked the full catalog in this doc's own
"Combat Actions" section too, not just the simulator's subset — Curse
and the three support actions don't target Bodily/Mental either. So
right now, *every* enemy attack targets the Dodge & Parry group, which
means choosing that group to protect is never a wrong guess — the
"genuinely mixed encounter, no reliable read" case the `1.375` floor
above assumes may not actually be possible under the current Action
catalog, not just uncommon.

Ran the actual card math on it (a generic Level 2 fighter, Accuracy 6,
against a Tier 2 PC's Parry/Dodge of 14): hit chance without Luck is
46.1%, drops to 21.3% with Bad Luck applied (a −24.8 point swing) —
confirming the protection is real and large, just currently guaranteed
rather than a genuine gamble. Not re-pricing off this alone — a future
Combat Action that does target Bodily/Mental (or a PC-facing ability
that does) would restore the intended risk, and the item's accepted
shortfall already leans on real play being lopsided anyway. Worth
revisiting if the Action catalog ever grows a Bodily/Mental option, or
if the gap is judged with intent instead.

### Ring of Charming, Assertive, or Bold Statements — cut, duplicates the Head hats

Level 1, 20 Gold. "Once per encounter, the wearer may gain Good Luck
on a Statement made using Rapport (if Charming), Persuasion (if
Assertive), or Presence (if Bold)." Same shape as Confident Cap/Cap of
Smug Confidence/Sympathetic Hat (Head) — Good Luck on a specific
social Skill, chosen at creation — with no real differentiation beyond
the slot. Per the designer, cut entirely rather than kept alongside an
already-established equivalent family. Removed from `items.csv`
(`I157`), regenerated into `data/items.json`.

### Galeforce Loop = 1 — plain Narrative Utility

Level 1, 20 Gold. Once/encounter flavor gust (snuffs torches, scatters
paper, disperses smoke, untraceable to the wearer) — no combat
mechanic. Same formula as Cloak of Caches/Diver's Necklace/Choker of
Silent Whispers: `Value = ⅓ × 3 = 1`, `Target = 3`, **Net = −2**.
Confirmed as-is, no changes needed.

### Poison Needle = 5.5, moved from Level 3 to Level 1 — same AP-savings shape as Quick Draw Belt

Originally Level 3, 60 Gold. "The wearer can spend a full minute to
place a dose of poison inside the ring, where it can remain
indefinitely. When the wearer declares an attack with a weapon, as an
Interrupt for 0 AP they may apply the poison in the ring to that
weapon." This saves exactly Poison's own application cost (2 AP,
charged once per encounter since a poisoned weapon persists) —
`Value = 2 × 2.75 = 5.5`, the *identical* derivation shape as Quick
Draw Belt (also "saves 2 AP once/encounter," also landing at 5.5).
Quick Draw Belt is Level 2 (Target 6, Net −0.5); at Level 3 (Target 9)
this same 5.5 landed at **Net −3.5**, a much bigger gap for
mechanically the same shape. At **Level 1** (Target 3), **Net = +2.5**
— a real overshoot, but the same ballpark as other accepted Level-1
overshoots this pass (Feathered Sandals +1.0, Immaculate Adhesive
+1.125), and closer to Quick Draw Belt's own per-Level fit than Level
3 ever was.

Checked whether "2 combats/day" changes this (the designer's framing,
assuming the ring gets used once per fight) — it doesn't: `Value = 5.5`
and `Target = Level × 3` are both already scoped per-encounter, the
same convention Quick Draw Belt uses, so the number of combats in a
day doesn't change the per-encounter comparison (multiplying by
combats/day would double-count what the per-encounter convention
already accounts for).

There's a real, unquantified flexibility premium on top that wasn't
folded into the number above: the designer's framing is "hold a more
conditional poison and choose exactly when to apply it" rather than
committing to one poison type blind, well before a fight — the same
"timing/targeting/optionality" shape as Card's premium over Good
Luck's floor. Left unquantified since the base case already clears
Level 1's Target comfortably without it (`+2.5`) — this only makes the
Level-1 placement more generously justified, not something that needed
deriving to clear a bar it was already clearing.

**Poison duration changed from "1 hour" to "until a full night's
rest"** as part of this (`glossary.md`'s `[Poison]` entry) — resolves a
previously-flagged, undecided open question (`RULES_DESIGN.md`: a
Poison applied too early under the old 1-hour window risked expiring
unused before it ever mattered). This specific item is exactly why it
came back up: Poison Needle's whole point is holding a loaded dose
indefinitely and applying it at the perfect reactive moment, which the
1-hour window worked directly against. Also fixed two stale "up to an
hour" references in `balance.md` that predated this change.

`items.csv` (`I085`) updated: Level 3 → 1, Cost 60 → 20 Gold.
Regenerated into `data/items.json`.

### Ring of Pure Elements = 2.0, moved from Level 3 to Level 1 — same conservative estimate as before, just a better-fitting Level

Originally Level 3, 60 Gold. "Once per encounter, when the wearer
makes a damaging spell attack, they may have it deal its damage as
Fire, Frost, Brilliant, or Shadow instead of its normal type." Same
"average 1 point of soak bypassed" assumption used for Worry Token's
Diamonds branch: `Value = 1 × 2 (Damage's hit-gated rate) = 2.0`. At
Level 3 (Target 9) this was a **Net ≈ −7** gap; at **Level 1** (Target
3), **Net = −1.0** — a much closer fit, and still a conservative
estimate, since no premium was added for choosing among all four
elements rather than one fixed type (unquantified upside, same
reasoning as Poison Needle's flexibility premium above — the base case
is close enough to Target without it). `items.csv` (`I158`) updated:
Level 3 → 1, Cost 60 → 20 Gold. Regenerated into `data/items.json`.

### Windrider's Loop = 5.5, bumped from 5m to 10m Range — new Range rate derived, reusing Speed directly

Level 2, 40 Gold. "Once per encounter, when making a weapon attack,
the wearer may increase that weapon's Range by 10 meters" (was 5m). No
existing rate for Range anywhere in this document, so derived fresh —
cleanly, since the real alternative to "attack from X meters farther
away" is "spend a Move action closing that same distance first, then
attack." Extra Range substitutes directly for movement, so it prices
identically to Speed's own single-instance rate (`0.55/meter`, already
used for one-shot movement effects like Push/Difficult Terrain): **Range
(single-instance) = 0.55/meter**, added to `balance_weights.csv`.

At the original 5m: `Value = 5 × 0.55 = 2.75` (exactly 1 AP's own raw
value, which tracks — this effectively saves the Move action you'd
otherwise spend before attacking). Against Level 2's Target (6), **Net
= −3.25**, a big gap in the same "clearly mis-Leveled" shape as Poison
Needle and Ring of Pure Elements.

Unlike Ward, Range has **no diminishing-returns curve** — the rate is
flat per meter with no cap, so a few different fixes were all
genuinely viable (worked through with the designer): stretch it to a
full Level 1-5 range at `5 × Level` meters (a clean ~91-92%-funded fit
at every Level, since both Value and Target stay purely linear); keep
Level 2 fixed and bump to `~11m` once/encounter; or keep 5m but allow
two uses/encounter (`Value = 2 × 2.75 = 5.5`). Per the designer: kept
as a single fixed Level 2 item, bumped to **10m** once/encounter —
`Value = 10 × 0.55 = 5.5`, **Net = −0.5**, a clean fit, same number the
"twice per encounter at 5m" option would have landed on, just via a
simpler single-larger-bonus mechanic instead.

One thing deliberately left unquantified: extra Range is sometimes
worth *more* than the movement it substitutes for, specifically when
moving isn't an option at all (surrounded, restrained, shooting across
a genuine gap). Real situational upside, same shape as Cloak of One
Thousand Feathers' unquantified traversal bonus — not folded in since
the base case already lands close to Target without it. `items.csv`
(`I187`) updated (5m → 10m). Regenerated into `data/items.json`.

### Bloodshard Ring — cut, no clean usage cap to price against

Level 2, 40 Gold. "Before making a spell attack that deals damage, the
wearer may spend X Health. If they do, the spell attack deals its
damage as Fire, and deals an extra X damage. If the spell attack only
has one target, then instead it deals an extra [twice X] damage."
Worked through in detail — the raw Health-for-damage trade turns out
close to a wash rather than a trap once AoE is correctly modeled as
applying the bonus *per target hit*: `Net = 2X(N−2)` for N targets,
break-even at 1-2 targets, genuinely profitable at 3+. The flat "deals
its damage as Fire" conversion adds a consistent `~2.0` on top (same
"1 point of average soak bypassed" logic as Ring of Pure Elements),
independent of target count.

Cut rather than priced, though — the text has no stated usage cap at
all ("before making a spell attack" reads as usable on every qualifying
attack), which makes it impossible to price cleanly without a realistic
per-encounter usage-frequency assumption the model has no way to
supply on its own. Per the designer, moved to `IDEAS_BACKLOG.md` as a
Technique idea instead, where a usage cap can be designed in from the
start rather than left open-ended. Removed from `items.csv` (`I081`),
regenerated into `data/items.json`.

### Tactician's Band = charges × 1.66, pinned to Level 2/4 at 7/14 charges — direct reuse of Hand Filtering

Originally Level 1-5, "`[five times Level]` charges per day, each:
expend a charge, discard a card from your hand, and draw a card." This
mechanic *is* the Hand Filtering primitive verbatim — no new derivation
needed, just apply the already-codified rate (`1.66/card`) directly.
Since the charge pool is a fixed daily allotment (not an ambiguous
realistic-usage-frequency question the way Sift's own rate needed
rescoping for), the total Value is just `charges × 1.66`, compared
against the once/day Target convention (`Level × 6`).

At the original `5 × Level` charges, `Value = 8.3 × Level` against
`Target = 6 × Level` — **Net = +2.3 × Level**, a consistent 138%-funded
overshoot at every Level, not a rounding-level gap. Per the designer,
pinned to a non-contiguous Level `2, 4` (`items.csv`'s existing
convention, same shape as Coat of Knit Flesh/Elemental Warding Band) —
but pinning the Level alone doesn't fix the ratio, since `Value` and
`Target` both scale identically with Level regardless of which ones are
offered. Landed on **7 charges (Level 2) / 14 charges (Level 4)**
instead (not `4×Level`'s 8/16, a close-but-not-quite fit): `7 × 1.66 =
11.62` against `Target = 12` (**Net = −0.38**), `14 × 1.66 = 23.24`
against `Target = 24` (**Net = −0.76**) — ~97% funded at both, the
closest fit found for this item. `items.csv` (`I080`) updated: Level
`1-5` → `2, 4`, Effects reworded to the fixed 7/14 charge counts
(matching Coat of Knit Flesh's "X (if Level N) or Y (if Level M)"
phrasing). Regenerated into `data/items.json`.

### Flamebinder's Promise = 1.5 — priced as a portable Level 1 War Magic, not the generic fresh-attack model's own guessed baseline

Level 1, 20 Gold. "Once per encounter, for 2 AP, the wearer may throw a
ball of fire at a nearby creature. This is an Acrobatics attack against
the Dodge Defense of a target within 5 meters, dealing 3 + [Mind] Fire
damage." A standalone, once/encounter, from-scratch attack — exactly
the shape the **"Pricing a fresh attack from scratch"** model above was
built for (Resist placeholder, priced at Damage's rate; a flat
Universal Harried credit; Autoswing subtracted as the opportunity cost
of spending the 2 AP on this instead of a normal attack).

The one real snag: the damage scales off the wearer's own **Mind**, and
no baseline Mind value has ever been established in this document —
`balance.md`'s own War Magic reference explicitly flags "no Baseline
Stat convention exists" for Mind, using illustrative 3/4/5 values tied
to *War Magic's own Level* (a Buildable Technique), which doesn't map
directly onto a fixed-Level item. **Per the designer, resolved by
treating this ring as a portable Level 1 equivalent of War Magic
(`T120`) itself** — War Magic is this project's own established
"what does a spellcaster's attack actually look like" reference point,
so reusing its own baseline directly is more grounded than constructing
a fresh Mind assumption from nothing. War Magic is itself an
Encounter-tagged Technique (2 AP, once/encounter) with the same base
line, "2 + [your Mind] Fire damage" against Dodge or Vital Defense,
melee range only ("An adjacent creature") — confirming the same
once/encounter, 2-AP cadence this ring already uses, just delivered via
Acrobatics instead of Sorcery Spell and with a fixed range instead of
melee-only. Mind **3** (the lowest value War Magic's own reference
table tabulates, at "Level 2") is used as the representative baseline —
the closest already-established anchor, not a fresh guess, though still
flagged as a judgment call rather than a firm fact, being the first
item this document has ever priced with a Mind-scaling formula.

- Raw Damage = 3 + 3 (Mind) = 6 Fire.
- Resist placeholder (elemental, skips the armor term) = 3 → `margin =
  6 − 3 = 3`, priced at Damage's own rate (2/point): **6**.
- Universal Harried credit (attack vs. Dodge Defense) = **+1**.
- Autoswing subtracted as the flat opportunity cost = **−5.5**.

`Value = 6 + 1 − 5.5 = 1.5`. `Target = 3` (Level 1). **Net = −1.5** — a
modest, accepted shortfall, the same shape as several other items this
pass that land close-but-under Target rather than needing a Level or
magnitude change.

**Range bumped from 5m to 6m**, per the designer, purely for flavor —
checked against the range breakpoints table (`balance_weights_notes.md`
above) and confirmed inconsequential either way: both 5m and 6m sit
well inside the "Short" tier's own 1-move-closable range, nowhere near
the 9m "still attacks" ceiling or the 10m "costs the attack" floor, so
the bump crosses no breakpoint and carries no separate Value credit
under this model (a fresh-attack effect's inherent Range isn't
separately priced the way Windrider's Loop's Range *rider* on an
existing weapon was). `items.csv` (`I078`) updated (5m → 6m).
Regenerated into `data/items.json`.

### Flamebinder's Promise, follow-up — the Resist placeholder (3) was a Bruiser-shaped guess, not a generic one

Checked against `design/enemy_sim/`'s Level 1 enemy model, built two
ways: a neutral fighter (no Role, no Defense-tier pick) and a
Bruiser-Role "power-attack" one. The Bruiser's ElemRes comes out to
**3** — matching this item's own placeholder almost exactly — but the
neutral fighter's ElemRes is only **1**, since Resist is small enough
at Level 1 that a single Role-derived point swings it by a lot in
relative terms:

| | Enemy ElemRes | Value | Net |
|---|---|---|---|
| Neutral fighter | 1 | 5.5 | +2.5 (183% funded) |
| Bruiser (power-attack) fighter | 3 | 1.5 | −1.5 (50% funded, matches the derivation above) |

So the original `3` wasn't a bad guess — it happens to land right on
the Bruiser case — but it isn't the generic one either, and this item's
Value swings harder on that choice than most (Ring of Comets, checked
the same way, only moved from 104% to 89% funded across the same two
builds — a linear-margin formula like this one doesn't get the same
cushioning a step-function one like Pillar Ring's "hits to destroy"
does). Not re-pricing off this alone — flagged here since it's a real
example of how much a pricing placeholder can move once a concrete
enemy model exists to check it against, worth keeping in mind for any
other item whose derivation leans on a guessed Resist value.

### Fate's Grasp = Sift, keyed to a daily card-spend total derived from the Cycles rule — moved to Neck, Level 4

Originally Level 2, 40 Gold, no Fluff written yet. "Whenever you discard
or play cards from your hand, after that effect is resolved, you may
Sift up to that many cards." No charge cap at all — fires every single
time a card leaves the hand via discard or play, for the rest of the
game.

**Why this isn't just a reuse of Sift's existing 0.60/card rate applied
blind.** That rate is explicitly calibrated to a once-per-day window
(~18 draws/adventuring-day); a Technique or item granting Sift on a
*different* trigger needs the same simulation re-run for its own actual
window, not a reused constant (see "What's still open" above — this is
exactly the case it flagged). Two questions had to be answered fresh:
how many cards actually get discarded/played from hand per day, and
whether 0.60/card is even the right rate to apply to each one.

**The daily card-spend total is derivable exactly, not guessed.** The
Draw Cycle gives `2 × (Cunning + Mind)` cards each day (`rulebook.md`'s
Cycles rule) — **12** at the "baseline stat = 3" convention already
used throughout this pass (Body, Agility, and now Cunning/Mind). The
Discard Cycle then unconditionally discards *whatever's left* in hand
before the next day's draw. Because of that, every card that enters
hand over a full day-night cycle also *leaves* it before the cycle
repeats — played, discarded as some ability's cost, or swept by the
Discard Cycle itself — with nothing carrying over. So "cards discarded
or played from hand per day" isn't a rough estimate, it's mechanically
**exactly equal to** the Draw Cycle's own daily income: 12/day at
baseline. (Flips themselves don't touch this count at all — a flip
draws straight off the top of the deck, per `rulebook.md`'s Skill
Checks section; "hand" cards are a wholly separate resource, fed only
by the Draw Cycle and whatever else explicitly draws to hand.)

**0.60/card is still the right rate**, despite the different trigger —
the discount is about how many future flips remain in the day for a
Sift's bias to pay off, not about what causes the Sift to fire. Since
Fate's Grasp's triggers land at roughly typical points across a normal
day (not bunched at the very end where few flips remain to benefit),
the same daily-cadence rate applies.

`Value = 12 × 0.60 = 7.2` at the original 1:1 ("Sift up to that many
cards"). Against the once/day `Target = Level × 6`: **Net = −4.8** at
the original Level 2 (`Target = 12`, 60% funded) — a real shortfall,
not a rounding one.

**Explored scaling the multiplier up instead of just dropping the
Level**, checking every clean integer multiplier ("twice," "three
times," "four times" the cards spent) against Levels 1-5:

| Multiplier | Value | Best-fitting Level | Net | % funded |
|---|---|---|---|---|
| ×1 (original) | 7.2 | L1 (`Target` 6) | +1.2 | 120% |
| ×2 ("twice") | 14.4 | L2 (`Target` 12) | +2.4 | 120% |
| ×3 ("three times") | 21.6 | **L4 (`Target` 24)** | **−2.4** | **90%** |
| ×4 ("four times") | 28.8 | L5 (`Target` 30) | −1.2 | 96% |

Whenever the multiplier equals the Level, the ratio is always the same
120% — not a new fit, just the same one repeating, since Value and
Target both scale by that shared number. The one genuine standout among
clean multipliers is **×3 at Level 4: 90% funded**, tighter than any
Level 2 or Level 3 pairing available — in the same close-but-under
range as Surestride Boots (−0.75) and Windrider's Loop (−0.5). Per the
designer: **locked in at Level 4, "Sift up to three times that many
cards."** `Value = 21.6`, `Target = 24`, **Net = −2.4**.

**Moved from Ring to Neck**, swapped with Worry Token (above) — checked
directly against `RULES_DESIGN.md`'s own slot table (Neck: "niche,
boring, passive utility — deliberately not interactive"; Ring: "a
specific active ability, or an augment to a specific skill/ability").
Fate's Grasp has no charges, no timing decision, no AP cost — it just
fires automatically off whatever the wearer is already doing, the
textbook Neck case. Worry Token is a deliberate charge-spend with a
real "use it now or save it" decision each time, the textbook Ring
case. `items.csv` (`I082`) updated: Slot `Ring` → `Neck`, Level `2` →
`4`, Cost `40 Gold` → `80 Gold` (Level × 20, matching this pass's flat
Masterwork convention), Effects reworded for the ×3 multiplier.
`items.csv` (`I211` Worry Token) updated: Slot `Neck` → `Ring` only —
its own Value/Target/Net derivation above is untouched by the swap.
Both regenerated into `data/items.json`.

**"Thrice" retired project-wide, replaced with "three times."** Swept
while writing this item's own effects text — per the designer, "thrice"
reads as an archaic outlier once the counting sequence goes past
"twice" and starts needing "four times"/"five times" anyway, where
"twice" itself has no plainer two-word alternative competing with it.
Every existing "thrice" across `items.csv` (Dauntless Wrap, Worry
Token's Clubs branch), `techniques.csv` (Solemn Perseverance, Strength
from the Slain), `features.csv` (Wild Magic), and `rulebook.md`
(Experience cost, the Carrick Gambling example) was swept to "three
times" in this same pass, so there's no lingering mixed usage. No
mechanical changes from any of these — wording only. `CLAUDE.md`'s own
documented convention updated to match.

### Heartbinding Band = 12 (recycled overheal, not rate-arbitrage) — Level 3

Originally Level 2, 40 Gold. "The wearer may spend 1 AP, place their
hand (the one with the ring) on an adjacent willing creature, and
spend any amount of Health. That creature then heals that much
Health." Two real problems surfaced before landing on a final number.

**A genuine Shallow/Deep rate arbitrage existed in the original
wording.** `rulebook.md`'s healing rule lets the recipient freely
choose Shallow or Deep for any healing received "unless the effect
specifies one type" — and Healing Deep (5/point, Locked) is worth more
than Healing Shallow (4/point, Locked), while spending Health as a
flat cost prices at the plain guaranteed rate (4/point, the same basis
Bloodshard Ring's Health cost used). A rational pair could pay from
Shallow and receive as Deep, generating `+1/point` out of the rate
mismatch alone, before any tactical value. **Closed by specifying the
type**: `items.csv` now reads "...heals that much **Shallow** Health,"
which the recipient no longer gets to override.

**With the arbitrage closed, a single in-combat activation is a
guaranteed raw loss, and that's intentional.** Healing Shallow (4) and
the flat Health-spend cost (4) cancel exactly, leaving only the 1 AP
cost (2.75, same opportunity-cost basis Wizardly Hat's first-pass "2 AP
to drink" version used) as pure debit: `Value = 4 − 4 − 2.75 = −2.75`
per activation, regardless of how much Health is moved in one action
(the AP cost is flat per activation, not per point). Per the designer:
**kept deliberately** as a combat-use penalty — this ring isn't meant
to be spammed mid-fight, the AP cost is the friction that enforces
that.

**The real value comes from a different mechanism: recycling
otherwise-wasted overheal, not the Shallow/Deep rate mismatch.**
Outside combat, AP isn't a binding resource (per this document's
existing "AP doesn't exist outside combat" precedent), so the 1 AP
cost stops mattering. A character already sitting at full Health gets
nothing from their own Recovery Cycle heal (`Heal = Body`, capped at
max Health) — that healing is simply wasted every day it happens to a
capped-out character. This ring lets the party redirect that
would-be-wasted heal to whoever actually needs it instead, converting
healing that would otherwise vanish into real Value the party wouldn't
have had. Using the Recovery Cycle's own formula directly (`Body`,
baseline 3) as the recycled amount: `Value = 3 × 4 (Healing Shallow,
Locked) = 12` — an exact fit against Level 2's once/day `Target = 12`
(`Net = 0`), not a coincidence, since both numbers come straight from
already-established rates/formulas rather than being tuned to match.

**Per the designer, bumped to Level 3 anyway** (`Target = 18`, `Net =
−6`, 67% funded) as a deliberate margin against a clever party pushing
past the single-donor baseline this estimate assumes (more than one
capped-out donor, more than one beaten-up recipient, in the same day)
— explicitly accepted as "a rulebreaking type of item," priced with
real headroom rather than right at the exact-fit line. `items.csv`
(`I084`) updated: Level `2` → `3`, Cost `40 Gold` → `60 Gold` (Level ×
20, matching this pass's flat Masterwork convention), Effects reworded
to specify Shallow Health. Regenerated into `data/items.json`.

### Flamefist's Approach — cut, pulled to the backlog as a Form Technique instead

Level 4, 80 Gold. Two powers (Brawl hit grants a free ≤2 AP Sorcery
Spell cast; Sorcery hit within `[Meditation Skill Total]` meters grants
a free Teleport-to-adjacent), each once/encounter, both uncappable by
discarding a card. Broken into components before pricing started —
Power 1 as a conditionally-hit-gated Autoswing (`5.5 × 0.5` for the
triggering Brawl attack's own hit chance, on top of whatever's already
baked into Autoswing's 5.5), Power 2 as an attack-enabler in the same
family as Slipstream Sandals/Windrider's Loop (the `[Meditation Skill
Total]` term turned out to just be the *range gate* for triggering,
not the teleport distance itself — the destination is always
"adjacent," so this isn't an unanchored-Skill-Total problem the way
Flamebinder's Promise's Mind scaling was), plus the discard-a-card
escape valve priced as its own component (a card's own value, 2.7,
spent to unlock an extra use).

Per the designer: cut before finishing the derivation — the whole
Brawl-hit-enables-Spell / Spell-hit-enables-Brawl-closing interplay
reads as a more natural fit for a **`[Form]` Technique** (a stance
entered/left at the start of a turn, per `glossary.md`) than a passive
Ring — the concept is "a martial-arts/spellcasting hybrid combat
style," which a Form's own toggled, turn-scoped nature suits better
than an always-on item ever could. Moved to `IDEAS_BACKLOG.md` rather
than priced, same call as Bloodshard Ring earlier in this slot.
Removed from `items.csv` (`I086`), regenerated into `data/items.json`.

### Luminous Signet = 11.0, confirmed at Level 4 — same trigger as Fate's Grasp, a genuinely different derivation

Level 4, 80 Gold. "Whenever you discard or play cards from your hand,
all allies in Burst 5 of you are each Hasted [cards discarded/played]
times." Same unconditional, uncapped discard/play trigger as Fate's
Grasp, but not the same math — three real differences kept this from
being a copy of that derivation:

- **Timing matters here, unlike for Fate's Grasp.** Sift's bias pays
  off no matter when it's granted; Hasted decays over roughly a 4-turn
  window, so a stack granted outside combat is essentially wasted
  before the next fight starts. Fate's Grasp's `12/day` (from the Draw
  Cycle's daily income) isn't the right volume here — this needed a
  per-*encounter* estimate of in-combat card-spend specifically, not a
  daily aggregate.
- **Hasted's curve is convex** (`balance_weights.csv`: `0.55/stack`
  base, rising toward `~2.2/stack`, unbounded), so trigger *size*
  matters, not just total cards spent — three separate 1-card triggers
  deliver less than one 3-card trigger, even though both are "3 stacks
  total."
- **This is AoE**, needing the same kind of realistic-count assumption
  Grenade AoE uses (settled on 2 enemies hit, not the theoretical max).

Per the designer: **2 allies** affected (not the wearer), and **4
cards** discarded/played in a representative encounter — checked
against both ends of an initially-floated 3-4 range:

| Cards/trigger | Hasted value/ally (table above) | × 2 allies | vs. L4 `Target = 12` |
|---|---|---|---|
| 3 | 3.3 | 6.6 | Net −5.4 (55% funded) |
| 4 | 5.5 | 11.0 | **Net −1.0 (92% funded)** |

The convex curve makes the two ends of that range land very
differently — going from 3 to 4 cards jumps 55%→92% funded, not a
proportional bump, purely because Hasted's per-stack rate itself rises
at higher stack counts. **Confirmed at Level 4** rather than dropped to
fit the 3-card case at Level 3 — per the designer, deliberately keeping
this Level (and its correspondingly higher `Target`) rather than a
lower one, since the trigger itself is uncapped and a clever party
pushing trigger sizes past the 4-card baseline (playing several cards
at once for a bigger single application) is exactly the kind of
escalation a lower Level's smaller `Target` buffer would handle worse.
`Value = 11.0`, `Target = 12` (Level 4 × 3, the standard per-encounter
convention, not once/day — this is a combat-only effect, unlike Fate's
Grasp's daily one). **Net = −1.0.** No changes to `items.csv` — Level,
Cost, and Effects text were already correct; only the pricing
derivation needed resolving.

### Focusing Band of [Technique] = 6L − 2.7, flat Net −2.7 at every Level — closes out the Ring slot

Level 1-5, 20 Gold/Level. "When this ring is created, the creator
chooses a Technique they know, which must be the same Level as this
ring. The wearer may discard a card at any time in order to 'learn'
the chosen Technique until they get a full night's rest or take the
ring off. During this time they are treated as though they know the
Technique, or an extra copy of it if it's an Encounter or Duplicate
Technique." Unlike every other item this pass, its value depends
entirely on *which* Technique gets bound to it — a genuinely different
pricing problem, needing a real anchor for "what is a Technique worth"
rather than a mechanical derivation of its own.

**The anchor, formalized per the designer**: a Level-N Technique is
worth the same `Level × 3` a same-Level item's own per-encounter
`Target` represents (first used informally for Wizardly Hat of Tam the
Tipsy's Alcohol/technique-refresh accounting, now codified in
`balance_weights.csv` as **Technique value (Encounter cadence) = 3/
Level**) — and a Technique designed to deliver its value once per day
rather than refreshing per-encounter is worth **twice** that, `6/
Level` (**Technique value (daily cadence)**), matching the once/day
item-Target convention's own `Level × 3 × 2 encounters/day` logic
exactly.

**Both cadences land on the same number here, for a structural
reason**: this ring only activates once per day (discard a card,
persists until the next rest or removing the ring — re-discarding
while already active does nothing new). If bound to an *Encounter*
Technique, the wearer gets to use it once per encounter, every
encounter, for the rest of that day — `Level × 3` per encounter × ~2
encounters/day (Baseline's own standing assumption) = `Level × 6`
total daily value. If bound to a Technique with genuine daily cadence,
it's already worth `Level × 6` on its own by the convention above. So
whichever type of Technique the ring is bound to, its total daily
value comes out to the same `Level × 6` — which is exactly the once/day
`Target = Level × 6` convention this item should be checked against.

**Per the designer: the card-discard activation cost is the entire
intended balancing lever here** — "the thing that makes it not just a
way to buy abilities is the card cost to use the item." With the
Technique's own value and the item's Target cancelling out by
construction (both `Level × 6`), the whole derivation collapses to just
that one cost: `Value = 6L − 2.7` (2.7, the established Card
drawn/hand rate) against `Target = 6L`, giving a **flat Net = −2.7 at
every Level 1-5** — not a shortfall that grows or shrinks with Level,
just the deliberate, constant activation friction the designer
intended.

| Level | Value | Target | Net |
|---|---|---|---|
| 1 | 3.3 | 6 | −2.7 |
| 2 | 9.3 | 12 | −2.7 |
| 3 | 15.3 | 18 | −2.7 |
| 4 | 21.3 | 24 | −2.7 |
| 5 | 27.3 | 30 | −2.7 |

**One real rules gap fixed while pricing this**: the original text
never addressed what happens for a Technique with its own internal
choices (a Buildable technique's Feature picks, or a Free Text option
like a chosen School/Profession) — a real ambiguity, since a smartly-
built copy of a Buildable Technique is worth far more than a generic
one, and the model's own flat `Level × 3`/`Level × 6` anchor implicitly
assumes one specific, already-realized version of the Technique, not
an open choice the wearer gets to make fresh. Per the designer,
resolved: the ring is bound to match a *specific copy* of the Technique
the creator already knows, its choices locked in at creation, not left
open for the wearer to pick their own. `items.csv` (`I079`) updated to
add this clarifying sentence. Regenerated into `data/items.json`.

**Ring slot closed out.** Final roster: Elemental Warding Band,
Mendicant's Cord, Galeforce Loop, Poison Needle, Ring of Pure Elements,
Windrider's Loop, Tactician's Band, Flamebinder's Promise, Heartbinding
Band, Luminous Signet, Focusing Band of [Technique], and Worry Token
(swapped in from Neck) — 12 live items, 3 cut (Ring of Charming/
Assertive/Bold Statements, Bloodshard Ring, Flamefist's Approach), 1
moved out (Fate's Grasp, swapped to Neck).

### Pillar Ring = 6.0, follow-up pass — the Ring slot's first Precious item, and a new value model for terrain control

Level 2, 40 Gold, Precious. Closes a real gap noted during the Precious
Material Type review: 13 Ring items existed spanning Levels 1-5, and
not one used Precious as a Main Material. Translated from "Pillar
Talisman," one of the Charms in a separate dice-based tabletop game's
item list handed over as inspiration (`IDEAS_BACKLOG.md`'s "Source
material to mine: the dice game's item list" section) — the original
placed a wall-like obstacle with no Health, destructibility, or combat
stats at all, just a placement restriction (adjacent to at most one
existing wall) as its only balancing lever.

**Mechanic**, once per encounter for 1 AP: conjure a person-sized
pillar of magical force in an unoccupied space within 10 meters,
blocking sight and attacks through it like a wall — mechanically
**Total Cover** (`rulebook.md`'s Cover and Obscurement section: "makes
attacks against Dodge or Parry, as well as flips to see you,
impossible"), the first item in the catalog to grant it directly
rather than relying on terrain the GM places. Per the designer, the
adjacent-to-a-wall restriction was dropped once the pillar became
destructible instead — a real HP pool is a better anti-abuse lever
than a placement rule, and it opens up the item's use anywhere instead
of only near existing terrain.

**Toughness**, borrowed directly from Wall of Ice's (`T126`)
Health/Resist/destruction structure (`4 Health, [Mind] Resist... When
a space loses all Health, that section is destroyed`), scaled down to
a single segment since this is an accessory's once-per-encounter
effect, not a multi-segment Spell: **4 Health, Resist = 2 + Level**,
flat. No enemy-stat-block table exists in this project yet to gauge
"what would an on-level attacker's hit look like" against (checked —
searched all 15 tabs of `archive/flagonquest_balance_notes.xlsx`, the
designer's own balance notes, nothing there either); used the closest
real precedent instead, the Equipment tab's own note that "Grenades
assume a base stat of 3-5, based on Level: 1-2 assume 3, 3 assumed 4,
4-5 assumes 5" as the on-level-enemy Body proxy, checked against a
Heavy One-Handed Melee Weapon's `4 + [Body]` damage:

| Level | Enemy Body (grenade convention) | Attack dmg | Resist (2+L) | Net/hit | Hits to destroy |
|---|---|---|---|---|---|
| 1 | 3 | 7 | 3 | 4 | 1 (too fragile) |
| 2 | 3 | 7 | 4 | 3 | 2 |
| 3 | 4 | 8 | 5 | 3 | 2 |
| 4 | 5 | 9 | 6 | 3 | 2 |
| 5 | 5 | 9 | 7 | 2 | 2 |

Levels 2-5 land exactly on the designer's own target ("an average
enemy should take two attacks to clear it") with no further tuning;
Level 1 breaks the pattern (one-shot), so the item is fixed at Level 2
rather than spanning the usual 1-5 range. (An earlier draft of this
formula — Resist capped at 9 — hit the exact ceiling of a maxed Heavy
1H's damage, 4+5=9, making the pillar *literally* unbreakable by
Levels 4-5; caught by checking the worst case explicitly rather than
trusting the formula's shape, and fixed by lowering the growth rate
before landing on the cleaner 2+Level version above.) The pillar also
has a flat **8 Parry and Dodge Defense** against attacks made to
destroy it — not a new number, just `rulebook.md`'s own baseline for a
target applying no Defense ("Making an Attack": *"The target may
choose not \[or be unable\] to apply any Defenses against an attack,
in which case it is considered to be 8"*) restated explicitly on the
card, since a stationary pillar obviously isn't dodging — so hitting
it is close to guaranteed, and the real question is whether an attacker
commits the 2 attacks (or a Gamble) it takes to actually bring it down.

**Value**, per the designer's own framing (confirmed over forcing a
detour): the pillar's real job is blocking line of sight to protect an
ally, not just making enemies walk the long way around — though a
chokepoint can make that detour cost real AP too, as upside, not the
primary case being priced. Modeled as blocking **~2 attacks' worth of
harm** before it stops mattering (destroyed, the ally repositions, or
the fight moves on) — symmetric with the 2-hits-to-destroy figure
above, since either the enemy spends ~2 attacks breaking through, or
the cover denies them ~2 attacks' worth of offense instead. Each fully
blocked hit is valued at the old balance spreadsheet's own descriptive
(not double-discounted, unlike the archived "character attack value"
figure which bakes hit-chance in twice) "Average Health lost per hit:
2.25" × Health's guaranteed-harm rate (4) = 9.0/hit; two of those =
18.0 uncapped. That's the "if it always lands perfectly" number, far
too high to take at face value — real use depends on there being
actual terrain to exploit, the ally choosing to stand behind it, and
the attack being a Dodge/Parry one specifically (spell attacks against
Vital/Mental/Vigilant see straight through cover per the rulebook, per
its own text). Standard **⅓ niche tier**, same as Secrecy/Concealment:
`18.0 × ⅓ = 6.0`.

`Value = 6.0`, `Target = 6` (Level 2), **`Net = 0`** — an exact fit,
and landing on the same Level the designer's own gut-feel called for
independently of the math ("this is going to be about a level 2 or 3
ring... it will inconvenience people a little bit if they try to break
it").

### Ring of Comets = 9.33, follow-up pass — a War Magic build priced as a guaranteed hit, not an attack roll

Level 3, 60 Gold, Precious — the second of the dice-game Charms (same
source as Pillar Ring above), and the other half of the Ring slot's
Precious gap fix (L2 Pillar Ring, L3 this). Reflavored per the
designer from a literal falling comet to a gathering blast of magic —
the name stays (poetic enough on its own), but the Effects text no
longer describes an actual sky object.

**Mechanic**, once per encounter for 1 AP: choose a point within 10
meters, and at the start of your next turn it detonates, dealing flat
damage to anyone still standing in that space — no attack roll at all.
Per the designer: "hand wave the range and to hit... in exchange for
it taking a round to set up." Built directly off War Magic's (`T120`)
own base ("2 + [your Mind] Fire damage") with its full Feature Budget
dumped into Destructive (`F062`, Basic, 1 point = +1 damage, repeatable)
— at Level 3 that's 4 points, +4 damage — plus the already-established
+1 bonus for locking the damage type to Physical instead of leaving it
open. Per the designer's latest steer, the `[Mind]` term was dropped
entirely in favor of **baking in a flat stat** rather than scaling with
the wearer's own investment: `2 (base) + 4 (Level 3 budget) + 1
(Physical lock) + 4 (baked-in stat) = 11 Physical damage`. 4 was chosen
over 3 specifically because it lands closer to Target (see below) — not
an arbitrary pick.

**Two real corrections mid-derivation**, both caught by taking "hand
wave... to hit" at its literal word rather than treating it as still a
normal attack roll underneath:

1. **Damage rate.** A first pass used the standard hit-chance-
   discounted rate (2/point, the same one weapons/Grenades use) plus a
   flat Harried credit, on the reasoning that a normal attack roll's
   own baked-in ~50% miss chance was doing similar work to "they might
   not be there." Per the designer, that's the wrong model — there's no
   roll here at all, so this is a genuine guaranteed hit whenever the
   target's actually present, which is exactly the case
   `balance_weights.csv`'s own Damage row calls out: *"a guaranteed
   point of harm that skips the attack roll uses Health's rate (4)
   instead."* No Harried credit either, since Harried only triggers when
   a real Defense gets applied against an actual attack — nothing like
   that happens here.
2. **Realization tier.** The corrected math (4/point, no Harried) came
   out badly overfunded on its own (140-230% across Levels 1-4) — not a
   subtle miss, a real sign the "guaranteed hit" framing was letting the
   item keep value it hadn't actually earned. Per the designer's own
   diagnosis: the delay is exactly why it isn't really guaranteed in
   practice — "an enemy is just going to step out of the way." A full
   round of telegraph is enough warning that most aware, on-level
   enemies do relocate, making "still standing there" the less common
   outcome, not a coin flip — the standard **⅓ niche tier**, not the ½
   tier a first pass tried, which still left it well over Target.

**Final math**: Resist placeholder for a fixed (non-scaling) Physical
item stays the standard `Body 3 + 1 armor = 4` (the baked-in 4 is the
*item's* own chosen power level, not a stand-in for a tougher assumed
enemy, so it doesn't get to also inflate its own target's toughness).
`margin = 11 − 4 = 7`, `Value = 7 × 4 (guaranteed-harm rate) × ⅓ (niche
tier) = 9.33`. `Target = 9` (Level 3), **`Net = +0.33` (104% funded)** —
about as close to an exact fit as this model produces. (At a baked-in
stat of 3 instead: `Value = 8.0`, `Net = −1.0`, 89% funded — still
reasonable, just a worse fit than 4.)

## Held slot — first pass

30 items, the largest single slot.

### Assassin's Undetectable Arms — cut, pulled to the backlog as a concealment accessory power

Level 1, 20 Gold. "Regardless of its type or construction, some feature
or enhancement of the weapon allows it to be concealed on your person.
Furthermore, you have Good Luck on any flip to keep it hidden, and
anyone attempting to search you for it or detect it has Bad Luck on the
associated flip." A narrative/skill-challenge item — closest existing
precedent is Smuggler's Belt's own "Secrecy" component (Good Luck-tier
concealment at the ⅓ "rarer than daily" niche tier, and "someone
actually searching you" is literally that tier's own canonical
example). Partial pricing sketch before the cut: `(2.4 Good Luck + 2.2
Bad Luck) × ⅓ = 1.53` against either Target convention, a real
shortfall (51% funded per-encounter, 26% funded once/day) — and that's
before even accounting for the item's other implied component (that a
weapon normally *can't* be concealed at all without this enhancement),
which was never resolved.

Per the designer: this reads better as a **narrative/skill-challenge
concealment power** that would work better folded into another item as
an accessory effect than priced and shipped standalone at Level 1.
Moved to `IDEAS_BACKLOG.md` rather than priced — flagged for a future
Held item (or another slot) that wants a concealment hook alongside its
main effect, not a fresh derivation from scratch when that day comes.
Removed from `items.csv` (`I088`), regenerated into `data/items.json`.

### Push decoupled from Speed and re-derived = 0.89375/meter — Battering Armament = 3m, Level 1

Level 1, 20 Gold. "When an attack with this weapon hits or is Parried,
the target is Pushed 1 meter in a direction of your choice." Priced at
the existing Push rate (0.55/meter, reused directly from Speed's own
single-instance rate), `Value = 0.55`, **Net = −2.45** against Level 1's
`Target = 3` — only 18% funded, the largest shortfall found so far this
pass on a single-component item.

**Push's own rate got re-derived from scratch, decoupled from Speed
entirely**, rather than patched item-by-item. The old rate reused
Speed's single-instance derivation (`1 AP(2.75) / (baseline Speed+1 =
5)`) wholesale — but per the designer, Push deserves its own anchor:
**a standard move is 4 spaces**, not Speed's own baseline-plus-one
figure, and Push's real value is more than a raw AP-equivalent of
lost movement — forcing an enemy out of position (breaking their
formation, isolating them from allies, shoving them somewhere
disadvantageous) is a real, additional tactical benefit a plain
"undo my displacement" framing doesn't capture. `Value = 1 AP(2.75) / 4
= 0.6875/meter` base, **+30% tactical premium** (a modest, explicitly
judgment-call bump, same convention as Elemental Warding Band's own
+15% targeting-flexibility bump) `= 0.89375/meter`. **Speed's own rates
(single-instance 0.55, permanent 2.54375) are untouched** — this
correction is scoped to Push alone, not a wholesale Speed re-derivation.
`balance_weights.csv` updated.

At the new rate, Level 1's `Target = 3` needs **3.357m** for an exact
fit — not a clean number, and half-spaces aren't a thing. **Locked in
at 3m** (`Value = 2.68`, **Net = −0.32**, 89% funded) over 3.5m (104%
funded), the closest clean distance under the target. `items.csv`
(`I090`) updated (1m → 3m). Regenerated into `data/items.json`.

**Flagged for later, not decided now**: whether Battering Armament
should scale Level 1-5 instead of staying fixed at Level 1. A naive
`3m × Level` scaling holds a perfectly constant 89.4%-funded ratio at
every Level (Push has no diminishing curve to fight, unlike Ward/
Hasted), but the raw distances get large fast — 15m at Level 5 reads as
a lot for a single melee hit's shove, well past every other Push/
movement effect priced this pass (Slipstream Sandals topped out at 3m,
Windrider's Loop's Range at 10m). If it scales, it likely wants
something other than raw linear meters-per-Level (the same "cap it and
scale a secondary component instead" move Snowfall Drape and Cowl of
Tranquility made once *their* linear scaling stopped making sense), not
a decision to make in isolation — revisit once the whole Held block
gets assessed after this pass, alongside any other single-Level items
that might want the same look.

### Legbreaker rechecked under the new Push rate — trimmed 4m → 3m

Level 2 Grenade, previously `Value = 5.7`, `Net = −0.3` (95% funded),
using the old Push rate: `margin(8) + 4m×0.55(2.2) + Harried(1) −
Autoswing(5.5) = 5.7`. Under the new 0.89375/meter rate, the same 4m
Push jumps to `4×0.89375 = 3.575`, pushing `Value` to `7.075` against
`Target = 6` — **Net = +1.075, 118% funded**, a real overshoot, not
noise. Per the designer, rechecked rather than left stale: trimmed the
Push distance to **3m** (`3×0.89375 = 2.68125`), landing at `Value =
6.181`, **Net = +0.18** (103% funded) — a clean fit, restoring the same
close-to-Target shape the original 4m/old-rate version had. `items.csv`
(`I213`) updated (4m → 3m). Regenerated into `data/items.json`.

### Bounty Hunter's Blade = Narrative Utility, confirmed as-is — Level 1

"Non-lethal attacks with this don't have Bad Luck," removing the
rulebook's Non-Lethal Attacks penalty (`rulebook.md:530`) specifically
on non-lethal attacks made with this weapon. The naive read is real
combat math (Bad Luck's own established 2.2 rate) — but the value
swings wildly depending on an assumed frequency with no real anchor: a
clean-ish fit around 1 non-lethal attack/encounter (2.2 ≈ Target 3),
badly overfunded on a full non-lethal build (~7.5 own-attacks/encounter
baseline × 2.2 ≈ 16.5).

Per the designer: this item is meant to be comparable to a same-Level
Form Technique — a way to feed mostly narrative requirements (a bounty
hunter needing a target alive), not a combat-optimization pick — and
isn't meant to be evaluated well at all. Priced via the Narrative
Utility convention instead of the frequency guess: `Value = ⅓ × 3 = 1`,
`Net = 1 − 3 = −2`. Confirmed as-is, no item text changes needed.

### Shadowdraw = 3.36, merged from Eager Armament + Assassin's Undetectable Arms — Level 1

Eager Armament ("drawing the weapon from any location within reach only
takes 0 AP") started down the same path as Quick Draw Belt — priced
against the backpack case (2 AP saved = 5.5), once/encounter. First
draft landed at `Net +2.5` (matching Poison Needle's own accepted
Level-1 overshoot), on the read that the weapon's normally-concealed
fluff makes it the hard-to-reach case.

**Corrected before locking in**: that once/encounter framing carries an
implicit assumption the designer flagged — most characters already
have their weapon drawn or in easy reach when a fight starts, so a
generic "saves 2 AP every encounter" claim doesn't actually hold for
this item the way it does for Quick Draw Belt's general-purpose
version. The 0-AP draw only pays off in the specific scenes where the
wielder chose to go around visibly unarmed and a fight then breaks out
— the same ⅓ "rarer than daily, niche" trigger already governing
concealment checks, not a guaranteed once/encounter event.

That reframing pointed straight at merging Eager Armament with
**Assassin's Undetectable Arms** (`I088`, cut earlier this pass — see
its writeup above): both items are really the same underlying weapon
(one hidden and hard to draw, one designed to draw for free from
wherever it's kept), and Assassin's Undetectable Arms' own concealment
component was already priced at the ⅓ niche tier and looking for a
home. Renamed to **Shadowdraw**, merging both effects:

- **0 AP draw**, now correctly scoped to the ⅓ niche tier (not every
  encounter): `5.5 × ⅓ = 1.833`.
- **Concealment Good Luck/Bad Luck** (Assassin's Undetectable Arms'
  own Smuggler's Belt-precedent math, unchanged): `1.53`.

`Value = 1.833 + 1.53 = 3.36`, `Target (L1, per-encounter) = 3`, `Net =
+0.36` (112% funded) — a clean fit at the original Level 1 / 20 Gold,
no Level bump needed. Main Material swapped Wood → Shadow to match the
concealment half. Assassin's Undetectable Arms' `IDEAS_BACKLOG.md`
entry removed — resolved into this item rather than left pulled.

### Fatestealer = hand-tuned 1/3/5/6/8 charge curve, Level 1-5

"When an attack with this weapon Downs a creature, that creature is
instantly killed and the weapon gains up to `[enhancement's Level]`
charges" (capped 5, lost on a full night's rest). Spend charges: 1 →
Sift 2 cards, or 3 → draw a card.

Three pieces:

- **"Instantly killed" on Down** — real mechanical insurance (the
  rulebook's Downed state, `rulebook.md:366`, explicitly isn't death —
  "not at risk of dying immediately, but this may change depending on
  the circumstances"), but genuinely GM/scenario-dependent (how often
  does an enemy actually threaten to come back?). No clean anchor —
  left unpriced, same as several other flagged-but-unquantified clauses
  this pass.
- **Charge economy** — 1 charge → Sift 2 = `2 × 0.60 = 1.2/charge`; 3
  charges → draw 1 = `2.7 / 3 = 0.9/charge`. Per the designer, left as-
  is deliberately even though Sift is strictly the better trade (a
  rational player never takes the draw option) — a real, accepted
  inefficiency rather than a bug to fix.
- **Charge generation frequency** — no existing anchor for "how many
  enemies does the wielder personally Down." Per the designer: someone
  building around this weapon handles more than an average character,
  landing on **~1.5 Downs/encounter** as the working baseline (2/day
  at the high end was also discussed) — `× 2 encounters/day` (the
  established convention) = **3 Downs/day**.

**Flat-`Level` formula replaced with a hand-tuned curve** rather than
left as one shared shortfall shape across every Level. Solving
`Value = 3 × chargesPerDown × 1.2` against `Target = 6 × Level` for an
exact fit gives `chargesPerDown ≈ 1.667 × Level`; rounded to clean
integers and anchored on the designer's own `L2=3`/`L4=6` picks, with
`L3=5` filled in by exact-fit interpolation (lands precisely on
`Net=0`) and `L5=8` chosen over `9` to stay at or under Target rather
than overshoot it:

| Level | Charges/Down | Value | Target | Net | Funded |
|---|---|---|---|---|---|
| 1 | 1 | 3.6 | 6 | −2.4 | 60% |
| 2 | 3 | 10.8 | 12 | −1.2 | 90% |
| 3 | 5 | 18.0 | 18 | 0 | 100% |
| 4 | 6 | 21.6 | 24 | −2.4 | 90% |
| 5 | 8 | 28.8 | 30 | −1.2 | 96% |

Levels 2-5 land in a tight 90-100% band; Level 1 stays at 60%,
confirmed by the designer as acceptable — "Level 1 can be a bit
underpowered." Charge cap raised **5 → 8** to match the new Level 5
grant (a single Down at Level 5 would otherwise exceed the old cap and
waste 3 charges immediately). `items.csv` (`I092`) Effects text
rewritten to state the per-Level curve explicitly rather than a
`[Level]` formula, since it's no longer a clean multiple. Regenerated
into `data/items.json`.

### Quartermaster's Blade = Narrative Utility, confirmed as-is — Level 1

"As a Move, change the weapon's shape to that of any other single
weapon, including shields." No clean anchor: `weapon_categories.json`'s
profiles genuinely differ (Accuracy/Damage/Defense, plus different
governing Skills), but the practical value is mostly confined to
swapping within one Skill family (a Melee character can freely move
between 1H/2H Light/Heavy and Shield; swapping to a Bow/Thrown/Unarmed
profile only helps if that Skill is also trained) — genuinely
situational and build-dependent rather than a fixed number, without
picking an arbitrary "which swap, how often" scenario.

Per the designer: priced via the Narrative Utility convention rather
than constructing a representative case. `Value = ⅓ × 3 = 1`, `Net = 1
− 3 = −2`. One wording fix alongside the confirmation (not the pricing):
the original text denied ammunition outright if the weapon turned
ranged ("does not create ammunition") — flipped to match Armory
Gauntlets' own precedent (`I075`, "may also conjure ammunition for it
as part of an attack"), so the effect reads flat across every weapon
type instead of carving out a ranged-specific exception. `items.csv`
(`I186`) updated. Regenerated into `data/items.json`.

### Reaching Weapon = Level×4.125, confirmed overfunded but left as-is — Level 1-5, new Range (permanent) rate derived

"Attacks made with this weapon, and abilities used with it, have their
Range increased by [Level] meters," always on. Unlike Windrider's
Loop's once/encounter Range bump, this is a permanent bonus — the same
gap `balance_weights.csv`'s Range row already flagged for itself
("a permanently-worn Range bonus would need the same single-instance-
to-permanent rescoping Speed itself needed").

**First framing tried and set aside**: reuse Speed's own permanent
rescoping directly (`single-instance × moves/encounter`), on the theory
that Range substitutes for movement the same way Speed does. Rejected
on reflection — Speed's `4.625 moves/encounter` multiplier counts *all*
movement (retreating, repositioning, chasing), but Range only
substitutes for the fraction of that spent specifically closing
distance to attack. Tried scoping it down via the established ½/⅓
realization tiers instead (`half of moves/encounter are attack-closing`
→ `1.271875/meter`), but that produced a very different verdict (42%
funded at every Level) than the full-reuse alternative (85% funded) —
too wide a swing to settle on either number without a firmer anchor.

**Reframed, and this is the version used**: per the designer, since the
weapon is always-on, its Range bonus should be scoped by how many
*attacks* happen per encounter, not by movement at all — every attack
made with the weapon benefits from the extra reach, so the multiplier
is the established `attacks/encounter` figure (**7.5**, `1.5/turn × 5
rounds`), applied to the existing single-instance Range rate rather
than inventing a new discount:

`Range (permanent)/meter = 0.55 (single-instance) × 7.5 (attacks/
encounter) = 4.125/meter` — added to `balance_weights.csv`.

Solving for the break-even point (`Target/4.125 = 3L/4.125 ≈ 0.727×L`)
shows the item's own `[Level]`-meters formula already grants *more*
than the break-even amount at every Level:

| Level | Meters | Value | Target | Net | Funded |
|---|---|---|---|---|---|
| 1 | 1 | 4.125 | 3 | +1.125 | 137.5% |
| 2 | 2 | 8.25 | 6 | +2.25 | 137.5% |
| 3 | 3 | 12.375 | 9 | +3.375 | 137.5% |
| 4 | 4 | 16.5 | 12 | +4.5 | 137.5% |
| 5 | 5 | 20.625 | 15 | +5.625 | 137.5% |

A constant 137.5%-funded overshoot at every Level, since both sides
scale linearly with Level — no per-Level curve needed (unlike
Fatestealer), just one consistent ratio. Per the designer: confirmed
"a little powerful," but left as-is — there's no clean way to trim
this without breaking the tidy `Range = Level` symmetry, and the
overshoot is smaller than Poison Needle's already-accepted 183%.

**Wording also cleaned up** while in this text: the item predated the
`[Range]` glossary keyword (`glossary.md:39`, "if something increases
an effect's Range by X, you may choose any point within X meters... to
target creatures that are X meters farther away than usual"), so it
still manually spelled out the "choose any point within X meters for
non-ranged effects" clause the keyword now covers generically.
Simplified to match Windrider's Loop's already-clean phrasing
("increase that weapon's Range by 10 meters," no follow-up sentence).
Found and fixed the same stale pattern on **Spiritlink Scepter**
(`I184`, Held, Level 3, not yet reached in this pass) while checking
for consistency — same fix, no pricing change, will get its own full
pass when the Held slot reaches Level 3. `items.csv` (`I093`, `I184`)
updated. Regenerated into `data/items.json`.

### Returning Knives + Weapon of Sending — both cut, thrown-weapon "return" mechanic dropped

Returning Knives (`I183`, Level 1) — "when the weapon is thrown as part
of an attack, at the start of the wielder's next turn it returns to
their hand" — looked at first like it solved a real problem: a Held-
slot Masterwork weapon is presumably the wielder's primary attack, and
throwing it away would seem to leave them disarmed until it's
retrieved.

Per the designer: that premise doesn't hold. Thrown weapons are meant
to be treated as an abstracted "you have enough of these to fight
with" collection, recovered as a batch after the encounter — not
tracked square-by-square mid-combat, since that bookkeeping isn't
interesting or worth balancing around. Under that design call, there's
no real in-combat cost this item is removing in the first place — cut
rather than priced.

**Weapon of Sending** (`I097`, Level 2) shares the identical "returns
to hand" clause, so it loses the same rationale. Its other component —
letting a weapon that couldn't normally be thrown be thrown as an
Acrobatics attack — was originally added "for fun," but per the
designer, Reaching Weapon already covers the underlying need (extended
threat range instead of needing to throw at all), and a genuine
throw-a-melee-weapon option is better suited to a Technique if it's
ever wanted. Cut alongside Returning Knives.

Both removed from `items.csv`. Regenerated into `data/items.json`
(213 → 211 rows).

### Staying Gauntlets — cut, superseded by Bounty Hunter's Blade

"Weapon attacks made by the wearer that would Down a creature instead
render them unconscious rather than killing them." Landed in almost
exactly the same spot as **Bounty Hunter's Blade** (`I089`, just
confirmed via the Narrative Utility convention): both remove the
practical cost/risk of the Non-Lethal Attacks Bad Luck penalty
(`rulebook.md:530`), just triggered differently — Bounty Hunter's
Blade on a declared non-lethal attack, this one automatically whenever
a weapon attack would Down a creature. Per the designer: redundant
with an item already confirmed in the list rather than a distinct
niche — cut rather than priced. Removed from `items.csv`. Regenerated
into `data/items.json` (211 → 210 rows).

### Venomous Weapon = flat Level×3, exact fit — Level 1-5, all Poison flavors treated as interchangeable

"When created, a Basic Poison is chosen, with a Concentration of
+[3+Level] and a Potency of Level" — the exact same formula Basic
Poison (`I049`) itself uses, auto-exposed the first time each encounter
this weapon causes Health loss or Bleeding. Per the designer's framing:
this is basically a weapon that "creates" one poison dose per fight.

**First pass considered and set aside**: since the wielder locks in one
flavor permanently at creation, price off whichever of the seven
already-priced flavors (`I050`-`I056`) is mathematically strongest —
Vulnerability/Harrying Poison, cleanly linear at `Value = 4×Level`,
`Net = +1×Level` (133% funded), no stack cap to run into. Set aside per
the designer: all seven flavors cost the same to craft and should be
treated as "worth" the same regardless of their own internal balance
(which genuinely varies, from Slowing Poison's real shortfall to
Vulnerability/Harrying's accepted overshoot) — re-litigating which
flavor a min-maxer would pick isn't the point of pricing this item.

**Used instead**: Crippling Poison's own formula stands in as the flat
baseline, since it's the one already called "naturally balanced" in its
own writeup — `Value = 3×Potency×2 = 3×Level`, exactly matching
`Target = 3×Level` at every Level. Venomous Weapon delivers that same
value for free, once per encounter:

| Level | Value | Target | Net |
|---|---|---|---|
| 1 | 3 | 3 | 0 |
| 2 | 6 | 6 | 0 |
| 3 | 9 | 9 | 0 |
| 4 | 12 | 12 | 0 |
| 5 | 15 | 15 | 0 |

An exact fit at every Level — no per-Level curve needed. Wording
clarified (not the pricing): the trigger now explicitly states it costs
**0 AP** to auto-expose the target, closing a gap where the text could
otherwise be read as still owing the glossary's normal 2 AP Poison-
application cost (`glossary.md:105`) on top of the automatic trigger.
Flavor choice stays fixed at creation, per the designer, unchanged.
`items.csv` (`I094`) updated. Regenerated into `data/items.json`.

### Elemental Bloodletter — cut, an early elemental-weapon pass that doesn't hold up under the Bleeding-taper model

"When the weapon is created, choose Fire, Frost, Brilliant, or Shadow —
it deals its damage as that type instead of Physical. Whenever an
attack with it would cause a creature to lose Health, they instead
gain that many stacks of Bleeding." Two components, priced fully per
the designer's request before deciding what to do with the result.

**Component 1 — permanent damage-type conversion**. Ring of Pure
Elements already priced a *once/encounter* version of this idea at
`1 point of average soak bypassed × Damage's rate (2/point) = 2.0`.
Worry Token's Diamonds branch and Spellblade's Sipper both confirm the
formula scales linearly with how many attacks it covers (`×2 attacks
= 4.0`, `×4 attacks = 8`, respectively). Elemental Bloodletter's
version is permanent — every attack, all encounter — so using the
established `attacks/encounter = 7.5` baseline: `Value = 1 × 2 × 7.5 =
15`. A real, strong number on its own.

**Component 2 — damage→Bleeding conversion**. Checked against Bleeding's
own established capped curve (`value(n)`, asymptotically capping near
12) versus what the same points would be worth as guaranteed Health
loss instead (Health's own rate, `4/point`, uncapped). At a
representative weapon hit (baseline stat=3, e.g. 1H Light Melee's
`3+[Body]` → 6 damage): `value(6) = 11.75` vs. `6 × 4 = 24` as plain
Health loss — a per-hit **loss of −12.25**. This isn't sensitive to the
exact representative number either: it holds for any hit above ~2
damage, and gets worse as weapon damage increases, since Bleeding's
curve caps near 12 while raw guaranteed Health loss keeps scaling
linearly. Scaled the same way as Component 1 (every attack, ×7.5):
**−91.875**.

**Combined**: `15 − 91.875 ≈ −77` against Target 6 — not a "landed low"
number, a structural finding: as literally worded, the Bleeding clause
makes the wielder's own attacks actively worse than doing nothing
extra, on essentially every hit. Per the designer: this reads like an
early pass at an elemental weapon from before the Bleeding-taper work
existed in this project, and doesn't hold up now that it does. Binned
rather than redesigned, in favor of the existing elemental-conversion
options already in the Held slot (Elemental-Forged Weaponry, Claw of
Mortality, Claw of Rime, Conflagration Brand — none yet priced this
pass, but all structurally simpler). Removed from `items.csv`.
Regenerated into `data/items.json` (210 → 209 rows).

### Grim Promise = 7.27, reusing Insanity Potion's Wounded/Crippled components at the ⅓ niche tier — Level 2

"When attacking or parrying with this weapon, the wielder ignores any
penalties from being Wounded or Crippled." Reused Insanity Potion's
(`I048`) own already-established Wounded/Crippled-immunity components
directly as raw per-instance figures, rather than re-deriving from
scratch:

- **Wounded's Bad Luck** on attack/parry flips — Insanity Potion's own
  "flip-based" sub-estimate is already scoped to exactly this (not all
  flips broadly): `~2 turns × (1 attack + 1 defense flip) × Bad Luck
  (2.2) = 8.8`.
- **Wounded's separate −2 Defense penalty** on Parry specifically (a
  distinct modifier from Bad Luck, not covered above): `~2 turns × 1
  parry/turn × 2 points × Defense's rate (1) = 4`.
- **Crippled's removal**: since Crippled's only effect is "−1 to
  attacks" (nothing else, per the glossary), ignoring it while
  attacking is full Crippled immunity — Insanity Potion's own
  representative case, `3 stacks, 4-turn window = 9`.

Stacked raw: `8.8 + 4 + 9 = 21.8` — 363% over Level 2's Target (6) if
taken at face value. But Insanity Potion's own figures assumed
**guaranteed, 100%-uptime Wounded+Crippled**, since that item inflicts
both conditions on the drinker itself as a built-in drawback — a
completely different premise from a normal wielder's baseline
likelihood of actually being Wounded or Crippled during a given fight.

Per the designer: Wounded and Crippled are relatively uncommon
specifically **for the wielder**, even though similar debuffs are
common from enemies in general (i.e., the debuffs themselves come up
with regularity against the party as a whole, but landing on this one
character specifically is rarer) — mapping onto the established ⅓
"rarer than daily, niche" realization tier rather than treating it as
guaranteed. `Value = 21.8 × ⅓ ≈ 7.27`, `Target (L2) = 6`, `Net ≈ +1.27`
(121% funded) — a modest overshoot in line with several other
accepted overshoots this pass. No item text changes needed.

### Sorcerer's Bow = 3.0, moved to Level 1 — Sorcerer's Gloves cut, absorbed into the Bow

Sorcerer's Bow ("uses Sorcery as its relevant Skill, damage based on
Mind instead of Cunning") is a build-flexibility item, not a numeric
buff — the underlying Bow-category stats (`weapon_categories.json`)
stay identical; only which Skill/Stat drives them changes. Same shape
as Quartermaster's Blade's weapon-flexibility (priced via the Narrative
Utility convention, since the real gain depends entirely on the
wielder's own build — how lopsided their Mind-vs-Cunning gap is, which
the model has no way to know): `Value = ⅓ × 6 = 2` as a floor.

**Sorcerer's Gloves** (`I178`, same Level, "throw a bolt of energy...
Sorcery attack... 3+[Mind] Physical damage") covered a related but
distinct niche — a generic Sorcery-driven attack that doesn't require
holding any weapon at all. Per the designer: the Bow should absorb this
role rather than keeping both items around. Cut Sorcerer's Gloves,
folded a flat **+1.0** premium into Sorcerer's Bow for now covering
that niche too (no clean way to price the "no separate weapon needed"
convenience harder than a flat premium, same judgment-call shape as
other flexibility bumps this pass): `Value = 2 + 1.0 = 3.0`.

**Moved Level 2 → 1**: per the designer, committing to this weapon's
Skill/Stat also means giving up any Archery-gated Techniques the
wielder might otherwise want — a real opportunity cost with no clean
way to price directly (the same rabbit hole as everything else this
pass), better reflected by sitting at a lower Level than by inflating
Value to chase Level 2's Target. At Level 1 (Target 3, Cost 20 Gold):
`Net = 0` — an exact fit, cleaner than the Level 2 version's 50%-funded
gap. `items.csv` (`I096` Level/Cost updated, `I178` removed).
Regenerated into `data/items.json` (209 → 208 rows).

### Apprentice's Dueling Catalyst — cut, obsolete now that Bounty Hunter's Blade is an Implement

"Spell attacks made using this as an Implement that would Down a
creature instead render them unconscious rather than killing them."
Wasn't in the original Held stocktake — caught while surveying what
was left after closing out Level 1/2.

Per the designer: this is a holdover from before most weapons carried
the `[Implement]` tag, when a spellcaster needed a dedicated item to
guarantee non-lethal spell attacks since their weapon Implement
couldn't cover that ground too. Now that Bounty Hunter's Blade (`I089`)
is itself tagged Implement, the `[Implement]` rule (`glossary.md:97`,
"the Spell or Discipline counts as an attack with that weapon for any
additional effects") already makes its non-lethal Bad Luck removal
apply to any spell attack channeled through it as well — no separate
item needed. Removed from `items.csv`. Regenerated into `data/items.json`
(208 → 207 rows).

### Attacks/turn split into two baselines — 1.25 (own, incidental) vs. 1.5 (aggressive/tank), Reaching Weapon rechecked

Surfaced while pricing Claw of Mortality's permanent elemental-conversion
component, which reused Range (permanent)'s own `attacks/encounter`
scaling (`7.5`, derived from `1.5 attacks/turn × 5 rounds`) — the same
figure used throughout this project for combat-frequency math (Crippled's
per-stack rate, Fitted Armor's tank assumption, Sift's daily cadence,
the Skill-vs-Technique meditation's daily-attack figures). Surveyed
every elemental-conversion item in the pool (Ring of Pure Elements,
Spellblade's Sipper, Elemental-Forged Weaponry, Claw of Mortality/Rime,
Conflagration Brand) to check whether the permanent, full-attacks/
encounter scaling had any real precedent — it didn't; every item priced
*so far* used an explicit, capped window (1 attack, or 4 attacks), and
nobody had actually validated the formula at the full permanent baseline
before Elemental Bloodletter/Claw of Mortality tried it.

Per the designer: `1.5 attacks/turn` (implying half of all turns are a
double-swing) reads too generous for a normal player's own attack rate
— realistically closer to **one, maybe two turns out of five** seeing a
double swing, not half. Solving `attacks/turn = 2p + 1×(1−p)` for
`p ≈ 0.25` (roughly 1 in 4 turns doubles): **`1.25/turn`**.

**Critical distinction, not a blanket revision**: this doesn't replace
the older `1.5/turn` figure everywhere — that figure stays exactly as
it was for anything modeling an **aggressive or tank-style combatant**
taking/making more hits than a normal player optimizing their own
turns (Crippled's own per-stack rate, Fitted Armor's "tank takes 1.5×
hits" assumption, Sift's daily-cadence estimate, and the earlier
Skill-vs-Technique meditation's daily-attack figures) — per the
designer, "a tank putting themself in the position to take more hits"
is a genuinely different scenario from "a player doing what they can
to make more attacks." Those derivations aren't reopened by this
correction. The new **`1.25/turn` ("own, incidental")** baseline is
specifically for pricing an always-on item effect that rides every
attack the *wielder personally makes* — Range-permanent, elemental-
conversion-permanent, and anything else in that same shape. Added both
as distinct rows to `balance_weights.csv`.

`attacks/encounter (own, incidental) = 1.25 × 5 = 6.25` (down from
7.5). Downstream effects:

- **Range (permanent)**: `0.55 × 6.25 = 3.4375/meter` (down from
  4.125).
- **Elemental Conversion (permanent)**: `2 (Damage's hit-gated rate ×
  1 soak bypassed) × 6.25 = 12.5` for a full-uptime case (down from 15).
  Added as its own row to `balance_weights.csv`, generalizing the
  "1 soak bypassed × Damage's rate" formula for a permanent, not just
  fixed-window, conversion.

**Reaching Weapon rechecked** (already committed/pushed under the old
rate): `Value = Level × 3.4375`, still a consistent overshoot at every
Level but down from 137.5% to **114.6% funded**. Same designer call as
before — left as-is rather than trimmed, no clean way to reel it in
without breaking the `Range = Level` symmetry. `balance_ledger.csv`
rows updated (`I093-L1` through `L5`); no `items.csv` text change
needed, only the rate/Value/Net.

### Claw of Mortality / Rimefang / Radiant Verdict / Conflagration Brand — the elemental-Held-weapon family, priced together

Surfaced while pricing Claw of Mortality's spell-conversion clause,
which needed the new `attacks/turn` split above. Rather than price the
four Level 3 "weapon debuff + spell-conversion" items one at a time,
worked through them as a family so their relative strength lines up on
purpose rather than by accident. Confirmed the family's actual design
intent first, per the designer: **damage conversion is the valuable
half for weapon attacks specifically**, and these four items exist to
give spellcasters something useful out of the same slot too — via
debuffs, not damage conversion, since spells are already elemental
most of the time and converting an already-elemental spell to a
*different* element is a much smaller benefit than converting a
Physical weapon attack.

**Two separate elemental-conversion baselines derived**, since "what
does this attack default to" differs by attack type:

- **Weapon attacks default to Physical.** Converting one to an element
  bypasses the real, large gap between Physical Resist's rate (5.0)
  and an elemental Resist rate (1.0 Fire, 0.5 Frost/Brilliant/Shadow)
  — the original `1 point of soak bypassed × Damage's rate(2) = 2`
  formula holds at full strength for Frost/Brilliant/Shadow. **Fire
  gets a discount**: it's the most common elemental damage type (per
  the designer, and matching Fire Resist's own rate being double the
  other three — enemies more often carry some), so converting *to*
  Fire specifically bypasses less. Calibrated directly off Elemental-
  Forged Weaponry's own existing Level 3 (Fire) / Level 4 (other three)
  split rather than re-deriving from Resist-rate arithmetic: solving
  for what value/attack lands Fire's own Level-3 Target at the same
  ~104%-funded ratio the other three hit at Level 4 gives **`1.5/
  attack`** for Fire, `2/attack` for the rest. Added to
  `balance_weights.csv` as *Elemental Conversion, weapon (Physical
  baseline)*. This also confirmed Elemental-Forged Weaponry (`I101`,
  not otherwise touched this pass) was already correctly designed —
  its existing Level split just never had the underlying rate written
  down.
- **Spells default to Fire**, not Physical (per the designer, matching
  Sorcery's own flavor text — "shooting fireballs"). A conversion
  scoped to spell/non-weapon attacks (the shape all four family items
  use) is really Fire → [other element], a much smaller resist gap.
  Scaled the original soak-bypass credit proportionally to the
  established Resist rates (`Fire's rate ÷ Physical's rate = 1.0 ÷ 5.0
  = 0.2`) rather than assuming the full 1-point credit: `value/attack =
  0.2 × Damage's rate(2) = 0.4`. Added to `balance_weights.csv` as
  *Elemental Conversion, spell (Fire baseline)*. At full spell-uptime
  (`attacks/encounter`, own-incidental baseline, 6.25): **`0.4 × 6.25 =
  2.5`**. A conversion *to* Fire specifically is a complete no-op under
  this rule (spells are already Fire by default) — flagged for
  Conflagration Brand below.

**Checked whether a debuff could stack on top of the full weapon-
conversion value**: no room — weapon-conversion alone already
saturates the Target at either Level (104% both ways), so there's no
budget left without bumping the Level. Confirms the current split is
correct: Elemental-Forged Weaponry stays the pure-conversion item, this
family stays debuff-focused with only the small spell-bonus on top.

**New debuff-pricing technique**: none of these four items apply their
debuff as a one-shot lump — they refresh it on *every* weapon hit,
continuously, for the whole fight. That needed a different model than
this project's existing lump-application curves (which assume all
stacks land at once and decay together). Set up as: `hits/turn = 1.25
(own-incidental attacks/turn) × 0.5 (avg hit chance) = 0.625`, `×5
rounds = 3.125 total stacks applied/encounter`. Then split by keyword
shape:

- **Discrete-payout debuffs** (Bleeding, Necrotic — resolve via one
  event when a stack decays, no interaction between simultaneous
  stacks): `total stacks applied × the keyword's own per-stack rate`
  directly, since individual 1-stack applications mostly resolve well
  clear of any stacking taper before the next one lands.
- **Continuously-active debuffs** (Slowed, Vulnerable, Crippled,
  Taunted/Frightened — penalty applies for as long as any stacks
  remain): a queueing approximation, since arrivals (0.625/turn) run
  below the 1/turn decay rate and the stack count settles into a low
  equilibrium rather than climbing to the stacking cap and holding
  there. `average active stacks = arrival/(decay−arrival) = 0.625 ÷
  0.375 ≈ 1.67`, then `value = avg active stacks × per-stack rate × 5
  rounds`. Flagged explicitly as a simplified (M/M/1-style) queueing
  approximation, directionally solid but not exact to the decimal.
  Assumes each weapon is the sole source of its own debuff — no
  stacking with a duplicate copy or another item/Technique granting
  the same keyword, since that's a different character's pricing
  problem, not this one's. Both added to `balance_weights.csv` as one
  combined *Continuously-refreshed debuff* row.

**Family results** (Level 3, Target 9 each):

| Item | Element | Debuff (weapon) | Spell bonus | Total | Net | Funded |
|---|---|---|---|---|---|---|
| Claw of Mortality | Shadow | Necrotic ×2/hit, full tier: `2×3×1=6.0` | +2.5 | 8.5 | −0.5 | 94% |
| Rimefang (renamed from Claw of Rime) | Frost | Slowed ×1/hit, queueing: `1.67×1.1×5≈9.2` | +2.5 | 11.7 | +2.7 | 130% |
| Radiant Verdict (new) | Brilliant | Vulnerable ×1/hit, queueing: `1.67×1×5≈8.35` | +2.5 | 10.85 | +1.85 | 121% |
| Conflagration Brand | Fire | Bleeding ×1/hit, total-applied: `3.125×4=12.5` | +0 (no-op) | 12.5 | +3.5 | 139% |

Necrotic's rare-trigger nature genuinely caps how much it can carry
even under the most generous realization tier, landing Claw of
Mortality a bit short (94%) — structural, not a mistake. The other
three cluster in a 120–140% band, consistent enough across the family
to read as an intentional "this whole cluster runs a bit hot" choice
rather than three separate misses — accepted as-is rather than trimmed
individually, per the designer. Conflagration Brand's dead Fire spell
clause is deliberately left as a no-op (its own choice, not swapped to
a different element) — the item compensates by having Bleeding alone
carry the item's entire budget, ending up the strongest of the four,
which reads as a fair trade for the wasted clause.

**Radiant Verdict** (`I227`) is a new item, not previously in
`items.csv` — fills the family's missing Brilliant slot. Held, Level 3,
60 Gold, Main Material Brilliant, same Base Item Options as its three
siblings. **Claw of Rime renamed to Rimefang** (`I099`) — same
mechanics, new name (and a new Fluff paragraph, since the original had
none) to read as distinct from Claw of Mortality rather than a second
"Claw of X." `items.csv` updated (`I098` untouched mechanically,
`I099` renamed, `I100` untouched, `I227` added). Regenerated into
`data/items.json` (207 → 208 rows).

### Fanged Guard = 6.0, moved to Level 2 for an exact fit

"When the weapon is used to successfully Parry an attack from an
adjacent creature, that creature gains a stack of Bleeding." First
item this pass triggered off Parrying rather than attacking, needing a
defensive-frequency baseline instead of the offensive `attacks/turn`
one. Per the designer: a rational build for this item is a melee
defender specifically leaning into Parry Defense, planning to use it
against virtually every attack they face — `incoming attack attempts/
encounter (3.75, the established figure) × ⅔ (assumed melee share of
attacks against them) × 60% (assumed successful-Parry rate for a
Parry-focused build) = 1.5 successful Parries/encounter`. Bleeding
priced as a discrete-payout debuff (undiscounted per-stack rate, same
treatment as the Claw family): `Value = 1.5 × 4 = 6.0`.

Originally Level 3 (`Target 9`, `Net −3.0`, 67% funded) — a real
shortfall. Moved to **Level 2** instead (`Target 6`, `Cost 40 Gold`):
`Net = 0`, an exact fit. `items.csv` (`I102`) updated (Level 3→2, Cost
60→40 Gold; mechanic/wording unchanged). Regenerated into
`data/items.json`.

### Spiritlink Scepter — cut, obsolete since Reaching Weapon covers the same ground

"Theurgy spells cast using this as an Implement have their Range
increased by 3 meters." Already the same permanent-Range mechanic
Reaching Weapon uses, just scoped narrower (Theurgy spells only,
instead of all attacks and abilities). Since Reaching Weapon already
grants the identical 3-meter bonus at Level 3 with no such
restriction, per the designer this item is now strictly obsolete —
cut rather than priced (would have landed at `Value = 10.3125`, `Net =
+1.3125`, 114.6% funded, identical to Reaching Weapon's own accepted
overshoot, but there's no reason to keep a narrower duplicate around).
Removed from `items.csv`. Regenerated into `data/items.json` (208 →
207 rows).

### Valiant Arms = 6.0, moved to Level 2 for an exact fit

"When this weapon is used to make an attack, if the wielder moved at
least 6 meters in a straight line immediately before the attack, they
have Good Luck on the attack." A charge-attack mechanic — no formal
"charge" rule exists in the rulebook, per the designer, this item is
that idea informally. Wording tightened alongside pricing: "relatively
straight line" → "in a straight line," and added "immediately before
the attack" to fix the timing (move-then-attack, same turn).

Per the designer, a mobile build could pull this off roughly every
other attack without much tradeoff — **2-3 times/fight**; used 2.5 as
the working middle: `Value = 2.5 × 2.4 (Good Luck) = 6.0`.

Originally Level 3 (`Target 9`, `Net −3.0`, 67% funded) — moved to
**Level 2** instead (`Target 6`, `Cost 40 Gold`): `Net = 0`, an exact
fit, same shape as Fanged Guard's own move this pass. `items.csv`
(`I160`) updated (wording, Level 3→2, Cost 60→40 Gold). Regenerated
into `data/items.json`.

### Elemental-Forged Weaponry = confirmed as-is, both Levels clean fits

"When the weapon is made, Fire is chosen; if the enhancement is Level
4, Frost, Brilliant, or Shadow may be chosen instead. Attacks with
this weapon deal their damage as that type, instead of their usual
type." The pure weapon-conversion item — no debuff, unlike the Claw
family. Already priced during that same family pass, since this item's
own existing Level 3 (Fire)/Level 4 (any of the other three) split was
the actual calibration anchor for the new Fire-discounted weapon-
conversion rate, not something derived independently here.

`Value (Fire, L3) = 1.5/attack × 6.25 (own-incidental attacks/
encounter) = 9.375`, `Target = 9`, `Net = +0.375` (104% funded).
`Value (Frost/Brilliant/Shadow, L4) = 2/attack × 6.25 = 12.5`, `Target
= 12`, `Net = +0.5` (104% funded). Both clean fits — confirmed as-is,
no text or pricing changes needed.

### Sanguine Iron Weapon = 12.5, confirmed as-is

"Whenever an attack with the weapon causes the target to lose Health,
they also gain a stack of Bleeding." Same mechanic as Conflagration
Brand's Bleeding clause (discrete-payout, continuously reapplied on
every hit) minus the elemental-conversion half, at Level 4 instead of
3. Reused the total-stacks-applied model directly: `3.125 stacks/
encounter × 4/stack = 12.5`, `Target (L4) = 12`, `Net = +0.5` (104%
funded) — a clean fit, no changes needed.

### Scepter of Evocation — cut, superseded by Thrumming Focus

"A spell that would normally cost 2 or fewer AP may instead be cast
for 4 AP. If it is, Good Luck on any attacks made as part of the
spell." Same underlying idea as Thrumming Focus (`I103`, same Level,
same slot): pay extra AP for Good Luck. Per the designer, this reads
as an earlier draft of that same idea — narrower (only spells already
costing ≤2 AP) and pricier (+2 AP, not +1) for the identical benefit,
with Thrumming Focus's own wording ("spend an extra 1 AP for any
action involving an attack with this weapon") already the cleaner,
more general version. Cut rather than priced. Removed from
`items.csv`. Regenerated into `data/items.json` (207 → 206 rows).

### Thrumming Focus = 5.31, bumped to "Good Luck twice" and moved to Level 2

"The wielder may spend an extra 1 AP for any action involving an
attack with this weapon. If they do, that attack has Good Luck twice
instead of once." Originally just "Good Luck" — checked the raw trade
first, since this is the first item this pass to charge the *player's
own AP* per use rather than a flat activation tax: `Good Luck (2.4) −
1 AP (2.75) = −0.35`, a flat loss every single use. That means a
rational player only ever activates it in the narrow case where the AP
would otherwise go completely unused — modeled via the same 85/15
split Speed's own permanent-rescoping already uses for "moving once, 1
AP idle": `~0.56 turns/encounter`, `Value ≈ 1.35`, only **11% funded**.

**Bumped to "Good Luck twice"** (flip 3, take highest) instead of
raising the frequency assumption, per the designer. Needed a fresh
derivation — no existing rate for stacked Good Luck. Computed exact
`E[max of N]` from the 52-card deck (13 ranks, 4 copies each) via
combinatorics, marginal over the 7-baseline, plus a Suit Pool credit
scaled proportionally to Good Luck's own `+0.19` for 2 cards (`~0.095/
card`):

| Flips | Raw marginal | +Suit Pool | Total |
|---|---|---|---|
| 2 (Good Luck) | 2.196 | +0.19 | 2.4 (matches Good Luck exactly) |
| 3 (twice) | 3.294 | +0.285 | 3.6 |
| 4 (thrice) | 3.950 | +0.38 | 4.33 |
| 5 (four times) | 4.385 | +0.475 | 4.86 |

Added to `balance_weights.csv` as *Good Luck (stacked, flip N take
highest)*.

At "twice" (flip 3), the trade flips to genuinely profitable: `3.6 −
2.75 = +0.85` — a rational player now uses it on essentially every
attack, not just spare-AP turns. **Checked whether a second activation
on the same attack is worth it** (per the designer's own "what if it
stacks twice a turn" question): flip 5 (`4.86`) over flip 3 (`3.6`) is
only `+1.26` marginal, against another full `2.75` AP — a net loss.
Diminishing returns kill the second activation; rational play caps at
one per attack regardless of whether the rules permit more, so the
item's wording doesn't need an explicit stacking cap — natural optimal
play already self-limits.

Priced at full uptime (`own-incidental attacks/encounter`, 6.25), net
of the AP cost paid per use (not a one-time Potion-style tax, since
it's spent every time): `Value = 6.25 × (3.6 − 2.75) = 5.31`.
Originally Level 4 (`Target 12`, `Net −6.69`, 44% funded) — moved to
**Level 2** (`Target 6`, `Cost 40 Gold`): `Net = −0.69` (89% funded), a
much closer fit. `items.csv` (`I103`) updated (wording, Level 4→2,
Cost 80→40 Gold). Regenerated into `data/items.json`.

### Apocalyptic Staff = 12, 80% funded and accepted for the Feature flexibility

"Once per encounter, the wielder may choose a version of the War Magic
(Level 4) Sorcery Spell Technique, selecting any Features as though
they were learning it, and cast it as though they knew it." The
original text referenced "Elementalist's Artillery (Level 4) battle
magic Technique" — a broken reference, no such Technique exists.
Confirmed with the designer: that was War Magic's (`T120`) old name, a
Buildable Encounter Sorcery Spell capped at Level 4 (`Level Min 1 /
Max 4`, base "2+[Mind] Fire damage," up to 6 basic/advanced Feature
points at Level 4). Wording updated to the current name.

Reuses the already-established Technique-value convention from
Focusing Band of [Technique]: `Technique value (Encounter cadence)/
Level = 3`. At War Magic's max Level (4): `Value = 3 × 4 = 12`. The
item itself is Level 5 (`Target = 15`) while the Technique it borrows
caps at Level 4 — a real, structural gap: `Net = -3` (80% funded).

Per the designer: accepted as-is, not adjusted further — the
flexibility of choosing Features fresh each encounter (rather than
being locked into one fixed loadout the way actually learning the
Technique would be) is worth the shortfall. `items.csv` (`I104`)
updated (wording only). Regenerated into `data/items.json`.

### Heartseeker = 12.5, redesigned around a guaranteed Extra Success

"When the wielder makes an attack with this weapon, they may treat any
card flipped for it as a Heart" — broken as written. Extra Successes
require matching the *attacking Skill's own governing suit*
(`rulebook.md:181`), and no weapon-attack Skill is governed by Hearts
(Melee and Archery are both Spades, Brawl is Clubs) — the original
text did nothing for its own stated purpose.

Per the designer: this used to guarantee max damage back when suits
added a variable 0-3 damage bonus directly. That mechanic was replaced
by the current Extra-Success-adds-damage system, so this needed a real
redesign, not just a suit swap.

**First version considered and rejected**: retune *every* card flipped
for the attack to match, not just the one kept. Since Good Luck's both
flipped cards feed the Suit Pool, this would guarantee-match *both*
cards on every single attack — a real spiral, compounding a growing
Suit Pool advantage across a whole fight, not just a one-off tension
removal. Caught before pricing it.

**Redesigned instead**: scope the retuning to only the card actually
*kept* for the attack's flip, and have it **add** the matching suit
alongside its natural one (not replace it) — so the discarded Good
Luck card keeps its own real suit, closing the spiral entirely, while
the attack itself still gets a guaranteed Extra Success. New wording:
"the card they keep for that attack's flip counts as matching
whichever suit governs the Skill used for the attack, in addition to
its normal suit if different."

Priced as a guaranteed Extra Success: `+1 Damage` (the rulebook's own
worked example), at Damage's rate (`2/point`, already hit-chance-
discounted) = `2.0/attack`. Full uptime (`own-incidental attacks/
encounter`, 6.25, since this is a permanent always-on effect on every
attack): `Value = 2.0 × 6.25 = 12.5`. `Target (L5) = 15`, `Net = -2.5`
(83% funded) — a clean fit, no Level/Cost change needed. `items.csv`
(`I159`) updated (mechanic rewritten). Regenerated into
`data/items.json`.

### Placeholder's Speedy Scepter = 17.19, capped once/turn, restricted to Shield

"Abilities used with this cost 1 less AP, to a minimum of 1 AP."
First-pass pricing used the standard permanent-effect treatment
(single-instance rate × own-incidental attacks/encounter): `1 AP saved
(2.75) × 6.25 = 17.1875`, `Target (L5) = 15`, `Net = +2.19` (114.6%
funded) — same ratio Reaching Weapon and Spiritlink Scepter both
landed at.

**Caught before locking in**: as originally worded (uncapped), this is
a real exploit. Freeing up AP doesn't just save value on a fixed
number of actions — it lets the wielder fit *more* actions into the
same turn. Normally 4 AP/turn funds 2 actions (2 AP each); at 1 AP
each (minimum), the same 4 AP could fund 4 actions. Each of those
*extra* actions is worth a full action's value (Autoswing, `5.5`), not
just the AP saved (`2.75`) — an uncapped version could theoretically
reach something like `2 extra actions/turn × 5.5 × 5 rounds ≈ 55`,
wildly beyond anything else priced this pass.

**Capped to once per turn** to close this — conveniently, that
reproduces the original single-instance-per-attack framing almost
exactly (6.25 ≈ 5 rounds, allowing for occasional double-attack turns),
so the pricing didn't need to change: `Value = 17.1875`, `Net = +2.19`
(114.6% funded), unchanged from the first pass, just now correctly
bounded by the wording.

**Special crafting restriction added**, per the designer: can only be
applied to a base item whose name begins with "S." Checked this
slot's own Base Item Options list (`I117`-`I126`) — only **Shield**
qualifies. `Base Item Options` restricted to just `I126` as a result.
No dedicated schema field exists for a special per-item crafting
requirement like this (checked `convert.py`'s docstring — the only
existing mechanism is the plain Base Item Options list), so this is
documented directly in the item's own Effects text rather than adding
a new column for what's a one-off rule. Fits the established
"Placeholder's" joke-naming pattern already used elsewhere in this
project (Placeholder's Grasping Gloves, Placeholder's Indelible
Instrument — deliberately whimsical items, not meant to be optimized)
— a "Speedy Scepter" that can only ever actually be built as a Shield.
`items.csv` (`I161`) updated (wording, Base Item Options). Regenerated
into `data/items.json`.

### Blade of Fortune (formerly Scaraculpi's Gleaming Justice) = 15, exact fit

"The wielder has Good Luck on attacks made with this weapon" —
unconditional, permanent, no AP cost. Renamed from Scaraculpi's
Gleaming Justice per the designer (read as accidentally Italian for a
fantasy weapon name; "Sword of Glory" and "Blessed Edge" were also
floated — landed on **Blade of Fortune**).

Priced the same way as every other permanent always-on weapon effect
this pass: single-instance rate × own-incidental attacks/encounter.
`Good Luck (2.4) × 6.25 = 15`, `Target (L5) = 15`, `Net = 0` — an
exact fit, no Level/Cost/Effects changes needed beyond the name.

This also resolves the sanity-check flag `RULES_DESIGN.md` raised when
this item was first drafted: it's a strictly stronger, unconditional
version of Thrumming Focus's (`I103`) AP-gated single Good Luck, both
originally sitting at higher Levels than made sense side by side. That
flag predates Thrumming Focus's own repricing earlier in this pass,
which moved it down to Level 2 (see above) — with Thrumming Focus now
a cheap, AP-gated Level 2 item and Blade of Fortune a pricier,
unconditional, permanent Level 5 one, the two read as a sensible
progression rather than a mismatch. No further action needed on that
flag.

`items.csv` (`I210`) updated (name only). Regenerated into
`data/items.json`.

**This closes out the Held Masterwork slot pass** — every item across
`I089`-`I104`, `I159`-`I161`, `I179`-`I185`, `I227` (Levels 1-5) has
now been confirmed, reworked, repriced, or cut.

### Baseline Weapons pass — a new model for `Category: Weapon` items, no Level/Target of their own

The first pass through the 13 core baseline weapons plus the 3 Goblin
Game firearms (`I117`-`I126`, `I130`-`I132`) — the actual base items
every Masterwork enhancement gets built onto. None of these carry a
`Level`, so unlike everything priced so far there's no `Level × 3/6`
Target to check against. The only meaningful check is *internal*: do
weapons in the same tier cost roughly the same, does Accuracy/Damage/
Weapon Defense trade off sensibly, does Gold scale with power.

**The raw model.** A weapon's "budget" is `Accuracy(1/pt) + Damage
(2/pt) + Weapon Defense(1/pt)`, using the same locked rates as
everywhere else. Comparing raw budgets directly (not multiplied by
attacks/encounter) is valid here specifically because every weapon
shares the same underlying attack cadence — the multiplier is common
to all of them and cancels out in a weapon-to-weapon ranking. Light/
Heavy `1H`/`2H` Melee (`I117`-`I120`) turned out to already be
perfectly matched pairs under this model with zero changes needed —
Light trades Accuracy+WD for Damage relative to Heavy, both landing on
identical totals (8, 10) — confirming the raw model wasn't inventing
anything, just describing what was already there.

**Held-slot opportunity cost = 2, anchored to Shield.** Per the
designer: "the value of a one-handed weapon is lower because you can
use something else in the other hand... my baseline for that is
someone choosing to use a shield for an extra +2 parry defense." This
single number validates itself beautifully against existing data:
`Light 2H Melee's raw (10) = Light 1H's raw (8) + 2` exactly, same for
Heavy (10=8+2) — both pairs were already priced correctly before this
model ever touched them. It also explains Shield itself: a sword-and-
board build (`Light 1H`, 8, + Shield's own +2) totals 10, the *same*
combined value as a two-hander, just redistributed toward defense
instead of damage.

**Target formula: `baseline(8) + 2 (Archery) − 2 (Acrobatics) + 2
(two-handed)`.** Established through a long back-and-forth — see the
full exchange in this project's session history for the complete
reasoning — but the durable result:

- **Archery: +2.** The only combat Skill that feeds zero Defenses and
  has no other listed use at all (`rulebook.md`: *"Marksmanship with
  bows and similar ranged weaponry. It can be used to attack with
  these weapons"* — nothing else). A character investing in it gets
  strictly less back per point than Melee (feeds Parry) or Acrobatics
  (feeds Dodge, fall-damage reduction, general checks). The full
  theoretical gap (a 3-point "primary focus" skill investment × the
  Defense rate) is discounted down to a flat +2 rather than credited
  in full.
- **Acrobatics: −2.** Mirrors Archery exactly, in the opposite
  direction. Two distinct arguments converge here: Acrobatics is
  broader in absolute utility than even Melee's own skill (Dodge +
  fall damage + general checks, vs. Melee's Parry-only), *and* — the
  sharper point — most builds invest *some* Acrobatics for Dodge
  regardless of weapon choice, so a Thrown build's offensive
  investment substantially overlaps with spending it was going to make
  anyway, a genuine marginal-cost efficiency distinct from the
  breadth argument. Per the designer, this is deliberately generous:
  Thrown weapons are meant to read as a flexible, viable backup choice
  for non-combat-focused archetypes (a Rogue, or a spellcaster who's
  run out of spells) without needing to compete on raw power with a
  dedicated build's weapon — "them being usable as melee weapons is
  fine, then they're just worse melee weapons, but they have a real
  upside in being so flexible."
- **Two-handed: +2.** The Held-slot opportunity cost above, applied as
  an *increase to the entitled budget* (the weapon is allowed more raw
  power), not a credit added after the fact that lets it get away with
  less raw power — confirmed against the crucial direction-check: Light
  2H Melee's raw (10) already equals `8+2`, an empirical fact that
  fixed which of the two mathematically-equivalent-looking readings was
  correct before Archery's own sign got decided.
- **Important direction note**, since it was easy to get backwards:
  "budget increased by two" means the weapon is *entitled to more raw
  power*, not that a credit lets it need *less*. Confirmed unambiguously
  from the two-handed case (a known fact, not something being solved
  for) before applying the same direction to Archery/Acrobatics.

**Accuracy stays capped at +1** for every weapon except Unarmed's own
+2 (a deliberate, singular exception, per the designer) — all of this
pass's budget corrections went into Damage (and Range) instead, never
into pushing Accuracy higher.

**A units note, worth remembering the next time a Range-like mechanic
needs pricing**: Accuracy/Damage/WD are *per-event* stats (their value
scales with how often the triggering event — an attack made, an attack
parried — happens over an encounter); the Range value below is a
*per-turn/per-encounter* quantity that does NOT compound with attack
frequency at all — it's about the structure of the fight, not how often
the wielder swings. They're only safely addable because the Range
credit is deliberately expressed in the same "attack-value-equivalent"
units (via the `5.5`-per-attack conversion) before being summed with
the per-event stats — a translation step, not a coincidence. This is
also exactly why the firearms' reload penalty (below) correctly applies
only to the per-event Accuracy+Damage sum and never touches the Range
term: reload reduces how often you attack, which has no bearing on how
delayed the enemy's approach is.

**Reload penalty (firearms) = 0.8×, on the per-event stats only.**
Per the designer: a reload-gated weapon needs 1 AP to reload after
every shot but the last. The real constraint isn't the AP cost itself
— it's that firing twice in one turn would cost `2+1+2=5 AP`, more
than a turn allows, a hard deterministic ceiling (not a probability)
on ever double-attacking. That flattens the firearms' own-incidental
rate to a flat `1.0/turn × 5 = 5.0/encounter`, vs. the `1.25/turn ×
5 = 6.25` baseline everything else gets — a `5.0/6.25 = 0.8×`
multiplier, applied only to `Accuracy+Damage`, never to Range.

**Range value — the longest derivation in this pass**, through
several iterations before landing:

1. First pass treated Range as a small flat "avoided melee's closing
   tax" credit (~1.4), same for every ranged weapon regardless of
   actual meters — this under-priced how much a Bow's real reach is
   worth and forced almost all of the Archery+two-handed budget
   compensation into Damage, which would have made Heavy Bow's Damage
   literally exceed Heavy 2H Melee's — exactly the "tactically better
   *and* straight-up more damage" outcome the designer explicitly did
   not want.
2. Corrected to price Range as **guaranteed extra double-attack
   turns**: `moves_needed(D, Speed 4) = ceil((D−1)/4)` from the Feet
   pass's own breakpoint work determines how many turns the enemy needs
   to close; a "safe turn" (the enemy hasn't arrived yet) is worth
   `(2 attacks guaranteed − 1.25 baseline expectation) × 5.5 = 4.125`.
3. Final shape, a single continuous curve rather than discrete tiers,
   per the designer's own worked proposal ("if each move is 4 meters,
   1 meter of range is 1/8 of a safe turn"):
   - **0 below 6m** — no real tactical benefit that close.
   - **Ramps to 1.375 by 9m** — restores credit for "avoiding
     repositioning to chase a target," which a hard cliff at a single
     threshold was missing entirely; per the designer, "even a few
     points of range can be valuable like that."
   - **+0.515625/meter from 9-12m** (reaching 2.922 at 12m) — the
     steep "denies the enemy's whole turn" zone, `(D−9)/8` safe turns.
   - **Tapers to 1/4 rate (+0.129/meter) beyond 12m** — per the
     designer, past this distance a fight is already "the entire
     battlefield," so further range shouldn't keep adding value at
     the same steep rate.
4. A separate "counters enemy ranged fighters" value stream (return
   fire during the approach instead of eating free hits) was
   considered and explicitly dropped — per the designer, this should
   symmetrically apply to enemy stat blocks too once those get their
   own balance pass, so it nets to roughly zero for *this* pass's
   purposes and isn't worth pricing into player weapons now.

**Final changes locked in this pass:**

- **Light Thrown** (`I121`): Damage `3+[Cunning] → 2+[Cunning]`. Range
  (`3×Body`) unchanged. `Value = Acc(1)+Dmg(4)+Range(9m,1.375) =
  6.375`, `Target = 6` (8−2 Acrobatics), `Net = +0.375` (106% funded).
- **Heavy Thrown** (`I122`): Damage `4+[Body] → 3+[Body]`. `Value =
  0+Dmg(6)+1.375 = 7.375`, `Target = 6`, `Net = +1.375` (123% funded)
  — deliberately left generous rather than trimmed further, per the
  designer's explicit "err on the side of over-valuing their
  capabilities" for this weapon line's flexibility.
- **Light Bow** (`I123`): Range `15 → 19`. Accuracy/Damage untouched
  (`+1`/`3`), per the designer — only Range was to move. `Value =
  1+6+3.825 = 10.825`, `Target = 12` (8+2 Archery+2 two-handed),
  `Net = −1.175` (90% funded).
- **Heavy Bow** (`I124`): Range `20 → 17` — swapped with Light Bow
  into a "hard-hitting, shorter reach" identity (the inverse of
  Light's "precise sniper, longer reach"), since the model's own math
  wanted Light's lower raw stats to need *more* Range credit than
  Heavy's to hit the same Target, inverting the naive intuition that
  "Heavy" should also mean "longer ranged." `Value = 0+8+3.567 =
  11.567`, `Target = 12`, `Net = −0.433` (96% funded).
- **Unarmed** (`I125`), **Shield** (`I126`): confirmed as-is, no
  changes — see the model notes above for why each sits deliberately
  below the 1H attacker baseline.
- **Handgun/Blunderbuss/Musket** (`I131`/`I130`/`I132`): confirmed
  as-is, no changes — all land within 88-106% funded once the reload
  penalty and Range curve are both applied, close enough given the
  designer's own "long range is too context-sensitive to land a
  perfectly balanced number" allowance. Blunderbuss is the loosest fit
  (88%) but carries its own unpriced Good Luck(≤5m)/Bad Luck(10-15m)
  clause likely closing some of that gap.

`items.csv` (`I121`-`I124`) updated. Regenerated into `data/items.json`.

**Addendum (Martial Schools pass): Brawl gets its own -1, and
both-hands-empty Techniques get +2.** Unarmed was left "deliberately
below the 1H baseline" above (raw `+2 Acc + 2 Dmg×2 + 1 WD = 7` against
a 1H Target of 8), but that pass never gave Brawl a skill adjustment
the way Archery (+2) and Acrobatics (-2) got one. Brawl feeds the
attack, Parry, *and* Dodge (`rulebook.md`'s Dodge formula takes
"Acrobatics or Brawl"), which is broader than Melee. It's also tied to
a short weapon list, so per the designer it gets **-1**, not
Acrobatics' full -2. That puts Unarmed exactly on rate with the other
one-handed weapons: `Target = 8 - 1 = 7 = raw`.

The second half covers what Unarmed actually costs a School fighter.
Most unarmed School Techniques require *both* hands empty, which rules
out an off-hand Shield. Per the designer, a Technique with that
Condition can take an extra **+2** on its own Target, the same Held-slot
opportunity cost (Shield's +2 WD) the two-handed weapons already get.
It mainly applies to always-on `[Style]` Techniques. An Encounter
Technique can consider it but doesn't get it automatically. Both
recorded in `balance_weights.csv`.

### Baseline Armor pass — 3 tiers, a genuinely different balance shape than Weapons

The second and final piece of the Baseline items work, after Weapons
above — `I128`/`I129` (Light/Heavy Armor) plus a new `I127` Medium
Armor, reworking the old 2-tier system into 3.

**Why this couldn't reuse the Weapons model directly.** Every Weapon
stat (Accuracy, Damage, Weapon Defense) has build-independent value —
everyone attacks at roughly the same cadence, so comparing raw budgets
directly was valid. Physical Resist doesn't work that way: its
*realized* value scales with how many hits the wearer actually
absorbs, a property of the wearer's build, not the armor. This project
already has a rate for exactly this case (`Tank / above-average attack
draw`, `×1.5` example, `balance_weights.csv`) — a flat single-scenario
raw-value comparison will always make heavier armor look like a
mediocre trade for an "average" character while understating its real
value for the dedicated-tank archetype it's actually built for.

**Resolved by checking every tier under two lenses** rather than one —
generic party member (baseline hit-draw) and dedicated tank (`×1.5` on
the Resist component only, since Speed/Dodge penalties are flat costs
that don't scale with how tanky the build is):

| Tier | Resist | Speed | Dodge | Generic value | Tank value | Tank/Generic |
|---|---|---|---|---|---|---|
| Light | 1 | 0 | 0 | 5.0 | 7.5 | 1.50× |
| Medium | 2 | 0 | −1 | 9.0 | 14.0 | 1.56× |
| Heavy | 3 | −1 | −1 | 11.46 | 18.96 | 1.65× |

Heavy reads as a mediocre, easily-skippable trade under the generic
lens — deliberately, since that's not who it's for. Under the tank
lens it pulls further ahead than Light does (1.65× vs. 1.50×), because
it has more Resist for the multiplier to amplify against the same flat
penalty cost — the mechanical shape behind "dedicated tanks really
synergizing with higher Resist provide real value," not just a vibe.

**Reframed the design goal.** Not "no tier should be better than
another" (a single-axis target that doesn't fit a build-dependent
stat), but **"no tier should be better than another *for the same
build*"** — a genuine two-way tension: a squishy character in Heavy
Armor should feel like a real mistake (paying Speed/Dodge costs for
Resist they'll never draw enough hits to cash in), and a dedicated
tank in Light Armor should *also* feel like a missed opportunity
(leaving Resist value on the table their build was built to
capitalize on). Both being true at once is success, not a sign the
tiers are failing to converge on one "best" answer.

**The tier shape**: Light = no penalty, Medium = one penalty
dimension, Heavy = both — matching "somewhat more flexible" (Medium)
vs. "more pronounced" (Heavy) directly. Checked which single stat
Medium should sacrifice: Dodge (`raw 9.0`) vs. Speed (`raw 7.46`) leave
different raw totals since Dodge's rate (1/pt) is cheaper than Speed's
(2.54375/pt) — meaning a genuine free choice between the two would have
a dominant strategy (always take Dodge), not a real decision. Fixed
Medium's penalty at Dodge specifically instead, per the designer:
"you really only start picking up heavier armor once you're planning
on either using Parry or just killing dudes faster than they hurt
you... a Barbarian archetype might go Medium since their Dodge isn't
very good regardless... but the Speed penalty starts biting so they
don't go all the way to Heavy unless they're more of an actual Tank
type." Speed specifically gates the jump to Heavy, not Might or Gold.

**Final changes:**

- **Light Armor** (`I128`): confirmed as-is, untouched — the anchor
  tier everything else compares against, and also the anchor for the
  "average attack nets ~2-3 over Resist" assumption (see
  `RULES_DESIGN.md`'s new note) — baseline weapons at zero Stat
  investment already land almost exactly on this against Light
  Armor's Resist.
- **Medium Armor** (`I127`, new): Resist 2, Speed 0, Dodge −1, Might
  Req 4, 6 Gold. `Value = 9.0` generic, `14.0` under the tank lens.
- **Heavy Armor** (`I129`): Physical Resist `2 → 3` (Speed −1/Dodge
  −1/Might 6/Cost 8g unchanged). `Value = 11.46` generic, `18.96`
  tank-lens — directly fixes the problem that prompted revisiting this
  at all: the old 2-tier Heavy paid double Light's Gold for only ~29%
  more raw value (`10.0−2.54−1=6.46` at the old Resist 2), a bad deal
  under any build, not just the wrong one.
- **Gold kept to a simple 4/6/8 linear scale**, deliberately not used
  as a real balancing lever — per the designer, all Armor should stay
  inexpensive; the actual tradeoff lives entirely in the stat
  penalties, not the price tag.
- **Unarmored** (`I002` Basic Clothing) and the Might Requirement
  gating (Light 3, Medium 4, Heavy 6, unchanged/interpolated) both
  confirmed as-is — see `RULES_DESIGN.md`'s "Unarmored as an opt-in
  archetype choice" note. Might Requirement gates access to the higher
  tiers rather than buying extra budget, the same rule established for
  Weapons' Heavy variants.
- `crafting_recipes.csv` gained `CR018`/`CR019` (Medium Armor via
  Tailoring/Smithing, Craft 4) and all 9 Torso-slot Masterwork items'
  `Base Item Options` now include `I127` alongside `I128`/`I129`/`I002`.
  `armor_categories.csv` (a small unconsumed reference table, per
  `convert.py`'s own comment) updated to a matching 3-row AC001-AC003.

`items.csv` (`I127` new, `I129` Resist changed), `crafting_recipes.csv`,
`armor_categories.csv` updated. Regenerated into `data/*.json`.
Verified in a sandboxed Playwright pass (Items tab search/add for all
three tiers, Crafting tab's Medium Armor recipe dropdown) — no console
errors, all three tiers and the new recipe render correctly.

### Armor follow-up — variable-material upgrade recipes, tightened Might Requirements

A quick follow-up pass on the 3-tier Armor system above, prompted by
wanting Armor's crafting to support upgrading an existing suit into a
higher tier rather than only building each tier from scratch, plus a
deliberate tightening of the Might Requirement gates.

**Might Requirement: Light 3 (unchanged), Medium 4→5, Heavy 6→7.**
Might is governed by the Body Stat (`STAT_SKILLS.Body` in `index.html`
includes Might), so Might's Skill Total = Body Stat points + Might
Skill points. At character creation, the absolute ceiling for a
character who fully dumps into it (Body as their one 3-rank primary
Stat, Might as one of their two 3-rank primary Skills) is `3+3=6`. Per
the designer: "I don't want heavy to be available at character
creation, but shortly after" — **Heavy's Might Req 7 sits exactly 1
point past that creation-time ceiling**, so it's mathematically
unreachable at creation and opens up after a single Experience-funded
Body or Might rank-up. Medium's 5 is reachable at creation but needs a
real, non-token investment (e.g. a 2-rank secondary Stat + 3-rank
primary Skill, or the reverse) — not something every build clears by
accident the way Light's 3 is.

**Variable-material Armor upgrade recipes** — a suit of Armor can now
be built by reinforcing an existing lower tier instead of only from
scratch, paying just the Total Materials *difference* between tiers
(Light=4, Medium=6, Heavy=8, so Light→Medium=2, Medium→Heavy=2,
Light→Heavy=4) at the same Craft requirement and crafting time as
building the target tier fresh. Per the designer, kept simple as plain
additional recipe rows (the same pattern already used for a School
choice) rather than a new rulebook rule — no new mechanic for players
to learn, just more entries in the same picker:

| Recipe | School | Craft | Materials |
|---|---|---|---|
| Medium ← Light (Tailoring) | Tailoring | 4 | 2 |
| Medium ← Light (Smithing) | Smithing | 4 | 2 |
| Heavy ← Medium | Smithing only | 5 | 2 |
| Heavy ← Light | Smithing only | 5 | 4 |

Medium's upgrade path got both Schools (mirroring its own fresh-build
duality), per the designer; Heavy's upgrade paths stay Smithing-only
either way, matching Heavy's own fresh-build restriction — reinforcing
into plate is a metalworking job regardless of what the base armor
was built from.

**Two real bugs found and fixed while wiring this up, not just data
entry:**

1. **A genuine CSV-quoting corruption** — `CR020`/`CR021`'s Name field
   (`Armor - Medium (Upgrade from Light, Tailoring)`) contains an
   unquoted comma, which silently shifted every field after it by one
   column (the Description ended up in the School column, etc.).
   Exactly the failure mode `CLAUDE.md` warns about hand-editing CSVs
   outside a tool that understands quoting — caught by actually
   checking the converted JSON output before trusting it, not by
   assuming the edit worked. Fixed by quoting the Name field properly.
2. **A real precedence bug in `index.html`'s `recipesForItem`** — the
   merge logic let an item's own `total_materials` *always* win over a
   recipe's, which happened to work for every existing recipe (they
   all leave Total Materials blank at the recipe level, relying on the
   item's default) but would have made these new upgrade recipes
   silently ignore their own reduced material counts and just show the
   item's full fresh-build number — defeating the entire point of the
   feature without any visible error. Fixed by flipping the precedence
   specifically for Total Materials: a recipe's own value now wins
   when set, falling back to the item's default otherwise — fully
   backward compatible, since every pre-existing recipe still leaves
   it blank. Also fixed the crafting picker's option labels, which
   used only the recipe's School name (`via Tailoring`) — two recipes
   sharing a School (a tier's fresh-build and upgrade recipes) would
   have rendered as identical, indistinguishable dropdown options.
   Now falls back to the recipe's own parenthesized name suffix
   whenever more than one variant shares a School.

`items.csv` (Might Req changes), `crafting_recipes.csv` (4 new
recipes, `CR020`-`CR023`), `armor_categories.csv` (Might Req updated),
and `index.html` (the two fixes above) all updated. Regenerated into
`data/*.json`. Re-verified in the sandboxed Playwright pass: all three
Armor tiers' full recipe picker (fresh + upgrade variants) render with
correct, distinguishable labels and correct Materials counts for every
option, Might Requirements display correctly on all three tiers, no
console errors.

### Vigor = 4.5/point — a reusable Technique-refund pool

Vigor (`glossary.md` Keyword) is a spendable pool that recovers an
expended Encounter Technique: spend Vigor equal to that Technique's own
Level to regain a use of it. Introduced this pass to unify two items/
techniques that had independently reinvented the exact same mechanic
under different names — Soul Soup's "Nutrition points" and Solemn
Covenant's (`T022`) "Covenant points" — but it's written up here as its
own weight, not just a rename, because the underlying math turns out to
reduce to a clean, flat, reusable per-point rate.

**Derivation.** The refund-trick family (Soldier's Salts/Fighter's
Friend/Battlemaster's Brew/Soul Soup, see `balance.md`) already
established that outright refunding a Technique of Level N is worth
`1.5 × (N × 3)` = `4.5N` — the refunded Technique's own `Target` budget
(`Level × 3`), plus a ×1.5 premium for the flexibility of choosing
*which* Technique and *when*. Spending Vigor to recover a Level-N
Technique costs exactly N Vigor, so the value realized per point spent
is `4.5N ÷ N` = **4.5**, independent of N. This isn't a coincidence to
re-derive per item — it's a property of the refund-trick formula itself
being linear in Level, the same way `1 AP`'s rate (2.75) falls straight
out of Autoswing's, not a fresh judgment call each time it's used.

Confirmed against Soul Soup's own worked numbers at every Level (not
just asserted): Level 1 grants 2 Vigor for Value 9 (4.5/point exactly);
Level 3 grants 4 Vigor for Value 18 (4.5/point exactly); the pattern
holds at every Level since both the grant formula (`[Level]+1`) and the
refund-trick Value formula are linear in Level.

**Use this rate directly for any future "recover a Technique" design**,
the same way Good Luck (2.4) or Card (2.7) are reached for directly
rather than re-deriving the underlying card math each time: price a
new Vigor-granting item/technique as `(Vigor granted) × 4.5`, no need
to work back through the refund-trick formula unless the design itself
changes (e.g. a different premium, or a mechanic that isn't a flat
pay-Level-in-Vigor spend).

**One caveat, not yet fully priced in either direction:** Vigor is a
genuine spendable *pool*, not a single redemption — a character holding
6 Vigor can split it across two separate Technique refunds (a Level 5 +
a Level 1, or two Level 3s) rather than needing one hypothetical
"Level 6" Technique the flat rate implicitly assumes when granted in a
single lump sum near a Technique-Level ceiling. That flexibility is
real value the flat 4.5/point rate doesn't capture, so treat 4.5/point
as a reasonable floor for a Vigor grant sized well within the 1-5
Technique-Level range, and a likely-conservative floor for a grant
large enough that splitting it matters (see Soul Soup's own Level 5
case in `balance.md`, granted uncapped for exactly this reason).


## Enemy Stat Block by Level — revised around the designer's own past XP-tier methodology

**In turn superseded by `design/ENEMY_ENCOUNTER_DESIGN.md`.** The
designer then found the actual spreadsheet this XP-tier recollection
was describing (`archive/flagonquest_encounter_builder.xlsx`) — a
complete, already-tested point-buy system (Role archetypes,
Primary/Secondary Defense tiering, Battle Tactics/Fighting Style
pickers, a full Ability catalog, real worked examples), well past what
this section reconstructed from memory alone. Left below as the record
of that reconstruction attempt, not because it's still the thing to
build enemies from.

**Supersedes the first-draft version of this section** (see git history
for the original, `1e172e5`..`cf8470b` if it's still needed for
reference). That draft built enemy Stat/Skill Total purely from the
"grenade base stat 3-5 by Level" convention with no real anchor for
Skill Total specifically. The designer then recalled having actually
built this before, with a real methodology: draft what a same-XP-tier
PC's stats would realistically look like (accounting for XP that goes
to non-combat Skills, not just combat ones), then give enemies a slight
stat discount off that, plus a separate spare budget for special
abilities. This section rebuilds around that — genuinely better
grounded, since it starts from the actual character-progression math
instead of a combat-only proxy. `Primary Stat`, `Resist`, and `Health`
below are **unchanged** from the first draft (they weren't derived from
a PC baseline to begin with — see their own reasoning below); `Skill
Total`, `Defense`, and the new `Ability Budget` column are the
genuinely new parts this revision adds.

### Tiers are XP-based, not Level-based

Per the designer's own recollection: **75 XP for Tier 1** (this
project's actual chargen budget, `rulebook.md`), **+50 XP per tier
after that** — 75/125/175/225/275 for Tiers 1-5. This is a different
axis than the existing Technique/Masterwork Level 1-5 scale (which
tracks *item* power, not *character* power) — the two happen to share a
1-5 range and roughly correspond in practice, but aren't the same
measurement. "Level" in the rest of this table means "Tier" in this
sense going forward.

### Step 1: what would a same-tier PC's Skills/Stats/Techniques spend actually look like

Verified against `rulebook.md`'s own worked chargen example first,
since it's the one real data point that exists for this: "2 Skills at 3
ranks, 5 Skills at 2 ranks, 2 Skills at 1 rank; 1 Stat at 3 ranks, 2
Stats at 2 ranks, 2 Stats at 1 rank each; 6 total Levels' worth of
Techniques." Actual XP cost of that exact spread (Skill cumulative cost
to rank N is `N(N+1)/2`, Stat is double that, Technique is `3×Level`,
all per `rulebook.md`'s Spending Experience section):

`Skills: 2×6 + 5×3 + 2×1 = 29. Stats: 1×12 + 2×6 + 2×2 = 28. Techniques: 6×3 = 18. Total: 75.`

Confirms exactly — 29+28+18 = 75, matching the stated 75 XP chargen
budget and the "6 total Levels' worth of Techniques" line precisely.
Ratio: **Skills ~39% / Stats ~37% / Techniques ~24%.**

**Per the designer, Techniques should take a growing share at higher
tiers** (a mature character's identity leans more on its ability kit
than raw stats by that point), Skills/Stats a shrinking one. Modeled as
Techniques' share climbing **+6 percentage points per tier** from that
24% anchor, with the remaining Skills/Stats split kept at the same
~51:49 ratio chargen's own example uses:

| Tier | XP | Techniques (XP) | Skills (XP) | Stats (XP) |
|---|---|---|---|---|
| 1 | 75 | 18 (24%) | 29 | 28 |
| 2 | 125 | 38 (30%) | 44 | 43 |
| 3 | 175 | 63 (36%) | 57 | 55 |
| 4 | 225 | 94 (42%) | 67 | 64 |
| 5 | 275 | 132 (48%) | 73 | 70 |

**This Skills-XP figure covers a whole character, not just their combat
Skill(s)** — per the designer's own framing, "players didn't just spend
XP on combat stats, some are other things like Awareness and social
stuff." A real same-tier PC (or a same-tier NPC contact/ally the GM
wants to gauge, not just an enemy) plausibly has meaningful Persuasion,
Streetwise, Academics, or whatever else alongside their combat kit —
this table doesn't try to model that breadth explicitly (it's out of
scope for a *combat* stat block, and the Social Encounter Baseline
above already covers the social-encounter case separately), but it's
worth keeping in mind reading the numbers below: they represent a
PC's *best* combat investment specifically, not their whole sheet.

### Step 2: the representative PC's combat Skill Totals

**Main Skill Total** (their best combat Skill + its governing Stat,
the "specialize" choice): `6 / 7 / 8 / 9 / 10` across Tiers 1-5 — a
clean +1/tier climb that lands exactly on real anchors already
established elsewhere in this project: Tier 1 = 6 (the exact chargen
ceiling, `3+3`, matching the real chargen example's own top skill+stat
pick), Tier 2 = 7 (`RULES_DESIGN.md`'s "skilled ordinary craftsperson"
ceiling), Tier 5 = 10 (the absolute Skill Total cap, `5+5` — the same
ceiling the separate Masterwork/Alchemy crafting-difficulty curve also
tops out at).

**Secondary Skill Total** (whichever other combat-relevant Skill+Stat
covers a different Defense — Dodge/Vital/Mental/Vigilant aren't all
governed by the same Skill as a character's main weapon): `Main − 2` —
`4 / 5 / 6 / 7 / 8`. The `−2` offset isn't arbitrary: it's exactly what
chargen's own worked example gives for a plausible second-best
pick (one of the "2 ranks" Skills + a "2 ranks" Stat = Skill Total 4,
against the top pick's 6).

### Step 3: the enemy discount

Per the designer, **a percentage discount, landing on ~85%** (splitting
the stated 85-90% range) applied to both Skill Total lines, rounding to
the nearest whole number (ties round down, in the enemy's *weaker*
direction, consistent with the discount's own purpose):

| Tier | PC Main | Enemy Main (×0.85) | Gap | PC Secondary | Enemy Secondary (×0.85) | Gap |
|---|---|---|---|---|---|---|
| 1 | 6 | 5 | 1 | 4 | 3 | 1 |
| 2 | 7 | 6 | 1 | 5 | 4 | 1 |
| 3 | 8 | 7 | 1 | 6 | 5 | 1 |
| 4 | 9 | 8 | 1 | 7 | 6 | 1 |
| 5 | 10 | 8 | 2 | 8 | 7 | 1 |

**The gap grows on its own at Tier 5** (2, versus a flat 1 everywhere
else) — not a separate rule bolted on, just what a flat percentage
naturally does once the PC number itself gets big enough (10×0.85=8.5,
rounding down). This matches the designer's own stated expectation
("bigger absolute gap at high tiers") without needing a sliding
percentage.

**Enemy Defense = 8 + Enemy Skill Total** (identical formula to PCs, no
new rule) — Main-line Defense `13/14/15/16/16`, Secondary-line
`11/12/13/14/15`. **Enemy Accuracy** uses the same discounted Skill
Total directly (flip a card + Enemy Skill Total vs. the target's
Defense) — the discount applies uniformly to the enemy's own offense
and defense both, not just one side.

### Primary Stat, Resist, Health — unchanged from the first draft, and why they don't get the new discount

These three were never derived from a PC-tier baseline in the first
place, so this revision doesn't touch them:

- **Primary Stat** (`3/3/4/5/5`) is the "grenade base stat 3-5 by
  Level" convention — already an **enemy-facing** number by its own
  original citation ("the on-level-*enemy* Body proxy"), not a PC
  number that needs a further discount applied on top. Applying the new
  85% discount here too would double-discount an already-enemy-scoped
  figure.
- **Resist** (Physical `4/4/5/6/6`, Elemental `3/3/4/5/5`) reuses the
  already-Locked Fresh-attack Resist placeholder convention
  (`Stat + 1` for Physical, `Stat` alone for elemental) directly off
  Primary Stat above — unaffected by this revision for the same reason.
- **Health** (flat **6** at every Tier, Standard tier) is unchanged
  too: it comes from `2 hits × (Heavy 1H Melee Damage − Physical
  Resist)`, both of which key off Primary Stat, not the newly-revised
  Skill Total. Net/hit still works out flat at 3 (`7−4, 7−4, 8−5, 9−6,
  9−6`), so Health stays flat at 6 — see the original derivation
  (below the fold in git history) if the full walkthrough is needed;
  the Minion/Standard/Elite/Boss tier multipliers (×0.5 / ×1 / ×2 /
  ×3-4) are also unchanged.

### Step 4: the ability budget

Per the designer, this should be **a literal XP number, spent like
Technique costs** — a GM can pick real Techniques (`3×Level` XP each)
off the existing catalog within budget, or reskin a couple, rather than
inventing a parallel enemy-only ability system. Uses the **undiscounted**
Techniques-XP figure from Step 1's table directly (`18/38/63/94/132`) —
the ability budget isn't stat power being compared apples-to-apples
against a PC's own combat stats, so it doesn't need the same 85% cut;
treat it as a ceiling, not an obligation to spend all of it, and not
every ability needs to be combat-relevant (a signature non-combat trait
fits just as well as an attack technique, same as it would for a PC).

### Full Tier 1-5 reference table (Standard tier)

| Tier (XP) | Primary Stat | Main / Secondary Skill Total | Main / Secondary Defense | Physical / Elemental Resist | Heavy 1H Damage | Health | Ability budget (XP) |
|---|---|---|---|---|---|---|---|
| 1 (75) | 3 | 5 / 3 | 13 / 11 | 4 / 3 | 7 | 6 | 18 |
| 2 (125) | 3 | 6 / 4 | 14 / 12 | 4 / 3 | 7 | 6 | 38 |
| 3 (175) | 4 | 7 / 5 | 15 / 13 | 5 / 4 | 8 | 6 | 63 |
| 4 (225) | 5 | 8 / 6 | 16 / 14 | 6 / 5 | 9 | 6 | 94 |
| 5 (275) | 5 | 8 / 7 | 16 / 15 | 6 / 5 | 9 | 6 | 132 |

Same tier system as before for Health (Minion ×0.5, Standard ×1, Elite
×2, Boss ×3-4) and for Boss's own Skill Total bump (Main/Secondary +2,
capped at the absolute Skill Total ceiling of 10 — using the new
Standard-tier numbers above, that's `7/5` at Tier 1 up to `10/9` at
Tier 5), plus the same encounter-shape reference (4 Standard-tier
enemies vs. a 4-player party, ~5 rounds) — none of that changed by this
revision.

### Known limitations, carried over and updated

- **The Skills-XP figure includes non-combat investment by design**
  (see Step 1) — this table still only outputs *combat* numbers. It
  doesn't attempt to quantify a same-tier NPC's social/utility Skills;
  use the Social Encounter Baseline above for that side of things.
- **The Tier-to-Skills/Stats/Techniques ratio curve (Step 1) is a
  clean, chosen shape** (+6pp/tier to Techniques' share, matching
  chargen's own ratio otherwise), not something independently
  verified against actual higher-tier play — there's no documented
  "how does a real character's spend evolve past chargen" curve
  anywhere else in this project to check it against.
- **The 85% enemy discount is applied only to Skill Total/Defense/
  Accuracy, not Primary Stat/Resist/Health** — a deliberate choice
  (see the "unchanged" section above), not an oversight, since those
  three were already enemy-scoped rather than PC-derived.
- **Non-combat enemies aren't what this table is for** — same caveat
  as before; use the Social Encounter Baseline for a social antagonist.
- **The Boss tier's Health multiplier and Skill Total bump are still a
  judgment call**, not derived the way the rest of this table is —
  flagged the same way any Narrative Utility item's honest-guess
  convention is.

## Feint (T074) and the Martial Techniques pass — Vigilant Defense modeled, a real Gambling AI bug found, and a standing lesson on how to price moment-specific effects

Feint ("Make a weapon attack against the target's Vigilant Defense.
Instead of normal effects, if it hits then the target is Harried
3 + [Diamonds] times", 1 AP, Level 1, Encounter) looked badly
underpriced on a first pass (~0.43 Value against a 5.5 budget — see
"the budget" derivation below) and ended up **confirmed fine as
written** once the simulator's own modeling caught up to what the
Technique actually does. Three real findings came out of chasing that
gap down, all worth keeping for future work, not just this one
Technique.

### Vigilant Defense is now modeled for enemies

`ENEMY_ENCOUNTER_DESIGN.md`'s Defense tiering used to cover only three
categories (Parry/Dodge, Bodily, Mental) — Vigilant was explicitly
left out of the original spreadsheet, "a deliberate simplification,
not an oversight," per that doc's own prior text. That made Feint's
real hit rate against a typical enemy unanswerable, since it's the
one Technique in the catalog that specifically targets Vigilant.
Extended to four categories (1 Primary + **2** Secondary picks now,
not 1, to keep the "exactly one clear weakness" shape intact — see
that doc's own updated section for the full reasoning), wired into
both `enemy_builder.py` (now takes `secondary_defs`, a pair) and
`enemy_builder_pcstyle.py` (a fifth independent tier), and into
`combat_sim.py`'s `enemy_defense_for_pc_attack` (`pc['opp_def'] ==
'Vigilant'`, no Harried subtraction — Harried is Dodge/Parry only).
Existing `sample_enemies.csv` rows leave their new `SecondaryDef2`/
`VigilantTier` blank until a real design pass assigns them, flagged
rather than guessed.

### A real bug in `pc_gamble_count`, not just Feint's own math

Checking Feint's value meant checking what happens once a target's
Defense is cratered by several Harried stacks and a teammate attacks
it next — and that surfaced a genuine simulator bug, independent of
Feint: `pc_gamble_count`'s "plenty of Skill Total to spare" branch
used to gamble until the *average* card (7) would still clear
Defense, which is exactly a 50/50 shot on that maxed-out attempt, not
the "safe bet... can usually Gamble freely" rulebook.md actually
describes. Confirmed empirically before the fix: a follow-up attack
against a 7-stack-Harried target had a *lower* hit rate (53.0%) than
a normal, unbuffed attack in the same fights (74.4%) — the old
heuristic was spending the crater on marginal extra damage instead of
on actually landing the hit.

**The real fix wasn't a tighter constant, it was solving the actual
optimization problem.** Card values are uniform 1-13, so
`P(hit | n gambles)` is exactly linear in `n`, which makes
`E[net damage] = P(hit|n) × (successes on a hit)` a single-peaked
(concave) function of `n` — there's one true EV-maximizing gamble
count, not a threshold to eyeball. `pc_gamble_count` now evaluates
every candidate `n` from 0 up to the point even a 13 can't hit, and
picks whichever maximizes expected *net* damage (post-Resist) — one
unified pass instead of the old two separate hand-tuned branches
(Resist-wall vs. normal). Worked out analytically, the EV-optimal
count is `n* = (S - D + 12) / 4` (roughly *half* what the old "average
card clears" heuristic gambled for the same margin), landing at a hit
chance around **half of your zero-gamble hit chance, not a flat
50/50** — but the actual code just searches directly rather than
trusting a closed form at every edge case, since a real Resist wall
shifts which `n` pays off in a way the plain formula doesn't reflect
on its own.

**This is a standing rule for any future Gambling-adjacent balance
check, not just Feint**: when evaluating whether a target's cratered
Defense is worth exploiting, don't assume "gamble until it's still
likely to hit" — compute the actual EV-maximizing count (or just run
`pc_gamble_count`'s own logic, which now does this correctly), since
the naive threshold either over- or under-commits depending on how
big the margin is.

After the fix, the same follow-up-attack check read 79.4% hit rate
(now *above* the 72.4% normal-attack control, matching intuition) at
9.21 average raw damage when it hits — a real, large improvement, not
just a smaller number.

### Measure the moment, not just the aggregate win-rate delta

Even with the Gambling fix, Feint's value measured against the
**whole-fight win-rate delta** (the same method used for Backfoot/
Stagger/Outflank and the Advanced Cost-6 trio) stayed noisy and
inconclusive — bouncing between roughly -2 and +2 Value across a
sweep of Harried-stack counts, indistinguishable from zero at
reasonable trial counts. That's not because Feint has no value; it's
because **the whole-fight win-rate delta is the wrong tool for a
mechanic whose value is concentrated in one specific follow-up
moment, not spread evenly across a whole fight.** A single ~4.6-net-
damage swing is real and substantial in the moment it happens, but
it's a drop in the bucket against everything else a 20+-round,
4-enemy fight decides on — diluted into noise by the aggregate
metric, even though the underlying effect is large and reliable.

**The fix: measure the specific moment directly against a matched
control**, not the whole fight's outcome. Isolated the actual
follow-up attack(s) against the Feinted target, compared their
expected *net* damage (post-Resist, not raw) against a same-fight
control attack against a different, non-Feinted target:

- **One follow-up** (whichever party member attacks the Feinted
  target next): 79.4% hit / 5.78 avg net damage when hit = **4.59
  expected**, vs. control's 72.4% / 2.54 = **1.84 expected**. Delta =
  **2.75 net damage**. Converted at the *guaranteed* rate (4/point,
  Health's own rate — not the hit-discounted 2/point, since the delta
  is already probability-weighted, so discounting it again would
  double-count): **Value ≈ 11.0** for that one follow-up alone.
- Feint only lands on a trackable follow-up in **46.0%** of fights
  (the rest of the time there's no living second attacker on that
  target soon enough) — blending that in: `0.460 × 11.0 ≈ 5.0`,
  landing almost exactly on the budget below.
- **Two follow-ups** (crediting a second party member attacking the
  same still-Harried target, which the decay rule — clears at the
  *bearer's own* turn end, not after one attack — genuinely allows):
  follow-up #2 only shows up in 57.1% of Feint-landings (the target
  or turn order doesn't always cooperate), so its own delta (+1.18 net
  damage) gets weighted by that incidence: `2.75 + (0.571 × 1.18) ≈
  3.42` net damage per landing, **Value ≈ 13.7** once Feint lands at
  all, **≈ 6.3** fully unconditional (`0.460 × 13.7`).

**The budget it's being checked against**: for a 1 AP, Level 1
Encounter Technique, the designer's own call was to price it against
Autoswing (5.5, "value of one full extra attack") rather than the
generic `3 × Level` Technique-value rate — reasoning that a Technique
this cheap, replacing a whole attack action, should be judged against
what a full extra attack is worth, not the flatter per-Level curve.
**Verdict: Feint's real value (≈5.0-6.3, crediting one or two
follow-ups) meets or exceeds that 5.5 budget — left as-is, no change,
Cost still 1 AP.** The earlier "badly underpriced" read was an
artifact of the Gambling bug and the wrong pricing metric, not a real
problem with the Technique.

**Standing lesson for future balance checks**: if a mechanic's payoff
is concentrated in a specific follow-up action or narrow window
(cratering Defense for an ally, a one-shot setup effect, anything
that reads as "this enables something else" rather than "this
directly deals with the outcome") — measure that specific moment's
expected value against a matched control, the way this pass did,
rather than trusting the whole-fight win-rate delta to surface it.
The aggregate metric is the right tool for something whose value is
genuinely spread across the whole fight (Stagger, Flurry, straight
Damage/debuff Features); it's the wrong tool for something whose
value lives in one narrow, specific moment - Backfoot/Stagger already
showed composition-dependence is real, and this pass adds "diluted
into noise by fight length" as a second, distinct way the aggregate
metric can mislead.

## Magehunter (T075) — a real Interrupt-window model, corrected after a real AP-timing bug in the first pass

T075 Magehunter (Level 1, "1 AP - Interrupt (a creature within your
weapon's range declares a Spell, before it is cast)"): "Make a weapon
attack against the target. You may use a Technique instead, as long
as it has you make a weapon attack against the target and takes no
more than 2 AP to use." combat_sim.py had no concept of Interrupts at
all before this pass — every turn was processed atomically per-unit,
so there was no way to let a PC act on an enemy's turn. This needed
real interrupt-timing logic, not another `_bonus_attack`-style
synthetic flag layered onto the PC's own turn (Whirlwind/Flurry/
Feint's pattern).

**First pass got the AP-refresh timing backwards.** rulebook.md's own
text: "When you flip Reflex to join an encounter, and AGAIN AT THE
END of each of your turns, you lose any existing Action Points and
gain 4 Action Points in their place." The first version of this model
read that as "reserve AP at the *start* of every turn, just in case" —
`_take_pc_turn` unconditionally cut a Magehunter PC's own-turn budget
from 4 AP to 2 (giving up a whole attack) on EVERY turn, whether or
not an Interrupt ever actually fired. That's not what the rule says:
the refresh happens at the *end* of a turn, as a flat, unconditional
reset to 4 AP — completely independent of whether that AP ever gets
tapped for an Interrupt. A PC who never gets a valid trigger loses
*nothing* relative to a normal PC, because that AP was just going to
sit idle and get reset again regardless — there's no "reservation" to
pay for up front. The designer caught this directly: "they don't have
to spend the action point until basically the trigger happens...
they're not spending it ahead of time" — and predicted the technique
should land close to on-budget (~3 Value, the Level 1 Technique-value
anchor), with a real floor of "no net loss" even in a fight with zero
casters, since the idle AP was never going to do anything else anyway.

**The corrected model** (`combat_sim.py`): a real persistent counter,
`pc['ap_bank']`, replaces the old boolean `magehunter_ready` flag.
Initialized to `T.AP_PER_TURN` (4) once at encounter start (the
Reflex-flip refresh, in `run_fight`). On a Magehunter PC's own turn,
`_take_pc_turn` spends from `ap_bank` as that turn's starting AP
(normal 2-attack turns whenever nothing's been spent from it since
the last refresh) rather than a fixed 4; at the END of that turn,
`ap_bank` unconditionally resets to a fresh 4, matching the rule's
own "flat reset, not an accumulation" shape. `_magehunter_interrupt`
(called from `_take_enemy_turn` whenever `e['action']` is a Spell
Action, before that attack resolves) now checks/spends real AP
(`T.MAGEHUNTER_AP_COST`, 1 — its own printed cost, not
`T.ATTACK_AP_COST`) from that same pool, and can fire more than once
in the same window if enough is left (several casters triggering
before the PC's next turn). The interrupt attack itself is unchanged
from the first pass — full weapon-attack math, Gambling included, a
kill ends the enemy's turn before its own attack resolves (still
confirmed directly: 52/500 seeded trials against a low-Health lone
caster killed it before its own attack fired).

**Re-tested the same three matchups, plus a genuine zero-caster
control** (`movement=True`, Autoswing-`bonus_attack_control`
calibration in the same matchup each time):

| Matchup | Baseline win% | Magehunter win% | Δ | Autoswing control Δ | Value |
|---|---|---|---|---|---|
| Level 1 mixed roster (1 of 4 enemies casts) | 65.12 | 63.54 | -1.58 | +6.35 | -1.37 |
| 4× Fen Warden (all Melee Spell, saturated ~95%) | 95.47 | 96.17 | +0.70 | +0.42 | +9.06 |
| 5× Fen Warden (all Melee Spell, unsaturated ~59%) | 59.87 | 65.63 | +5.77 | +8.25 | +3.84 |
| 4× all-weapon, zero casters (Hedge Knight/Marsh Archer/Skulking Footpad) | 46.02 | 46.30 | +0.28 | n/a | ~0 (control) |

The zero-caster control lands almost exactly on the predicted floor —
+0.28 points, noise-level, confirming a PC with no valid Interrupt
target loses nothing.

**Second correction: Magehunter is also tagged `[Encounter]`.**
techniques.csv's own `Tags` column reads "Martial, Encounter" for
T075, not just "Martial" - missed in the table above, which let the
Interrupt fire every time AP and a valid trigger lined up, all fight
long. glossary.md's `[Encounter]` definition is explicit: "Encounter
abilities are expended when you use them, and you regain their use
when the encounter ends" - a real once-per-encounter charge, the same
rule Whirlwind/Flurry/Ricochet Shot already follow elsewhere in this
file. Fixed with a separate `pc['magehunter_charge_used']` flag,
checked alongside (not instead of) `ap_bank` in `_magehunter_interrupt`
- the charge gates whether the Interrupt can fire again at all, while
`ap_bank` keeps tracking the real AP cost of the one use that already
happened (that cost doesn't disappear just because the charge is
spent - it still reduces whichever future turn it lands before).

With a true single use per fight, the table above's win-rate deltas
mostly collapse back toward noise (5× Fen Warden retested: +5.77 pts
→ -1.45 pts; mixed roster: -1.58 pts → -2.40 pts) - one attack, once,
somewhere across a ~10-round, ~47-attack fight is exactly the
"diluted into noise by fight length" trap this project's own Feint
pass already named (see that section above). Switched to the same fix
that pass used: measure the moment directly instead of trusting the
aggregate delta. Instrumented the 5× Fen Warden matchup (4000 trials,
trace-scanning for the one `(Magehunter)`-tagged attack event per
fight) to isolate exactly what one use is worth:

- **Fires in 100% of fights** in this all-caster matchup (a valid
  trigger always comes up somewhere in ~10 rounds).
- **41.7% hit rate**, averaging **1.371 net damage per use**
  (unconditional on hit - EV-maximizing Gambling, per
  `pc_gamble_count`, trades hit rate for bigger hits when it pays,
  same as any other attack).
- **Kills the target outright in 5.8% of uses** - a real elimination
  (the rest of that enemy's turns for the whole fight, not just one
  prevented attack), not fully priced into the raw damage average
  above.
- The matchup's own overall party-attack average (`dpa`) is **1.206**
  net damage/attack - so the raw swap alone (1.371 vs. 1.206) is worth
  about **+0.165 net damage per use**, converted at the guaranteed
  rate (4/point, since both numbers are already probability-weighted
  averages, not a fresh hit-chance to discount again) - **≈0.66
  Value** from the swap alone, before crediting the 5.8% kill-rate's
  own elimination value, which isn't cleanly separable with this
  measurement but is real and additive.

**Verdict: Magehunter is a small, close-to-fair, genuinely single-use
Interrupt - not the strong positive the multi-use bug produced, and
not the strong negative the AP-pre-reservation bug produced either.**
The raw swap-only estimate (≈0.66 Value) plus a non-trivial 5.8%
outright-kill chance land it in reasonable range for a cheap (1 AP)
Level 1 Technique, even if it's more modest than the flat `3 × Level`
anchor a repeatable ability would be judged against - a true
once-per-encounter Interrupt is a smaller thing than the multi-use
version this pass spent two iterations accidentally modeling. No
Cost/Effects change - leaving Magehunter as written. Three real bugs
in one Technique's simulator model (AP-refresh timing, then the
missed Encounter tag) is worth remembering as its own lesson: an
Interrupt/Encounter-tagged ability needs BOTH the real AP-economy
check (ap_bank) AND the Encounter once-per-fight charge check before
its numbers mean anything - checking Tags against glossary.md's own
keyword definitions is as load-bearing as getting the AP math right.

## Parting Shot (T076) — same Interrupt shape as Magehunter, built with both lessons already applied

T076 Parting Shot (Level 1, Martial + Encounter, "1 AP - Interrupt (a
creature within range of a close-range weapon you are wielding would
move or be Pushed outside your range)"): "Make an attack with a
close-range weapon against the target." Same trigger family as
Magehunter (T075) - an off-turn preemptive weapon attack - just keyed
on a creature trying to disengage instead of casting a Spell, so it
reuses the same `ap_bank`/once-per-encounter-charge infrastructure
Magehunter's two corrections above already built, rather than
repeating either mistake.

**What "move outside your range" means in this simulator.** Only one
Battle Tactic ever moves a unit AWAY from its target at all -
`tactics.move_kite` ("Kiting" - always exactly 1 retreat action per
turn, no check for whether retreating is actually necessary). Every
other tactic only closes distance. So Parting Shot's real trigger here
is narrow and specific: a Kiting enemy that's currently within a
close-range-weapon PC's reach, right before its own retreat step
executes. "Being Pushed" isn't modeled at all (no Push ability exists
in this simulator - see tunables.ABILITY_COST's own comment on
positional effects left out).

**Built** (`combat_sim.py`): `pc['parting_shot']` (synthetic test
field) shares `pc['ap_bank']` with Magehunter via a new
`_has_interrupt_tech(pc)` helper (both draw from the same real AP
pool, since rulebook.md's AP economy is one number per PC, not one
per Technique known) and gets its own `pc['parting_shot_charge_used']`
Encounter charge from the start - no repeat of either bug this
Technique's own sibling needed two passes to find.
`_parting_shot_interrupt`, called from `_take_enemy_turn` right before
`spend_movement_ap` executes a Kiting unit's retreat (checked against
the enemy's position BEFORE that move, not after), gates on "close-
range weapon" specifically (`not pc.get('attack_range')` - party.py
only sets `attack_range` for a real ranged `Weapon` pick, so the blank
default/2H Heavy Melee/Unarmed all qualify, a Light Bow/War Magic PC
doesn't).

**Tested** against a 12× "Generic Level 1 Ranged Caster" (Kiting,
`Roster=FALSE` reference build - the only sample_enemies.csv rows that
use Kiting at all; 12 gives a fair ~51% unsaturated baseline, since
these untuned reference builds are individually weak) and a zero-Kiter
control:

| Matchup | Baseline win% | Parting Shot win% | Δ | Autoswing control Δ | Value |
|---|---|---|---|---|---|
| 12× Kiting Ranged Caster | 51.30 | 53.87 | +2.57 | +1.77 | +7.98 |
| 4× non-Kiting (Hedge Knight/Marsh Archer/Skulking Footpad) | 44.95 | 45.30 | +0.35 | n/a | ~0 (control) |

Same no-trigger floor as Magehunter's own zero-caster control - a PC
with nothing worth interrupting loses nothing. Moment-level detail on
the Kiting matchup (4000 trials, trace-scanning for the one
`(Parting Shot)`-tagged event per fight): **fires in 100% of fights**
(a Kiting enemy always ends up adjacent to *some* melee PC at some
point over ~11 rounds), **67.3% hit rate**, **2.732 average net
damage per use** (unconditional on hit) against this matchup's own
**2.681 party-wide dpa** - a close-to-even raw swap, same shape as
Magehunter's. The real difference is the kill rate: **23.9% of uses
kill the target outright** (vs. Magehunter's 5.8%), because these
particular reference-build casters are individually low-Health - a
much bigger share of Parting Shot's value here comes from outright
eliminating a weak straggler mid-retreat than from the raw damage
swap, which is presumably also why the aggregate win-rate delta reads
cleanly positive here (+2.57 vs. Autoswing's own +1.77) rather than
collapsing into the same noise Magehunter's rarer 5.8%-kill case did.

**One real caveat worth flagging directly, not just a simulator
footnote: none of the current default Level 1 roster uses Kiting.**
MIXED_ROSTER's four archetypes (Hedge Knight, Marsh Archer, Skulking
Footpad, Fen Warden) all either close distance or hold position -
none of them ever retreat from melee. Against the actual default
encounter mix a table is likely to run, Parting Shot's trigger
condition may simply never come up at all, landing it at the ~0 floor
in practice rather than anywhere near the +7.98 this pass measured -
that number describes Parting Shot's ceiling against a
disengage-happy enemy (a skirmisher, a hit-and-run archer, anything
actually built to kite), not its typical case with the roster as it
stands today. Worth the designer's own call on whether that's fine
(a situational Technique that rewards facing the right enemy type,
same shape as Magehunter rewarding facing casters) or whether the
roster should grow a real Kiting archetype for Techniques like this
one to actually matter against.

**Verdict: built correctly the first time, thanks to the AP-timing and
Encounter-tag lessons Magehunter's two corrections already paid for.**
No Cost/Effects change. The main open question isn't the Technique's
own math - it's whether the current enemy roster gives it anything to
trigger against at all.

### Follow-up: a real Kiting archetype (Bog Skirmisher), and Parting Shot on Hilde specifically

Picked up directly from the open question above - answered it by
adding a real Kiting archetype and testing Parting Shot on the PC
who'd actually want it.

**Bog Skirmisher** (new `sample_enemies.csv` row, `Archetype=Mixed-
Style`, `Roster=FALSE`): Level 1, 1 Slot, Ranged Weapon (Physical -
distinct from Fen Warden's Melee Spell and Bog Caster's Ranged Spell,
so the mix reads as three genuinely different threats, not two spell
casters and a third), `BattleTactic=Kiting`, `FightingStyle=Aimed
Shot` (not Guarded - Kiting always spends its one move action
retreating, so Guarded's own stand-still Bad Luck bonus would never
actually trigger on a unit that always moves; pairing Kiting with
Guarded would waste half the Fighting Style), `AttackTier=Primary`,
`DodgeTier=Secondary`/rest Poor, `HealthBonus=0` (not the other five's
+2 - a deliberate identity choice: this archetype's survivability is
supposed to come from staying out of reach, not raw Health, so it
should die fast once actually caught), Abilities `Strike
(Vulnerable);Powerful Weapon`. Built with `enemy_builder_pcstyle.py`,
same construction as its siblings. **Not calibrated to the same rigor
as the other four** - a quick 4x-clone check against the real drafted
party (Hilde/Browndog/Carrick/Sable, `movement=True`) landed at
win=100%, ~5.0 rounds, ~86% party Health on a win, well short of the
other four's ~72% target - Kiting alone doesn't hold up to a focused
melee-heavy party in this simulator's bounded 20×20 arena (it gets
cornered and caught fast, then dies quickly with `HealthBonus=0`), so
a lone Kiter reads as considerably weaker than its stand-and-fight
siblings at the same nominal Level. Good enough to give Parting Shot
something real to interact with; not folded into the default
`MIXED_ROSTER` mix, and would want a fuller retune pass first if it
ever should be.

**`target_kiter`** (`tactics.py`, registered as "Kite Hunter") - a new
PC-side `TARGETING` entry, the second after Hanforth's "Straggler
Hunter": prefers any living enemy whose own `battle_tactic` is
"Kiting" over anything else, closest among those if more than one.
Built so a melee PC who wants to punish a disengaging enemy actually
goes after it, instead of falling back to plain closest/focus-wounded
and maybe never ending up adjacent to the one target Parting Shot
cares about.

**Tested on Hilde specifically** (2H Heavy Melee - a close-range
weapon, Parting Shot's own requirement - Body-primary duelist, real
drafted-party member), in the real drafted party
(Hilde/Browndog/Carrick/Sable) against the full 4-archetype mix plus
two Bog Skirmishers (`['Hedge Knight', 'Marsh Archer', 'Skulking
Footpad', 'Fen Warden', 'Bog Skirmisher', 'Bog Skirmisher']` - a fair
~55% unsaturated matchup, `movement=True`, 4000 trials):

| Setup | Win% | Δ | Autoswing control Δ | Value |
|---|---|---|---|---|
| Baseline (no Parting Shot) | 54.73 | - | - | - |
| Parting Shot, default targeting | 61.25 | +6.53 | - | - |
| Parting Shot + Kite Hunter targeting | 61.35 | +6.62 | +9.08 | 4.02 |

**Value ≈ 4.02** - close to the `3 × Level` Technique-value anchor,
and a real, well-powered aggregate reading this time (unlike Magehunter's
own moment-diluted-into-noise problem) - because Parting Shot's
per-use value here is both high AND frequent enough not to get lost
in a ~10-round fight (see the moment-level numbers below).

**Does "Kite Hunter" targeting actually help?** Checked directly
(3000 trials, trace-scanning for the `(Parting Shot)` event):

- Default targeting: fires in **73.7%** of fights, 62.8% hit rate,
  3.139 avg net damage/use, **38.0% outright-kill rate**.
- Kite Hunter targeting: fires in **81.3%** of fights (+7.6 points -
  a real, if modest, improvement in trigger reliability), 62.7% hit
  rate, 3.136 avg net damage/use, **33.5% kill rate**.

Kite Hunter targeting does what it says - more fights end with Hilde
actually adjacent to a Bog Skirmisher when it tries to retreat - but
the overall win-rate delta barely moves (+6.53 → +6.62), and the
per-use kill rate is slightly *lower* despite firing more often. The
likely reason: chasing the Kiter specifically sometimes means engaging
a still-full-Health Bog Skirmisher before the rest of the party has
softened it up, trading some of `target_focus_wounded`'s own
focus-fire efficiency for a more reliable (but not necessarily
better-timed) trigger. Both average net damage per use (~3.14) come in
well above this matchup's own party-wide dpa (1.392, more than double)
- Parting Shot always targets the softest defense in the mix by
design (Bog Skirmisher's Poor/Secondary tiers), so a triggered use
reads as a much better-than-average attack regardless of which
targeting rule got Hilde there.

**Verdict: Parting Shot is a real, on-budget pick once the roster
actually has something for it to punish** - Value ≈ 4.02 against a
mix that includes even just two Kiting enemies alongside the normal
four, a fair, well-powered, non-noisy reading. Kite Hunter targeting
is a genuine, if modest, improvement to trigger reliability (+7.6
points fire rate) rather than a large swing in outcome - worth having
as an option for a player who's specifically built around punishing
disengage (Hilde's own concept fits it well), not a required pairing.
The open question from the base Parting Shot section still stands for
whoever's *not* running Kite Hunter or facing a Bog-Skirmisher-style
threat: against the actual default `MIXED_ROSTER` (still 0 Kiting
archetypes), Parting Shot remains at its ~0 floor.

## Blinkstep (T077) — free pre-attack movement, measured value below its own anchor, but the simulator can only see one of its uses

T077 Blinkstep (Level 2, Martial + Encounter, 0 AP): "Shift up to [half
your Acrobatics Skill Total] meters." glossary.md's `[Shift]`: ordinary
movement, except nobody may take an Interrupt action against it and it
ignores Difficult Terrain - neither of those two exceptions is
modeled in this simulator (no enemy Interrupt exists to dodge, no
terrain system exists at all), so what's measurable here is narrower
than the Technique's real scope - flagged up front, not as an
afterthought, since it matters for reading the number below.

**A real field was missing to model this at all**: no PC dict exposed
raw Acrobatics Skill Total anywhere - only `dodge` (`8 +` it, *after*
Armor's own Dodge modifier folds in), which isn't the same number for
anyone not in Unarmored/Light Armor. Hilde specifically wears Medium
Armor (-1 Dodge) - reading Shift distance off `dodge - 8` would have
quietly undercounted her own Acrobatics by 1 meter of Shift. Added
`acrobatics_skill_total` to `party.py`'s own `_pc_dict`, captured
before the Armor modifier applies, alongside the existing `dodge`/
`parry`/etc. fields.

**Built** (`combat_sim.py`, `pc['blinkstep']` synthetic test field,
once-per-encounter charge): applied *before* `spend_movement_ap`, not
as a rescue after it - `spend_movement_ap` already spends up to all 4
AP closing any reachable gap on its own (so it usually succeeds
regardless of Blinkstep), meaning the real value here isn't "you'd
have failed to reach otherwise" but "you get there using less AP, or
none at all, leaving more for an attack this same turn" - the
Technique's own real value proposition. Only spent when there's an
actual gap left to close (a player wouldn't burn a once-per-encounter
charge for nothing), `// 2` per rulebook.md's own "round fractions
down" rule, logged as its own trace event separate from any
AP-funded movement that follows so `spaces` on each event reflects
only that phase's own distance.

**Tested on Hilde** (Acrobatics Skill Total 4 → Shift 2m; her real
Prereq is Acrobatics 3, raw skill points, which her actual build
doesn't meet - same "test the mechanic regardless of whether this
PC's own canonical build qualifies" convention as Magehunter/Parting
Shot's earlier passes), real drafted party, `movement=True`:

| Matchup | Baseline win% | Blinkstep win% | Δ | Autoswing control Δ | Value |
|---|---|---|---|---|---|
| Default Lvl1 mix (saturated ~99%) | 99.23 | 99.52 | +0.28 | +0.17 | 9.35 (untrustworthy - saturated) |
| 4-archetype + Hedge Knight + Marsh Archer (unsaturated ~49%) | 48.60 | 53.10 | +4.50 | +8.68 | 2.85 |
| 4-archetype + Hedge Knight (~88%, noisier) | 87.58 | 90.12 | +2.53 | +3.43 | 4.06 |

The clean ~49% matchup is the one to trust; the saturated one is
noise (same "often-saturated Level 1×4" trap the README already
flags), the ~88% one sits in between the other two and shouldn't be
weighted equally against the clean reading. Decomposed on the clean
matchup (3000 trials): total party attacks/fight barely moves
(48.52 → 48.81) but total damage/fight rises more (63.61 → 65.98) -
consistent with "occasionally buys a 2nd attack a turn earlier than
it would've otherwise landed" rather than a large volume change.

**Verdict: measured Value ≈ 2.85-4.06, below the `3 × Level` = 6
anchor for a Level 2 Technique - but read this as a floor, not a
final number.** Unlike Magehunter's two real bugs (a modeling error
each time, fully explaining the wrong numbers), there's no known
error here to fix - the mechanic does what it says, freeing AP for an
earlier attack when there's a gap to close. What's missing is
everything this simulator was never going to be able to measure:
Shift's own Interrupt-immunity (dodging a Parting-Shot-style punish -
no enemy in this catalog has one yet, so there's nothing to test
against), ignoring Difficult Terrain (no terrain system exists at
all), and every purely positional use (avoiding a flank, escaping a
bad spot, repositioning while doing something else with your AP) that
doesn't reduce to "closed the gap for an attack." Same category of
gap ENEMY_ENCOUNTER_DESIGN.md's own Ability catalog already
acknowledges for Sturdy/Shadow Jaunt/Retribution Aura - positional
effects this project's model just can't fully price. No Cost/Effects
change - the measured shortfall isn't confident enough to act on
given how much of the Technique's real value this pass couldn't see.

## Perfect Strike (T078) — already implemented (quietly active this whole session), now actually priced

T078 Perfect Strike (Level 2, Martial, "0 AP - Interrupt (you declare
a weapon attack)", Cost "Discard a card"): "You have Good Luck on the
weapon attack, then choose one: have Good Luck a second time on the
attack; or add the discarded card to the attack's suit pool." Unlike
every other Technique this Martial-cluster pass has built from
scratch, this one already had a working `tactics.perfect_strike_bonus`
implementation - part of the original Card Techniques infrastructure,
not something this pass added - but it had never actually been priced
against a control. Carrick and Sable (both real drafted-party members)
have "Perfect Strike" in their own canonical `Card Techniques` column,
so it's been quietly firing in *every* drafted-party test this whole
session (Parting Shot, Blinkstep, ...) without a dedicated check of
its own.

**Implementation matches the Effects text**, modeling the "Good Luck a
second time" branch specifically (not the suit-pool alternative, which
this sim can't represent - same "pick the branch this simulator can
actually model" convention as every other Choice-shaped Effect this
project has hit): `+2` Good Luck stacks on one attack (flip 3, take
highest), consuming one `card_uses_left` charge
(`hand_size // 3` - Carrick's own Cunning 2 + Mind 2 gives 2 uses),
shared with Second Wind's same budget.

**A/B tested on Carrick** (4x-clone, `make_party_of` - the established
pattern for isolating one PC build's own attack profile) against a
clean ~51% unsaturated matchup (`['Hedge Knight', 'Marsh Archer',
'Skulking Footpad', 'Fen Warden', 'Hedge Knight']`, `movement=True`,
6000 trials), Autoswing-`bonus_attack_control` applied to all 4 PCs
in the control run (since all 4 clones share Carrick's own Perfect
Strike):

| Setup | Win% | Δ |
|---|---|---|
| No Perfect Strike (stripped) | 26.47 | - |
| Perfect Strike (Carrick's real build) | 50.30 | +23.83 |
| Autoswing control (all 4 PCs) | 49.37 | +22.90 |

A genuinely large swing either way - Perfect Strike alone very nearly
doubles this matchup's win rate. Converting through the ratio (both
deltas reflect all 4 PCs' worth of effect, so the 4s cancel):
`Value ≈ (23.83 / 22.90) × 5.5 ≈ 5.72` per PC for the whole fight's
worth of Perfect Strike (Carrick's 2 charges).

**But this number is inflated, and there's an already-Locked way to
check it directly.** Perfect Strike's base effect - "Good Luck, then
Good Luck a second time" - is exactly the already-priced "Good Luck
(stacked, flip 3 take highest)" rate from the Thrumming Focus pass:
**3.6 Value**, not a fresh derivation. Its Cost ("Discard a card") is
also already priced: **Card (drawn/hand) = 2.7**, the same rate this
project already treats a card-discard activation cost as a real,
netted charge against (see the Bloodfire Signet Ring's own "Value =
6L − 2.7" derivation). **Net Value per use = 3.6 − 2.7 = 0.9** - a
small, positive per-use value, ×2 uses for Carrick specifically
(`hand_size // 3`) ≈ **1.8 total per-fight Value**, well below the raw
5.72 the aggregate win-rate delta suggested.

**Why the gap**: this simulator's `card_uses_left` is an isolated
counter, not a real hand - spending a charge on Perfect Strike doesn't
reduce anything else a card could have paid for (Gambling, another
Card Technique, a future turn's own flexibility). A real player's
discard is a genuine opportunity cost across their whole hand; this
sim's aggregate win-rate delta can't see that cost at all, so it
measures Perfect Strike as if the discard were free - the same
structural blind spot Blinkstep's own section just flagged for
position, now showing up for cards instead. **The hand-derived 0.9/use
figure (built from two already-Locked/Pencil rates that already
account for the discard cost properly) is the one to trust here, not
the raw simulator delta** - the inverse of most of this pass's other
findings, where the simulator caught something hand-math missed;
here hand-math catches something the simulator structurally can't.

**Verdict: Perfect Strike is a small, positive, on-target Technique
(≈0.9 Value/use, ≈1.8/fight for a typical Cunning/Mind budget like
Carrick's) - no Cost/Effects change.** Standing methodological note
for whenever Second Wind/Bottomless Bottles/Warmage's Reserves (the
other three Card Techniques sharing this same `card_uses_left`
machinery) get their own dedicated check: expect the same inflation
if priced by aggregate win-rate delta alone - net out Card (2.7)
against whatever the simulator measures, the same way this pass did,
rather than trusting the raw delta.

## Cloak and Dagger (T079) — corrected twice: a rules bug, then an arithmetic slip, before landing on a real, situational Technique

T079 Cloak and Dagger (Level 3, Martial, "0 AP - Interrupt (you declare
a weapon attack with a close-range weapon that isn't Heavy or
two-handed)", Cost "Discard a card"): "Make a Stealth attack against
the Vigilant Defense of a target of the weapon attack (Good Luck if
you discarded a Spade). If it hits, that target is unaware of the
attack." rulebook.md's own `[Unaware]` rule has TWO real effects: the
target "cannot apply their Parry or Dodge Defense" AND "that attack
ignores the target's Shallow Health and instead causes them to only
lose Deep Health." **Per the designer's own call**, only the first
half is modeled here - the Deep-Health half would need a real
two-pool Health system across the whole simulator, not just this one
Technique, so it's explicitly flagged as unmeasured rather than
approximated. Every number below is still a floor on the Technique's
real value for that reason.

**First pass got the rule itself wrong.** "Cannot apply their Parry
or Dodge Defense" was built as a full auto-hit - but rulebook.md's own
base attack rule is explicit (line 484): "The target may choose not
(or be unable) to apply any Defenses against an attack, in which case
it is considered to be **8**." Not a guaranteed success - a real
(usually much lower) Defense the attack still rolls against.

**Second pass got the arithmetic wrong on top of that.** Comparing the
simulator's own raw win-rate-delta reading (≈3.9 Value/charge) against
Autoswing (5.5), the write-up "credited back" the Card cost (2.7) by
*adding* it - `3.9 + 2.7 = 6.6 > 5.5, overpowered`. Backwards: the raw
3.9 was already a gross figure (the simulator's `card_uses_left` is an
isolated counter, nothing else gets worse from spending it, so no cost
was ever subtracted), and the fair comparison nets the cost by
*subtracting* it, giving ≈1.2 - below Autoswing, not above it. The
designer's own request to just crunch the math directly, rather than
trust another simulator read, is what surfaced the first error.

**The actual hand math, using the same EV-maximizing-Gambling logic
already established for `pc_gamble_count`:** the target's real
Dodge/Parry Defense in the roster ranges 12-14; Unaware routes it to a
flat 8 instead. For Hanforth (Skill Total 6, Damage 5, Stealth Skill
Total 3, vs PhysRes 3) against the roster's real Vigilant Defense (12,
uniform across all four base archetypes):

- Stealth check odds: Good Luck (flip 2, take best) vs threshold 9 →
  **q = 0.621**.
- EV-maximizing attack, normal Defense: 12→1.385 (n=1), 13→1.154
  (n=1), 14→0.923 (n=0).
- EV-maximizing attack, Unaware (Defense 8): **2.462** (n=2) - fixed,
  doesn't depend on the normal Defense.
- Net Value per *attempt* = `q × (unaware_ev − normal_ev) × 4 −
  2.7` (Card cost, THE TABEL's own established rate):

| Target Defense | Expected net Value per attempt |
|---|---|
| 12 | **−0.02** (not worth attempting) |
| 13 | **+0.55** |
| 14 | **+1.12** |

A situational Technique by design, not a flat bonus - worth roughly
Perfect Strike's own tier (0.9/use) against the roster's toughest
targets, and correctly worth nothing (or slightly negative) against
anything easier. This is the number to trust, not a fresh simulator
read - same reasoning as Perfect Strike's own write-up: the aggregate
win-rate delta doesn't reliably reconstruct a value this conditional
on which specific target a PC happens to face turn to turn.

**Rebuilt to match, in three pieces** (`combat_sim.py`):
1. `defense = 8 if cloak_dagger_hit else enemy_defense_for_pc_attack(...)`
   - a real (if soft) roll, not an override to `hit = True`.
2. `pc_gamble_count` gained a `defense_override` param, so Gambling
   re-optimizes against the Defense-8 floor once Unaware lands - more
   headroom before missing means a rational player gambles harder.
   `_gamble_search` factors the shared EV search out of
   `pc_gamble_count` so both it and the new check below (3) use one
   search, not two that could drift apart.
3. **The PC now only attempts Cloak and Dagger when it's actually
   worth the card** - a new gate computes the exact expression above
   (`q × (unaware_ev − normal_ev) × 4 − T.CARD_VALUE`, `T.CARD_VALUE`
   the same established 2.7) before spending a charge, using
   `_p_flip_at_least` (the same flip-2-take-best formula this
   project's Good-Luck-stacking math already established) for `q`.
   Without this the original (Defense-8-corrected but still greedy)
   version burned charges on already-easy targets for negative
   expected value - a real, separate bug from the auto-hit mistake,
   not just a design nicety.

**Directly validated against the hand math**: instrumented the gate's
live decisions against Hanforth's real stats mid-fight - it accepts
*exactly* Defense 13-14 and rejects Defense ≤12, matching the
sensitivity table above to the number. The code now implements the
same EV-maximizing logic worked out by hand, not an approximation of
it.

**Verdict: Cloak and Dagger is not overpowered - the "auto-hit,
overtuned" read was wrong twice over, first on the rule, then on the
arithmetic.** Net Value per use lands at ≈0.55-1.12 against the
roster's toughest targets (in line with Perfect Strike's own tier for
a Technique one Level higher), and the Technique correctly isn't worth
using at all against an easy target - exactly the shape a "cracks
tough marks" Rogue tool should have, not a flat bonus. No Cost/Effects
change. Standing lesson alongside Perfect Strike's own: for a Card
Technique specifically, the aggregate win-rate delta is the wrong
primary instrument (the simulator can't see the card's own opportunity
cost, and here also can't cleanly reconstruct a value this
target-dependent) - hand-derive from already-Locked/Pencil rates first,
treat the simulator read as a rough cross-check, not the other way
around.

## Bear School - Boulder Toss (T081) — hand math only, no simulator changes, framing decides the verdict entirely

T081 Bear School - Boulder Toss (Level 2, Martial + Encounter, "0 AP -
Interrupt (you hit with an attack to grapple a creature)", Condition
"Your hands are empty"): "End the grapple and throw the target up to
[half your Might Skill Total] meters in a straight line. If thrown
into a sturdy object, the target strikes it (3 + [your Body] Physical
damage to both). If thrown through a creature's space, make a Might
attack against that creature's Dodge; if it hits they are struck for
the same damage." Almost the entire payoff depends on battlefield
positioning (an obstacle, a second creature in the throw's line) that
this simulator has no representation of at all - no terrain system, no
line-of-throw resolution against arbitrary enemy positions. Building
that properly would be a real project of its own (real obstacle
density plus multi-target line resolution), well beyond this pass's
scope, so **this Technique is priced by hand only - no simulator
changes, no `combat_sim.py` edits.** The designer's own call, given
how position-dependent the effect is.

**The one clean rules fact, no assumption needed**: Grapple (rulebook.
md's own Combat Maneuver) is "Make an Unarmed weapon attack against
your target's Dodge or Parry Defense" - the *exact same roll* as a
normal Unarmed attack against the same target (same Skill, same
Defense-choice rule), and it deals **no damage of its own** - a hit
just establishes the grapple, nothing else. So the entire question is
a pure payload comparison at identical hit odds: is "end the grapple
and throw" worth more than the guaranteed weapon damage you gave up by
not just attacking? No AP/card cost to net out either - Boulder Toss
itself is 0 AP, and the Grapple attempt already costs the same 2 AP a
normal attack would, so this is a straight opportunity-cost comparison
between two uses of the same attack action, not an activation-cost
question the way Perfect Strike/Cloak and Dagger were.

**First framing: attempt it opportunistically, hoping a good throw
target exists.** Worked example (Body 3, Brawl 3, Might 3, Agility 2,
Cunning 1 - meets both Prereqs, Brawl 3 and Might 2, with headroom):
Unarmed Skill Total 7, Damage 5; Might Skill Total 6, Boulder Toss
damage 6 (net 3 after PhysRes 3). Assumed odds (stated, not a rules
fact - a battlefield-density guess): P(a usable obstacle happens to be
in throw range) 35%, P(a second creature happens to be in the exact
throw line) 15%.

| Target Defense | Normal attack EV | Boulder Toss EV | Delta |
|---|---|---|---|
| 12 | 1.615 | 0.919 | **-0.70** |
| 13 | 1.385 | 0.817 | **-0.57** |
| 14 | 1.154 | 0.714 | **-0.44** |

Negative across the whole roster's Defense range, and stays negative
even at a generous 50% obstacle assumption (only -0.10 at Defense 14)
- doesn't cross into positive territory until obstacle odds climb well
past what a "maybe there's something nearby" read should assume.
Structurally this makes sense: the raw damage bump (+1 over a normal
hit, 6 vs. 5) is real but small, stacked behind a SECOND layer of risk
(the obstacle/bystander has to actually be there) on top of the
grapple itself landing - two dice to roll instead of one, for a small
bonus if both come up.

**Second framing, per the designer's own correction: a player who sets
this up deliberately** - maneuvers so there's a wall (or equivalent
obstacle) roughly behind the target *before* ever attempting the
Grapple, rather than grappling first and hoping. This makes the
"worst case" (a wall strike) a near-guarantee once the grapple lands,
not a battlefield-density coin flip - the only real remaining
uncertainty is whether a second enemy *also* happens to be in the
throw's exact line before the wall (upside on top of the guaranteed
floor, not something even a deliberate player fully controls).

| Target Defense | Normal attack EV | Boulder Toss EV (guaranteed wall + 25% bystander upside) | Delta | Value |
|---|---|---|---|---|
| 12 | 1.615 | 2.396 | **+0.78** | **+3.12** |
| 13 | 1.385 | 2.130 | **+0.75** | **+2.98** |
| 14 | 1.154 | 1.864 | **+0.71** | **+2.84** |

Solidly positive across the whole Defense range (holds across a
15-35% bystander-odds spread, never crossing back to negative) - beats
a normal attack by 50-80% in expected damage, since the floor is now a
guaranteed hit (net 3) instead of a coin flip on whether *anything*
connects at all. Converted to Value at the guaranteed rate (4/point,
since the delta is already probability-weighted through both the
grapple-hit chance and the bystander-hit chance): **≈2.8-3.1 Value
from damage alone**, roughly half the `3 × Level` = 6 anchor for a
Level 2 Technique - and that's still *before* crediting the free 3m
forced repositioning on top (denying a target's own positioning,
potential hazard synergy, the tempo cost of needing to close distance
back in), which is real, additive value this project's damage-based
framework still has no way to price (same category as Blinkstep's
non-attack Shift uses and Cloak and Dagger's Deep-Health half).

**Verdict: on-budget, likely comfortably so once the reposition value
is accounted for - no Cost/Effects change.** The two framings above
aren't really in tension - they're the same Technique played two
different ways, and the gap between them (-0.44 to +0.78 delta,
depending entirely on whether the player set up the throw first) is
itself the interesting finding: Boulder Toss is a genuine skill-
expression Technique, not a flat bonus - a player who treats Grapple
as "attack, then hope" gets a real, measurable worse deal than just
attacking normally, while one who plays it as "maneuver first, then
grapple into a guaranteed payoff" comes out clearly ahead even before
the free movement is counted. That's a coherent design shape for a
"grab and throw" tool built around battlefield awareness, not
something to flatten into a single number.

## Demon School - Plague Fist (T083) — hand math against THE TABEL's own Vulnerable/Necrotic weights, plus a real independent bug caught along the way

T083 Plague Fist (Level 2, Martial + Discipline + Encounter, "2 AP",
Prereqs "Brawl 3, Meditation 2"): "Make an Unarmed weapon attack which
deals its damage as Shadow. If the attack hits, before damage is dealt,
the target gains [half your Meditation Skill Total] + [Spades] stacks
of Necrotic, then [half your Meditation Skill Total] + [Diamonds]
stacks of Vulnerable." Per the designer's steer, this one's priced by
hand against THE TABEL's own already-Pencil'd Vulnerable/Necrotic
weights - no simulator mechanic built, no `combat_sim.py` changes for
Plague Fist itself (the "run the sim" treatment is for weird/messy
cases; this one reduces cleanly to existing per-stack rates).

**One real bug found first, and fixed independently of Plague Fist's
own pricing.** `enemy_defense_for_pc_attack`'s Vigilant branch was
returning `target['vigilant']` with no Vulnerable subtraction at all -
glossary.md is explicit that Vulnerable is "-1 penalty to Vital,
Mental, **and Vigilant** Defenses" per stack, and `pc_defense_for`
already applied it to the enemy-attacks-PC direction's Bodily/Mental
cases, but the reverse direction's Vigilant case was missing entirely.
Harmless until now - nothing granted an enemy Vulnerable before Plague
Fist - but a real, pre-existing gap, not something new introduced here.
Fixed (now reads `target['vigilant'] - vulnerable`) and verified via a
clean `import combat_sim`; committed alongside this write-up since it's
correct regardless of how Plague Fist itself ends up priced, and
directly relevant to two Martial siblings in this same cluster (Feint,
Cloak and Dagger) that also target Vigilant.

**The clean rules facts**: Unarmed's own attack roll and Defense choice
don't change - Plague Fist is the same to-hit roll as a normal Unarmed
attack, just with its damage type swapped to Shadow and two status
effects tacked on "if the attack hits, before damage is dealt." Same
2 AP an Unarmed attack already costs, so like Boulder Toss this is a
straight opportunity-cost question: what does Plague Fist buy you over
just attacking, at identical hit odds, with no separate AP/card cost to
net out.

**Damage-type swap (Shadow vs. Physical)**: the roster's enemies run
`physres=3` (Light Armor's own Physical Resist bonus) but `elemres=2`
(bare Essence, no armor contribution) - a real, unconditional +1 net
damage per hit just from the type swap, gated by the same attack roll
as a plain Unarmed hit (no extra roll needed). Priced the same way
Boulder Toss's own delta was: compute both EVs (already probability-
weighted through the shared hit chance), take the delta, convert at the
guaranteed 4/point rate.

**Vulnerable/Necrotic stacks**: worked-example build (Body 3, Agility
2, Cunning 1, Mind 1, Essence 3, Brawl 3, Meditation 3 - meets both
Prereqs with some headroom on Meditation, same "not bare minimum"
convention as Boulder Toss's own example): Unarmed Skill Total 7
(Agility 2 + Brawl 3 + weapon's own +2 accuracy), Damage 5, Meditation
Skill Total 6 (Essence 3 + Meditation 3), so half-Meditation-ST = 3.
Suit clauses use this project's own established 0.25 expected-value
convention (`balance_weights_notes.md`'s own "assumed 0.25 expected
suit bonus" - a 1-in-4 chance per suit), so expected stacks = 3.25 for
both Necrotic and Vulnerable. Vulnerable's own value is priced off THE
TABEL's already-Locked lump-application curve (Value(3)=6, Value(4)=10
- see "Vulnerable = 1/stack base..." above), weighted by the 75%/25%
split between landing exactly 3 vs. 4 stacks: `0.75×6 + 0.25×10 = 7.0`
per landed hit, then multiplied by the attack's own hit chance (same
roll delivers both the damage and the stacks, so no separate discount
needed beyond that one P(hit)).

| Target Defense | P(hit) | Damage-swap Value | Vulnerable EV | Core Value (damage + Vulnerable) | Necrotic ceiling (situational) |
|---|---|---|---|---|---|
| 12 | 0.692 | 2.77 | 4.85 | **7.62** | 6.75 |
| 13 | 0.615 | 2.46 | 4.31 | **6.77** | 6.00 |
| 14 | 0.538 | 2.15 | 3.77 | **5.92** | 5.25 |

Against the `3 × Level` = 6 anchor for a Level 2 Encounter Technique,
Core Value alone already lands at roughly 100-127% of budget across the
roster's real Defense range - **before** Necrotic is counted at all.
At the Prereq-minimum build instead (Meditation Skill Total 4, half = 2,
expected stacks 2.25, Vulnerable EV off `0.75×3 + 0.25×6 = 3.75`/hit),
Core Value drops to 4.17-5.37 - back in the normal on-budget range. So
like Boulder Toss, Plague Fist's real value is build-dependent, but for
a different reason: not a framing choice, just how much Meditation the
character actually invested beyond the bare Prereq.

**Necrotic's own honest treatment**: per THE TABEL's already-established
convention (see "Necrotic = 3/stack..." above), 3/stack is priced for
when it actually resolves (blocks a Protected stack or a self-heal),
not discounted again for whether that trigger ever comes up - that
situational discount belongs in the encounter design, not the per-stack
rate. Against this project's own tested roster, that's **effectively
zero** - no enemy in the simulator ever heals or carries Protected
(same "zero measurable combat effect" finding this project already
reached for Necrotic generally), so the 5.25-6.75 ceiling in the table
above is real only against a healer/Protected-granting enemy archetype,
which the roster doesn't currently field. Flagged, not counted toward
the Core Value verdict.

**One more unpriced upside, same category as Boulder Toss's reposition
value or Cloak and Dagger's Deep-Health half**: Vulnerable's -1 to
Vigilant stacks with any ally also attacking Vigilant that fight (Feint,
Cloak and Dagger - both Martial siblings in this same cluster), and
THE TABEL's own per-stack Vulnerable pricing already prices the
Defense-drop in isolation, not this kind of party-level compounding.
Real value, not captured in the Core Value number above.

**Verdict: reads hot, not "massively over-grants."** Core Value alone
(2.77-4.85 range depending on Defense, before Necrotic or the Vigilant-
synergy upside) sits at roughly 100-130% of the Level 2 budget for a
headroom build, and comfortably on-budget for a bare-minimum-Prereq one
- a real but modest overshoot, the same shape as Boulder Toss's
"positive but not runaway" reading rather than Spellblade's flagged
"massively over-grants" territory. No Cost/Effects change recommended;
worth a light trim (dropping the Shadow-type swap, or capping the
Necrotic/Vulnerable formula at `[half your Meditation Skill Total]`
alone with no suit bonus) only if a future pass wants to pull it fully
back to the anchor, not urgent on its own.

## Snake School - Heelbiter, Chainbreaker, Turn the Tables (T088/T089/T092) — hand math per the designer's steer, no new simulator mechanics built for any of the three

Per the designer's own call, these three get estimated against THE
TABEL's existing weights rather than full `combat_sim.py` builds -
that treatment is for weird/messy cases specifically, and two of these
three reduce cleanly to a comparison against work already done this
session (Parting Shot) or a short exact probability calculation (not a
stochastic sim) rather than needing new mechanics wired in.

### Heelbiter (T088) — same situational shape as Parting Shot, same open roster question, not a separate finding

0 AP Interrupt, Level 2, "a creature within range of your Unarmed
weapon attempts to move away or be Pushed away from you" -> "Make an
Unarmed weapon attack against that creature. If it hits, [their]
movement... is Countered." Same trigger family as Parting Shot (T076,
already priced this session) - an off-turn attack that fires when a
target tries to disengage - just Unarmed-only (narrower weapon
requirement) but broader in what triggers it (any move-away attempt,
not just a scripted Kiting retreat, plus "Pushed away," which - per
Parting Shot's own write-up - isn't modeled in this simulator at all,
since no Push ability exists here).

Grants a free Unarmed attack when it fires (same Autoswing anchor,
5.5, Parting Shot's own attack-value credit used), **plus** a stronger
payload than Parting Shot's plain damage swap: a hit fully Counters
the movement, not just deals damage - full denial rather than a
numeric penalty, so it doesn't reduce to an existing per-point rate the
way Slowed/Crippled do. Treated the same way Boulder Toss's reposition
value was: real, additive value this project's damage-based framework
has no way to price directly, not folded into a single number.

Parting Shot's own already-established finding transfers directly,
not a new discovery worth re-simulating: the current default roster
(Hedge Knight/Marsh Archer/Skulking Footpad/Fen Warden) never retreats
from melee, so both Techniques fire at the same ~0 floor against it;
the ceiling is against a disengage-prone target (a Kiter, or anything
fleeing at low Health), the same situational shape Parting Shot already
measured at +7.98 Value against a dedicated Kiting matchup.

**Verdict: same situational read as Parting Shot, no Cost/Effects
change.** The open question is the roster's own Kiting/flee-behavior
coverage (already flagged once, not a second finding), not this
Technique's own math - if anything, Heelbiter's hard-denial payload
reads a bit stronger than Parting Shot's plain damage swap for the same
trigger family, which is fine on a Technique gated the same way.

### Chainbreaker (T089) — a genuine defense/redirect swap, priced by exact probability, not a stochastic sim

1 AP Interrupt, Level 2, "a weapon attack flip is made targeting only
you against your Parry Defense, before its effects are resolved" ->
"Make an Unarmed weapon attack flip; its result becomes X. Your Parry
Defense against the attack becomes X. If you Parry it, the attack is
instead made against the target you chose as though it had a flip
result of X, then resolved normally." Reads as: you flip your own
Unarmed attack (skill total + card = X), swap your real Parry Defense
for X for this one incoming attack, and if the attacker's roll fails
against X, the attack redirects onto a target you choose, using that
same X as its own flip result against their Defense. Both halves are
exact probabilities over two independent uniform 1-13 card flips, not
something that needs a stochastic combat run to answer.

Worked example (Unarmed Skill Total 7 both sides - representative PC
defender vs. representative Level 1-2 attacker, a representative static
Parry Defense of 13 as the baseline being replaced): baseline P(miss)
under the real static Defense = 1 - P(7+card_atk >= 13) = 38.46%.
Under Chainbreaker, P(you successfully Parry) = P(skill+card_atk <
skill+card_def) = P(card_atk < card_def) = **46.15%** (exact, computed
over all 169 card-flip pairs, not sampled) - a genuine **+7.69
percentage-point** improvement to your own miss chance, since X's own
card-flip variance gives you a real shot at a much higher effective
Defense than your static number on any given attack, at the cost of an
equal chance of rolling low and doing worse.

Two components, priced separately since they're genuinely different
kinds of value:
- **Defensive upside**: the +7.69pp miss-chance improvement, priced
  against a representative incoming net damage of 3 (roughly this
  session's own established party-wide dpa baseline), at the guaranteed
  4/point rate since the probability delta is already computed exactly:
  `0.0769 × 3 × 4 ≈ 0.92`.
- **Offensive redirect**: on the 46.15% success branch, the attack
  redirects using X - the exact same skill+card distribution as a
  normal Unarmed attack you'd make yourself - against the chosen
  target's Defense. That's Autoswing's own definition (a granted extra
  attack), so `0.4615 × 5.5 ≈ 2.54`.

Total Value ≈ 3.46, against a 1 AP cost (this project's own standing
1 AP = 2.75 Value rate, from the Push derivation's "1 AP(2.75) / a
standard move" - and a genuine cost, since `pc['ap_bank']`-style
reactive spending eats the same shared AP pool a PC's own turn draws
from, per Parting Shot's own note on this). **Net Value ≈ +0.71** -
modestly positive, the same small-but-real tier as Perfect Strike
(0.9/use), not a runaway, and this fires far more reliably than
Parting Shot/Heelbiter's disengage-specific gate since it triggers on
any incoming attack against Parry, not a specific enemy behavior.

**Verdict: on-budget, no Cost/Effects change.** A genuinely well-built
Technique mechanically - it doesn't just avoid damage, it converts a
successful defense into offense - and the math backs up that it's
priced close to where a Level 2, 1-AP reactive Technique should land.

**Superseded (Martial Schools pass).** These numbers were wrong in
three ways: the baseline Parry should have been the Brawl fighter's
own Unarmed Parry (`8 + Brawl + 1`), not 13; Chainbreaker's own flip
includes the Unarmed +2 Accuracy; and it's decided *after* seeing the
attacker's flip, with cards from hand allowed on it. The Technique has
since been redesigned and renamed. See "Snake School - Slithering
Hands" under the Martial Schools pass.

### Turn the Tables (T092) — revisited with a real worked example, on-budget-to-strong for a Brawl-specialist build

0 AP Interrupt, Level 3, "you successfully grapple a creature" ->
"You use the target as a shield until the grapple ends. You may Parry
with them as a Brawl weapon (Defense +0). If you successfully Parry an
attack with the target, the attack instead targets their Parry
Defense and is resolved accordingly." First pass left this unpriced -
its real value hinges on the grappled creature's own Parry Defense,
which swings by which specific enemy got grappled, and this project had
no representative baseline for it the way Chainbreaker's symmetric
skill-vs-skill flip did. Revisited per the designer's own suggested
next step: build the actual worked example instead of leaving it
qualitative.

**No existing named PC meets the Prereqs** (Brawl 4, Acrobatics 3 -
Browndog, the closest, is only Brawl 2). Worked-example build instead,
same "meets Prereqs, some headroom" convention as Boulder Toss/Plague
Fist: Body 3, Agility 3, Cunning 1, Mind 1, Essence 1, Brawl 4,
Acrobatics 3, Melee 0 - a full Brawl specialist. This build's own
normal best Defense is Dodge 14 (Acrobatics-based; Parry's only 11 with
no Melee investment). Turn the Tables' Brawl-based option comes out to
`8 + Brawl Skill Total (7) = 15` - **not just situational for this
build, a flat +1 to their actual best Defense** for as long as the
grapple holds, since Brawl beats both Melee and Acrobatics outright.
Attacker: a real Level 3 roster enemy, Ironbranch Warden (accuracy 8,
damage 7 Physical, `opp_def: Parry/Dodge`) - matches Turn the Tables'
own Level.

The mechanic reduces to one flip checked against two thresholds at
once (does it clear the PC's new Defense 15; if not, does that same
roll still clear the hostage's own Parry) - exact arithmetic over 13
card outcomes, not a convolution needing two independent flips the way
Chainbreaker did:

| Hostage's Parry Defense | Self-defense value (fewer hits taken) | Bonus hostage-damage value | Total Value/attack faced |
|---|---|---|---|
| Weak (Fen Warden, 12) | 1.23 | 3.69 | **4.92** |
| Mid (13) | 1.23 | 2.46 | **3.69** |
| Strong (Hedge Knight/Ironbranch Skirmisher, 14) | 1.23 | 1.23 | **2.46** |

Self-defense value is constant across all three (it only depends on the
PC's own Defense 14->15 swap, not the hostage) - the hostage-damage
component is what actually swings with target selection, same shape as
Boulder Toss's own "who's actually in throw range" uncertainty, just
now with real numbers bracketing it instead of a placeholder.

Against the Level 3 anchor (`3 × Level` = **9**), this clears budget
once the PC eats roughly **2-3 incoming attacks** during the grapple's
hold - a realistic count for a grapple that survives more than a turn
or two, not an extreme assumption. Scales down against a defensively
tough hostage (you want to grab something squishy) and up against a
weak one, same "who did you actually grab" skill-expression shape as
Boulder Toss's own framing split.

**This reading is specific to a Brawl-as-primary-Defense build.** A PC
who's also invested in Melee/Acrobatics gets much less from the Defense
swap itself (Turn the Tables only ever helps, never hurts, since it's
optional - but it stops being a genuine floor-raise once Brawl isn't
already their best stat) and falls back toward just the hostage-damage
upside alone. The Technique reads as a real specialist payoff, not a
flat bonus everyone gets equally - same shape as Boulder Toss and
Chainbreaker, a third Snake School Technique that rewards actually
building into what it asks for.

**Verdict: on-budget-to-strong for the build it's clearly meant for, no
Cost/Effects change.** Confirms the designer's own original gauge on
this one was accurate.

**Correction (Martial Schools pass): the verdict above was wrong, and
Turn the Tables is now Defense +1.** The worked example compared
against Dodge 14 (from Acrobatics) as the PC's best Defense. But Brawl
sets Dodge too (`8 + Brawl Skill Total` = 15), and the Unarmed weapon's
own Parry is `8 + 7 + 1` = **16**. The analysis also missed that
attackers get Good Luck against anyone who's grappling. Against the
real baseline, "Parry with them as a Brawl weapon (Defense +0)" is 1
*worse* than parrying with your own fists, so taking the option costs
Defense. All it adds is the redirect: about **+0.7 per incoming attack**
with a mid-Parry hostage (range −0.2 to +1.3), or 1.3-2.0 over a
grapple's 2-3 incoming attacks. The Target is 9 + 0.8 unarmored =
**9.8**, so that's 13-20%. At **Defense +1** the hostage parries exactly
as well as your fists, so there's no Defense cost, and the redirect
lands whenever the attack would have hit your Parry-16 but not the
hostage's: **3.12 per attack** against a Parry-13 hostage (3.79 at 12,
2.27 at 14). That's **6.3-9.4 over 2-3 attacks = 64-96%** at mid
hostage, more against a squishy one. Changed to Defense +1. +2 was
considered and rejected (about +6 per attack, far over).

## Spellblade (T100) — priced against every keyword rate this project has already derived, corrected three times, and rebalanced

T100 Spellblade (Level 2, Martial, "2 AP", Cost "Expend the use of a
Spell Encounter Technique; X is its Level", Prereqs "(Acrobatics,
Archery, or Melee) 3, (Sorcery or Theurgy) 3") started this pass with
the original Effects text: "Choose one option then make a weapon
attack. General options: range +[6×X] meters; Push [6×X]+[Spades]
meters; target gains [3×X]+[Clubs] Bleeding; you gain [3×X]+1+[Hearts]
Fire/Frost/Shadow Ward. Sorcery options: target Slowed [3×X]+[Spades];
Vulnerable [3×X]+[Diamonds]; Necrotic [3×X]+[Diamonds]. Theurgy
options: Shift [6×X]+[Clubs] meters; Protected [3×X]+1+[Spades]; target
Crippled [3×X]+[Clubs]." Ten options, pick one per use. Already flagged
in this project's history as unpriced (`RULES_DESIGN.md`) and, for Ward
specifically, "massively over-grants relative to the 5-stack realistic
ceiling" (this file's own Ward derivation) - checked all ten, not just
Ward, against every stacking-keyword rate already Locked/Pencil'd in
this file, by hand (no new `combat_sim.py` mechanic needed - ten
branching options with a suit-dependent, X-scaling formula each is
exactly the kind of thing quick exact arithmetic answers faster than a
stochastic build would).

**Design intent, from the designer directly, corrects the target this
pass was originally aimed at**: Spellblade isn't an Encounter Technique
itself - it's a flexibility tool that lets a caster redirect a Spell
Encounter Technique's own charge into a different effect. Each exchange
is meant to land "roughly on-rate with an encounter technique of that
level, plus a bit of a premium" for spending XP on Spellblade itself -
not the much larger `+4` to `+16` swings the first pass found. Landed
on a concrete target with the designer: **~+2 Net Value per option**
(assuming up to 3 uses in a fight, plus ~3 more credited to the sheer
flexibility of having ten options to pick from - the technique's own
overall worth, not a per-option target).

**First correction: Ward wasn't underpriced, it was mispriced.** The
original pass only counted Ward's flat Resist component (capped at
2.00 Fire) and missed the second, additive absorption component this
file's own Ward derivation already established (2.0/stack, the same
"typed Protected" mechanic, consumed on use rather than decaying).
Recounting both components, bounded by a realistic 3-5 hits/encounter
absorption ceiling (the same range Protected's own realization rate is
calibrated against): Ward's real Net Value reads roughly +0.5 to +4.4,
not the -4.00 "trap pick" the incomplete first count found - refined
further below once the elemental-choice question got raised. No
Effects change needed for Ward at all - both fixes were in the pricing,
not the Technique.

**Third correction, raised by the designer after the first two shipped:
the Resist component's own +2.00 Fire cap was being credited every
time, but Spellblade's Ward option is a per-use choice among Fire/
Frost/Shadow, not a fixed pick locked in at learn-time.** A real
player doesn't always get to apply Fire's own higher cap - the exact
element depends on what's actually attacking that fight. Re-priced
using this file's own established elemental-incidence split (an
encounter is elemental-relevant ~50% of the time; within that, Fire is
twice as likely as each other element, so Fire 40%/Frost 20%/
Brilliant 20%/Shadow 20% of the relevant half - Resist derivation,
above). Two different ways to apply that split were considered:
weighting Ward's own conditional value by which element you'd actually
get *when you pick it* (matching how every other Spellblade option is
priced - "is this the right call in the moment," not "how often is
this specifically the best of the ten choices"), versus discounting it
by the full population-wide incidence of an elemental fight ever
happening at all (the same treatment Necrotic already gets, since its
own trigger is genuinely uncertain even after being chosen). **Per the
designer: the first framing is correct** - Spellblade is built around
picking whichever of ten options fits the situation, so every option
gets priced as the best available pick for its moment, same standard
applied to Crippled/Protected/Vulnerable/etc. throughout this pass.

Reweighting the Resist component by which element you'd actually be
choosing (Fire 50% likely given a match, Frost/Shadow 25% each, since
Fire is 2x as common as either individually): `0.5×2.00 + 0.25×1.00 +
0.25×1.00 = 1.50`, not a flat 2.00. Combined with the same absorption
component as before: **Ward's corrected Net Value is +0.00 to +3.90**
(3-5 realistic absorbed stacks, 75-84% realization) - close to the
earlier estimate, just a touch lower now that it's not assuming Fire
specifically every time. Still no Effects change needed - reads
comfortably in the same tier as the rest of the rebalanced options.

**Second correction: coefficients need to be integers, no fractions.**
An exact-flat-premium search (useful for diagnosing the shape of the
problem) kept landing on fractional coefficients like `1.5×X`, which
the designer ruled out on sight - a spell-scaling formula should read
clean, even if that means individual options drift a bit at extreme X
rather than hold an exact line. Re-searched integers-only against the
~+2/option target:

| Option | Old formula | New formula | Net (X=1→5, spot-checked) |
|---|---|---|---|
| Range (General) | `[6×X]` | **`[7×X]`** | +0.85 → +1.70 → +2.55 |
| Push (General) | `[6×X]+[Spades]` | **`[7×X]+[Spades]`** | ~+0.9 → +1.84 → +2.7 |
| Shift (Theurgy) | `[6×X]+[Clubs]` | **`[7×X]+[Clubs]`** | same shape as Push (proxy rate) |
| Bleeding (General) | `[3×X]+[Clubs]` | unchanged | caps hard near +1.38 no matter the coefficient - already at its ceiling |
| Ward (General) | `[3×X]+1+[Hearts]` | unchanged | +0.00 to +3.90 once correctly priced (see above) |
| Slowed (Sorcery) | `[3×X]+[Spades]` | **`[2×X]+[Spades]`** | -0.46 → +1.28 → +1.24 → sags to -4.17 by X=5 (structural, see below) |
| Vulnerable (Sorcery) | `[3×X]+[Diamonds]` | **`[2×X]+[Diamonds]`** | -0.69 → +0.77 → +2.46 → +2.23 → -0.23 |
| Necrotic (Sorcery, situational) | `[3×X]+[Diamonds]` | **`[2×X]+[Diamonds]`** | +0.69 → +1.38 → +2.08 → +2.77 → +3.46 |
| Protected (Theurgy) | `[3×X]+1+[Spades]` | **`X+1+[Spades]`** | +2.40 → +1.80 → +1.20 → +0.60 → 0.00 |
| Crippled (Theurgy) | `[3×X]+[Clubs]` | **`X+1+[Clubs]`** | +0.46 → +0.46 → +1.15 → +1.85 → +2.54 |

**Crippled was the hard case, and the designer's own fix beat every
integer coefficient tried.** Crippled's stacking curve is the steepest
of the four capped keywords (convex through its early stacks, peaking
around 7), so any `k×X` coefficient either undershoots badly at low X
or overshoots hard once stacks approach the peak - `k=1` ran -1.62 to
-2.54 across X=1-3, `k=2` ran +0.46 to +11.42. The designer's own
suggestion, `X+1+[Clubs]` (additive, not multiplicative - the same
shape Protected already uses), sidesteps the problem entirely: it never
multiplies through the curve's steep early region the way a coefficient
does, landing a clean, gently-climbing +0.46 to +2.54 across the same
range with no conditional clause needed.

**Slowed still runs cold at high X, and that's an accepted, structural
gap, not a missed fix.** Its own keyword cap is only 4 stacks (17.6 max
value) - `[2×X]` already exceeds that by X=3, so more stacks at high X
buy nothing (they're wasted the same way Ward's excess stacks always
were). No coefficient or bonus-stack clause can fix this without either
raising Slowed's own established cap (out of scope here) or having
Spellblade's Slowed option grant something other than more Slowed
stacks. Left as the one option that's "out of line" at the high end,
per the designer's own call that not every option needs to hold the
line identically.

**Applied**: `scripts/techniques.csv`'s Spellblade row rewritten to the
table above, `python scripts/convert.py` regenerated `data/
techniques.json`, diff checked to confirm only Spellblade's own entry
changed.

**Verdict: rebalanced to a consistent, modest per-option premium,
matching the designer's own flexibility-tool framing rather than an
Encounter Technique's budget.** Nine of ten options now land in a
similar +0 to +3 tier at reasonable X; Slowed is the one deliberate
exception, capped by its own keyword's low ceiling rather than by
Spellblade's formula. Effects text updated; no further action pending.

## Martial Schools pass — the unarmed Schools, live and backlog, one at a time

Working through every unarmed School Technique (Snake, Bear, Demon,
Shugen, Great Old Oak), live ones plus the archive drafts now listed
in `IDEAS_BACKLOG.md`, with the always-on `[Style]` Techniques held
for the end. Two pricing rules set at the start of this pass (see the
Baseline Weapons pass addendum and `balance_weights.csv`): Brawl takes
a -1 skill adjustment, which puts Unarmed on rate with the one-handed
weapons, and a Technique that needs both hands empty can take +2 on
its Target for the Shield it rules out (mainly for Styles).

**The Defense baseline for an unarmed fighter.** Brawl sets both Dodge
(`8 + Brawl Skill Total`) and the Unarmed weapon's Parry (`8 + Brawl
Skill Total + 1`). A Brawl specialist's best Defense is usually their
own Unarmed Parry. The earlier Turn the Tables and Chainbreaker
write-ups used an Acrobatics/Melee baseline instead and got both wrong
(corrections pending the Turn the Tables decision). `enemy_sim/
party.py` has the same blind spot: it works out Dodge from Acrobatics
alone and has no Unarmed Parry.

### Snake School - Striking Constrictor (T145, new, Level 1)

Ported from the archive (Pass C, line 7638). 1 AP Interrupt after you
hit with an Unarmed attack: make the Grapple maneuver's own attack
against the target. A Grapple normally costs a full 2 AP attack, so
this saves exactly 1 AP (2.75), gated on having already landed a hit.
It carries the same "hands empty, unarmored" Condition as the other
three Snake Techniques to keep the School consistent. Also the cheap
way into the grapple chain (Turn the Tables, Boulder Toss). Added as
written.

**Corrected Target.** First written up as 2.75 against a Target of 3
(92%), with no allowance for the unarmored Condition. Then briefly
mis-stated in chat as `3 − 0.8` (subtracting the unarmored allowance),
which is backwards. Being unarmored is something the player gives up,
so it's **+0.8 to Target** (one round of Light Armor's +1 Physical
Resist at the ×0.8 monk rate; see `balance_weights.csv`). Correct
figure: **2.75 against 3.8 = 72%**, under. **Resolved: dropped the
unarmored Condition** (now just "Your hands are empty"), back to
**2.75 against 3 = 92%**. The alternative, Good Luck on the grapple,
overshot (about 135%). Its own flavor text calls it a basic move
"known to dozens of other martial arts across the world," so it
doesn't need the rest of the School's unarmored identity.

**Reversed, per the designer:** the unarmored Condition is back ("I
like that on these monk abilities"), and the grapple attack now has
**Good Luck** to make up for it. Good Luck is 2.4, so it's **2.75 + 2.4
= 5.15 against 3.8, about 136%**. Deliberately a little overtuned:
grappling cuts both ways for a monk (Speed 0, and attackers get Good
Luck against you), so the designer is fine with grapple setups running
hot. Revisit if it plays broken.

### Snake School - Slithering Hands (T089, was Chainbreaker L2 → Level 4)

**What changed.** T089 was "Chainbreaker," Level 2, 1 AP. It's now
**Slithering Hands**, Level 4, **0 AP**, and the redirect can only go
to **another enemy adjacent to the attacker**, not back onto the
attacker (the same "second target next to the first" condition Ricochet
Shot uses). The mechanic is otherwise the same, reworded:

> Make an Unarmed weapon attack flip. Your Parry Defense against the
> attack is equal to its result. If you Parry the attack, it's
> redirected: it's made against the target instead, using your flip's
> result, and resolved normally.

Builder Notes point out that it's a normal flip, so cards from hand can
go on it. Prereqs Brawl 5, Acrobatics 4, Meditation 2 (Brawl 5 /
Acrobatics 4 are the archive's own Level 4 Serpentine Redirection
Prereqs, which was this Technique's original draft). The name
"Chainbreaker" is freed up for a different design. The Master Raha
lore stayed on this row, since "turning their own weapons against each
other" fits the redirect.

**Why it moved up.** Three things the Level 2 pricing missed, all of
which make it stronger:
- The trigger is *after* the attacker's flip and before it resolves, so
  you see their result before deciding to use it.
- Because your Parry becomes a flip, you can play a card from hand on
  it (`rulebook.md`, "Your Hand and Playing Cards": any number of cards
  can replace flipped cards before the result is decided). Normally a
  static Defense can't use cards at all. With a good card you can
  guarantee the Parry, and a guaranteed Parry means a flip high enough
  that the redirect almost certainly hits too.
- Your flip is a real Unarmed attack flip, including its +2 Accuracy.

**Two input corrections.** Roster enemies carry **Physical Resist 5**,
not 3, so a redirected enemy weapon hit (7 damage) nets **2**, not 4.
And a Snake monk is unarmored, so their own Physical Resist is just
their Essence (4 at Tier 4). Both were overstated in the Level 2
figures.

**Level 4 model.** Tier 4 monk: Agility 4, Brawl 5 (Brawl Skill Total
9), so Unarmed Parry 18 and Unarmed flip = 11 + card. Cunning 3, Mind 3
means about 12 cards a day, so a good card (best of about 4, around 11)
is usually on hand. Attacker +9 with a 7-damage weapon, a second enemy
with Defense 15 and Physical Resist 5. Three single-target Parry
attacks per fight, used once. A use that ends up worse than your
normal Parry (turning a miss into a hit) is counted as a loss.
Redirecting also Harries the second enemy (+1, same as Autoswing's
Harried credit).

**Priced as value-when-used**, the same standard as Heelbiter, Parting
Shot, and each Spellblade option: what it's worth in the situation it's
built for (a second enemy in reach), not discounted by how often that
situation comes up. The "must go to another enemy" condition is a
restriction, and per the Heelbiter precedent a restriction on an
Encounter Technique pays for an extra feature rather than being priced
numerically. Target = 12 + 0.8 unarmored = **12.8** (+Target, the
player gives up armor).

| Good card available | Value per encounter | Funded |
|---|---|---|
| 70% | 9.3-12.5 | 72-98% |
| 90% | 10.4-14.1 | 81-110% |

The ideal use comes to 18.3: see a hit coming, play a card, Parry it,
and land their own weapon on their friend (avoid 3 × 4 = 12, redirect 2
× 4 = 8, Harried 1, minus the card 2.7). Without a card, a redirect off
an attack that was going to miss anyway still lands about 77% of the
time.

**Verdict: on rate at Level 4 with no bonus to the redirected attack.**
Per the designer, no damage bonus. The value is in the whole package:
0 AP, a Parry you set after seeing their result, a card sink on
defense, and a free attack with their weapon. Considered and dropped
along the way, back when the model still discounted for how often a
second enemy is in reach: +1 or +2 redirect damage, and adding the
monk's Body (far over). None of them are needed once it's priced as
value-when-used.

### Snake School - Chainbreaker (T146, new, Level 2)

The name freed up when T089 became Slithering Hands. The designer's
brief: a monk-only way to shake off debuffs, separate from the
Meditation-keyed ones (`T084 Ignore Pain`). Three shapes were priced:

- **An Interrupt that reduces stacks you'd gain** (Level 1, Encounter).
  On rate at Level 1: you'd save it for the worst application that
  fight, about 3-4 against a Target of 3.8. Not taken.
- **A Style that always gains 1 fewer.** Doesn't work. Enemy abilities
  only apply 1-2 stacks per landed hit (`ENEMY_ENCOUNTER_DESIGN.md`:
  Strike gives 1, Poison (Bleeding) gives 2), and a monk only gets hit
  by those a couple of times a fight, so it's about 1.4 per encounter
  against a Level 2 Style budget of 6 (Level × 3 per encounter; an
  earlier draft of this note said 12, which is the per-day figure).
- **Tied to an attack, and breaks grapples. Taken.**

> *2 AP.* If you are grappled, the grapple ends. Then remove up to
> [half your Brawl Skill Total] total stacks of Bleeding, Crippled,
> and/or Slowed from yourself, and make an Unarmed weapon attack
> against the target.

Per the designer, Vulnerable was dropped from the list, and the
grapple explicitly ends before the attack is made.

**Price.** It's a normal 2 AP attack, so only the extras count
(opportunity cost only, same as Boulder Toss/Plague Fist). Ending a
grapple normally costs 2 AP and the other creature can contest it, so
a guaranteed escape is worth about **5.5**. Clearing stacks you're
already carrying is worth what they'd still cost you: enemies apply
1-2 at a time, so typically 1.1-1.5 (a stack of Slowed or Crippled) up
to 8 (2 Bleeding, priced at the full player-side 4/stack). Call it
**2-3** in a typical fight. In the situation it's built for (grappled
while carrying debuffs), that's **~7.5-8.5** against a Target of 6 +
0.8 unarmored = **6.8**: 110-125%, on the hot side, in line with the
designer's "monk grapple stuff can run a bit hot." If only one half
applies it's 5.5 (81%) or the cleanse alone. Same "hands empty,
unarmored" Condition as the rest of the School. Prereqs match
Heelbiter's (Brawl 3, Acrobatics 2).

Flagged while pricing this: `T084 Ignore Pain` probably has the same
small-stacks problem (it removes up to half your Meditation in
Crippled/Slowed, but enemies rarely stack more than 1-2). Check it when
the pass reaches the Meditation Techniques.

### Bear School: scale on Brawl, not Might (Boulder Toss updated)

Per the designer, the Schools should work like Snake: the secondary
skill (Acrobatics for Snake, Might for Bear) is a Prereq, and the
effects scale on **Brawl**. A monk shouldn't need to build Might up to
make Bear Techniques work. `T081 Boulder Toss` changed to match: the
throw is now up to [half your Brawl Skill Total] meters, and the attack
against a creature in the throw's path is a Brawl attack instead of a
Might attack. Its price barely moves. The value is almost all about
positioning (see its own section above), and a Brawl-focused monk's
Brawl Skill Total is usually at least as high as their Might.

### Bear School - Shattering Slam (T147, new, Level 2)

From the archive's Level 2 draft (Pass A, line 1285), with a Slowed
rider added per the designer, and scaled on Brawl:

> *2 AP, hands empty.* Make an Unarmed weapon attack against the
> target. If the attack is Parried, the target gains a stack of
> Bleeding. If it hits, it deals no damage; instead the target gains
> [half your Brawl Skill Total] stacks of Bleeding and is Slowed twice.

The Pass B draft (Level 3: ignores Resist, Snared and Dazed) wasn't
used, since neither of those keywords exists anymore.

**What it's for.** Bleeding ignores Resist and fists don't. A Level 2
monk's Unarmed hit is 5 damage, which nets 2/1/0 against Physical
Resist 3/4/5, and every Level 3+ roster enemy has Resist 5. So the
Slam is the unarmed answer to armor, priced at its value when used
(against a target your punches can't hurt). The Slow keeps them close
while they bleed. It works especially well on Heavy-armored targets,
because Slowed runs out at the target's Speed and heavy armor already
costs them 1.

**Price.** Opportunity cost only (it's a normal 2 AP attack). Level 2
Monk, attack +8 against Defense 14: 61.5% to hit, 19.2% Parried
(half the misses, since the target picks Dodge or Parry).
Enemy-targeted Bleeding curve (4/stack, tapering past 2) and Slowed
curve (1 stack 1.1, 2 stacks 3.3). **Target = 6 + 2 (both hands empty)
= 8.** The Condition is only "hands empty", no unarmored clause, so no
+0.8. The designer asked to use the +2 here even though it's an
Encounter Technique.

| Brawl Skill Total | Bleeding on a hit | Value | Funded |
|---|---|---|---|
| 5 (Prereq minimum) | 2 | 7.72 | 97% |
| 6 (typical) | 3 | 8.95 | 112% |
| 8 | 4 | 9.57 | 120% |

Bleeding's own taper keeps it from running away as Brawl climbs.
Scaling the Slow on Brawl too was considered and dropped: it would
double-dip on the Bleeding's scaling (137% at Brawl 6).

### Bear School - Swatting Paw (T148, new, Level 3; archive "Defensive Mauling")

From the archive's Defensive Mauling (Pass C, line 7832), renamed per
the designer. The draft was a 1 AP Interrupt declared *before* the
attacker's flip: an Unarmed attack that, "if it hits or is Parried,"
Parries their attack and Frightens them once. Now:

> *0 AP – Interrupt (a weapon attack flip is made against your Parry
> Defense by a creature within range of your Unarmed weapon, before
> the attack hits or misses).* Make an Unarmed weapon attack against
> the target. If it hits, you Parry the target's attack, and they are
> Frightened of you once.

**Why the draft was under.** It fired before their flip, so more than
half the time it "parried" an attack that would have missed a
Brawl-monk's Parry 16 anyway, and a monk's punch does almost nothing to
a Resist 5 enemy. "Hits or is Parried" was also dodgeable: on a miss
the target just picks Dodge instead of Parry, so it's effectively "if
it hits." Level 3 Bear monk (attack +9, Parry 16, Light Armor for
Resist 4) against a Level 3 attacker (+8, 7 damage, Defense 13, Resist
5). **Target = 9 + 2 (both hands empty) = 11.**

| Version | Value | Funded (Level 3) |
|---|---|---|
| Draft (before their flip, 1 AP) | 4.2 | 38% |
| Before their flip, 0 AP | 7.0 | 63% |
| After their flip, 1 AP | 9.2 | 83% |
| **After their flip, 0 AP (taken)** | **11.9** | **108%** |

Priced at its value when used: on an attack you can see would hit.
It's 77% to land (10/13), and when it does it saves a 3-damage hit
(12), plus Frightened once (2.2), plus the Harried the target takes
from defending (1). The trigger uses the same "after the flip, before
it resolves" wording as Slithering Hands, so it can also go on an attack
that was going to miss, if the player just wants the Frighten. Level 3
was one of the thin levels. Swatting Paw and Slithering Hands are the
Bear and Snake answers to the same moment: one cancels the hit and
scares them, the other redirects it.

### Bear School - The Grizzly Awakens (T149, new, Level 4)

The Bear capstone, from three archive drafts: Pass A (Level 4, 3+Body
damage, knocks Prone), Pass B (Level 5, ignores Resist, costs 1 Soul,
cone sized by Might), and Pass C (Level 4, Bleeding equal to the
target's *armor's* Physical Resist). Per the designer it's a retuned
AoE of Shattering Slam:

> *3 AP, hands empty. Target: all creatures and large, unattended
> objects in a 3-meter cone (passes through objects).* Make an Unarmed
> weapon attack against the Dodge Defense of each target creature. If
> it hits, it deals no damage; instead the target gains [half your
> Brawl Skill Total] stacks of Bleeding and is Slowed once. Any target
> object large enough to be affected is treated as though you had
> tried to knock it over or batter it down, using your Brawl Skill
> Total.

**Why not the drafts as written.** Every roster enemy wears Light
Armor, so Pass C's armor-scaled Bleeding is always 1 stack (61% at 2
targets). Switching it to their *total* Resist would scale off the
enemy instead of the monk, against the Brawl-scaling rule. Prone
(Pass A/B) isn't a live keyword. The object-smashing clause moved from
Might to Brawl, same rule.

**Price.** Level 4 monk (Brawl Skill Total 9, attack +11) against
Dodge 15: 77% to hit each target. Enemy-targeted Bleeding curve,
Slowed 1 stack = 1.1, and +1 Harried per target for defending.
Opportunity cost: the normal attack it replaces (1 net damage through
Resist 5) plus 1 extra AP (3 AP instead of 2). **Target = 12 + 2 (both
hands empty) = 14.** A cone gets priced at its design point of **2
targets**, as value when used.

| Version (2 targets) | Value | Funded |
|---|---|---|
| Hit deals damage + [half Brawl] Bleeding | 19.2 | 138% |
| 4 AP instead of 3 | 16.5 | 118% |
| Fixed 3 / fixed 2 Bleeding | 17.7 / 14.6 | 127% / 105% |
| No damage, [half Brawl] Bleeding | 13.1 | 94% |
| **No damage, [half Brawl] Bleeding, Slowed once (taken)** | **14.8** | **106%** |

With 1 target it's about 30%, with 3 about 170%, which is the usual
shape for a cone. Bleeding's own taper keeps it steady as Brawl
climbs. Cone size (2m instead of 3m) was the other lever considered,
but it's hard to price, so the damage change was used instead.

### Which Schools scale on what (designer's rule)

Snake and Bear are the "normal" Schools, the bread and butter for a
pure brawler: effects scale on **Brawl**, and the secondary skill
(Acrobatics, Might) is only a Prereq. Demon (evil), Shugen
(neutral/good), and Great Old Oak (defensive) are supernatural and
scale their effects on **Meditation**. They're the bridge into mixed
combat for a character leaning into Meditation. So Plague Fist's
[half your Meditation Skill Total] scaling is correct as written.

**Plague Fist rechecked against the real roster Resists.** Its first
pricing credited the Shadow damage swap with +1 net per hit, assuming
Physical Resist 3 against elemental Resist 2 on every enemy. The roster
doesn't hold that: Level 2-3 enemies have equal Physical and elemental
Resist (4/4, 5/5), and only Level 1 (3/2) and Level 4-5 (5/4) have the
gap. Armor only ever adds Physical Resist, so the swap pays against
armored targets, and that's the situation it's priced in. Level 2
monk (attack +8) against Defense 14, Target 6 (no hands-empty
Condition):

| Meditation Skill Total | Swap pays (armored) | Resists equal |
|---|---|---|
| 6 (3 + [Diamonds] Vulnerable) | 113% | 72% |
| 4 (Prereq minimum) | 80% | 38% |

**Verdict softens from "a bit hot" to on rate, no change.** Necrotic
is still about 0 against the roster. Its Vulnerable sets up the Demon
backlog drafts that attack Vital or Mental Defense (Ripjaw Gambit's
Pass C, Wasting Claw).

**Correction (later):** the "equal Resists at Level 2-3" reading came from
the roster's Level 2 and 3 picks both being Bruisers, and the simulator
was double-counting a Bruiser's elemental Resist (see
`ENEMY_ENCOUNTER_DESIGN.md`'s Role table). A typical Level 3 enemy in
Light Armor is Physical 4 / elemental 3, and even a Bruiser is now 5/4.
So the Shadow swap pays its +1 at every Level, and Plague Fist is back
near its first ~113%, still in the accepted monk range.

### Suit riders and Extra Success Bleeding on the Bear Techniques; Plague Fist suits

Per the designer, Techniques that apply a debuff get a suit rider
matching that debuff's suit (`RULES_DESIGN.md`'s keyword table: Hearts
for Frightened/Taunted, Clubs for Bleeding/Crippled, Diamonds for
Harried/Vulnerable/Necrotic, Spades for Slowed/Push). The Bear
Techniques' Bleeding now scales on Extra Successes instead of Brawl,
so it can be Gambled on. Brawl is a Clubs skill, so a Clubs flip is
already an Extra Success, which is +1 Bleeding. Priced with the Gamble
count chosen to maximize value:

| Technique | Now | Funded (was) |
|---|---|---|
| Shattering Slam (Target 8) | 2 Bleeding + 1 per Extra Success; Slowed 2 + [Spades] times | 107% (112%); 137% for a high-Brawl monk |
| The Grizzly Awakens (Target 14, 2 targets) | 3 Bleeding + 1 per Extra Success; Slowed once | 97% (106%) |
| Swatting Paw (Target 11) | Frightened 1 + [Hearts] times | 112% (108%) |

A caveat worth knowing: Bleeding's value tapers after 2 stacks (4, 8,
10, 11, ...), so with a base of 2 or 3 an expected-value player usually
*won't* Gamble on these. The Gamble is a situational push (Good Luck, a
big Skill Total lead, finishing a target), not the default. A base of 1
on the Slam would make Gambling once the natural play, but it came to
82-86% of Target. Snake's non-Style Techniques apply no debuffs, and
Boulder Toss applies none, so nothing to add there. Infinite Coiling's
Slowed takes [Spades] when the Styles pass reaches it.

**Plague Fist**: its Necrotic rider moved from [Spades] to [Diamonds]
to match the table. Vulnerable was already [Diamonds]. The value is
unchanged, since each suit rider is worth the same 0.25 expected.

### Demon School - Ripjaw Gambit (T150, redesigned, Level 3)

Three archive drafts (Pass A L2, Pass B L4, Pass C L3), all well under
budget:

| Draft | Mechanic | Funded |
|---|---|---|
| A, L2 | Choose X up to [half Med]: +X damage, and all damage you take for 1 round is +X | 17% vs one attacker, **-83%** vs two (the "for 1 round" window punishes you for every attacker) |
| C, L3 | vs Mental, Bleeding = number of Gambles (+1 on a Diamond), no Meditation term | 36% |
| B, L4 | hit: target gets [half Med] Bleeding; miss: you do | 21% |

**Redesign, per the designer:** a predictable self-cost instead of a
random one. The player takes a flat 2 Bleeding every use and plans
around it with Bleeding-clearing tools, which is priced as about half
of it getting cleared before it ticks (2 stacks × 4 × 50% = 4). The
first shape tried (Bleeding on you, double Bleeding on them) fails
structurally. Enemy-targeted Bleeding tapers after 2 stacks while
player-side Bleeding is a linear 4/stack, so it got worse with more
Meditation (-11% at Med ST 8). Extra damage doesn't taper, so it's the
payoff:

> *2 AP.* You gain 2 stacks of Bleeding. Then make an Unarmed weapon
> attack against the target's Vital Defense. If it hits, it deals its
> damage as Shadow and deals an extra [half your Meditation Skill
> Total] damage.

Prereqs Brawl 4, Meditation 3 (the old Might Prereq dropped, since
Demon scales on Meditation). No [Diamonds] on the damage, per the
designer: Extra Successes already add damage on any attack, so they
don't change the comparison.

**Priced at Level 3** (Target 9, no hands-empty Condition). Level 3
monk: Brawl Skill Total 7, attack +9. Shadow is credited +1 against an
armored target (Plague Fist's precedent). Vital is priced **1-2 below
Dodge/Parry 13**, per the designer's intent that Vital usually runs
lower. See Open balance work in `balance.md`: the current roster's
Level 3-5 archetypes don't match that.

| Vital | Med ST 5 | Med ST 6-7 (typical) | Med ST 9 |
|---|---|---|---|
| 12 | 68% | **106%** | 144% |
| 11 | 79% | **120%** | 161% |

A flat +1 or +2 damage on top overshoots (144-202%). The "bigger
gambit" alternative (3 self-Bleeding, +[half Med] + 1) came to 121%
and was passed over for the plain version. At Level 3, Demon's ladder
reads Plague Fist (L2) → Ripjaw Gambit (L3) → Wasting Claw (L4,
backlog), and Plague Fist's Vulnerable lowers the Vital Defense Ripjaw
attacks.

### Demon School - Hand of Defilement (T151, Level 3)

The archive draft (Pass A, L3) was [Power] Necrotic for the scene. That
overlaps Plague Fist, the live Level 2 Necrotic Technique, and Necrotic
is worth about 0 against the roster since enemies don't heal. The
redesign uses the two debuffs no Demon Technique applied yet, suit-matched
per the suit table (Crippled on Clubs, Slowed on Spades):

> *2 AP.* Make an Unarmed weapon attack against the target's Vital
> Defense. It deals its damage as Shadow. If it hits, the target is
> Crippled 2 + [Clubs] times and Slowed 2 + [Spades] times.

Prereqs Brawl 4, Meditation 3, same as Ripjaw Gambit. Priced at Level 3
(Target 9) on the same assumptions as Ripjaw (attack +9, Vital 11-12,
Shadow credited +1 against armor), it comes to **129-141%**. The designer
accepted it hot: a target rarely gets full use of both debuffs at once,
since Slowed only matters if they want to move and Crippled only if
they're attacking. It's also the main stack source for Wasting Claw.

### Demon School - Wasting Claw (T152, Level 4)

Two archive drafts (A 1575, C 7996): A gave [Power] Vulnerable or
Bleeding; C gave Bleeding per Vulnerable+Necrotic stack and turned
Bleeding ticks into Necrotic. The redesign makes it the kit's
cash-in, the same idea as the War Magic feature that consumes Bleeding
all at once:

> *1 AP - Interrupt (you hit with an Unarmed weapon attack, after the
> attack is resolved).* Make a Meditation attack against the target's
> Vital Defense. If it hits, remove all stacks of Bleeding, Crippled,
> Necrotic, Slowed, and Vulnerable from the target. It loses Health
> equal to the number of stacks removed.

Prereqs Brawl 5, Meditation 4.

**Health loss, not Shadow damage.** Shadow damage would be reduced by
Resist, which cuts a stack-count payoff down hard (5 Resist eats half of
a 10-stack cash-in). Health loss is priced at the plain 4/point, times
P(hit).

**Consuming has a cost.** The removed stacks would still have done
something. In the Demon kit's mix (mostly Vulnerable/Crippled, some
Slowed) that leftover is worth about 2 per stack at full value. It's
counted at full and at half, since a finisher's target often dies before
the rest would matter, and the half end is the more honest read for the
same both-debuffs-rarely-matter reason as Hand of Defilement. The
leftover is only lost on a hit, so it takes the same 0.65 as the Health
loss: `Value = 0.65 × (4 × stacks − leftover × stacks) − 2.75` (1 AP,
"−" on Value). Level 4, Target 12, Meditation attack +8 vs Vital ~13.5,
P(hit) 0.65.

**How many stacks it sees.** Plague Fist puts on [half Med] + [Diamonds]
each of Necrotic and Vulnerable (~6.5 at Med ST 6, ~8.5 at Med ST 8);
Hand of Defilement puts on ~4.5. All are Encounter Techniques, and each
debuff type loses 1 stack per round. The intended line is Plague Fist
on turn 1, then Hand of Defilement on turn 2 with the Claw as an
Interrupt off that hit (3 AP total), cashing in **~9-11 stacks**.
Holding it a turn costs 4 stacks to decay (~5-7). Hand of Defilement
plus the Claw alone is ~4.5.

| Health lost | 4-5 stacks | 6-7 | 8-9 | 10-11 |
|---|---|---|---|---|
| **1 per stack (chosen)** | 20-42% | 42-75% | 64-107% | **85-140%** |
| stacks + 2 | 64-85% | 85-118% | 107-150% | 129-183% |
| stacks + [half Med] (Med ST 6-7, +3) | — | — | — | 150-221% |

The designer passed on a Meditation kicker and on a flat +2. Plain 1 per
stack is centred on rate at the combo it's built for and weak if fired
early on a handful of stacks, which is the right incentive for a
finisher. The Demon ladder now reads Plague Fist (L2) → Ripjaw Gambit /
Hand of Defilement (L3) → Wasting Claw (L4).

### Shugen School - Swallow Skims the Water (T153, Level 2)

Shugen's combat Techniques split three ways, per the designer: hybrid
Brawl/Meditation (the monk counterpart to Demon), pure Meditation
attacks (the Sorcery equivalent), and self-only buffs/healing (the
Theurgy equivalent). This is the first hybrid one. Drafted from the
archive's Ki Style - Spirit Seeker (Pass A, L2), renamed in the poetic
style Shugen now uses.

> *1 AP.* Target a creature within [Meditation Skill Total] meters.
> Teleport to any empty space adjacent to the target, then make an
> Unarmed weapon attack against the target.

Prereqs Brawl 3, Meditation 2. Priced at Level 2 (Target 6), Meditation
Skill Total 6. The Unarmed attack costs 1 AP instead of an autoswing's
2, so the saved AP is +2.75 Value. The teleport is movement at
0.55/m, +0.55 × range to Value.

| Teleport range | Value | Funded |
|---|---|---|
| [half Meditation Skill Total] (archive, 3 m) | 2.75 + 1.65 = 4.40 | 73% |
| **[Meditation Skill Total] (6 m)** | 2.75 + 3.30 = 6.05 | **101%** |
| [Meditation Skill Total] at Med ST 5 | 2.75 + 2.75 = 5.50 | 92% |

Full range, per the designer. It sits next to the live Through the Void (now Water Fills the Empty
Vessel)
(also a 1 AP teleport to the target) without doubling it: this one
closes and hits, Through the Void repositions and swaps.

### Shugen School - Hand Rings the Bell (T154, Level 2)

Drafted from the archive's Ki Style - Disrupt Chakra (Pass B, L2): an
Unarmed attack that left the target Dazed with [half Centering] Weakened.
Neither effect exists anymore. The fluff is about breaking the target's
focus, so it became **Harried** (−1 Dodge/Parry per stack, cleared at
the end of the target's turn, capped at 6, 1/stack). No martial
Technique used Harried yet, and it gives Shugen an opener that sets up
your next hit and your allies', where Demon cripples. Translating
Weakened to Crippled instead (2 AP, [half Med] + [Clubs]) priced at
108% but repeated Hand of Defilement.

> *1 AP.* Make an Unarmed weapon attack against the target. If it hits,
> the target is Harried 2 + [half your Meditation Skill Total] +
> [Diamonds] times.

Prereqs Brawl 3, Meditation 2. Priced at Level 2 (Target 6): attack +8
vs Defense 14, P(hit) 8/13. The 1 AP attack saves an AP against the
2 AP autoswing, +2.75 Value. Harried at 1/stack × expected stacks ×
P(hit).

| Harried | Value | Funded |
|---|---|---|
| [half Med] + [Diamonds] (3.25) | 2.75 + 2.00 = 4.75 | 79% |
| **2 + [half Med] + [Diamonds] (5.25)** | 2.75 + 3.23 = 5.98 | **100%** |
| same, at Med ST 5 (4.25) | 2.75 + 2.62 = 5.37 | 89% |

The expected 5.25 stacks sit under Harried's cap of 6. Named by the
designer: striking someone in the head literally rings their bell.

### Shugen School - Tide Rolls Back the Shore (T155, Level 3)

Drafted from the archive's Ki Style - Whelming Wave (Pass B, L3): an
Unarmed attack using Meditation, against Vital, that knocked the target
Prone and Off-Balance, with Spirit damage on a Diamond. Neither effect
exists anymore. A wave that overwhelms reads as a **Push** (Spades,
which Shugen didn't use yet), and Spirit damage became **Brilliant**,
giving Shugen the Brilliant-aligned counterpart to Demon's Shadow.

> *2 AP.* Make an Unarmed weapon attack against the target's Vital
> Defense, using your Meditation Skill Total in place of your Brawl
> Skill Total. If it hits, it deals Brilliant damage and Pushes the
> target [Meditation Skill Total] + [Spades] meters.

Prereqs Brawl 4, Meditation 3. Priced at Level 3 (Target 9). Meditation
Skill Total 7 plus the Unarmed weapon's +2 is an attack of +9, the same
as Brawl, and it's a 2 AP attack, so no AP delta. Push is 7.25 m ×
0.89375 × P(hit). Brilliant is +1 net damage per hit against a typical
Level 3 enemy (Physical 4, elemental 3; see the Resist correction
above), × 4 × P(hit).

| | Vital 12 (P 0.846) | Vital 11 (P 0.923) |
|---|---|---|
| Push only | 5.48, 61% | 5.98, 66% |
| **Push + Brilliant** | 8.86, **99%** | 9.67, **107%** |

A character in the Spirit Hands Style gets nothing from the Brilliant
half; that's logged for the Styles pass (see the backlog).

### Shugen School - Firefly Leaves the Hand (T080, formerly Spirit Bolt, Level 1)

Priced against War Magic rather than as a swap for an Unarmed swing,
per the designer: the pure Meditation attacks mirror their spell
counterpart, Meditation to hit and Mind for damage. As written it was
War Magic Level 1 with Lance (+[Skill Total] m Range, its 1 point) but
**3** + [Mind] damage instead of 2, about 2.5 Value (4 × P(hit)) over
its mirror at a Target of 3. Dropped to 2 + [Mind]. Brilliant is a
small upgrade on War Magic's Fire (Fire Resist is twice as common;
Elemental Conversion credits Brilliant 2/attack vs. Fire's 1.5), which
covers not being Buildable.

> *2 AP.* Target a creature within [Meditation Skill Total] meters.
> Make a Meditation attack against the target's Dodge Defense. If it
> hits, it deals 2 + [Mind] Brilliant damage.

Renamed in Shugen's poetic style.

### Shugen School - Water Fills the Empty Vessel (T087, formerly Through the Void, Level 2)

Anchored to its spell mirror, Shadow Jaunt (L1, 1 AP, Teleport up to
[Skill Total] m), rather than the per-meter movement rate, which prices
a 1 AP teleport at about zero and put this at 46-50%. Base is Jaunt's
Target 3, discounted to 2.7-3.0 since you can only land next to a
creature. The swap moves the target about as far as you went, ~4 m
priced as Push (0.89375/m × P(hit)); Meditation attack +6 against
Mental 11-12, P 0.62-0.69: +2.2-2.5. That's 87-92% of Target 6, so a
small control rider was added: Slowed 1 + [Spades] (0.75 × 1.1 + 0.25 ×
3.3 = 1.65, × P), +1.0-1.1.

> *1 AP.* Target a creature within [Meditation Skill Total] meters.
> Teleport to an empty space adjacent to the target. You may then make
> a Meditation attack against its Mental Defense. If it hits, the
> target Teleports into the space you left and is Slowed 1 + [Spades]
> times.

**99-110%**. Renamed from its own fluff ("just as water rushes to fill
an empty vessel").

### Shugen School - Swallow Skims the Water, moved to Level 3

Per the designer, every Unarmed Technique in the three supernatural
Schools deals its School's element, and Shugen's go against Mental.
Brilliant adds about +1 net damage per hit (typical Level 2 enemy:
Physical 3, elemental 2), +4 × P(hit) Value, which at Level 2's Target 6
pushed it to 152-157% (Unarmed +8 vs Mental 11-12). Half range brought it
to 125-130%. Moved to Level 3 at full range instead (L2 was the most
crowded; Shugen's Unarmed track still covers 2/3/4):

> *1 AP.* Target a creature within [Meditation Skill Total] meters.
> Teleport to an empty space adjacent to the target, then make an
> Unarmed weapon attack against its Mental Defense. If it hits, it
> deals Brilliant damage.

Prereqs Brawl 4, Meditation 3. Level 3, Target 9: +2.75 (1 AP attack) +
7 m × 0.55 + 4 × P, Unarmed +9 vs Mental 12-13 (P 0.77-0.85): **108-111%**.

### Shugen School - Hand Rings the Bell, reworked for the School split

Harried went to Demon in the School split, so Bell became Shugen's
version: against Mental, Brilliant damage, and Crippled (a rung bell
throws your swings off). At 1 AP the cheap attack (+2.75) plus Brilliant
already filled ~97% of the budget before any Crippled, so it moved to
2 AP like every other hybrid strike (only the gap-closer Swallow Skims
the Water stays at 1 AP).

> *2 AP.* Make an Unarmed weapon attack against the target's Mental
> Defense. If it hits, it deals Brilliant damage and the target is
> Crippled 2 + [Clubs] times.

Level 2, Target 6. A 2 AP attack is the baseline action, so no AP
adjustment; the Unarmed hit's own damage is what the AP buys and isn't
counted, only what's added on top. Unarmed +8 (Brawl Skill Total 6 +
the weapon's +2) vs Mental 12/11: hit on a card of 4+/3+, P 10/13 =
0.769 / 11/13 = 0.846.

- Brilliant: typical Level 2 enemy is Physical 3 / elemental 2, so +1
  net damage per hit, × 4 × P = 3.08 / 3.38.
- Crippled 2 + [Clubs]: 0.75 × 4.5 (2 stacks) + 0.25 × 9 (3 stacks) =
  5.625, × P = 4.33 / 4.76.

**7.40 / 8.14 = 123% / 136%.** At the roster's untiered Mental 13
(P 9/13) it's 111%. Suit rider added per the designer, accepting the
monk-hot range.

### Shugen School - Dawn Wind Bends the Grass (T091, formerly Fist of the Third Dragon, Level 3)

Priced as a War Magic mirror, like Firefly Leaves the Hand. Level 3 War
Magic gets 4 points; Funnel (2 m cone) is 3, leaving one. As written,
Third Dragon had a 3 m cone, Frightened 3 + [Hearts] *and* Slowed 3 +
[Spades] (about two points over), and 1 + [Mind] damage (203-228% on
the swing model). Frighten was dropped: Shugen keeps Slowed, and the
one point buys Frigid's Slowed 2 + [Spades]. Moved off the Dragon theme
with new fluff.

> *2 AP.* All creatures in a 2-meter cone from you. Make a Meditation
> attack against each target's Mental Defense. If it hits, it deals
> 2 + [Mind] Brilliant damage and the target is Slowed 2 + [Spades]
> times.

On rate by the mirror (Brilliant over Fire is the same small premium as
Firefly's). Against a plain 2 AP Unarmed swing (+9 vs Dodge 14, 1 net
damage, 2.77), with 2 targets in the cone and a Meditation attack +7 vs
Mental 12-13: 26-33% at Mind 1, 80-94% at Mind 2, 135-156% at Mind 3.
Typical Level 3 elemental Resist is 3, so 2 + [Mind] nets 0 at Mind 1.
That's War Magic's own curve; logged in `balance.md` Open balance work.

### Shugen School - Tide Rolls Back the Shore, to Mental and a plain Unarmed attack

Matched to the hybrid structure (`RULES_DESIGN.md`): a plain Unarmed
weapon attack (dropped "using your Meditation Skill Total in place of
your Brawl Skill Total") against Mental, with the Push still scaling on
Meditation. At Level 3 both skills sit at Skill Total 7, so the attack
stays +9 and the price doesn't move.

> *2 AP.* Make an Unarmed weapon attack against the target's Mental
> Defense. If it hits, it deals Brilliant damage and Pushes the target
> [Meditation Skill Total] + [Spades] meters.

P × (7.25 m × 0.89375 + 1 × 4): Mental 12 **99%**, 13 **90%**, 14
(roster untiered) 81%. A 2 + [Med ST] + [Spades] Push would be
115/105/94%.

### Shugen School - Lantern Gutters in the Wind (T156, Level 4)

Drafted from the archive's Ki Style - Chakral Overload (Pass A, L4): an
Unarmed attack that Weakened the target [half Med] times. Weakened is
gone; Crippled is the direct translation and Shugen's. Built to the
hybrid structure: Unarmed attack vs. Mental, Brilliant, Meditation-
scaled rider.

> *2 AP.* Make an Unarmed weapon attack against the target's Mental
> Defense. If it hits, it deals Brilliant damage and the target is
> Crippled [half your Meditation Skill Total] + [Clubs] times.

Prereqs Brawl 5, Meditation 4. Level 4, Target 12: Unarmed +10,
Meditation Skill Total 8 (half = 4), typical Level 4 enemy Physical 5 /
elemental 4 (+1 net for Brilliant). Crippled 4 + [Clubs]: 0.75 × 15 +
0.25 × 21 = 16.5. Value = P × (16.5 + 4).

| Mental | P | Funded |
|---|---|---|
| 15 (roster untiered) | 0.692 | 118% |
| 14 | 0.769 | 131% |
| 13 | 0.846 | 145% |

Accepted in the same hot band as Hand of Defilement and Hand Rings the
Bell. Flat 3 + [Clubs] (84-102%) was the on-rate alternative, passed
over to keep the Meditation scaling.

### Shugen School - Great Wind Scatters the Leaves (T157, formerly Whirlwind of the Ethereal Emperor, Level 4)

Fills Shugen's pure-Meditation Level 4 slot. The archive had a push-out
version (A/B) and a pull-in version (C); per the designer this splits
the difference: pick one direction and everyone goes that way, so the
user can shove the group forward, drag it past them, or sweep it to the
side (at the cost of needing to stand in the middle of it).

> *2 AP.* Any number of creatures within 2 meters of you. Choose a
> direction, then make a Meditation attack against each target's
> Mental Defense. If it hits, it deals 2 + [Mind] Brilliant damage and
> the target is Pushed [Meditation Skill Total] + [Spades] meters in
> that direction. If it misses, the target is Pushed 2 meters in that
> direction.

Prereqs Meditation 5. **Mirror:** War Magic Level 4 (6 points) = Nova
shape (3) + ~1 for the wider, ally-sparing 2 m radius + Kinetic × 2
(Push 8 + [Spades] m, the same size as [Med ST] + [Spades] at Level 4's
Med ST 8). The 2 m shove on a miss is covered by Brilliant over Fire.
On rate by the mirror.

**Value check:** 2 targets, Meditation attack +8, Push priced as always
useful (per the designer) at 0.89375/m; per target P × (net damage × 4 +
8.25 × 0.89375) + (1 − P) × 2 × 0.89375, less the 2.77 plain swing.
Mind 1-2: 57/64/71% (Mental 15/14/13); Mind 3: 93/105/117%. Level 4
elemental Resist is 4, so the damage only gets through at Mind 3; same
War Magic curve logged in `balance.md`.

### Firefly Leaves the Hand: Dodge to Mental

Per the designer, the pure Meditation attacks target their School's
Defense like the hybrids do (Mental for Shugen, Vital for Demon).
Firefly moved from Dodge to Mental. No price change: War Magic, its
mirror, already picks between Dodge and Vital, and a typical enemy's
untiered Mental equals its Dodge.

### Hand Rings the Bell: Crippled to Slowed

Per the designer, only one Shugen Unarmed Technique should Cripple.
Lantern Gutters in the Wind keeps it (the direct Weakened translation);
Bell staggers instead, Slowed 2 + [Spades] (0.75 × 3.3 + 0.25 × 6.6 =
4.125). Value = P × (4 + 4.125), Unarmed +8: Mental 13 (roster) 94%,
12 104%, 11 115%. Shugen's Unarmed track now reads Slowed (L2),
Teleport and Push (L3), Crippled (L4).

### Demon pass: Plague Fist to Vital

Demon's hybrids target Vital. Plague Fist was a plain Unarmed attack
(Dodge/Parry); moved to Vital and reworded to the "If it hits, it deals
[type] damage and ..." shape. Order doesn't matter: Vulnerable lowers
Vital/Mental/Vigilant (not this hit's damage) and Necrotic only blocks
healing. Level 2, Unarmed +8, Shadow +1 net, Vulnerable [half Med] +
[Diamonds] (Med ST 6: 0.75 × 6 + 0.25 × 10 = 7), Necrotic ~0.
P × (4 + 7): Vital 14 113%, **13 (roster) 127%**, 12 141%. Kept hot per
the Skill-Total note in `balance.md`: it comes down as enemy Defenses
climb. Its Vulnerable also lowers the Vital Defense the rest of
Demon's kit attacks.

### Demon pass: Ripjaw Gambit's cost becomes 1 Health

Repriced against the typical Level 3 Vital 14, Ripjaw came in at 79%
(92% at 13, 106% at 12). The designer didn't want more damage on top.
Two self-Bleeding (priced at 4, half assumed cleared) became a Cost of
**1 Health** (4, guaranteed; nothing can mitigate it, which suits
breaking the rules for extra damage). Same price, so 79/92/106% at
Vital 14/13/12. Priced against the intended Vital (1-2 below Dodge/
Parry, 12-13): **92-106%**. The roster's Vital is flagged for rework
in `balance.md`.

> *2 AP. Cost: 1 Health.* Make an Unarmed weapon attack against the
> target's Vital Defense. If it hits, it deals Shadow damage plus an
> extra [half your Meditation Skill Total].

### Demon pass: Hand of Defilement to Harried and Vulnerable

Crippled and Slowed went to Shugen in the School split. Demon's
replacements match the fluff: Harried (limbs fail, -1 Dodge/Parry) and
Vulnerable (vitality fouled, -1 Vital/Mental/Vigilant), both Diamonds.
Between them the target is open on every Defense for the next hits.

> *2 AP.* Make an Unarmed weapon attack against the target's Vital
> Defense. If it hits, it deals Shadow damage and the target gains
> [half your Meditation Skill Total] + [Diamonds] stacks each of
> Harried and Vulnerable.

Level 3, Target 9, Unarmed +9, Med ST 7 (half = 3), Shadow +1 net.
Harried 3.25 × 1; Vulnerable 0.75 × 6 + 0.25 × 10 = 7. P × (4 + 3.25 +
7): Vital 14 (roster) 110%, 13 122%, 12 134%. Picked by the designer
over a flat-Vulnerable version (85/94/103%), in line with Plague Fist's
hot-early pricing.

### Demon pass: Wasting Claw's consume list and cap

The consume list drops Crippled and Slowed (Shugen's now) and doesn't
take Harried either, per the designer: Bleeding, Necrotic, Vulnerable.
Bleeding stays for cross-School combos (Bear, War Magic's Sanguine);
cashing it in is neutral, since it's already Health loss waiting to
tick.

With Hand of Defilement now adding Harried and Vulnerable at
[half Med] + [Diamonds], the full chain at Level 4 (Med ST 8) is Plague
Fist on turn 1, then Hand of Defilement plus the Claw as an Interrupt on
turn 2: ~10.75 consumable stacks (Necrotic 3.25, Vulnerable 7.5), and
the 7.5 Vulnerable drops Vital 15 to 7.5, so the Claw (+8) always hits.
At 1 Health per stack that's 210-273% (leftover value at full/half). A
single Plague Fist setup is 105-127%; Hand of Defilement alone 38-69%.

Capped the Health loss at [Meditation Skill Total] (8 at Level 4):

> *1 AP - Interrupt (you hit with an Unarmed weapon attack, after the
> attack is resolved).* Make a Meditation attack against the target's
> Vital Defense. If it hits, remove all stacks of Bleeding, Necrotic,
> and Vulnerable from the target. It loses Health equal to the number
> of stacks removed, up to [Meditation Skill Total].

Full chain: **119-181%**; single setups unchanged (they never reach
the cap).

### Demon School - Firefly Dies in the Hand (T158, Level 1)

First of Demon's pure Meditation Techniques, the counterpart to Shugen's
Firefly Leaves the Hand. Priced as War Magic Level 1 with its one point
on Destructive (+1 damage) instead of Range (Lance): adjacent, 3 +
[Mind]. Shadow over Fire and Vital as the Defense are the same small
premium as Firefly's Brilliant. On rate by the mirror.

> *2 AP.* An adjacent creature. Make a Meditation attack against the
> target's Vital Defense. If it hits, it deals 3 + [Mind] Shadow damage.

Prereqs Meditation 2. Named as a parody of the Shugen one, per the
Demon naming convention in `RULES_DESIGN.md`.

### Demon School - Thief Empties the Vessel (T159, Level 2)

Demon's "healing by harming," the parody of Water Fills the Empty
Vessel. Per the designer's standing rule, healing costs a resource and
pays a fixed amount, so the heal is an optional discard on a hit.

> *2 AP.* An adjacent creature. Make a Meditation attack against the
> target's Vital Defense. If it hits, it deals 2 + [Mind] Shadow damage,
> and you may discard a card to heal 3 Health.

Prereqs Meditation 3. The damage is War Magic's base (the mirror); the
priced Value is the heal, value-when-used since you only discard when
you want it: 3 × 4 − 2.7 (card) = 9.3, × P(hit), Meditation +6 vs
Vital. Vital 13 (roster) 83%, **12 95%, 11 107%**. Heal 2 was 48-61%;
a Heart bonus (3, or 4 on a Heart) was 92-119% and left off, since
Hearts isn't Demon's suit. Richer per card than Second Wind (1, or 2 on
a Heart), but it's the Technique's whole payload and needs a Vital hit.

### Demon School - Dusk Wind Withers the Grass (T160, Level 3)

Parody of Dawn Wind Bends the Grass, and the Bleeding setup for Demon's
pure track (Disintegrate Vitality keys off it; Wasting Claw cashes it
in). Mirror: War Magic Level 3, Funnel (3 points) plus a Bleeding rider.
The designer picked 2 + [Clubs] over the one-point 1 + [Clubs], so it
runs about a point over the mirror.

> *2 AP.* All creatures in a 2-meter cone from you. Make a Meditation
> attack against each target's Vital Defense. If it hits, it deals 2 +
> [Mind] Shadow damage and the target gains 2 + [Clubs] stacks of
> Bleeding.

Value check, 2 targets, Meditation +7, less a 2.77 plain swing; enemy
Bleeding 2 + [Clubs] = 0.75 × 8 + 0.25 × 10 = 8.5. Mind 2: 119/140/162%
(Vital 14/13/12); Mind 1: 71/85/100%; Mind 3: 167-223%. 1 + [Clubs] was
77/92/108% at Mind 2.

### Demon School - Bell Tolls a Dirge (T161, Level 2)

Demon's single-target curse, on War Magic's Tormenting Curse model: no
damage, 3 extra points. Level 2 = 3 + 3 = 6 points: Lance (1), Corrupting
× 2 (Vulnerable 4 + [Diamonds]), Necrotic × 2 (Necrotic 4 + [Diamonds]),
with the spare point covering Shadow/Vital as in the other mirrors.
Parodies Hand Rings the Bell.

> *2 AP.* A creature within [Meditation Skill Total] meters. Make a
> Meditation attack against the target's Vital Defense. If it hits,
> the target gains 4 + [Diamonds] stacks each of Vulnerable and
> Necrotic.

Prereqs Meditation 3. Meditation +6; Vulnerable 4 + [D] = 0.75 × 10 +
0.25 × 14 = 11 per hit. Vulnerable alone: Vital 13 (roster) 99%, 12
113%, 11 127%. Necrotic is ~0 against the roster but up to 3/stack
against a healer (213-274% if both count in full). Kept Necrotic over
Harried (137-176%) per the designer's "price two-debuff Techniques for
one of them" note in `balance.md`.

### Demon School - Disintegrate Vitality (T162, Level 4)

From the archive (Pass A, L2: ranged Meditation attack vs. Vital,
[Power] Bleeding), moved to Demon's pure Level 4 and made to key off
Bleeding. It widens existing wounds without removing them, so it
doesn't repeat Wasting Claw's cash-in, and supplies its own Bleeding so
it's never dead.

> *2 AP.* A creature within [Meditation Skill Total] meters. Make a
> Meditation attack against the target's Vital Defense. If it hits,
> the target gains 2 + [Clubs] stacks of Bleeding, then it deals 2 +
> [Mind] Shadow damage plus 1 per stack of Bleeding the target has.

Prereqs Meditation 5. Level 4, Target 12, Meditation +8. Value = P ×
(marginal enemy-Bleeding value of the new 2.25 stacks, from the taper
curve, + 4 × total stacks). Existing stacks 0/1/2/3 at Vital 15
(roster): 79/86/91/102%; 14: 90/99/104/117%; 13: 101/111/116/132%. On
rate with no setup against the intended Vital, hot with setup.

Renamed: Disintegrate Vitality (T162) is now **Fawn Left to the Wolves**.

Renamed in the Demon naming pass: Plague Fist (T083) is now **Sickness
Takes the Flock**, Hand of Defilement (T151) is now **Shepherd Opens
the Gate**, Wasting Claw (T152) is now **Circling Vulture**. Ripjaw
Gambit keeps its name. Earlier write-ups in this file use the old names.

### Great Old Oak School - Tree Withstands the Storm (T163, Level 2)

First of Oak's Unarmed hybrids: vs. Vigilant, Physical damage, a
defensive rider on a hit. The archive's "+[half Med] Dodge/Parry for 1
round" became Protected, Oak's own mechanic, on Hearts (Oak's suit).

> *2 AP.* Make an Unarmed weapon attack against the target's Vigilant
> Defense. If it hits, you gain [half your Meditation Skill Total] +
> [Hearts] stacks of Protected.

Prereqs Brawl 3, Meditation 2. Level 2, Target 6, Unarmed +8, Med ST 6.
Protected is 3/stack (already realization-discounted), 3.25 stacks =
9.75 × P: Vigilant 13 (roster untiered) 112%, 12 (the designer's
"Dodge/Parry 1 higher" target) 125%. [half Med] alone was 104-115%;
2 + [Hearts] 78-87%.

### Great Old Oak School - Bark Over Flesh (T164, Level 3)

Oak's Taunt tool, at Level 3 per the designer (the build takes some XP
to get going). The archive's L3 B version gave temporary Health; Oak
shouldn't lean on Protected for everything, and a Physical Resist boost
is reserved for an armor-exclusive option, so the second half became
ignoring Harried. Every attack you apply Parry or Dodge against Harries
you once until the end of your turn, so a Taunted enemy (and whoever
joins in) wears your Defense down; this keeps it steady.

> *2 AP.* Make an Unarmed weapon attack against the target's Vigilant
> Defense. If it hits, the target is Taunted by you [half your
> Meditation Skill Total] + [Hearts] times, and you ignore Harried for 2
> rounds.

Prereqs Brawl 4, Meditation 3. Level 3, Target 9, Unarmed +9, Med ST 7.
Taunted 3.25 × 2.2 = 7.15. Ignoring Harried at 1/stack: ~3 attacks
between your turns face 0, 1, 2 stacks = ~3 per round, 6 for 2 rounds.
P × (7.15 + 6): Vigilant 14 (roster) **101%**, 13 **112%**. A cap of
[half Med] stacks was considered and dropped per the designer: it only
binds at 4+ attacks in a round, and taking that many is the setup
paying off.

Renamed: Bark Over Flesh (T164) is now **Oak Draws the Lightning**.

### Great Old Oak School - Deep Roots (T165, Level 4)

Oak's Level 4 Unarmed: shake off what they've done to you and hit back
with it. "Debuff" isn't a defined term, so the effects are named
(Harried left off since it clears on its own; Poisons untouched). One
Meditation number caps both the cleanse and the damage, so it can't run
away.

> *2 AP.* Make an Unarmed weapon attack against the target's Vigilant
> Defense. If it hits, remove up to [half your Meditation Skill Total]
> total stacks of Bleeding, Crippled, Frightened, Necrotic, Slowed,
> Taunted, and/or Vulnerable from yourself, and it deals extra damage
> equal to the number of stacks removed. For the encounter, you can't
> be moved, Pushed, Shifted, or Teleported against your will.

Prereqs Brawl 5, Meditation 4. Level 4, Target 12, Unarmed +10 vs.
Vigilant 14-15 (P 0.77-0.69). Self-cleanse alone is cheap against the
roster (enemies apply 1-2 stacks a hit, a couple of times a fight; the
Chainbreaker precedent put it at 2-3 per fight), which is why the
damage was added. Per stack removed: ~2 cleanse + 4 damage, × P.
Stacks 2: 69-77%; 3: 104-116%; 4+ (cap at Med ST 8): 138-154%. Rooted
adds ~1-2 and isn't hit-gated.

Renamed: Deep Roots (T165) is now **Old Growth Digs Deep**.

### Great Old Oak School - Seasons Pass the Forest (T166, Level 2)

The designer's magic-Parry idea: Fire and Frost Ward, good against
elementalists and useless against the other martial Schools (Shadow and
Brilliant sit on the spiritual axis). Oak's pure track.

> *1 AP - Interrupt (a spell attack is made against your Dodge Defense,
> before it hits or misses).* You may apply your Parry Defense against
> the attack instead, and you aren't Harried from applying your Defense
> to it. Then you gain [half your Meditation Skill Total] + [Hearts]
> stacks each of Fire Ward and Frost Ward.

Prereqs Meditation 3. Level 2, Target 6, Med ST 6. Priced when used
(only fires against a caster), and for one element, since a given caster
uses one (the two-debuff note in `balance.md`). Ward = 2/stack absorption
+ the Ward Resist table; Parry swap ~+0.5; no Harried +1; 1 AP −2.75.
3.25 stacks: vs. Frost ~6.1 (**102%**), vs. Fire ~7.0 (**117%**).

**Seasons Pass the Forest moved to Oak's Unarmed track** (2026-09-28):
it now applies Parry "with your Unarmed weapon," so it needs Brawl
(Prereqs Brawl 3, Meditation 2, Martial tag). Price unchanged.

**Snake School's secondary skill is now Insight instead of Acrobatics**
(2026-09-28, per the designer). Prereqs only; nothing in Snake's
Effects referenced Acrobatics, so no price changes.

### Oak review: Iron Skin to 1 AP

2 AP Interrupt (you're hit, before it resolves): gain [half Med]
Protected. Granted right before a hit, most stacks get used at once, so
~3-3.5 each rather than the banked rate: 9-10.5 at Med ST 6. At 2 AP
(−5.5) that was 58-83% of Target 6; at 1 AP (−2.75), **104-129%**.
Moved to 1 AP per the designer.

**Correction, and back to 2 AP.** Per the designer, these stacks are
spent at the full Health rate, not banked: an unarmored monk (Physical
Resist ~Essence 3) takes 2-3 net from a Level 2 hit (enemy damage 5-6)
and 3-5 from Level 3-4 hits, so 3 stacks absorb almost entirely. At
1 AP that's ~9.5-12 − 2.75 = **113-154%** at Level 2, climbing past 200%
by Level 4 as [half Med] and enemy damage both rise. Back to the
original **2 AP**: ~70-110% at Level 2, ~175% later. A flat 2 + [Hearts]
at 1 AP (~104%, stable) was the other option. Renamed **Bark Turns the
Blade** (was Iron Skin).

### Oak review: Ignore Pain becomes Oak Sheds Its Leaves

The flagged small-stacks problem: it only cleared Crippled and Slowed,
worth ~1.1-1.5 a stack to you, and enemies apply 1-2 stacks a hit a
couple of times a fight, so ~2-3 a fight (35-50% of Target 6). Widened to
Old Growth Digs Deep's list, which adds Bleeding (4/stack, straight
Health) and the rest:

> *0 AP - Interrupt (any time).* Remove up to [Meditation Skill Total]
> total stacks of Bleeding, Crippled, Frightened, Necrotic, Slowed,
> Taunted, and/or Vulnerable from yourself.

~4-6 a fight, **~70-100%**. The cap at [Meditation Skill Total] (6 at
Level 2) rarely binds; the designer wanted a limit on it anyway.

### Oak review: Channel Ki becomes Willow Springs Back (Level 3)

X AP (X up to [half Med]): regain the use of an Encounter Technique of
Level X or less, no Encounter tag. Per use it's close to even (a regained
Technique is worth ~3X net of its own AP; this costs X AP, ~2.75X). The
designer kept it cost-free: it spends AP and doesn't generate cards or
Health, so the resource rule doesn't apply. The one risk is always
refreshing your hottest Technique (+3-4 surplus a use), so it moved to
Level 3, which also fills Oak's pure-track Level 3 and thins out Level 2.
Prereq Meditation 4 to match. Renamed for a willow bending and springing
back.

### Oak Sheds Its Leaves, reworked as a card sink (2026-09-28)

Per the designer, Oak's pure track splits into a debuff card sink (this)
and a heal-over-time card sink (Harmonious Mending's rework). Pure
prevention, usable in response to gaining an effect, so the triggering
application is covered too:

> *0 AP - Interrupt (any time). Cost: discard X cards (maximum [half
> your Meditation Skill Total]).* You ignore the next [twice X] stacks
> of Bleeding, Crippled, Frightened, Necrotic, Slowed, Taunted, and/or
> Vulnerable you would gain this encounter.

Encounter tag dropped: the cards are the limit, like Second Wind.
Priced per use the way Second Wind is (discard a card, heal 1 or 2 on a
Heart: 4 × 1.25 − 2.7 ≈ +2.3 a use). A stack prevented is worth ~2.5 on
average (Bleeding 4, Frightened/Taunted 2.2, Crippled/Slowed ~1.1-1.5).
X = 1 covers 2 stacks, both usually used (the triggering application
plus one more): ~5 − 2.7 = **+2.3**, level with Second Wind. Larger X
has diminishing returns, since the roster only puts ~3-4 stacks on a
monk a fight: X = 3 covers 6, realizes ~4, ~10 − 8.1 = +1.9.

### Oak review: Harmonious Mending becomes Sap Seals the Wound (heal over time)

The heal-over-time half of the split. Debuff removal moved to Oak Sheds
Its Leaves; the "advance poisons X hours" clause is dropped pending the
Poison pass.

> *1 AP. Cost: discard X cards (maximum [half your Meditation Skill
> Total]).* At the start of each of your next X turns, you heal 2
> Health. You also heal 1 Health immediately for each Heart discarded.

Level 4, Target 12, X up to 4. Healing counted at 80% realized (some
lands after the fight or on a full bar), 4/Health, cards 2.7, 1 AP 2.75.
X = 3: ~94%; X = 4: ~127%. A "3 a turn if any Heart" version was
116-173% (the bonus multiplied across every turn); no Heart clause was
76-100%. About 2 Health a card over time plus 1 now on a Heart, against
Second Wind's 1 (2 on a Heart) and Healing Magic's ~1: the good-value
self-heal, paid for by waiting.

### Shugen School - Gaze of Pale Moonlight (T167, Level 2)

From the archive's Unbreakable Spirit Meditation (Pass A, L2: 1 AP,
Meditation vs. Mental, Frighten once), rebuilt as Shugen's twin of Bell
Tolls a Dirge: a ranged no-damage curse on War Magic's Tormenting Curse
model (Level 2 = 6 points). It's Shugen's only Frightened and first
Hearts. Per the designer, weighted to Crippled: 4 stacks of Frightened
(which doesn't taper) is Bad Luck for most of a fight, too much for the
lighter half.

> *2 AP.* A creature within [Meditation Skill Total] meters. Make a
> Meditation attack against the target's Mental Defense. If it hits,
> the target is Crippled 3 + [Clubs] times and Frightened of you 2 +
> [Hearts] times.

Prereqs Meditation 3. Meditation +6. Crippled 3 + [Clubs] = 0.75 × 9 +
0.25 × 15 = 10.5; Frightened 2.25 × 2.2 = 4.95. Priced on the heavier
half (the two-debuff note): Mental 13 (roster) **94%**, 12 **108%**, 11
**121%**; both at full 139-178%.

### Shugen School - Arrow Finds Only Mist (T168, Level 3)

The archive's Slip Through Reality (Pass A/C, L3), nearly as written;
"as though it were Countered" (an old term) became "the attack no longer
targets you."

> *1 AP - Interrupt (an attack is declared against your Dodge Defense,
> before the attack flip is made).* Teleport up to [half your
> Meditation Skill Total] meters. The attack no longer targets you.

Prereqs Meditation 4. Level 3, Target 9, Med ST 7. Negates one attack:
~60% to hit × ~4 net (7 damage − 3 Resist) × 4 = ~9.6; no Harried from
it +1; 3 m teleport × 0.55 = +1.65; 1 AP −2.75. **~9.5, ~106%**, a bit
more against attacks that carry riders.

### Demon School - Blood Answers Blood (T169, Level 3)

The archive's Empowered Blood (a Brilliant counter when an adjacent
attacker makes you lose Health), kept by the designer as a Demon counter
and made pure Meditation. Your blood becomes theirs: Bleeding equal to
the Health you lost.

> *1 AP - Interrupt (a creature's attack makes you lose Health, after you
> lose it).* The attacker, if within [Meditation Skill Total] meters.
> Make a Meditation attack against the target's Vital Defense. If it
> hits, it deals 2 + [Mind] Shadow damage and the target gains stacks of
> Bleeding equal to the Health you lost, up to [half your Meditation
> Skill Total].

Prereqs Meditation 4. Level 3, Target 9, Meditation +7, cap 3. War Magic
damage as the mirror baseline; the attack at 1 AP instead of 2 is
+2.75; enemy Bleeding at 3 stacks is 10 (4 at 2 stacks = 8), × P. A
Level 3 hit costs you ~3+, so it usually reaches the cap: Vital 14
(roster) 90%, 13 99%, 12 107%; with 2 Health lost, 78-92%. An Unarmed
version at Level 3 was 138-162%, and 104-129% at Level 4; at Level 2
this version was 118-161%.

## Styles pass — the live Styles, one at a time

Budget: a Style is worth **Level × 3 per encounter** (Level × 6 per
day), same as any Technique: 6 at Level 2. The first passes below were
priced against 12 by mistake (the per-day figure, from an earlier draft
of the Chainbreaker note) and are corrected in "Budget correction"
further down. Always-on effects that ride your own attacks use
`balance.md`'s **1.25 attacks/turn** baseline: × 5 rounds = **6.25
attacks per encounter**.

### Ritual Magic (T099) — wording only

Kept as a Style (letting the party's hands pay for one caster's Spells
is rule-breaking, and dangerous next to anything else that boosts
card-scaled Spells). Reworded to "When you would discard cards for one
of your Spells..." and tagged Sorcerer/Theurgist only.

### Lawman's Hand (T128) — Level 1 → 2, now a Slowed Style

Was "no Bad Luck on non-lethal attacks": too narrow to take a Style
slot, and Bounty Hunter's Blade (I089) already does the same. Per the
designer, the base non-lethal rule stays (Bad Luck, Downed creature is
incapacitated), and the Style's user just gets it free: "Creatures you
Down can be left incapacitated instead of killed." Priced at 0, per the
penciled "niche tools should be frictionless" rule in RULES_DESIGN.md.

> When one of your damaging attacks hits, the target gains Slowed 1 +
> [Spades]. Creatures you Down can be left incapacitated instead of
> killed.

Any damaging attack counts, spells included.

**Price.** 6-8 damaging attacks per encounter at ~60% to hit = 3.6-4.8
hits, 4.2 typical. Per the designer, assume the user applies other
Slowed too: half the hits land on a fresh target, half on one already
at 1-2 stacks. Marginal value of stacks off the Slowed table (1.1 /
3.3 / 6.6 / 11), with 1 + [Spades] = 1 stack 75%, 2 stacks 25%:

| Target's stacks | +1 stack | +2 stacks | 1 + [Spades] |
|---|---|---|---|
| 0 | 1.1 | 3.3 | 1.65 |
| 1 | 2.2 | 5.5 | 3.03 |
| 2 | 3.3 | 7.7 | 4.40 |

Per hit: 0.5 × 1.65 + 0.5 × (3.03 + 4.40)/2 = **2.68**. Per encounter:
9.7 / **11.3** / 12.9 at 3.6 / 4.2 / 4.8 hits, against 12 = 80% /
**94%** / 107%. Area spells give several stacks per cast, but each on a
different target at the flat rate, so a cone every turn (4 casts × 2
targets) lands in the same range rather than above it.

Plain Slowed 1 was 8.1 typical: 135% at Level 1, 67% at Level 2. The
Spades suit at Level 2 was the best fit. Medicine 3 prereq to match.
Tagged Duelist, Guardian, Rogue.

### Disciple of the Flowing Hand (T129) — unchanged numbers

Bad Luck on an enemy attack flip = 2.2 (Locked card math). A
front-line monk eats ~4-8 attacks per encounter (6 typical), ~80% of
them against Dodge/Parry: 4.8 × 2.2 = **10.6** typical (7.0-14.1).
Unarmored Condition is a giveback, +0.8 to Target: 12.8. **83%**
typical (55-110%). Fits at Level 2 as-is. Kept generic rather than
made a Snake School Style (Snake has Infinite Coiling in the backlog);
tagged Monk, Rogue. Fluff reworded to drop the loose "style".

### Furious Rage (T130) — Bleeding on a hit only

> You can't Parry. If one of your attacks hits, the target gains
> Bleeding. Ignore your stacks of Taunted and Frightened, and any
> penalties from being Wounded.

**Target.** Giving up Parry is a giveback, +Target. Per the designer a
Barbarian uses a heavy weapon, so Parry sits only ~2 over Dodge (Melee
over Acrobatics points). 4.8 attacks vs Dodge/Parry × 2/13 = 0.74 extra
hits × 2.5 net damage × 4 = **+7.4 to Target**: 12 + 7.4 = **19.4**.

**Value.**
- Bleeding: 6-8 attacks at ~60% = 4.2 applications × ~3 each (4 fresh,
  tapering on a focused target) = **12.6**. The old "hits or is
  Parried" trigger landed ~90% of attacks (enemies mostly defend with
  Parry) for ~19, which put the Style at ~124%.
- Ignore Taunted/Frightened: ~1-2 stacks per encounter × 2.2 = **3**,
  priced at the rate enemies should reach after the pending "threaten
  through mechanics" rework (balance.md), above today's.
- Ignore Wounded: per the designer, Wounded comes up in ~1/3 of fights
  for about half of them (~2 rounds). Its full penalty is ~8.5/round
  (Bad Luck on ~2 attacks 4.4, -2 Defenses 1.85, -2 Speed 2.2), ~5.7
  per encounter, but Wounded clears on any healing, so the value is the
  cheaper way out: a card + ~1 AP heal (~5.5) × 1/3 = **~2** (same
  cost-of-avoiding logic as Cover).

17.6 / 19.4 = **~91%**. Kept at Level 2 so Barbarian has a Style below
Follow Through's Level 3. "While in this Style" dropped as redundant.

### Budget correction (2026-09-29)

Caught by the designer: Styles get Level × 3 per encounter, so 6 at
Level 2, not 12. Rechecked everything above against 6 and 6.25 attacks
per encounter (hits at ~60% = 3.75):

| Style | Value | Budget | Result |
|---|---|---|---|
| Lawman's Hand (Slowed 1 + [Spades]) | 3.75 × 2.68 = 10.1 | 6 | 168% |
| Disciple of the Flowing Hand | 4.8 × 2.2 = 10.6 | 6.8 | 156% |
| Furious Rage | 11.25 + 3 + 2 = 16.25 | 13.4 | 121% |
| Hand of Chaos | 6.25 × ~1.0 | 6 | ~104% |

**Lawman's Hand**, kept at Level 2 per the designer, now once per turn
with no suit:

> The first time each turn one of your damaging attacks hits, you may
> Slow the target once. Creatures you Down can be left incapacitated
> instead of killed.

At 1.25 attacks/turn, 75% of turns have one attack and 25% two, so a
turn lands at least one hit 0.75 × 0.6 + 0.25 × (1 − 0.4²) = **0.66**
of the time: 3.3 hits × 1.93 per stack (half on already-Slowed targets)
= **6.35, 106%**. The once-per-turn limit also stops an area spell from
Slowing several targets at once. Uncapped plain Slowed would be 7.2
(120%).

**Disciple of the Flowing Hand** moves to Level 3 (Acrobatics or Brawl
4): 10.6 against 9 + 0.8 unarmored = 9.8, **108%**. Players pick Dodge
or Parry per attack, so narrowing the trigger to one Defense wouldn't
cut anything.

Furious Rage is pending the designer's pick.

### Hand of Chaos (T131) — on rate at Level 2

> When you make an attack, Sift 1 card and add its suit to that
> attack's suit pool.

Per attack: the extra suit in the pool raises P(at least one match)
from 25% to 44%, 0.191 × 2 per Extra Success = **0.38** (attacks
always use Extra Successes, so no 50% discount); [Suit] riders gain
0.25 of a rider on about half of attacks, ~**0.15**; the Sift ~**0.5**
(estimate: the Locked 0.60 is for a once-per-day Sift, and this one
fires ~11 times a day; not simulated). ~1.0 × 6.25 = **~6.3, ~104%**.
Wording tightened to name the pool.

### Furious Rage (T130) — reworked around one mechanic, Level 2

Per the designer, Barbarian gets two Styles with separate benefits: this
Level 2 one beats armored, shield-using tanks, and a Level 4 one handles
the charge-in fantasy. Bleeding skips Resist entirely, and triggering on
a Parry means a shield doesn't stop it, so the Level 2 is just that:

> You can't Parry. If one of your attacks hits or is Parried, the
> target gains Bleeding.

The Wounded and Taunted/Frightened immunities moved to the Level 4.

**Price.** Target 6 + 7.4 (can't Parry, heavy-weapon gap of 2) = 13.4;
7.2 + 7.4 = 14.6 with the proposed 1.2× Style premium (below). Enemies
mostly defend with Parry, so the trigger lands ~90% of 6.25 attacks =
5.6 applications. A killing blow's Bleeding is wasted: ~1 Down per
encounter, and a Parried attack never Downs, so 4.6 useful applications
× ~3 (4 on a fresh target, tapering as stacks build) = **13.9**. **104%**
at the plain budget, **95%** with the premium.

**The 1.2× Style premium** (+Target: Style Target = Level × 3.6 per
encounter), confirmed by the designer 2026-09-29 and logged in
`balance.md`. Styles are exclusive with each other, which is something
the player gives up, and the premium keeps a second Style from being a
waste of XP. With it, the earlier passes land a little under: Lawman's
Hand 6.35 / 7.2 = 88%, Hand of Chaos 6.3 / 7.2 = 87%, Disciple 10.6 /
11.6 = 91%.

### Warpath (T170, new) — Level 4 Barbarian Style

The charge-in fantasy, with nothing shared with Furious Rage but "can't
Parry". Per the designer: no flat damage, immunity to the things that
would stop you, and most of the budget in Vigor from Downing creatures,
so a Barbarian can reuse one big Technique mid-fight.

> You can't Parry. Ignore your stacks of Taunted and Frightened, and any
> penalties from being Wounded. When you Down a creature, gain 3 Vigor
> lasting for the encounter, and each enemy within 3 meters of you gains
> Frightened.

**Price.** Target 14.4 + 7.4 (can't Parry) = **21.8**.
- Ignore Taunted/Frightened: **3** (post-rework rate).
- Ignore Wounded: **2** (the heal it saves).
- Frighten on a Down: ~1.5 other enemies within 3 m × 2.2 = **3.3**. A
  flat single stack rather than a suit, since it isn't clear which card
  a Down would flip.
- Vigor: 4.5/point × ~1 Down per encounter. The rest of the budget,
  13.5, buys exactly **3 Vigor** (enough to refund a Level 3
  Technique). **21.8 / 21.8 = 100%.** Two Vigor would be 79%.

More Downs means more Vigor (9 from three Downs), but that's the mob
fight this Style is for, and unspent Vigor is lost at the encounter's
end, so no cap. Considered and dropped along the way: +1 damage after
losing Health (the designer doesn't want flat damage), and immunity to
Crippled/Slowed.

### Indomitable Phalanx (T132) — Guardian only

Harried is 1/stack; every attack you defend with Dodge/Parry Harries
you once, cleared at the end of your turn, so ignoring 2 saves 0 on the
first attack between your turns, 1 on the second, 2 on each after. At 2
attacks a round that's 5 per encounter (69% of 7.2); a 2-3 mix is 10
(139%). Only a Guardian drawing fire gets anything from it, so it's
tagged Guardian only, with Melee or Brawl 3, Insight 2 (a shield wall,
not footwork). Unchanged at Level 2. Doesn't conflict with Oak Draws
the Lightning, which ignores all Harried for 2 rounds as an Encounter
Technique.

### Placeholder's Lengthy Ley-weaving (T133) — unchanged, Level 2

Per the designer: keep the name (see RULES_DESIGN.md's Placeholder
naming convention), keep adjacent Techniques included. It's meant as a
generally useful early pickup, not a powerhouse. War Magic, Healing
Magic, Spirit Blessing, From the Brink of Death, Firefly Dies in the
Hand and Thief Empties the Vessel are all adjacent-only, so for most
casters this mainly turns their staple attack/heal into a 4 m one.

Priced like Reaching Weapon's Range (permanent), **3.44/meter per
encounter** (0.55 × 6.25 uses). Typical caster, ~60% of casts
adjacent: 0.6 × 3 × 3.44 = 6.2; the other 40% already reach [Skill
Total] meters, and +3 m only matters ~30% of the time: 0.4 × 3 × 3.44 ×
0.3 = 1.2. **7.4 against 7.2, ~103%.** Pure War Magic Sorcerer 10.3
(~143%, accepted on the same grounds as Reaching Weapon's 115%); only
long-range spells 3.1 (~43%). The 60%/30% splits are estimates, not
simulated. Firefly/Thief's extra damage partly pays for standing in
melee, which this lets a Demon caster skip; accepted per the designer.

How Range applies to adjacent targets is now spelled out in the
glossary's Range entry rather than on the card.

### Lion School - Eternal Riposte (T134) — Counterattack keyword, Level 2

> When you Parry an attack, you may Counterattack the attacker as a 0
> AP Interrupt.

The old (a) free weapon attack / (b) 1 AP Technique options became the
new **Counterattack** glossary keyword (a weapon attack, or a Technique
of up to 2 AP that makes a weapon attack against only that creature),
so a Duelist can Battle Maneuver instead of just swinging. "Parry an
attack" already means an attack against your Parry misses (rulebook,
attack section), so the trigger wording didn't need changing.

**Target.** 7.2 + the empty off-hand (Condition: one-handed non-shield
weapon, other hand empty). Priced as giving up a shield, since Parry is
the Style's trigger: 4.8 attacks × 2/13 × ~3 net damage × 4 = **+8.9 to
Target**, 16.1. (A two-hander's +1 damage would be ~15.)

**Value.** ~4.8 attacks against Dodge/Parry per encounter, ~45% miss
against Parry = 2.2 triggers × an autoswing (5.5) = 12.1; the Technique
option adds a little, ~13. **~81%.** Considered and dropped: both
options at 1 AP (6.05, ~38% once the off-hand was priced in), and
adding Good Luck to the counter (~114%). Per the designer the off-hand
allowance is probably a bit generous, so landing under is right.

The old, unused "Countered" glossary keyword was renamed **Negated** at
the same time, so it doesn't read as related to Counterattack.

### Shugen School - Spirit Hands (T135) — mirrors Shugen, Level 2 → 3

> Your Unarmed weapon attacks deal Brilliant damage and are made against
> the target's Mental Defense. If an attack would already do both, it
> has Good Luck instead.

The old version (Physical → Brilliant only) did nothing for Shugen's own
Unarmed Techniques, which already deal Brilliant vs Mental. Per the
designer, every Unarmed attack now fights like a Shugen one, and the
ones that already do get a different bonus.

**Per attack.** Brilliant conversion 2.0 (Locked weapon rate). Mental
instead of Dodge/Parry: priced at 1-2 below the enemy's better of the
two, +1.5 to hit = 1.5/13 × ~4 net damage × 4 = +1.85, minus the ~1
Harried an attack against Dodge/Parry would have given = **+0.85**.
Converted attack **2.85**; already-Shugen attack with Good Luck **2.4**.

**Per encounter** (6.25 attacks): autoswing/Bear/Snake 17.8, half
Shugen Techniques 16.4. Target 10.8 + 8.9 empty-hands allowance (the
flagged-generous shield value) = **19.7: 90% / 83%**. At Level 2 (16.1)
it was 111% / 102%. Considered: Slowed instead of Good Luck (doesn't
fix the autoswing case), and dropping the Mental retargeting (loses the
point).

### Tiger School - Storm of Blades (T136) — plain extra attack, Level 2

> Once per round, after you make an attack with one of your weapons,
> you may spend 1 AP to make an attack with your other weapon against
> the same target.

Target 7.2 + 8.9 dual-wield allowance (giving up a shield, the
flagged-generous value) = 16.1. Attack + extra = 3 of 4 AP, so ~5 uses
per encounter, each an autoswing (5.5) for 1 AP (2.75) = 2.75: **13.75,
~85%.** The old version copied the first attack's ability effects,
Encounter Techniques included: with 2 of 5 rounds copying a Level 3
Technique (9 − 2.75 = 6.25 each) it was ~129% at Level 2. Per the
designer, that version is parked in IDEAS_BACKLOG.md for a Level 3-4
Tiger Style.

**Storm of Blades, revised (2026-09-30).** Per the designer, the
Technique-copying version is the better one, as a Level 3-4 Style, so
T136's original text is back and it's queued for review at the end of
the Styles pass. A new, simpler Level 2 Tiger Style built on Harried
takes the low slot. The dual-wield allowance is also smaller than
assumed above: a heavy weapon plus a light one is the best setup, and
the light weapon's Weapon Defense 1 means only 1 Parry is given up
against a shield: 4.8 × 1/13 × ~3 × 4 = **~4.4**, not 8.9. With that,
the copying version is ~137% at Level 3 (20.75 / 15.2) and ~110% at
Level 4 (20.75 / 18.8), before accounting for it copying higher-Level
Techniques at higher Levels.

### Eagle Eyes (T137) — Level 3 → 1

Good Luck twice = 2.4 + ~1.2 (the second stack is worth about half) =
3.6 per attack, less the 1 AP (2.75) = ~0.85 per use, ~1 on a big
Technique attack; ~5 uses per encounter = **~4.25**. Was 39% of a
Level 3 budget; at Level 1 (3.6) it's **~118%**, and counting Archery
as a narrow Skill would bring it closer to 100%. Acrobatics or Archery
2. An always-on "your ranged weapon attacks have Good Luck" (15, ~104%
at Level 4) is the candidate juiced-up Archer Style for the coverage
check.

### Tiger School - Rending Claws (T171, new) — Level 2 Tiger Style

> *Condition: you are wielding two non-shield weapons.* When one of your
> weapon attacks hits or is Parried, the target gains 2 + [Diamonds]
> stacks of Harried.

The designer's pick for Tiger's low-Level Style: two weapons wearing a
guard down. Built like Numbing Edge (I246, the same effect on one
Masterwork weapon, 105%). Target 7.2 + 2.2 dual-wield allowance =
9.4. 6.25 attacks × (60% hit + ~20% Parried) = 5 triggers × 2.25
stacks × 1/stack = **11.25, ~120%**. (First written against the
unhalved 4.4 allowance, ~97%; corrected 2026-10-02.) Stacking with Numbing Edge just
runs into Harried's cap of 6 sooner; no rule needed.

### Follow Through (T138) — Level 3 → 1, any melee weapon

> When one of your melee weapon attacks Downs a creature, you may
> immediately make an attack with the same weapon against another
> creature adjacent to it.

~1 Down per encounter, another enemy adjacent to it and in reach about
half the time: 0.5 × 5.5 (a free autoswing) = 2.75, ~3 with the
occasional chain. Was ~28% of Level 3. At Level 1 (3.6): **~83%**. Per
the designer, the two-handed Condition had no balance reason behind it
(a two-hander's +1 damage already pays for its hands), so it's open to
any melee weapon; ranged is left out since "the next one in line"
doesn't read for a shot. Brawl or Melee 2, tagged Duelist, Barbarian,
Guardian, Monk.

### Inexhaustible Guardian (T139) — once per round, no shield Condition

> Once per round, when you Parry an attack, you may gain Protected.

A Guardian drawing ~2 attacks a round, about half missing against
Parry, got ~5 Protected an encounter uncapped (15, ~139% of 10.8). Once
per round: P(at least one Parry in a round) = 1 − 0.5² = 0.75, 3.75 × 3
= **11.25, ~104%**. The shield Condition was worth ~0 (a shield pays
for its own hand), so per the designer it's gone and any archetype can
take it; still tagged Guardian. Prereqs Brawl or Melee 4, Might 3
(Might is the Guardian secondary Skill; Indomitable Phalanx moved from
Insight 2 to Might 2 to match).

Lawman's Hand reworded to the new standard ("Once per round, ... you
may Slow the target once"); same price.

### Overchanneling (T140) — unchanged, Level 3

Per the designer, this is the caster's heavy two-handed weapon: +1
damage for giving up Parry, the same trade a heavy two-hander makes
against a shield. It's one of the few places a flat damage bonus is
fine, and it's a Style (not a free passive) for exactly that reason. A
Sorcerer rarely Parries, but a spellblade with some Melee and a shield
can, so "can't Parry" is a real cost for hybrids.

~80% of 6.25 casts deal damage, ~60% hit: 3 hits × 4 = **~12, ~111%**
of 10.8 for a single-target caster; area spells run hotter (+1 per
target hit). A Monk using pure-Meditation attacks gives up an Unarmed
Parry for it, which is their call. Wording tidied only. Spellblade
Styles to come after this pass.

### Empty off-hand allowance settled at half a shield (2026-09-30)

`balance_weights.csv` already had a "+2 to Target" both-hands-empty
premium from the Martial Schools pass, which I missed. It's in the
weapon model's raw points; per encounter a shield's +2 Parry is ~8.9.
Per the designer: split the difference, **~4.5 for a shield, ~2.2 for
dual-wielding.** Rechecked:

| Style | Value | New Target | Result |
|---|---|---|---|
| Eternal Riposte (L2) | ~13 | 7.2 + 4.5 = 11.7 | ~112% |
| Spirit Hands (L3) | 16.4-17.8 | 10.8 + 4.5 = 15.3 | ~108-117% |
| Rending Claws (L2) | 11.25 | 7.2 + 2.2 = 9.4 | ~120% |

### Demon School - Hands of Defilement (T172, new) — Demon's Spirit Hands, Level 3

> *Condition: your hands are empty.* Your Unarmed weapon attacks deal
> Shadow damage and are made against the target's Vital Defense. If an
> attack would already do both, the target gains Bleeding if it hits.

The backlog draft (Unarmed hits give Vulnerable, plus the designer's
Bleeding) came to ~152% at Level 2; Bleeding alone was just Furious
Rage, Vulnerable alone ~57%. Per the designer, it's now built exactly
like Spirit Hands, so each supernatural School has a signature Style:
every Unarmed attack fights like that School, and the School's own
attacks get its trademark (Shugen Good Luck, Demon Bleeding). Oak can
get the third later (Physical vs Vigilant, Protected-flavored rider).

Converted attack 2.85 (2.0 Shadow conversion + 0.85 for Vital over
Dodge/Parry); Demon attack 0.6 × ~3 Bleeding = 1.8. Half Demon
Techniques: 6.25 × 2.325 = **14.5**; autoswing-heavy 17.8. Target 10.8
+ 4.5 = 15.3: **~95% / ~116%**, matching Spirit Hands. Vulnerable
dropped; Demon's Techniques already carry it.

## Incoming attacks per PC — simulator check (2026-09-30)

Run to settle how many attacks a character takes per fight, which every
Style that triggers on being attacked is priced from. Level 2 versions
of nine sample PCs (+50 XP, 125 total; Felix benched), weapon Defense
now in Parry (Browndog's Shield +2), Level 2-3 enemies = the Level 1
mixed roster's four archetypes at the higher Level with the same
HealthBonus=2. Movement on, 3000 fights each. `enemy_sim/
incoming_attacks.py` reproduces it.

| Party | vs | Win | Rounds | Attacks on party | Most-hit PC | Least-hit PC |
|---|---|---|---|---|---|---|
| Hilde/Browndog/Carrick/Sable L1 | L1 | 99.6% | 5.5 | 9.9 | Hilde 5.6 | Carrick 0.5 |
| same, L2 | L2 | 93.4% | 8.0 | 15.5 | Hilde 5.8 | Browndog 2.4 |
| same, L2 | L3 | 42.0% | 9.6 | 21.8 | Browndog 7.6 | Sable 3.4 |
| Rook/Jackal/Wren/Hanforth L1 | L1 | 90.6% | 7.8 | 15.1 | Hanforth 5.4 | Wren 1.4 |
| same, L2 | L2 | 88.6% | 10.5 | 20.4 | Jackal 6.9 | Wren 3.2 |
| same, L2 | L3 | 24.0% | 11.3 | 26.7 | Hanforth 10.4 | Rook 3.7 |
| Hilde/Browndog/Beornhard/Hanforth L1 | L1 | 97.8% | 7.9 | 15.6 | Hilde 7.9 | Beornhard 1.3 |
| same, L2 | L2 | 99.2% | 8.2 | 16.2 | Hilde 8.2 | Beornhard 0.9 |
| same, L2 | L3 | 57.8% | 14.3 | 30.3 | Browndog 9.1 | Hanforth 6.6 |

Parries per fight: Browndog (Shield) 0.8-1.2 at an even Level, 2.4-3.2
a Level up; Hilde 1.2-1.8. Every enemy Action in the sim targets Dodge
or Parry, so "vs Dodge/Parry" = all attacks here.

## Fight length — where the rounds go (sim, 2026-09-30)

With the enemy variety pass in, Level 2 parties against Level 2 mixes
run ~6-14 rounds. Traces show fights aren't slow to start (everyone's
attacking in round 1); **Resist eats ~4 of a party hit's ~6-7 damage**
(Level 2 enemies: Essence 3 + Light Armor 1), and the Warpriest's
Protected soaks ~20 more per fight. Each lever below is applied to both
sides equally so win rates hold (`enemy_sim/fight_length.py`, 600
fights per cell, "hp" = party HP left on a win, ± its spread):

| Change (both sides) | A/Classic | A/Warband | A/Horde | B/Classic | B/Warband | B/Horde |
|---|---|---|---|---|---|---|
| none | 94% 8.1r 54±18 | 98% 8.6r 69±13 | 94% 6.2r 62±15 | 88% 10.3r 60±19 | 75% 13.9r 64±16 | 87% 9.1r 62±17 |
| damage +2 | 87% 5.5r 52±21 | 98% 5.4r 67±17 | 90% 4.6r 56±19 | 87% 5.6r 62±22 | 86% 6.4r 66±21 | 89% 4.8r 64±23 |
| Resist −2 | 88% 5.5r 54±19 | 98% 5.5r 67±17 | 92% 4.5r 56±19 | 85% 5.7r 63±22 | 84% 6.1r 70±20 | 90% 4.7r 63±21 |
| damage +1, Resist −1 | 88% 5.4r 53±19 | 97% 5.5r 68±16 | 89% 4.6r 56±18 | 85% 5.7r 63±21 | 87% 6.1r 70±20 | 90% 4.7r 65±21 |
| Health −4 | 85% 7.1r 49±20 | 95% 7.9r 63±16 | 80% 5.8r 57±18 | 84% 7.9r 63±19 | 72% 10.6r 70±17 | 79% 7.3r 66±17 |

Anything that raises net damage per hit by ~2 lands fights at ~5-6
rounds with win rates within a few points, and the spread of leftover
HP widens a little (±18 → ±21), i.e. slightly swingier. Cutting Health
barely shortens fights and costs more win rate. Not adopted yet.

## Enemy margin — PC-modeled enemies (sim, 2026-09-30)

Per the designer: model enemies after player options so they read
intuitively, benchmark them so the party wins most or all fights while
spending resources, and aim for ~5 rounds. Every lever has to be a real
stat - no fudge numbers; if more damage is needed, every weapon's and
damaging ability's base goes up for everyone.

**Projection model** (`enemy_builder_pcstyle.py`): an enemy's Stats are
a PC's typical spread (chargen shape plus the Tier XP table: 3/2/2/1/1,
4/3/2/1/1, 4/4/2/2/1, 5/4/2/2/1, 5/4/3/2/1 at Levels 1-5), ordered by
archetype (`StatOrder`); damage comes from the players' weapon/spell
table (Heavy 1H 4 + Body, 2H Heavy 5 + Body, Light Bow 3 + Cunning,
spells 2 + Mind, a Shield's +2 Parry); Resist is Essence plus the
players' armor table, worn by archetype (Heavy knight, Medium brute and
Warpriest, Unarmored casters). At full PC strength with Health 15 the
enemies win most attacker fights (party A 12-27% against Classic/
Warband/Horde) - a mirror match, as expected.

**Guaranteed effects**: Shield Ally and Mend Ally never miss, so they
grant what an enemy attack delivers on average, misses included - ~1.6
Health at Level 1, ~2.1-2.6 at Level 2 - so **2** at Levels 1-3
(`GUARANTEED_STACKS`), down from 3.

**Margin sweep** (`enemy_sim/margin_sweep.py`, Level 2 parties A/B/C vs
Level 2 mixes, 300 fights each; win% / rounds):

| Enemy build | Classic | Warband | Horde | Coven | Chapel |
|---|---|---|---|---|---|
| PC-modeled, Health 15 | 27-74% / 8-12 | 12-58% / 11-17 | 24-76% / 6-9 | 78-99% / 6-11 | 93-100% / 8-12 |
| Health 10 | 67-94% / 5-7 | 37-87% / 8-12 | 76-94% / 5-7 | 97-100% / 4-6 | 98-100% / 6-8 |
| Stats one Level behind | 56-97% / 7-11 | 31-81% / 9-15 | 47-97% / 6-9 | 99-100% / 5-6 | 98-100% / 7-9 |
| **Health 10 + Stats one Level behind** | 85-100% / 4-7 | 70-96% / 5-10 | 89-98% / 4-6 | 100% / 4 | 100% / 5-6 |
| ...+ all weapons +1 | 90-99% / 3.5-5 | 86-98% / 4-6 | 86-97% / 3.5-5.5 | 100% / 3-4 | 100% / 4-6 |
| ...+ all weapons +2 | 90-99% / 3-4 | 92-99% / 3-5 | 78-96% / 3-4.5 | 97-100% / 3-4.5 | 99-100% / 3.5-5 |

**Adopted as the sim default: Health 10 (a PC's base, no Toughened Body)
and the Stat spread of a PC one Level behind** (`ENEMY_HEALTH_BASE`,
`ENEMY_STAT_LAG`). Skill tiers (accuracy, Defenses) stay at the enemy's
own Level. The "+1 to every weapon" row hits ~5 rounds with 86-99% wins
and 64-80% party HP left in the attacker mixes; it's a rules change
(weapon table, spells, damaging Techniques), so it's held for the
designer. Coven and Chapel are still too easy: their casters are
single-attack (Guarded/Aimed Shot) and two of Chapel's four don't deal
damage.

## Styles in the simulator (2026-10-01)

`enemy_sim/style_compare.py GROUP 600`: each Style on a party of four
copies of the carrier (all carrying it), against the four current Level 2
mixes, priced on a ladder of +1/+2 Health on every PC at THE TABEL's 4
Value per Health, against the Style budget of Level × 3.6.

Two earlier attempts were too noisy to use. Both put the Style on one
carrier in a mixed party, first unpaired and then with paired seeds. One
PC's Health changes who Challenge protects, who Assassins chase and who
gets healed, so even paired fights split apart from turn 1, and the
Health ladder wasn't monotonic. With four copies the ladders came out
clean.

| Style | Level | Carrier | Worth (Value) | Target | Share |
|---|---|---|---|---|---|
| Indomitable Phalanx | 2 | Browndog | +8.0 | 7.2 | 111% |
| Hand of Chaos | 2 | Carrick | +6.8 | 7.2 | 94% |
| Inexhaustible Guardian | 3 | Browndog | +7.3 | 10.8 | 68% (on target for Level 2) |
| Overchanneling | 3 | Beornhard | +1.8 | 10.8 | 16% |
| Lawman's Hand | 2 | Hilde | 0.0 | 7.2 | not measurable (see below) |
| Furious Rage | 2 | Hilde | −10.0 | 7.2 | net loss |

- **Phalanx and Hand of Chaos are on budget.** Phalanx had been flagged
  as probably weak; the sim says it isn't.
- **Inexhaustible Guardian prices like a Level 2 Style.** Browndog
  already runs it at Level 2.
- **Overchanneling comes out far under its Level.** The +1 damage only
  applies to War Magic casts, which run out partway through a fight,
  while losing Parry (13 → Dodge 10) lasts the whole fight. Caveat: four
  Beornhards win easily (78% Health left), which compresses the scale,
  so read it as "well under" rather than an exact figure.
- **Furious Rage is a net loss as written.** Losing Parry costs a 2H
  fighter about 3 Defense against every melee attack (Hilde: Parry 15 →
  Dodge 12). One Bleeding per hit or Parry doesn't make that back.
- **Lawman's Hand can't be measured here.** In 200 fights a Slowed enemy
  took a move action only twice, because once enemies reach melee they
  never move again. The sim has no disengaging, chasing or
  repositioning, which is where Slowed pays off.

**Follow-up (designer, 2026-10-01): Inexhaustible Guardian and
Overchanneling moved to Level 2.** Against the Level 2 budget of 7.2,
Guardian's measured +7.3 is right on target. Overchanneling's +1.8 is
still well under, read loosely given the saturated four-caster party.
Prereqs dropped to the Level 2 pattern (a main Skill at 3, a secondary at
2):
- Guardian: (Brawl or Melee) 3, Might 2, matching Indomitable Phalanx.
- Overchanneling: (Sorcery or Meditation) 3.

The rest of the Styles pass goes back to value estimates. The simulator
can't see positioning (Slowed, kiting) and needs four-copy parties to
read a single Style at all.

### Tiger School - Storm of Blades (T136) — re-estimated, Level 3 (2026-10-02)

> *Condition: two non-shield weapons.* Once per round immediately after
> you make an attack with one of your weapons (before anything else),
> you may spend 1 AP to make an identical attack with your other weapon,
> applying any ability (but not weapon) effects from the initial attack.

The 9/30 estimate (137% at Level 3, 142% at Level 4) assumed the copy
duplicated a Technique of the Style's own Level. Per the designer, a
player rushing this Style copies their own Techniques, mostly Level 2
and smaller for most of the game (balance.md, "Effects that use other
Techniques"). A Level 2 copy is worth 6 − 2.75 (1 AP, off Value) = 3.25,
against 2.75 for a plain extra attack, so copying adds only about 0.5
Value per copy.

About 5 uses per encounter: 3 plain (3 × 2.75 = 8.25) + 2 copying a
Level 2 Technique (2 × 3.25 = 6.5) = **14.75**. Target = Level × 3.6
**+2.2 to Target** (the dual-wield allowance, a giveback for giving up
one point of a shield's Parry; first written with the unhalved 4.4,
corrected 2026-10-02):

| Level | Target | Share |
|---|---|---|
| 2 | 9.4 | ~157% |
| 3 | 13.0 | **~113%** |
| 4 | 16.6 | ~89% |

Treat these as a ceiling. Every attack involved is a one-hander's, about
a point of damage under a two-hander's, which shaves the per-attack value
a little. Proposed: Level 3, text unchanged (no once-per-encounter limit
on copying needed), prereqs to the Level 3 pattern: (Acrobatics, Brawl,
or Melee) 4, Acrobatics 3. Applied per the designer.

### Snake School - Infinite Coiling (T173, new) — grapple Style, Level 2

> While you're grappling, the grapple doesn't give creatures Good Luck
> on attacks against your Dodge or Parry Defense.

Rebuilt from the backlog's Slowed version, which duplicated Lawman's
Hand and used Shugen's keyword. Snake is the grapple School, so this
makes its grapples one-sided: the Snake keeps the grapple's Good Luck
against the creature it's holding, and nobody gets it back.

A front-line monk takes ~6 attacks per encounter, ~80% against
Dodge/Parry = 4.8. A grappling build has its hold (Striking Constrictor
or the Grapple maneuver) by round 1-2 and keeps it ~70% of the fight:
3.4 attacks × 2.4 (Good Luck denied) = **8.1**. No Condition (being in a
grapple is the gate; a Condition would only add Target). Target 7.2:

| Grapple uptime | Value | Share |
|---|---|---|
| 60% | 6.9 | 96% |
| 70% | 8.1 | **112%** |
| 80% | 9.2 | 128% |

Brawl 3, Insight 2 (the Snake prereq pattern). Tagged Monk.

### Dual-wield allowance corrected to 2.2 (2026-10-02)

Rending Claws and Storm of Blades were both priced with a 4.4
dual-wield allowance, the unhalved one Parry a light weapon gives up
against a shield. `balance.md` halves it to ~2.2, same as the empty
off-hand allowance is halved. Corrected per the designer:

| Style | Value | Target | Share |
|---|---|---|---|
| Rending Claws (L2) | 11.25 | 7.2 + 2.2 = 9.4 | ~120% |
| Storm of Blades (L3) | 14.75 | 10.8 + 2.2 = 13.0 | ~113% |

Both stay as they are. Storm's figure is a ceiling anyway (one-hander
attacks run about a point of damage under a two-hander's), and the
School Styles all land around 105-120%, in line with School Styles
getting a bit extra.

### Bear School - Furious Swipes (T174, new) — every hit, Level 3

> *Condition: your hands are empty.* When one of your Unarmed attacks
> hits, you may Push the target 1 meter, and it either gains Bleeding
> or is Slowed once.

Per the designer: a Bear Style that controls and wears down opponents,
useful on any Unarmed hit rather than only off Bear Techniques, with
the Bear Condition and its premium. The old versions ("can't be
Parried", Bleeding on every hit or Parry) sat too close to Furious Rage
and are in IDEAS_BACKLOG's declined list. This one triggers on hits
only and never deals the damage Furious Rage adds.

Hands empty is giving up a shield: **+4.5 to Target**. Triggers: 6.25
attacks × ~60% to hit = **3.75 per encounter**. Per hit: Bleeding (1
stack) ~3 (the tapered rate Furious Rage used, on a focused target),
Slowed once ~1.6 (between a fresh target's 1.1 and an already Slowed
one's up to 3.3), Push 1 meter 0.9.

| Version | Per hit | Value | Level | Target | Share |
|---|---|---|---|---|---|
| Choose one of the three | 3.2 | 12.0 | 2 | 11.7 | ~103% |
| Choose two of the three | 4.6 | 17.25 | 3 | 15.3 | ~113% |
| **Push, plus Bleeding or Slowed** | **3.9** | **14.6** | **3** | **15.3** | **~96%** |

First committed as "once per round, choose two" (~105%). Per the
designer, once-per-round triggers are avoided where possible. The cap
barely bound anyway: about 70% odds of at least one hit a round gives
~3.5 triggers against 3.75 uncapped, so it only mattered for builds
making lots of extra Unarmed attacks, which Furious Rage and Hands of
Defilement already allow. The designer picked the fixed Push plus
Bleeding-or-Slowed version: the same thing on every hit, no picking two
of three each time, and a little under budget, which is where a
hands-empty Condition should land. Prereqs follow the Bear Level 3
pattern (Swatting Paw): Brawl 4, Might 3. Tagged Monk.

### Lawman's Hand (T128) — uncapped (2026-10-02)

> When one of your damaging attacks hits, you may Slow the target once.
> Creatures you Down can be left incapacitated instead of killed.

Per the designer's no-once-per-round preference. The cap barely bound:
the 9/29 pass had 3.3 capped hits against 3.75 uncapped. Same 1.93 per
stack (half on already-Slowed targets): 3.75 × 1.93 = **7.2, ~101%** of
7.2, up from 88% capped.

The cap was also there to stop area spells Slowing several targets at
once. Uncapped, a cone every turn (4 casts × 2 targets × 60%) is 4.8
stacks, but spread over different targets, so most land fresh at 1.1:
~5.3 if all fresh, ~9.3 (129%) if every one landed at the mixed rate.
The real figure sits toward the low end, so no carve-out for area
attacks.

The other two capped Styles keep their caps, since uncapping them
breaks something: Storm of Blades would turn every attack into two, and
Inexhaustible Guardian ran ~139% uncapped (a Guardian Parries a lot, and
Protected is already the smallest effect to trim to).

### Great Old Oak School - Boughs Unbroken (T175, new) — Level 2 (2026-10-03)

> *Condition: your hands are empty.* You aren't Harried from applying
> your Parry Defense with your Unarmed weapon. When one of your Unarmed
> attacks hits, choose Bleeding, Crippled, Frightened, Necrotic,
> Slowed, Taunted, or Vulnerable, then remove all stacks of it from
> yourself.

Two backlog drafts combined. Boughs Unbroken ("before each Unarmed
attack, remove 1 Crippled or Slowed") gave the cleanse, widened to Oak
Sheds Its Leaves' debuff list. Branches in the Wind ("1 AP auto-Parry
against ranged attacks") was out of date, since any weapon attack can
be Parried now; what's kept is not being Harried, which Oak already
gives in pieces (Oak Draws the Lightning, Seasons Pass the Forest). Oak
is the defensive School, and this is the only Style that keeps your
Parry from wearing down over a round.

Hands empty is giving up a shield: **+4.5 to Target**, 7.2 + 4.5 =
**11.7**.

- Harried: a front-line monk takes ~4.8 attacks per encounter against
  Dodge/Parry, and with this Style Parries all of them with Unarmed.
  Each one is a Harried stack not taken, at 1/stack: **4.8**.
- Cleanse: 3.75 hits per encounter. About half the time you have
  something to remove, worth ~2 a stack (the debuffs run 1-4 a stack
  applied fresh, and a stack removed partway through its window is worth
  less): 3.75 × 0.5 × 2 = **3.75**.

| Case | Parries | Hits with a debuff on you | Value | Share |
|---|---|---|---|---|
| Light | 4 | 25% | 5.9 | 50% |
| **Typical** | **4.8** | **50%** | **8.55** | **~73%** |
| Tank drawing attacks | 7.2 | 75% | 12.8 | 110% |

It scales with how much you're attacked, and Oak Draws the Lightning
taunts enemies onto you, so an Oak tank sits toward the high end. Still
under at the typical case.

**Topped up: all stacks of one effect (2026-10-03).** Per the designer,
the cleanse removes every stack of the chosen effect, not one stack.
You'd usually pick your worst debuff, so a useful cleanse is worth ~3
instead of ~2: 3.75 × 0.5 × 3 = 5.6.

| Case | Value | Share |
|---|---|---|
| Light | 6.8 | 58% |
| **Typical** | **10.4** | **~89%** |
| Tank drawing attacks | 15.6 | 134% |

The tank case runs hot, but that's the build piling every attack onto
itself, and a tank that cleanses and holds its Parry is the point of
the Style.

### Drunken Brawling (T176, new) — Level 2 (2026-10-03)

> When you move or Shift, each enemy you're adjacent to at any point
> during that movement is Harried. An enemy can only be Harried by this
> once per turn. ("Each creature" at first, which would have Harried
> allies too; fixed per the designer.)

Rebuilt from the archived Stance, whose "Bad Luck on Counter attacks
against you" does nothing now. Per the designer, the drunken master
staggers through a fight leaving everyone off-balance. Harried lasts
until the end of the affected creature's own turn, so weaving through
enemies sets up your own next attack and every ally who acts before
them. No Condition (footwork works with any weapon) and no Speed
halving (the Style is about moving).

The once-per-turn limit is per creature, and it's the case CLAUDE.md
keeps a cap for: uncapped, stepping back and forth for 1 AP a step
Harries every adjacent enemy again each time, up to Harried's cap of 6,
which sets up guaranteed hits for allies for almost nothing. Normal
movement never runs into it.

Target 7.2. ~4.6 moves per encounter (Speed permanent's own
moves/encounter), Harried at 1/stack:

| Creatures passed per move | Value | Share |
|---|---|---|
| 1 (moving in to attack) | 4.6 | 64% |
| **1.5 (weaving through a melee)** | **6.9** | **~96%** |
| 2 | 9.25 | 128% |

Harried twice would be ~128% at Level 2 typical, or about on budget at
Level 3; the designer went with once at Level 2. Acrobatics 3, Insight
2 (the archive's prereqs, Martial Arts dropped). Tagged Monk, Rogue.

### Doubleshot (T177, new) — ranged Flurry, Level 4 (2026-10-03)

> *Condition: you are wielding a ranged weapon.* Your ranged weapon
> attacks are made twice against the same target, with Bad Luck on
> both. Each attack applies its own effects to the target; everything
> else about the action happens once. If the attacks are made with
> Grenades, each one uses up its own Grenade.

The archive's second version (every ranged weapon attack made twice at
Bad Luck); the first was built on Full actions, which are gone. It's
the declined Flurry of Blows for ranged, and unlike Flurry it isn't
redundant: a bow is two-handed, so an archer can't use Storm of Blades.
Per the designer, it says plainly that Techniques get duplicated.

Card math, same as Flurry: a normal attack hits ~61.5%, each Bad Luck
attack ~37.4%, the second ~47.5% thanks to the first one's Harried. Two
attacks land 0.85 hits against 0.61 (1.38 times). Per plain attack
+1.7 to +2.7 (mid 2.2); a Technique's on-hit rider (~4) gains 1.5 on
top. The Condition is ~0: an archer holds the bow anyway. With no
hands-empty allowance it runs hotter than Flurry:

| Level | Target | Plain attacks | Half Level 2 Techniques |
|---|---|---|---|
| 2 | 7.2 | 192% | 258% |
| 3 | 10.8 | 128% | 172% |
| **4** | **14.4** | **96%** | **129%** |

Level 4, per the designer. Good Luck from other sources cancels the
Bad Luck, one more reason not to go lower (Eagle Eyes is a Style, so it
can't combine).

**Grenades.** Per the designer, a thrower can double them, but each
attack uses up its own Grenade. Burning through Grenades twice as fast
is the balancing cost, so there's no carve-out beyond that.

Prereqs (Acrobatics or Archery) 5, Legerdemain 4: Level 4 pattern, the
archive's Legerdemain secondary, and Acrobatics in the main slot so
throwers qualify. Tagged Archer, Rogue.

### Repeat keyword (2026-10-04)

Per the designer, effects that make an attack twice and copy its
Technique's effects now share one glossary keyword, Repeat, instead of
each Style restating the edge cases (AP and Encounter uses spent once,
effects on you once, a Grenade used up per attack, no Repeating a
Repeat). The Repeat isn't tied to the original weapon; it uses any
weapon you're wielding that could make the attack. Storm of Blades,
Doubleshot and Battle Maneuver's Flurry Feature now use it. Wording
only; no prices change.

### Counterattack renamed Opportunity Attack (2026-10-04)

Per the designer: its three users don't all answer an attack (Eternal
Riposte after a Parry, Magehunter on a spell, Parting Shot on someone
leaving your reach), so the keyword is now Opportunity Attack.
Magehunter and Parting Shot, which spelled the same rule out in prose,
now use it. The glossary entry says the 2 AP cap covers a plain weapon
attack as well as a Technique, and only the base cost counts: extra AP
another effect lets you spend on top (Eagle Eyes) doesn't. Wording
only; no prices change.

### Lend Bulwark (T178, new) — bodyguard Style, Level 2 (2026-10-04)

> When an ally adjacent to you is the target of an attack that could be
> Parried, before the flip, you may have the attack made against your
> Parry Defense instead.

Rebuilt from the archived Lend/Group Bulwark (an adjacent ally gets
your shield's Defense to Parry and you can't Parry with it). That
version skipped casters (no Parry) and archers (Dodge), stacked with an
ally's own shield, and came to ~47%: ~3 attacks × 1.85 = 5.5 Value
against 7.2 + 4.4 (losing ~1 Parry is a giveback, +Target) = 11.6.

The rework lets the tank take the attack on their own Parry. Harried
lands on whoever applied their Defense, so stepping in costs you a
point of Parry against later attacks that round; that's the trade. No
Condition: a shield is what makes your Parry worth borrowing, but a
shield pays for itself (see Inexhaustible Guardian).

Target 7.2. Level 2 sample party: Browndog's Parry 18 against Carrick,
Sable and Hilde's 15, Wren's 13, Beornhard's 10. Each attack taken over
is worth gap/13 × 3 net damage × 4, less ~1 for the Harried stack. ~3
attacks taken over per encounter (an ally takes ~4, adjacent ~75% of
the time):

| Typical gap | Value | Share |
|---|---|---|
| 3 (guarding a fighter) | 5.3 | 74% |
| **4** | **8.1** | **~112%** |
| 5 (guarding a caster) | 10.8 | 151% |

It's worth most next to the most fragile ally, which is the play it's
for. (Brawl or Melee) 3, Might 2, matching the other Guardian Styles.
Tagged Guardian.

**Only attacks that could be Parried (2026-10-04).** Per the designer,
you can't step in front of an attack the ally could only Dodge, like
most spells. Assuming ~75% of the attacks on an adjacent ally could be
Parried (enemy weapon attacks; enemy casters mostly go after Dodge,
Vital or Mental), that's ~2.25 attacks taken over, not 3:

| Typical gap | Value | Share |
|---|---|---|
| 3 (guarding a fighter) | 4.0 | 55% |
| **4** | **6.1** | **~84%** |
| 5 (guarding a caster) | 8.1 | 113% |

Under at the typical case now, but still on budget for its main job,
guarding the party's most fragile member against weapon attacks.

### Sentinel (T179, new) — Level 1 (2026-10-04)

> When an enemy adjacent to you moves or Shifts, you may Shift into each
> space it leaves, as long as it keeps moving.

Rebuilt from the archived Stance. Its Level 3 version reduced your
Speed to 0, which is +10.2 to Target (Speed permanent 2.54/point × 4),
close to a whole Level 3 budget; the Level 2 version's "you haven't
moved; leave if you move" Condition charged twice for the same thing.
Both costs are dropped.

It doesn't stop the enemy moving; it keeps you on it. Each follow saves
a move action on your next turn (1 AP = 2.75). Enemies in the simulator
mostly stand still once in melee; the ones that leave are casters,
archers and skirmishers trying to get out, so ~1-2 follows per
encounter. Shifting normally can't be answered with an Interrupt; this
says it follows Shifts anyway, so a Shift doesn't shake you.

| Follows per encounter | Value | Share of 3.6 |
|---|---|---|
| 1 | 2.75 | 76% |
| **1.5** | **4.1** | **~115%** |
| 2 | 5.5 | 153% |

Level 1 per the designer. Acrobatics 2, Insight 1 (the archive's
Skills). Tagged Guardian, Duelist. Pairs with Parting Shot.

## Social Maneuver Features priced against the Social Encounter Baseline (2026-10-04)

`design/social_sim/baseline.py` rebuilds the Baseline as an exact
recursion (reproduces the locked 57.03%). Each Feature is one use per
encounter (one copy of Social Maneuver), spent at the start of
whichever round helps most from the current state.

There's no settled rate from win-rate points to Value (Stoic Collar's
+6pp ≈ 3 Value was a labeled judgment call), so costs are set
relative to Careful Delivery = 1 point (Good Luck on one Statement,
+6.71pp): 1 point ≈ 6.7pp.

| Feature | Win-rate change | Points by the model | Current cost |
|---|---|---|---|
| Careful Delivery (Good Luck) | +6.71pp | 1.0 | 1 |
| Approach Skill swaps ([Suit] extra successes) | +9.51pp | 1.4 | 1 |
| Emotional Appeal (+1 success) | +18.84pp | 2.8 | 1 |
| Airtight Argument (all four suits, +4) | +0.70pp | 0.1 | 1 |
| Clear the Air | +9.72pp | 1.45 | 1 |
| Friendly-Faced | +12.61pp | 1.9 | 1 |
| Setup & Follow (Supports Good Luck) | +3.37pp | 0.5 | 1 |
| Practiced Comeback (alone, before doubling other Features) | +22.55pp | 3.4 | 4 |

Variants checked: Airtight at 3+ suits for +2 = +4.80pp (0.7);
Setup & Follow giving Supports Good Luck twice = +5.41pp (0.8).
Single Out and Upstage act on the other side's Pressure checks, which
the Baseline doesn't model (its Pressure is +1 a round from time).
Preventing 1 Pressure once is +26.15pp, since with failure at Pressure
5 it buys a whole extra round; Upstage's Bad Luck on one opposing check
prevents ~0.25 of a Pressure, ~1 point.

**That last number flags A Perfectly Good Explanation.** "Discard a
card to prevent 1 Pressure" is +26pp per card, with no limit beyond the
hand. Needs a decision.

**Costs settled (2026-10-04).** Per the designer, against the table
above (1 point ≈ +6.7pp). Combinations on one Statement come out close
to additive (Careful Delivery ×2 = 2.04 points, Careful Delivery + an
Approach = 2.59, three Good Luck = 2.73), so the existing 2/4/6/8
budget stands.

- Emotional Appeal: now [Hearts] extra successes, the Approach for
  keeping your own Skill (1.4, cost 1). The flat +1 success was 2.8.
- Airtight Argument: three different suits, +2 (0.7, cost 1); all four
  suits almost never fired.
- Friendly-Faced: cost 1 → 2 (1.9).
- Setup & Follow: Supporters get Good Luck twice (0.8), moved from
  Advanced to Basic at 1.
- Approaches (1.4) and Clear the Air (1.45) stay at 1; Single Out and
  Upstage stay at 1 (~1, estimated, no opposing checks in the
  Baseline); Practiced Comeback stays 4 (3.4 alone, plus it doubles the
  other Features); Resolution stays 2 (story effects).

**Approaches are plain Skill swaps (2026-10-04).** Per the designer,
the [Suit] extra successes were redundant: a Statement's own suit pool
already gives Extra Successes by default, using the swapped Skill's
suit. Emotional Appeal, which had no Skill to swap, now uses Insight
against Mental Defense. Their value is whatever the swapped Skill is
worth over your social Skill on one Statement, so it varies by
character; cost stays 1 as a judgment call.

### A Perfectly Good Explanation, priced per day (2026-10-04)

> When your party would gain Pressure, you may discard a card to
> prevent 1 of it, or all of it if you discard a Heart.

Per the designer: a social encounter comes up about once a day, half
as often as combat (two a day), so a social Technique's per-encounter
value only has to match about twice a combat Technique's. Level 2
Target 6 per combat encounter = 12 a day.

Using it after seeing each round's result, with the party spending
cards only while it pays (a card is 2.7 Value):

| Uses | Win rate | Added by this use |
|---|---|---|
| 0 | 57.03% | |
| 1 | 83.17% | +26.15pp |
| 2 | 96.60% | +13.43pp |
| 3 | 99.77% | +3.17pp |

There's no settled rate from win-rate points to Value, so both anchors:

| Anchor | 1st use, less its card | 2nd use, less its card | 3rd use | Per day | Share of 12 |
|---|---|---|---|---|---|
| Stoic Collar (0.5/pp) | 10.4 | 4.0 | not worth a card | 14.4 | ~120% |
| Good Luck = Careful Delivery (0.36/pp) | 6.7 | 2.1 | not worth a card | 8.8 | ~73% |

It caps itself: after two uses the party's almost certain to win, so a
third card isn't worth spending. No cap needed; left as written.

### Social Defenses and two passives checked (2026-10-04)

Persuasion briefly targeted either Defense; per the designer it's back
to Vigilant only. One of Many Faces'
Masquerade Statements go against Vigilant Defense, Dominate Mind's
Theurgy against Mental.

Checked with the model, per day against a Level 2 Technique's 12:

| Technique | Social effect | Win rate | Per day (0.5 / 0.36 per pp) | Share |
|---|---|---|---|---|
| Favorite Face (T063) | Good Luck on your first Statement, if Rapport | +4.71pp | 2.4 / 1.7 | 14-20% |
| Rumormonger (T065) | Good Luck twice on one Statement a social encounter | +13.67pp | 6.8 / 4.9 | 41-57% |

Both are well under on their social-encounter effect alone. Favorite
Face's Good Luck lands on round 1, where the lead nearly always
succeeds anyway (card rescue), so it mostly adds a card to the suit
pool. Both carry out-of-encounter effects the model can't see
(Favorite Face never being an unfamiliar face, Rumormonger's Good Luck
on spreading and tracking rumors), which may be most of their worth.
Left for the designer.

**Other social Techniques tidied (2026-10-04).** Favorite Face: being an
unfamiliar face never adds Pressure (was "never suffer penalties"),
and once per social encounter one of your Rapport Statements has Good
Luck twice (+13.67pp, ~41-57% a day with its out-of-encounter effects
on top; was Good Luck on the first Statement, 14-20%). Rumormonger:
wording only. Dominate Mind lasted "the rest of the current encounter",
which ends the moment your party wins it; now the rest of the day,
extended a day at a time by Pitching a card. Raise Spirits and Wisdom
of the Woods: "Assist" is "Support" now. Stoic Collar (I259) drops its
1 AP cost, since social encounters don't run on AP; same effect and
price.

### Earthen Fist Posture (T180) and Lion School - Swashbuckler's Focus (T181), new (2026-10-04)

**Earthen Fist Posture**, Level 1:
> When one of your weapon attacks hits, you may Push the target 1 meter.

The archive (Level 2) Pushed on a hit or Parry for -1 Dodge/Parry:
losing ~1 Defense is +4.4 to Target (11.6), against 5 triggers × 0.89
= 4.5, ~39%. Without the penalty, hit only (per the designer): 3.75
hits × 0.89 = 3.3 against 3.6, **~93%**. Any weapon, ranged included.
Bear's Furious Swipes also Pushes, but only Unarmed and inside a bigger
package. (Acrobatics, Archery, Brawl, or Melee) 2, Might 1.

**Lion School - Swashbuckler's Focus**, Level 2:
> At the start of each of your turns, choose a creature. Your attacks
> against it have Good Luck, and other creatures' attacks against you
> have Good Luck.

The archive's ±1 Dodge/Parry against the focus and everyone else was
a flat Defense bonus. Value: ~5 of 6.25 attacks at the focus × 2.4 =
12. Cost: about half the ~4.8 attacks on you come from others, and
their Good Luck is +2.4 × 2.4 = **+5.8 to Target**, 13.0. **~92%.**
No Condition, so it isn't tied to Lion's one-weapon dueling setup;
(Brawl or Melee) 3, Insight 2 to match Eternal Riposte.

### Earthen Mantle Approach (T182, new) — Level 3 (2026-10-04)

> You gain a +2 bonus to Fire, Frost, Brilliant, and Shadow Resist.

Archive (Level 4): +2 Fire/Frost/Shadow Soak (Resist), -2 Dodge/Parry.
Over a typical fight +2 Resist is 2 × 1.0 (Fire) + 2 × 0.5 × 2 (Frost,
Shadow) = 4.0; against a Target of 14.4 + 8.9 (-2 Dodge/Parry is a
giveback) = 23.3, that's 17%.

A Style can be entered at the start of any turn, so nobody sits in this
one through an ordinary fight; they switch in when a fight is built
around an element. Priced there: that element is ~2/3 of the damage,
so Resist is worth about the Physical rate, 5/point, and +2 = **10**.
That's also why it can work where the always-on flat Resist items
(balance.md's open Resist question) don't. The Defense penalty is
dropped (giving up your other Style is the cost) and Brilliant is
added, since the archive predates it. **~93% at Level 3** (10 / 10.8).
Athletics 4, Resilience 3 (archive's Skills, Resistance → Resilience).
Tagged Guardian.

### Duelist's Dance (T183, new) — Level 1 (2026-10-04)

> When you make a weapon attack, you may Shift 1 meter, either before or
> after the attack.

Merges two archived Stances: Duelist's Dance (one hand empty, Shift 1
meter around an attack) and Distancing Draw (ranged, Shift 1 meter when
attacking, Speed -1). Both conditions and the Speed penalty dropped:
it's footwork for anyone, a duelist circling or an archer backing off.

6.25 attacks, a 1-meter Shift each at Speed's single-instance rate
(0.55/m) = **3.4, ~95%** of 3.6; at Push's base rate (0.69/m, Shift
also ignores Interrupts and Difficult Terrain) 4.3, ~119%. Not every
attack needs a step, so read it toward the low end. (Archery, Brawl,
or Melee) 2, Acrobatics 1. Tagged Duelist, Archer, Rogue.

### Crashing Wave Approach (T184, new) — Level 2 (2026-10-04)

> *Condition: you are wielding a shield.* Once per round, right after
> you make an attack with a weapon other than your shield, you may
> spend 1 AP to Repeat it with your shield. If the Repeat hits, you may
> Push the target 1 meter.

Storm of Blades for sword and board, on the Repeat keyword. The archive
(Level 3) was a separate 1 AP shield attack once per turn, Pushing on a
hit or Parry. A shield deals 2 + [Body], 2 under a heavy one-handed
weapon and 1 under a light one, at 2 Value per point of damage: a
shield Repeat is worth 1.5 (behind a heavy weapon) to 3.5 (light), +0.5
for the Push (0.6 × 0.89), +~0.5 when it copies a Level 2 Technique,
less 2.75 for the AP: ~0.75-2.25 per use, ~5 uses, **~4-11, ~104% at
Level 2** at the midpoint. No Condition allowance (a shield pays for
itself). The once-per-round cap stays for the same reason as Storm's:
uncapped, a 1 AP Technique could be Repeated for 1 AP after every use.
Melee 3, Athletics 2. Tagged Guardian.

### Deadeye's Shadow (T185, new) — Level 2 (2026-10-05)

> *Condition: you are wielding a ranged weapon.* When one of your ranged
> weapon attacks hits, the target is Taunted by you.

Covering fire: an enemy pinned by your shot has Bad Luck on anything
not aimed at you until the end of its turn. The archive (Level 4)
Taunted on a hit or Parry for 1 round, but every ranged attack cost an
extra 1 AP, ~5 × 2.75 = 14 an encounter, most of a Level 4 budget, and
Taunted is Fleeting now anyway. 3.75 hits × 2.2 (Taunted) = **8.25,
~115%** of 7.2. Taunted replaces any Taunt the enemy has from someone
else, so shooting an enemy your tank has Taunted takes it over; the
archer can just pick another target. (Acrobatics or Archery) 3,
Awareness 2. Tagged Archer.

### Oppressive Presence (T186, new) — Level 1 (2026-10-05)

> Spaces within 2 meters of you have 1 degree of Difficult Terrain for
> your enemies.

Archive (Level 2): the same zone, plus your Speed -1. A melee enemy
closing on you crosses ~2 meters of it, an extra 2 meters of Speed,
about half a move (~1.4); ~2.5 approaches an encounter plus the odd
caster or archer backing off ≈ **4**. The Speed penalty is a giveback,
+2.54 to Target: 4 / 9.7 = ~41% at Level 2. Dropped, at Level 1:
**~111%** of 3.6. Shifting ignores Difficult Terrain, so it doesn't
stop a Shift. Pairs with Sentinel and Parting Shot. Presence 2,
Awareness 1. Tagged Guardian, Leader.

### Aura of Death (T187, new) — Level 1 (2026-10-05)

> At the start of your turn, each enemy within 3 meters of you gains
> Necrotic.

Archive (Level 3): you and each enemy within [half your Presence Skill
Total] meters gain a Necrotic stack each turn, lasting the scene. Necrotic
is 3 a stack when it actually blocks a heal or a Protected stack. Only
fights with an enemy healer, shield-caster or Defender give it anything
to block (~1/3), ~4 averaged; the self-stacks cost ~2-3 blocked heals
or Protected a fight at 3-4 each, ~-9, a net loss for a front-liner.
Now enemies only, normal Fleeting Necrotic (one stack a round,
reapplied each turn, not piling up) and a flat 3 meters: **~3-4, ~100%**
of 3.6, worth much more against healers, which is when you'd switch in.
(Meditation, Sorcery, or Theurgy) 2, Presence 1. Tagged Theurgist,
Sorcerer, Monk.

### Adrenaline High (T188, new) — Level 3 (2026-10-05)

> When you Gamble on a melee weapon attack, its Gambles add no Extra
> Successes. If it hits, you gain 2 + [times Gambled] stacks of
> Protected.

Archive (Level 4): two-handed close-range weapon only, Gambles add no
damage, a hit gives 1 + [times Gambled] Protected. Per the designer the
two-hander Condition went (nothing about it needs one); melee weapons
only.

Priced against the best normal play, not against never Gambling (the
first estimate, ~98%, made that mistake). Players already Gamble when
it pays, and a normal Gamble is +1 damage on a hit (4); this trades it
for Protected (3 a stack). A normal attack hits ~61.5%, one Gamble
~46%, two ~31%; net damage per hit ~1 (Unarmed) to ~4 (heavy
two-hander), +0.25 for suit matches. Light weapons already Gamble, so
the swap is cheap for them; a heavy two-hander normally doesn't, so it
mostly pays in hit chance. Per fight (6.25 attacks):

| Weapon | 1 + Gambles | 2 + Gambles | Share at Level 3 (2 +) |
|---|---|---|---|
| Unarmed / light one-hander | 5.8 | 14.4 | 134% |
| Heavy one-hander / light two-hander | 4.8 | 13.5 | 125% |
| Heavy two-hander | 1.0 | 9.6 | 89% |

"1 +" was ~45-53% at Level 3 (and near nothing for a heavy
two-hander). "2 +" makes ~8.7 Protected stacks a fight against ~9
Health a front-liner loses, close to all it can use, so the later
stacks are worth less than 3 each; read it as ~100%. (Brawl or Melee)
4, Might 3. Tagged Barbarian, Guardian.

### Healer Styles: Field Medic (T189, Level 1) and Lifeward (T190, Level 3) (2026-10-05)

> **Field Medic:** When you heal a Wounded creature, it heals 1 extra
> Health.
>
> **Lifeward:** When you heal a creature that isn't Wounded, it also
> gains Protected equal to the Health it healed.

Per the designer, combat healing is usually a mistake (the AP is better
spent ending the fight), so it happens when someone's Wounded or the
party's in danger. The pair splits along that line: Field Medic is the
reaction (make the emergency heal count), Lifeward the preparation (top
someone up before they're in trouble, and the heal also braces them).

Heals come in different shapes (Bolstering Refrain: 3 allies × 1 for 2
cards; high-Level Healing Magic: ~2, up to 5, for 4 cards; Lay on
Hands: ~1.25 for 1 card). A flat bonus per heal mostly rewards
spreading heals around and is worth ~0.25 a card on a big Healing
Magic; Protected equal to the Health healed pays the same per point of
healing whatever the shape, so Lifeward scales and is uncapped. The
Protected rides on healing already paid for with cards, so it doesn't
bend the "healing always costs a resource" rule.

- **Field Medic:** ~1 heal an encounter lands on a Wounded creature
  (Second Wind counts for a non-healer): +1 Health (4), **~111%** of 3.6.
  Generalist; tagged Healer, Guardian, Scout.
- **Lifeward:** ~1-2 top-up heals an encounter at ~2 Health each, 3 a
  stack: 6-12, **~56-111%** of 10.8. It roughly doubles what a top-up
  heal is worth (4 + 3 per point), so healers in it will top up more
  than they would otherwise; read it toward the high end. Tagged
  Healer, Theurgist, Leader (Bolstering Refrain is Leader's).

A Medicine Doctor has no in-combat heal before Pressure Point
Revitalization (Level 4). Per the designer that's fine: item-based
characters trade convenience for flexibility (Medicinal Supplies in
place of cards, at the cost of time), so these Styles don't need to
cater to them.

**Lifeward unconditioned (2026-10-05).** Per the designer, the "isn't
Wounded" clause is gone: any heal you make also gives Protected equal
to the Health healed, Wounded or not, so it now stacks with Field
Medic's +1. A dedicated healer's ~3-4 combat heals at ~1.25-2 Health
each come to ~4 Health a fight, 3 a stack: **~12, ~111%** at Level 3.

### Minor Oracle (T191, new) — Level 1 (2026-10-05)

> *1 minute, a willing creature adjacent to you.* Choose a divining tool
> and something in the target's near future to read. Make a Sorcery or
> Theurgy flip against a hidden difficulty. The fortune is always about
> that subject; a better result makes it more accurate, and a poor one
> gives vague, generic advice. The first time each day you tell a
> creature's fortune, it may Sift 2 cards.

Pulled from the backlog per the designer, into 1.2. Archive text
translated: Elementalism → Sorcery, Nature Lore → Survival, and "look
at the top 2 cards, discard any, then shuffle" is the Sift keyword. The
hidden-difficulty flip follows Gather the Evidence's wording. Mostly a
narrative tool; the mechanical part is one Sift 2 per creature per day,
~0.6 a card at the daily rate (Sift's own weight) = ~1.2 per creature,
so a party of four gets ~5 a day from one caster's minute of
fortune-telling, against Level 1's 3. Narrative utility on top; no
change made. Tagged General Spell (either caster can use it) and
Theurgist, Sorcerer, Druid, Scholar.

**Minor Oracle reworked (2026-10-05).** Per the designer, the flip now
scales: difficulty is how much the reading matters (7 everyday
fortunes, 11 current events, 15 kingdom-shaping, 19 world-ending), and
successes are detail (each Extra Success adds more). Still made in
secret, as the archive had it, so the teller doesn't know how much to
trust a reading. Same price; the mechanical part is still Sift 2.

### Turn-order Styles: Quick Draw (T192), Lie in Wait (T193), Ambush Predator (T194) (2026-10-05)

Scout had no Styles, and Outflank/Stagger (Scout's home mechanics,
Spades in the suit table) had no Style using them. Priced at the
penciled 1.0 per place of turn order (roughly half a Good Luck: it pays
off only when there's a window worth getting into), so treat these as
estimates until the simulator checks the rate.

- **Quick Draw** (Level 1): "At the end of each of your turns, you may
  Outflank once." ~4 places a fight, **~111%** of 3.6. Savage Worlds'
  Quick/Level Headed were the inspiration.
- **Lie in Wait** (Level 2): "When your turn would start, you may first
  Stagger yourself up to three times. If you do, your attacks on that
  turn have Good Luck that many times." Pathfinder's Delay / Savage
  Worlds' On Hold. Good Luck once/twice/three times on ~1.25 attacks is
  3.0/4.5/5.4 a round, less 1/2/3 for the places given up (they stick):
  2.0/2.5/2.4, best at two. Used ~3 rounds a fight: **~7.5, ~104%** of
  7.2. Capped at three since a fourth Good Luck adds next to nothing.
- **Ambush Predator** (Level 3): "When one of your attacks hits, you may
  Stagger the target 1 + [Spades] times. Your attacks against a creature
  that hasn't taken its turn yet this round have Good Luck." Stagger
  3.75 hits × (1 + ~0.35 Spades) = 5.1; Good Luck on ~half of 6.25
  attacks × 2.4 = 7.5; **12.6, ~116%** of 10.8. The halves feed each
  other: a Staggered enemy is more likely to still be waiting when you
  next swing.

### Leader Styles: Forward! (T195), Lead by Example (T196), Command the Tempo (T197), Commander's Gambit (T198) (2026-10-06)

Built on Leader's home mechanics from RULES_DESIGN.md's archetype map:
Hasted, Good Luck for allies, Outflank for allies.

- **Forward!** (Level 1): "At the start of your turn, each ally within
  3 meters of you is Hasted." Hasted 0.55 a stack × ~2 allies × 5
  rounds = 5.5, ~150% on paper; read closer to ~100%, since fights
  settle into melee and Speed mostly matters early (the simulator's
  enemies barely move once engaged). First Style to use Hasted.
- **Lead by Example** (Level 2): "When one of your attacks hits, the
  next attack an ally makes against that creature this round has Good
  Luck." 3.75 hits × ~70% an ally follows up that round × 2.4 = 6.3,
  **~88%**. D&D's Help action / Lancer's Lock On.
- **Command the Tempo** (Level 2): "When one of your attacks hits, you
  may Stagger the target once, and an ally of your choice Outflanks
  once." Two places per hit at the penciled 1.0: 3.75 × 2 = 7.5,
  **~104%**. Shared with Scout.
- **Commander's Gambit** (Level 4): "Once per round, when one of your
  attacks hits, an ally within 5 meters of you may spend 1 AP to make an
  Opportunity Attack against the target." The ally pays from leftover
  AP; an attack or ≤2 AP Technique for 1 AP is ~2.75-3.25, ~5 a fight
  = ~15, **~104%** of 14.4. The cap stays (uncapped, every hit hands out
  a cheap extra attack, same reason as Storm of Blades). Pathfinder
  2e's Commander tactics.

### Face and Druid Styles (2026-10-06)

- **Intimidating Presence** (T199, Level 2; Face, Barbarian): "When one
  of your attacks hits, the target is Frightened of you." 3.75 hits ×
  2.2 = 8.25, **~115%**. The push-them-off-you mirror of Deadeye's
  Shadow. Presence 3, Might 2.
- **Dread Reputation** (T200, Level 3; Face, Guardian): "At the start of
  your turn, each enemy within 3 meters of you that can see you is
  Frightened of you." ~2 enemies × 5 rounds × 2.2 = 22 on paper, but
  Frightened only pays when the enemy would have gone after you; ~half,
  **~11, ~102%**. Presence 4, Insight 3.
- **Pack Leader** (T201, Level 3; Druid, Sorcerer, Theurgist, Scout):
  "Your Summoned creatures' attacks have Good Luck." A Summon makes one
  normal attack a turn; summons usually come out in round 1-2 (Animal
  Companion's always out): ~4 attacks × 2.4 = 9.6, **~89%**. First
  Style for the 9 Summon Techniques, and Sorcerer's first late Style.
  (Sorcery, Survival, or Theurgy) 4, Insight 3.
- **Grasping Earth** (T202, Level 2; Druid): "Enemies that start their
  turn in Difficult Terrain are Slowed once." Depends on the ground:
  Land's Bounty, Earthquake and Oppressive Presence make it. ~2 enemies
  in it for 3 rounds = 6 Slows × ~1.5 (fresh and stacked mixed) = 9,
  **~125%** once the terrain's set; nothing without it, so it's a Style
  to switch into. Theurgy 3, Survival 2.

Dropped: a Druid "Slow on a spell hit" Style; Lawman's Hand already
Slows on any damaging hit, spells included.

### Repeat pricing corrected (2026-10-06)

Caught by the designer while reviewing Twin Spell: a Level 2 attack
Technique's effects are worth its 2 AP (5.5) plus its Level budget (6)
= 11.5, so a 1 AP Repeat of one nets 8.75, not the 3.25 used for Storm
of Blades and Crashing Wave Approach (balance.md, "Effects that use
other Techniques", now corrected). A plain attack's Repeat still nets
2.75.

- **Storm of Blades** (Level 3): ~3 plain Repeats (8.25) + ~2 Repeats
  of a Level 2 Technique (17.5) = 25.75 against 10.8 + 2.2 = 13.0,
  **~198%**, not ~113%. Pending a fix.
- **Crashing Wave Approach** (Level 2): Technique copies were credited
  +0.5 each; at the real rate, two a fight add ~+12 on top of the
  ~4-11 already counted. Well over Level 2. Pending a fix.
- **Doubleshot** isn't affected: priced by hit ratio (two Bad Luck
  attacks land 1.38 times one), which already scales the whole attack.

### Twin Spell (T203, new) — Level 3 (2026-10-06)

> When you make a damaging Spell attack against a single target, you
> may expend another of your Encounter Spells of the same Level or
> higher to Repeat it.

D&D's Twinned Spell on the Repeat keyword. The first draft (1 AP,
once per round) came to ~4 Repeats × 8.75 = 35, ~240% of Level 4, and
doubled a caster's Encounter spells. Paying with a second spell instead
leaves only the action as the gain: ~5.5 per twin. A caster has ~4-5
Encounter spells a fight, so ~2 twins: **~11, ~102%** of 10.8. Caps
itself; no once-per-round. "Single target" keeps it off area spells.
Sorcery 4, Resilience 3. Tagged Sorcerer.

**Storm of Blades fixed (2026-10-06).** Per the designer, Storm keeps
full Technique copying (it fits dual-wielding); the Repeat now costs 2
AP instead of 1:

> *Condition: two non-shield weapons.* Right after you make an attack
> with one of your weapons, you may spend 2 AP to Repeat it with your
> other weapon.

At 2 AP a plain Repeat nets 5.5 - 5.5 = 0 (nobody bothers), and a
Repeat of a Level 2 Technique nets 11.5 - 5.5 = 6. ~2 a fight = **12,
~92%** of 13.0 at Level 3. The once-per-round cap is gone: AP bounds it
(4 a turn, and a 1 AP Technique's copy at 2 AP is worth ~0). A Level 3
Technique's copy nets 9, past the rushed-Style window this is priced
around; accepted. Alternatives considered: 1 AP with Bad Luck on the
Repeat (~77% at Level 3, but a worse copy undercuts the fantasy); 1 AP
as was (198% at Level 3, 127% even at Level 5).

**Crashing Wave Approach rewritten (2026-10-06).** The shield-Repeat
version was mispriced (see "Repeat pricing corrected"): ~146-253% at
Level 2. Per the designer, it's now a shield-charge Style at Level 3:

> *Condition: you are wielding a shield.* When one of your melee
> weapon attacks hits, you may Push the target 1 meter, and you gain
> Protected.

3.75 hits × (Push 0.89 + Protected 3) = **14.6, ~135%** of 10.8. On the
high side, accepted by the designer; Level 4 would be ~101%. Protected
lands on the shield-bearer, the Guardian who's taking the hits. Melee
4, Athletics 3.

### Exploit the Opening (T204, new) — Level 3 (2026-10-06)

> Your attacks against the Dodge or Parry Defense of a Harried creature
> have Good Luck.

Pathfinder 2e's flat-footed. Any attack against Dodge or Parry leaves
the target Harried until the end of its turn, so once anyone's swung at
it this round, it's open. ~65% of attacks qualify: 6.25 × 0.65 × 2.4 =
**9.75, ~90%**. Any attack against Dodge or Parry, per the designer
(that's what Harried opens up); first drafted as melee only. Pays off Harried
(Duelist's home) and stacks with Rending Claws and allies focusing a
target. No Lion Condition: with it, ~64%. (Brawl or Melee) 4, Insight 3.
Tagged Duelist, Rogue.

Crashing Wave Approach is melee only, per the designer: a shield can't
be part of a ranged attack. Price unchanged for a sword-and-board
fighter, who makes melee attacks anyway.

### Suppressing Fire (T205, new) — Level 3 (2026-10-06)

> *Condition: you are wielding a ranged weapon.* When you make a ranged
> weapon attack, the target is Crippled once, whether it hits or not.

Archer's late pinning Style. The first draft (Slowed 1 + [Spades] on a
ranged hit) was too close to Lawman's Hand; Crippled (-1 to attacks a
stack, shared with Rogue on the archetype map) pins their offense
instead of their movement, and "hit or not" sets it apart from every
on-hit Style. Crippled is 1.5 a stack and builds on a focused target
(peaks ~4.7 at 7 stacks); ~2 a stack averaged over 6.25 attacks =
**~12.5, ~116%** of 10.8. Hits only would be ~69%. (Acrobatics or
Archery) 4, Awareness 3. Tagged Archer, Scout.


### Warding Circle (T206, new) — Level 3 (2026-11-14)

"At the start of your turn, choose Fire, Frost, Brilliant, or Shadow.
You and each ally within 3 meters gain that Ward." Aura of Death's
shape, aimed at your own side; the first Style for the Ward Techniques.
Target 10.8 (Level 3 × 3.6). Value on the measured Average Ward weights:
five stacks over a fight is about 3.3 a creature (Fire 4 stacks 3.4,
the others 2.2, scaled to five), across the caster and about 1.5
allies in range: **about 8, Net about −3**. On the table's own Ward
weights (2.0 a stack absorbed plus the Resist part) it's about 29, and
picking the element each turn pushes it above Average, so under Target
on Average is where it should sit. It does nothing in a fight with no
elemental damage. If it plays strong, trim to the caster plus one ally.
Not in the sim yet (`techniques.DEFERRED`).

**Relevelled to Level 2 (designer, 2026-11-17).** The review put it at
about 75% of a Level 3. The designer didn't want Wards piling up, so
it stays at one stack, now only for a creature with no stacks of the
chosen Ward, and drops a Level: Target 7.2, Value about 7 to 8 (a
little under the 8 above, since the caster can no longer build a
second stack on their own turn). On Target. Prereqs (Sorcery or
Theurgy) 3, Academics 2.

### Wellspring (T207, new) — Level 4 (2026-11-14)

"When you discard cards for a Technique that heals, one other ally
within 3 meters of a creature it heals also heals 1 Shallow Health for
each card discarded." Target 14.4 (Level 4 × 3.6). A healer discards
about two to four cards on heals in a fight: +2 to +4 Shallow Health at
5 a point is **10 to 20, Net about 0**. Two versions were dropped on
the way, both by the designer:

- A free heal each turn. Healing always costs a resource, and a Style
  can be sat in out of combat.
- A flat +1 per heal. A one-card heal gained 80% (1.25 to 2.25) where a
  four-card heal healing 7 gained 14%, and tick or multi-target heals
  (Rejuvenate, Sap Seals the Wound, Bolstering Refrain) fired it three
  or four times a cast.

Per card, every card buys the same bonus whatever the heal's size, it
fires once a cast, and consumables add nothing. It scales with what's
paid, not with a Skill or a flip, so it stays inside "prefer a fixed
payout". Not in the sim yet (`techniques.DEFERRED`).

**Re-checked 2026-11-17, kept as is (designer).** The first pricing
counted only fights. After a fight, where healers spend most cards,
each card heals two people, roughly halving the cards needed to top
the party up: about 6 more Shallow Health a day, ~30, for a day total
near 50 against ~29 for two fights (~170%, rough). The designer kept
it: spreading the healing around (one ally, 1 Shallow per card, only
someone near the heal) tamps the value down. "Only in a fight" and
"half as much" were offered and not taken.

## Generic card-spending Techniques (2026-11-14)

The designer's ask from 2026-09-28: a couple of ways to spend cards from
creation. Before this the cheap ones covered weapon attacks (Perfect
Strike), self-healing (Second Wind) and a few archetype-specific uses.
Priced like Perfect Strike: the effect's Value less the card (2.7),
aiming for a small positive net per use (Perfect Strike 0.9, Second
Wind about 3.5). All four are 0 AP.

- **Quick Step (T208), Level 1, Athletics 2.** Move up to your Speed; a
  Spade makes it a Shift. A move is 1 AP, 2.75: **net about 0**.
- **Roll With It (T209), Level 1, (Acrobatics or Awareness) 2.**
  Interrupt on an attack against your Dodge or Parry, before the flip:
  it has Bad Luck. Bad Luck 2.2-2.3: **net about −0.4**. Left a bit
  weak on purpose (designer): it's the only card use on defense and the
  player picks the attack.
- **Shake It Off (T210), Level 1, (Resilience or Composure) 2.** Remove
  2 stacks of Crippled, Frightened, Slowed, Taunted or Vulnerable from
  yourself, 3 on a Club. Two stacks are 2-3: **net about 0**. No
  Bleeding: two stacks of that are about 8, better than Second Wind a
  Level lower, and Lay On Hands clears it at Level 4.
- **Focused Casting (T211), Level 2, (Meditation, Sorcery or Theurgy)
  3.** Perfect Strike for Spell and Discipline attacks, on one flip so
  an area spell doesn't get Good Luck on every target: **net 0.9**.

Drafted and not taken: Rallying Shout (1 AP and a card, an ally gains
Protected twice) and Bear Down (a card for +1 damage on a hit); both
are in IDEAS_BACKLOG. None of the four is in the sim yet
(`techniques.DEFERRED`).

## Walk Without Footprints (T212, new) — Level 3 (2026-11-15)

A downtime Meditation Technique: 10 minutes, no cost, your spirit
appears beside a creature you've met (who may refuse) or a place you've
rested, at any distance, to see, hear and speak. Target 9; Value 3 by
the narrative-utility convention (a third of Target, a labelled guess);
**Net −6**, where that convention always lands. How it got here, all
from the designer:

- The first draft was an unseen spirit that walked through walls. That
  scouts without Stealth, Survival or Streetwise, so it became a visible
  presence for talking at a distance, on a leash of [Meditation Skill
  Total] meters from where it appears.
- A person knows who's asking and may refuse, so it can't be used to
  drop in on an enemy.
- The spirit can't defend itself and is dispersed by any damage, with
  no harm to the meditator.
- No card cost: it's narrow, and the 10 minutes keeps it out of fights
  and makes it an encounter ability in practice.

Against what exists: Headband of Telepathy (Level 1, 20 meters),
Telepathic Link (Level 2, [Mind] km, a group, usable in a fight),
Distant Scroll Cases (Level 2, any distance, objects). This is the only
one with sight and a face-to-face talk at any distance, and it costs
the use of your body while it lasts.

## Still as Stone and Thread Between Us (T213, T214, new) — Level 1 (2026-11-15)

Two more downtime Meditation Techniques, both 10 minutes and free. Per
the designer both are niche on purpose: fun to have in the rules for
whoever finds a use, so Level 1. Each is Target 3, Value 1 by the
narrative-utility convention, **Net −2**.

- **Still as Stone:** a trance with no breath, warmth or pulse; you hear
  but can't see or move; a Medicine check at 10 + [Meditation Skill
  Total] tells you're alive (the designer raised it from 7).
- **Thread Between Us:** you and a willing creature feel it when the
  other loses Health or is Downed, with a vague sense of direction and
  of distance to the nearest step of 1, 10, 100 or 1,000 meters (the
  designer's addition). One bond at a time.

## Minor Oracle takes Meditation (2026-11-15)

Per the designer: a drafted Meditation Technique for asking the weave a
yes-or-no question overlapped Minor Oracle (T191), so Meditation became
a third Skill for it, in the prereq and the flip. Nothing else about it
changed, so its price didn't.

## Persuasion: Straight Face and two Social Maneuver Features (2026-11-15)

Persuasion had one Technique, shared with Rapport. Three additions:

- **Straight Face (T215), Level 1, Persuasion 2, passive.** When a
  Persuasion check or Statement of yours fails, the target believes you
  were honestly mistaken, not lying. A story effect; Level 1 by
  comparison with Practiced Persona and Ventriloquy. No card cost
  (designer): insurance on one Skill's failures is narrow enough.
- **Foot in the Door (F083), Basic, 1 point, Persuasion 2.** If the
  Statement succeeds, your party's next Statement against the same
  target has Good Luck. Careful Delivery (Good Luck on this Statement)
  is 1.0 point by the social model; this is the same Good Luck a
  Statement later and only on a success, so a little under 1. Not run
  through the model.
- **Plant the Idea (F084), Advanced, 2 points, Persuasion 3.** A
  Resolution Feature: the target believes the outcome was their own
  idea. Costed like the other three Resolutions (story effects, 2).

Both Features were drafted as standalone Techniques first; the designer
moved them into Social Maneuver. A note on method from the same
conversation: a story effect's Level is set by comparison with existing
Techniques, since the narrative-utility convention (a third of Target)
comes out under Target at any Level and can't confirm one.

## Persuasion's standalone Techniques (2026-11-15)

Three that don't modify a single Statement (that's Social Maneuver's
job). Levels on the two story effects are by comparison.

- **Stall (T216), Level 1, Persuasion 2, passive.** A Persuasion attack
  against Vigilant Defense keeps a non-hostile creature talking for up
  to [Persuasion Skill Total] minutes, with Bad Luck to notice anything
  else; once per creature per scene. Worded like Distraction (Stealth,
  Level 1) so both run the same way; this lasts minutes and you stand
  there in plain view. Passive, not AP, per the designer.
- **Cover Story (T217), Level 2, Persuasion 3, 10 minutes.** The
  party's tellings never contradict, and the first Pressure from the
  story each social encounter is prevented. Preventing 1 Pressure once
  is +26.15pp in the social model: 9.4 to 13 a day at the two anchors
  (0.36 and 0.5 a point) against a Level 2's 12. **On Target** where
  the story is under strain, nothing otherwise. The first draft gave
  Good Luck on every telling; the designer wanted it to stop the party
  slipping up instead. Kept independent of Straight Face.
- **The Long Con (T218), Level 3, Persuasion 4 and Insight 3,
  passive.** A Persuasion lie believed for a full day is settled fact
  until the target is shown proof. Beside Social Maneuver's Resolution
  effects. No limit on how many lies (designer: not worried about the
  bookkeeping). Masquerade disguises don't count.

Left as seeds in IDEAS_BACKLOG: In Writing, Benefit of the Doubt,
Holding You to That.

## Masquerade: Dead Ringer (T219, new) — Level 3 (2026-11-15)

Masquerade had nothing for impersonating a real person (Practiced
Persona forbids it) and nothing at Level 3. After 10 minutes observing
someone you can disguise yourself as them; it holds against people who
know them, those who know them well get Good Luck to see through it,
and you keep one person studied at a time. A story effect: Level 3 as
the step between Practiced Persona (1) and One of Many Faces (4).
Face in the Crowd (Good Luck to blend into a crowd) was dropped: a
fitting Practiced Persona and One of Many Faces already cover it.

## Masquerade: Wear It Well (T220, new) — Level 2 (2026-11-15)

Makes disguising more reliable (the designer's brief), merging two
seeds, Quick Change and Deep Cover. Spend an hour to prepare one
disguise; put it on in a few moments (about 4 AP in a fight) unseen;
never break character by accident; no new check from day to day. A
story effect: Level 2 beside Air of Mystery, which protects you after
a disguise fails where this keeps it from failing. The hour, the
one-at-a-time limit and the 4 AP are the designer's. Not taken: a
floor of 7 on the disguise flip, which would be a numeric boost on top
and likely a Level 3 or its own Technique.

## Streetwise: Read the Room, I Know a Guy, Safe House (T221-T223, new) (2026-11-15)

Streetwise had navigation, rumors and Preparation, and nothing for the
people side of a city. All three are story effects, Levels by
comparison.

- **Read the Room, Level 1, Streetwise 2.** A Streetwise check against
  11 on entering a gathering place names who holds the most sway, plus
  one person who answers to them per Extra Success. Beside Practiced
  Persona and Distraction.
- **I Know a Guy, Level 2, Streetwise 3 and Rapport 2.** Once per
  settlement of town size or more, declare a contact in a trade or
  faction; the GM decides who and what they want. Preparation (Level 3)
  does a similar thing on demand for a card.
- **Safe House, Level 3, Streetwise 4.** After a week in a settlement,
  a place to lie low for the party, and Bad Luck for anyone searching
  the settlement for someone hiding there.

## Streetwise: Ear to the Ground (T224, new) — Level 2 (2026-11-15)

Search a settlement for a specific person, or for someone who deals in
a kind of goods or work, by asking around for an hour. A success gives
where to find them; each Extra Success buys one of: who else has been
asking, someone they trust or answer to, where they'll be at a named
time, or word of your asking not getting back to them. The first draft
copied Wisdom of the Woods (Good Luck to Search, in a settlement); the
designer didn't want Streetwise mirroring Survival, so the Good Luck
went and it works through people. The pick-list follows Analyze
Stance's pattern and is the designer's ask for Extra Successes to
scale it. A story effect, Level 2 beside Wisdom of the Woods.

## Stealth: Up Your Sleeve (T225, new) — Level 1 (2026-11-16)

Keep one small object hidden on your person: Bad Luck for anyone
searching you to find it, and it comes to hand for 0 AP. A story
effect, Level 1 beside Distraction. The 0 AP draw has a small use in a
fight (a hidden knife in hand at once), which the designer was fine
with.

## Stealth review: Legerdemain, Shadow's Path, Distraction, Vanish (2026-11-16)

A one-by-one read of the live Stealth Techniques with the designer.

- **Legerdemain (T034):** its protection covers any sleight of hand, not
  only theft, and the lock timing reads "a few moments (about 4 AP in a
  fight)". Kept as one Technique (locks are Craft's, hence the Craft 2
  prereq) though a split was offered.
- **Shadow's Path (T042):** the "[Spades] extra successes" clause went.
  Stealth is Diamonds and every check already earns Extra Successes
  from its suit and from Gambling. "Into or out of places" is the line
  between infiltrating and just doing something sneakily.
- **Distraction (T144):** same rules in four sentences; the immunity
  clause is "already watching for you or focused on a task".
- **Vanish (T052): Level 3 to Level 2, Stealth 4 to 3, escape only.**
  The designer's split: Cloak and Dagger is the strike in a fight,
  Vanish is the disappearing act when you're caught. A target hit
  "loses track of you" for a round (can't target you, and you can hide
  in plain sight), ending if you attack it. Not "unaware": that would
  hand out the sneak attack (difficulty 8, Deep Health only), which is
  Cloak and Dagger's. Level 2 because its fight value is small: a PC is
  attacked two to four times over five to eight rounds, so a round
  untargetable saves about half an attack, and that mostly lands on an
  ally. A rough estimate from the fight counts, not measured. Target 6
  plus 2.75 for the AP.
- **Cloak and Dagger (T079):** its own "not more than once per attack"
  line went; one use per trigger is now the general Interrupt rule. The
  Good Luck card is a Diamond, Stealth's suit (it said Spade from when
  Stealth was Spades).
- **Lie in Wait (T193):** Good Luck once for each place you actually
  moved down, so a character already last in the order gets nothing.
  The sim already played it per place waited.
- **Part of the Scenery (T226, new), Level 2, Stealth 3.** While you
  stay still, flips to see or find you treat your cover as one step
  heavier (none as Light, Light as Heavy). Drafted as Bad Luck for
  searchers while hidden; the designer found that too narrow, so it
  was tied to the cover rules, which makes it work in plain sight and
  in a fight. It stops at Heavy, and doesn't touch attacks against
  your Defenses. A story effect; Level 2 beside Shadow's Path. An
  "adjacent ally too" clause was offered and left out.
- **Quiet Work:** benched (backlog).

## Card sinks: the card is the one you'd have thrown away (2026-11-17)

Per the designer: a card spent on a card-sink Technique is generally
one that wasn't useful for anything else, so its cost is discounted,
and card sinks should land on Target. Hand Filtering already says a
card under rank 9 is "fungible Technique-discard fuel". Held against a
future flip, a rank 1-8 card is worth 0.81 on average (keep the better
of it and the natural flip, exact 52-card math, less the 7 baseline;
rank 1 0.0, rank 8 2.15), against 2.15 for an average card and the
Card weight's 2.7. **A sink's card is priced at about 0.8** (Claude's
figure from that math).

Net per use, then per fight at 1.5 uses (an assumption: about 10 cards
a day, roughly 6 of them under rank 9, two fights a day plus other
uses):

| Technique | Level, Target | Effect | Net per use | Per fight at 1.5 uses |
|---|---|---|---|---|
| Quick Step | 1, 3 | A move, 2.75 | 1.95 | 2.9 (97%) |
| Roll With It | 1, 3 | Bad Luck, 2.2-2.3 | 1.45 | 2.2 (73%, weak on purpose) |
| Shake It Off | 1, 3 | Two debuff stacks, 2-3 | 1.2-2.2 | 1.8-3.3 (60-110%) |
| Focused Casting, Perfect Strike | 2, 6 | Good Luck twice, 3.6 | 2.8 | 4.2 (70%); 5.6 (93%) at 2 uses |

Second Wind (Level 2) heals 1.25 Shallow Health a use on average (2 on
a Heart): 5 to 6.25 at Health's 4 or Shallow's 5, less 0.8, so 4.2 to
5.45 a use and 6.3 to 8.2 a fight at 1.5 uses against 6, a little
over. It's the one sink the discount pushes past Target, and like every
heal it moves with the open question of how Health is priced. Uses per fight is the soft number
in all of this.

## Mighty Mixologist reworked to scale (2026-11-18)

Per the designer, its job is to keep an alchemist's goods level with a
damage caster as the game goes on: alchemy items are fixed by the Level
they're made at, and an alchemist puts points into Mixology, not Mind
(spell damage) or Body (Grenade range). Before: +1 damage on damaging
Grenades of Level 3 or lower, and Body counted 1 higher for range if
under 5. Now: +1 damage on any damaging Grenade, +2 at a Mixology Skill
Total of 8 or more; range +[half your Mixology Skill Total] meters for
everyone. The Poison Concentration floor is unchanged.

The yardstick is War Magic's 2 + [Mind], which gains about +2 over the
game. Jackal's Mixology Skill Totals run 6, 8, 9 at Levels 1-3: +1,
+2, +2 damage, +3, +4, +4 meters (9, 10, 13 meters at her Body). An
uncapped [half the Total] − 2 was drafted first; the designer found +3
at the top too much.

Checked for breakage: there's no damaging Grenade below Level 2, and
damaging Grenades deal 7-9 at every Level 2-5 (the higher ones are
worth more for riders and areas), so a flat bonus doesn't change which
Grenade is best; a late Bottled Fire at 10 sits about level with a
tier-5 caster's Level 2 War Magic. Area Grenades gain it per creature
hit, as War Magic's area spells gain Mind. The volume comes from
Bottomless Bottles: about 6 spare cards a day as Grenades is 3 a fight,
+1 over the old bonus each, ~6 Value a fight at 2 a point (an
assumption-heavy upper case). The sim plays the new bonus.

## Bottomless Bottles: 3 Gold a card (2026-11-18 to 11-19)

A beginner keystone (DESIGNER_NOTES): Level 4 for its value, prereqs
low so an alchemist can have it at creation. Prereqs now Mixology 3,
(Streetwise, Academics, or Medicine) 3, Resilience 2. Balance point
(designer): a day's ordinary use about pays back its Level 4 XP (12 a
fight, ~24 a day), a little under for the flexibility.

A card bought 4 Gold of items, one Level 2 consumable (~6.25; 1.56 a
Gold). The sim has Jackal put two-thirds of her daily cards in (2 ×
(Cunning + Mind): 10, 12, 16 at Levels 1-3). At 4 Gold that was 134%,
174%, 223% of 24 with every item used; 103%, 132%, 171% with 20%
wasted. A daily cap of [half your Mixology Skill Total] cards was
offered and declined (no more mechanics). Now **3 Gold a card**: Gold
pools across a sitting, so 2 cards make a Level 3 item or a Level 2
and a Level 1, and little is lost.

Cards cost more the more you spend. Spending the lowest first from a
12-card hand (100,000 deals, each card valued as what it would add to
a later flip): 0.05, 0.18, 0.39, 0.67, 1.03, 1.47, 1.98, 2.56, 3.22,
3.96, 4.78, 5.57. At 3 Gold (item ~4.7, or ~3.75 with 20% wasted):

| Cards | Card cost | Of 24, all used | Of 24, 20% wasted |
|---|---|---|---|
| 4 | 1.3 | 73% | 57% |
| 6 | 3.8 | 101% | 78% |
| 8 | 8.3 | 122% | 90% |
| 10 | 15.5 | 131% | 92% |
| 12 | 25.9 | 127% | 80% |

The top cards are worth more than what they'd buy, so it levels off
around 9-10 cards: about 130% with every item used, about 90% with
some waste. Level 1 (6 of 10 cards) is 95% / 72%; Level 3 (10 of 16)
158% / 119%, since a bigger hand has more low cards. Over late, but
capped by the cards themselves, and later characters have other sinks
competing for spare cards. The sim plays 3 Gold a card.

## Reformulate (T227, new) — Level 1 (2026-11-19)

For alchemist flexibility in the field (designer's ask). Encounter, 1
AP: a consumable made with Mixology that you're holding becomes
another of the same Level or lower that you know how to make. Drafted
at Level 2 with a card cost; the designer swapped the card for
Encounter. Worth the difference between two items, not a whole one:
about half a Level 2 consumable (~3) when it matters, against a Level
1's 3. A judgment, not measured; much of its use is between fights,
where the AP doesn't count.

**Made temporary (designer, 2026-11-20).** As first written the change
was permanent, which let an alchemist launder materials: Bottled Fire
needs Fire material and a Healing Potion needs Bone, so turning one
into the other for good erases the separation between what materials
make. Now the item changes until the end of the encounter and turns
back if it hasn't been used. Its value in a fight is unchanged; the
remix between fights now only lasts that scene.

## Mutagens (2026-11-20)

The designer wanted an alchemist's signature that's their own (layering
two recipes, Compound, was shelved as too close to the smith's
Bespoke Masterpieces). Mutagens: quick consumables that opt you into
stats outside your usual loadout. Structure, per the designer:

- **Mutagenesis (T228), Level 1, Mixology 2 and Resilience 1:** "You
  can make and drink Mutagens." A recipe unlock, like Artisanal
  Training opening a School; the power is in the items.
- **[Mutagen]** (glossary): a Potion only a creature who knows
  Mutagenesis can make or drink; lasts for the encounter; one at a
  time; only the creature who made a Mutagen can drink it (the
  designer: flavorful, the mad alchemist brewing their own weird
  thing, and parties mostly share generic potions and materials anyway).
- **Each Mutagen is an item** (Potion, Tags Mutagen) with its own Main
  Material, Level, 2 Gold per Level, and its own creation requirements
  where they differ from the Potion recipe (items.csv overrides
  crafting_recipes field by field). Bottomless Bottles can make them.
- **Pricing:** "a bit more efficient than usual potions" (designer). A
  consumable is about one use of a Technique of its Level, Level x 3;
  a Mutagen can sit a little above that.

## Mutagens: one hour, and Tough Hide (2026-11-21)

**One hour (designer).** Lasting the encounter meant paying 1 AP in the
fight it was meant to help; at an hour you drink it when trouble's
coming. An hour usually covers one fight (about ten minutes, and the
day's two are rarely that close), so a Mutagen still prices as about
one use; covering two now and then is the reward for planning. Each
Mutagen copies an existing buff and doesn't stack with it, said on the
Mutagen itself.

**Tough Hide (I260), Level 2, 4 Gold, Mixology 6, Leather (Optional
Medicinal).** You count as wearing Heavy Armor (+3 Physical Resist, -1
Dodge, -1 Speed) and worn armor grants nothing. Leather because the
hide comes from a hide and no consumable used it; Bone is the usual
toughness/healing Potion type. Against a Level 2's 6, per fight:

| Otherwise wearing | Table weights | Measured, Health left | Measured, days lost |
|---|---|---|---|
| No armor | 8.7 (145%) | 12.0-15.0 (200-250%) | 7.9-9.3 (132-156%) |
| Light Armor | 3.7 (62%) | 7.0-9.2 (117-153%) | 4.2-5.6 (71-94%) |
| Medium Armor | 2.5 (41%) | 3.1-5.6 (52-93%) | 1.4-3.3 (23-56%) |

Measured per point (stat_ladder, Levels 1-3, one PC): Resist 4.9-5.9 /
3.5-3.7, Dodge 1.0-2.2 / 0.8-1.4, Speed 0.3-1.9 / 0.4-2.3. Dodge and
Speed cost less than the table's 3.75 and 2.54, so it's worth more
than the table says. Level 2 is right for a Light Armor wearer, its
intended user; strong for the unarmored (mostly casters; monks lose
their unarmored Styles). The designer kept Level 2.

**Four more (2026-11-21).**
- **Elemental Hide (I261), Level 2:** +2 Resist to a chosen element for
  1 hour, not stacking with Ward of that type, so it can't push anyone
  toward immunity alongside armor and Essence. Main Type is the opposite
  element, like every single-element Resist item (Elemental-Attuned
  Tincture, Elemental-Resistant Armor, Elemental Warding Band). Worth
  1-2 against a mixed group, up to ~10 when most of a fight's damage is
  that element (5 a point, like Physical Resist); brewed for the fight
  you expect, so priced between at Level 2.
- **Night Eyes (I262), Level 1, Shadow:** darkness gives no Cover
  against your attacks or flips to see. Story effect.
- **Gills (I263), Level 1, Medicinal:** breathe water. Drafted with
  "swim at full Speed", cut by the designer: the Athletics budget for
  swimming is that Skill's core.
- **Spider Grip (I264), Level 1, Bone:** climb as though you had a
  Climber's Kit, using only your hands. Drafted as "full Speed without
  flips" (Canopy Creeper's), cut for the same reason: a Mutagen patches
  a shortfall, it doesn't make you as good as a specialist.

**Five more (2026-11-21), all accepted as drafted.**
- **Quickened Blood (I265), Level 2, Fire:** the first move each turn
  costs no AP; Hasted has no effect while it lasts. A free move on the
  turns you'd move anyway, about half, ~4-6 a fight (a free move is
  worth less than an AP of attacking). Written as the free move itself,
  so it doesn't depend on the pending Hasted decision.
- **Barkskin (I266), Level 1, Wood:** Protected once at the start of
  each turn if you have none. ~1-2 hits a fight absorbed: 3-6 at the
  table's 3 a stack, 1-2 on the measured Average. A small Earthen
  Draught.
- **Bull's Sinew (I267), Cat's Balance (I268), Keen Nose (I269),
  Level 1:** Good Luck on Might flips other than attacks; on
  Acrobatics flips to keep your footing; on Awareness flips to notice
  creatures. Story effects; each helps the Skill's own flip, so none
  stands in for it.

Held back: Iron Grip (meet any weapon's Might requirement), since the
rulebook never says what missing a Might requirement does. The designer
noted some of these could later become ordinary Potions anyone can
drink.

**Three more (2026-11-21).**
- **Bestial Claws (I270), Level 2, Bone:** the Unarmed weapon gets
  Accuracy +1 and Damage 3 + [Body or Cunning] (1H Light Melee's
  numbers) while staying Unarmed and Brawl. One Accuracy for one Damage
  per attack: +1 on the table (Damage 2, Accuracy 1), +1.1 to +1.8 on
  the base-stat test's Damage of 2.1-2.8 flips. 4-6 attacks a fight is
  4-8 for someone who fights unarmed anyway; priced at that best case.
- **Bitter Blood (I271), Level 1, Medicinal:** Poison attacks against
  you have Bad Luck (2.2 a flip when poison attacks come, which is when
  you'd drink it). Prevents, doesn't treat, so it stays off Medicine.
- **Chameleon Skin (I272), Level 1, Leather:** Good Luck on Stealth
  flips to hide while you stay still. A weaker, hour-long cousin of
  Part of the Scenery.

## Athletics review (2026-11-22)

- **Bound Across Mountains (T007):** "Maximum jump distance doubled"
  predated the shared climb/jump/swim budget (half your Athletics Skill
  Total a move action, and never more ground than your Speed). Now a
  jump may spend the full Skill Total; the Speed limit stands. The fall
  half lets half your Athletics Skill Total replace half your
  Acrobatics Skill Total (it said the full Athletics total, against
  "another stat"); the designer kept the swap as a special case.
- **Canopy Creeper (T008):** same rules, reworded so "full Speed" plainly
  means climbing costs nothing extra: "ignoring any limit from your
  Athletics" (the designer's wording; "as though it were open ground"
  was tried first).
  An Athletics Technique may lift Athletics' own limit; a Mutagen may
  not (Spider Grip).
- **Trout Seeming (T015):** same rules, worded to match Canopy Creeper:
  "You swim at your full Speed, ignoring any limit from your Athletics."
- **Earthen Mantle Approach (T182): cut.** +2 to all four elemental
  Resists as a Level 3 Style was worth about 3-9 a fight (the base-stat
  test's 1.4-4.4 per point across all four) against 10.8, and stacked
  toward immunity with the Robes, Essence, Ward and Elemental Hide. The
  designer would rather not keep adding flat elemental Resist. Its sim
  setup went with it; old optimizer runs in hall_of_fame/ still name it.

## What Wounded's penalties cost (2026-11-23)

The designer's table forgot Wounded's -2 Speed and found the penalties
brutal. Measured with `experiments/wounded/wounded_check.py` on the
stat_ladder days (every middle party at the Level, the manual's
encounters, paired seeds, 200 days a mix; on-level and a hard day with
one more attacker). Each penalty has its own switch (WOUNDED_DEFENSE,
WOUNDED_SPEED, WOUNDED_BAD_LUCK; defaults are the rule as written).
Raw output: results/wounded/wounded_check_2026-11-23.txt.

Days lost, as written / with that penalty removed (Levels 1, 2, 3):

| | On-level | Hard day |
|---|---|---|
| As written | 8.8 / 6.6 / 10.8% | 39.7 / 30.2 / 53.7% |
| No penalties at all | 6.5 / 5.4 / 9.1% | 33.3 / 26.7 / 49.7% |
| No -2 Defenses | 8.0 / 6.0 / 9.6% | 36.7 / 28.5 / 51.2% |
| No Bad Luck | 8.3 / 6.2 / 10.4% | 38.5 / 29.2 / 52.9% |
| No -2 Speed | 8.7 / 6.5 / 10.6% | 39.2 / 30.2 / 53.4% |
| -1 Defenses, no Speed | 8.0 / 6.3 / 10.1% | 37.6 / 29.2 / 52.2% |

Health left moves the same way (on-level 27.7 / 30.3 / 29.1 as
written, 28.4 / 30.7 / 29.7 with no penalties).

- Wounded as written adds about 1.2-2.3 points of days lost on-level
  (a fifth to a third more lost days) and 3.5-6.4 on a hard day. A
  death spiral, but a moderate one.
- The -2 to Defenses is most of it, then Bad Luck. The -2 Speed
  measures at about nothing.
- Caveat on Speed: the sim's PCs rarely need to get away, so it can't
  see what the table feels, which is that a Wounded character can't
  retreat to safety.

**Decision (designer, 2026-11-23): the -2 Speed is cut.** Wounded is
Bad Luck on all flips and -2 to all Defenses, on main and here. The
sim's WOUNDED_SPEED is now 0.

## Turn-order Styles in the simulator (2026-10-06)

**Simulator fix first.** The round loop walked a snapshot of the turn
order, so a Stagger on an enemy that hadn't acted yet only delayed it
from next round on. Each step now takes the first living unit in the
current order that hasn't acted this round (`combat_sim.run_fight`), so
shifts land at once, the way glossary.md reads.

**Four copies don't work for these.** Turn order is relative: four Quick
Draws move the whole party to the front together, which one character
never could. style_compare.py's four-copy runs swung wildly by party
(Quick Draw 308% with four Hildes, 70% with four Sables; Lie in Wait
235% vs 18%). `turnorder_single.py` puts the Style on one PC of Party
A, with a party-wide Health ladder (one PC's +1 Health = 0.94 points),
800 fights per mix, paired seeds. Each cell is still ±~2 Value of noise,
so read the averages.

| Style (Level, Target) | Hilde (melee) | Sable (bow) | Carrick (thrown) | Average |
|---|---|---|---|---|
| Staggering Blows (test, L1, 3.6) | 3.0 (84%) | 6.4 (177%) | 5.7 (159%) | 5.0 (**140%**) |
| Quick Draw (L1, 3.6) | 12.3 (341%) | 4.3 (119%) | 5.4 (149%) | 7.3 (**204%**) |
| Lie in Wait (L2, 7.2) | 7.4 (103%) | 2.6 (36%) | 1.0 (14%) | 3.7 (**51%**) |
| Command the Tempo (L2, 7.2) | 8.8 (122%) | 12.4 (172%) | 11.9 (165%) | 11.0 (**153%**) |
| Ambush Predator (L3, 10.8) | 16.6 (154%) | 24.5 (226%) | 7.3 (68%) | 16.1 (**149%**) |

What it says about the weight: Staggering Blows (~3.75 places a fight)
measures ~1.35 a place pushing an enemy back, above the penciled 1.0.
Moving yourself up is worth more again for a heavy melee hitter (Quick
Draw on Hilde: she finishes enemies before they act). Moving yourself
down (Lie in Wait) costs more than 1.0 a place for ranged characters,
whose Good Luck doesn't make up for enemies reaching them first.
Enemies never use turn order themselves, and the AI just waits two
places every round, so Lie in Wait's real use (waiting when it pays)
is better than measured.

**Decisions (designer, 2026-10-06).** Turn-order weight goes to 1.35 a
place (balance_weights.csv). Quick Draw to Level 2 (204% of L1 = ~102%
of L2), Command the Tempo to Level 3 (153% of L2 = ~102% of L3), Lie in
Wait to Level 1 (51% of L2 = ~102% of L1; still weak for ranged
characters, accepted). Prereqs moved with each Level. Ambush Predator
lost its [Spades], so it Staggers once on a hit.

**Ambush Predator re-run without [Spades]** (800 per mix): Hilde 16.2
(150%), Sable 23.5 (218%), Carrick 7.9 (73%), average 15.9 (**147%**),
against 149% before. The Spades bonus was only ~0.25 places a hit, ~1.3
Value, inside the noise. Most of its Value is the Good Luck against
creatures that haven't acted, so trimming the Stagger was never going
to bring it down to its Level 3 Target.

**Ambush Predator, final (designer, 2026-10-06):** the Stagger is cut,
leaving "Your attacks against a creature that hasn't taken its turn yet
this round have Good Luck." Level 3 stays. Re-run (800 per mix): Hilde
12.5 (115%), Sable 17.0 (157%), Carrick 2.2 (21%), average 10.6
(**98%**). It now leans on the carrier or an ally getting ahead in the
order (Seize the Moment, Command the Tempo, Lie in Wait on enemies),
which is fine for a Scout Style. Quick Draw (T192) was renamed **Seize
the Moment** in the same pass, since T039 already uses the name.

## Furious Rage re-measured on single carriers (2026-10-07)

The 10-01 four-Hilde run read Furious Rage as −10.0. Re-run with
`turnorder_single.py`'s method (one carrier in Party A, paired seeds,
800 fights per mix, ±~2 Value of noise), with its two halves split
into test-only passives: 'Bleeding Strikes' (the trigger, no cost) and
'No Parry' (the cost, no trigger). 'Plus One Damage' (+1 damage on
every hit) checks how each carrier reads extra damage, since THE TABEL
prices that at 2 a point per attack, ~12.5 a fight.

| Carrier | Furious Rage | Bleeding Strikes | No Parry | Plus One Damage |
|---|---|---|---|---|
| Hilde (2H melee) | −3.1 | +4.2 | −7.7 | +5.2 |
| Browndog (shield) | −8.8 | +6.2 | −13.9 | +6.8 |
| Carrick (thrown) | +4.9 | +4.9 | +0.1 | +16.4 |
| Sable (bow) | | | | +26.6 |

- **The can't-Parry estimate holds.** Losing Parry costs Hilde 7.7
  against the 7.4 it was priced at. A shield fighter loses more and a
  thrower loses nothing, as expected.
- **Extra damage reads very differently by carrier.** Melee carriers
  read low (Hilde's big hits rarely change when an enemy drops; Browndog
  isn't a damage dealer), ranged high. Averaged over all four, +1 damage
  reads 13.8, close to THE TABEL's 12.5, so the Damage weight is fine on
  average.
- **Bleeding is worth about half its weight here.** Pooled over the
  three carriers, Bleeding Strikes reads 0.54× of Plus One Damage
  (15.3 / 28.4; per carrier Hilde 0.81, Browndog 0.91, Carrick 0.30),
  so on THE TABEL's scale it's worth
  ~6.8 a fight, against the 13.9 estimated on 9/29. Stacks on a target
  that's about to die are wasted, and they tick on the enemy's own
  turn, after the party has often finished it. Only one Technique
  measured, so the 4-a-stack Bleeding weight stays as it is until
  another Bleeding source gets checked.
- **Furious Rage as written:** ~6.8 − 7.7 ≈ −1 Value, against a Level 2
  Target of 7.2.

**Decision (designer, 2026-10-07): "You can't Parry" is cut.** Furious
Rage is now just "If one of your attacks hits or is Parried, the target
gains Bleeding." Re-run on Hilde: +4.2, identical to Bleeding Strikes on
the same seeds, as it should be.

### A second Bleeding source: one big dose (2026-10-07)

'Bleeding Dump' (test-only): the first hit each fight adds 5 Bleeding,
Acidic Flask's stack count, as a rider so it doesn't cost an attack.
THE TABEL's tapered curve prices 5 stacks at 4 + 4 + 2 + 1 + 0.5 = 11.5.
Bleeding Strikes was also run on Sable to complete the four carriers.

| Carrier | Bleeding Dump | Bleeding Strikes | Plus One Damage |
|---|---|---|---|
| Hilde | +1.5 | +4.2 | +5.2 |
| Browndog | +1.6 | +6.2 | +6.8 |
| Carrick | +3.3 | +4.9 | +16.4 |
| Sable | +2.9 | +7.0 | +26.6 |
| Sum | 9.3 | 22.3 | 55.0 |

Two ways to read it, which agree closely: the plain average (the sim's
+1 damage averages 13.75 against THE TABEL's 12.5, so its scale is about
right on average), or pooled against Plus One Damage and rescaled to 12.5.

- **Bleeding Dump:** average 2.3, pooled 9.3 / 55.0 × 12.5 = 2.1. About
  **19%** of the 11.5 the curve gives it.
- **Bleeding Strikes over four carriers:** average 5.6, pooled 22.3 /
  55.0 × 12.5 = 5.1. That's ~0.9–1.0 a stack over ~5.6 applications a
  fight. Furious Rage (now just this) is **~70–77%** of its Level 2
  Target, lower than the three-carrier 6.8 above because Sable reads
  damage high and Bleeding comparatively low.

Why so low: these fights last ~3.2 rounds and the party focus-fires, so
the target a Bleeding stack is on usually dies before most of its stacks
tick, and ticks land on the enemy's turn, after the party has acted. A
5-stack dose needs five of the target's turns to pay out in full. The
sim has no solo-boss encounter, which is where Bleeding should realize
the most, so this reads Bleeding in ordinary four-enemy fights only.
The 4-a-stack weight stays as it is pending the designer's call.

### Bleeding on a boss, and letting enemies bleed out (2026-10-07)

Per the designer: add a solo-boss fight, and test a party that leaves
Bleeding enemies alone instead of focus-firing them. Script:
`enemy_sim/bleed_check.py`. New pieces:
- **Brute Boss (L2)**, the Brute as a 2-slot boss per
  ENEMY_ENCOUNTER_DESIGN.md (three times the Health and Upgrades): 33
  Health, otherwise a Brute. Two Level 2 mixes, not in CURRENT_MIXES:
  **Solo Boss** (the boss alone, 2 Slots) and **Boss and Guards** (the
  boss plus two Brutes, 4 Slots).
- **`tactics.LET_BLEED_OUT`** (off by default): the party's default
  targeting skips an enemy whose Bleeding already covers its Health, as
  long as another target is left.

Results, Value per carrier (Hilde, Browndog, Carrick, Sable), 800
fights per mix:

| Fight | Targeting | Bleeding Strikes avg | Bleeding Dump avg | Plus One Damage avg |
|---|---|---|---|---|
| Standard four (4.2 rounds) | focus fire | 5.6 | 2.3 | 13.75 |
| Standard four | bleed out | 6.8 | 2.7 | 13.6 |
| Boss and Guards (2.8 rounds) | focus fire | 1.4 | 1.0 | 13.9 |
| Boss and Guards | bleed out | −7.7 | −27.7 | — |
| Solo Boss (2.0 rounds) | either | 1.4 | 1.3 | 6.4 |

- **The boss doesn't live long enough.** Four PCs kill a 33-Health boss
  in 2 rounds and keep 93% of their Health, so the Health ladder is
  nearly flat (one PC's +1 Health = 0.13 points) and every number on
  that row is mostly noise. Boss and Guards ends in 2.8 rounds, faster
  than the standard four. Neither is the long fight Bleeding needs.
- **Letting enemies bleed out barely helps in standard fights**
  (+1.2 and +0.4, inside the ±2 noise), and **hurts badly with the
  boss's guards.** Bleeding ticks at the end of the bearer's own turn,
  so an enemy left to bleed out still gets one more full turn, and a
  Brute's turn hits hard. The −27.7 is also inflated by that mix's
  small ladder (0.33 a point), but the sign is clear.
- **Conclusion so far:** the sim's fights are too short for Bleeding in
  every mix tried. A boss that lasts needs a design call on how a solo
  boss works for four PCs (more Health and more turns per round, or a
  higher Level), since a 2-slot boss alone is half an encounter by the
  Slot rules. The Bleeding weight stays at 4 a stack until then.

### Solo boss: 4 Slots, two turns a round (2026-10-07)

Per the designer: a solo boss for a party of four is a **4-slot** enemy
that takes **two turns a round**. In the sim: `tunables.SLOT_MULTIPLIER`
gets 4 → 9 (the same curve, each doubling of Slots triples Health and
Upgrades), and `tunables.TURNS_BY_SLOTS = {4: 2}` gives the boss a
second place in the turn order with its own Reflex flip. `run_fight`
now tracks who's acted by order entry instead of by unit, so both turns
happen. **Brute Warlord (L2)** is the Brute at 4 Slots: 105 Health.
Party A beats it 71% of the time, in 4.9 rounds, with 37% of its
Health left on average (losses count as 0), a hard fight but a fair one. The 2-slot boss
alone stays as the **Lone Elite** mix for the record.

Results (Hilde, Browndog, Carrick, Sable), 800 fights each:

| Test | Values | Sum | Pooled, rescaled to 12.5 | Curve |
|---|---|---|---|---|
| Bleeding Strikes | +18.2 +16.4 +25.9 +29.2 | 89.7 | 14.6 | ~13.9 (9/29 estimate) |
| Bleeding Dump (5 stacks) | +18.3 +18.6 +19.4 +19.8 | 76.1 | 12.4 | 11.5 |
| Plus One Damage | +14.8 +12.5 +24.3 +25.4 | 77.0 | 12.5 | 12.5 |

Letting the boss bleed out changes nothing here (one enemy, nothing
else to hit), so both targeting modes read the same.

- **Against a solo boss, THE TABEL's Bleeding weight is right.** The
  5-stack dose reads 12.4 against the curve's 11.5 (107%), and Bleeding
  on every hit 14.6 against ~13.9. Every stack gets to tick.
- **So Bleeding is a boss effect.** Against the standard four-enemy
  fights it's worth about a fifth (the dose) to two-fifths (per hit) of
  the curve; against a solo boss, all of it.
- **Rules question this raised:** Fleeting effects lose a stack at the
  end of the bearer's turn, so a two-turn boss loses two a round. That
  speeds up its Bleeding (good for the party) but halves how long its
  Crippled, Slowed or Harried last. The sim does it that way, matching
  the rules as written.
- The Bleeding weight stays pending the designer's call on how to blend
  boss and ordinary fights.

**Designer (2026-10-07):** a 4-slot boss would be a rare exception;
they've never run one, and 2 Slots is the usual ceiling. So the solo
boss doesn't carry weight in pricing. What matters is Bleeding in an
average fight, with the party playing to it (next section).

### Bleeding in an average fight, with the party playing to it (2026-10-07)

Per the designer: how does Bleeding do in an ordinary fight when the
party tries to make the most of it? Script: `enemy_sim/bleed_strategy.py`,
the standard four mixes, 800 fights each, one carrier at a time.

The carrier plays **Bleed Spreader** (`tactics.target_bleed_spreader`):
enemies with no Bleeding first, then the one with the most Health left
after its Bleeding, so stacks land where they have time to tick. A
second variant also has the whole party leave enemies whose Bleeding
covers their Health (`tactics.LET_BLEED_OUT`).

**A finding about the sim's party, first.** The spread rule alone, with
no Bleeding at all, is worth a lot: Hilde +19.9, Browndog +14.6, Carrick
+33.8, Sable +49.1, against the default focus fire. The default goes for
the lowest current Health, and at the start of a fight that's the front
line (Brutes 9, Hedge Knights 10), while the casters and archers behind
them (11 each) get left alone. Shooting the back line first is much
better, most of all for ranged PCs; Sable gains ~15–20 points of party
Health left in Frontline, Shield Wall and Warband, and loses ~8 in Horde,
where the "healthiest" enemies are the casters behind a screen of
goblins. Every recorded baseline uses the default, so this hasn't been
changed; flagged for the designer.

So each Bleeding variant below is measured against the same spread rule
without Bleeding:

| Carrier | Strikes, spread | Dump, spread | Strikes, spread + bleed out | Dump, spread + bleed out |
|---|---|---|---|---|
| Hilde | +1.4 | +1.4 | +1.0 | −27.9 |
| Browndog | +4.3 | +3.3 | +3.2 | −2.7 |
| Carrick | +1.0 | +2.1 | +0.3 | −22.9 |
| Sable | +4.8 | +0.7 | +3.0 | −55.0 |
| Average | **2.9** | **1.9** | 1.9 | −27.1 |

Against focus fire (earlier sections): Strikes 5.6, Dump 2.3.

- **Spreading Bleeding makes it worse.** On the focus target a stack
  speeds up a kill the party is already making; on a fresh target it's
  1 damage that doesn't change when that enemy drops.
- **Letting enemies bleed out is a trap.** Bleeding deals 1 a turn, so
  an enemy with 5 Health and 5 stacks keeps acting for five more turns.
  With the 5-stack dose the party walks away from a live enemy for most
  of the fight.
- **So the best play is the plain one,** focus fire, and Bleeding in an
  average fight is worth what the focus-fire runs measured: about **1 a
  stack** when stacks come one per hit, and about **2 for a 5-stack
  dose** on one target.

A curve that fits both: `value(n) = 1 + 0.25 × (n − 1)` for n stacks on
one target from one application (1 stack = 1, 5 stacks = 2.0), and 1 per
application for a per-hit stream. THE TABEL's current curve gives 4 and
11.5. Not applied; pending the designer.

## Party targeting: threat per Health (2026-10-07)

Per the designer: fix the party's default targeting before repricing
Bleeding. The old default (`target_focus_wounded`, the designer's
earlier "focus the most wounded, closest to the party" order) goes for
the lowest current Health, which at the start of a fight is the front
line, so the casters and archers behind it got left alone.

**New default, `tactics.target_threat`** (`tactics.PARTY_TARGETING =
'threat'`; `'wounded'` restores the old rule): rate each enemy by the
damage it's expected to take off the party per attack (its chance to
beat the party's average Defense against it, times its damage after the
party's average Resist to that type) divided by its current Health.
Multiply by how many attacks this PC can make on it this turn after
walking into range, and take the best. That's still focus fire (a
wounded enemy rates higher), goblin minions with 3 Health still go first,
and a melee PC won't walk past one enemy to reach another. A support
enemy is rated on its backup attack.

Party results, 400 fights per cell, old → new:

| Party | Mix | Win % | Health left | Rounds |
|---|---|---|---|---|
| A | Frontline | 90 → 98 | 47.5 → 65.1 | 3.4 → 2.8 |
| A | Shield Wall | 72 → 96 | 29.0 → 57.5 | 5.1 → 4.2 |
| A | Warband | 97 → 100 | 56.5 → 79.3 | 4.7 → 4.2 |
| A | Horde | 94 → 95 | 54.6 → 55.2 | 3.2 → 3.1 |
| D | Frontline | 84 → 85 | 48.5 → 51.3 | 4.5 → 4.4 |
| D | Shield Wall | 88 → 93 | 60.8 → 66.7 | 4.6 → 4.5 |
| D | Warband | 94 → 98 | 78.7 → 85.1 | 6.0 → 6.5 |
| D | Horde | 92 → 88 | 51.4 → 49.8 | 4.4 → 4.5 |

Party A gains a lot, Party D a little (its melee-heavy lineup mostly
can't reach the back line anyway). Every encounter and Style result
recorded before this used the old rule. The encounters are now easier
than they were tuned to be; not retuned yet.

### Bleeding under the new targeting (2026-10-07)

`enemy_sim/bleed_reprice.py`, standard four mixes, 800 fights each.
Party A base 62.6 (was 42.6), 3.6 rounds (was 4.2); one PC's +1 Health =
0.63 points.

| Carrier | Bleeding Strikes | Bleeding Dump | Plus One Damage |
|---|---|---|---|
| Hilde | +2.0 | +0.3 | +3.4 |
| Browndog | +2.9 | +0.7 | +4.0 |
| Carrick | +2.8 | +0.7 | +8.3 |
| Sable | +4.4 | +1.9 | +19.3 |
| Sum | 12.1 | 3.6 | 35.0 |

Plus One Damage averages 8.75, under THE TABEL's 12.5, since easier
fights compress the scale. Pooled against it and rescaled to 12.5:
Bleeding Strikes 12.1 / 35.0 × 12.5 = **4.3** a fight (~0.8 a stack over
~5.6 applications), Bleeding Dump 3.6 / 35.0 × 12.5 = **1.3** for 5
stacks. A curve that fits: `0.8 + 0.125 × (n − 1)` for n stacks in one
application. Shorter fights make Bleeding worth even less than under the
old targeting (5.1 and 2.1 by the same pooled method). Retuning the
encounters back to their old difficulty would lengthen fights again, so
the Bleeding number isn't locked until that's decided.

### How much extra damage Bleeding actually lands (2026-10-07)

Per the designer, Bleeding is meant as about one extra point of damage
most of the time, with diminishing returns built in (RULES_DESIGN.md,
"Bleeding is extra damage that runs out on its own"). So this counts
damage instead of reading Value off the Health ladder:
`enemy_sim/bleed_points.py` counts Bleeding ticks that land on living
enemies per fight, and, for comparison, Plus One Damage's +1s that land
on live Health (overkill excluded). New test passive: 'Bleeding Once',
a single stack on the carrier's first hit each fight. Party targeting
is the new threat default; 800 fights per mix.

| Carrier | Once (1 stack) | Strikes (1 per hit or Parry) | Dump (5 stacks) | Plus One Damage |
|---|---|---|---|---|
| Hilde | 0.15 | 0.90 | 0.16 | 0.93 |
| Browndog | 0.20 | 1.02 | 0.23 | 1.22 |
| Carrick | 0.12 | 0.75 | 0.13 | 1.90 |
| Sable | 0.20 | 1.10 | 0.21 | 2.90 |
| Average | **0.17** | **0.94** | **0.18** | 1.74 |

- **A per-hit Bleeding source lands about one extra point a fight**,
  right on the designer's intent.
- **Each application ticks about 17% of the time**, single stack or
  stream alike (0.94 points over ~5.6 applications = 0.17). Stacks go
  on the focus target, which usually dies before the end of its own
  next turn, when the stack would tick.
- **Extra stacks in one application add almost nothing**: 5 stacks land
  0.18 points against one stack's 0.17. The drop-off past the first
  stack isn't just sharp; in these fights it's nearly total.
- Plus One Damage lands only 1.74 of its ~3.75 hits' worth, since the
  rest is overkill on a target that was dying anyway.

Realization depends on fight length. These are the current encounters
under the new targeting (3.6 rounds, easier than they were tuned to be),
so retuning the encounters would raise it somewhat.

### Imperfect focus fire (2026-10-07)

Per the designer: what if the party mostly focuses fire, but not
perfectly - some stay at range, some just attack twice if they can
instead of trying to drop one target? New mode `tactics.PARTY_TARGETING
= 'table'` (`target_table`): a PC that can already attack something
twice without moving picks the best of those by threat per Health
(melee swings at whoever's next to it, ranged shoots what's in range
from where it stands); only a PC with nothing in reach uses the full
threat rule; and a quarter of turns (`TABLE_SLOPPINESS`) just go for
the nearest enemy. Script: `enemy_sim/party_targeting_compare.py`, 400
fights per mix.

| Mode | Party A win / Health left / rounds | Party D win / Health left / rounds |
|---|---|---|
| wounded (old) | 88% / 46.9 / 4.1 | 89% / 59.8 / 4.9 |
| threat (current default) | 97% / 64.3 / 3.6 | 91% / 63.2 / 5.0 |
| table | 94% / 60.6 / 3.6 | 93% / 62.5 / 4.9 |

Extra damage Bleeding lands per fight, Party A carriers (Hilde,
Browndog, Carrick, Sable):

| Mode | Once (1 stack) | Strikes (per hit or Parry) | Dump (5 stacks) |
|---|---|---|---|
| wounded | 0.20 | 0.95 | 0.23 |
| threat | 0.16 | 0.94 | 0.18 |
| table | 0.24 | 1.04 | 0.28 |

**Bleeding barely moves with how the party targets.** A per-hit source
lands about one point a fight in every mode, a single stack about a
fifth of a point, and a 5-stack dose only a little more than one stack.
Sloppier focus helps Bleeding a touch (more enemies survive to the end
of their turn), but not enough to change its price.

### Bleeding valuation, step by step (2026-10-07)

Party targeting is now `'table'` by default, per the designer. Every
number below uses it.

**1. The mechanic, checked against the sim.** glossary.md: Bleeding is
Fleeting, so one stack comes off at the end of the bearer's own turn,
and that stack deals 1 Health loss. combat_sim does exactly that at the
end of `_take_enemy_turn`, after the enemy has acted. So a stack only
pays if its target lives to the end of its own next turn.

**2. How often that happens** (`enemy_sim/bleed_fate.py`, the four
carriers × four mixes × 400 fights). For the single stack from Bleeding
Once: it ticked 23.8% of the time, its target died before the end of its
next turn 71.1%, and the carrier never hit 5.1%. Half the time the
target had already acted that round, so it had to survive the rest of
the round and its own next turn. Across every enemy, not just Bleeding
targets, the number of its own turns it finished after first taking
damage: none 59.7%, one 32.3%, two 5.9%, three or more 2.1%.

**3. What a tick is worth.** A Bleeding tick is 1 guaranteed Health
loss on an enemy, which THE TABEL prices at Health's rate, 4. (The
Value-ladder runs suggest a tick is worth a bit less than an immediate
point, since it lands after the enemy has acted; 4 is kept for
simplicity.)

**4. Per stack.** The first stack in an application: 0.24 × 4 ≈ **1.0**.
Each further stack in the same application needs another turn survived:
Bleeding Dump (5 stacks) landed 0.28 points against Bleeding Once's 0.24,
so stacks 2–5 add 0.04 points together, about 0.04 Value each. Old
curve: 4, 4, 2, 1, 0.5 (assumed every stack ticks until the 2-stack
taper).

**5. Per-hit sources.** Bleeding Strikes (one stack per hit or Parry,
~5.6 applications a fight) landed 1.04 points, so ~0.19 a stack, a bit
below a single stack's 0.24 since repeat stacks pile on the same target.
That's ~4.2 Value a fight, about one extra point of damage, as designed.

**6. Cross-check with the Value ladder** (party Health left, not a damage
count): Bleeding Strikes measured 4.3 a fight under 'threat' targeting
and 5.6 under the old 'wounded' rule, both rescaled to THE TABEL's
damage weight. The count says 4.2. Two different methods agree within
the ladder's noise.

**7. The main uncertainty** is step 2: how often a hit enemy lives
through its next turn. The sim's enemies have 9–11 Health against PC
hits of ~5–8 after Resist, so most die within a round of being focused.
If enemies at the table last longer, the first stack is worth
4 × (that chance): 50% → 2, 75% → 3. The old "a bit below full price"
matches about 75%.

### Enemy toughness, and Bleeding against a +1 damage (2026-10-07)

The designer's read of their table: once an enemy has taken a hit, it
gets another full turn **about half the time**. Bleeding is a core
mechanic (the stand-in for raw damage), so the sim's enemy toughness got
checked against that before repricing.

**Toughness** (`enemy_sim/enemy_toughness.py`, Party A, 'table'
targeting, 200 fights per mix; the multiplier scales every enemy's
Health):

| Enemy Health | Acts again after its first hit | After any hit | Hits to kill | Party wins | Health left |
|---|---|---|---|---|---|
| ×1 (as built) | 40% | 27% | 2.44 | 94% | 60.4 |
| ×1.25 | 52% | 36% | 2.97 | 84% | 45.8 |
| ×1.5 | 63% | 45% | 3.46 | 66% | 32.4 |
| ×2 | 73% | 56% | 4.22 | 42% | 19.0 |

The enemies are built to the design's own Health formula, so the gap is
the party's offense: Party A hits 65% of the time for 4.2 after Resist
(Hilde 54% / 5.9, Browndog 56% / 4.3, Carrick 81% / 4.0, Sable 68% /
3.5), against the value economy's baseline of ~50% for ~2.25 (RULES_
DESIGN.md, "Baseline damage-over-Resist assumption"). The designer's
"about half" matches **×1.25**, which also puts the fights back near the
difficulty the encounters were tuned to under the old targeting (88% /
46.9).

**Changing when Bleeding ticks doesn't help** (`tunables.BLEED_MODE`
test variants): ticking at the end of each round, or on the next
damaging hit, lands about the same as the rule as written (one stack:
0.25–0.27 points at ×1, 0.34 at ×1.25). The stack's problem isn't its
timing; an extra point on an enemy that's about to die is wasted
whenever it arrives.

**That applies to plain damage too**, so the fair price compares
Bleeding with a +1 on a hit measured the same way, not with a point that
always counts. THE TABEL prices damage nominally (4 per point on a hit
that lands). `enemy_sim/bleed_vs_damage.py`, 400 fights per mix:

| Enemy Health | A Bleeding stack lands | A +1 on a hit lands | Stack, as a share of a point | Value |
|---|---|---|---|---|
| ×1 | 25% | 62% | 0.40 | 1.6 |
| ×1.25 | 34% | 71% | 0.48 | **1.9** |

At the designer's table toughness, a first stack is worth about half a
nominal point of damage: ~2, against THE TABEL's 4. Further stacks in
the same application: Bleeding Dump landed 0.43 against Bleeding Once's
0.32 at ×1.25, so stacks 2–5 add 0.11 together, ~0.04 of a point each,
~0.15 Value each. A per-hit source (Bleeding Strikes) landed 1.51 points
at ×1.25, 1.51 / 0.71 = 2.1 nominal points, ~8.5 Value a fight
(Furious Rage: ~118% of its Level 2 Target).

### Bleeding at Level 1, the table-matched setup (2026-10-08)

Per the designer, a ~90 XP party fights Level 1 enemies, and at Level 1
the sim's sample characters (the players' starting builds) come out
close to the table's fight length, losses and Downs (TABLE_PLAY_NOTES.md,
"Third round"), with every table-play stage on. In that setup, Party A
carriers, 400 fights per mix:

- A single stack lands **24%** of the time; a +1 on a hit lands **61%**.
  First stack = 0.24 / 0.61 = 0.40 of a nominal point = **1.6 Value**.
- Bleeding on every hit or Parry (Bleeding Strikes): **0.97** points a
  fight, about one extra point, as designed. In nominal points 0.97 /
  0.61 = 1.6, so **~6.4 Value** a fight (Furious Rage: ~88% of its Level 2
  Target of 7.2).
- A 5-stack dose: **0.26** points, so stacks 2–5 add next to nothing.

Three setups now agree on the first stack: 1.6 (Level 2 as built), 1.9
(Level 2, enemy Health ×1.25), 1.6 (Level 1). Proposed: **~1.6 for the
first stack in an application, ~0.1 for each further stack in it**,
against THE TABEL's current 4 and 4, 2, 1, 0.5. Pending the designer.

### Bleeding with real cards, and Fleeting's skip (2026-10-09)

The sim now plays with real cards (TABLE_PLAY_NOTES.md, "Fourth
round"), which makes Level 1 fights shorter: Party A 2.7 rounds, from
3.6. Same setup as above (Party A carriers, 400 fights per mix):

- A single stack lands **12%** of the time; a +1 on a hit lands **54%**.
  First stack = 0.12 / 0.54 = 0.23 of a nominal point = **0.9 Value**.
- Bleeding on every hit or Parry lands **0.3** points a fight on Hilde
  and **0.6** on Sable, down from 0.97.

That's with Fleeting's skip read as the same-turn case (a stack the party
puts on an enemy on its own turn decays as before). The glossary's text
as written skips the first removal of every fresh effect, and then a
first stack only deals its point at the end of the target's second turn:
it lands **1%** of the time (**~0.05 Value**), and every-hit Bleeding
0.02-0.05 points a fight. The designer settled it the same day: the skip
is same-turn only and Bleeding never skips, so the **~0.9** above is the
number (re-run after the change: 12% against 54%, 0.92 Value).

So the proposed ~1.6 for a first stack no longer holds once the party
has its cards; it's ~0.9. The reprice itself is still pending.

### Bleeding, full breakdown on the current sim (2026-10-09)

Level 1, Party A (Hilde, Browndog, Carrick, Sable), 300 fights per mix,
with cards, the same-turn Fleeting skip (Bleeding exempt) and enemy
Hearts. Extra points of damage landing on live Health per fight, the
test effect on one carrier:

| Carrier | One stack, first hit | Every hit or Parry | 5 stacks, first hit | +1 damage on every hit |
|---|---|---|---|---|
| Hilde | 0.05 | 0.30 | 0.06 | 0.63 |
| Browndog | 0.15 | 0.57 | 0.16 | 0.90 |
| Carrick | 0.11 | 0.52 | 0.12 | 1.40 |
| Sable | 0.16 | 0.61 | 0.17 | 1.74 |

First stack against a +1 on a hit (bleed_vs_damage.py), and how it moves
with longer fights and the two alternative tick timings in BLEED_MODE:

| Setup | First stack lands | +1 on a hit lands | First stack worth |
|---|---|---|---|
| As built | 12% | 54% | 0.9 Value |
| Enemy Health x1.25 | 20% | 64% | 1.2 Value |
| Enemy Health x1.5 | 25% | 70% | 1.4 Value |
| Ticks at the end of the round | 14% | 54% | 1.1 Value |
| A damaging hit takes a stack off for +1 | 2% | 54% | 0.2 Value |

Every-hit Bleeding with the alternative timings (Hilde / Sable): end of
round 0.43 / 0.39, on a damaging hit 0.32 / 0.54, against 0.30 / 0.61 as
built.

### Other ways Bleeding could work (2026-10-09)

The designer asked whether a different rule could get Bleeding to its
goal (about one extra point a fight, feels effective, not free damage).
Each candidate is a test switch in tunables.py (BLEED_MODE, BLEED_OUT);
the party's Bleeding on enemies only. Level 1, Party A, 300 fights per
mix; extra points a fight on Hilde / Sable.

| Rule | First stack worth | Every hit or Parry | 5 stacks on first hit |
|---|---|---|---|
| As written (ticks at the end of the bearer's turn) | 0.9 Value | 0.30 / 0.61 | 0.06 / 0.17 |
| Ticks at the start of the bearer's turn | 0.9 | 0.30 / 0.61 | 0.06 / 0.17 |
| Ticks each time the bearer attacks | 0.9 | 0.35 / 0.68 | 0.09 / 0.20 |
| Bleeds out (Downed) at 1 Health | 1.0 | 0.34 / 0.70 | 0.07 / 0.18 |
| Bleeds out at its stacks, at most 2 | 1.0 | 0.38 / 0.82 | 0.23 / 0.31 |
| Bleeds out at 2 Health | 1.5 | 0.64 / 1.08 | 0.23 / 0.31 |
| Bleeds out at its stacks, no cap | 1.0 | 0.39 / 0.83 | 0.88 / 1.64 |
| (A plain +1 damage on every hit) | | 0.63 / 1.74 | |

- When in the bearer's turn the stack comes off doesn't matter at all:
  the trouble is that a bleeding enemy usually dies before its next
  turn, not when in that turn it bleeds.
- Only a rule that pays out before that turn helps, and bleeding out is
  the one that does it without becoming flat damage: it only ever
  finishes an enemy that's already at 1-2 Health, once.
- Uncapped "bleed out at its stacks" makes a 5-stack dose worth almost a
  +1 on every hit: that's free damage, the thing to avoid.

### Bleeding executes: breakpoints against straight damage (2026-10-09)

The designer's idea: when a creature's Health is at or below some
share of its Bleeding stacks, the stacks and the Health cancel out (all
stacks removed, Health to 0), and Bleeding should never be as useful as
the same amount of straight damage. Each breakpoint is BLEED_OUT in
tunables.py ('x1/2' = half the stacks rounded down, 'x1/2up' rounded
up). Level 1, Party A, 300 fights per mix, Hilde / Sable as carrier;
extra points landing a fight, with the share of what the same straight
damage lands (+1 on the first hit 0.31 / 0.55, +1 on every hit
0.63 / 1.74, +5 on the first hit 0.89 / 2.17).

| Execute at Health at or below | 1 stack, first hit | 1 stack every hit or Parry | 2 stacks every hit or Parry | 5 stacks, first hit |
|---|---|---|---|---|
| Never (as written) | 0.05 / 0.16 (16% / 29%) | 0.30 / 0.61 (48% / 35%) | 0.31 / 0.62 (49% / 36%) | 0.06 / 0.17 (7% / 8%) |
| A third of its stacks | same as never | 0.30 / 0.61 | | 0.07 / 0.18 (8% / 8%) |
| **Half its stacks, rounded down** | same as never | 0.31 / 0.65 (49% / 37%) | 0.41 / 0.85 (65% / 49%) | 0.23 / 0.31 (26% / 14%) |
| Half its stacks, rounded up | same as never | 0.34 / 0.70 (54% / 40%) | 0.49 / 0.99 (78% / 57%) | 0.83 / 0.57 (93% / 26%) |
| Two thirds of its stacks | same as never | 0.31 / 0.65 | | 0.83 / 0.57 (93% / 26%) |
| All its stacks | same as never | 0.39 / 0.83 (62% / 48%) | | 0.88 / 1.64 (99% / 76%) |
| 2, flat | 0.16 / 0.22 (52% / 40%) | 0.64 / 1.08 (102% / 62%) | | 0.23 / 0.31 (26% / 14%) |

- A share of the stacks only does anything once stacks pile up, so a
  single stack never executes (half of 1 rounds to 0) and one stack per
  hit barely moves: it decays about as fast as it's applied.
- Rounded down, half the stacks stays at or under two thirds of
  straight damage everywhere measured. Rounding up, or any share above
  a half, puts a 5-stack dose at 93% of a straight +5 on Hilde: her big
  hit leaves a typical enemy at about 3 Health, and a threshold of 3
  finishes it there.
- A source that applies 2 stacks per trigger is what half-the-stacks
  pays off: 0.85 a fight on Sable, against 0.62 with no execute. Without
  an execute the second stack is worth nothing (0.62 against 0.61).
- Flat 2 is the only rule that reaches straight-damage parity (Hilde's
  every-hit Bleeding, 102%).

### Bleeding builds in real parties (2026-10-09)

Per the designer: give some sample characters Bleeding options and see
how they work out. sample_pcs.csv's "(Bleed)" rows, each within the
character's real XP: Hilde with Furious Rage (on her real export, never
modeled before), Felix's Battle Maneuver with Battering x3 in place of
Half Guard x3, Jackal's Bottomless Bottles making Acidic Flasks (Level 1,
2 Gold, 5 + [Clubs] Bleeding, no damage) instead of Bottled Fire (8 Fire
damage), and Beornhard with two Level 1 War Magic copies swapped for one
Level 2 copy with Lance, Sanguine and Destructive. `bleed_builds.py`,
Level 1, 200 fights per mix.

One swap at a time, in a party of all four (base: 2.45 rounds, Down 18%,
Wounded 55%):

| Swapped in | As written: rounds / Down / Bleeding a fight | Half-stacks execute, Furious Rage 2 stacks: rounds / Down / Bleeding / bled out |
|---|---|---|
| Hilde, Furious Rage | 2.44 / 18% / 0.18 | 2.43 / 18% / 0.22 / 0.03 |
| Felix, Battering | 2.47 / 22% / 0.23 | 2.46 / 22% / 0.29 / 0.04 |
| Jackal, Acidic Flasks | 3.34 / 36% / 0.93 | 3.13 / 33% / 1.96 / 0.50 |
| Beornhard, Sanguine | 2.93 / 28% / 0.38 | 2.64 / 21% / 2.44 / 0.69 |

In the sample parties (base → Bleeding builds):

| Party | As written | Half-stacks execute |
|---|---|---|
| A (Hilde with Furious Rage) | 2.78 → 2.75 rounds | 2.78 → 2.75 |
| S (Felix and Jackal) | 3.75 → 5.42 rounds, loses 1% → 13% | 3.75 → 5.12, loses 1% → 9% |
| T (Beornhard) | 2.78 → 3.29 rounds | 2.78 → 3.02 |
| All four | 2.45 → 3.93 rounds, Down 18% → 49% | 2.45 → 3.33, Down 18% → 38% |

- Furious Rage on Hilde and Battering on Felix barely register either
  way: a fifth of a point to a third of a point a fight.
- The trades are the problem: an Acidic Flask replaces an 8-damage
  Bottled Fire, and Sanguine turns a 9-damage spell into stacks. As
  written, both are big losses. The execute nearly makes Sanguine even
  (Down 21% against 18%) and halves the Acidic Flask's loss.
- With the execute applying to PCs too (enemy Poison on them), PCs bled
  out 0.01-0.08 times a fight averaged over the four mixes, and it added
  a point or two to "someone Down". All of it is Warband, whose two
  Skulking Footpads Poison for 2 Bleeding a hit: there a PC bleeds out
  in about one fight in three (party S, 0.33 a fight).

### The execute on everyone, and stronger Acidic Flasks (2026-10-09)

Per the designer, Bleeding works identically for every creature: the
execute now applies to PCs too, with no PC switch. Level 1, 300 fights
per mix (200 for the builds below), half-the-stacks execute.

**On the sample parties** (no Bleeding builds; the only Bleeding is
Warband's Skulking Footpads Poisoning PCs for 2 a hit): someone Down
moves A 20% → 20%, T 19% → 20%, S 35% → 38%, U 24% → 24%, D 24% → 25%,
H 18% → 19%. Rounds and losses don't move.

**Acidic Flask strength**, Jackal's Bottomless Bottles making flasks (six
a fight) in place of Bottled Fire (three), in a party of Hilde, Felix,
Jackal and Beornhard (with Bottled Fire: 2.45 rounds, Down 20%):

| Flask | As written: rounds / Down | Execute: rounds / Down / bled out a fight |
|---|---|---|
| 5 + [Clubs], no damage (current) | 3.34 / 36% | 3.14 / 34% / 0.50 |
| 7 + [Clubs] | 3.33 / 36% | 2.97 / 31% / 0.88 |
| 9 + [Clubs] | 3.33 / 36% | 2.83 / 29% / 1.14 |
| 5 + [Clubs] and 4 damage | 2.77 / 27% | 2.69 / 27% / 0.34 |
| 7 + [Clubs] and 2 damage | 3.19 / 33% | 2.90 / 31% / 0.79 |
| 9 + [Clubs] and 2 damage | | 2.79 / 29% / 0.99 |

- As written, a flask's size doesn't matter at all (5, 7 and 9 stacks
  all land 0.93 points a fight). The execute is what makes stacks count.
- No flask version catches Bottled Fire, a Level 2, 4-Gold item against
  a Level 1, 2-Gold one, even with twice as many thrown.

**The other builds** with the execute on everyone, same party:
Beornhard's Sanguine 2.65 rounds / Down 22%; Felix's Battering 2.49 /
23%; Hilde's Furious Rage at 2 stacks 2.44 / 20%. All four together, with
7-stack flasks and Furious Rage at 2: 3.12 rounds, Down 36%, 6.7 Bleeding
a fight and 1.65 enemies bled out.

### Bleeding levers: tick size, execute thresholds, and others (2026-10-16)

Per the designer: move Bleeding's levers (the execute threshold, how many
stacks a tick takes off, anything else) and see which gets it near its
goal: effective, about one extra point a fight, never as good as the same
straight damage. Two new test switches in tunables.py: `BLEED_TICK` (how
many stacks come off per tick, each dealing 1: 1 as written, 2, 3, half
rounded up, or all) and `BLEED_WOUND` (a damaging hit on a Bleeding
creature deals +1, stacks stay). Both apply to every creature.
`bleed_levers.py` runs the grid. Level 1, Party A, 500 fights per mix,
Hilde / Sable as carrier; extra points landing on live Health a fight,
with the share of the same straight damage in brackets (+1 on the first
hit 0.30 / 0.54, +1 on every hit 0.62 / 1.72, +5 on the first hit
0.86 / 2.12). A big tick only counts what lands on live Health, like the
twins.

**Why the tick barely matters as written.** A Level 1 enemy that's been
hurt finishes another of its own turns 21% of the time, a second one
under 1% (×1 Health, Party A). Bleeding gets one tick at most, so a 5-stack
dose deals 1 and the rest falls off with the body. That gives a hand
formula that matches the sim: a dose of S stacks with a tick of N is
worth about **p × min(S, N, h) / h** of the same straight damage, where p
is the chance a single stack ticks for that carrier (Hilde 16%, Sable
30%) and h is what a +5 lands against a +1 (2.9 for Hilde, 3.9 for
Sable).

| 5-stack dose, share of a straight +5 | Tick 1 | Tick 2 | Tick 3 | All |
|---|---|---|---|---|
| Hilde, hand estimate | 6% | 11% | 16% | 16% |
| Hilde, sim | 6% | 11% | 15% | 17% |
| Sable, hand estimate | 8% | 15% | 23% | 30% |
| Sable, sim | 8% | 16% | 22% | 29% |

So no tick size can reach straight damage: at most it's p of it, the
chance the target lives through its turn.

**The grid**, as built (×1 enemy Health):

| Rule | 1 stack, first hit | 1 stack every hit or Parry | 2 stacks every hit or Parry | 5 stacks, first hit |
|---|---|---|---|---|
| As written | 0.05 / 0.16 (16% / 30%) | 0.30 / 0.63 (48% / 37%) | 0.31 / 0.63 | 0.05 / 0.17 (6% / 8%) |
| Tick 2 | same | 0.36 / 0.79 (58% / 46%) | 0.58 / 1.21 | 0.10 / 0.33 (11% / 16%) |
| Tick 3 | same | 0.36 / 0.79 (58% / 46%) | 0.62 / 1.34 | 0.13 / 0.47 (15% / 22%) |
| Tick half, rounded up | same | 0.30 / 0.64 (49% / 37%) | 0.38 / 0.81 | 0.13 / 0.47 (15% / 22%) |
| Tick all | same | 0.35 / 0.79 (58% / 46%) | 0.65 / 1.43 | 0.14 / 0.61 (17% / 29%) |
| Execute at half the stacks | same | 0.31 / 0.66 (49% / 38%) | 0.41 / 0.86 | 0.23 / 0.30 (26% / 14%) |
| Execute at a third | same | 0.30 / 0.63 (48% / 37%) | 0.33 / 0.71 | 0.07 / 0.19 (8% / 9%) |
| Tick 2 + execute at half | same | 0.37 / 0.82 (59% / 48%) | 0.67 / 1.43 | 0.23 / 0.40 (27% / 19%) |
| Tick 3 + execute at half | same | 0.36 / 0.82 (59% / 48%) | 0.69 / 1.51 | 0.24 / 0.57 (28% / 27%) |
| **Tick half + execute at half** | same | 0.31 / 0.67 (50% / 39%) | 0.47 / 1.02 | 0.24 / 0.56 (28% / 27%) |
| Wound +1 | 0.05 / 0.18 | 0.61 / 1.14 (98% / 67%) | 0.70 / 1.24 | 0.06 / 0.18 (7% / 9%) |

**At the table's toughness.** The designer's table has a hit enemy act
again about half the time (TABLE_PLAY_NOTES.md, open question 4); the sim
gets there with enemy Health ×1.75 (×1 21%, ×1.25 33%, ×1.5 43%, ×1.75
53%, ×2 60%). Same grid at ×1.75 (twins: +1 on the first hit 0.49 /
0.81, +1 on every hit 1.36 / 3.78, +5 on the first hit 2.31 / 3.65):

| Rule | 1 stack, first hit | 1 stack every hit or Parry | 2 stacks every hit or Parry | 5 stacks, first hit |
|---|---|---|---|---|
| As written | 0.18 / 0.46 (36% / 57%) | 1.01 / 2.17 (74% / 57%) | 1.12 / 2.25 | 0.25 / 0.54 (11% / 15%) |
| Tick 2 | same | 1.20 / 3.02 (91% / 79%) | 1.84 / 4.04 | 0.42 / 1.00 (18% / 27%) |
| Tick 3 | same | 1.19 / 3.05 (91% / 80%) | 2.01 / 4.77 | 0.56 / 1.42 (24% / 39%) |
| Tick half, rounded up | same | 1.03 / 2.31 (77% / 61%) | 1.44 / 3.36 | 0.55 / 1.39 (24% / 38%) |
| Tick all | same | 1.18 / 3.09 (91% / 80%) | 2.18 / 5.34 | 0.79 / 2.02 (35% / 55%) |
| Execute at half the stacks | same | 1.03 / 2.34 (77% / 61%) | 1.40 / 3.07 | 0.41 / 0.86 (18% / 23%) |
| Execute at a third | same | 1.00 / 2.22 (75% / 59%) | 1.22 / 2.59 | 0.28 / 0.57 (12% / 16%) |
| Tick 2 + execute at half | same | 1.21 / 3.15 (94% / 81%) | 2.04 / 4.65 | 0.52 / 1.15 (23% / 31%) |
| Tick 3 + execute at half | same | 1.20 / 3.16 (94% / 81%) | 2.14 / 5.12 | 0.66 / 1.55 (29% / 42%) |
| **Tick half + execute at half** | same | 1.04 / 2.46 (80% / 64%) | 1.62 / 3.88 | 0.65 / 1.52 (29% / 42%) |
| Wound +1 | 0.39 / 0.79 (80% / 98%) | 2.08 / 4.40 (158% / 114%) | 2.52 / 5.00 | 0.54 / 1.02 (24% / 28%) |

**The real builds** (`bleed_builds.py`, 200 fights per mix, ×1 Health;
rounds, with how often the party loses or someone goes Down; base
parties A 2.8, S 3.8 / loses 1%, T 2.8, X 2.5 / Down 20%):

| Rule | A, Hilde with Furious Rage | S, Felix Battering and Jackal's flasks | T, Beornhard's Sanguine | X, all four |
|---|---|---|---|---|
| As written | 2.75 | 5.42 / loses 13% | 3.29 | 3.93 / Down 49% |
| Tick 2 | 2.76 | 5.28 / 10% | 3.27 | 3.77 / 51% |
| Tick 3 | 2.76 | 5.11 / 9% | 3.25 | 3.58 / 52% |
| Tick half | 2.76 | 5.13 / 10% | 3.18 | 3.50 / 49% |
| Tick all | 2.77 | 4.70 / 6% | 3.12 | 3.20 / 47% |
| Execute at half | 2.76 | 5.14 / 9% | 3.03 | 3.34 / 39% |
| Tick 2 + execute at half | 2.77 | 5.03 / 9% | 3.02 | 3.25 / 40% |
| Tick 3 + execute at half | 2.77 | 4.89 / 8% | 3.02 | 3.15 / 40% |
| Tick half + execute at half | 2.77 | 4.88 / 8% | 2.98 | 3.15 / 39% |

Bigger ticks hit PCs too (Warband's Footpads Poison for 2 a hit): base
parties' someone Down stayed within 18-21% under every rule, and PCs bled
out 0.05 times a fight or less.

- **Two kinds of source want different things.** A trickle (one stack a
  hit, Furious Rage) already lands about one extra point a fight at the
  table's toughness as written (1.0 Hilde, 2.2 Sable, 74% / 57% of a +1
  on every hit). Bigger ticks push it toward straight damage (tick 2:
  91% on Hilde). A dose (Acidic Flask, Battering, Sanguine) is what's
  weak: 11-15% of the same straight damage as written.
- **Tick half, rounded up, separates them.** One or two stacks still
  tick 1, so a trickle barely moves (77% / 61%); a 5-stack dose ticks 3,
  so it lands two to three times as much (2.2-2.8x). With the half-stacks execute on
  top it's the best rule on the real builds (T 2.98 rounds against 2.81
  base; X 3.15) while trickles stay at 80% / 64%.
- **On a dose, no tick rule can beat straight damage** (the hand formula:
  at most p of it). Trickles get closer because Furious Rage-style
  triggers also fire on a Parry, where straight damage gets nothing. Only
  the execute and the wound can pass straight damage, and the wound does: +1 on
  a hit against a Bleeding creature is just +1 damage once anything has
  applied a stack (158% of a +1 on every hit on Hilde at ×1.75). Out.
- **No rule makes the trade builds even.** Sanguine turns damage into
  stacks one for one, and a stack is worth at most p of a point, so the
  trade loses under every rule (T: 2.98 at best, against 2.81). The fix
  there is the Feature (more stacks per point, or stacks on top of
  some damage), not the Bleeding rule. Same for the Acidic Flask against
  Bottled Fire, a Level 2 item against a Level 1 one.
- **Enemy toughness matters more than any Bleeding rule.** Going from
  ×1 to ×1.75 triples a trickle's payout as written (0.30 → 1.01 on
  Hilde). Open question 4 should be settled before Bleeding's prices
  are.

### Half-the-stacks ticks with cash-outs (2026-10-16)

Per the designer: the middle road. Bleeding ticks off half its stacks,
rounded up (`BLEED_TICK = 'half'`, no execute), and a few techniques cash
in the stacks the way War Magic's Reign of Blood does (F073: "If the
spell attack hits, remove up to [twice X] + [Clubs] stacks of Bleeding
from the target, and they lose that much Health"). Modeled:

- **Beornhard (Cash)**: his Level 2 War Magic copy has Lance and Reign of
  Blood x2 (up to 4 + [Clubs] stacks) on top of its 2 + [Mind] Fire.
  Yardstick: the same copy with Destructive x2 (+2 damage), Beornhard
  (Destr). Same XP.
- **Felix (Cash)**: a draft Battle Maneuver Feature, **Open the Wound**
  (Basic, 1 point), Reign of Blood's text for a weapon attack: "If the
  attack hits, remove up to [twice X] + [Clubs] stacks of Bleeding from
  the target, and it loses that much Health." Open the Wound x3 (up to
  6 + [Clubs]) in place of his real Half Guard x3.
- A cash-out is held until its target has 2 or more stacks (Felix's
  Maneuver until round 3 at the latest), and the PC holding one goes for
  the enemy with the most Bleeding (`CASHOUT_MIN`, `CASHOUT_SEEK`).

`bleed_cashout.py`, Level 1, the Frontline/Shield Wall/Warband/Horde
mixes. Hilde (Furious Rage) and Jackal (Acidic Flasks) apply the
Bleeding in every version below; the yardstick party has Felix's Half
Guard and Beornhard's Destructive. Rounds / loses / someone Down /
points cashed in a fight, 400 fights per mix:

| ×1 Health | As written | Tick half |
|---|---|---|
| Yardstick | 3.40 / 2.5% / 34% | 3.17 / 1.6% / 34% |
| Reign of Blood on Beornhard | 3.39 / 2.4% / 35% / 0.80 | 3.20 / 1.8% / 36% / 0.66 |
| Open the Wound on Felix | 3.22 / 2.9% / 34% / 0.90 | 3.07 / 2.2% / 34% / 0.71 |
| Battering x3 on Felix | 3.46 / 3.9% / 38% | 3.23 / 2.7% / 39% |

| ×1.75 Health | As written | Tick half |
|---|---|---|
| Yardstick | 7.26 / 39% / 79% | 7.01 / 35% / 82% |
| Reign of Blood on Beornhard | 7.46 / 42% / 81% / 1.38 | 7.20 / 38% / 83% / 1.23 |
| Open the Wound on Felix | 7.08 / 41% / 78% / 1.43 | 6.80 / 37% / 79% / 1.25 |
| Battering x3 on Felix | 7.28 / 45% / 82% | 7.02 / 39% / 83% |

(×1.75 is the table's toughness for "a hit enemy acts again"; the
encounters weren't built for it, so every party loses a lot there. Only
the comparisons between rows mean anything.)

The whole party, 300 fights per mix (base = the real builds; bleed = all
four Bleeding builds; cash = Hilde and Jackal applying, both cash-outs):

| ×1 Health | Base | Bleed | Cash | Yardstick |
|---|---|---|---|---|
| As written | 2.47 / 0.1% / 19% | 3.94 / 6.8% / 50% | 3.29 / 3.2% / 37% | 3.43 / 2.6% / 35% |
| Tick half | 2.48 / 0.1% / 20% | 3.50 / 3.8% / 49% | 3.16 / 2.7% / 37% | 3.17 / 1.5% / 36% |
| Tick half + execute at half | 2.48 / 0.1% / 21% | 3.18 / 2.1% / 40% | 3.06 / 2.3% / 36% | 3.05 / 1.1% / 33% |

**Per use** (×1, 300 fights per mix):

| | Uses a fight | Hits | Cashes in on | Stacks when it does |
|---|---|---|---|---|
| Reign of Blood, as written | 0.99 | 99% | 24% of uses | 3.9 |
| Reign of Blood, tick half | 0.99 | 99% | 20% | 3.7 |
| Open the Wound, as written | 0.69 | 85% | 35% | 4.9 |
| Open the Wound, tick half | 0.64 | 85% | 30% | 4.6 |

Hand check for Reign of Blood under tick half: 0.99 × 0.20 × 3.7 = 0.73
stacks a fight, against 0.66 measured as landing on live Health.

- **Reign of Blood x2 is just under Destructive x2**, the same points on
  straight damage: 3.20 rounds against 3.17 at ×1, 7.20 against 7.01 at
  ×1.75. That's the line the designer wants (never as good as straight
  damage), held by a cash-out that only fires one cast in five. Most
  casts either kill with the spell's own damage first or find nothing
  with 2 stacks.
- **When a cash-out fires it's big**: about 4 Health in one go, which is
  the "feels effective" part a single tick never gives.
- **Open the Wound x3 speeds fights up** against Felix's real Half Guard
  x3 (3.07 against 3.17 rounds) for about the same losses, and beats
  Battering x3 for the same points (3.23). An applier and a cash-out on
  the same team beat two appliers.
- **Tick half and cash-outs pull against each other a little**: stacks
  drain faster, so a cash-out finds a bit less (0.66 against 0.80 a
  fight on Reign of Blood). The party still comes out faster overall
  (3.16 against 3.29 rounds).
- Felix leaves Open the Wound unused in about a third of fights; the sim
  holds it for 2 stacks or round 3, and many fights are over by then. A
  player would probably fire it sooner.

**The designer's call (2026-10-17):** cash-outs stay rare (RULES_DESIGN.md,
"Bleeding is extra damage that runs out on its own"). Reign of Blood stays
with the Sorcerer; Open the Wound, a version for any weapon attack, is
declined. Felix (Cash) stays in sample_pcs.csv as a test row only.

### Bleeding against Protected, on both sides (2026-10-19)

The designer's next step on Bleeding as rare, honestly priced Health loss:
try it several ways, leaning toward half the stacks ticking off each turn,
on PCs, on enemies and both, with and without Protected on the side being
bled, and with Protected either letting Bleeding through, stopping its
ticks, or stopping stacks from going on. Bleeding is likely to land harder
against players than for them, so the question is which rules make that
worse. Test switches in tunables.py: `BLEED_PROTECTED` ('through', what
the sim always did; 'ticks', the glossary's Protected as written; 'apply',
Protected stops stacks being gained, after the hit's own damage has used
what it needs, and once on they tick regardless), `PC_TEST_BLEED` /
`ENEMY_TEST_BLEED` (stacks on every PC / enemy hit), `TEST_DURABLE`
(1 Protected at the start of each turn, up to 4, on either side) and
`TEST_DUMP_STACKS`. `bleed_protected.py` runs everything below; all of it
Level 1, 400 fights per mix unless noted.

**Leftover Bleeding now counts.** Per the designer, a PC's leftover stacks
tick out after the fight, under the same rules as in it, before Health
left is measured (`BLEED_RESOLVE_AFTER`, now on). On the standard
calibration that moved only Health left: Party A 81.0 → 80.3, Party D
81.2 → 80.7. A PC those ticks drop counts as "Down after"; the tables
below give someone Down during the fight or after it.

**The same rider on both sides**, Party A, against the same party with no
test Bleeding. PC columns: Bleeding landing on enemies a fight / change in
rounds. Enemy columns: Bleeding the PCs lose a fight (during and after) /
change in Health left / change in someone Down, during or after. Stacks
Protected stopped in brackets.

No Protected anywhere (base: 2.77 rounds, Health left 80.8, Down 22%):

| Rule | PCs, 1 a hit | PCs, 2 a hit | Enemies, 1 a hit | Enemies, 2 a hit |
|---|---|---|---|---|
| Tick 1, through | 0.94 / −0.06 | 0.95 / −0.06 | 2.12 / −5.3 / +17 | 3.50 / −8.8 / +37 |
| Tick 1, stops ticks | 0.80 (0.15) / −0.06 | 0.81 (0.15) / −0.06 | 2.12 / −5.3 / +17 | 3.50 / −8.8 / +37 |
| Tick 1, stops gaining | 0.94 / −0.06 | 0.95 / −0.06 | 2.12 / −5.3 / +17 | 3.50 / −8.8 / +37 |
| Half, through | 0.96 / −0.07 | 1.06 / −0.09 | 2.18 / −5.4 / +17 | 3.79 / −9.3 / +36 |
| Half, stops ticks | 0.80 (0.16) / −0.06 | 0.87 (0.21) / −0.08 | 2.18 / −5.4 / +17 | 3.79 / −9.3 / +36 |
| Half, stops gaining | 0.96 / −0.07 | 1.06 / −0.09 | 2.18 / −5.4 / +17 | 3.79 / −9.3 / +36 |

(The little Protected here is Warband's Warpriest shielding its own side.)
The PCs' Bleeding never moved their Health left (+0.0 in every row).

Durable on the side being bled (bases: 3.04 rounds with Durable enemies;
Health left 84.3-85.8 and Down 14-15% with Durable PCs):

| Rule | PCs, 1 a hit | PCs, 2 a hit | Enemies, 1 a hit | Enemies, 2 a hit |
|---|---|---|---|---|
| Tick 1, through | 1.15 / −0.10 | 1.18 / −0.10 | 2.30 / −5.7 / +17 | 3.88 / −9.7 / +32 |
| Tick 1, stops ticks | 0.00 (1.16) / −0.08 | 0.00 (1.18) / −0.08 | 0.00 (2.47) / −1.0 / +4 | 0.00 (4.75) / −1.1 / +4 |
| Tick 1, stops gaining | 1.12 (0.12) / −0.10 | 1.17 (0.12) / −0.11 | 2.30 / −5.7 / +17 | 3.88 / −9.7 / +32 |
| Half, through | 1.18 / −0.10 | 1.42 / −0.15 | 2.34 / −5.8 / +17 | 4.10 / −10.1 / +32 |
| Half, stops ticks | 0.01 (1.19) / −0.08 | 0.19 (1.31) / −0.10 | 0.47 (1.96) / −2.1 / +7 | 1.49 (2.91) / −4.5 / +19 |
| Half, stops gaining | 1.14 (0.13) / −0.10 | 1.39 (0.12) / −0.15 | 2.34 / −5.8 / +17 | 4.10 / −10.1 / +32 |

Party T (Browndog, Hanforth, Sable, Beornhard) follows the same pattern:
PCs at 1 a hit land 0.99 and Health left doesn't move; enemies at 1 a hit
cost −4.7 Health left and +13 Down, at 2 a hit −8.2 / +28 (tick 1) and
−8.3 / +26 (half). With Durable PCs and Protected stopping ticks, 2 a hit
costs −0.9 (tick 1) or −3.8 (half).

**When the PCs' Health goes** (Party A, no Protected, enemies' test rider;
Bleeding lost during / after the fight):

| Rule | Enemies | Down during | Down, or after | Health left if leftovers drop off | Health left if they tick | Lost during / after |
|---|---|---|---|---|---|---|
| Tick 1 | none | 20% | 22% | 81.4 | 80.8 | 0.39 / 0.26 |
| Tick 1 | 1 a hit | 28% | 39% | 78.0 | 75.4 | 1.74 / 1.03 |
| Tick 1 | 2 a hit | 29% | 59% | 77.5 | 72.0 | 1.95 / 2.20 |
| Half | none | 21% | 22% | 81.1 | 80.8 | 0.53 / 0.12 |
| Half | 1 a hit | 33% | 39% | 76.9 | 75.3 | 2.21 / 0.61 |
| Half | 2 a hit | 41% | 57% | 74.8 | 71.4 | 3.10 / 1.34 |

Warband's Skulking Footpads (Poison, 2 stacks a hit) land 1.55 hits a
Warband fight on Party A and 1.16 on Party T, and each hit costs the
party 1.81-1.87 Health under either tick rule (800 Warband fights each):
about 0.9 Health a stack. Against an enemy the same stack is worth 0.2-0.6 (below).

**The Bleeding builds** (party X: Hilde, Felix, Jackal, Beornhard; rounds /
loses / Down, or after / Health left / Bleeding landing a fight):

| Rule | Base builds | Bleeding builds | Bleeding builds, Durable enemies |
|---|---|---|---|
| Tick 1, through | 2.46 / 0.2% / 21% / 83.6 | 3.92 / 6.4% / 52% / 70.9 / 2.09 | 4.57 / 10.9% / 60% / 67.6 / 2.63 |
| Tick 1, stops ticks | same | 3.94 / 6.5% / 52% / 71.0 / 1.77 | 4.89 / 16.0% / 60% / 69.8 / 0.00 |
| Tick 1, stops gaining | same | 3.92 / 6.5% / 52% / 71.0 / 2.05 | 4.59 / 12.0% / 59% / 67.9 / 2.49 |
| Half, through | 2.47 / 0.2% / 21% / 83.6 | 3.49 / 3.7% / 49% / 71.9 / 5.03 | 4.00 / 7.0% / 58% / 68.9 / 5.83 |
| Half, stops ticks | same | 3.52 / 3.7% / 49% / 72.0 / 4.62 | 4.36 / 10.2% / 58% / 69.4 / 3.39 |
| Half, stops gaining | same | 3.47 / 3.7% / 49% / 72.0 / 4.94 | 4.04 / 7.9% / 57% / 69.5 / 5.45 |

(Base builds with Durable enemies: 2.72-2.74 rounds, loses 0.6%.)

**Dose size** (one dose of N stacks on the carrier's first hit, Party A,
300 fights per mix; extra points landing a fight for Hilde / Sable, and the
share of a +N on the same hit):

| Rule | 1 stack | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|
| Tick 1 | 0.05 / 0.16 (17% / 30%) | 0.06 / 0.17 (9% / 15%) | 0.06 / 0.17 (6% / 10%) | 0.06 / 0.17 (6% / 8%) | 0.06 / 0.17 (6% / 7%) |
| Half | 0.05 / 0.16 (17% / 30%) | 0.06 / 0.17 (9% / 15%) | 0.11 / 0.33 (12% / 20%) | 0.15 / 0.47 (16% / 22%) | 0.15 / 0.57 (17% / 25%) |
| Half, Durable, stops ticks | 0.00 / 0.00 | 0.00 / 0.00 | 0.06 / 0.16 (5% / 10%) | 0.12 / 0.32 (9% / 14%) | 0.18 / 0.47 (13% / 19%) |
| Half, Durable, through or stops gaining | 0.07 / 0.17 (18% / 30%) | 0.07 / 0.17 (10% / 16%) | 0.14 / 0.34 (12% / 21%) | 0.20 / 0.48 (15% / 21%) | 0.24 / 0.59 (18% / 24%) |
| Tick 1, enemy Health ×1.75 | 0.19 / 0.46 (38% / 57%) | 0.22 / 0.51 (23% / 31%) | 0.24 / 0.53 (17% / 22%) | 0.26 / 0.54 (11% / 15%) | 0.26 / 0.54 (8% / 10%) |
| Half, enemy Health ×1.75 | 0.19 / 0.46 (38% / 57%) | 0.22 / 0.51 (23% / 31%) | 0.40 / 0.96 (27% / 40%) | 0.57 / 1.40 (25% / 38%) | 0.74 / 1.78 (22% / 33%) |

(Tick 1 with Durable enemies and Protected stopping ticks: 0.00 at every
size. Tick 1 with Durable enemies otherwise: 0.07 / 0.17-0.18.)

- **The tilt toward enemies is structural.** A PC outlives its stacks, so
  each costs it about 0.9 Health; an enemy usually dies first, so each is
  worth 0.2-0.6. The same rider on both sides: the PCs' version lands
  about 1 a fight, shortens fights by under a tenth of a round and
  doesn't move their Health left; the enemies' costs the party about 2
  Health and adds 13-17 points to someone Down. No tick or
  Protected rule changes that.
- **The tick rule decides when PCs pay, not how much.** With leftovers
  counted, a PC loses about the same either way; half ticks move it into
  the fight (Down during, enemies at 2 a hit: 29% → 41%), tick 1 leaves
  37-53% of it for after the fight. For the PCs' own Bleeding, half ticks
  are what make doses pay: about 1.8 times as much from 3 stacks and
  2.2-3.4 times from 5-8, and the Bleeding builds lose 3.7% of fights
  instead of 6.4%.
- **Half ticks still scale less than linearly.** A bigger dose lands a
  smaller share of the same straight damage: at table toughness one stack
  lands 38-57% of a +1, eight stacks 22-33% of a +8. Two stacks are the
  low point, since half of 2 rounds up to 1 and the second stack only
  pays on a later tick. Tick 1 stops at one stack's worth whatever the
  dose.
- **Protected stopping ticks is a hard counter at tick 1 and a blunt one
  with half ticks.** One rolling stack of Protected cancels a 1-a-turn
  tick outright: Durable creatures take no Bleeding at all. With half
  ticks it takes about one off each tick, so a big pile still gets
  through (8 stacks: 0.18 / 0.47 against 0.24 / 0.59). That works the
  same for PCs, who get a way to play against enemy Bleeding, and for
  enemies.
- **Protected stopping stacks from going on barely changes anything.** On
  a damaging hit the damage uses the Protected first. It does stop
  no-damage doses (Acidic Flask: 2.3 stacks a fight against Durable
  enemies in the real builds), but those stacks mostly wouldn't have
  ticked anyway (5.45 landing against 5.83 with half ticks).
- **The tilt has two levers outside the tick rule**: price enemy Bleeding
  at about 0.9 Health a stack (Poison's 2 stacks a hit is nearly +2
  damage that ignores Resist, against PCs), or let leftover stacks drop
  off when the encounter ends (Party A, enemies at 2 a hit: Health left
  72.0 → 77.5 under tick 1, 71.4 → 74.8 under half).

### Bleeding's worth under the new rule (2026-10-19, later)

The designer settled the rule: half the stacks, rounded up, come off each
time Bleeding decays; Protected stops its ticks; the name stays. Now the
default in the sim (tunables.BLEED_TICK 'half', BLEED_PROTECTED 'ticks').
Next is pricing it for what it lands, which differs by side.

**PC side** (Party A, Level 1, Hilde and Sable as carriers, 400 fights per
mix). The THE TABEL convention as before: what a test lands, over what a
+1 on the same first hit lands, times 4 Value.

| Enemy Health | 1 stack | 2 | 3 | 5 | 8 | 1 stack on every hit or Parry, a fight |
|---|---|---|---|---|---|---|
| ×1 (sim as built) | 0.83 | 0.87 | 1.67 | 2.45 | 2.90 | 3.5 (a +1 on every hit: 10.6) |
| ×1.75 (table toughness) | 1.84 | 2.11 | 3.88 | 5.69 | 7.29 | 8.0 (a +1 on every hit: 14.9) |

(Hilde / Sable apart, at ×1.75: one stack 1.40 / 2.27, five 4.46 / 6.93,
eight 5.76 / 8.82, every hit 6.72 / 9.31.) A 5-stack dose lands 31% of a
+5 on the same hit at table toughness, 18% as built.

At table toughness the dose curve fits **about 1.8 for the first stack and
0.8 for each stack after it in the same application** (1.8, 2.6, 3.4, 5.0,
7.4 against the measured 1.84, 2.11, 3.88, 5.69, 7.29). The second stack
is the low point, since half of 2 rounds up to 1 and it only pays on a
later tick. THE TABEL's current curve is 4 a stack with a taper (4, 4, 2,
1, 0.5, about 11.5 for five), so every offensive Bleeding source is priced
at about twice what it lands.

**Enemy side.** Poison (Bleeding), 2 stacks a hit, on every enemy, read off
the encounter builder's Health ladder (ability_compare.py's method: Level
2, parties A, B and D against Frontline, Shield Wall and Warband, 600
fights per cell with paired seeds):

| Poison (Bleeding) worth, Health per enemy | Leftovers not counted | Leftovers count |
|---|---|---|
| Old rule (one stack a tick, through Protected) | +1.09 | +2.11 |
| New rule (half ticks, Protected stops them) | +1.80 | +2.30 |

The +1.09 is the conditions of the original measurement (+1.3 in the
ability table above, unpaired seeds), and it missed the leftover stacks a
PC carries out of the fight. Counting them, Poison was always worth about
two Health per enemy; the new rule adds about 0.2 on top, by landing more
of it during the fight. A stack on a PC is about 0.9 Health either way
(the Footpads above).

**Proposed, pending the designer** (nothing in the CSVs has changed):

- **Bleeding the party puts on enemies**, priced at table toughness:
  about 1.8 Value for the first stack in an application and 0.8 for each
  stack after it, and about 8 a fight for a stack on every hit or Parry.
  That replaces THE TABEL's 4 a stack with its taper, which credits a
  5-stack dose with about 11.5 when it lands about 5.7. Most offensive
  Bleeding sources (Acidic Flask, Battering, Spellblade's Bleeding option,
  the Bear and Demon School doses, Bloody Poison, Conflagration Brand,
  Sanguine Iron Weapon) are weaker than their current prices say, so the
  repricing would mostly give them more for the same cost.
- **Bleeding on PCs**, which is what the defensive items price (Coat of
  Knit Flesh, Kiss of the Earth, Muscular Feast prevent or remove it): 4
  Value a stack still fits, about one Health each.
- **The encounter builder**: Poison (Bleeding) at 2 stacks a hit is worth
  about 2 picks, not 1. Either charge 2 picks, or make the 1-pick version
  1 stack a hit.

### Bleeding's value under half ticks, and spending it (2026-10-20)

Per the designer: review Bleeding's value under the adopted rule (half the
stacks, rounded up, each time it decays; Protected stops its Health loss;
leftover stacks tick out after the fight), show how it's worked out, and
price ways to swap Bleeding for other effects or spend it as a cost, for
characters built around it.

**How a stack is valued.** A stack does nothing until the target's turn
ends; then the tick takes off half the pile, rounded up, 1 Health each. A
point of Health loss is worth 4 Value (THE TABEL's Health), so a dose is
worth about 4 times the chance the target lives through each of its turns,
times what that turn's tick takes off:

    Value(S) ≈ 4 × (p1 × tick1 + p2 × tick2 + ...)

p1, p2, ... are the chances a hit enemy lives through one, two, ... more of
its own turns (Level 1, measured: 0.21, 0.01 as built; 0.53, 0.15, 0.05 at
table toughness, enemy Health ×1.75). The ticks are 1 for one stack, 1 + 1
for two, 2 + 1 for three, 3 + 1 + 1 for five, 4 + 2 + 1 + 1 for eight.

| Stacks in one application | 1 | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|
| Hand, as built | 0.82 | 0.86 | 1.68 | 2.51 | 3.37 |
| Sim, as built | 0.83 | 0.87 | 1.67 | 2.45 | 2.90 |
| Hand, table toughness | 2.13 | 2.71 | 4.84 | 7.18 | 9.98 |
| Sim, table toughness | 1.84 | 2.11 | 3.88 | 5.69 | 7.29 |

The hand model matches the sim as built (until eight stacks, where a tick
bigger than the Health left wastes the rest) and runs 15-35% high at table
toughness, where overkill and Protected take more off. The sim's numbers
are the price:

- **On an enemy**, at table toughness: about **1.8 for the first stack** of
  an application and **0.8 for each stack after it**; a stack on every hit
  or Parry is about **8 a fight** (a +1 on every hit is 14.9).
- **On a PC**: about **0.9 Health a stack**, 3.6 Value, since a PC outlives
  its stacks.
- The second stack is the low point: half of 2 rounds up to 1, so it only
  pays if the target lives through a second turn.

**What a hit finds to spend.** Recorded on every hit: the target's Bleeding
at that moment (Level 1, table toughness, 400 fights per mix). Share of a
PC's hits whose target has at least 1 / 2 / 3 stacks, the average
spendable with a cap of 2 / 3 / 4, and how often a bleeding target lives
through the hit:

| Party | Who | ≥1 | ≥2 | ≥3 | Cap 2 / 3 / 4 | Lives through the hit |
|---|---|---|---|---|---|---|
| One applier (Party A, Hilde on Furious Rage) | Hilde | 100% | 25% | 2% | 1.25 / 1.27 / 1.27 | 55% |
| | Browndog, Carrick, Sable | 13-17% | 4-6% | 1% | 0.16-0.23 / 0.17-0.24 / same | 64-67% |
| All four Bleeding builds (party X) | Hilde | 100% | 61% | 49% | 1.61 / 2.10 / 2.54 | 53% |
| | Felix (Battering) | 75% | 68% | 62% | 1.43 / 2.05 / 2.48 | 79% |
| | Jackal (Acidic Flasks) | 62% | 54% | 44% | 1.16 / 1.60 / 1.96 | 83% |
| | Beornhard (Sanguine) | 58% | 50% | 42% | 1.08 / 1.50 / 1.86 | 80% |

As built (enemy Health ×1) the pattern is the same and a little thinner.
Furious Rage puts its stack on before the hit's damage, so Hilde's own
hits always find one: a spend on the applier's own attacks mostly turns
its own Bleeding into the payoff.

**Spending, priced.** A spent stack would have been worth about 0.8 left
where it was (the later-stack value), or nothing if the hit kills the
target anyway. Net per stack spent, at table toughness:

| Spend 1 stack for | Payoff | Net |
|---|---|---|
| 1 Health loss | 4 | +3.2 |
| Protected once (yourself) | 3 | +2.2 |
| Good Luck once | 2.4 | +1.6 |
| Frightened or Taunted once | 2.2 | +1.4 |
| Slowed twice | 2.2 | +1.4 |
| Harried or Vulnerable twice | 2 | +1.2 |
| Push 2 meters | 1.8 | +1.0 |
| Crippled once | 1.5 | +0.7 |
| Slowed once | 1.1 | +0.3 |
| Harried or Vulnerable once | 1 | +0.2 |

**Swapping Bleeding for something else**, equal Value at table toughness
against THE TABEL's weights:

- One stack on its own (1.8) ≈ Harried or Vulnerable twice (2), Slowed
  twice (2.2), Frightened or Taunted once (2.2), Push 2 meters (1.8), or
  Crippled once (1.5, a little under). Furious Swipes' "Bleeding or Slowed
  once" leans toward Bleeding at the table (1.8 against 1.1); "or Slowed
  twice" would be even.
- Each further stack in the same application (0.8) is worth less than one
  stack of any of those.
- A stack on every hit or Parry is about one first stack's worth per
  trigger, so the same swaps hold per trigger.
- THE TABEL's debuff weights are model-based (Pencil) and haven't been
  measured in the sim the way Bleeding has. If they share Bleeding's "the
  enemy dies first" problem, these swaps favor the debuffs. Measuring them
  the same way would put everything on one footing.

**Sketches**, per hit the ability rides on, at table toughness (self
payoffs count a spent stack's cost only when the target lives; target
payoffs only count when it lives):

- **Barbarian**: "If it hits, you may spend up to 2 of the target's
  Bleeding, and gain Protected once for each." 3.2 per hit with only her
  own Furious Rage feeding it, 4.2 in a Bleeding party.
- **Striker** (Duelist home): spend up to 3 of the target's Bleeding ahead
  of the party's attacks, and it's Harried twice for each. 1.6 per hit in
  a Bleeding party, 0.2 with one applier.
- **Sorcerer**: Reign of Blood ×2 (spend up to 4 + [Clubs], 1 Health each):
  4.8 per hit in a Bleeding party, 0.4 with one applier. The sim had it
  just under Destructive ×2 with two appliers (3.20 against 3.17 rounds,
  2026-10-16).
- **Demon School**: Fawn Left to the Wolves adds +1 damage per stack the
  target has without spending any; spending them instead removes the
  double dip.
- **As a Cost**: a technique whose cost is "spend 3 of a creature's
  Bleeding" can only be used on a target with 3 or more: about half the
  hits in a Bleeding party, about 1% with one applier. Its effect needs
  pricing at its Target plus about 2.4 (three stacks at 0.8).

Spend abilities only pay in parties that put Bleeding on in quantity, or on
the applier's own attacks: the uncommon, Bleeding-character shape the
designer expected.

## Every buff and debuff in the sim (2026-10-21)

Per the designer: check all the buffs and debuffs in the sim, since some
were never measured and the rest haven't been in a while, and flag
anything well outside THE TABEL's estimates, so the table can be updated
before pricing ways to spend Bleeding. `enemy_sim/effect_check.py` does
the measuring. Nothing in `balance_weights.csv` has changed yet.

### A scoring fix first

The Value scripts (`style_compare.py`, `turnorder_single.py` and the new
`effect_check.py`) scored a fight by the share of max Health the party
had left, losses counting 0, and priced a test off a ladder that adds 2
max Health to every PC. Adding max Health also grows the share's
denominator, so the ladder moved the score far less than saving the same
Health would have, and any test that doesn't add max Health read too
high, by about (max Health + the ladder's 8) / (Health lost). That's 2.7
times at table toughness in this check, 6 times at the encounters' built
Health, and about 3.4 times in the turn-order runs.

Scored in points of Health left instead, +1 max Health and a point of
Health loss prevented both come out at 4, which is THE TABEL's own
premise (Protected = Health × how often it gets used). All three scripts
score that way now; `--pct` brings back the old score to reproduce older
numbers. Everything below is in points. The turn-order weight and the
Styles priced on 10-01 and 10-06 came from the old score, so they're
re-measured at the end of this section.

Scripts that put the ladder on the enemies (`archetype_compare.py`,
`ability_compare.py`, the encounter builder's picks) aren't affected,
since the PCs' max Health never changes there. Neither are the Bleeding
prices from 10-16 to 10-20, which compared Health landed.

### How the check works

Level 1 Party A (Hilde, Browndog, Carrick, Sable) against the four
Level 1 mixes, 1,000 fights per mix with paired seeds. Each test sits on
one PC at a time and every PC takes a turn; the tables give the average
over the four, with the spread by PC where it matters. Enemy Health
×1.75: the toughness where a hit enemy acts again about half the time,
as at the designer's table, and where fights run 4.9 rounds against THE
TABEL's 5. At the encounters' built Health (2.8 rounds) almost every
offensive effect reads close to nothing, since enemies die before
anything past the hit matters; those numbers are in the script's output.

The tests: n stacks of a debuff on the carrier's first hit each fight
(n = 1, 2, 4), or one stack on every hit; a buff on the carrier at the
start of its first turn, or every turn; plain stat changes. Value comes
off the Health ladder (+2 Health on every PC; one PC's +1 Health is
worth 4). Each test gets three numbers, a fight's worth each:

- **THE TABEL**: its value for one application, times how often the test
  went off.
- **Rates × counts**: THE TABEL's own unit rates times what the sim
  counted the effect doing: enemy attack points Crippled took away, party
  attack points Harried or Vulnerable added, Bad Luck flips taken,
  stack-turns spent Slowed, Health stopped or landed. It's what THE TABEL
  would say if it knew how much use the effect gets.
- **Measured.**

When measured matches rates × counts, THE TABEL's rate for one use is
right and only its guess at how much use the effect gets is off.

### The anchors

| One PC gets | THE TABEL | Measured | Share |
|---|---|---|---|
| +2 Health | 8 | 7.1 | 89% |
| +1 Shallow Health | 5 | 3.6 | 71% |
| +1 Parry and Dodge | 2.3 (1 per attack faced) | 2.2 | 96% |
| +1 Physical Resist | 7.1 (4 per hit taken) | 5.5 | 77% |
| One extra attack (Autoswing) | 5.5 | 4.8 | 88% |
| +1 Accuracy | 5.5 (1 per attack) | 2.5 | 45% |
| +1 Damage | 11.0 (2 per attack) | 5.4 | 49% |
| +1 Damage on the first hit | 3.8 (4 when it hits) | 1.1 | 29% |
| +1 Speed | 2.54 | 0.86 | 34% |

Health, Defense and an extra attack land within about 12% of THE TABEL.
A point of extra damage or Accuracy lands at about half. That's the
mismatch noted on 10-07: the sample characters hit 65% of the time for
4.2 after Resist, against the value economy's baseline of about 50% for
2.25, so a hit enemy is much closer to dead than THE TABEL assumes and
an extra point is a smaller share of the kill. An extra attack escapes
it because it brings all that damage at once. Every offense-side effect
below carries this factor of about two. It comes from the baseline, not
from the effects, so the proposals below keep THE TABEL's offense rates
and fix only how much use an effect gets.

Shallow Health is worth the same as Deep per point here (3.6 against
3.5), not THE TABEL's 5 against 4. Speed is worth something only to a
melee PC closing in (Hilde 2.3, Sable nothing).

**Who carries it matters a lot.** At this toughness Hilde takes 3.4 hits
a fight, Browndog 2.4, Carrick 0.8 and Sable 0.6: the Assassins go for
whoever has the least Health, ties to the first PC in line, and Hilde is
first and in front. +1 Physical Resist is worth 12.1 on Hilde and
nothing on Sable, and most defensive numbers below spread the same way.
THE TABEL's ×1.5 for a tank-coded item is on the low side for the PC the
enemies actually focus.

### Debuffs on enemies

| Debuff (THE TABEL's 1 / 2 / 4 stacks) | 1 stack | 2 | 4 | 1 on every hit |
|---|---|---|---|---|
| Crippled (1.5 / 4.5 / 15) | 0.45 (31%) | 0.92 (21%) | 2.14 (15%) | 1.58 (30%) |
| Slowed (1.1 / 3.3 / 11) | 0.34 (32%) | 0.62 (20%) | 1.62 (15%) | 0.49 (13%) |
| Bad Luck on its next flip (2.2 each) | 0.85 (40%) | 1.18 (28%) | 1.29 (15%) | 2.16 (28%) |
| Harried (1 each) | 0.49 (51%) | 0.84 (44%) | 1.54 (40%) | 1.35 (39%) |
| Vulnerable, party attacking Vital (1 / 3 / 10) | 0.51 (53%) | 1.18 (41%) | 2.20 (23%) | 1.37 (39%) |
| Taunted, on whatever the carrier hits (2.2 each) | 0.11 (5%) | 0.11 (3%) | 0.08 (1%) | −0.20 |
| Taunted like Challenge, on Browndog | 2.60 (118%) | 2.84 (65%) | 2.93 (33%) | 3.87 (every turn) |
| Frightened (2.2 each) | 0.16 (7%) | 0.12 (3%) | 0.09 (1%) | 0.52 (6%) |
| Necrotic, in Warband (3 each when it resolves) | 0.15 (5%) | 0.34 (6%) | 0.37 (3%) | 0.51 (4%) |
| Bleeding (THE TABEL now: 4 / 8 / 11) | 0.44 (11%) | 0.56 (7%) | 1.15 (11%) | 1.26 (9%) |

**An enemy you've just hit rarely gets another turn.** The party piles
onto whoever it just hurt, so a debuff riding a hit is often gone with
its target before that enemy's turn comes. A stack of Crippled gets 0.30
enemy turns on average (0.18 from Hilde's hits, 0.46 from Sable's), and
four stacks get 1.47 stack-turns. THE TABEL's windows assume the target
lives through them: one stack-turn for one stack, ten for four in
Crippled's 4-turn window.

**THE TABEL's rate per use holds up.** Against rates × counts, Crippled
measures 88-104%, Slowed's doses 81-106% and Bad Luck 98-142%. For these
three, what's off is the window, not the rate.

**Leaving a Crippled enemy alone doesn't pay.** THE TABEL's Crippled
curve assumes the party leaves a well-Crippled enemy for later. With the
party's threat rating counting Crippled (`tunables.THREAT_READS_CRIPPLED`)
the Crippled enemy does get more turns (four stacks: 2.1 stack-turns
against 1.5), but leaving a hurt enemy standing costs more than the
penalty saves, and every dose is worth less: 0.37, 0.75 and 1.72 for
one, two and four stacks.

- **Crippled**: about 0.5 a stack and close to linear.
- **Slowed**: about 0.35-0.4 a stack in a dose. A stack on every hit is
  worth only 0.14 each, since most land on an enemy that's already
  Slowed or already next to its target. Nearly all of it is the
  archer's: Sable gets 0.96 for one stack and 4.5 for four, Hilde
  nothing. Slowed keeps enemies off a back-liner and does little once
  they're in melee.
- **Bad Luck on the target's next flip**: the target makes another
  attack only about a quarter of the time, so most of it is never used.
  The uses that happen are worth THE TABEL's 2.2 or a bit more.
- **Harried** (extra stacks on top of the attack's own): a stack adds 0.69
  party attack points, close to THE TABEL's "one follow-up attack". Each
  point is worth 0.6-0.75 rather than 1, the offense factor from the
  anchors.
- **Vulnerable**: measured in Party A with every weapon attack against
  Vital, since as written nobody in it attacks Vital, Mental or Vigilant
  with a weapon and there Vulnerable does nothing. A stack adds 0.8 party
  attack points for one, about 1.1 each in a bigger dose, which lasts
  longer and catches more attacks.
- **Taunted** mostly moves attacks around. On whatever the carrier hits
  it's worth about nothing, since that enemy is usually busy with the
  carrier already. Aimed the way Challenge aims (at the enemy closest to
  the party's most fragile member, at the start of the carrier's turn,
  no roll) it's worth 2.6 on Browndog, about one stack's worth on THE
  TABEL, and extra stacks add almost nothing (2.6, 2.8 and 2.9 for one,
  two and four). On anyone else it hurts: Sable loses 2.4 for one stack
  and 7.1 for one every turn, since it pulls enemies onto the archer.
- **Frightened**: a Frightened enemy goes after someone else, so it's
  worth something to the PC the enemies focus (Hilde 0.8) and costs
  something on the tank (Browndog −0.3 to −0.5), whose attackers move to
  softer targets. Extra stacks add nothing.
- **Necrotic**: at Level 1 only Warband has anything for it to cancel (the
  Warpriest's Protected). Even there one stack resolves about one time in
  five, and a cancelled stack is worth about 0.8, one more point landing
  on an enemy that's often about to die anyway. In the other three mixes
  it does nothing.
- **Bleeding**: as a share of a +1 on the same first hit (1.13 here),
  priced at THE TABEL's 4 for that point the way the 10-19 numbers were:
  1.6, 2.0 and 4.1 for one, two and four stacks, close to the proposal of
  1.8 for the first stack and 0.8 for each after (1.8, 2.6, 4.2).

### Push and Stagger

| (THE TABEL) | 1 | 2 | 4 | 1 on every hit |
|---|---|---|---|---|
| Push every time, meters (0.89 a meter) | −0.19 | −0.24 | −0.02 | 0.03; 3 meters −0.46 |
| Push when it helps, meters | −0.03 | 0.14 | 0.31 | 0.45; 3 meters 0.71 |
| Stagger, places (1.35 a place) | 0.58 | 1.14 | 1.79 | 2.37 |

The doses ride the first hit that leaves the target standing (0.65 a
fight). Push follows the rulebook: up to N meters away from the pusher.

- **Pushed every time it can be**, Push is worth about nothing. Pushing an
  enemy away makes the party's own melee walk after it, and an archer
  pushing away from herself sends enemies away from the whole party.
- **Pushed when it helps** (only a melee enemy that still has to act this
  round, or one that's on a ranged PC; about a third of hits): about 0.6
  for a 1-meter push and 0.9 for 3 meters.
- **Stagger**: about 0.9 a place at Level 1 (0.7-1.0 across the tests;
  2.37 a fight for 2.4 places on every hit). At Level 2 it's about 1.8
  (below).

### Buffs on the party

| Buff (THE TABEL) | 1 stack, first turn | 2 | 4 | 1 every turn |
|---|---|---|---|---|
| Protected (3 each) | 1.72 (57%) | 3.84 (64%) | 7.95 (66%) | 4.92 (42%) |
| Protected on Hilde only | 3.91 | 8.41 | 15.36 | 9.54 |
| Ward (Fire), in Horde (2.7 / 5.3 / 9.9) | 4.81 (177%) | 10.26 (195%) | 18.28 (185%) | 14.61 (152%) |
| Ward (Shadow), in Frontline (2.4 / 4.6 / 8.9) | 3.88 (165%) | 7.23 (156%) | 12.66 (142%) | 10.48 (137%) |
| Hasted (0.55 / 1.65 / 5.5) | 0.80 (145%) | 1.49 (90%) | 1.58 (29%) | 0.99 (48%) |
| Good Luck on the first attack (2.4; twice 3.6) | 2.12 (90%) | 3.93, twice (110%) | | 5.43 (64%) |

- **Protected**: a point it absorbs is worth about 5.5, a bit over
  Health's 4. What's off is how often it absorbs anything. THE TABEL
  assumes 75-84%; on a random PC it's 31-38%, since a stack decays at the
  end of the carrier's next turn whether or not anything hit. On the PC
  the enemies focus it's 64-71%, and a stack on Hilde is worth 3.9,
  right around THE TABEL's 3. On Carrick or Sable it's 0.35-0.64.
- **Ward**, in a fight where its damage type comes up, beats THE TABEL by
  about half again to double: it stops more than assumed and each point
  stopped early is worth a bit more. Over all four mixes it's about 40%
  of THE TABEL, since only one mix in four has each type.
- **Hasted**: one stack early is worth about as much as +1 Speed all fight
  (0.86). Speed matters while the party closes in, and almost only to the
  melee PC (Hilde 2.15 for one stack, 4.0 for two). THE TABEL's curve is
  backward: early stacks are worth more than it says and stacks past two
  add nothing.
- **Good Luck**: right at THE TABEL on the first attack, about two thirds
  of it (1.5 a use) on later attacks.

### Turn order and the Styles, re-measured

The 10-06 turn-order Styles (`turnorder_single.py`, one carrier in Party
A) and the 10-01 Styles (`style_compare.py`, four copies of the carrier)
were priced with the old score at the encounters' built Health. On
today's sim, Level 2, against each Style's current Level:

| Style (Level, Target) | Old score, built Health | Points, built Health | Points, ×1.75 |
|---|---|---|---|
| Staggering Blows (test, L1, 3.6) | 5.5 (152%) | 1.6 (44%) | 4.9 (137%) |
| Seize the Moment (L2, 7.2) | 5.8 (81%) | 1.7 (24%) | 3.3 (45%) |
| Lie in Wait (L1, 3.6) | −1.0 | −0.3 | 2.5 (70%) |
| Command the Tempo (L3, 10.8) | 11.6 (107%) | 3.4 (31%) | 9.2 (85%) |
| Ambush Predator (L3, 10.8) | 10.0 (93%) | 2.9 (27%) | 7.3 (67%) |
| Indomitable Phalanx (L2, 7.2) | 4.1 (57%) | 1.4 (19%) | 2.7 (37%) |
| Inexhaustible Guardian (L2, 7.2) | 3.3 (46%) | 1.1 (15%) | 2.6 (36%) |
| Hand of Chaos (L2, 7.2) | 1.4 (20%) | 0.3 (4%) | 2.2 (31%) |
| Overchanneling (L2, 7.2) | 3.1 (44%) | 0.4 (5%) | 8.9 (123%) |
| Furious Rage (L2, 7.2) | 0.6 (8%) | 0.2 (2%) | 0.6 (8%) |
| Lawman's Hand (L2, 7.2) | 0.1 | 0.0 | 0.0 |

At built Health the old score's inflation roughly made up for fights
being too short to matter, which is why the turn-order Styles' first and
last columns sit close together. At table toughness in points:

- **Turn order**: Staggering Blows moves 2.8 places a fight at ×1.75, so
  about 1.8 a place at Level 2, against 0.9 at Level 1. THE TABEL's 1.35
  sits between them.
- **Seize the Moment** reads like a Level 1 again (45% of Level 2, 91% of
  Level 1). It went to Level 2 on 10-06 off the old score.
- **Command the Tempo** (85%) and **Ambush Predator** (67%) are under
  their Level 3 Targets; **Lie in Wait** is at 70% of Level 1.
- **The four-copy Styles** land at 31-37% (Phalanx, Inexhaustible
  Guardian, Hand of Chaos), Overchanneling at 123%, Furious Rage at 8%.
  Four copies of one PC distort these the way 10-06 found for turn order,
  so read them as rough. Furious Rage is the Bleeding problem again: its
  stacks land on enemies the party is about to kill.

None of these Levels are changed.

### The biggest misses

1. **Every multi-stack curve for a debuff on an enemy** (Crippled,
   Slowed, Vulnerable, Bad Luck, Taunted, Frightened): THE TABEL's
   windows assume the enemy lives through them. Four stacks measure 15%
   of THE TABEL for Crippled and Slowed, 23% for Vulnerable. Single
   stacks run 31-53%.
2. **Taunted and Frightened** come in at 1-7%, except a well-aimed Taunt
   from the tank (about one stack's worth, whatever the stacks).
3. **Necrotic** has nothing to work on in three of the four Level 1 mixes,
   and resolves about one stack in five in the fourth.
4. **Push**, pushed every time, is worth nothing. It holds about its
   price only when the player picks when to push.
5. **Hasted** is shaped backward: worth more than THE TABEL early and less
   in big stacks.
6. **Protected** is right on the PC the enemies focus and about half that
   on anyone else. **Ward** is worth more than THE TABEL in a fight with
   its damage type.
7. **The 10-06 turn-order Style Levels** came from the old score; Seize the
   Moment reads like a Level 1 again.
8. **Offense in general** reads at about half, from the 10-07 baseline
   mismatch (the sample characters out-damage the value economy's
   baseline about 2.4 times). That's for the designer: either the
   baseline moves toward the characters, or the characters toward the
   baseline. Until then the proposals keep THE TABEL's offense rates.

### Proposed (pending the designer)

Per application, at table toughness, on THE TABEL's own footing (its
rates per use kept, the window or rate of use from the sim). Nothing in
`balance_weights.csv` or the CSVs has changed.

| Effect | THE TABEL now | Proposed | Basis |
|---|---|---|---|
| Crippled | 1.5 a stack, compounding over 4 turns (1.5 / 4.5 / 15) | 0.5 a stack, flat | measured, matches rates × counts |
| Slowed | 1.1 a stack, compounding (1.1 / 3.3 / 11) | 0.35-0.4 a stack in a dose; 0.15 a stack from every hit | measured; about three times that on an archer's hits |
| Vulnerable | 1 a stack, compounding (1 / 3 / 10) | 1 a stack, flat, only where the party attacks Vital, Mental or Vigilant | rates × counts |
| Harried | 1 a stack | 0.7 a stack | rates × counts |
| Bad Luck on an enemy's next flip | 2.2 | 0.8 for the first, 0.3 for a second, nothing after | measured; 2.2 stays right for a flip that's sure to happen |
| Taunted | 2.2 a stack | about 2.5 for a well-aimed Taunt from a tank, whatever the stacks; nothing from anyone else | measured |
| Frightened | 2.2 a stack | about 0.2 whatever the stacks; up to 0.8 for the PC the enemies focus | measured |
| Necrotic | 3 when it resolves | keep 3 a resolution, with a low Rate of Use: about one stack in five resolves in a fight with enemy Protected or healing, none otherwise | rates × counts |
| Bleeding | 4 a stack, tapered | 1.8 for the first stack, 0.8 for each after (the 10-19 proposal) | re-measured: 1.6 / 2.0 / 4.1 |
| Push | 0.89 a meter | about 0.6 for the first meter and 0.15-0.2 for each after, when the player chooses when | measured |
| Turn order | 1.35 a place | keep | 0.9 at Level 1, 1.8 at Level 2 |
| Protected | 3 | keep, for Protected on whoever the enemies are hitting; about 1.5 on anyone else | measured |
| Ward | Fire 0.72-2.0 + 2 a stack; others 0.36-1.0 + 2 a stack | in a fight with its type, about 4.5 a stack (Fire) and 3.5 (others), Rate of Use for how often that is | measured |
| Hasted | 0.55 a stack-turn, compounding (0.55 / 1.65 / 5.5) | 0.8 for the first stack, 0.7 for the second, nothing after | measured |
| Good Luck | 2.4 | keep | 2.1 on the first attack, 1.5 a use later |
| Speed (permanent) | 2.54 a point | flagged: 0.86 measured (2.3 for a melee PC closing in, nothing for an archer); the sim has no terrain, objectives or retreats, so treat it as a floor | measured |

Caveats: one party at one Level. The sim's party piles onto hurt enemies
every time and the GM's Assassins break ties by seat order, both of which
push these numbers around; a table that spreads its attacks would get
more out of debuffs on enemies. Push and Speed have no terrain or
objectives to work with.

## Control against dangerous enemies (2026-10-21, later)

Per the designer: the check above surprised them, so test enemies more
dangerous than the party, with a big threat that makes control worth
using, and see how far apart the average use and the silver-bullet use
of each effect are.

**Stagger fix first.** Each creature has its own place in the turn
order, and a Stagger moves one creature down past whoever is next,
enemies included, so it pays when it puts an enemy that hasn't acted
yet behind a PC who hasn't either (20% of places, in the check above).
The sim also left the dead in the order and counted them as places
(35% of places). `tunables.SHIFT_SKIPS_DEAD` (on) counts only the
living. No sample character uses turn order, so ordinary fights don't
change; Stagger on every hit goes from 2.37 to about 3.1.

**The fights**, against the Level 1 Party A at the encounters' built
Health (at ×1.75 these are near-certain losses):

| Set | What | Party wins | Rounds |
|---|---|---|---|
| Level 1 mixes (the check above) | standard, enemy Health ×1.75 | 89% | 4.9 |
| Level 2 mixes | up a level | 18-82% (55% overall) | 5.4 |
| Chief | each Level 1 mix at 1.5 times the slots, led by a 2-slot Brute Chief (the Brute at 2 slots: 28 Health, two swings of 7) | 87% | 4.7 |
| Ogre | the same with the Chief hitting 3 harder (10 a swing) | 71% | 5.1 |

Each effect runs two ways, on each PC in turn: riding the carrier's
hits as before, and **aimed**: at the start of the carrier's turn, on
the biggest threat (the 2-slot boss while it's up, otherwise the most
dangerous enemy), no roll. Aimed is the most a player could get: the
control always lands, on the enemy that matters. 500 fights per mix.

Per fight, average over the four carriers, (share of THE TABEL):

| Effect | Level 1 mixes | Level 2 | Chief | Ogre |
|---|---|---|---|---|
| Crippled 1, on a hit | 0.34 (24%) | 0.37 (29%) | 0.52 (36%) | 0.94 (67%) |
| Crippled 4, on a hit | 2.00 (14%) | 1.64 (13%) | 2.20 (15%) | 4.63 (33%) |
| Crippled 1, aimed | 1.33 (89%) | 2.01 (137%) | 1.69 (113%) | 3.25 (218%) |
| Crippled 4, aimed | 8.03 (54%) | 12.1 (82%) | 13.0 (87%) | 26.2 (176%) |
| Crippled 1 aimed every turn | 3.31 (58%) | 4.12 (78%) | 4.92 (91%) | 8.71 (163%) |
| Slowed 4, on a hit | 1.70 (16%) | 1.18 (13%) | 0.90 (9%) | 1.68 (16%) |
| Slowed 4, aimed | 9.71 (88%) | 6.68 (62%) | 13.0 (119%) | 24.4 (223%) |
| Bad Luck 1, on a hit | 0.79 (38%) | 0.20 (11%) | 0.61 (29%) | 1.47 (71%) |
| Bad Luck 1, aimed | 3.25 (148%) | 2.26 (105%) | 3.20 (146%) | 7.54 (345%) |
| Bad Luck 1 aimed every turn | 5.44 (65%) | 3.88 (50%) | 7.69 (97%) | 16.0 (203%) |
| Taunted 1, on Browndog's hits | 0.40 (19%) | −0.04 | −0.12 | 0.42 (21%) |
| Taunted 1, Browndog aimed | 3.78 (172%) | 5.28 (247%) | 3.38 (155%) | 6.42 (296%) |
| Taunted 4, Browndog aimed | 4.22 (48%) | 6.21 (73%) | 5.59 (64%) | 9.97 (115%) |
| Frightened 1, aimed | 1.25 (57%) | 2.52 (117%) | 1.07 (49%) | 2.68 (122%) |
| Frightened 1 aimed every turn, Hilde | 5.46 (69%) | 8.04 (123%) | 3.58 (48%) | 9.02 (119%) |
| Harried 1 aimed every turn | 3.76 (104%) | 6.51 (199%) | 1.82 (52%) | 3.64 (106%) |
| Bleeding 4, aimed | 4.17 (38%) | 6.59 (61%) | 3.17 (29%) | 6.53 (60%) |
| Stagger 1, on every hit | 3.09 (95%) | 5.23 (249%) | 3.82 (125%) | 6.31 (212%) |
| Stagger 1 aimed every turn | 3.89 (77%) | 9.66 (209%) | 5.56 (116%) | 9.27 (194%) |
| +1 Parry and Dodge (anchor) | 2.17 (93%) | 2.70 (124%) | 3.00 (117%) | 4.52 (162%) |
| Autoswing (anchor) | 4.80 (87%) | 6.42 (117%) | 4.09 (74%) | 6.47 (118%) |

**The spread is wide.** Four stacks of Crippled are worth 2.0 riding a
hit in an ordinary fight and 26 aimed at the Ogre, thirteen times as
much; one stack of Bad Luck 0.8 against 7.5, nine times. Two things do
it, about equally:

- **Aiming.** On a hit, a debuff goes on whatever the carrier hits,
  which is usually something about to die. Aimed at the biggest threat
  in the same ordinary fights, Crippled 4 goes from 2.0 to 8.0, Slowed 4
  from 1.7 to 9.7, Bad Luck 1 from 0.8 to 3.3.
- **A threat that lives and hits hard.** The Ogre lives long enough to
  carry the stacks (four of Crippled get 6.7-7.6 stack-turns against
  4.3-4.8 in the ordinary fights, and THE TABEL's 10), and every attack
  point taken off it is worth more: +1 Parry and Dodge is worth twice as
  much in the Ogre fights.

**THE TABEL sits between the two.** Its curves read about right for
control aimed at a boss in a dangerous fight (Crippled 4: 87% against
the Chief, 176% against the Ogre) and about three to seven times too
high for a rider on hits in an ordinary fight. Being able to choose the target
is most of the difference.

- **Taunted** is the plainest case: on whatever Browndog hits it's worth
  nothing, and aimed at the boss it's worth 3.4-6.4 for one stack, over
  THE TABEL's 2.2. Extra stacks still add less than the first. Aimed
  from anyone but the tank it can lose (Chief: −2.1 a fight on average
  for one every turn), since it pulls the boss onto them.
- **Frightened** aimed at the boss protects its carrier: worth most on
  Hilde, whom the enemies focus (up to 9 a fight against the Ogre).
- **Harried** aimed only helps if the party is hitting that enemy that
  round; the party saves the Chief and Ogre for later (they have the
  lowest threat per Health), so it's weaker there than against the Level
  2 mixes. (Corrected 10-22: these numbers include a card-play side
  effect of aimed Harried. See "Weak, Average and Strong".)
- **Bleeding** aimed at a boss is worth three to six times what it is on
  a hit, but mostly 30-60% of THE TABEL's current curve (95% at best, one
  stack against the Level 2 mixes): still the weakest of the lot for its
  price, since even a boss is often dying when the late ticks come.
  (Corrected 10-22: that compares raw numbers. On THE TABEL's footing
  it's about 60-190%, in line with the other aimed control. See "Weak,
  Average and Strong".)
- **Stagger** holds up everywhere once the dead stop counting, and is
  worth 1.2-2.5 times THE TABEL's 1.35 a place against dangerous
  enemies.

**What it means for pricing.** A single weight per effect can't fit
both cases; delivery decides most of it. A suggestion, pending the
designer:

- **Riders that land on whatever you hit** (most weapon and item
  riders): the low numbers from the check above (Crippled about 0.5 a
  stack, Bad Luck 0.8, Taunted and Frightened next to nothing).
- **Control you aim** (a Hex, Challenge, a technique that targets a
  creature you choose, or a rider the player can save for the big one):
  about THE TABEL's current curves. Aimed control measures 54-148% of
  THE TABEL in the ordinary fights and 87-146% against the Chief.
- **The encounter's share.** Against an Ogre-like threat aimed control
  is worth about twice THE TABEL. That belongs to how often a GM builds
  that fight (Rate of Use), not to the effect's base price.

Caveats as above: one party at one Level, the sim's party focus-fires
the hurt enemy, and the Ogre is a deliberately over-tuned stand-in
rather than a built enemy.

## Weak, Average and Strong (2026-10-22)

Per the designer: rather than one weight per effect, `balance_weights.csv`
gets a Weak, an Average and a Strong column, with the detail here for when
a case needs designing. Average is the expected value with no real
context. For an effect that's only worth much in specific cases, that can
sit close to Weak. Value hasn't changed; switching it to Average is the
designer's call. Which column to use is in `balance.md`, "Weak, Average
and Strong: which number to use".

### The cases

All three are per application, at table toughness, in the Level 1 Party
A (Hilde, Browndog, Carrick, Sable). Each PC takes a turn as the
carrier, and the numbers average over the four unless noted. Ordinary
fights are the four Level 1 mixes at enemy Health ×1.75. Dangerous
fights are the 10-21 sets at built Health: the Level 2 mixes, the Chief
and the Ogre.

| Column | Debuffs on enemies | Buffs and the rest |
|---|---|---|
| Weak | one stack on the carrier's first hit, ordinary fights | on the PC it helps least (Carrick and Sable for Protected, Sable for Hasted and Speed); Push used every time; Ward and Necrotic in a fight with nothing for them |
| Average | aimed at the biggest threat at the start of the carrier's turn, ordinary fights | on any PC, ordinary fights; Push when it helps; Ward and Necrotic averaged over the four mixes |
| Strong | aimed at the boss, in the best of the dangerous fights | on the PC the enemies focus (Hilde), in the fight it's built for |

The four-stack numbers in brackets come from the same tests with four
stacks at once. Taunted is Browndog's. From others it varies a lot:
Carrick's aimed Taunt is worth about the tank's, and Sable's can lose
7 a fight, since it pulls the threat onto her. Ward is a whole stack (both components), so it goes on
the two type rows. Aimed tests land without a roll, so a Hex that has
to hit gets its hit chance on top.

### Offense on THE TABEL's footing

Harried and Vulnerable add party attack points, and Bleeding and
Necrotic add damage. All four carry the 10-07 mismatch: in the ordinary
fights a point of Accuracy or Damage measures about half of THE TABEL.
To read next to the other weights, they're scaled by THE TABEL's +1
over its measured value: ×2.24 for Harried and Vulnerable (+1 Accuracy,
5.49 / 2.45) and ×2.05 for Bleeding and Necrotic (+1 Damage,
10.97 / 5.36).

The same factor goes on every column, dangerous fights included. The
anchors move with the fight (measured, with share of THE TABEL):

| One PC gets | Ordinary | Level 2 | Chief | Ogre |
|---|---|---|---|---|
| +1 Accuracy | 2.45 (45%) | 4.76 (95%) | 2.61 (50%) | 3.85 (76%) |
| +1 Damage | 5.36 (49%) | 7.49 (75%) | 4.49 (43%) | 6.66 (65%) |
| +1 Parry and Dodge | 2.24 (96%) | 2.70 (124%) | 3.00 (117%) | 4.52 (162%) |
| +2 Health | 7.09 (89%) | 6.06 (76%) | 7.17 (90%) | 5.95 (74%) |

A dangerous fight raises Accuracy and Defense by up to about twice, and
Health not at all. Using the ordinary-fight factor everywhere keeps
that rise in the offense rows, the same as it's in the defense rows.
Scaling each fight by its own anchor would have taken it out of offense
only.

### New runs for the missing cells

`effect_check.py --variants fill`, 500 fights a mix: Vulnerable aimed
in ordinary fights (Party AV, everyone attacking Vital as on 10-21);
Push, Hasted, Good Luck, Protected and Vulnerable in the Ogre fights;
and Necrotic against the Ogre with Durable (1 Protected at the start of
each of its turns, up to 4), `--set ogre_durable`, so it has something
to cancel. Plus the anchors above. Raw means measured, before the
offense factor.

- **Push** gains the most from a dangerous enemy. In the Ogre fights,
  pushing a melee enemy when it helps is worth 3.8 a push for 1 meter
  and 4.4 for 3 meters, and pushing every time is worth 2.9 for 3
  meters. In ordinary fights it's 0.6 and 0.9 when it helps, and nothing
  every time.
- **Hasted** is worth about the same against the Ogre as in ordinary
  fights: 0.73 a stack against 0.80, and Hilde 1.5 against 2.2. It
  matters while closing in, and a boss doesn't change that.
- **Good Luck**: 2.46 on the first attack against the Ogre and 2.35 a
  use every turn, against 2.15 and 1.54 in ordinary fights.
- **Protected**: one stack is 1.71 in the Ogre fights, the same as
  ordinary (1.69). Hilde gets 3.40 against 3.89. Four stacks on Hilde or
  Browndog against the Ogre are 16.7, the Strong cell.
- **Vulnerable**: one stack aimed is worth the same in ordinary and Ogre
  fights (raw 1.09 and 1.04). The party leaves the Ogre for last, so one
  stack has usually worn off before anyone attacks it. Four stacks last
  long enough: raw 6.02 ordinary and 20.98 against the Ogre. That's 47
  on THE TABEL's footing, the biggest number in the table.
- **Necrotic** against the Durable Ogre, aimed: one stack cancels a
  Protected 0.98 times a fight and is worth raw 1.63, or 3.3 on THE
  TABEL's footing, right at THE TABEL's 3 a resolution. Four stacks
  cancel 2.1 and are worth 6.4. On a hit, a stack cancels about one time
  in five and is worth 1.0. THE TABEL's rate holds. What decides
  Necrotic's worth is whether there's anything to cancel.

**Aimed Harried had a side effect.** The sim's card play (`_importance`
in `combat_sim.py`) treats an enemy with Harried on it as one the party
is already hitting this round, so the PCs play hand cards to rescue
misses against it. That's right for Harried from the party's own
attacks, but Harried aimed at an unhurt enemy turns it on too. A rerun
with that read switched off for an unhurt target (a scratch patch,
nothing committed) drops one aimed stack in ordinary fights from raw
1.88 to 1.24, and at Level 2 from 2.69 to 1.71. Four stacks move less:
3.77 to 3.81 ordinary, 8.23 to 6.74 at Level 2. On a hit nothing moves,
since the target's already hurt. The Harried cells use the clean runs. It
only matters for Harried applied without an attack. If a Technique ever
does that, the sim needs the same switch.

### The cells

Value now (one stack / four), then the cells (four stacks in brackets):

| Effect (THE TABEL now) | Weak | Average | Strong |
|---|---|---|---|
| Crippled (1.5 / 15) | 0.43 (2.2) | 1.3 (8.0) | 3.3 (26), Ogre |
| Slowed (1.1 / 11) | 0.37 (1.7) | 0.8 (9.7) | 4.3 (24.5), Ogre |
| Bad Luck on an enemy (2.2 / 8.8) | 0.9 (1.3) | 3.3 (5.1) | 7.6 (22), Ogre |
| Taunted, from the tank (2.2 / 8.8) | 0.1 | 3.8 (4.2) | 6.5 (10.1), Ogre |
| Frightened (2.2 / 8.8) | 0.16 (0.1) | 1.3 (1.9) | 2.7 (5.0), Ogre |
| Harried (1 / 4) | 1.1 (3.4) | 2.8 (8.6) | 3.9 (15.4), Level 2 |
| Vulnerable (1 / 10) | 1.1 (5.1) | 2.5 (13.5) | 2.3 (47), Ogre |
| Bleeding (4 / 11) | 1.0 (2.5) | 3.3 (8.5) | 7.8 (13.7), Level 2 |
| Necrotic (3 / 12 when they resolve) | 0 | 0.1 (0.2) | 3.3 (6.4), Durable Ogre |
| Protected (3 / 12) | 0.5 (3.0) | 1.7 (8.0) | 4.0 (16.7) |
| Ward (Fire), whole stack (2.7 / 9.9) | 0 | 1.1 (4.2) | 7.3 (28), Horde |
| Ward (Shadow), whole stack (2.4 / 9.0) | 0 | 1.0 (3.4) | 10.0 (26), Frontline |
| Hasted (0.55 / 5.5) | 0 | 0.8 (1.6) | 2.2 (3.7) |
| Good Luck (2.4) | 1.5 | 2.2 | 2.5, Ogre |
| Push, per push (0.89 a meter) | 0 | 0.6 for 1 m, 0.9 for 3 m | 3.8 and 4.4, Ogre |
| Turn order, per place (1.35) | 0.7 | 1.3 | 3.4 |
| Speed, permanent (2.54) | 0 | 0.86 | 2.3 |
| Physical Resist (5.0) | 0 | 5.5 | 12.1 |

- **Strong comes from the Ogre for most of them.** Harried and Bleeding
  do best against the Level 2 mixes, which have no 2-slot boss. Against
  the Chief and the Ogre the party leaves the boss for last (it has the
  lowest threat per Health, 10-21). Anything that pays off when the
  party attacks it waits, so Harried (0.6) and Bleeding (2.3) on the
  Chief are worth less than in ordinary fights. The Chief sits between
  Average and the Ogre for Crippled and Slowed (1.7 and 2.2; four stacks
  13.1 and 13.0). For one stack of Bad Luck or Taunted it's about at
  Average (3.2, 3.4), and for four stacks it's above (10.2, 5.6).
- **Turn order** has no rider-or-aimed split in ordinary fights. A place
  is worth 0.7 to 1.3 however it's moved: two places at once on the
  first turn 0.7, one on every hit 1.3, aimed every turn 1.0. Weak and
  Average are the two ends of that. In the dangerous fights it's 1.6 to
  3.4, highest at Level 2 and against the Ogre.
- **Average against Value now.** For a single stack, Average lands
  close to THE TABEL for Crippled (1.3 against 1.5), Slowed (0.8
  against 1.1), Good Luck and turn order. It lands well above for Bad
  Luck (3.3 against 2.2), Taunted from the tank (3.8 against 2.2),
  Harried (2.8 against 1) and Vulnerable (2.5 against 1). It lands
  below for Frightened (1.3 against 2.2), Protected (1.7 against 3),
  Speed, Necrotic and Ward, which all depend on who carries them or
  what the fight has in it. For four stacks, Average is close to THE
  TABEL's curve for Slowed (9.7 against 11), above it for Vulnerable
  and Harried, half of it for Crippled, and well under for Bad Luck,
  Taunted, Frightened and Hasted.
- **What this replaces in the 10-21 proposal table.** Most of its
  numbers match a cell here. Its riders are Weak (Crippled 0.5 against
  0.43, Bad Luck 0.8 against 0.9), and its buffs on any PC are Average
  (Protected 1.5 against 1.7, Hasted 0.8). Three don't match. Harried
  was 0.7 a stack from rates ×
  counts, which values each extra attack point at THE TABEL's 1. But
  the points Harried adds land on the enemy the party's already hitting,
  and they measure about one and a half times an average +1 Accuracy
  point, so Weak is 1.1. Bleeding was 1.8 for a first stack, from the
  10-19 method of comparing it with a +1 on the same hit, which strips
  out the discount for riding a hit. Weak keeps that discount in, like
  every other rider, so it's 1.0. Taunted's "about 2.5 well aimed" was
  Challenge's aim (the enemy closest to the most fragile PC). Aimed at
  the biggest threat it's 3.8.
- **Corrections to the 10-21 dangerous-fight section.** Its table
  compared Harried and Bleeding with THE TABEL raw, without the offense
  factor. On THE TABEL's footing, aimed Bleeding comes to about
  60-190% of its curve (not the 30-95% given there). That puts it in
  line with the rest of the aimed control, not the weakest of the lot.
  The aimed Harried numbers there also include the card side effect
  above.

Caveats as on 10-21: one party at one Level, the sim's party
focus-fires the hurt enemy, and the Ogre is an over-tuned stand-in
rather than a built enemy.

## Weak, Average and Strong, re-measured (2026-10-29)

The Assassin tactic changed on 2026-10-28 (it used to break full-Health
ties by party order; now it's hurt worst, then the lightest armor, then
chance), and CLAUDE.md says to re-measure these cells when the sim's
effects change. Same runs as 10-22 (Party A at Level 1, the same sets
and fight counts, `effect_check.py`), done twice: under the new rule and
under the old one, so the Assassin's own share shows apart from
everything else the sim gained since 10-22 (the AP pool between turns,
the new Techniques). The cells now in `balance_weights.csv` are the new
rule's. 90 of 287 tests moved past their margins between the two rules.

**What moved, and why.** Under the old rule the Assassins in Party A
(Hilde first in the list) all went for Hilde at the start of a fight.
Several Strong cells were Hilde's, "the PC the enemies focus", and that
focus was mostly the tie:

| Cell | 10-22 | Old rule today | New rule |
|---|---|---|---|
| Physical Resist +1, strongest carrier | 12.1 (Hilde) | 7.6 (Hilde) | 2.3 (Hilde) |
| Speed +1, strongest carrier | 2.3 (Hilde) | 0.6 (Carrick) | 0.4 (Carrick) |
| Protected x1, on Hilde | 3.9 | 3.2 | 1.7 |
| Ward (Shadow) x1, strongest carrier | 10.0 (Hilde) | - | 4.0 (Carrick) |
| Taunted from the tank, aimed (Average) | 3.8 | 4.0 | 6.5 |

Taunt is the mirror image: with Assassins now going after the lightly
armored, a tank who pulls them off is worth much more.

**Two that changed since 10-22 for other reasons** (the same under the
old rule today, so not the Assassin):

- **Hasted** is about worth nothing now (0.08 a stack on average) and
  costs the heavy front-liner (-0.4 a stack, -1.2 for four). On 10-22
  it was 0.8 on average and 2.2 on Hilde. Getting to the enemy a step
  sooner seems to get her hit sooner without getting her more attacks;
  I haven't dug further.
- **Pushing every time** costs about 0.8 a push now (it was 0); pushing
  when it helps is about nothing in ordinary fights (0.6 on 10-22) and
  still pays against the Ogre (2.6 for 1 m, 3.3 for 3 m).

**The buff cells, defined more plainly.** 10-22 named a PC for each
case (Carrick and Sable as the PCs Protected helps least, Hilde as the
one enemies focus). With the focus gone those names stopped being right,
so the buff rows now use: Weak, the carrier it helps least in ordinary
fights; Average, the mean over carriers; Strong, the carrier it helps
most in the best fight set. Protected's Weak is now the tank (Browndog,
-0.3 a stack: he's rarely hit hard enough to use it), and its Strong is
Sable in the Level 2 fights (4.4).

**Offense on THE TABEL's footing.** The anchors moved: +1 Accuracy is
2.10 in ordinary fights (2.45 on 10-22), +1 Damage 4.46 (5.36), so the
factors are x2.61 (Harried, Vulnerable) and x2.46 (Bleeding, Necrotic).

**Not re-measured: Harried's Average and Strong.** Those came from a
scratch-patched run that switched off the card-play side effect of
aimed Harried (see 10-22). Raw, under the new rule, aimed Harried is 2.9
(4 stacks: 7.6) on average and 4.75 (19.4) at Level 2, against raw 4.2
and 6.2 on 10-22, so the clean values are probably lower too. Weak (on a
hit, which the side effect doesn't touch) is re-measured: 1.25 (4.1).

## The sample characters, as built (2026-10-24)

Per the designer: the simulator's Hilde, Browndog and Carrick were
thinner than their Builder exports, and thrown weapons were a point too
strong, so bring them up to their builds and add the designer's new 125
and 175 XP versions, aiming at solid benchmarks rather than exact
characters (a prereq a build misses is fine to leave).

**What changed.**

- Light Thrown is 2 + Cunning and Heavy Thrown 3 + Body in the sim and
  in `weapon_categories.csv`, matching `items.csv` since the base weapons
  pass. The sim had kept 3 and 4. That's Carrick, Jackal, Ashleigh, Rook
  and HOLE.
- Hilde gets Furious Rage and both Battle Maneuver copies (Lunging 3,
  then Half Guard 3). Browndog gets his second Challenge, Brace and both
  Battle Maneuver copies. His Shield was already in.
- New in the sim: Brace, Strength from the Slain, Exert Pressure,
  Toughened Resolve, Cloak and Dagger from a build, a different Feature
  set per Battle Maneuver copy, and the Whirlwind, Victorious and
  Ascended Blade Features. A fixed-seed run of every older party shape
  is identical before and after with the old rows and thrown damage.
- The `(L2)` rows for the three are the designer's 125 XP builds, and new
  `(L3)` rows are the 175 XP ones. Exert Pressure goes off about once in
  a dozen fights at most: two enemies are seldom within 2 meters of
  Browndog at once. Cloak and Dagger never does for Carrick, who throws from range
  and the Technique needs a close-range weapon.

**Party A before and after**, at enemy Health ×1.75 (losses and rounds
from 1,000 fights a mix, hit rate and damage from 250):

| | Losses | Rounds | Party hit rate | Damage a hit after Resist |
|---|---|---|---|---|
| Before | 11.1% | 4.9 | 63% | 4.7 |
| After | 3.6% | 4.4 | 65% | 4.7 |

Most of it is Hilde (hit rate 59% to 66% with her Maneuvers and Furious
Rage's Bleeding) and Browndog (Brace and his Maneuvers). Carrick's base
damage is a point lower, and he lands about half a point less a hit
after Resist.

**Table toughness moves.** ×1.75 was picked because it gave THE TABEL's
5-round fights with the old party. The new one needs ×2.0 for that (5.0
rounds, 6% losses; ×1.75 gives 4.4, ×2.25 gives 6.1). The anchors at
both:

| One PC gets (THE TABEL) | Old party, ×1.75 | New party, ×1.75 | New party, ×2.0 |
|---|---|---|---|
| +2 Health (8) | 89% | 104% | 101% |
| +1 Parry and Dodge | 96% | 81% | 83% |
| Autoswing (5.5) | 88% | 43% | 60% |
| +1 Accuracy | 45% | 35% | 39% |
| +1 Damage | 49% | 35% | 41% |

THE TABEL's +1 over the measured value is now about 2.6 for Accuracy
and 2.4 for Damage at ×2.0, against 2.24 and 2.05. And a whole extra
attack doesn't escape any more: it's 60%. A stronger party wins with
attacks to spare, so one more is worth less. The 10-22 scaling (×2.2 and
×2.0) and the Weak/Average/Strong columns were all measured on the old
party at ×1.75. They want a re-run once the roster's complete, and the
toughness to run them at is the designer's call.

**Leveled parties against their own Level** (×1.75, 250 fights a mix):

| Party | Enemies | Wins | Rounds | Hit rate | Damage a hit after Resist |
|---|---|---|---|---|---|
| Party A, Level 1 | Level 1 | 96% | 4.5 | 65% | 4.7 |
| Party A, Level 2 (designer's builds, Sable extrapolated) | Level 2 | 96% | 4.2 | 73% | 5.6 |
| Party A, Level 3 (Sable still Level 2) | Level 3 | 70% | 5.2 | 73% | 6.1 |
| Party A, Level 1 | Level 2 | 12% | 6.5 | 48% | 4.0 |

Built the way players build them, the party pulls further ahead of
same-Level enemies as it levels, not closer: hit rate up 8 points and a
point and a half more damage a hit by Level 3. Hilde leads it (79% and
82% hit rate, 7.6 and 8.2 a hit). So the 10-07 mismatch grows with
Level. Wins are lower at Level 3; Sable is still her Level 2 build
there, which may be part of it. Against enemies a Level up, the Level 1 party
lands close to THE TABEL's baseline hit rate (48% against about 50%), but
still at nearly twice its damage.

Caveats: one party, three of its four leveled by the designer, and no
items yet.

**Jackal and Beornhard (later the same day).** The designer's 125 and
175 XP builds of both are the `(L2)` and `(L3)` rows now, with Eagle
Eyes, Grim Resolve, Wind Slash, Beornhard's Destructive copies and his
Level 4 Furrow line spell modeled. Warmage's Reserves takes back his best
spent copy (`tunables.RESERVES_REGAIN_BEST`; off reproduces the older
runs). Furrow goes off about once in 40 fights: its line is 4 meters,
and Beornhard stands further back than that. Eagle Eyes almost never
does, since Jackal throws Bottled Fire, which isn't a weapon, nearly
every turn.

All four of Hilde, Browndog, Jackal and Beornhard are the designer's own
builds at every Level, so they make a cleaner benchmark party than Party
A (×1.75, 250 fights a mix):

| Level | Wins | Rounds | Hit rate | Damage a hit after Resist |
|---|---|---|---|---|
| 1 | 95% | 4.3 | 72% | 5.1 |
| 2 | 99.8% | 3.0 | 87% | 7.4 |
| 3 | 93% | 3.7 | 93% | 7.5 |

Against its own Level, this party hits 72% at Level 1 and close to
nine times in ten after that, for about half again as much damage a
hit as at Level 1. The Level 2 and Level 3 encounters at ×1.75 are
over in about three rounds. Beornhard's hit rate is 96-99% at every
Level: his War Magic is an Encounter attack, so the party plays hand
cards to rescue its misses, the same rule that makes any big attack
nearly sure to land.

## Light Two-Handed takes Brawl (2026-10-24)

Per the designer: the Light Two-Handed Melee Weapon (`I119`) can use
Brawl as well as Melee. `weapon_categories.csv` already said "Melee or
Brawl" and the sim already used whichever was higher; `items.csv` said
Melee, so that's the one that changed. On the base weapons model its
raw stays 10 (Accuracy 1, Damage 4 × 2, Weapon Defense 1). Brawl feeds
Parry and Dodge as well as the attack, which is the Brawl discount:
**−1 to Target** for a Brawl user (something the player gets lowers
the Target). Target 10 → 9, Net +1 for a Brawl user; a Melee user is
unchanged at Net 0. Left at +1. Beornhard and Hanforth both carry one
with Brawl and no Melee, though neither fights with it in the sim. The
Character Sheet now reads an "X or Y" Skill as the higher of the two.

## The base stats measured from scratch, against the table (2026-11-13)

The designer asked for the table rebuilt from base assumptions.
`tools/stat_ladder.py` changes one number on a built character (or on
all four, or on every enemy) and plays the same two-fight days as the
untouched party, on the same shuffles. Every PC of every middle party
at Levels 1-3 takes a turn as the carrier, 200 days a mix, on-level and
on a hard day (one more standard attacker in each encounter). The score
is the party's Health left after the day's second fight, 0 for a lost
day; days lost is kept beside it as a second measure. Results are in
`enemy_sim/results/stat_ladder/`. A test that changes nothing scores
exactly 0, "enemies −1 Accuracy" equals "every PC +1 to every Defense"
to the digit, and a second set of shuffles (`_s7`) agrees with the
first within two standard errors on every row.

### The fight the table assumes is the hard day

| Per PC, per fight | Table | On-level L1 / L2 / L3 | Hard day L1 / L2 / L3 |
|---|---|---|---|
| Rounds | 5 | 6.0 / 4.6 / 5.2 | 8.5 / 7.0 / 7.7 |
| Attacks made | 6.25 | 4.7 / 3.7 / 4.4 | 6.3 / 5.5 / 6.0 |
| Attacks received | 3.75 | 2.4 / 1.7 / 2.1 | 4.3 / 3.3 / 4.3 |
| Hits taken | 1.875 | 0.9 / 1.0 / 1.0 | 1.7 / 1.9 / 2.3 |
| Health left after the day / days lost | | 28-31 / 6-10% | 13-21 / 27-53% |

The table's baseline attack and hit counts match the hard day, with
more rounds. An on-level day has about two-thirds of the attacks and
half the hits.

### In table units (one Accuracy flip = 1)

A permanent +1 Accuracy is one unit per attack made, so each row is
divided by that PC's measured +1 Accuracy per attack. First number of
each pair is by Health left, second by days lost; ranges run over the
three Levels.

| | Table | On-level | Hard day | Verdict |
|---|---|---|---|---|
| Damage +1, per attack | 2 | 2.1-2.5 / 1.9-2.4 | 2.5-2.8 / 2.4-2.8 | Holds; nearer 2.5 when fights run long |
| Second point of Damage | 2 | 1.3-1.9 / 0.9-1.5 | 1.9-2.5 / 1.7-2.3 | Holds on a hard day; overkill trims it on-level |
| Second and third point of Accuracy | 1 | 0.8-0.9, 0.7-0.8 | 1.1, 0.8-1.2 | Holds |
| Good Luck on one attack | 2.4 | 2.2-3.4 / 2.1-2.6 | 2.4-4.2 / 2.3-3.5 | Holds as a floor |
| One extra attack | 5.5 | 2.9-4.2 / 1.7-3.4 | 4.7-5.4 / 4.1-4.5 | Holds on a hard day, a third high on-level |
| Parry and Dodge +1, per attack received | 1 | 1.3-2.6 / 1.1-2.2 | 1.2-2.0 / 1.0-1.9 | Low at Levels 1 and 3, right at Level 2 |
| Vital, Mental, Vigilant +1 | 1 each | about 0 | about 0 | Nothing in the manual attacks them often |
| Physical Resist +1, per fight | 5 | 4.9-5.9 / 3.5-3.7 | 6.4-8.0 / 5.5-6.6 | Holds; per hit taken it's 3.4-5.9 against the 4 assumed |
| Elemental Resist +1 (all four types), per fight | 2.5 | 1.4-4.4 / 1.0-2.9 | 2.9-6.0 / 2.6-5.6 | Swings with the enemy list; high at Level 2 |
| Max Health +1, per fight | 4 | 5.8-8.1 / 0.5-0.9 | 3.2-4.7 / 1.1-1.3 | Depends on the measure (below) |
| Shallow Health +1, per fight | 5 | 6.1-8.4 / 1.1-1.8 | 4.0-5.4 / 2.1-2.5 | Worth more than plain Health on both measures, as priced |
| Speed +1, per fight | 2.54 | 0.3-1.9 / 0.4-2.3 | 0.7-1.1 / 0.8-1.1 | High; about 1 |
| Reflex +1, per fight | 1.35 a place | 1.1-2.5 / 0.4-1.9 | 1.2-2.2 / 0.6-2.0 | Consistent; worth most at Level 3 |
| Hand size +1, per fight | 2.7 a card | 2.0-3.4 / 1.9-2.9 | 3.0-4.5 / 3.0-3.8 | Holds |

### What holds

- **Damage is two Accuracy.** The gambling trade is fair on-level and
  slightly favours Damage on a hard day (2.5-2.8).
- **Good Luck, a card, an extra attack and Physical Resist** all land
  on or near their prices once the fight is as long as the table
  assumes.
- **Accuracy is close to linear** out to +3, and −1 costs what +1 gains.
- **Shallow Health is worth more than plain Health.**
- **Enemy-side and PC-side changes mirror.** Enemies −1 Accuracy is
  worth 0.9-1.5 times all four PCs +1 Accuracy.

### What needs another look

- **Health at 4.** The price comes from "a point of enemy Health is a
  point of your own": Damage 2 ÷ 0.5 hit chance. By Health left on a
  hard day a point of max Health is 3.2-4.7, which agrees. On-level it
  reads 6-8 only because the unspent point is counted where it sits.
  By days lost it's 0.5-1.3 at every size of day, while Damage keeps
  its 2-2.8. So Health is priced right as "Health you end with" and
  about four times too high as "days you survive". Taking 1 Health off
  every enemy saves 4-6 times as many days as adding 1 Health to every
  PC.
- **Defense equal to Accuracy.** A point of Parry and Dodge is worth
  1.2-2.6 flips per attack received at Levels 1 and 3. It's at 1 only
  at Level 2, where more attacks go at other Defenses or other damage
  types. Parry carries it at Level 1 (0.67 against Dodge's 0.13); by
  Level 3 they're even.
- **Vital, Mental and Vigilant Defense** are worth nothing against the
  manual as it stands. Either the price for those three drops or the
  enemies need more attacks that target them.
- **Permanent Speed at 2.54.** About 1 per fight here and 0.15 in the
  earlier Average case. Already Pencil; it should come down.
- **Elemental Resist's share.** The table splits it 2/15 Fire and 1/15
  each for the rest. The manual's enemies deal more than that at
  Level 2 (worth nearly as much as Physical Resist there) and less at
  Level 3.
- **The baseline fight.** If on-level is the fight to price for, every
  per-encounter count in the table (6.25 attacks, 1.875 hits, 5
  rounds) is about a third too big, and anything priced per fight
  (extra attack, Resist, Speed) comes down with it. If the hard day is
  the fight to price for, the counts stand.

Not yet tested this way: conditions, Techniques, and AP (the sim sets
AP for everyone at once).

## Bear Trap (I275, Level 2, 2026-11-24)

Priced in Health lost per hit, after the hit: a point of damage over the target's Physical Resist is 1 Health, a Bleeding stack about 1 (Bleeding goes around Resist; full linear on a PC, the tapered value(n) curve against enemies). At the pricing placeholder Resist 4:

| Version | Resist 2 | Resist 4 | Resist 7 | Value at 4 |
|---|---|---|---|---|
| 6 Physical | 4 | 2 | 0 | 2 |
| 5 Physical + 1 Bleeding | 4 | 2 | 1 | 2 |
| 4 Physical + 2 Bleeding (taken) | 4 | 2 | 2 | 2 |
| 3 Bleeding only | 3 | 3 | 3 | 2.5 (3 on a PC) |

Same average as a flat 6, but heavy armor no longer walks away clean, which the designer wanted (iron jaws: armor turns the bite, you still bleed). Started from Legbreaker (L2 Grenade, 8 Physical + Push 3): being caught is worth more than a Push, so the harm came down to about 6's worth. The pure-Bleeding version is held for a needle or blade trap if one wants armor not to matter.

## Poisons under the scene-long proposal (2026-11-24, sim)

`experiments/poisons/poison_check.py`, results in `results/poisons/poison_check_2026-11-24.txt`. The proposal: a poisoned weapon stays poisoned for the scene; each time it takes Health off a creature not already suffering the Poison, the Poison attacks Vital Defense at 3 + Level, and its stacks last the fight (Bloody's Bleeding decays normally). Scored like effect_check (Level 1 mixes, enemy Health x1.75, 300 fights per mix, paired seeds, Health ladder), carried by Hilde, Carrick and Sable in turn. Value per fight, against a Target of 3 a Level:

| Poison | L1 pre-poisoned | L1, 2 AP in the fight | L2 pre-poisoned | L2, 2 AP |
|---|---|---|---|---|
| Crippling [Level] | 1.1 | -4.5 | 3.7 | -2.1 |
| Slowing [Level] | 1.1 | -4.8 | 2.6 | -3.3 |
| Bloody [twice Level] | 1.6 | -4.0 | 4.0 | -1.7 |
| Vulnerability [twice Level], all-Vital party | 9.3 | 1.8 | 19.5 | 11.6 |

Even lasting the scene, the stack-a-Level Poisons come in at about half their Target pre-poisoned, so the scene-long change doesn't need a price rise. Coating in the fight costs about the 5.5 that 2 AP is worth and leaves them below zero (Carrick, a Skirmisher with spare AP, loses least). Enemy Vital Defense averages 11.4 at Level 1, so a Level 1 Poison lands about half the time it's exposed. Vulnerability is the outlier: lasting Vulnerable stacks are huge for a party attacking Vital, and worth about nothing to one that doesn't (party A's weapons don't). Level 2 Poisons were measured against Level 1 enemies, which flatters them a little.

Building Poisons to Target with no AP (2026-11-25). The designer's alternative: a Poison is prepared on a weapon ahead of time and holds until the weapon's first fight (lasting that fight) or a night's rest, with no AP cost. That is the pre-poisoned case above. Stronger versions, same run settings (`--per-level`, `results/poisons/poison_per_level_2026-11-25.txt`), Target 3 at Level 1 and 6 at Level 2:

| Poison | L1 | L2 |
|---|---|---|
| Crippling [twice Level] | 3.3 | 8.5 |
| Slowing [twice Level] | 2.4 | 7.3 |
| Bloody [three times Level] | 2.6 | 5.8 |
| Bloody [four times Level] | 3.5 | 7.3 |
| Vulnerability [Level], all-Vital party | 5.0 | 10.6 |

Lasting control stacks compound, so twice-Level lands on Target at Level 1 and runs about 40% over at Level 2. [Level + 1] would fit both for Crippling: 2 stacks measured 3.3 at L1; 3 stacks at L2 sits between the 2-stack (3.7) and 4-stack (8.5) runs, about 6, interpolated, not measured. Bloody at three times its Level is on Target at both.

Beast Venom (T108, Level 2 Encounter, 1 AP spell against Vital) under the new Poisons (2026-11-25, `--spell`, `results/poisons/beast_venom_2026-11-25.txt`): cast on the carrier's first turn at the biggest threat, with the carrier's own Skill Total standing in for Theurgy, the stacks lasting the fight; the suit bonus isn't modeled. Value per fight, Target 6:

| Poison Level | Crippling | Slowing |
|---|---|---|
| 3 (as written: 4 stacks) | 2.9 | 4.4 |
| 4 (5 stacks) | 4.4 | 6.2 |
| 5 (6 stacks) | 5.9 | 6.4 |

Hilde (a 2H Diver) loses value to the 1 AP; Carrick and Sable, who have AP to spare, get 6-9 at Level 4. Slowing tops out around 5 stacks.

Beast Venom set to Level 4 Poisons (designer, 2026-11-26).

Corrupted Blood (T090, Level 3, 2 AP) reworked (designer, 2026-11-26): cost is 1 Health only (the card and its suit bonus go), and the Poison is Level [half Meditation Skill Total, rounded up] at Accuracy [Meditation Skill Total], made before a fight. Estimated with each Poison Level worth 3 a fight (as the Level 1-2 runs tuned them, not measured at Level 3) and 1 Health at 4: Meditation 6 gives Level 3 (9 - 4 = 5, -4 vs Target 9), 7-8 give Level 4 (12 - 4 = 8, -1), 9 gives Level 5 (+2).

## Saboteur (T229, Level 2, 2026-11-26)

Set a Trap for 4 AP; spend 1 AP to trigger a Trap you set that you can see, choosing a target within 3 meters of it. Worked out, not simulated. Grenade Rigs: a Rig fires a Grenade for 1 AP against a thrown Grenade's 2, so at most it doubles how fast the day's Grenades go (about 3 a fight from Bottomless Bottles); accuracy 3 + Level against Vigilant is about even with a thrown Grenade (enemy Vigilant averages half a point under Dodge). The edge case is reusable damaging Traps on prepared ground: six Bear Traps, a minute each, are six 1 AP attacks a fight that each catch a creature, roughly 6 a trigger at 50% = 18 against Target 6. Held back by prep time (GM's call), the 3-meter reach and one trigger per set. Accepted under "reward cleverness and risk" (designer, 2026-11-26); if it becomes the standard plan, shrink the reach to adjacent before adding any cap.

Tune-Up (T235, Level 2, 2026-11-28): Good Luck on the first weapon attack of up to four creatures, yourself included, after ten minutes' work. Good Luck on a first attack measured 1.9 a fight (Average); four is 7.6; with ten minutes to spare before about three fights in four, about 5.7 a fight against Target 6. The cap of four keeps the value from growing with party size.

Caltrops (I277, Trap, Level 1-5) and Scraptrops (T236, Level 1), 2026-11-28: by comparison, not simulated. Slowed twice is about 3.3 (THE TABEL); each creature moving in is attacked at 3 + Level against Vigilant, about half land, so about 1.6 a creature, and a few walk in. That's in the range of a Level 1 consumable, but area denial depends on the map. Scraptrops trades a material worth its Level in Gold for Caltrops costing 2 Gold a Level, so it saves a purchase, not value.

## Vigor repriced to 3 a point (2026-12-02)

Techniques moved to 2 XP a Level with Target 2 x Level, so refunding a Level N Technique is worth 1.5 x 2N = 3N (the refund rule) for N Vigor: 3 a point at every Level, down from 4.5. The rule (spend Vigor equal to the Level) stays. Sources at 3: Solemn Covenant, 4 a fight, 12 at full use and about 10 realized, on its Level 5 Target of 10, unchanged; Warpath, 3 a Down, checked at its trim; Soul Soup, [Level] + 1, now 6 at Level 1 (was 9), on the item review list.

The Toughened family at 2 XP a Level (2026-12-02): pool value (Shallow 5, Deep 4) over Target. Body +3 Deep, 12, Level 3: 2.0. Resolve +2 Shallow +2 Deep, 18, moved to Level 5: 1.8 (the sim's 10-28 pass had it the strongest of the three, so a little under is fine). Spirit +5 Shallow trimmed to +4, 20, Level 5: 2.0. The old family ran at about 2.0-2.1.

## Raise Spirits at Good Luck twice (2026-12-03, sim)

The designer kept it an AP use (it gives a bard with weak combat stats something to do) and made the 1 AP Interrupt give Good Luck twice: by THE TABEL, 3.6 for 2.75 of AP. `tunables.RAISE_SPIRITS_LUCK` (2; 1 is the old card). Measured with `tools/technique_pass.py --ids T069 --score day --all-hosts -n 600` on Ashleigh (L3, proposed), taking it off, in morning Health a day: Good Luck once -0.33, twice -0.28, three times -0.18 (each +-0.07). She fires it about 11 times a fight. So in the sim the card still costs her party a little at any payoff: what changes is how she spends AP and where she stands, not the Good Luck. The sim's Raise Spirits play (when she spends, whether she'd do better attacking) is worth a look before trusting the number.

Sap Seals the Wound at 2 XP a Level (2026-12-03): Level 5, Target 10. It was priced with cards at 2.7; since 11-17 card-sink cards are spares (the first four from a 12-card hand cost about 1.3 together), which put the old 2-a-turn version near 2.5 times Target at X = 4. Now 1 Health a turn plus 1 per Heart: X = 3, 0.8 x 4 x 3.75 - 0.6 - 2.75 = 8.6 (86%); X = 4, 0.8 x 4 x 5 - 1.3 - 2.75 = 12.0 (120%).

## Circling Vulture at twice the stacks (2026-12-03, sim)

Level 5, Target 10. As written it cashed in Bleeding, Necrotic and Vulnerable for 1 Health a stack, capped at [Meditation Skill Total]. Bleeding costs the target a Health a stack as it decays anyway, so cashing it in only moved that Health earlier. Measured on Felix (L3, proposed), who sets up Vulnerable with Sickness Takes the Flock, with Brawl 5 given in both runs so only the card differs (party S, Level 3, 150 fights a mix, Health left a fight, enemy Health x1.75): Brawl 5 alone +1.0 +-0.3; plus the old card +1.4 +-0.3; plus the new one (twice the stacks, no cap, per the designer: a finisher for a target already in deep trouble, and the Meditation attack already scales) +1.5 +-0.3. He cashed in about one fight in six (the sim waits for 4 stacks), so a Level 3 kit barely reaches it; a Level 5 Demon monk stacking Bleeding on Vulnerable should land 5-7 stacks, 10-14 Health on a hit. Script: scratchpad vulture_sweep.py (compare_builds.sweep with a counter on the strike log).

Level 5 monk strikes side by side (2026-12-03, sim): Felix (L3, proposed) with Brawl 5 in every run, party S, 150 fights a mix, same seeds. Health left a fight over Brawl 5 alone: Lantern Gutters in the Wind +0.7, The Grizzly Awakens (2 AP) +0.6, Fawn Left to the Wolves +0.5, Circling Vulture (twice the stacks) +0.5, each about +-0.4. Within noise of each other. Hand pricing had Lantern at ~3.5 net and the Grizzly at ~8-10; the sim says they're peers, so a heavy single-target Crippled pays more than its weight says. Script: scratchpad peers_sweep.py.

Great Wind Scatters the Leaves, same setup (2026-12-03, sim, pending a decision): as written (2 AP, 2 + [Mind] Brilliant) -0.8 +-0.4 against Brawl 5 alone; 1 AP with 3 + [Mind] +0.0; the same with no Push at all +0.1. Brilliant Resist is 5 on every Level 3-5 enemy, so its damage barely lands, and the Push comes out even in the sim (no ledges, hazards or surrounded allies to push from). Proposed: 1 AP, 3 + [Mind], Push "up to" the distance; ~10.75 by hand (damage ~8, Push ~5.5, minus 1 AP). Variants were tried by editing the hook in a scratch copy and restoring it.

Old Growth Digs Deep, same setup (2026-12-04, sim, pending a decision): +0.3 +-0.3 over Brawl 5 alone, a little under the other Level 5 monk strikes but within noise. The sim doesn't model its "can't be moved" clause.

## The Gatekeeper and Challenge by carrier (2026-12-04, sim)

Each added on top of a Level 3 build, 150 fights a mix, Health left a fight, paired: Browndog (party U, the carrier Taunted's weights were measured on) The Gatekeeper +0.4 +-0.1, Challenge +0.0; Hilde (party H, a hitter) The Gatekeeper -0.8 +-0.3, Challenge -0.5 +-0.2. By THE TABEL The Gatekeeper reads ~14 (infinite Taunt ~ 5 rounds x 2.2 = 11 a target, 3 targets x 0.5, minus 1 AP). The hand price counts every Taunted turn as gain; the sim says it's only what the tank absorbs better than whoever would have been hit. Kept as is at Level 5. Scripts: scratchpad gate_sweep.py, gate_sweep_bd.py.

## Doubleshot by sim (2026-12-04)

Sable (L3, proposed), party U, enemy Health x1.75, 150 fights a mix, her two Styles (Hand of Chaos, unmodeled, and Suppressing Fire) taken off for every variant; Health left a fight against her as built: no Style -0.8 +-0.2; Doubleshot as written (Bad Luck on every ranged attack, Repeat each) -2.1 +-0.5; Bad Luck on the Repeat only -0.5 +-0.3; a free Repeat +0.3 +-0.2; "you may spend an extra 1 AP to Repeat it" +0.3 +-0.2 (she usually has the AP). With Bad Luck on both shots, two worst-of-two flips only beat one plain flip over a 50% hit chance, and card rescues come with Bad Luck too. Yardstick: Suppressing Fire, a Level 4 Style (Target 9.6), is +0.8 over no Style, so the 1 AP version's +1.1 sits about on a Level 5 Style's 12. By hand a free Repeat looks far bigger; the sim's Level 3 Sable doesn't hit hard, so recheck with the Level 5 builds. Script: scratchpad dbl_sweep.py.

## Commander's Gambit by sim (2026-12-04)

Level 3 parties, enemy Health x1.75, 150 fights a mix, the Style added on top, Health left a fight. As written (the ally spends 1 AP for an Opportunity Attack): Ashleigh (party U) 0.0, Browndog (party U) -0.1, Hilde (party H) +0.1 +-0.3, firing about 1.1 times a fight for Hilde. A 1 AP attack out of turn mostly moves forward an attack the ally would make anyway. At 0 AP: Hilde +0.4 +-0.3 (Carrick fights beside her), Browndog 0.0 (his allies stay out of 5 meters). By hand the 0 AP version is ~10.6 (0.55 hits a round x 5 rounds x 5.5 an attack x 0.7 for an ally in reach) against a Level 5 Style's 12. "Once per round" kept: uncapped, a light-weapon leader would hand out three free attacks a round. Scripts: scratchpad cg_sweep.py, cg_count.py.

## The Common Effects pass (2026-12-05)

The designer adopted the 11-12 "Luck in place of minus numbers" rules, plus Wounded as Luck both ways: Crippled is Bad Luck on attacks while any stacks, Vulnerable Good Luck on attacks against Vital/Mental/Vigilant while any, Harried Good Luck once a stack (uncapped), Hasted a free move action a turn while any, Wounded Bad Luck on your flips and Good Luck on attacks against you (no Defense penalty). Slowed stays -1 Speed a stack and can reach 0. New: elemental Weakness, -2 Resist while any, cancelling Ward one for one (no sources yet, not in the sim). In the sim these are the defaults now (`tunables.py`; the old rules by SIM_SET, noted there); `WOUNDED_GOOD_LUCK` is new, checked byte-identical off with `tools/fingerprint.sh`.

What the switch does to the game, `tools/calibrate.py -n 100`, old -> new: Level 2 Party A 3.8 -> 3.3 rounds, someone Down 18% -> 23%; Party D 4.2 -> 4.0, 12% -> 17%; Level 3 Party A 3.6 -> 3.2, 15% -> 14%; Party D 2.8 -> 2.7, 7% -> 10%; Health left within a point everywhere. Fights end sooner and both sides go down faster: ganging up pays under Harried's Good Luck.

Measured per application, old rules against new on today's sim (`tools/effect_check.py --day --extra 1 -n 300`, Party A / AV, enemy Health x1.0; Hasted one fight, `-n 300 -m 1.75`; Value units, a day's row divided by its applications; results/common_effects_1205):

| Cell | Old | New | New / old |
|---|---|---|---|
| Crippled 1, first hit | 0.16 | 0.38 | 2.4 |
| Crippled 2 | 0.47 | 0.56 | 1.2 |
| Crippled 4 | 1.11 | 0.69 | 0.6 |
| Harried 1 | 0.41 | 0.85 | 2.0 |
| Harried 2 | 0.61 | 1.09 | 1.8 |
| Harried 4 | 1.26 | 1.46 | 1.2 |
| Vulnerable 1 | 0.77 | 1.70 | 2.2 |
| Vulnerable 2 | 1.37 | 2.23 | 1.6 |
| Vulnerable 4 | 3.31 | 3.27 | 1.0 |
| Hasted 1, first turn | -0.17 | 1.30 | |
| Hasted 2 | -0.05 | 1.52 | |
| Hasted 4 | 0.63 | 1.80 | 2.9 |

The first stack is most of the effect now; each further stack adds about 0.3 of the first for Crippled, Harried and Vulnerable (0.47 then 0.17 a stack for Crippled; 0.31 a stack for Vulnerable; 0.28 then 0.21 for Harried), and 0.15 for Hasted. Hasted pays only on the melee carriers (Hilde +2.8, Browndog +1.6, Carrick +0.5, Sable +0.4 at one stack).

Proposed THE TABEL weights (pending the designer), price for one application of N stacks = F x (1 + k x (N - 1)): Crippled F 3 (Bad Luck on about 1.25 enemy attacks at Good Luck's 2.4; old price x the 1-stack ratio gives 3.6), Vulnerable F 2.4, Harried F 2 (old x ratio 2.0), Hasted F 1.5 (the 11-12 proposal), with k 0.3 (Hasted 0.15).

### The broad study: low, mid and high per effect (2026-12-05)

Per the designer: run every effect wide, with different carriers and enemies, at Level 1 and 3, and give a low, mid and high per application (worst realistic, average, best). `experiments/common_effects/study.py -n 250`, results in `results/common_effects_1205/study` (and `study_av` for party AV at its own enemy Health).

- Parties: A (Hilde, Browndog, Carrick, Sable), S (Enith, Felix, Jackal, Hanforth) and U (Browndog, Ashleigh, Sable, Beornhard), at Level 1 and as their Level 3 builds; plus AV, party A with every weapon attack against Vital, for Vulnerable.
- Enemy sets: the eight standard manual mixes; a horde (Goblin Cutthroats, Shieldbearers, Hunting Hounds); Elites (two Gravel Ogres; Coven Matriarch and an Ogre); a boss (Brute Warlord alone; an Ogre with four Cutthroats); Fire (Ember Caster, Cinder Adept, Blast Mage, Hedge Knight; two Cinders, Ember, Thornhide Brute).
- Each party and set plays at the enemy Health multiplier where the party still wins 80% or more (`set_difficulty.py`). Cells where the base party lost over 20% are left out, since the Health ladder flattens there.

How it's read. The Health-left score undervalues offense, and it moves with the fight: Bad Luck on an Ogre's swing saves more than on a goblin's. So every test is read against a Luck yardstick from the same cells, and Value = test / yardstick (summed over cells) x THE TABEL's price for that Luck:

- Effects on enemies' attacks (Crippled, Slowed, Taunted, Frightened, Protected, Ward): Bad Luck on the next flip of the creature the carrier first hits (aimed tests: of the biggest enemy), at 2.2.
- The party's offense (Harried, Vulnerable, Weakness, Bleeding, Necrotic, Hasted): Good Luck on the carrier's first attack, at 2.4.
- Checks: Autoswing reads 5.3 (THE TABEL 5.5), Damage +1 10.0 a fight (2 a point a hit, about five hits), Protected 4 stacks on turn 1 10.2 (THE TABEL 12).

Mid is the standard mixes, High the better of Elites and the boss, Low the worst set (usually the horde, read against the standard yardstick, since a Luck flip on a minion is itself worth next to nothing). Elite and boss numbers are rougher than standard ones; Level 3 alone is rougher still (these parties win easily, so their yardsticks are small).

Per application, Value (stacks put on with one hit, or aimed at the biggest enemy on the first turn):

| Effect | Stacks | Low | Mid | High |
|---|---|---|---|---|
| Crippled, on a hit | 1 / 2 / 4 / 6 | 0.3 / 0.4 / 0.6 / 0.6 | 1.3 / 2.5 / 3.5 / 4.0 | 2.0 / 4.7 / 8.3 / 11.8 |
| Crippled, aimed | 1 / 4 | 0.4 / 1.2 | 1.6 / 4.1 | 1.9 / 8.9 |
| Harried, on a hit | 1 / 2 / 4 / 6 | 0.3 / 0.7 / 0.7 / 1.0 | 1.1 / 1.8 / 2.9 / 4.0 | 2.1 / 4.0 / 6.8 / 8.2 |
| Harried, aimed | 1 / 4 | 2.0 / 5.2 | 2.0 / 5.2 | 2.5 / 8.9 |
| Vulnerable, on a hit (party AV) | 1 / 2 / 4 / 6 | 0.3 / 0.3 / 0.4 / 0.5 | 2.0 / 3.4 / 5.7 / 7.1 | 3.4 / 7.1 / 12.8 / 17.1 |
| Vulnerable, aimed (party AV) | 1 / 4 | 2.7 / 4.7 | 3.8 / 11.2 | 4.2 / 15.6 |
| Vulnerable, parties that don't attack Vital/Mental/Vigilant | 1 / 4 | 0.0 / 0.2 | 0.3 / 0.6 | 0.2 / 0.9 |
| Slowed, on a hit | 1 / 2 / 4 / 6 | -0.2 / 0.3 / 1.2 / 1.7 | 0.7 / 1.9 / 4.3 / 5.9 | 0.4 / 2.7 / 6.1 / 10.4 |
| Slowed, aimed | 1 / 4 | 0.1 / 3.2 | 0.6 / 6.1 | 0.6 / 8.2 |
| Hasted, from turn 1 | 1 / 2 / 4 / 6 | 0.5 / -0.1 / -0.2 / -0.2 | 2.9 / 3.1 / 4.0 / 4.5 | 1.8 / 2.9 / 4.8 / 5.7 |
| Fire Weakness, on a hit (party deals Fire) | 1 / 4 | 0.3 / 0.5 | 1.7 / 4.7 | 3.7 / 22.7 |
| Fire Weakness, aimed (party deals Fire) | 1 / 4 | 1.9 / 4.5 | 3.4 / 8.0 | 5.8 / 29.1 |
| Fire Ward, turn 1 | 1 / 4 | 0 / 0 | 1.0 / 1.6 | 6.3 / 14.0 against Fire enemies |
| Taunted, from the tank, on a hit | 1 / 4 | 0.0 / 0.1 | 0.9 / 2.4 | 0.9 / 2.9 |
| Taunted, from the tank, aimed | 1 / 4 | -0.6 / -0.4 | 2.6 / 4.9 | 1.5 / 3.5 |
| Bleeding, on a hit | 1 / 4 | 0.3 / 1.4 | 1.2 / 3.6 | 3.9 / 10.5 |
| Necrotic, on a hit | 1 / 4 | 0 / 0 | 0.6 / 1.1 | 0.9 / 2.3 |
| Protected, turn 1 | 1 / 4 | 0.4 / 4.2 | 1.8 / 10.2 | 1.1 / 6.7 (12.1 on the tank) |

A fight's worth, one stack on every hit (or every turn): Crippled 1.2 / 5.6 / 10.7, Vulnerable (AV) 0.7 / 8.6 / 9.7, Harried 0.5 / 2.8 / 7.4, Slowed 0.2 / 2.8 / 4.7, Hasted 2.3 / 5.1 / 7.3 (9.9 on a melee carrier), Bleeding 1.4 / 4.0 / 12.9, Fire Weakness 0.5 / 4.5 / 21.1 (party deals Fire).

What it says:

- Flattening. One stack to four: THE TABEL had Crippled, Vulnerable and Slowed at ten times (1.5 to 15). Measured in ordinary fights it's now 2.7 times for Crippled, 2.6 for Harried, 2.9 for Vulnerable and 1.4 for Hasted; Slowed, whose rule didn't change, is 6 times. Against something that lives (High), Crippled stays linear, about one Bad Luck flip (2.0) a stack, since each stack is another round of Bad Luck. That's the duration doing it, and it's fair: four rounds of Bad Luck on an Ogre are worth four of one. If it should be flatter there too, a decay that halves (1, 2, 4 and 8 stacks lasting 1, 2, 3 and 4 turns) would do it; not tested.
- Near-useless cases:
  - Vulnerable when the party doesn't attack Vital, Mental or Vigilant: 0.3 for one stack, 0.6 for four (the sample parties mostly swing at Dodge and Parry).
  - Weakness with no one dealing that element: 0. Ward with no enemy dealing it: 0 to 1.6.
  - Hasted on the back line: about 1.2 at any stack count. On a melee character who has to close, one free move on turn 1 is worth about an extra attack (5.5; Hilde's Level 3 build 4.3 raw against her Autoswing's 3.6), and more stacks add little (7.7 at four).
  - Slowed from a melee carrier (the enemy's already next to them) or against ranged enemies (the Fire set): about 0. The first stack is near worthless anywhere (0.7); it pays toward the point where the enemy can't reach.
  - Any single-target rider against a horde: 0.3 to 1.0, since the target dies first.
  - Taunted from anyone but the tank is a loss (down to -9 in the boss fights).
  - Frightened from a melee character is a loss (-1.3 a hit with one stack, -6.5 in the boss fights): the enemy leaves the fighter for the back line. From the back line it's 0.2 to 1.0. THE TABEL has 2.2 a stack.
  - Necrotic against enemies with no healing or Protected: 0.
- Party AV plays at its own enemy Health (x1.0 for Elites and the boss; at A's settings it lost 36-76% of those) and its Level 1 boss fights still lost 42%, so Vulnerable's High comes from Level 1 Elites and Level 3. On AV's own Good Luck its Autoswing reads 2.9, not 5.5: attacks against Vital miss more, so a Luck flip is worth more there. By the Autoswing scale Vulnerable's numbers would be about 1.9 times these.
- Levels. Level 3 reads like Level 1 within the noise, except Harried higher (more attacks to use it) and Crippled lower (Level 3 parties kill the target before its turn more often).

Proposed THE TABEL weights from this (pending the designer; they replace the F x (1 + k x (N - 1)) proposal above), as the first stack and then each stack after it, at Mid, with the rate for something that lives (Elites, bosses) where it differs:

| Effect | First stack | Each stack after | Against something that lives | Old THE TABEL (1 / 2 / 4) |
|---|---|---|---|---|
| Crippled | 1.3 | 0.55 | 2.0 each | 1.5 / 4.5 / 15 |
| Harried | 1.1 (aimed 2.0) | 0.6 (aimed 1.1) | 2.1, then 1.2 | 1 / 2 / 4 |
| Vulnerable, party that uses it | 2.0 | 1.0 | about 3 each | 1 / 3 / 10 |
| Hasted | 2.9 (back line 1.2, melee that closes 5.5) | 0.3 | | 0.55 / 1.65 / 5.5 |
| Slowed | 0.7 | 1.0 | | 1.1 / 3.3 / 11 |
| Fire Weakness, party that deals Fire | 1.7 | 1.0 | | new |
| Fire Ward, against Fire enemies | 6.3 | 2.6 | | 2.72 / 5.28 / 9.92 |

Vulnerable and Weakness are 0.3 or less, and Ward about 1, when the party or the enemies don't have the matching attacks; a card that grants them should say who it's for or be priced near that. Taunted and Frightened depend on the carrier more than the fight; left for their own cards.

**Signed off (designer, 2026-12-16)**, with one rule for effects whose worth swings widely: price each at a standard case between its worst and best realistic cases (the Low/Mid/High above), and for effects a player opts into on purpose (Ward, Vulnerable, Weakness) price at the better case, assuming the party has a way to use them. So Vulnerable is priced for a party that attacks Vital, Mental or Vigilant, Weakness for one that deals the element, and Ward for a fight against that element. Repricing method: each card keeps its old balance and only the change in its effect's worth, old weights against new, is adjusted; under about 1 Value of change it stays as is. Feint (T074): Harried 3 + [Diamonds] aimed is about 4.5 against 3.25 before, +1.2 on a hit, about +0.7 at 60% to hit; kept.

### Repricing: the Crippled group

- **T111 Reckoning → Admonishment** (2026-12-17). A 2 AP Technique stands in for an attack (5.5), so its effect needs 5.5 + 2 × Level: 11.5 at Level 3. Old Crippled 5 + [Clubs] was about 20 on a hit (12 at ~60% to hit), which is why it sat there. Under the new weights, aimed at a chosen target and taking the standard case halfway between Mid and High, 5.5 stacks are about 8 on a hit, 4.8 overall. The designer took Level 1 at 1 AP (needs 2.75 + 2 = 4.75) and renamed it; Reckoning goes to the backlog as a bigger damage-and-debuff spell. Prereq Theurgy 1 to match Level 1 (was 3). In the sim, a hex can now cost its own AP (`ap` on the hex, default an attack's).
- **T167 Gaze of Pale Moonlight** (2026-12-18): Crippled 3 + [Clubs] and Frightened 2 + [Hearts], about 10 overall under the old weights against 11.5 needed at Level 3. Now about 5.7 for the Crippled (standard case, aimed) plus about 0.5 for Frightened, which the study found near zero from a melee carrier, so about 3.7 at 60% to hit. The designer took Level 1 at 1 AP, the Admonishment pattern (needs 4.75; a little under, with Frightened likely undercounted for a ranged gaze). Prereq Meditation 1.
- **T156 Lantern Gutters in the Wind** (2026-12-18): kept at Level 5. The 12-03 monk-strike comparison re-run under the new rules (Felix L3, Brawl 5, party S, 150 a mix, same seeds), Health left over Brawl 5 alone: Grizzly +0.5, Lantern +0.3, Fawn +0.2, each about ±0.4, peers as before (12-03: +0.6 / +0.7 / +0.5). By hand it reads 2-3 Levels short at an average target, but it lands on the party's focus target, where Crippled is at its high case, and it's a full damaging weapon attack.
- **Poisons with switch effects** (2026-12-19). A Poison's stacks come off hourly, not each turn, so a switch effect from one (Crippled, Vulnerable, and by the designer's call Harried) lasts the whole fight on every creature the poisoned weapon wounds and the Poison's attack hits. Priced from the study's closest case, 6 stacks on the first hit: standard fights about 3-4 creatures wounded × ~60% landed × ~4 each ≈ 8-9 a fight, Elite/boss fights 1-2 creatures × ~12 ≈ 7-14. Against Poisons' 3 × Level: Crippling Poison is Level 3-5 with [Level - 2] stacks (≈9 at Level 3; extra stacks only add hours and resistance to treatment, so Levels 4-5 are a little generous, accepted for a consumable); Vulnerability Poison is Level 5 only with 1 stack (better case, a party attacking Vital/Mental/Vigilant, ≈15); Harrying Poison is Level 5 only with 1 stack, and its Harried doesn't clear at the end of the creature's turn (designer's call), so every Dodge/Parry attack on it has Good Luck all fight: ≈15 or a bit over. Knock-ons to check in their own turn: Corrupted Blood makes Vulnerability Poison at Level [half Meditation, rounded up], so only at Meditation 9-10 now; Venomous Weapon can't take these three below Level 3/5; Beast Venom's Crippling at Level 4+ still fits.
- **F006 Wing Clip** (2026-12-21): kept. First point ~1.25 stacks on a hit ≈ 1.45, ≈ 0.9 after the hit chance, against ~0.7 a Battle Maneuver point; each extra point ≈ 0.33 (≈ 1.2 against Elites/bosses). Front-loaded on purpose, as the new Crippled is.
- **T205 Suppressing Fire** (2026-12-25): Level 4 -> 2, and only on a hit; prereqs (Acrobatics or Archery) 2, Awareness 1. Sim (Sable L3, party U, x1.75, 150 a mix), Health left lost without it: hit or not 0.8 +-0.2 before the switch (12-04), 0.4 +-0.1 now; on a hit 0.2 +-0.1. Reading 0.8 as its old Value of 9, that's about 4.5 and 2.5. The broad study's own row for this (one Crippled on every hit) is higher: 5.6 a standard fight, 10.7 against Elites and bosses. So on a hit it's somewhere from 2.5 to 5.6 in an ordinary fight, around a Level 2's 4. The designer took the on-hit version: an effect that lands hit or miss feels off.
- **T118 Earthquake** (2026-12-25): kept. On the cast, Crippled 2 + Harried 2 a creature hit is 6.5 under both sets of weights (standard case); the end-of-turn Crippled 2 goes 4.5 -> 3.6, about -0.4 a creature at 48% to hit (Accuracy 8 against Level 5 enemies' Vital, about 16). Still ~11 typical, ~18 well placed, against 10; by hand, not in the sim.
- **I031 Smokejar** (2026-12-25): Level 2 -> 1, 4 -> 2 Gold, text unchanged. Crippled 3 + [Clubs] at 50% to hit goes 5.25 -> ~2.6 (standard case, aimed), so Value 6.25 -> ~3.6 against a Level 1 Grenade's 3. Still to do: Vanishing Gloves (I224, Level 1) grants one a day and was priced at the Smokejar's own Value against a target of 6, so it's ~2.4 short now.

**Where the pass stopped (2026-12-25), to pick up later:** next is Vanishing Gloves, then Oozejar (I215), then the Harried, Vulnerable and Hasted groups, the redundant cards (Quickened Blood, Exploit the Opening), Corrupted Blood's Vulnerability Poison, the cleansers, and the 21 enemy Ability picks.

## Four sim cases played at the table (2026-12-26, Biscuit squad)

A GM and four players, all Claude subagents, played the sim's cases for Taunts, Raise Spirits, Doubleshot and Commander's Gambit. Two Level 3 fights with party U (Browndog, Ashleigh, Sable, Beornhard), enemy Health x1.5, each played twice with the same decks and one Technique swapped on three of the characters. Four fights can't measure a card by who won, so the table's numbers are counted per use, from the odds before each flip. Card swaps aren't counted. "Sim now" is the same two fights, 1,200 each, Health left with the card less without it.

| Card | Sim, 2026-12-03/05/25 | Sim now (ford / quarry) | At the table | Re-evaluate? |
|---|---|---|---|---|
| The Gatekeeper (L5) | +0.4 on Browndog | +3.6 / +2.8; +1.9 / +1.7 if enemies ignore Taunts | No attack changed target. The Bad Luck saved ~0.62 Health an attack, ~4.7 a fight | Only if enemies may choose. The sim follows the standing decision |
| Raise Spirits (L5) | -0.28 morning Health a day | -1.05 / -0.24 | +1.15 enemy Health a use for 1 AP, 8 uses a fight | **Yes: the sim's play, before the card** |
| Doubleshot (L5) | +1.1 over no Style | +1.1 / +0.7 | 1.34 Health a Repeat for 1 AP, ~6 a fight | No |
| Suppressing Fire (L2) | 0.2 +-0.1 on a hit | +0.45 / +1.05 | ~0.4 Health a fight | Not from this. Weak next to Wing Clip |
| Commander's Gambit (L5) | 0.0 on Ashleigh, 0.4 on Hilde | +0.7 / +0.5, ~1 a fight | 3 free attacks in two fights | Watch: small on a bard |

**Correction (2026-12-26, later the same day).** These fights went against a standing decision in DESIGNER_NOTES: enemies go by position and visible cues, and a Taunted enemy goes for its Taunter (all else equal, the designer added the same day). The GM was told that Taunted enemies may choose, and could see the party's exact Health and Protected. So the Taunt results below only cover enemies who choose. They don't show that the sim has it wrong. A turn-by-turn replay of the first ford fight is in `sessorach/biscuit`, `projects/flagonquest/balance/replays/`.

**1. Taunted.** The sim always sends a Taunted enemy at the Taunter (`combat_sim.py`, where the turn's target is chosen: `taunter or tactics.select_target(...)`). The rule only gives Bad Luck for attacking somebody else. The GM was told the choice was the enemy's. Of 20 attacks by Taunted enemies, 15 went at somebody else and 5 at Browndog, who they'd have picked anyway.

- By the odds that was usually right. Before Protected, expected Health of an attack on Browndog (Parry 19, Physical Resist 6) against one on Ashleigh with the Bad Luck: archers 0.78 / 0.87, Brutes 0.75 / 1.33, sniper 0.71 / 1.21, ogre 0.98 / 1.70. Only the Mental attacker comes out ahead by obeying (3.54 / 1.56), and Protected can undo that: in the first ford fight Browndog had 6 to 8 of it at every Taunted attack, so obeying was worth about 0 to all of them. So, for an enemy who chooses, the better the tank, the less a Taunt moves anybody.
- The Bad Luck comes to ~2.5 Value an attack at 4 a Health, close to THE TABEL's 2.2 a stack. The per-stack weight holds up. If enemies may choose, counting the tank's better Defenses on top of it does not.
- By hand: ~7.5 attacks a fight x 2.5, less 1 AP, is ~16 against the ~15 it was priced at (target 10), for a tank who reached 3 or more enemies early. That's two fights, so no price change is suggested.
- The sim's rule is close to the designer's heuristic below, so it stays as it is. If it's refined, the case to add is a Taunter who's too far to reach that turn. That would be worth a rerun of The Gatekeeper and Challenge by carrier. Hilde's -0.8 likely comes from enemies obeying, so it may shrink. The finding that Taunted is a loss from anyone but the tank (the Common Effects study) rests on the same rule.
- **The designer's heuristic (2026-12-26):** all else equal, a Taunted enemy goes for its Taunter over a better target, but it isn't forced to. If the Taunter is far off and the party's mage is right there, it takes the Bad Luck and hits the mage. The sim's "always" is close to that, apart from a Taunter who's hard to reach.
- **Idea to consider (designer, 2026-12-26): ignoring a Taunted or Frightened costs Bad Luck twice.** You could still ignore it, but it'd cost you quite a bit. Worked out on the 15 attacks that ignored a Taunt here, from the odds before each flip: 2.2 Health each with no Taunt, 1.6 with Bad Luck, 1.1 with Bad Luck twice. So the second one saves about 0.5 more, on top of the first one's 0.6, and the price would need to go up to match. Going for Browndog was worth 0.3 after Protected, so an enemy going purely by the odds would still have ignored it 14 times in 15, the same as with one. Frightened wasn't worked out.
- Challenge and Exert Pressure had nothing to do once The Gatekeeper was up. All three on one build is a trap for a new player.

**2. Raise Spirits.** The direction disagrees. At the table it's ~4.6 Value for 2.75 of AP, which is a little over THE TABEL's own 3.6. Ashleigh's other use for the AP was a knife with 4 damage against Resist 5 to 7, and six of those attacks took no Health. The sim fires it 13 to 17 times a fight against 8 here, on any attack that could miss, and moves her to stay in range. That fits the 2026-12-03 doubt about its play. Suggested: hold it for allies' bigger attacks and keep her where she'd stand anyway, then rerun. Leave the card alone until then.

**3. Doubleshot.** Agrees. ~6 Health a fight less the AP is ~11.7 Value against a Level 5 Style's 12. BISCUIT_BUILD_TEST.md found it adds nothing next to Flurry, so this holds for an archer without it. One wording question: if the shot was Ricochet Shot, does the Repeat repeat the second target too? The table said yes, which made 4 attacks for 3 AP.

**4. Suppressing Fire.** Only about two enemy attacks in two fights were Crippled by it and nothing else, since Sable's Wing Clip had usually done it first. All 12 attacks made while Crippled saved ~0.61 Health each, or ~2.4 Value.

**5. Commander's Gambit.** Rare in both. Of the three, one missed, one took 6 Health with a card swap, and one was taken back over a cover mistake. She stands away from friends and seldom hits, so it suits a front-line leader, as the 0 AP Hilde result said.

**Whole fights.** Set A (Taunts, Raise Spirits, Doubleshot) landed on the sim's average: 34 and 35 Health left against 34.8 and 36.9. Set B did worse: 28 against 33.6, and one near wipe that under 2% of the sim's fights match. In that one the enemies used Beornhard's Wall of Shadows as their own cover, which the sim's never do.

**Not tested for, but worth a look:**

- **Warmage's Reserves:** 0 AP, no limit but cards, and junk cards pay. 7 recasts for 8 cards in one fight. The player flagged it as too strong or too cheap in all three fights he used it.
- **Wall of Shadows:** enemies hid in or behind it in all four fights, and the caster can't take it down.
- **Inexhaustible Guardian:** doesn't say how much Protected. It was up in all four fights and never claimed.
- **Cry of Victory:** never went off on a bard who can't Down anybody.

**Limits.** One GM's judgment, two maps, one party. Three cards changed at once between sets, so whole fights don't say which mattered. The table missed Sable's Reflex Good Luck from One Eye Behind You, and a few Raise Spirits were undercounted, so her numbers are a little low. Logs, sheets, prompts and scripts: sessorach/biscuit, `projects/flagonquest/balance/`.
