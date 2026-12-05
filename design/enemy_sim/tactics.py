"""
Small, pluggable "AI" for what a unit does on its own turn - who it
targets, how it moves, how many attacks it gets, and (for a PC) whether
it attacks normally or does something else instead (currently: a
support PC healing). Each of these is a plain {name: function} registry
keyed off a CSV column value (`battle_tactic` for enemies -
sample_enemies.csv's BattleTactic column - `fighting_style` for
enemies' action economy - sample_enemies.csv's FightingStyle column -
`strategy` for PCs - see party.py) - add a new tactic/strategy/style by
writing one function with the matching signature and adding it to the
registry, not by adding another `if tactic == '...'` branch inside
combat_sim.py's run_fight. Keeps run_fight itself reading as "whose
turn, then dispatch," and keeps this file the one place to look when
asking "what can a unit's Battle Tactic/Fighting Style/strategy
actually do."

Every function here is pure decision logic - no card flips (that's
combat_sim.py's flip()/flip_best_of()/flip_worst_of(), and cards.py for
suit assumptions), no trace/logging concerns beyond the optional `log`
callback a few functions accept (combat_sim.py's run_fight owns
recording what happened, via its own `trace` param). One exception:
sift_bonus's flat 1-in-4 roll (Hand of Chaos's own designer-specified
simplification) isn't a card flip at all, just a plain probability
check, so it uses `random` directly rather than combat_sim.py's
card-flipping helpers.

The whole file assumes rulebook.md's Action Point economy (see
tunables.AP_PER_TURN/MOVE_AP_COST/ATTACK_AP_COST): every unit gets 4 AP
a turn, a move action costs 1 AP (up to Speed meters, repeatable), and
an attack costs 2 AP - see combat_sim.py's spend_movement_ap and its
Party's/Enemies' turn loops for how a unit's AP actually gets spent
round by round, following whatever this file decides.
"""
import cards
import movement
import random
import tunables as T


# ---- Targeting: which of the given targets does a unit go after? ----
# Signature: (unit, targets) -> one of targets. `targets` is always the
# already-filtered list of currently-living possible targets.

def target_closest(unit, targets):
    """'Attacking the closest enemy is obvious' (the designer's own
    framing) - the default once movement is on, for every Battle Tactic
    without its own targeting rule. Also doubles as Kiting's
    retreat-from reference point (move_kite below), since the nearest
    threat is the one worth running from."""
    return min(targets, key=lambda c: movement.distance(unit['pos'], c['pos']))


def target_first(unit, targets):
    """List-order focus fire - the default when movement is off, and the
    proxy for every Battle Tactic this sim doesn't otherwise model (Hit
    Whatever, Hold the Line, Vanguard alike)."""
    return targets[0]


# How heavy each armor category looks, lightest first (the Assassin's read).
ARMOR_WEIGHT = {'Unarmored': 0, 'Light': 1, 'Medium': 2, 'Heavy': 3}


def target_lowest_health(unit, targets):
    """Assassin: go for whoever's already hurt worst, unaffected by
    position - registered under 'Assassin' below. With
    T.ASSASSIN_READS = 'looks' (2026-10-08 test), it goes for whoever
    *looks* squishiest instead, the way the designer describes writing
    the tactic ("I go for the most squishy looking party member"): the
    lowest max Health, then the lightest armor, current Health only as a
    tiebreak - what a GM can see from across the table."""
    if T.ASSASSIN_READS == 'looks':
        return min(targets, key=lambda c: (c.get('max_health', c['health']), c.get('physres', 0), c['health']))
    if T.ASSASSIN_READS == 'softest':
        # Per the designer (2026-10-28): all else equal, an Assassin reads
        # "softest target" off the lightest armor, the context clue players
        # and NPCs both can see. Hurt worst first (the share of Health
        # lost), then the lightest armor, then chance, so nobody is picked
        # for being listed first.
        return min(targets, key=lambda c: (c['health'] / max(1, c.get('max_health', c['health'])),
                                           ARMOR_WEIGHT.get(c.get('armor'), 0), random.random()))
    if T.ASSASSIN_READS == 'hurt':
        # 'hurt' (2026-10-28): the share of Health lost, so nobody is "hurt
        # worst" at the start of a fight; ties go to whoever looks
        # squishiest, then to chance rather than the party's list order.
        return min(targets, key=lambda c: (c['health'] / max(1, c.get('max_health', c['health'])),
                                           c.get('max_health', c['health']), c.get('physres', 0), random.random()))
    return min(targets, key=lambda c: c['health'])


def target_straggler(unit, targets):
    """Hanforth's own Battle Tactic ('he may as well be attacking when
    he can, but not moving too close to too many enemies' - the
    designer's own framing): go after whichever target is most cut off
    from its own side, approximated as the fewest other living targets
    within 5m of it (ties broken by distance to this unit, same
    preference target_closest already has) - a support PC who'd rather
    finish off an isolated straggler than wade into the main clump, so
    closing on his own target doesn't also put him in range of a bunch
    of others. Needs positions (`movement=True`); falls back to
    target_first under static mode, same as every other position-aware
    tactic in this file."""
    if 'pos' not in unit:
        return target_first(unit, targets)

    def isolation(t):
        nearby = sum(1 for o in targets if o is not t and movement.distance(t['pos'], o['pos']) <= 5)
        return (nearby, movement.distance(unit['pos'], t['pos']))
    return min(targets, key=isolation)


