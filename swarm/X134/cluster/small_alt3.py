"""Workstation-sized alternative kernel replay for an Alt3 row (W11 by default).

From the checkout root:
  SW_TIMEOUT=2400 LEAN_NUM_THREADS=1 swarm/sw lean X134 lake env python3 ../swarm/X134/cluster/small_alt3.py W11

Uses nine already-checked prefix groups. Other image products are recomputed in
two-monomial intervals. Every emitted file stays under lean/scratch/X134.
"""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

lean = Path(__file__).resolve().parents[3] / 'lean'
sys.path.insert(0, str(lean / 'gen'))
import series_replay as sr

base = 'M155Alt3FiniteSeries'
row = sys.argv[1] if len(sys.argv) > 1 else 'W11'
assert row in ['W11', *sr.ROWS]
original = base + row + 'Replay'
trial = base + row + 'Narrow'
directory = lean / 'scratch/X134' / ('small_alt3_' + row)
sr.LEAN = directory
for kind in ('Data', 'Proofs', 'Lib'):
    (directory / 'QS' / kind).mkdir(parents=True, exist_ok=True)


class SmallWriter(sr.Writer):
    def write(self, kind, module, imports, lines, **kwargs):
        def rename(value):
            return value.replace(original, trial).replace(base+'ReplayPrefixes.plan', base+'NarrowPrefixes.plan')
        imports = ['QS.Proofs.'+base+'NarrowPrefixes' if m == 'QS.Proofs.'+base+'ReplayPrefixes' else rename(m)
                   for m in imports]
        super().write(kind, rename(module), imports, [rename(line) for line in lines], **kwargs)


writer = SmallWriter()
prefixes = [base+'ReplayPrefixes'+str(i) for i in range(9)]
context = 'QS.Cert.Place.'+base+'ReplayContext.ctx'
images = 'QS.Cert.Place.'+base+'ReplayPowers.operands'
values = sr.join('QS.Cert.Place.'+name+'.values' for name in prefixes)
plan = f'''noncomputable def plan : PrefixPlan {context} where
  front := {images}.take 4
  back := {images}.drop 4
  modulus := 4294967296
  modulus_eq := rfl
  values := List.flatten {values}'''
writer.write('Proofs', base+'NarrowPrefixes', ['QS.Proofs.'+m for m in prefixes], [plan])
sr.chunks(writer, base, row, chunk=2, per=8)
# Split late interval decisions into separate modules. The complete W11 group at
# source position 128 reached the 6 GiB memory cap when all eight shared one file.
for proof in (directory / 'QS/Proofs').glob(trial+'[0-9]*.lean'):
    suffix = proof.stem.removeprefix(trial)
    if not suffix.isdigit() or int(suffix) < 8:
        continue
    source = proof.read_text()
    parts = re.split(r'(?=^-- Each interval)', source, flags=re.M)
    if len(parts) == 1:
        continue
    header, *steps = parts
    steps[-1], assembly = steps[-1].split('theorem block :')
    imports, body = header.split('@[expose]', 1)
    children = []
    for step in steps:
        start = re.search(r'^theorem s(\d+)', step, re.M)[1]
        child = proof.stem+'TheoremAtomic'+start
        children.append('public import QS.Proofs.'+child)
        footer = 'end\n\nend QS.Cert.Place.'+proof.stem+'\n'
        proof.with_name(child+'.lean').write_text(header+step+footer)
    proof.write_text(imports+'\n'.join(children)+'\n\n@[expose]'+body+'theorem block :'+assembly)

