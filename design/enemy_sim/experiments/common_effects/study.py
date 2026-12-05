"""What each Common Effect is worth under the switched rules (2026-12-05).

Per the designer: a broad look, not a precise one. Every effect at
several stack counts, delivered three ways (on the carrier's first hit,
aimed at the biggest enemy with no roll, or on every hit / every turn),
carried by every sample character, against five kinds of fight at
Levels 1 and 3: the eight standard mixes, a horde of minions, two
Elites, a solo Warlord (or an Ogre with minions), and Fire casters. The
spread is the point: a realistic low, the average and a high for each.

Same method as tools/effect_check.py (whose pairing, ladder and pool
this borrows): one PC carries the test, paired seeds against the party
without it, enemy Health set per party and set so the party wins most
fights (MULTS), Health left turned into THE TABEL's
Value by a +2 Health ladder, measured separately in each set. Yardsticks
in the same runs: Good Luck on the carrier's first attack (THE TABEL
2.4), Bad Luck on an enemy's next attack (2.2), +1 Accuracy, +1 Damage,
+1 Parry/Dodge and Autoswing (5.5).

Parties: A (Hilde, Browndog, Carrick, Sable), S (Enith, Felix, Jackal,
Hanforth), U (Browndog, Ashleigh, Sable, Beornhard), and AV, party A
with every weapon attack against Vital, for Vulnerable. Fire Weakness
only pays where someone deals Fire: Beornhard, and at Level 3 Hilde's
and Browndog's weapons.

    python3 experiments/common_effects/study.py -n 200 -o results/common_effects_1205/study
    python3 experiments/common_effects/study.py --read results/common_effects_1205/study
    python3 experiments/common_effects/study.py --luck "crippled 1, first hit" "harried 4, first hit"
    python3 experiments/common_effects/study.py --luck "hasted 1, first turn" --who Hilde,Browndog,Felix,Enith
    python3 experiments/common_effects/study.py --also results/common_effects_1205/study_av -p AV --luck "vulnerable 1, first hit"

Each (Level, party) block writes its own CSV and is skipped once it
exists, so a restart picks up where it stopped."""
import argparse
import csv
import os
import statistics as st
import sys
import _paths  # noqa: F401
import combat_sim as cs, sample_enemies as se
import effect_check as ec

LEVEL = [1]
MULT = 1.0  # a label only; each mix gets its own from MULTS (MIX_MULT)
MIX_MULT = []
# Enemy Health multiplier per (Level, party, set): about the toughest
# setting where the party still wins 80% or more (study's set_difficulty
# runs, 60 fights a mix at x1, x1.25, x1.75). Party S is much the weakest.
# AV has its own (below): it attacks Vital, and loses more.
_M = lambda std, horde, elites, boss, fire: dict(standard=std, horde=horde, elites=elites, boss=boss, fire=fire)
MULTS = {(1, "A"): _M(1.75, 1.25, 1.75, 1.5, 1.75), (1, "S"): _M(1.0, 1.0, 1.0, 0.8, 1.25),
         (1, "U"): _M(1.5, 1.0, 1.5, 1.25, 1.75), (3, "A"): _M(1.75, 1.5, 1.75, 1.75, 1.75),
         (3, "S"): _M(1.0, 1.0, 1.0, 0.8, 1.25), (3, "U"): _M(1.75, 1.5, 1.75, 1.75, 1.75),
         # AV hits Vital instead of Dodge/Parry and lost 36-76% of the elite and boss fights at
         # A's settings, too many for the ladder (the first run, results/.../study); its own:
         (1, "AV"): _M(1.25, 1.25, 1.0, 1.0, 1.75), (3, "AV"): _M(1.75, 1.5, 1.0, 1.0, 1.75)}

