"""From the project root, verify the freeze and prepare the comparator inputs."""
import json
import re
import sys
from pathlib import Path
p = Path('lean-pressure')
sys.path.insert(0, str(p))
import check
out, names = Path(sys.argv[1]), sys.argv[2:]
if len(names) != len(set(names)) or not all(re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', n) for n in names):
    sys.exit("Use distinct statement names without the QS namespace or .proof suffix.")
rows, problems = check.read_register(p)
if problems:
    sys.exit(problems)
graph = check.import_graph(p, check.project_files(p))
frozen = []
for mod in sorted(check.closure(graph, ['QS.Statements.' + n for n in names])):
    f = check.file_of(mod)
    if not mod.startswith(('QS.Statements.', 'QS.Defs.')):
        sys.exit("Inspect additional statement input " + f)
    r = rows.get(f)
    if not r or r['state'] != 'frozen' or r['sha'] != check.sha256(p/f):
        sys.exit("Statement or definition lacks matching freeze: " + f)
    frozen.append(r['sha'] + '  ' + f)
(out/'SHA256SUMS').write_text('\n'.join(frozen) + '\n')
for n in names:
    if 'QS.Proofs.' + n not in graph:
        sys.exit("Missing proof module for " + n)
challenge = 'module\n' + ''.join(f'public import QS.Statements.{n}\n' for n in names)
challenge += '\n' + ''.join(f'public theorem QS.{n}.proof : QS.{n} := sorry\n' for n in names)
solution = 'module\n' + ''.join(f'public import QS.Proofs.{n}\n' for n in names)
(out/'ReplayChallenge.lean').write_text(challenge)
(out/'ReplaySolution.lean').write_text(solution)
(out/'comparator.json').write_text(json.dumps({
    'challenge_module': 'QS.Tests.ReplayChallenge',
    'solution_module': 'QS.Tests.ReplaySolution',
    'theorem_names': [f'QS.{n}.proof' for n in names],
    'permitted_axioms': ['propext','Quot.sound','Classical.choice']
}, indent=2) + '\n')
print(len(frozen), 'frozen inputs,', len(names), 'proofs')