# At the two-monomial interval starting at term 132, checking term products
# against a materialized window is substantially smaller than reducing the
# complete sum. Cache one additional image-power product per nonzero byte.
if row == 'W11':
    digit_module = 'QS.Lib.X134Digits'
    shutil.copyfile(Path(__file__).with_name('Alt3Digits.lean'), directory/'QS/Lib/X134Digits.lean')
    tail = base+'W11Tail'
    data_module = tail+'Data'
    known = {}
    for fragment in prefixes:
        for code in re.findall(r'^def p(\d+) :', (sr.DATA/(fragment+'.lean')).read_text(), re.M):
            known[int(code)] = ('QS.Cert.Data.'+fragment+'.p'+code,
                                'QS.Cert.Place.'+fragment+'.p'+code+'.check', fragment)
    keys = sorted({m for _, m in sr.read_row(base, row)[1][132:]})
    steps = {}

    def collect(code):
        if code == 0 or code in steps:
            return
        if code in known:
            steps[code] = None
            return
        j = (code.bit_length()-1)//8
        low, e = code%(256**j), code//(256**j)
        collect(low)
        steps[code] = (low, j, e)

    for code in keys:
        collect(code)
    indices = {code:i for i, code in enumerate(steps)}
    data = ['set_option maxRecDepth 100000']
    frozen_images = 'QS.Cert.Data.'+base+'ReplayPowers.windowImages'
    for code, step in steps.items():
        if step is not None:
            data.append(f'def w{indices[code]} : Window := SeriesWitness.unpack (eval% SeriesWitness.pack '
                        f'(SeriesWitness.evalTerm {frozen_images} 1 (1,nat_lit {code})))')
    writer.write('Data', data_module, ['QS.Data.'+base+'ReplayPowers'], data, native=True)
    results = {}
    for code, step in steps.items():
        i = indices[code]
        module = tail+'P'+str(i)
        if step is None:
            value, old, fragment = known[code]
            imports = ['QS.Proofs.'+fragment, digit_module]
            proof = f'(LowDigits.short ({images}.take 4) ({images}.drop 4) (nat_lit {code}) _ (by decide +kernel)).trans {old}'
        else:
            low, j, e = step
            value = 'QS.Cert.Data.'+data_module+'.w'+str(i)
            imports = ['QS.Data.'+data_module, 'QS.Proofs.'+base+'ReplayPowers', digit_module]
            before, checked = results.get(low, ('(.single 0 .one)', 'rfl'))
            if low:
                imports.append('QS.Proofs.'+tail+'P'+str(indices[low]))
            image = f'QS.Cert.Place.{base}ReplayPowers.image{j}'
            proof = (f'LowDigits.extendLast ({images}.take {j}) {image} ({images}.drop {j+1}) '
                     f'(nat_lit {code}) (nat_lit {low}) {e} (some (.single 0 .one)) {before} {value} '
                     + '(by decide +kernel) '*5 + f'{checked} (sameWindow _ _ (by decide +kernel))')
        theorem = (f'-- Check one multiplication of a materialized partial monomial.\n'
                   f'set_option maxHeartbeats 8000000 in\ntheorem checked : evalDigits {images} '
                   f'(nat_lit {code}) (some (.single 0 .one)) = some {value} :=\n  {proof}')
        writer.write('Proofs', module, imports, ['noncomputable section', 'set_option maxRecDepth 32000', theorem, 'end'])
        results[code] = (value, 'QS.Cert.Place.'+module+'.checked')
    checks = sr.join(f'(⟨nat_lit {code}, {results[code][0]}, {results[code][1]}⟩ : PrefixValue {images})'
                     for code in keys)
    final_plan = (f'noncomputable def plan : PrefixPlan {context} where\n  front := {images}\n  back := []'
                  f'\n  modulus := 256 ^ {images}.length\n  modulus_eq := rfl\n  values := {checks}')
    writer.write('Proofs', tail, ['QS.Proofs.'+tail+'P'+str(indices[c]) for c in keys], [final_plan])
    for start in range(132, 148, 2):
        name = trial+str(start//16)+'TheoremAtomic'+str(start)+'.lean'
        proof = directory/'QS/Proofs'/name
        proof.write_text(proof.read_text().replace(base+'NarrowPrefixes', tail))

prop = base+row+'Accept'
target = 'X134'+row+'Accept'
writer.write('Proofs', target, ['QS.Statements.'+prop, 'QS.Proofs.'+trial],
             [f'theorem {prop}.proof : QS.{prop} := QS.Cert.Place.{trial}.accepted'],
             ns='QS', opens='QS.Cert')

output = directory / 'compiled'
output.mkdir(exist_ok=True)
stage = directory / 'stage'
env = dict(os.environ, LEAN_PATH=str(output)+':'+os.environ['LEAN_PATH'])
built = set()


def compile_module(module):
    if module in built:
        return
    relative = Path(*module.split('.'))
    source = directory / relative.with_suffix('.lean')
    if not source.exists():
        return
    body = source.read_text()
    for dep in re.findall(r'^(?:public )?import (QS\.[\w.]+)', body, re.M):
        compile_module(dep)
        if dep in built:
            body = body.replace('import '+dep+'\n', 'import X134Temp.'+dep+'\n')
    compiled = output / 'X134Temp' / relative.with_suffix('.olean')
    compiled.parent.mkdir(parents=True, exist_ok=True)
    staged = stage / 'X134Temp' / relative.with_suffix('.lean')
    staged.parent.mkdir(parents=True, exist_ok=True)
    staged.write_text(body)
    start = time.monotonic()
    subprocess.run(['lean', '--root='+str(stage), '-o', str(compiled), str(staged)], env=env, check=True)
    print(f'{module} {time.monotonic()-start:.2f}s', flush=True)
    built.add(module)


if '--emit-only' not in sys.argv:
    compile_module('QS.Proofs.'+target)
    axioms = directory/'Axioms.lean'
    axioms.write_text(f'module\nimport X134Temp.QS.Proofs.{target}\n#print axioms QS.{prop}.proof\n')
    subprocess.run(['lean', str(axioms)], env=env, check=True)
