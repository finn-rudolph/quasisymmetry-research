"""Review from lean-pressure using swarm/sw lean-pressure X230 lake env.
Run either a tiny visibility/cycle fixture or the retained uninstrumented candidate.
Only generated files are ephemeral children of this script's directory.
"""
import difflib
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile
import time

here = Path(__file__).resolve().parent
stock = Path('.lake/check/Axioms.lean').read_text()
candidate = Path('scratch/X230/cache.lean').read_text()
assert sha256(stock.encode()).hexdigest() == '110e9de4b1c95431d3abde675cbdec72452aa4b5c3182deb0a7cb4fb02886086'
assert sha256(candidate.encode()).hexdigest() == 'cd57620bf907ac6e652fa692360e83fc6d29f231891db0c0cd1340328f99b394'


def abstract(script):
    imports, body = script.split('\n\nopen Lean',1)
    body = '\nopen Lean'+body
    mods = [line.split(' ')[1] for line in imports.splitlines()[1:]]
    literal = '"'+r'\n'.join(mods)+'"'
    assert body.count(literal) == 1
    return re.sub('IO.FS.writeFile "[^"]+"', 'IO.FS.writeFile OUTFILE', body.replace(literal,'MODULES'))


a, b = map(abstract,(stock,candidate))
diff = ''.join(difflib.unified_diff(a.splitlines(True), b.splitlines(True), 'AXIOMS_LEAN','cached',n=1))
assert diff == Path('scratch/X230/cache.diff').read_text()
assert diff.replace('\n \n', '\n\n') == (here.parent/'evidence/cache.diff.txt').read_text()
assert a == Path('check.py').read_text().split('AXIOMS_LEAN = r"""')[1].split('"""')[0]
print('Verified stock template and candidate diff (one stripped context space in evidence).',flush=True)


def full(d):
    # Keep the candidate logic unchanged. Only redirect the output path.
    out = d/'result'
    code = d/'Candidate.lean'
    code.write_text(candidate.replace('"scratch/X230/cache.out"', f'"{out}"'))
    before = time.time()
    sp.run(['/usr/bin/time','-f','Lean wall=%e user=%U sys=%S maxrssKiB=%M majflt=%F inputs=%I exit=%x',
            'lean',str(code)], check=True)
    print('launch, output, return epochs',before,out.stat().st_mtime,time.time())
    data = out.read_bytes()
    assert data == Path('.lake/check/axioms.out').read_bytes() == Path('scratch/X230/profile.out').read_bytes()
    print('all three byte-identical', len(data), sha256(data).hexdigest())


# Planted test data only. Non-QS module / QS name and the converse are deliberate.
fixture = {
    'Other': '''module
public theorem QS.outside : True := sorry
''',
    'QS.Lib.Origin': '''module
namespace Fixture
private theorem hidden : True := sorry
public theorem exposed : True := hidden
public inductive Loop : Prop where
  | bare : Loop
  | tagged (h : exposed = exposed) : Loop
end Fixture
''',
    'QS.Proofs.Use': '''module
public import QS.Lib.Origin
import Other
public theorem QS.A.proof : Fixture.Loop := Fixture.Loop.bare
public theorem QS.B.proof : Fixture.Loop := Fixture.Loop.tagged rfl
public theorem QS.C.proof : True := Fixture.exposed
public theorem QS.D.proof : True := QS.outside
public theorem QS.E.proof : True := True.intro
''',
}


def small(d):
    os.environ['LEAN_PATH'] = str(d)+os.pathsep+os.environ['LEAN_PATH']
    for mod, text in fixture.items():
        file = d/(mod.replace('.','/')+'.lean')
        file.parent.mkdir(parents=True,exist_ok=True)
        file.write_text(text)
        sp.run(['lean','-R',str(d),'-o',str(file.with_suffix('.olean')),str(file)],check=True)
    mods = list(fixture)[1:]
    for order in (mods,mods[::-1]):
        header = 'import Lean\n'+''.join('import '+m+'\n' for m in order)
        outputs = []
        for label,template in [('stock',a),('candidate',b)]:
            out = d/label
            file = d/(label+'.lean')
            file.write_text(header + template.replace('MODULES','"'+r'\n'.join(order)+'"').replace('OUTFILE',f'"{out}"'))
            sp.run(['lean','-R',str(d),str(file)],check=True)
            outputs.append(out.read_bytes())
        assert outputs[0] == outputs[1]
        print('Matched stock and candidate, order',order)
        ax, proof = {}, {}
        for row in outputs[0].decode().splitlines():
            kind, *fields = row.split('\t')
            if kind == 'AX':
                _, n, axs = fields
                ax[n] = axs.split(',')
            else:
                assert kind == 'PROOF'
                proof[fields[0]] = fields[1]
            if order == mods and not ('Fixture.Loop.' in row and 'rec' in row):
                print(row)
        hidden, = [n for n in ax if n.startswith('_private.') and n.endswith('.Fixture.hidden')]
        assert proof == {f'QS.{k}.proof': hidden if k in 'ABC' else '' for k in 'ABCDE'}
        assert 'sorryAx' in ax['QS.D.proof'] and 'sorryAx' not in ax['QS.E.proof']
        print('private and cycle results, non-QS boundary and closed control verified')
    # Diagnostic separate from both compared scripts. Ask Lean for a fresh traversal
    # of the same constructor with no imported axiom summaries.
    probe = d/'Fresh.lean'
    probe.write_text((here/'RingProbe.lean').read_text()
                     .replace('import QS.Lib.ParticularAlgDisk', 'import QS.Lib.Origin\nimport QS.Proofs.Use')
                     .replace('`QS.ParticularAlg.Disk.Ring, `QS.ParticularAlg.Disk.Ring.mk',
                              '`Fixture.Loop, `Fixture.Loop.bare, `Fixture.Loop.tagged, `QS.A.proof, `QS.D.proof'))
    print('Independent lookup in the fixture',flush=True)
    sp.run(['lean','-R',str(d),str(probe)],check=True)


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        {'fixture':small,'full':full,'validate':lambda _: None}[sys.argv[1]](Path(tmp))