PARTIES = {
    1: {"A": ["Hilde", "Browndog", "Carrick", "Sable"], "S": ["Enith", "Felix", "Jackal", "Hanforth"],
        "U": ["Browndog", "Ashleigh", "Sable", "Beornhard"]},
    3: {"A": ["Hilde (L3)", "Browndog (L3)", "Carrick (L3)", "Sable (L3, proposed)"],
        "S": ["Enith (L3, proposed)", "Felix (L3, proposed)", "Jackal (L3)", "Hanforth (L3)"],
        "U": ["Browndog (L3)", "Ashleigh (L3, proposed)", "Sable (L3, proposed)", "Beornhard (L3)"]},
}
for L in PARTIES:
    PARTIES[L]["AV"] = PARTIES[L]["A"]


def sets(L):
    """(set, [(mix, enemies)]), every mix 4 Slots like the standard ones."""
    f = lambda *names: [f"{n}@{L}" for n in names]
    return [("standard", [(m, se.ENCOUNTERS[L][m]) for m in se.CURRENT_MIXES]),
            ("horde", [("Horde 1", f(*["Goblin Cutthroat"] * 4, *["Shieldbearer"] * 2, *["Hunting Hound"] * 2)),
                       ("Horde 2", f(*["Goblin Cutthroat"] * 6, *["Hunting Hound"] * 2))]),
            ("elites", [("Elites 1", f("Gravel Ogre", "Gravel Ogre")), ("Elites 2", f("Coven Matriarch", "Gravel Ogre"))]),
            ("boss", [("Warlord", f("Brute Warlord")), ("Ogre and minions", f("Gravel Ogre", *["Goblin Cutthroat"] * 4))]),
            ("fire", [("Fire 1", f("Ember Caster", "Cinder Adept", "Blast Mage", "Hedge Knight")),
                      ("Fire 2", f("Cinder Adept", "Cinder Adept", "Ember Caster", "Thornhide Brute"))])]


def variants(pname):
    """(label, effect, spec) for every test."""
    t = lambda eff, n, mode: f"Test:{eff}:{n}:{mode}"
    yard = [("goodluck 1, first attack", "goodluck", t("goodluck", 1, "first")),
            ("badluck 1, first hit", "badluck", t("badluck", 1, "first")),
            ("Accuracy +1", "stat", {"skill_total": 1}), ("Damage +1", "stat", {"damage": 1}),
            ("Parry/Dodge +1", "stat", {"parry": 1, "dodge": 1}), ("Autoswing", "stat", {"bonus_attack_control": True})]
    out = []

    def debuff(eff, stacks, aim=(1, 4), every=True):
        out.extend((f"{eff} {n}, first hit", eff, t(eff, n, "first")) for n in stacks)
        if every:
            out.append((f"{eff} 1, every hit", eff, t(eff, 1, "hit")))
        out.extend((f"{eff} {n} on the boss, first turn", "aim_" + eff, t("aim_" + eff, n, "first")) for n in aim)
    if pname == "AV":
        debuff("vulnerable", (1, 2, 3, 4, 6))
        return out + yard
    for eff in ("crippled", "slowed", "harried", "vulnerable"):
        debuff(eff, (1, 2, 3, 4, 6))
    for eff in ("taunt", "fright"):
        debuff(eff, (1, 4), every=False)
    debuff("bleeding", (1, 4), aim=())
    debuff("necrotic", (1, 4), aim=(), every=False)
    debuff("weak_fire", (1, 4))
    out.append(("badluck 1, every hit", "badluck", t("badluck", 1, "hit")))
    out.append(("badluck 1 on the boss, first turn", "aim_badluck", t("aim_badluck", 1, "first")))
    for eff, stacks in (("hasted", (1, 2, 4, 6)), ("protected", (1, 4)), ("ward_fire", (1, 4))):
        out.extend((f"{eff} {n}, first turn", eff, t(eff, n, "first")) for n in stacks)
        out.append((f"{eff} 1, every turn", eff, t(eff, 1, "turn")))
    out.append(("goodluck 1, every turn", "goodluck", t("goodluck", 1, "turn")))
    return out + yard


