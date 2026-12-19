"""Write ORCH's replacement rows and the exact list of obsolete modules.

swarm/sw run X263 swarm/X263/register.py
"""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output

ROOT = Path(__file__).resolve().parents[2]
LP = ROOT / 'lean-pressure'
BASE = '27814b6'


def git(*args):
    return check_output(['git', *args], cwd=ROOT, text=True)


def previous():
    lib = ['RankRows' + k for k in ('Src3', 'Src3b', 'Src4b', 'Coeff3', 'Coeff31', 'Coeff4',
                                     'Ring3Elem', 'Ring31Elem')]
    yield from ('QS/Lib/' + n + '.lean' for n in lib)
    files = git('show', BASE + ':swarm/X190/generated.sha256').splitlines()
    for line in files:
        _, path = line.split()
        if path != 'RankMixedFourPivot.lean':
            yield 'QS/Proofs/' + path
    matches = git('grep', '-l', r'swarm/X201/.*\.py', BASE, '--',
                  'lean-pressure/QS/Proofs/MixedArc*.lean').splitlines()
    assert len(matches) == 40
    for hit in matches:
        path = hit.split('lean-pressure/')[1]
        if Path(path).stem not in [f'MixedArcBranch{j}' for j in range(3)]:
            yield path


def rows():
    yield 'rows', 'RankMixedRowData', 'QS.RankMixed.Data', 'fd2, r31, r42, r43 and their maps'
    yield 'disk', 'RankRowsSources', 'QS.RankRows', 'potential, disk derivatives, longitudinal speed and Λ'
    yield 'disk', 'RankMixedCubic', 'QS.RankRows', 'common solves and free R31 and R32 in gauge L'
    yield 'disk', 'RankMixedInitial', 'QS.RankMixed.Four', 'initial curl for R30'
    yield 'disk', 'RankMixedQuartic', 'QS.RankMixed.Four', 'quartic solves and the R42 and R43 comparisons'
    arc = 'QS.RankMixed.MixedArc'
    yield 'orders', 'MixedArcCurveRows', arc, 'leading terms at regular and slow poles'
    yield 'orders', 'MixedArcWeights', arc, 'simultaneous weights for the four rows'
    yield 'orders', 'MixedArcOrders', arc, 'orders for the narrow, half, last and rising cases'
    yield 'projection', 'MixedArcPullback', arc + '.Pull', 'angular pullback of R31 and fd2'
    yield 'projection', 'MixedArcCompatibility', arc + '.Pull', 'differentiation and homogenization'
    yield 'projection', 'MixedArcAngularJets', arc + '.Angular.Point', 'Taylor comparisons in the angular chart'
    yield 'face', 'MixedArcFace', arc + '.Face', 'three roots of the leading equations'
    for j in range(3):
        yield ('projection', 'MixedArcObstruction' + str(j), arc + '.Angular.Point.Branch' + str(j),
               'trial series, three residuals and matrix obstruction')


def write():
    removed = sorted(previous())
    assert len(removed) == len(set(removed)) == 56
    text = """# Register handoff for 14 and 15

Replace the existing draft M232 row for `QS/Data/RankMixedRowData.lean`.
Add the other fourteen draft rows. All hashes are for the uncompressed
Lean sources. Run each distinct generator once from the repository root.
The disk, orders, projection and face entries accept `--check` to verify
byte-for-byte regeneration. For rows, `--emit` writes the file and
`--check` separately tests the free jet identities.

| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
"""
    for group, mod, ns, desc in rows():
        cmd = f'swarm/sw run X263 lean-pressure/gen/rank_mixed_{group}.py'
        if group == 'rows':
            cmd += ' --emit'
        path = f'QS/Data/{mod}.lean'
        digest = sha256((LP / path).read_bytes()).hexdigest()
        text += (f'| `{path}` | `{ns}` {desc} | `{cmd}` | none (generated calculation) '
                 f'| draft X263 | {digest} |\n')
    text += """
## Obsolete paths relative to lean-pressure

The following 56 modules have no register rows. Preserve
`QS/Lib/RankRowsSrc4.lean` for the shared inverse-factor formula,
`QS/Proofs/RankMixedFourPivot.lean` for the pivot and
`QS/Proofs/MixedArcBranch{0,1,2}.lean` for the three applications.
The other mixed proofs and the history under `swarm/` stay in place.

"""
    text += ''.join(f'- `{path}`\n' for path in removed)
    (ROOT / 'swarm/X263/REGISTER.md').write_text(text)


if __name__ == '__main__':
    write()
