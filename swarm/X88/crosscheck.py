"""Separate comparison to the historical exports after X88's derivation.

The proof and its three computational entry points do not import this module.
Compare Laurent polynomials before choosing any position or value of delta.
"""
import sys

from flint import fmpq

from raw import INV, OUTPUT, PROFILE, ROOT, evaluate, face, principal_field, row, section, solve_field


def invariant_jets(ring, table):
    env = ring.env.copy()
    field = {k: evaluate(f,env,ring.one) for k,f in table.items()}
    for k, inv in INV.items():
        field[inv] = ring.normal(-env[inv]**2*field[k])
    derivs = [(ring.names.index(k), val) for k,val in field.items()]

    def D(f):
        return ring.normal(sum((f.derivative(i)*val for i,val in derivs), 0*ring.one))

    for head, vel in (("r","u"), ("s","v")):
        r = env[vel]
        for j in range(2,5):
            r = ring.normal(D(r)+env[vel]*r)
            env[head+str(j)] = r
    return env


def reference_value(terms, env, extra_i, ring):
    # In the real-coefficient calculation use J=-i*cd*eta and multiply
    # ImQQ3 by i. The net power of i is even in each monomial.
    a, t, ti, c, ci, d, di = [env[k] for k in ("a","t","ti","c","ci","d","di")]
    vals = dict(env, K0=ring.one, Kb0=ti, g0=a, gb0=ti*a+env["delta"],
                u0=ring.one, ub0=t, q0=ti*ci, qb0=t*di,
                Q0=t*c, Qb0=ti*d, Q1=t*c*env["u"], Qb1=ti*d*env["v"], J=c*d*env["eta"])
    total = 0*ring.one
    for n,den,mon in terms:
        phase = extra_i
        part = fmpq(n,den)*ring.one
        for k,e in mon:
            if k == "I":
                phase += e
            else:
                part *= vals[k]**e
                if k == "J":
                    phase -= e
        assert phase % 2 == 0
        total += (-part if phase % 4 else part)
    return ring.normal(total)


def main():
    ring, full = solve_field()
    # Imports local to the external comparison; allowed to read the reference.
    sys.path.insert(0, str(ROOT / "swarm/X73"))
    from fiber_rank import principal_part, rt

    top_flow, top_outputs = principal_part(rt.DATA,rt.RES)
    for stage, theirs, ours in (("full",rt.DATA,full), ("state limit",top_flow,principal_field("state"))):
        env = invariant_jets(ring,ours)
        t, c, d = (env[k] for k in ("t","c","d"))
        H = row("L4_H03")[1]
        if stage == "state limit":
            H = face(H,"state")
            for k in PROFILE:
                env[k] = 0*t
        xi = ring.normal(6*evaluate(H,env,ring.one) + env["hFFF"])
        targets = dict(Q2=t*c*env["r2"], Qb2=env["ti"]*d*env["s2"],
                       ImQQ3=c*d*(env["r3"]-env["s3"])/2, Xi=xi)
        for name, value in targets.items():
            previous = reference_value(theirs[name],env,int(name == "ImQQ3"),ring)
            assert not ring.normal(value-previous), (stage,name)
            print(stage, name, "coefficientwise equal;",len(previous),"Laurent monomials")
        ieta = ring.names.index("eta")
        assert xi.degrees()[ieta] == 2 and xi.derivative(ieta).derivative(ieta) == -32*t*t*c*d
    for name in OUTPUT[1:]:
        kept = [term for term in top_outputs[name] if all(key not in PROFILE for key, _ in term[2])]
        charge, normalized = section(name,kept)
        assert charge == row(name)[0] and normalized == face(row(name)[1],"state"), name
    print("All seven state-limit row identities hold before solving the normalized jets.")
    print("Full and state-limit Xi: coefficient of eta^2 is -16*t^2*c*d.")


if __name__ == "__main__":
    main()
