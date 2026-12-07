"""Regenerate the universal literal derivatives, keeping signed position powers in scratch."""
import gzip
import hashlib
import sys
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X88" / "review"))
import own

OUT = HERE / "scratch" / "rows"
DEGREES = tuple(own.TABLE_D[k] + j for k in own.ROWS for j in range(3))
STATE_DEGREES = tuple(own.TABLE_B[k] + j for k in own.ROWS for j in range(3))
UNITS = (2, 1, 0, 3, 2, 1, 0, -1)


def chart(polynomials, centre):
    names = polynomials[0].context().names()
    ring = fmpq_mpoly_ctx.get(tuple(n for n in names if n != centre))
    values = dict(zip(ring.names(), ring.gens()))
    values[centre] = ring.constant(1)
    return [f.compose(*(values[n] for n in names), ctx=ring) for f in polynomials]


def data(index):
    with gzip.open(OUT / f"{index:02d}.gz", "rt") as f:
        for line in f:
            ex, co = line.split()
            n, d = co.split("/")
            yield tuple(map(int, ex.split(","))), fmpq(int(n), int(d))


def main():
    OUT.mkdir(exist_ok=True)
    F = own.Field({p: None for p in own.PROF}, fmpq(1))
    F.jets(6)
    env = F.jenv()
    for i, name in enumerate(own.ROWS):
        charge, f = own.section_value(F.rows[name], env, "_W" in name)
        if i == 0:
            charge, f = 0, 6*f
        log = charge*(own.X["a"]-2*own.X["c"])
        for j in range(3):
            index = 3*i+j
            sha = hashlib.sha256()
            path = OUT / f"{index:02d}.gz"
            with gzip.GzipFile(filename=str(path), mode="wb",mtime=0,compresslevel=1) as dest:
                for ex, co in f.terms():
                    assert not any(ex[10:14])
                    pos = (ex[0]-ex[1], ex[2]-ex[3], ex[4]-ex[5])
                    vel = ex[6]+ex[7]+ex[8]+2*ex[9]
                    assert vel <= DEGREES[index] and sum(pos)+vel <= STATE_DEGREES[index]
                    line = (",".join(map(str, (*pos,*ex[6:10],*ex[14:])))+f" {co.p}/{co.q}\n").encode()
                    dest.write(line)
                    sha.update(line)
            print(f"{index:02d}", name, j, len(f), sha.hexdigest(), flush=True)
            if j < 2:
                f = own.norm(F.D(f) + log*f)


if __name__ == "__main__":
    main()
