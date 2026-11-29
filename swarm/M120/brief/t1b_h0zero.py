"""M120 brief writer, first test, part 2: the plane h0 = 0 (b = 0) of M112's stage-15 subsystem, mod p.

The experiment's elimination order has no constant pivots at b = 0 (its .pointzero.log). Here: the 29 selected
equations at a = b = 0 (verify.equations(6, {a: 0, b: 0}), the copy in swarm/M112/astra/), optionally in a scaled chart,
then a greedy linear elimination over Q[g] (or Q[sigma]) in Singular: a variable is eliminated only by an equation
linear in it whose coefficient is a nonzero constant times a power of g (resp. sigma); r2, t2j1, g, sigma (and beta)
are never eliminated. Then msolve mod 65521 and 65519: guard g (resp. sigma), Rabinowitsch target r2, then t2j1.
`[1]` = for every g != 0 (over the algebraic closure of F_p) the target vanishes on the subsystem's complex jets at
h0 = 0: a CLAIM.

  (no flag)   g an unknown, unscaled: killed by the 3 GB cap (not a result);  a third argument VAL fixes g = VAL;
  --scaled    the reflection z -> -z makes g, b_k, i_k, t_kl odd and r_k even at b = 0: put v = g V for the odd
              unknowns, divide by the lowest power of g, write p = sigma = g^2 (verify.scaled with g in the role of b);
  --whole     (with --scaled) the whole (h0, g0)-plane in the chart (sigma, beta) = (g^2, b/g), b = g beta, guard sigma
              only: killed by the 3 GB cap (not a result).

Usage: swarm/sw run M120 swarm/M120/brief/t1b_h0zero.py [--scaled [--whole]] [timeout_s] [threads] [g value]
Logs: swarm/M120/brief/out_t1_h0zero*.txt, out_t1_whole_scaled.txt.
"""
import hashlib
import re
import sys
import time
from itertools import chain
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCALED = "--scaled" in sys.argv
if SCALED:
    sys.argv.remove("--scaled")
WHOLE = "--whole" in sys.argv          # the whole (h0, g0)-plane in the chart (sigma, beta) = (g^2, b/g); needs --scaled
if WHOLE:
    sys.argv.remove("--whole")
ASTRA = ROOT / "swarm/M112/astra"
OUT = ROOT / "swarm/M120/scratch/brief_out"  # regenerable inputs, cached system (git-ignored)
if hashlib.sha256((ASTRA / "verify.py").read_bytes()).hexdigest() != \
        "396f5e055438d8d172cf61d98641d2de91bcd49c66ad2d0775db435cecd8b12c":
    print("sha256 mismatch for verify.py"); sys.exit(3)
sys.path.insert(0, str(ASTRA))
import verify  # noqa: E402
from qslib import msolve  # noqa: E402

GREEDY = r"""
proc trim(poly f)
{
    if(f==0){return(f);}
    poly d=gcd(f,units);
    while(deg(d)>0){f=f/d;d=gcd(f,units);}
    return(f/leadcoef(f));
}
proc plug(poly f,poly v,poly n,poly d)
{
    matrix cc=coeffs(f,v);
    poly h;
    for(int i=1;i<=nrows(cc);i++){h=h+cc[i,1]*n^(i-1)*d^(nrows(cc)-i);}
    return(trim(h));
}
proc findPivot(ideal J,poly v)
{
    int i,pos,best;
    poly f,p;
    for(i=1;i<=ncols(J);i++){
        f=J[i];p=diff(f,v);
        if(p!=0 && diff(p,v)==0 && deg(trim(p))==0){
            if(pos==0 || size(f)<best){pos=i;best=size(f);}
        }
    }
    return(pos);
}
proc elimAt(ideal J,poly v,int pos)
{
    poly f=J[pos];poly p=diff(f,v);
    poly n=p*v-f;
    ideal K;
    for(int i=1;i<=ncols(J);i++){
        if(J[i]!=0 && i!=pos){K[ncols(K)+1]=plug(J[i],v,n,p);}
    }
    return(simplify(K,2));
}
"""


