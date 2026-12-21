"""M330: do the inputs of the harvested chains depend on c₀₃? X312's `Disk` sets c₀₃ = 0
(swarm/X312/curl.py:38), and X313's `Third` (26C) and X312's `Regular` inherit it. This probe reruns the
pipelines of gen/projected_convert.py (23F: F, D, J, L), gen/projected_half_convert.py (23H: Q, M, P, B)
and X313 certificates.py `third` (26C: Q₂[-1], Q₃[-1], Q₄[-1], Q₄[0]) once as they are and once with c₀₃
restored to its generic profile symbol, and compares the inputs exactly (flint, over Q). It prints, per
input, whether c₀₃ occurs and whether the input is unchanged. Exit 3 if a pipeline does not finish.

  swarm/sw run M330 -u swarm/M330/c03_probe.py
"""
import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for d in ('lean-pressure/gen', 'swarm/X313', 'swarm/X312'):
    sys.path.insert(0, str(ROOT / d))
from projection import Project, Regular  # noqa: E402
import certificates as X  # noqa: E402

ERASE = ('I6', 'j4', 'a2', 'b2', 'a4', 'b4')


def lower(speed, generic):
    p = Regular(speed)
    if generic:
        p.source['c03'] = p.g['c03']
    for k in p.source:
        if k.startswith('g') or k in ERASE:
            p.source[k] = p.O
    with redirect_stdout(io.StringIO()):
        p.complete3()
        p.complete4()
    return p


def top(p, test):
    p.forward(4)
    t = Project(p)
    t.sources(False)
    t.shapes(False)
    return t.contract()[test]


def full(generic):
    p = lower(1, generic)
    out = {'F': p.y3, 'D': p.d4, 'J': p.y4}
    out['L'] = top(lower(1, generic), 'L')
    return p, out


def half(generic):
    p = lower(2, generic)
    q = p.ku(p.data['Q4'], -1)
    c = p.ku(p.data['C42'], 0)
    out = {'Q': p.ku(p.data['Q3'], 0), 'M': 3 * p.om * c - 2 * p.A * q, 'P': p.source['j2'] * p.cut(q, 'V')}
    out['B'] = top(lower(2, generic), 'B')
    return p, out


def third(generic):
    p = X.Third()
    if generic:
        p.source['c03'] = p.g['c03']
    with redirect_stdout(io.StringIO()):
        p.prepare()
        p.step(2)
        p.step(3)
        for key in [('Q2', 0, 1, 'b11'), ('C32', 0, 1, 'c21'), ('Q2', 1, 0, 'b02'), ('C32', 1, 0, 'b20'),
                    ('Q3', 1, 0, 'c12'), ('Q2', 0, 0, 'pp'), ('C32', 0, 0, 'I4'), ('Q3', 0, 0, 'c30')]:
            p.pivot(*key)
        p.update()
        p.step(4)
        p.source.update(U=p.g['U'], V=p.g['V'])
        for key in [('C43', 2, 0, 'U'), ('C42', 2, 0, 'V'), ('C43', 0, 0, 'e13'), ('C42', 0, 1, 'e31'),
                    ('C43', 0, 1, 'e04'), ('C42', 0, 0, 'pp2'), ('C42', 1, 0, 'e22'), ('Q4', 1, 0, 'e40')]:
            p.pivot(*key)
    out = {'Q2': p.ku(p.data['Q2'], -1), 'Q': p.ku(p.data['Q3'], -1), 'R': p.ku(p.data['Q4'], -1),
           'S': p.ku(p.data['Q4'], 0)}
    return p, out


def has(p, f, name):
    i = list(p.names).index(name)
    return any(m[i] for m in f.to_dict())


def main():
    for label, run in (('23F', full), ('23H', half), ('26C', third)):
        p0, a = run(False)
        p1, b = run(True)
        # the control: in the generic run c₀₃ must occur upstream (in a source value or a row)
        src = sorted(k for k, f in p1.source.items() if f is not None and hasattr(f, 'to_dict') and has(p1, f, 'c03'))
        rows = sorted(k for k, d in p1.data.items() if any(hasattr(f, 'to_dict') and has(p1, f, 'c03')
                                                            for f in (d.values() if isinstance(d, dict) else [d])))
        print(f'{label} control: c03 in sources {src}, in rows {rows}', flush=True)
        assert src or rows, 'c03 never entered: the probe would prove nothing'
        for k in a:
            fa, fb = p0.reduce(a[k]), p1.reduce(b[k])
            print(f'{label} {k}: c03 occurs {has(p1, fb, "c03")}, unchanged {fa == fb}', flush=True)
    # The 19π evaluators (gen/projected_eval.py): slot values and recorded factors with c₀₃ generic.
    import projected_eval as pe
    for test, speed in (('L', 1), ('B', 2)):
        pe.TEST, pe.SPEED = test, speed
        pe.lower = lambda: lower(pe.SPEED, True)
        p, t, WL, slots, value, L = pe.collect()
        vals = sorted(f'{k[0]}{int(k[1])}{int(k[2]):+d}{int(k[3])}' for k, v in value.items() if has(p, v, 'c03'))
        nfac = sum(1 for items in slots.values() for _, xs in items for x in xs if has(p, x, 'c03'))
        print(f'19π {test}: slot values with c03 {vals or "none"}; recorded factors with c03: {nfac}', flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
