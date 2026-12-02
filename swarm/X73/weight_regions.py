"""Check a Newton face throughout the relative interior of a rational polyhedron."""
from fractions import Fraction as F


def value(form, point, recession=False):
    return (0 if recession else form[0])+sum(a*b for a,b in zip(form[1:],point))


def face(forms, interior, vertices, rays=()):
    """forms maps terms to affine degrees. P = conv(vertices) + cone(rays).

    At an interior point tied maximizers must agree on the affine hull of P.
    Any nonmaximizer must stay below one maximizer on the vertices and rays.
    Its strict gap at the interior point then makes the gap strict throughout
    the relative interior. All arguments are integers or rational numbers.
    """
    interior=tuple(map(F,interior))
    scores={key:value(f,interior) for key,f in forms.items()}
    top=max(scores.values())
    keys=[key for key,score in scores.items() if score==top]
    base=forms[keys[0]]
    for key,form in forms.items():
        diff=tuple(a-b for a,b in zip(base,form))
        bounds=[value(diff,v) for v in vertices]+[value(diff,r,True) for r in rays]
        assert min(bounds)>=0,(interior,key,form,base,bounds)
        if key in keys:
            assert max(bounds)==0,(interior,key,form,base,bounds)
    return keys


def affine_forms(keys, degree, dimension):
    """Recover affine forms from a degree formula linear in the valuation weights."""
    zero=(0,)*dimension
    units=[tuple(int(i==j) for i in range(dimension)) for j in range(dimension)]
    return {e:(degree(e,*zero),)+tuple(degree(e,*v)-degree(e,*zero) for v in units) for e in keys}
