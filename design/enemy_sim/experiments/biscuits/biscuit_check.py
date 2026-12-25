"""Do the sim's fights look like the Biscuits' playtest fights? (2026-12-25)

The four characters the Biscuits built (builds/, Builder exports) against
the four encounters they played, at as-built enemy Health, beside the
sample Level 1 party. Four table fights ended in rounds 3, 2, 3 and 4 with
36 of 38 attacks hitting. Tansy's two Bottled Fires, Reformulate, carried
potions and whatever a GM allows aren't modeled.

    python3 experiments/biscuits/biscuit_check.py [-n 300] [--part 1|2] [-s NAME=VALUE]
"""
import argparse
import ast
import collections
import os
import statistics as st

import _paths  # noqa: F401
import combat_sim as cs, party, sample_enemies as se, tunables as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FIGHTS = {
    "cellar": ["Brute", "Skulking Footpad", "Marsh Archer", "Goblin Cutthroat", "Goblin Cutthroat"],
    "bridge": ["Gravel Ogre", "Ember Caster", "Blast Mage"],
    "shrine": ["Hedge Knight", "Shieldbearer", "Shieldbearer", "Field Medic", "Curse Weaver"],
    "kennels": ["Hunting Hound"] * 4 + ["Glaive Dancer", "Bog Hexer"],
}
ROWS = {
    "Aldric": ("aldric.json", "1H Heavy Melee", "Diver"), "Bramble": ("bramble.json", "1H Light Melee", "Skirmisher"),
    "Tansy": ("tansy.json", "Light Thrown", "Skirmisher"), "Wren Latchkey": ("wren_latchkey.json", "Light Bow", "Back-liner"),
}
DAY = 1  # the table deals each day's full hand; a lone sim fight (--lone) deals fewer
SAMPLE = ["Hilde", "Browndog", "Sable", "Hanforth"]
NO_HARRY = {"replace": [{"id": "T072", "copy": 1, "features": {"Wing Clip": 3, "Calculated": 1}}]}


def rows():
    base = party._rows()
    blank = {k: "" for k in base["Hilde"]}
    for name, (build, weapon, style) in ROWS.items():
        path = os.path.join(HERE, "builds", build)
        base[name] = dict(blank, Name=name, Tier="1", Roster="FALSE", Build=path, Weapon=weapon,
                          **{"Play Style": style, "Unmodeled": "From the Brink of Death" if name == "Bramble" else ""})
    return base


def play(names, n, edits=None):
    """{fight: [(won, rounds, [attack events])]}"""
    rs, out = rows(), {}
    cs.make_party = lambda tier, good_luck=0: [
        party.make_pc(x, i + 1, good_luck, rows=rs, edits=(edits or {}).get(x)) for i, x in enumerate(names)]
    for fi, (fight, foes) in enumerate(FIGHTS.items()):
        out[fight] = []
        for k in range(n):
            tr = []
            r = cs.run_fight(1, 1, movement=True, trace=tr, seed=100_000 * fi + k, day_fight=DAY,
                             enemies=se.build_encounter([f + "@1" for f in foes]))
            out[fight].append((r["winner"] == "party", r["rounds"], tr, r))
    return out


_luck = [0]
_flip, _log = cs._pc_flip, cs._log


def _flip_noting(pc, mod, defense, good, bad, *a, **k):
    _luck[0] = good - bad
    return _flip(pc, mod, defense, good, bad, *a, **k)


def _log_noting(trace, **e):
    if e.get("side") == "party" and e.get("action") == "attack":
        e["luck"] = _luck[0]
    return _log(trace, **e)


cs._pc_flip, cs._log = _flip_noting, _log_noting


_select = cs.tactics.select_target


def _pile_on(unit, targets, movement_on, allies=None):
    """Players' habit at the table: whoever has the most Harried (3 or
    more), if the attacker can reach them this turn."""
    if allies is not None:
        hot = [t for t in targets if t.get("harried", 0) >= 3 and cs.tactics._attacks_this_turn(unit, t) > 0]
        if hot:
            return max(hot, key=lambda t: t["harried"])
    return _select(unit, targets, movement_on, allies)