def target_kiter(unit, targets):
    """'Kite Hunter': a PC who'd rather chase down whoever's trying to
    stay out of reach than fight whoever's already in front of them -
    Hilde-style priority targeting for a melee duelist who wants her
    Parting Shot (T076) to actually have something to punish, rather
    than falling back to plain closest/focus-wounded and maybe never
    ending up adjacent to the one enemy that matters for it. Prefers
    any living target whose own `battle_tactic` is 'Kiting'
    (sample_enemies.csv's own column) over anything else, closest
    among those if there's more than one; falls back to
    target_closest's own preference (or target_first under static
    mode) when no Kiter is present, same "don't invent a target that
    isn't there" shape as every other tactic here."""
    kiters = [t for t in targets if t.get('battle_tactic') == 'Kiting']
    pool = kiters if kiters else targets
    if 'pos' not in unit:
        return target_first(unit, pool)
    return target_closest(unit, pool)


def target_focus_wounded(unit, targets, allies):
    """The base party strategy (the designer's own priority order, "in
    order: attack twice if possible, focus fire on the most wounded
    enemy, attack an enemy closest to the entire party so it can be
    focused") - attacking twice needs no targeting logic at all (every
    PC is already uncapped, see attack_cap's own comment: no Fighting
    Style means "however many 2-AP attacks the turn's AP allows," which
    is exactly 2 whenever nothing else ate the AP first), so this
    function is priorities 2 and 3. Primary: whoever's already hurt
    worst (same read as target_lowest_health/Assassin). Tiebreak (most
    often turn 1, when every enemy's still at full Health): whichever
    enemy the whole party is collectively closest to - `party_reach`
    sums every living ally's own distance to a candidate, so a target
    the party's already clustered near beats one that's closer to this
    one PC alone but far from the rest, a rough facsimile of "let's all
    go for that one" without any real multi-turn coordination. Falls
    back to Health alone (list order breaks any remaining tie) when
    there's no `pos` to measure with (movement=False)."""
    if 'pos' not in unit:
        return min(targets, key=lambda t: t['health'])

    def party_reach(t):
        return sum(movement.distance(a['pos'], t['pos']) for a in allies if 'pos' in a)
    return min(targets, key=lambda t: (t['health'], party_reach(t)))


# ---- Wounded (2026-10-08) ----

def sync_wounded(unit):
    """Brings a PC's Shallow Health up to date with its `health` and
    returns whether it's Wounded (all Shallow gone, still standing).
    The sim keeps one Health number; Shallow is tracked from how it
    changes: a loss comes off Shallow first, a heal restores Shallow
    first (a player heals Shallow to shake off Wounded). Also records
    `was_wounded`/`was_downed` for the calibration counts. Enemies have
    no `shallow_max`, so they're never Wounded."""
    smax = unit.get('shallow_max')
    if smax is None:
        return False
    cur = unit['health']
    last = unit.get('_last_health', unit['max_health'])
    lost = unit.get('shallow_lost', 0)
    if cur < last:
        lost = min(smax, lost + (last - cur))
    elif cur > last:
        gain = cur - last
        if last <= 0:
            # Back up from Downed: the first point restores a Deep
            # (rulebook.md, Health; day_sim.heal does the same).
            gain = cur - max(0, last) - 1
        lost = max(0, lost - gain)
    unit['shallow_lost'], unit['_last_health'] = lost, cur
    if cur <= 0:
        unit['was_downed'] = True
    wounded = lost >= smax and cur > 0
    if wounded:
        unit['was_wounded'] = True
    return wounded


def pc_wounded(unit):
    """Wounded for rules purposes - only when T.WOUNDED_RULES is on."""
    return bool(T.WOUNDED_RULES) and sync_wounded(unit)


def wounded_bad_luck(unit):
    """Wounded's Bad Luck on a PC's own flips (T.WOUNDED_BAD_LUCK). The
    state is synced either way, so turning the penalty off changes
    nothing else."""
    return pc_wounded(unit) and bool(T.WOUNDED_BAD_LUCK)


def needs_healing(unit):
    """When a heal is worth spending on `unit`: Wounded, with the
    Wounded rules on; otherwise the older half-Health stand-in."""
    if T.WOUNDED_RULES and 'shallow_max' in unit:
        return unit['health'] > 0 and sync_wounded(unit)
    return 0 < unit['health'] <= unit['max_health'] / 2


# ---- The party's default targeting (2026-10-07) ----
# Per the designer: the party should go after enemies the way players
# would, not just whoever has the least Health (which, at the start of a
# fight, is the front line, leaving the casters and archers behind it
# alone). 'table' is the default (2026-10-07, per the designer); 'threat'
# is perfect focus fire on the same rating; 'wounded' is the old rule, kept
# so older recorded numbers can be reproduced; 'table' is focus fire
# done imperfectly (see target_table).
PARTY_TARGETING = 'table'


def _party_defense(pc, opp_def):
    """A PC's Defense against an attack aimed at `opp_def` - the same
    routing as combat_sim.pc_defense_for, minus its stack modifiers
    (this is a planning estimate, not the attack itself)."""
    if opp_def == 'Parry/Dodge':
        return max(pc['parry'], pc['dodge'])
    if opp_def == 'Bodily':
        return pc['bodily']
    if opp_def == 'Mental':
        return pc['mental']
    return pc['dodge']


