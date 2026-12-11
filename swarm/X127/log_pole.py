"""Verify the row and field expansions in log_pole.md, over the rationals."""
import hashlib
import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx


SOURCE = "lean/QS/Data/TStar4.lean"
SHA256 = "6c21b94fee4b9b0a46c368689959f02afdfe53eb196bb5fa90a426ad64882773"
source = Path(SOURCE).read_bytes()
assert hashlib.sha256(source).hexdigest() == SHA256
text = source.decode()
chunks = dict(re.findall(r"def (\w+_terms\d+) : List .*? :=\s*\[(.*?)\]", text, re.S))


def words(name):
    header = rf"def {name} : TermTable where\s*scale := (\d+) / (\d+)\s*chunks := \[(.*?)\]"
    num, den, parts = re.search(header, text, re.S).groups()
    for part in parts.replace(",", " ").split():
        body = chunks[part]
        terms = re.findall(r"\((-?\d+), (\d+)\)", body)
        assert terms and not re.sub(r"\((-?\d+), (\d+)\)|[\s,]", "", body)
        for coefficient, code in terms:
            code = int(code)
            powers = [0] * 24
            while code:
                code, letter = divmod(code - 1, 24)
                powers[letter] += 1
            yield fmpq(int(coefficient) * int(num), int(den)), powers


names = "t w x a b h z dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
ring = fmpq_mpoly_ctx.get(names)
t, w, x, a, b, h, z, dl, *profile = ring.gens()
one = ring.constant(1)
L = 1 - (t*a)**2
G = 2*(a - w*x)
P = b + t**2*a*h
H = -G - P
Neta = t**2*z + t**2*h*(G - H + 2*b) - 2*(P + 2*b) - dl*t**2*w*(G + 2*b)

# Each letter is numerator * t^t_power * w^w_power * L^L_power.
letters = [
    one, (t*a+1)/2, (t*a-1)/2, x-dl*t/2, t*b+t**2*h-2-dl*t**2*w,
    t*b-t**2*h+2+dl*t**2*w, Neta, one, 2*(1-t*a), -2*(1+t*a), dl, *profile,
]
t_power = [1,-1,-1,0,-1,-1,-1,-1,1,1] + [0]*14
w_power = [0,-1,-1,0,-1,-1,-2,0,1,1] + [0]*14
L_power = [0]*8 + [-1,-1] + [0]*14


def dot(e, weights):
    return sum(i*j for i, j in zip(e, weights, strict=True))


@cache
def scale(i, j, k):
    return t**i * w**j * L**k


@cache
def power(letter, exponent):
    return letters[letter]**exponent


def exact_div(f, g):
    q, r = divmod(f, g)
    assert not r
    return q


@dataclass
class Function:
    """A polynomial times integer powers of t,w,L."""
    f: object
    powers: tuple = (0, 0, 0)

    def __add__(self, other):
        lo = tuple(map(min, zip(self.powers, other.powers)))
        def aligned(value):
            return value.f * scale(*(i-j for i, j in zip(value.powers, lo)))
        return normalize(aligned(self) + aligned(other), lo)

    def __mul__(self, other):
        return Function(self.f * other.f, tuple(i+j for i, j in zip(self.powers, other.powers)))


def normalize(f, powers):
    if not f:
        return Function(f)
    lo = list(powers)
    terms = f.to_dict()
    for i, v in enumerate((t, w)):
        n = min(e[i] for e in terms)
        f = exact_div(f, v**n)
        lo[i] += n
    while lo[2] < 0:
        q, r = divmod(f, L)
        if r:
            break
        f, lo[2] = q, lo[2]+1
    return Function(f, tuple(lo))