def reduce_h0zero(gval=None):
    fixed = {"a": 0} if WHOLE else {"a": 0, "b": 0}
    if gval is not None:
        fixed["g"] = gval
    groups = verify.equations(6, fixed)
    raw = list(chain.from_iterable(groups.values()))
    names = sorted(set(re.findall(r"\b[a-z]\w*", " ".join(raw))))
    if SCALED and "g" in names:
        # reflection z -> -z at b = 0: g, b_k, i_k, t_kl odd, r_k even. Put v = g V for the odd unknowns, divide out
        # the lowest power of g, and write p = g^2 (verify.scaled, with g in the role of b); g itself then is gone.
        rest = [v for v in names if v != "g"]
        weights = [int(v[0] in "bit") for v in rest]       # b itself (whole plane) is odd too: b = g * beta
        raw = [verify.scaled(f, ["g"] + rest, weights) for f in raw]
        names = sorted(set(re.findall(r"\b[a-z]\w*", " ".join(raw))))
    cands = [v for v in names if v not in ("g", "p", "b", "r2", "t2j1")]
    units = "g" if "g" in names else "p" if "p" in names else "1"
    code = [f"ring R=0,({','.join(names)}),dp; short=0; poly units={units};", GREEDY,
            "ideal I=" + ",".join(raw) + ";", "I=simplify(I,2);",
            "list cand=" + ",".join(cands) + ";",
            "int changed=1; int k,pos;",
            "while(changed){ changed=0;",
            "  for(k=1;k<=size(cand);k++){",
            "    if(typeof(cand[k])==\"poly\"){",
            "      pos=findPivot(I,cand[k]);",
            "      if(pos>0){ print(\"ELIM \"+string(cand[k])); I=elimAt(I,cand[k],pos); cand[k]=0; changed=1; }",
            "    }",
            "  }",
            "}",
            'for(k=1;k<=ncols(I);k++){print("F "+string(I[k]));}',
            'print("AX-DONE");']
    out = verify.singular("\n".join(code))
    elim = [s[5:] for s in out if s.startswith("ELIM ")]
    polys = [s[2:] for s in out if s.startswith("F ")]
    left = sorted(set(re.findall(r"\b[a-z]\w*", " ".join(polys))))
    return polys, left, elim


def main():
    timeout = float(sys.argv[1]) if len(sys.argv) > 1 else 600
    threads = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    gval = sys.argv[3] if len(sys.argv) > 3 else None          # e.g. "1": the point (h0, g0) = (0, 2 gval)
    OUT.mkdir(exist_ok=True)
    t0 = time.time()
    polys, names, elim = reduce_h0zero(gval)
    print(f"h0 = 0: eliminated {elim}; left {len(polys)} polynomials in {names}; {time.time() - t0:.0f} s",
          flush=True)
    for f in polys:
        print("  terms", len(re.findall(r"[+-]?[^+-]+", f)), flush=True)
    polys = [verify.parse_polynomial(f, names) for f in polys]
    idx = {v: i for i, v in enumerate(names)}
    unit = lambda v: {tuple(int(j == idx[v]) for j in range(len(names))): 1}
    for target in ("r2", "t2j1"):
        if target not in idx:
            print(f"target {target} no longer occurs"); continue
        for p in (65521, 65519):
            path = OUT / f"{'W' if WHOLE else 'H0'}{'s' if SCALED else ''}{'' if gval is None else '_g' + gval.replace('/', 'o')}_{target}_p{p}.ms"
            guards = [unit(v) for v in ("g", "p") if v in idx]
            info = msolve.write_input(path, polys, p, names, guards=guards, target=unit(target))
            run = msolve.run_msolve(path, timeout=timeout, mode="g2", threads=threads)
            ans = run.answer
            verdict = (f"NO ANSWER ({ans.reason})" if not ans.ok else "UNIT" if ans.is_unit
                       else f"NOT UNIT ({len(ans.basis)} elements)")
            print(f"h0=0 target {target} p {p}: {info.n_polys} polys, {len(info.variables)} vars; {verdict}; "
                  f"{run.summary()}", flush=True)


if __name__ == "__main__":
    main()
