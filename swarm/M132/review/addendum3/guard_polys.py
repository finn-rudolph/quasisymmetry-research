"""Third referee of M132: the helical guard polynomial in omega_F (result.md "What failed", cluster/README R5) and the
quartic of gam (result.md item 3), from the FIRST REFEREE's char-0 basis (review/runs/hel_indep_0_basis.txt), by
resultants over Q. Exact."""
import sympy as sp
L, om, y = sp.symbols('lGG omF y')
q = 296551187647568*L**2 - 5637080828074962*L + 23792348353223299
r_om = sp.Poly(sp.resultant(q, 20595391*om + 918792*L - 87390765, L), om)
r_y = sp.Poly(sp.resultant(q, 20595391*y**2 + 68600*L - 435512, L), y)
f_om = sp.Poly(378254065877*om**2 - 2889266257719*om + 5509756883844, om)
f_y = sp.Poly(378254065877*y**4 + 7952080297*y**2 - 605052, y)
for name, r, f in (('omega_F guard', r_om, f_om), ('gam quartic', r_y, f_y)):
    c = sp.Poly(sp.cancel(r.as_expr() / f.as_expr()), r.gens[0])
    print('%s: resultant = (%s) * result.md polynomial: %s; irreducible over Q: %s' % (
        name, c.as_expr(), c.is_ground, f.is_irreducible))
print('discriminant of the omega_F guard / D:', sp.factorint(sp.discriminant(f_om) ), 'D = 42749544067441 =', sp.factorint(42749544067441))
