# Last updated 2026-11-26 22:31 by X45
"""Banded 12-pivot block, before and after the two-link change, over Q."""
from audit import load, parts, PIVOTS, LAST, P, FREE
from sympy import factorint
names,ctx,rows,om=load()
v,F,kap,p3,p5,k0dg,k1d,cf=parts(names,ctx,rows,om)
g = v['pg']
labs = [lab for lab,_ in PIVOTS]
labs += [LAST]+sorted(set(k for k in rows if k[0]<10)-set(labs)-{LAST})
cols = [n for _,n in PIVOTS]
# After setting aside w=e6_2 and t=e7_1, v9=30*g*t+kap*w, u9=g*w.
# Columns for v9,u9 are e_401, (A k1-kap e_401)/g.
def mat(lab):
    f=rows[lab]
    ei=int(lab==LAST)
    return [cf(f.derivative(names.index(n))) for n in cols]+[ctx.constant(ei),cf(k1d(f),1),cf(k1d(f)),cf(k0dg(f))]


M=[mat(lab) for lab in labs]
last=ctx.constant(1)
for j in range(13):
    pv=M[j][j]
    assert len(pv)==1
    m,c = next(iter(pv.to_dict().items()))
    assert all(not e or names[i] in ('ph','ps') for i,e in enumerate(m))
    assert int(c.p)%P and int(c.q)%P
    print('minor',j+1,labs[j],pv,flush=True)
    for i in range(j+1,len(labs)):
        for l in range(j+1,len(M[i])):
            val, rem=divmod(pv*M[i][l]-M[i][j]*M[j][l],last)
            assert not rem
            M[i][l]=val
    last=pv
    if j==11:
        # In the original two-column problem, k1 contributes kap times this coordinate column, k0 contributes zero.
        assert all(row[-2] == kap*row[12] and not row[-1] for row in M[12:])
        print('native high rank = 12 + rank(kappa), monomial minor for the thirteenth row above kappa=0',M[12][12])
print('strict fifteenth-row Schur residuals on the g*w column:')
for lab, row in zip(labs[13:],M[13:]):
    f=row[13]
    if f:
        print(lab, f.factor(),flush=True)
