# Last updated 2026-11-21 10:00 by X38 (Codex)
"""Planted controls for the streamed certificate and extension-fibre gates.

Run only through swarm/sw run X38. All generated data is disposable scratch in
swarm/X38/work/campaign_controls/. No actual X38 plane claim is made here.
"""
import hashlib
import json
from pathlib import Path
import pickle
from types import SimpleNamespace as NS

import numpy as np
from flint import nmod_poly

import campaign
import closure
import plane_samples as ps
import probe

P = 65521
ROOT = Path('swarm/X38/work/campaign_controls')


def sha(path):
    return probe.cl.sha256_file(path)


def denominator(path, poly):
    path.write_text('Last updated %s by X38 (Codex)\nP %d\n%s\n' % (
        probe.stamp(), P, ' '.join(str(int(c)) for c in poly.coeffs())))


def planted(out):
    """Scalar A=g+s+1, N=(g-6)(g+12)s^2, D=A*N.

    Every saved local identity is checked by direct polynomial multiplication.
    The production reducer consumes these exactly as it consumes sample archives.
    One training sample deliberately uses a different Taylor center.
    """
    out = ps.owned(out)
    out.mkdir(parents=True, exist_ok=True)
    core = dict(p=P, names=['t', 'u', 'v'], params=['t', 'u', 'v'],
                polys=[{(0, 1, 0): 1, (0, 0, 1): 1, (0, 0, 0): 1}],
                guards=[], meta='planted scalar module A=g+s+1')
    corefile = out / 'core.pkl'
    with corefile.open('wb') as f:
        pickle.dump(core, f)
    basis = dict(pivot_unknowns=[[0, []]], pivot_monomials=[[]])
    structure = out / 'scalar.st'
    structure.write_text(json.dumps(basis, sort_keys=True) + '\n')
    bsha = hashlib.sha256(json.dumps(basis, sort_keys=True).encode()).hexdigest()
    q = nmod_poly([-72, 6, 1], P)
    H = q * nmod_poly([3, 1], P)
    denominator(out / 'h2.D.txt', H)
    denominator(out / 'h3.D.txt', q * nmod_poly([4, 1], P))
    nodes = list(range(101, 115))
    for i, g in enumerate(nodes):
        tag = 'v%d' % g
        t0 = 11 if i == 1 else 3
        local_N = nmod_poly([0, 0, 1], P)
        local_A = nmod_poly([g + 1, 1], P)
        local_D = local_A * local_N
        assert local_A * local_N == local_D
        # In the common certificate normalization, local_N is scaled by q(g)/4.
        scale = int(H(g)) * pow(int(local_D(2)), -1, P) % P
        assert scale == int(q(g)) * pow(4, -1, P) % P
        shifted = local_N.compose(nmod_poly([t0, 1], P))
        assert shifted.compose(nmod_poly([-t0 % P, 1], P)) == local_N
        df = out / (tag + '.D.txt')
        nf = out / (tag + '.N.npz')
        denominator(df, local_D)
        N = np.array([[int(shifted[k]) for k in range(3)]], dtype=np.uint32)
        np.savez_compressed(nf, P=P, t0=t0, N=N)
        signature = dict(core=sha(corefile), structure=bsha, axis='s',
                         fixed=g, N=20, numerators=True)
        meta = dict(key=hashlib.sha256(json.dumps(signature, sort_keys=True).encode()).hexdigest(),
                    signature=signature, P=P, axis='s', fixed=g, degree=3,
                    structure_file_sha256=sha(structure),
                    D_file=df.name, D_sha256=sha(df), full_line_identity=True,
                    numerator_file=nf.name, numerator_sha256=sha(nf),
                    numerator_width=3, numerator_count=1, numerator_center=t0,
                    planted_identity='(g+s+1)*s^2=s^2*(g+s+1)')
        campaign.write(out / (tag + '.meta.txt'), meta)
    plan = dict(P=P, core=str(corefile), core_sha=sha(corefile),
                structure=str(structure), structure_sha=sha(structure),
                order='planted_scalar', directory=str(out), deg_g=3, deg_s=3,
                entry_deg_g_bound=1, train=4, extra=10, nodes=nodes, N=20,
                horizontal_sha=sha(out / 'h2.D.txt'))
    planfile = out / 'plan.txt'
    campaign.write(planfile, plan)
    return planfile


