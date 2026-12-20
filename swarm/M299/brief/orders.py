"""M299 brief: which jets enter X162's particular rows Q2, C32, Q3 (raw(top=4, plateau=False)),
and the coefficients of the top jets. Used to count the order of the rigid-ellipse ODE system."""
import sys, time
sys.path.insert(0, "swarm/X162")
import cartesian as C
t = time.time()
r = C.raw(top=4, plateau=False)
print(f"rows built in {time.time()-t:.1f} s")
names = C.names
for s in ("Q2", "C32", "Q3"):
    f = r[s]
    deg = dict(zip(names, f.degrees()))
    used = [v for v in names if deg[v] > 0]
    tops = {L: max([int(v[1:]) for v in used if v[0] == L and v[1:].isdigit()], default=-1) for L in "PT"}
    print(s, "terms", len(f.to_dict()), "| top P", tops["P"], "top T", tops["T"])
    print("   variables:", " ".join(used))
    for L in "PT":
        top = f"{L}{tops[L]}"
        i = names.index(top)
        # coefficient of the top jet (degree in it)
        print(f"   degree in {top}: {deg[top]}")
        cf = f.coefficient if hasattr(f, 'coefficient') else None
    # coefficient of top jets as polynomials
    gP, gT = C.g[f"P{tops['P']}"], C.g[f"T{tops['T']}"]
    d = f.to_dict()
    coP = {m: c for m, c in d.items() if m[names.index(f'P{tops["P"]}')] == 1}
    coT = {m: c for m, c in d.items() if m[names.index(f'T{tops["T"]}')] == 1}
    def show(co, skip):
        out = []
        for m, c in co.items():
            mon = "*".join(f"{names[i]}^{e}" if e > 1 else names[i] for i, e in enumerate(m) if e and names[i] != skip)
            out.append(f"{c}*{mon or '1'}")
        return " + ".join(out[:12]) + (" ..." if len(out) > 12 else "")
    print(f"   coeff of P{tops['P']}:", show(coP, f"P{tops['P']}"))
    print(f"   coeff of T{tops['T']}:", show(coT, f"T{tops['T']}"))