def enemy_threat(e, allies):
    """Expected damage from one of `e`'s attacks against the party on
    average: its chance to beat the party's average Defense (Accuracy +
    a 1-13 flip, ties hit) times its damage after the party's average
    Resist to that damage type. A support enemy with no damaging main
    action is rated on its backup attack - a crude stand-in for what its
    support is worth, but it keeps a healer from reading as harmless."""
    dmg, acc, opp, dtype = e.get('attack_damage', 0), e.get('accuracy', 0), e.get('opp_def'), e.get('dmg_type')
    if not dmg and isinstance(e.get('backup'), dict):
        b = e['backup']
        dmg, acc = b.get('attack_damage', 0), b.get('accuracy', acc)
        opp, dtype = b.get('opp_def', opp), b.get('dmg_type', dtype)
    if not allies or not dmg:
        return 0.0
    if T.DEBUFF_ABUSE:
        acc -= crip(e) + 3 * crip_bad_luck(e)  # Bad Luck is worth about -3 on one flip
    defense = sum(_party_defense(p, opp) for p in allies) / len(allies)
    resist = sum(p['physres'] if dtype == 'Physical' else p['elemres'] for p in allies) / len(allies)
    p_hit = sum(1 for f in range(1, 14) if acc + f >= defense) / 13
    threat = p_hit * max(0, dmg - resist)
    # A melee enemy Slowed to a standstill with nobody in reach is out of
    # the fight for now (Enith's hexes, 2026-10-09): the party leaves it
    # for last rather than walking over to it, which is the point of
    # isolating it. Still above zero, so it gets cleaned up at the end.
    if (STUCK_DISCOUNT < 1 and 'pos' in e and (e.get('attack_range') or 0) <= T.MELEE_RANGE
            and e['speed'] + e.get('hasted', 0) - slow(e) <= 0
            and not any('pos' in p and movement.distance(p['pos'], e['pos']) <= T.MELEE_RANGE for p in allies)):
        threat *= STUCK_DISCOUNT
    elif T.DEBUFF_ABUSE and _cant_reach_party(e, allies):
        threat *= STUCK_DISCOUNT
    return threat


def _cant_reach_party(e, allies):
    """DEBUFF_ABUSE: a melee enemy Slowed so far that two moves this turn
    won't bring anyone into reach."""
    if 'pos' not in e or (e.get('attack_range') or 0) > T.MELEE_RANGE or not e.get('slowed'):
        return False
    gap = min((movement.distance(p['pos'], e['pos']) for p in allies if 'pos' in p), default=0) - T.MELEE_RANGE
    return gap > 2 * max(0, e['speed'] + e.get('hasted', 0) - slow(e))


def _next_to_party(e, allies):
    return 'pos' in e and any('pos' in p and movement.distance(p['pos'], e['pos']) <= T.MELEE_RANGE for p in allies)


def disabled(e, allies):
    """DEBUFF_ABUSE: an enemy the party leaves alone for now - Crippled
    DEBUFF_IGNORE_CRIPPLED or more, or Slowed out of reach."""
    return crip(e) + 3 * crip_bad_luck(e) >= T.DEBUFF_IGNORE_CRIPPLED or _cant_reach_party(e, allies)


def debuff_target(unit, targets, allies):
    """DEBUFF_ABUSE: a PC with a debuff Battle Maneuver ready spends it
    on the most dangerous enemy it can reach that survives a good hit
    (sheet damage + MANEUVER_SMART_MARGIN), not already disabled: Wing
    Clip/Distracting on an attacker, Hamstring on a melee enemy that still
    has to cross the room (Slowed does nothing to one already in reach)."""
    mv = unit.get('maneuver')
    if not mv or mv['uses'] <= 0 or not any(mv.get(k) for k in ('wing_clip', 'hamstring', 'distracting', 'harrying', 'battering')):
        return None

    def ok(t):
        resist = t.get('physres', 0) if unit.get('dmg_type', 'Physical') == 'Physical' else t.get('elemres', 0)
        if t['health'] <= unit['damage'] + T.MANEUVER_SMART_MARGIN - resist:
            return False
        if (mv.get('wing_clip') or mv.get('distracting')) and (t.get('kind', 'attack') != 'attack' or t.get('crippled', 0) >= 3):
            return False
        if mv.get('hamstring') and ((t.get('attack_range') or 0) > T.MELEE_RANGE or slow(t) >= t['speed']
                                    or _next_to_party(t, allies)):
            return False
        return _attacks_this_turn(unit, t) > 0
    picks = [t for t in targets if ok(t)]
    return max(picks, key=lambda t: enemy_threat(t, allies)) if picks else None


# How much the party discounts an enemy that's stuck (see enemy_threat).
STUCK_DISCOUNT = 0.1