def job(args):
    """effect_check.job at this block's Level."""
    cell, mi, k0, k1 = args
    pname, carrier, label, mult, spec, health_all = cell
    cs.make_party = ec.make(pname, carrier, spec, health_all)  # AV: attacks against Vital
    mix = ec.MIXES[mi][1]
    scores = []
    counts = dict.fromkeys(ec.COUNT_KEYS + ("losses",), 0.0)
    for k in range(k0, k1):
        r = cs.run_fight(LEVEL[0], LEVEL[0], movement=True, enemies=ec.build_mix(mix, MIX_MULT[mi]), seed=100_000 * mi + k)
        won = r["winner"] == "party"
        scores.append(float(sum(max(0, p["health"]) for p in ec._LAST[0])) if won else 0.0)
        counts["losses"] += not won
        for key in ec.COUNT_KEYS:
            counts[key] += float(r.get(key, 0))
    return (cell[:4], mi, k0), scores, counts


def block(L, pname, n, out):
    path = f"{out}/L{L}_{pname}.csv"
    if os.path.exists(path):
        print(f"{path} exists, skipped", file=sys.stderr)
        return
    LEVEL[0] = L
    ss = sets(L)
    ec.MIXES[:] = [mix for _, mixes in ss for mix in mixes]  # the Pool's workers fork after this
    m = MULTS[(L, pname)]
    MIX_MULT[:] = [m[sname] for sname, mixes in ss for _ in mixes]
    ec.PARTIES.clear()
    ec.PARTIES[pname] = PARTIES[L][pname]
    ec.job = job
    names, vl = PARTIES[L][pname], variants(pname)
    cells = [(pname, None, "base", MULT, None, 0), (pname, None, "ladder", MULT, None, 2)]
    cells += [(pname, c, label, MULT, spec, 0) for label, eff, spec in vl for c in names]
    print(f"Level {L} party {pname}: {len(cells)} cells x {len(ec.MIXES)} mixes x {n}", file=sys.stderr, flush=True)
    res = ec.run(cells, n)
    base, ladder = (pname, None, "base", MULT), (pname, None, "ladder", MULT)
    rows, i = [], 0
    for sname, mixes in ss:
        idx = list(range(i, i + len(mixes)))
        i += len(mixes)
        bpf = ec.per_fight(res, base, idx)
        _, _, per_pc = ec.value(res, base, ladder, base, idx)
        for label, eff, spec in vl:
            for c in names:
                key = (pname, c, label, MULT)
                v, s, _ = ec.value(res, base, ladder, key, idx)
                pf = ec.per_fight(res, key, idx)
                ap = ec.applications(eff, spec, pf) if eff != "stat" else None
                rows.append(dict(level=L, party=pname, set=sname, mult=m[sname], test=label, effect=eff, carrier=c,
                                 value=round(v, 3), se=round(s, 3), applied=None if ap is None else round(ap, 3),
                                 per_pc=round(per_pc, 3), base_rounds=round(bpf["rounds"], 2),
                                 base_losses=round(bpf["losses"], 3)))
    tmp = path + ".tmp"
    with open(tmp, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)
    print(f"wrote {path}", file=sys.stderr, flush=True)


def read(out):
    """Per application, per set: mean over carriers, the lowest and highest
    carrier; then every set side by side."""
    rows = [r for fn in sorted(os.listdir(out)) if fn.endswith(".csv") for r in csv.DictReader(open(f"{out}/{fn}"))]
    from collections import defaultdict
    g = defaultdict(list)
    for r in rows:
        g[(r["level"], r["party"], r["test"], r["set"])].append(r)

    def per_app(r):
        a = r["applied"]
        if a in ("", None):
            return float(r["value"])
        return float(r["value"]) / float(a) if float(a) > 0.05 else None
    tests = list(dict.fromkeys(r["test"] for r in rows))
    for L in sorted({r["level"] for r in rows}):
        for p in sorted({r["party"] for r in rows if r["level"] == L}):
            print(f"\n## Level {L}, party {p} (per application; stats per fight)\n")
            sn = list(dict.fromkeys(r["set"] for r in rows if r["level"] == L and r["party"] == p))
            print("| Test | " + " | ".join(sn) + " |\n|---|" + "---|" * len(sn))
            for t in tests:
                cellz = []
                for s_ in sn:
                    rs = g.get((L, p, t, s_))
                    if not rs:
                        cellz.append("")
                        continue
                    vals = [(per_app(r), r["carrier"].split(" ")[0]) for r in rs]
                    vals = [v for v in vals if v[0] is not None]
                    if not vals:
                        cellz.append("n/a")
                        continue
                    lo, hi = min(vals), max(vals)
                    cellz.append(f"{st.mean(v for v, _ in vals):.2f} ({lo[0]:.1f} {lo[1]}, {hi[0]:.1f} {hi[1]})")
                if any(cellz):
                    print(f"| {t} | " + " | ".join(cellz) + " |")


