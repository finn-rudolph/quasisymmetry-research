"""Direct raw-row check on all four pointwise rank strata of the compatibility lemma."""
from fiber_rank import rt


def main():
    rt.set_prime(67108837)
    p=rt.p
    params=dict.fromkeys(rt.CONSTS4,0)
    params["hF"]=7
    for c,d in [(3*pow(2,-1,p)%p,1),(2,1),(3*pow(2,-1,p)%p,2),(2,2)]:
        state=[1,1,2,3,c,d,5,7,11]
        out=rt.orbit(state,params,6)
        env={n:rt.trunc(out[n],0) for n in rt.STATE}
        for inv,var in [("u0","K0"),("ub0","Kb0"),("q0","Q0"),("qb0","Qb0")]:
            env[inv]=rt.sinv(env[var],0)
        env["hFFF"]=rt.peval(rt.parse(rt.DATA["Xi"],params),env,0,{})
        for base in ("Q","Qb"):
            for j in range(7):env[f"{base}{j}"]=rt.deriv_series(out[base+"0"],j,0)
        rows=[]
        for n,terms in rt.RES.items():
            if not n.startswith("L5"):continue
            parts=rt.split_linear(rt.parse(terms,params),rt.NEW)
            rows.append([int(rt.peval(parts[u],env,0,{})[0,0]) for u in rt.NEW+[None]])
        da,db=(3-2*c)%p,(-2+2*d)%p
        rank=rt.rank_mod([r[:-1] for r in rows])
        augmented=rt.rank_mod(rows)
        assert rank==3+bool(da)+bool(db)
        if da and db:assert augmented==rank
        print("Da,Db =",da,db,"rank",rank,"augmented",augmented)


if __name__=="__main__":
    main()
