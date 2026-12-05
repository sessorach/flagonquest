import sys, os
sys.path.insert(0, os.getcwd())
import _paths
import combat_sim as cs, party, effect_check as ec
import study
from multiprocessing import Pool
def one(args):
    L, pname, sname, mult, n = args
    rows = party._rows()
    names = study.PARTIES[L][pname]
    mixes = dict(study.sets(L))[sname]
    cs.make_party = lambda t, good_luck=0: [party.make_pc(nm, i, good_luck, rows=rows) for i, nm in enumerate(names, 1)]
    w = r = 0
    for mi, (m, enc) in enumerate(mixes):
        for k in range(n):
            res = cs.run_fight(L, L, movement=True, enemies=ec.build_mix(enc, mult), seed=100_000 * mi + k)
            w += res["winner"] == "party"; r += res.get("rounds", 0)
    tot = n * len(mixes)
    return (L, pname, sname, mult, round(1 - w / tot, 2), round(r / tot, 1))
jobs = [(L, p, s, m, 60) for L in (1, 3) for p in ("A", "S", "U") for s, _ in study.sets(L) for m in (1.0, 1.25, 1.75)]
with Pool() as pool:
    for x in sorted(pool.map(one, jobs)):
        print(*x)