def campaign_controls():
    good = planted(ROOT / 'good')
    campaign.reduce(NS(plan=str(good)))
    out = good.parent
    z = np.load(out / 'D.npz')
    assert int(z['P']) == P
    expected = np.zeros((4, 4), dtype=np.uint32)
    expected[:, 2] = np.array([-72 % P, -66 % P, 7, 1], dtype=np.uint32)
    expected[:3, 3] = np.array([-72 % P, 6, 1], dtype=np.uint32)
    assert np.array_equal(z['D'], expected), 'recovered planted curve differs'
    manifest = campaign.read(out / 'global_identity.txt')
    assert manifest['status'] == 'GLOBAL_POLYNOMIAL_IDENTITY_PASS'
    assert manifest['distinct_full_line_checks'] == 14
    assert manifest['degree_bound_residual'] == 4
    print('CONTROL PASS: full streamed identity, vertical factors, shifted center, 14 full lines', flush=True)

    bad = planted(ROOT / 'bad_numerator')
    out = bad.parent
    mf = out / 'v105.meta.txt'  # First validation node, not a training node.
    meta = campaign.read(mf)
    nf = out / meta['numerator_file']
    with np.load(nf) as z:
        N = z['N'].copy()
        t0 = int(z['t0'])
    N[0, 0] = (int(N[0, 0]) + 1) % P
    np.savez_compressed(nf, P=P, t0=t0, N=N)
    meta['numerator_sha256'] = sha(nf)
    campaign.write(mf, meta)
    try:
        campaign.reduce(NS(plan=str(bad)))
    except AssertionError as exc:
        assert str(exc) == 'global numerator interpolation validation failed', str(exc)
    else:
        raise AssertionError('altered numerator was accepted')
    print('CONTROL PASS: +1 numerator fault rejected even with updated archive hash', flush=True)


def quadratic_fibre(roots, c):
    """(s-r1)(s-r2)+(g-c), arrays in closure's [s,g] convention."""
    r1, r2 = roots
    return np.array([[(r1*r2-c) % P, 1], [(-r1-r2) % P, 0], [1, 0]], dtype=np.int64)


def fibre_controls():
    c = 7
    q = nmod_poly([-c % P, 1], P)
    pair_collision = [quadratic_fibre(rs, c) for rs in [(1, 2), (1, 3), (2, 3)]]
    assert closure.fibres(pair_collision, q, P, 10)
    print('CONTROL PASS: pairwise projection collision has no triple fibre point', flush=True)
    actual_point = [quadratic_fibre(rs, c) for rs in [(1, 2), (1, 3), (1, 4)]]
    assert not closure.fibres(actual_point, q, P, 10)
    print('CONTROL PASS: actual common nonzero fibre point remains OPEN', flush=True)
    zero_only = [quadratic_fibre(rs, c) for rs in [(0, 1), (0, 2), (0, 3)]]
    assert closure.fibres(zero_only, q, P, 10)
    print('CONTROL PASS: fibre whose only common root is excluded s=0 closes', flush=True)

    nu = next(a for a in range(2, P) if pow(a, (P-1)//2, P) == P-1)
    extension_q = nmod_poly([-nu % P, 0, 1], P)
    # Mod q(g), all three polynomials become s-g. Its root g is nonzero and
    # is absent from F_p; testing only rational projection roots would miss it.
    A = np.array([[0, P-1, 0], [1, 0, 0]], dtype=np.int64)
    B = np.array([[-nu % P, P-1, 1], [1, 0, 0]], dtype=np.int64)
    C = np.array([[-2*nu % P, P-1, 2], [1, 0, 0]], dtype=np.int64)
    assert not closure.fibres([A, B, C], extension_q, P, 10)
    print('CONTROL PASS: genuine quadratic-extension common point remains OPEN; nu', nu, flush=True)
    C = A.copy()
    C[0, 0] = 1
    assert closure.fibres([A, B, C], extension_q, P, 10)
    print('CONTROL PASS: quadratic-extension fibre with coprime triple closes', flush=True)


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    campaign_controls()
    fibre_controls()
    print('ALL CAMPAIGN AND FIBRE CONTROLS PASS', flush=True)


if __name__ == '__main__':
    main()
