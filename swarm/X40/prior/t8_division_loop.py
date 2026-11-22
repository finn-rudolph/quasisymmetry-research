"""X40 prior test 8: iterated Fuchsian division (a0-adic reduction) of the regular stage-9 conditions at fixed (h0, g0,
s0), a0 symbolic. Pivots P_j with a0^0 parts ("leads") lam_j; every other element g is reduced: its a0^0 part d is
written as sum q_j lam_j + rem (lift against the leads); g := g - sum q_j P_j; if rem = 0, g := g / a0 (exact) and
repeat; else g becomes a new pivot with lead rem. S-pairs between pivots are NOT processed, so V(leads) CONTAINS the
flat limit at a0 = 0 of the low projection (an upper bound). Each lead is compared with the crossing relations
(h2-, k3-relations of the crossing engine and the crossing stage-9 conditions). Usage: t8_division_loop.py asym.ms L h0 g0
s0 p maxdiv"""
import sys, os, subprocess
asym = sys.argv[1]; L, h, g, s, p = sys.argv[2:7]; maxdiv = int(sys.argv[7]) if len(sys.argv) > 7 else 8
here = os.path.dirname(os.path.abspath(__file__))
lines = open(asym).read().strip().split('\n')
vs = [v for v in lines[0].split(',') if v != 'gd']
polys = [l.rstrip(',') for l in lines[2:] if l.strip() and 'gd' not in l]
r3 = subprocess.run([sys.executable, os.path.join(here, 't5_crossing_vals.py'), L, h, g, s, p], capture_output=True, text=True)
rel = {}
for line in r3.stdout.split('\n'):
    for n in ('h2', 'k3'):
        if line.startswith(n + ' ='):
            rel[n] = line.split('|', 1)[1].strip()
cross = os.path.join(os.environ.get('X40_OUT', here), 't1_a0_L%s_%s_%s_%s_p%s.ms' % (L, h, g, s, p))
cl = open(cross).read().strip().split('\n'); cpolys = [l.rstrip(',') for l in cl[2:] if l.strip()]
sp = os.path.join(os.environ.get('X40_OUT', '/tmp'), 't8_%s_%s_%s.sing' % (h, g, s))
with open(sp, 'w') as fh:
    fh.write('ring R = %s, (%s), dp;\noption(redSB);\nideal I = %s;\n' % (p, ','.join(vs), ',\n'.join(polys)))
    fh.write('poly relh2 = h2 - (%s);\npoly relk3 = k3 - (%s);\nideal Cr = %s;\n' % (rel['h2'], rel['k3'], ',\n'.join(cpolys)))
    fh.write('ideal CrAll = std(Cr + ideal(relh2, relk3)); ideal HK = std(ideal(relh2, relk3));\n')
    fh.write('print("crossing ideal (stage-9 conditions + h2, k3 relations) in the 7 low coordinates: dim " + string(dim(CrAll) - 1) + ", vdim over a0-free part " + string(vdim(std(CrAll + ideal(a0)))));\n')
    fh.write('''
proc a0part(poly f) { return(subst(f, a0, 0)); }
list piv; ideal leads; int np = 0; int i; int j; int k; int it; poly gg; poly d; poly rem; matrix Q; ideal LG; int nd;
for (i = 1; i <= ncols(I); i++) {
  gg = I[i]; nd = 0;
  for (it = 1; it <= %d; it++) {
    d = a0part(gg);
    if (np > 0) {
      LG = std(leads); rem = reduce(d, LG);
      if (rem != d) { Q = lift(leads, d - rem); for (j = 1; j <= np; j++) { gg = gg - Q[j,1] * piv[j]; } }
    } else { rem = d; }
    if (rem == 0) { if (gg == 0) { break; } if (a0part(gg) != 0) { print("BUG: a0 part not zero after reduction"); break; } gg = gg / a0; nd = nd + 1; }
    else { np = np + 1; piv = piv + list(gg); leads[np] = rem;
      print("condition " + string(i) + ": new lead at a0-order " + string(nd) + ": " + string(size(rem)) + " terms, degree " + string(deg(rem))
        + "; in (h2,k3)-relations: " + string(reduce(rem, HK) == 0) + "; in crossing ideal: " + string(reduce(rem, CrAll) == 0)
        + "; h2-degree " + string(deg(rem, intvec(0,0,0,0,1,0,0,0))) + ", k3-degree " + string(deg(rem, intvec(0,0,0,0,0,1,0,0))));
      break; }
  }
  if (rem == 0 && gg != 0) { print("condition " + string(i) + ": no new lead within " + string(nd) + " divisions by a0"); }
  if (gg == 0) { print("condition " + string(i) + ": reduced to zero (dependent)"); }
}
ideal LS = std(leads + ideal(a0));
print("leads: " + string(np) + "; dim of V(leads) in the 7 low coordinates: " + string(dim(LS)));
int incl = 1; for (i = 1; i <= ncols(CrAll); i++) { if (reduce(CrAll[i], std(leads + ideal(a0))) != 0) { incl = 0; } }
print("crossing ideal contained in (leads) (V(leads) within the crossing set): " + string(incl));
int incl2 = 1; for (i = 1; i <= np; i++) { if (reduce(leads[i], CrAll) != 0) { incl2 = 0; } }
print("leads contained in the crossing ideal (crossing set within V(leads)): " + string(incl2));
quit;
''' % maxdiv)
r = subprocess.run(['Singular', '-q', sp], capture_output=True, text=True, timeout=1500)
print(r.stdout[-6000:]); print(r.stderr[-1500:])