OFFENSE = ("harried", "vulnerable", "weak_fire", "bleeding", "necrotic", "hasted", "goodluck", "Accuracy", "Damage",
           "Autoswing")


def luck(folders, parties, tests, who=()):
    """Low / Mid / High Value per application, read against a Luck yardstick from
    the same cells (balance_weights_notes.md, "The broad study"): the test over
    Good Luck on the carrier's first attack (x2.4) for the party's offense, or over
    Bad Luck on the enemy's next flip (x2.2, the aimed one for aimed tests).
    Mid is the standard mixes, High the better of Elites and boss, Low the worst
    set (the horde read against its party's standard yardstick). Cells the base
    party lost over 20% of are left out. `parties` takes "A" or "3A"; `who`
    keeps only those carriers."""
    from collections import defaultdict
    cell, loss = defaultdict(dict), {}
    for out in folders:
        for fn in sorted(os.listdir(out)):
            for r in csv.DictReader(open(f"{out}/{fn}")) if fn.endswith(".csv") else ():
                k = (r["level"], r["party"], r["set"])
                cell[k].setdefault(r["test"], {})[r["carrier"]] = float(r["value"])
                loss[k] = float(r["base_losses"])

    def ratio(t, s):
        off = t.split()[0] in OFFENSE
        y = "goodluck 1, first attack" if off else "badluck 1 on the boss, first turn" if "boss" in t else "badluck 1, first hit"
        e = d = 0
        for (L, p, s_), c in cell.items():
            if s_ != s or loss[(L, p, s_)] > 0.2 or (p not in parties and L + p not in parties):
                continue
            cy = cell.get((L, p, "standard"), {}) if s == "horde" else c
            vals = [v for w, v in c.get(t, {}).items() if not who or w.split(" (")[0] in who]
            if vals and y in cy:
                e, d = e + st.mean(vals), d + st.mean(cy[y].values())
        return e / d * (2.4 if off else 2.2) if d > 0.5 else None

    f = lambda v: "-" if v is None else f"{v:.1f}"
    print("| Test | Low | Mid | High | horde / elites / boss / fire |\n|---|---|---|---|---|")
    for t in tests:
        v = {s: ratio(t, s) for s in ("standard", "horde", "elites", "boss", "fire")}
        low = min([x for x in v.values() if x is not None], default=None)
        high = max([x for s, x in v.items() if s in ("elites", "boss") and x is not None], default=None)
        print(f"| {t} | {f(low)} | {f(v['standard'])} | {f(high)} | "
              + " / ".join(f(v[s]) for s in ("horde", "elites", "boss", "fire")) + " |")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=200, help="fights per mix")
    ap.add_argument("-o", default="results/common_effects_1205/study")
    ap.add_argument("-L", type=int, action="append", help="Levels (default 1 and 3)")
    ap.add_argument("-p", action="append", help="parties (default A, AV, S, U)")
    ap.add_argument("--read", help="summarize a results folder")
    ap.add_argument("--luck", nargs="+", metavar="TEST", help="low/mid/high Value for these tests (reads -o and every"
                    " folder from --also; -p for parties, --who for carriers)")
    ap.add_argument("--also", action="append", default=[])
    ap.add_argument("--who", default="")
    a = ap.parse_args()
    if a.read:
        sys.exit(read(a.read))
    if a.luck:
        sys.exit(luck([a.o] + a.also, a.p or ["A", "S", "U"], a.luck, [w for w in a.who.split(",") if w]))
    os.makedirs(a.o, exist_ok=True)
    for L in a.L or [1, 3]:
        for p in a.p or ["A", "AV", "S", "U"]:
            block(L, p, a.n, a.o)
