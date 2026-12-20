"""Referee: compare X235 walk records of 20's proof before and after, module indices replaced by names."""
import hashlib, sys, collections
def norm(path):
    mods, recs, kinds = {}, [], collections.Counter()
    for line in open(path):
        f = line.rstrip("\n").split("\t")
        kinds[f[0]] += 1
        if f[0] == "M":
            mods[f[1]] = f[2]
        elif f[0] in ("D", "S", "V"):
            f[2] = mods[f[2]]
            recs.append("\t".join(f))
        elif f[0] in ("P", "END", "R"):
            if f[0] == "P": f[1] = "?"
            recs.append("\t".join(f))
    qs = {v for v in mods.values() if v.startswith('["QS.')}
    return recs, kinds, qs
a, ka, qa = norm(sys.argv[1]); b, kb, qb = norm(sys.argv[2])
print("records", len(a), len(b), "kinds", dict(ka), dict(kb))
print("sha before", hashlib.sha256("\n".join(a).encode()).hexdigest()[:16], "after", hashlib.sha256("\n".join(b).encode()).hexdigest()[:16], "equal", a == b)
print("QS modules imported", len(qa), len(qb), "lost", len(qa - qb), "gained", sorted(qb - qa))
print("lost:", sorted(x.split('"')[1] for x in qa - qb))
reached = collections.Counter(r.split("\t")[2] for r in a if r[0] in "DSV")
print("QS modules owning reached declarations:", sum(1 for m in reached if m.startswith('["QS.')))
bad = [m for m in reached if any(k in m for k in ("TransverseInvEquations", "TransverseInvConditions", "TransverseInvCorrect", "TransverseInvCorrections", "TransverseInvLow\"", "TransverseInvMid", "TransverseInvN\"", "TransverseInvRaw"))]
print("reached declarations in the 9 late or 2 early modules:", bad)
