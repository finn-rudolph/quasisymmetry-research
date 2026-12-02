"""Float (complex128) evaluation of the referee engine's reduced field, for ODE integration."""
import numpy as np
from engine import Hierarchy, numeric_hierarchy, reduced_field

_H = None


def hierarchy():
    global _H
    if _H is None:
        _H = numeric_hierarchy(Hierarchy(), lambda c: complex(float(c.re), float(c.im)))
    return _H


def field(x, w, consts):
    """Real 7-vector field and Xi4 at a real state x (complex arithmetic internally)."""
    H = hierarchy()
    xs = [complex(v) for v in x]
    cs = {k: complex(v) for k, v in consts.items()}
    f, Xi, ex = reduced_field(H, xs, complex(w), cs, 1 + 0j, 1j)
    return np.array([v.real for v in f]), Xi.real, ex