def substitute(name):
    terms = [(c, e, tuple(dot(e, p) for p in (t_power, w_power, L_power))) for c, e in words(name)]
    lo = tuple(min(p[j] for _, _, p in terms) for j in range(3))
    total = ring.constant(0)
    for c, e, p in terms:
        m = scale(*(i-j for i, j in zip(p, lo)))
        for j, v in enumerate(e):
            if v:
                m *= power(j, v)
        total += c*m
    return normalize(total, lo)


def chart_field():
    field = {
        "t": Function(t*G), "w": Function(w*H),
        "x": Function(-dl+w*(profile[0]-x**2-(dl*t)**2/4)),
        "a": Function(a*(b+H)+h), "h": Function(z),
    }
    field["b"] = Function(b*H) + Function(one/2, (0,2,0)) * (substitute("D_u") + substitute("D_v"))
    # t^2 Ez = tw^3 D_eta + (G+2H) Neta - sum_{j!=z} (partial_j Neta) E(j).
    rhs = Function(one, (1,3,0)) * substitute("D_e") + Function((G+2*H)*Neta)
    for name, value in field.items():
        rhs += Function(-Neta.derivative(names.index(name))) * value
    field["z"] = rhs * Function(one, (-2,0,0))
    return field


def select(f, keep):
    return ring.from_dict({e:c for e, c in f.terms() if keep(e)})


# In the substituted polynomials the w slot denotes B, where w = t^2 B.
def to_B(f):
    return ring.from_dict({(e[0]+2*e[1], *e[1:]):c for e,c in f.terms()})


def weight(e):
    return 4*e[1] + e[3] + e[4] + 2*e[5] + 3*e[6]


def check_remainder(f, bound):
    # A term above the bound, or at the bound with a t factor, has value > bound*mu.
    assert not select(f, lambda e: weight(e)<bound or (weight(e)==bound and e[0]==0))


def taylor4(value):
    i, j, ell = value.powers
    assert j >= 0
    f = to_B(value.f)*w**j
    k = i+2*j
    f = f*t**k if k >= 0 else exact_div(f, t**(-k))
    unit = 1 - ell*t**2*a**2 + (ell*(ell-1)//2)*t**4*a**4
    return select(f*unit, lambda e: weight(e)<=4)


def verify():
    print("source", SOURCE, SHA256)
    rows = [
        ("R0_Xi", (-2,-6,-1), 32*a**2+56*a*b+64*b**2+8*h, 4),
        ("R1_W12", (-4,-7,-2), -64*a**2-112*a*b-24*b**2-16*h, 2),
        ("R3_H04", (-3,-8,-3), -14*a**2-113*a*b/3-44*b**2-11*h/3, 2),
    ]
    for name, powers, face, bound in rows:
        row = substitute(name)
        assert row.powers == powers
        assert select(row.f, lambda e: not (e[0] or e[1])) == face
        check_remainder(to_B(row.f)-face, bound)
        print(name, powers, "terms", len(row.f), "residue face", face, "weighted bound", bound)

    field = chart_field()
    numerator = field["z"].f
    assert field["z"].powers == (-2, 0, -2)
    # N = w U + t^2 V. The reductions below leave x and all profile constants free.
    V = exact_div(select(numerator, lambda e: not e[1]), t**2)
    U = exact_div(numerator-t**2*V, w)
    residue = lambda e: all(not e[i] for i in (0,1,3,4,5,6))
    assert select(U, residue) == 5*dl/2
    assert not select(V, residue)
    print("t^2 L^2 Ez = w U + t^2 V; residue(U) = 5 dl/2; residue(V) = 0")

    expected = {
        "a": h-2*a**2,
        "b": -4*a*b-3*b**2,
        "z": 5*dl*w/2-8*a**2*h-14*a*b*h-8*a*z-3*b**2*h-7*b*z-2*h**2,
    }
    for name, polynomial in expected.items():
        initial = taylor4(field[name])
        check_remainder(initial-polynomial, 4)
        print("E"+name, "weight <= 4 (w slot denotes B)", initial)
    print("PASS")


if __name__ == "__main__":
    verify()
