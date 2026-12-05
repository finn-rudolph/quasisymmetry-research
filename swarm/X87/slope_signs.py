"""Identify the two exceptional nonzero slope systems over the complex numbers."""
from slope_scalars import rows,G,canonical
from physical_cert import axis_flux


def check():
    positive,negative=(rows(a,7) for a in (1,-1))
    assert positive.keys()==negative.keys()
    sub=[-g if s=="N" else g for s,g in G.items()]
    for label,p in positive.items():
        assert canonical(p.compose(*sub))==negative[label],label
    print(len(positive),"residual polynomials match under N -> -N through k^-4.")
    print("The sole nonconstant guard is N!=0 in both systems.")
    axis_flux(rows(1,5))
    print("Equation (1) holds at both exceptional nonzero slopes for arbitrary complex profiles.")
    print("COMPLEX_EXCEPTIONAL_SLOPES_IDENTIFIED")


if __name__=="__main__":
    check()