def pile_on(on=True):
    cs.tactics.select_target = _pile_on if on else _select


def last_one(tr, rounds):
    """The round the enemy side came down to one, when a GM would likely
    have the last one give up (three of the four table fights)."""
    for e in tr:
        if e.get("type") == "positions" and len(e["enemies"]) <= 1:
            return e["round"] - 1
    return rounds


def attacks(res):
    """Per-attack numbers by net Good Luck, to set beside the table's."""
    evs = [e for fs in res.values() for *_, tr, _ in fs for e in tr if e.get("action") == "attack" and e.get("side") == "party"]
    fights = sum(len(fs) for fs in res.values())
    print(f"  attacks a fight {len(evs) / fights:.1f}, hit {100 * st.mean(e['hit'] for e in evs):.0f}%, "
          f"saved by a card {100 * st.mean('turn the miss' in (e.get('cards') or '') for e in evs):.0f}%, "
          f"peak Harried {st.mean(max([e.get('target_harried_after') or 0 for e in tr if e.get('side') == 'party'] or [0]) for fs in res.values() for *_, tr, _ in fs):.1f}")
    for lo, hi in ((-9, 1), (2, 4), (5, 99)):
        every = [e for e in evs if lo <= e["luck"] <= hi]
        g = [e for e in every if e["raw_dmg"]]
        if g:
            print(f"    luck {f'{lo} to {hi}' if lo > 0 and hi < 99 else '5+' if lo > 0 else '1 or less'}: "
                  f"{100 * len(every) / len(evs):.0f}% of attacks, hit {100 * st.mean(e['hit'] for e in every):.0f}%, "
                  f"damage before Resist {st.mean(e['raw_dmg'] for e in g):.1f}, Gambles {st.mean(e.get('gambles') or 0 for e in g):.1f}")
    print("    by attack:", dict(collections.Counter(e["unit"].rstrip("1234") + " " + e["via"] for e in evs).most_common(9)))


def report(label, res):
    print(f"\n{label}")
    for fight, fs in res.items():
        rounds = [r for _, r, _, _ in fs]
        early = sum(r <= 4 for r in rounds) / len(rounds)
        print(f"  {fight:8s} wins {100 * st.mean(w for w, *_ in fs):3.0f}%  rounds {st.mean(rounds):.1f}"
              f"  (over by round 4: {100 * early:.0f}%); "
              f"one enemy left after round {st.mean(last_one(tr, r) for _, r, tr, _ in fs):.1f}")
    attacks(res)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-n", type=int, default=300)
    ap.add_argument("-s", action="append", default=[])
    ap.add_argument("--lone", action="store_true", help="a single fight's smaller hand instead of a day's first")
    ap.add_argument("--part", type=int, choices=(1, 2), help="run half of the comparisons (two at once is quicker)")
    a = ap.parse_args()
    if a.lone:
        DAY = None
    for kv in a.s:
        k, v = kv.split("=", 1)
        setattr(T, k, ast.literal_eval(v))
    if a.part != 2:
        report("Biscuits", play(list(ROWS), a.n))
        report("Biscuits, Wren without Harrying", play(list(ROWS), a.n, {"Wren Latchkey": NO_HARRY}))
        T.HARRIED_RULE = "goodluck"
        report("Biscuits, Harried as one Good Luck however many stacks", play(list(ROWS), a.n))
        T.HARRIED_RULE = "goodluck_n"
    if a.part != 1:
        pile_on()
        report("Biscuits piling on the Harried enemy", play(list(ROWS), a.n))
        pile_on(False)
        choose = cs._choose_gambles
        cs._choose_gambles = lambda pc, target, mod, defense, resist, good: (
            choose(pc, target, mod, defense, resist, good) if good >= 4 else (0, False))
        report("Biscuits, Gambling only with four or more Good Luck", play(list(ROWS), a.n))
        cs._choose_gambles = choose
        report("Sample party", play(SAMPLE, a.n))
