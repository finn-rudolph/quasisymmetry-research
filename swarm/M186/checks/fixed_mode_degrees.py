"""M186 check 9: degrees in D of the rows used by the weighted fixed-mode estimate (M181 proof.md section 4, last
remark; review/continuation.md 'Fixed modes'), from the independent derivation of generic2d.py (generic 2D reference,
arithmetic mod p).  Rows: X y, X d, X e, X(Pe) with Pe kept as a field, P e, P u, P s0.  '-' = absent."""
import sys
sys.argv = sys.argv[:1] + ['0']
import generic2d as g2
out = []
g = g2.geometry(1)
mat, v = g2.build(g, False)
add_, mul_, fld_, T = v['add'], v['mul'], v['fld'], v['T']
PRm = dict(v['PR']); PRm['e'] = fld_('Pe')
XPe = add_(add_(v['apply'](v['XR']['e'], PRm, T), fld_('Pe', v['lk'])), fld_('e', v['m'], 1))
names = ['y', 'd', 'u', 'e', 'h', 's0', 'Pe']
def degs(F):
    r = []
    for fl in names:
        ds = [dg for dg, cf in F.get(fl, {}).items() if cf.c0()]
        r.append(max(ds) if ds else '-')
    extra = sorted(set(fl for fl, pl in F.items() if any(cf.c0() for cf in pl.values())) - set(names))
    return r, extra
expect = {'Xy': [0, 0, 0, 0, 0, '-', '-'], 'Xd': [0, 0, 1, '-', '-', '-', '-'], 'Xe': [2, 1, 1, 0, '-', '-', '-'],
          'XPe': [2, 2, 2, 1, '-', '-', 0], 'Pe': [1, 0, 1, 0, 0, 0, '-'], 'Pu': [1, 0, 0, '-', '-', '-', '-'],
          'Ps0': [1, 1, 1, 1, 1, 0, '-']}
forms = {'Xy': v['XR']['y'], 'Xd': v['XR']['d'], 'Xe': v['XR']['e'], 'XPe': XPe, 'Pe': v['PR']['e'], 'Pu': v['PR']['u'], 'Ps0': v['PR']['s0']}
ok = True
for nm, F in forms.items():
    d_, extra = degs(F)
    line = "%-4s (y,d,u,e,h,s0,Pe) %s  other fields: %s  matches M181 review/check.txt: %s" % (nm, d_, extra, d_ == expect[nm] and not extra)
    ok = ok and d_ == expect[nm] and not extra
    print(line); out.append(line)
# coefficients used in (B6): h and A s0 enter P e with the same coefficient H; u-coefficient of P e is D J + (real)
Hh = v['chi']/v['c']
pe = v['PR']['e']
l2 = "Pe: coefficient of h = H: %s | coefficient of s0 = A H: %s | D-coefficient of u = J: %s" % (
    (pe['h'][0] - Hh).iszero(), (pe['s0'][0] - v['A']*Hh).iszero(), (pe['u'][1] - v['beta']*v['f']/v['c']).iszero())
print(l2); out.append(l2); out.append("all as expected: %s (prime %d)" % (ok, g2.P)); print(out[-1])
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
