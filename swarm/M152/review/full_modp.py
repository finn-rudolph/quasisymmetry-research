"""M152 referee: the whole type-(ii) system from the referee's OWN Singular derivation (type2_singular_jet.out:
all coefficient equations of the 3 field residuals and the 8 jet-form rows through the certificate's orders), with
dl*idl - 1, decided modulo two primes WITHOUT any step of the certificate:
  1. own generic pivoting in Singular: while some generator is c*x + g with c a nonzero number and x not in g,
     substitute x = -g/c everywhere and drop the generator (order: the shortest such generator first);
  2. std of what is left (dp).
Modes: "whole" (all 72 equations at once) or "split" (the referee's own dilation split, legitimate because every
equation is weighted homogeneous for the certificate's weights, checked by homog.py: x0 = 1, or x0 = 0 and dl = 1).
Mode "pivoted": the generators left by own_pivots.py (own pivoting over Q in python-flint, both branches of the
split), then only std mod p here.  The Singular-side pivoting (modes whole/split) was too slow and was stopped.
Usage: python full_modp.py TYPE2_OUT WORKDIR [whole|split]  |  python full_modp.py --pivoted PIVOT_DIR WORKDIR"""
import sys, time
from pathlib import Path
from qslib import singular

if sys.argv[1] == "--pivoted":
    pdir, work = Path(sys.argv[2]), Path(sys.argv[3])
    work.mkdir(parents=True, exist_ok=True)
    VARS = ("v1,v2,v3,v4,v5,v6,v7,w0,w1,w2,w3,w4,w5,w6,w7,x0,x1,x2,x3,x4,x5,x6,x7,"
            "dl,hF,hFF,hFFF,hFFFF,omF,omG,lFF,lFG,lGG,mFFF,mFFG,mFGG,mGGG,idl")
    for bname in sorted(f.stem for f in pdir.glob("*.txt")):
        extra = ", dl*idl - 1" if bname == "x0eq1" else ""      # the other branches have dl = 1
        gens = (pdir / f"{bname}.txt").read_text().strip()
        for pr in (32003, 65521):
            tag = f"{bname}_mod{pr}"
            s = (f"ring R = {pr}, ({VARS}), dp;\noption(redSB);\nideal I = " + gens + extra + ";\n"
                 "int tt = timer; ideal G = std(I); string info = string(size(G)) + \" generators, \" + "
                 "string(timer - tt) + \" s\";\n")
            s += singular.emit(f"info_{tag}", "info") + "\n" + singular.emit(f"std_{tag}", "G") + "\n"
            (work / f"pivoted_{tag}.sing").write_text(s)
            t0 = time.time()
            r = singular.run(s, timeout=900, max_rss_gb=2.5, log_path=str(work / f"pivoted_{tag}.log"))
            if not r.ok:
                print(f"{tag}: Singular run not ok: {r.reason} ({time.time()-t0:.0f} s)", flush=True)
                continue
            print(f"{tag}: {time.time()-t0:.0f} s; std = {r.values[f'std_{tag}'][:200]}", flush=True)
    sys.exit(0)
out, work = Path(sys.argv[1]), Path(sys.argv[2])
mode = sys.argv[3] if len(sys.argv) > 3 else "whole"
branches = {"whole": [("all", "")], "split": [("x0eq1", "I = subst(I, x0, 1);"),
                                               ("x0eq0_dl1", "I = subst(I, x0, 0); I = subst(I, dl, 1);")]}[mode]
work.mkdir(parents=True, exist_ok=True)
eqs = []
for line in out.read_text().splitlines():
    p = line.split(" ", 3)
    if p[0] == "C" and not p[1].startswith("chk_") and p[3].strip() != "0":
        eqs.append(p[3].strip())
VARS = ("v1,v2,v3,v4,v5,v6,v7,w0,w1,w2,w3,w4,w5,w6,w7,x0,x1,x2,x3,x4,x5,x6,x7,"
        "dl,hF,hFF,hFFF,hFFFF,omF,omG,lFF,lFG,lGG,mFFF,mFFG,mFGG,mGGG,idl")
print(len(eqs), "nonzero coefficient equations", flush=True)
PIVOT = r"""
proc onevec(int j) { intvec w = 0:nvars(basering); w[j] = 1; return(w); }
proc autopivot(ideal I)
{
  // generic unit pivoting: among all (generator f, variable x) with f = c*x + g, c a nonzero number, x not in g,
  // take the one with the fewest terms of f (ties: the first); substitute x = -g/c everywhere; repeat
  int i; int j; int n = 0; int best; int bi; int bj; poly f; poly c; poly g; string log = "";
  while (1)
  {
    best = 0;
    for (i = 1; i <= ncols(I); i++)
    {
      f = I[i];
      if (f == 0) { continue; }
      if (best > 0 && size(f) >= best) { continue; }
      for (j = 1; j <= nvars(basering); j++)
      {
        if (deg(f, onevec(j)) == 1)
        {
          c = diff(f, var(j));
          if (deg(c) == 0) { best = size(f); bi = i; bj = j; break; }
        }
      }
    }
    if (best == 0) { break; }
    f = I[bi]; c = diff(f, var(bj)); g = f - c*var(bj);
    I[bi] = 0;
    I = subst(I, var(bj), -g/c);
    I = simplify(I, 2);
    n++; log = log + string(var(bj)) + "(" + string(best) + ") ";
  }
  return(list(simplify(I, 2), n, log));
}
"""
for pr in (32003, 65521):
  for bname, bsub in branches:
    tag = f"{bname}_mod{pr}"
    s = f"ring R = {pr}, ({VARS}), dp;\noption(redSB);\n" + PIVOT + "ideal I = " + ",\n".join(eqs) + ", dl*idl - 1;\n"
    s += bsub + "\n"
    s += ("int tt = timer; list P = autopivot(I); ideal J = P[1];\n"
          "string info = string(P[2]) + \" pivots: \" + P[3] + \"| left \" + string(ncols(J)) + \" generators\";\n"
          "ideal G = std(J);\n")
    s += singular.emit(f"pivot_{tag}", "info") + "\n" + singular.emit(f"std_{tag}", "G") + "\n"
    (work / f"full_{tag}.sing").write_text(s)
    t0 = time.time()
    r = singular.run(s, timeout=1500, max_rss_gb=2.5, log_path=str(work / f"full_{tag}.log"))
    if not r.ok:
        print(f"{tag}: Singular run not ok: {r.reason} ({time.time()-t0:.0f} s)", flush=True)
        continue
    print(f"{tag}: {time.time()-t0:.0f} s; {r.values[f'pivot_{tag}']}", flush=True)
    print(f"{tag}: std = {r.values[f'std_{tag}'][:200]}", flush=True)