def _attacks_this_turn(unit, target):
    """How many 2-AP attacks `unit` could still make on `target` this
    turn after walking into range (no pos means no movement model, so
    both attacks)."""
    if 'pos' not in unit or 'pos' not in target:
        return T.AP_PER_TURN // T.ATTACK_AP_COST
    reach = unit.get('attack_range') or T.MELEE_RANGE
    gap = max(0, movement.distance(unit['pos'], target['pos']) - reach)
    speed = max(1, unit['speed'] + unit.get('hasted', 0) - slow(unit))
    moves = -(-gap // speed)
    return max(0, (T.AP_PER_TURN - moves * T.MOVE_AP_COST) // T.ATTACK_AP_COST)


def target_threat(unit, targets, allies):
    """The party's default (PARTY_TARGETING 'threat'): kill whatever
    takes the most damage off the party per point of Health it has left
    - the usual focus-fire order, so a wounded enemy still gets finished
    and a goblin minion with 3 Health goes before a full-Health caster -
    weighted by how many attacks this PC can actually make on it this
    turn, so a melee PC doesn't walk past one enemy to reach another.
    If nothing is in reach this turn, head for the best target by the
    same rating, nearest first on ties."""
    def rating(t):
        return enemy_threat(t, allies) / max(1, t['health'])
    reachable = [t for t in targets if _attacks_this_turn(unit, t) > 0]
    if reachable:
        return max(reachable, key=lambda t: (rating(t) * _attacks_this_turn(unit, t), -t['health']))
    if 'pos' in unit:
        return max(targets, key=lambda t: (rating(t), -movement.distance(unit['pos'], t['pos'])))
    return max(targets, key=rating)


# How often a 'table' party PC skips the plan and swings at the nearest
# enemy (see target_table).
TABLE_SLOPPINESS = 0.25


def target_table(unit, targets, allies):
    """PARTY_TARGETING 'table' (2026-10-07): the party mostly focuses
    fire, but not perfectly, per the designer. A PC that can already
    attack something without moving takes two attacks on the best of
    those (by target_threat's rating) rather than walking to the best
    target overall - melee PCs swing at whoever's next to them, ranged
    PCs shoot whatever's in range from where they stand. Only a PC with
    nothing in reach goes by the full threat rule. On top of that, a
    TABLE_SLOPPINESS share of turns just goes for the nearest enemy."""
    if 'pos' in unit and random.random() < TABLE_SLOPPINESS:
        return min(targets, key=lambda t: movement.distance(unit['pos'], t['pos']))
    in_reach = [t for t in targets if _attacks_this_turn(unit, t) == T.AP_PER_TURN // T.ATTACK_AP_COST]
    if in_reach:
        return max(in_reach, key=lambda t: (enemy_threat(t, allies) / max(1, t['health']), -t['health']))
    return target_threat(unit, targets, allies)


def cashout_target(unit, targets):
    """A PC holding an unspent cash-out (Reign of Blood, Open the Wound)
    goes for the enemy with the most Bleeding, once one has
    tunables.CASHOUT_MIN or more (tunables.CASHOUT_SEEK; 2026-10-16).
    None otherwise."""
    if not T.CASHOUT_SEEK:
        return None
    m = unit.get('maneuver') or {}
    ready = (m.get('cashout') and m.get('uses', 0) > 0) or any(
        t.get('cashout') and t['uses'] > 0 for t in unit.get('tech_attacks', ()))
    bled = [t for t in targets if t.get('bleeding', 0) >= T.CASHOUT_MIN]
    return max(bled, key=lambda t: (t['bleeding'], -t['health'])) if ready and bled else None


def is_backline(e):
    """An enemy fighting from the back: a ranged attacker, or one whose
    main Action isn't an attack (a healer, a hexer)."""
    return e.get('kind', 'attack') != 'attack' or bool(e.get('attack_range'))


def target_hold_the_line(unit, targets):
    """Hold the Line ("focuses on most aggressive characters"; modeled
    2026-11-05): the PC who has dealt the enemy side the most damage this
    fight, the closest on a tie or before anyone has. Only whom it attacks;
    it moves and attacks as any enemy does."""
    if 'pos' not in unit:
        return max(targets, key=lambda c: c.get('_aggro', 0))
    return min(targets, key=lambda c: (-c.get('_aggro', 0), movement.distance(unit['pos'], c['pos'])))


def target_vanguard(unit, targets):
    """Vanguard ("focuses on characters attacking the backline"; modeled
    2026-11-05): the PC who has dealt the most damage to the enemy side's
    back line this fight (its ranged attackers, healers and hexers), the
    closest on a tie or before anyone has."""
    if 'pos' not in unit:
        return max(targets, key=lambda c: c.get('_aggro_back', 0))
    return min(targets, key=lambda c: (-c.get('_aggro_back', 0), movement.distance(unit['pos'], c['pos'])))


TARGETING = {
    'Hold the Line': target_hold_the_line,
    'Vanguard': target_vanguard,
    'Assassin': target_lowest_health,
    'Straggler Hunter': target_straggler,
    'Kite Hunter': target_kiter,
}


def select_target(unit, targets, movement_on, allies=None):
    """Dispatches on unit.get('battle_tactic') (sample_enemies.csv's own
    BattleTactic column for enemies, sample_pcs.csv's Battle Tactic
    column for the rare PC that wants one, e.g. Hanforth's 'Straggler
    Hunter') - a unit with none set falls through to `allies`'s own
    default (target_focus_wounded, the base party strategy - see its
    own docstring) when `allies` is given (currently only _take_pc_turn
    passes one; enemies keep the older closest/first fallback, since
    the designer's ask was specifically about the party's own
    strategy), otherwise the plain movement-aware default (closest/
    first, used for enemies and any other caller without an `allies`
    list)."""
    if allies is not None and T.FEINT_SETUP and unit.get('opp_def') in ('Parry/Dodge', 'Dodge'):
        # A target an ally set up (FEINT_SETUP): go for it if it's in reach.
        called = [t for t in targets if t.get('called') and _attacks_this_turn(unit, t) > 0]
        if called:
            return max(called, key=lambda t: (t.get('harried', 0), -t['health']))
    fn = TARGETING.get(unit.get('battle_tactic'))
    if fn:
        return fn(unit, targets)
    if allies is not None and T.DEBUFF_ABUSE:
        targets = [t for t in targets if not disabled(t, allies)] or targets
        pick = debuff_target(unit, targets, allies)
        if pick is not None:
            return pick
    if allies is not None:
        cash = cashout_target(unit, targets)
        if cash is not None:
            return cash
        if PARTY_TARGETING == 'threat':
            return target_threat(unit, targets, allies)
        if PARTY_TARGETING == 'table':
            return target_table(unit, targets, allies)
        if PARTY_TARGETING == 'closest':
            return target_closest(unit, targets)
        return target_focus_wounded(unit, targets, allies)
    return (target_closest if movement_on else target_first)(unit, targets)


# ---- Movement: how does a unit move toward/away from its target? ----
# Signature: (unit, target, reach) -> None, mutates unit['pos'] in place.
# `reach` is the unit's own effective_range (combat_sim.effective_range).
# Each call here is exactly one MOVE_AP_COST-worth of movement (one move
# action - up to `speed` meters) - combat_sim.spend_movement_ap is what
# decides how many of these a unit's turn actually gets to spend.

def necrotic_cut(unit, heal):
    """glossary.md, Necrotic: "If you would heal any Health, instead for
    each stack of Necrotic you have you reduce that amount by 1 and
    remove a stack of Necrotic." Returns what's left of the heal."""
    n = min(heal, unit.get('necrotic', 0))
    if n > 0:
        unit['necrotic'] -= n
        unit['necrotic_heal_blocked'] = unit.get('necrotic_heal_blocked', 0) + n
    return heal - n


def crip(u):
    """Crippled's penalty to `u`'s attacks (tunables.CRIPPLED_RULE); 99
    when the rule says it can't attack at all."""
    n, rule = u.get('crippled', 0), T.CRIPPLED_RULE
    if rule in ('disable3', 'disable5') and n >= int(rule[-1]):
        return 99
    return 2 * n if rule == 'x2' else 0 if rule in ('badluck', 'badluck_spend') else n


def crip_bad_luck(u):
    n, rule = u.get('crippled', 0), T.CRIPPLED_RULE
    return int(n >= 3 if rule == 'badluck3' else n > 0 and rule in ('badluck', 'badluck_plus', 'badluck_spend'))


def _def_stacks(u, opp_def):
    """The stacks that weaken `u` against an attack on `opp_def`, and the
    rule for them: Harried for Parry and Dodge, Vulnerable for the rest."""
    if opp_def in ('Parry/Dodge', 'Dodge', 'Parry'):
        n = u.get('harried', 0)
        if 'Omniguard' in u.get('abilities', ()):
            n = 0  # "Ignore all Harried."
        if 'Indomitable Phalanx' in u.get('passives', ()):
            n = max(0, n - 2)  # T132: "Ignore up to 2 of your stacks of Harried."
        return n, T.HARRIED_RULE
    return u.get('vulnerable', 0), T.VULNERABLE_RULE


def def_pen(u, opp_def):
    """Harried's or Vulnerable's penalty to the Defense an attack is against."""
    n, rule = _def_stacks(u, opp_def)
    return n if rule == 'base' else 0


def def_luck(u, opp_def):
    """Good Luck an attacker gets from them instead (the luck rules), plus
    Wounded's (T.WOUNDED_GOOD_LUCK)."""
    n, rule = _def_stacks(u, opp_def)
    luck = 0 if rule == 'base' else n if rule == 'goodluck_n' else int(n > 0)
    return luck + (1 if T.WOUNDED_GOOD_LUCK and pc_wounded(u) else 0)


def slow(u):
    """Slowed's penalty to Speed (tunables.SLOWED_RULE)."""
    return u.get('slowed', 0) * (2 if T.SLOWED_RULE == 'x2' else 1)


def slow_dodge(u):
    return u.get('slowed', 0) if T.SLOWED_RULE == 'dodge' else 0


def slow_ap(u):
    return 1 if T.SLOWED_RULE == 'ap' and u.get('slowed', 0) > 0 else 0


def _speed(unit):
    """Speed after Hasted and Slowed (glossary.md: +1 / -1 Speed per stack)
    and Wounded (-2), floored at 0. A grapple (rulebook.md) holds it at 0."""
    g = unit.get('grapple')
    if g is not None and g['health'] > 0 and unit['health'] > 0:
        return 0
    hasted = unit.get('hasted', 0) if T.HASTED_RULE == 'base' else 0
    return max(0, unit['speed'] + hasted - slow(unit) - (T.WOUNDED_SPEED if pc_wounded(unit) else 0))


def move_approach(unit, target, reach):
    """Close the distance, stopping `reach` meters short rather than
    walking on top of the target - the default for every Battle Tactic
    without its own entry in MOVEMENT_TACTICS."""
    unit['pos'] = movement.move_toward(unit['pos'], target['pos'], _speed(unit), stop_at=reach)


def move_kite(unit, target, reach):
    """Retreat along the straight line away from `target` (per the
    designer: 'the most direct path away') - no check for whether
    retreating is actually necessary this round, and `reach` is unused:
    a Kiting unit with real range can still retreat *and* attack the
    same round if its range covers the new distance, decided afterward
    by the same range check every unit gets. Kiting always spends
    exactly 1 move action (see combat_sim.spend_movement_ap) rather than
    however many AP allows - "keeps max range" is a positioning
    preference, not "flee as far as possible every turn."""
    unit['pos'] = movement.move_away(unit['pos'], target['pos'], _speed(unit))


MOVEMENT_TACTICS = {
    'Kiting': move_kite,
}


def move_unit(unit, target, reach):
    fn = MOVEMENT_TACTICS.get(unit.get('battle_tactic'), move_approach)
    fn(unit, target, reach)


# ---- Fighting Style: an enemy's own action economy ----
# ENEMY_ENCOUNTER_DESIGN.md's own table (ENEMY_ENCOUNTER_DESIGN.md,
# "Battle Tactics and Fighting Style"):
#
#   Flurry      - Attacks/supports twice if possible
#   Guarded     - Attacks/supports once; if it didn't move, attacks
#                 against its Dodge/Parry have Bad Luck this turn
#   Aimed Shot  - Only attacks once, but it has Good Luck
#   Skirmisher  - Only attacks once, but can move up to 3 times
#
# "Only one of the four Fighting Styles (Flurry) is a literal
# double-attack - the other three are deliberately built as
# *alternatives* to a flat double-attack" - mechanically, that means
# Flurry is simply *uncapped* (spends AP on attacks same as anything
# with no Fighting Style at all - a PC, which always behaves this way,
# per the designer's own "bread and butter" framing: move into range,
# attack, attack again if the AP's there) while the other three
# deliberately give up a 2nd attack even when AP would otherwise allow
# one, in exchange for their own compensating bonus. Since AP_PER_TURN
# is 4 and ATTACK_AP_COST is 2, 2 attacks is the hard ceiling regardless
# - "uncapped" and "capped at 2" are the same thing in practice.
ATTACK_CAP = {
    'Guarded': 1,
    'Aimed Shot': 1,
    'Skirmisher': 1,
    # A support's or healer's one action (2026-11-09, tunables.V3_FIGHTING_STYLE).
    'Single': 1,
    # Flurry, and no Fighting Style at all (every PC) -> absent -> uncapped.
}


def attack_cap(unit):
    """None (uncapped, i.e. "however many 2-AP attacks the turn's AP
    allows" - at most 2) unless this unit's Fighting Style deliberately
    gives up its 2nd attack for something else."""
    return ATTACK_CAP.get(unit.get('fighting_style'))


# Movement itself has no separate cap of its own - every unit spends
# "as many action points as required" closing distance (the designer's
# own framing), then whatever's left goes to attacks; a unit that needs
# its whole turn's worth of AP just to close the gap simply doesn't get
# to attack that round (see combat_sim.spend_movement_ap). Skirmisher's
# own "can move up to 3 times" isn't separately encoded as a result -
# nothing here artificially caps any unit's movement below what its AP
# already allows, so Skirmisher doesn't need a higher cap than anyone
# else; its real distinguishing rule is attack_cap above (1, same as
# Guarded/Aimed Shot). Worth revisiting if Skirmisher ever needs a
# sharper mechanical distinction - it isn't used by any current
# sample_enemies.csv row.


def guarded_bonus_active(unit):
    """Whether `unit` is currently benefiting from Guarded's stand-still
    bonus - set at the end of its own last turn (combat_sim.run_fight)
    if its Fighting Style is Guarded and it made zero move actions that
    turn, and checked here by whoever's attacking it now. Persists from
    one of the unit's turns to the opposing side's very next turn (the
    two sides alternate within a round, so this is a one-step-lagged
    "held its ground" bonus, not an instant same-turn one) - see
    combat_sim.py's own note on the exact timing."""
    return bool(unit.get('guarded_active'))


def defense_has_bad_luck(target, opp_def):
    """Guarded's bonus specifically covers "attacks against its
    Dodge/Parry" - a weapon-style opposed Defense, not a Bodily/Mental
    spell attack (Vulnerable's own -1 stacks already carve out that same
    Dodge/Parry-vs-Bodily/Mental split - see combat_sim.pc_defense_for).
    """
    return guarded_bonus_active(target) and opp_def in ('Parry/Dodge', 'Dodge')


# ---- PC strategies: does this PC spend part of its turn on something
# other than attacking? Signature: (pc, party, log) -> AP spent (0 if
# the PC did nothing special and should just proceed to move+attack
# with its full turn). `log` is a one-argument callable (or None) for a
# strategy to report what it did - see combat_sim.py's `_log`/`trace`
# for the event shape a strategy is expected to pass it. AP spent here
# comes out of the same AP_PER_TURN budget as everything else in the
# turn - a strategy that spends less than the full 4 leaves the rest
# for the unit's normal move-then-attack behavior afterward.

def strategy_support_healer(pc, party, log):
    """A hard-capped resource, not a per-round coin flip: `heal_uses_left`
    (party.py's Support paragraph, starts at hand_size // 4) is spent
    only once a living ally drops to half their max Health or below
    (standing in for Wounded, since this sim has no Shallow/Deep Health
    split) - "if necessary, ESPECIALLY if wounded" (the designer's own
    framing) becomes the whole rule once uses are this scarce. Each use
    approximates one casting of T105 Healing Magic - its own
    techniques.csv row costs 1 AP (T.HEALING_MAGIC_AP_COST) regardless
    of the Spell's own Level, leaving 3 AP for this PC to still move and
    attack the same turn - "use its full action pool," per the
    designer, applies to a healer too, not just straight attackers.
    Heals 1 Shallow Health, + `pc['heal_cards']` more (T105's own Cost
    is "Discard [Level] cards," so a Level 2 Healing Magic discards 2 -
    each assumed a Heart, same guaranteed-favorable-discard
    simplification every other Card Technique makes, via
    cards.chosen_matches), + `pc['heal_bonus']` flat (any Vitality-style
    healing-boost feature's own point total, summed once in party.py
    rather than re-parsed here). Both default to 1/0 (party.py's own
    Weapon/Heal paragraph) - a Level-1-with-no-features build like the
    original Beornhard's still heals exactly 1 + 1 + 0 = 2, unchanged.
    No attack roll - Healing Magic isn't opposed. The target must be
    within `pc['heal_range']` if that's set (party.py's own Heal Range
    paragraph - blank/None means no check at all, the original "adjacent
    ally, assumed reachable" behavior); only enforced when both units
    have a `pos` (movement=True), since there's nothing to check under
    the static default. Returns 0 (spent nothing, proceed to a normal
    turn) if there's no use left or nobody in range is wounded enough to
    spend one on."""
    k = pc.get('heal_cards', 1)
    if (not cards.can_spend(pc, k)) if T.CARDS else pc.get('heal_uses_left', 0) <= 0:
        return 0
    # tunables.HEALING_MAGIC_ENCOUNTER: one use per copy a fight.
    import encounter
    if T.HEALING_MAGIC_ENCOUNTER and encounter.left(pc, 'Healing Magic') <= 0:
        return 0
    wounded = [p for p in party if needs_healing(p)
               # rulebook.md: a Downed character can be healed back up (the
               # first point restores a Deep) - a table's healer does that
               # first (2026-11-09).
               or (p is not pc and p['health'] <= 0 and 'shallow_max' in p)]
    heal_range = pc.get('heal_range')
    if heal_range is not None and 'pos' in pc:
        wounded = [p for p in wounded if 'pos' in p and movement.distance(pc['pos'], p['pos']) <= heal_range]
    if not wounded:
        return 0
    target = min(wounded, key=lambda p: p['health'])
    feats = pc.get('heal_features') or {}
    # Healing Pact: "The Spell may target an additional target" - the next
    # most hurt in reach.
    targets = [target] + (sorted((p for p in wounded if p is not target), key=lambda p: p['health'])[:1]
                          if feats.get('Healing Pact') else [])
    if T.CARDS:
        # Real cards: the cheapest Hearts in hand first, then the
        # cheapest of the rest.
        hearts = 0
        for _ in range(k):
            c = cards.lowest(pc['hand'], prefer_suit=cards.HEARTS)
            hearts += cards.suit(c) == cards.HEARTS
            cards.spend(pc, c)
    else:
        hearts = sum(1 for _ in range(k) if cards.chosen_matches('Hearts'))
        pc['heal_uses_left'] -= 1
    for target in targets:
        _heal_one(pc, target, 1 + hearts + pc.get('heal_bonus', 0), feats, log)
    if T.HEALING_MAGIC_ENCOUNTER:
        encounter.spend(pc, 'Healing Magic')
    return T.HEALING_MAGIC_AP_COST


def _heal_one(pc, target, amount, feats, log):
    """One target of Healing Magic, with the Spell's Features (2026-10-25):
    Triage "+2 if that target is Wounded" per copy; Purify takes off 1
    Bleeding and 1 stack of each Poison effect; Rejuvenate heals 1 at the
    start of each of the target's turns for the amount instead (the
    combat_sim hook); Guardian Angel X stops the next Down at X Health."""
    if feats.get('Triage') and pc_wounded(target):
        amount += 2 * feats['Triage']
    # Field Medic (T189, Style): "When you heal a Wounded creature, it heals
    # 1 extra Health."
    if 'Field Medic' in pc.get('passives', ()) and pc_wounded(target):
        amount += 1
    if feats.get('Purify'):
        for key in ['bleeding'] + sorted(target.get('poisons', ())):
            if target.get(key, 0) > 0:
                target[key] -= 1
    if feats.get('Guardian Angel') and not target.get('guardian_angel'):
        target['guardian_angel'] = feats['Guardian Angel']
    if feats.get('Rejuvenate'):
        target['regen'] = target.get('regen', 0) + amount
        if log:
            log(unit=pc['name'], action='heal', target=target['name'], amount=0, target_hp_after=target['health'],
                via='Healing Magic (Rejuvenate)')
        return
    heal = necrotic_cut(target, amount)
    before = target['health']
    target['health'] = min(target['max_health'], target['health'] + heal)
    # Lifeward (T190, Style): "it also gains Protected equal to the Health
    # it healed."
    if 'Lifeward' in pc.get('passives', ()) and target['health'] > before:
        import combat_sim  # a Fleeting gain; imported here, combat_sim imports this module
        combat_sim._gain(target, 'protected', target['health'] - before)
    if log:
        log(unit=pc['name'], action='heal', target=target['name'],
            amount=target['health'] - before, target_hp_after=target['health'], via='Healing Magic')


PC_STRATEGIES = {
    'support_healer': strategy_support_healer,
}


def resolve_pc_strategy(pc, party, log=None):
    """Every PC attacks normally by default ('attacker', or no strategy
    set at all) - only a PC with a registered strategy (a support
    healer, say) gets dispatched here at all. Returns the AP that
    strategy spent (0 if it did nothing, e.g. no uses left or nothing to
    do) - the caller spends whatever's left of the turn's AP as normal
    (move, then attack)."""
    fn = PC_STRATEGIES.get(pc.get('strategy'))
    return fn(pc, party, log) if fn else 0


# ---- Card Techniques: a PC technique whose own cost is "discard a
# card," not AP (techniques.csv's own Action/Cost columns - Second Wind,
# Perfect Strike and Warmage's Reserves are each literally "0 AP",
# Bottomless Bottles' Cost is card-based too, though its own Action is a
# pre-combat 10-minute crafting step - see party.py's Card Techniques
# paragraph for the shared budget these all draw from
# (`card_uses_left`), computed once from hand_size the same "quick
# check, not real hand/suit tracking" way heal_uses_left already is.
# These three don't share one call signature the way TARGETING/
# MOVEMENT_TACTICS/PC_STRATEGIES above do - each hooks into a genuinely
# different point in a PC's turn (a free self-heal before attacking, a
# swapped-in attack profile inside the attack loop, a one-time luck bonus
# on a specific attack roll) - so each gets its own function, called by
# name from party.py's `card_techniques` list rather than forced through
# a single dispatch table that doesn't fit all three shapes. combat_sim.
# run_fight's Party's-turn block is what actually calls these.

def try_second_wind(pc, log=None):
    """Second Wind (T012, 0 AP, Cost 'Discard a card'): self-heal 2
    Shallow Health (1 base, +1 since the discarded card is assumed a
    Heart - same guaranteed-favorable-discard simplification
    strategy_support_healer already makes) when Wounded (health at or
    below half max, same proxy used everywhere else in this sim) and a
    card_uses_left charge remains. Entirely free of AP - Second Wind's
    own Action cost is 0 - so it never competes with this PC's own
    attack(s) the same turn; combat_sim.run_fight calls this once per PC
    turn, before movement/attacks, regardless of `ap`."""
    if 'Second Wind' not in pc.get('card_techniques', ()):
        return False
    if (not cards.can_spend(pc)) if T.CARDS else pc.get('card_uses_left', 0) <= 0:
        return False
    if not needs_healing(pc):
        return False
    if T.CARDS:
        # Real cards: a Heart if there's one in hand (2 Health), else the
        # cheapest card (1).
        c = cards.lowest(pc['hand'], prefer_suit=cards.HEARTS)
        cards.spend(pc, c)
        heal = min(2 if cards.suit(c) == cards.HEARTS else 1, pc['max_health'] - pc['health'])
    else:
        pc['card_uses_left'] -= 1
        heal = min(2, pc['max_health'] - pc['health'])
    heal = necrotic_cut(pc, heal)
    pc['health'] += heal
    if log:
        log(unit=pc['name'], action='heal', target=pc['name'], amount=heal, target_hp_after=pc['health'], via='Second Wind')
    return True


def perfect_strike_bonus(pc):
    """Perfect Strike (T078, 0 AP - Interrupt 'you declare a weapon
    attack', Cost 'Discard a card'): +2 Good Luck (1 base, +1 for
    choosing 'Good Luck a second time' over the suit-pool option this
    sim doesn't model) on any weapon attack, at will - T078's own
    Effects text has no Gambling requirement at all; earlier framing
    ('an attack where she needs to Gamble') was just one example of
    when a player would actually spend it, not a hard restriction, so
    this now applies to the first attack(s) a charge allows regardless.
    Called from inside combat_sim's attack loop; consumes a
    card_uses_left charge each time it fires, so it self-rations to
    however many charges this PC's hand_size // 3 budget allows."""
    if 'Perfect Strike' not in pc.get('card_techniques', ()):
        return 0
    if pc.get('card_uses_left', 0) <= 0:
        return 0
    pc['card_uses_left'] -= 1
    return 2


def sift_bonus(pc):
    """Hand of Chaos (T131, Passive: 'Whenever you make an attack, Sift 1
    card and add its suit to the pool') - the designer's own explicit
    simplification, since this sim has no real suit-pool/Extra-Success
    tracking (see combat_sim.py's module docstring): approximated as a
    flat 1-in-4 chance of +1 damage on a hit, standing in for 'the
    sifted card happens to match this attack's own governing suit.'
    Always-on (no AP/card cost, unlike the Card Techniques above), so
    this is checked on every attack a PC with 'Hand of Chaos' in
    `pc['passives']` lands, not gated by any budget."""
    return 'Hand of Chaos' in pc.get('passives', ()) and random.random() < 0.25


def bottomless_bottles_choice(pc, target=None):
    """Bottomless Bottles (T053): the 10-minute crafting Action that
    actually creates the items happens before the fight (not AP-costed
    here at all) - what this models is spending one of THIS PC's own
    2-AP attack actions on a created item (Bottled Fire, I030 - only
    Jackal has this technique right now, and only makes this one item
    with it, not Healing Potion too) instead of their normal weapon
    attack. Gated by `bottled_fire_uses_left`, a dedicated counter
    (party.py's own Bottomless Bottles paragraph works out the actual
    number from Bottled Fire's real Gold cost - a separate, more
    involved derivation than the flat hand_size // 3 the other three
    Card Techniques share, so it gets its own budget rather than
    overloading card_uses_left). Returns None (fall through to a normal
    weapon attack) if this PC doesn't have the technique or has no
    charge left; otherwise an alternate attack profile (skill_total/
    damage/dmg_type/opp_def/via) the caller temporarily overlays onto
    the PC for that one attack."""
    if 'Bottomless Bottles' not in pc.get('card_techniques', ()):
        return None
    if pc.get('bottled_fire_uses_left', 0) <= 0:
        return None
    prof = pc['bottled_fire_profile']
    # An Acidic Flask isn't wasted on a target that's already bleeding a
    # full flask's worth.
    if prof.get('effect') and target is not None and target.get(prof['effect'][0], 0) >= prof['effect'][1]:
        return None
    pc['bottled_fire_uses_left'] -= 1
    return {'via': prof.get('item', 'Bottled Fire'), **prof}
