"""Inspect Laurent weights before jet substitution, using the accepted raw equations."""
import sys
from functools import cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X88"))
import raw


DEGREES = (4, 5, 5, 6, 6, 6, 6, 6)
UNITS = (2, 1, 0, 3, 2, 1, 0, -1)


def score(mon, pos, vel):
    weights = dict(zip(("t", "c", "d"), pos))
    return sum(e * (weights[k] if k in weights else vel * raw.weight(k, "velocity")) for k, e in mon)


@cache
def source():
    _, field = raw.solve_field()
    return field, {k: raw.row(k)[1] for k in raw.OUTPUT}


def faces(pos, vel):
    field, rows = source()
    inequalities, result = {}, {}
    for k in (*raw.STATE, *raw.OUTPUT):
        if k in field:
            terms = field[k]
            bound = vel + score(((k, 1),), pos, vel)
        else:
            terms = rows[k]
            i = raw.OUTPUT.index(k)
            bound = UNITS[i] * pos[0] + pos[1] + pos[2] + DEGREES[i] * vel
        weighted = [(score(m, pos, vel) - bound, m, co) for m, co in terms]
        inequalities[k] = max(s for s, _, _ in weighted)
        result[k] = [(m, co) for s, m, co in weighted if s == 0]
    return inequalities, result


def main():
    for t, c, d, vel in [(-2,1,1,1), (2,-1,-1,2), (1,0,-1,1), (1,1,-2,1),
                         (1,1,-2,2), (-1,1,0,1), (0,1,-1,1), (0,1,1,1),
                         (1,1,0,1), (1,0,0,1), (1,1,1,1)]:
        excess, face = faces((t,c,d), vel)
        profiles = sorted({k for f in face.values() for m, co in f for k, e in m if k in raw.PROFILE})
        print((t,c,d,vel), "excess", {k:v for k,v in excess.items() if v>0}, "profiles", profiles)


if __name__ == "__main__":
    main()
