"""Recreate X230's planted fixture and exercise the independent export on it."""
import ast
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from graph import Graph, MODES, Solution, components, require
from run import HERE, PKG, SCRATCH, export, stock


def test_components():
    # All labelled digraphs on 1 to 4 vertices, including self-loops.
    for n in range(1, 5):
        for bits in range(1 << (n*n)):
            adj = [tuple(v for v in range(n) if bits & (1 << (n*u+v))) for u in range(n)]
            comp, _ = components(adj)
            reach = [{v, *adj[v]} for v in range(n)]
            for v in range(n):
                for u in range(n):
                    if v in reach[u]:
                        reach[u].update(reach[v])
            for u in range(n):
                for v in reach[u]:
                    require(comp[v] <= comp[u] and (comp[v] == comp[u]) == (u in reach[v]),
                            'component test failed')
    print('SCC and ordering passed on all digraphs through 4 vertices', flush=True)


def literal(file, key):
    code = ast.parse(file.read_text())
    node, = [st.value for st in code.body if isinstance(st, ast.Assign)
             and any(isinstance(t, ast.Name) and t.id == key for t in st.targets)]
    return ast.literal_eval(node)


def compile_fixture(d, env, sources):
    for mod, text in sources.items():
        path = d / (mod.replace('.', '/') + '.lean')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        subprocess.run(['lean', '-R', d, '-o', path.with_suffix('.olean'), path],
                       env=env, check=True)


def compare(d, env, order, targets):
    # Independent invocations. The stock output is never read by the exporter.
    print('order', order, flush=True)
    modules = ['Lean'] + order
    out = export(d, modules, targets, env)
    g = Graph(out, targets)
    result = d / 'ordinary.out'
    script = d / 'Ordinary.lean'
    header = ''.join(f'import {m}\n' for m in modules)
    template = literal(PKG / 'check.py', 'AXIOMS_LEAN')
    script.write_text(header + template.replace('MODULES', '"' + r'\n'.join(order) + '"')
                      .replace('OUTFILE', f'"{result}"'))
    subprocess.run(['lean', '-R', d, script], check=True, env=env)
    ax, proof = stock(result)
    s = Solution(g, 'lean')
    for i, (n, v) in enumerate(zip(targets, g.roots, strict=True)):
        count, _ = s.walk(i)
        direct, opens = map(s.names, s.sets(v))
        print(n, 'AX', sorted(ax[n][0][1]), 'PROOF', proof.get(n, '-'),
              'fresh', direct, opens, count)
    return g, s, ax, proof


def original(d, env):
    sources = literal(HERE.parent / 'X230/review/probe.py', 'fixture')
    compile_fixture(d, env, sources)
    order = list(sources)[1:]
    hidden = '_private.QS.Lib.Origin.0.Fixture.hidden'
    loop = 'Fixture.Loop'
    targets = [loop, loop + '.bare', loop + '.tagged'] + [f'QS.{k}.proof' for k in 'ABCDE']
    for mods in [order, order[::-1]]:
        g, s, ax, proof = compare(d, env, mods, targets)
        for idx, name in enumerate(targets):
            expected = [hidden] if idx < 6 else ['QS.outside'] if idx == 6 else []
            for mode in MODES:
                sol = s if mode == 'lean' else Solution(g, mode)
                axs, opened = map(sol.names, sol.sets(g.lookup(name)))
                require(opened == expected and axs == (['sorryAx'] if expected else []), name)
            require(ax[name][0][1] == (set() if idx in (1, 7) else {'sorryAx'}), name)
            if idx >= 3:
                require(proof[name] == ([hidden] if idx < 6 else []), name)
        for name in [loop + '.bare', 'QS.D.proof']:
            print(s.path(g.lookup(name), g.lookup('sorryAx')))
        require(g.entries[g.lookup('QS.outside')].module == 'Other', 'external owner')
        require(sum(v in g.private for v in s.open_ids) == 1, 'private direct placeholder')


def extra(d, env):
    # These files are independent siblings. The last occurrence of the theorem
    # supplies its value, while stock extension lookup uses the first owner.
    compile_fixture(d, env, {
        'QS.Lib.Good': '''module
public theorem Fixture.dual : True := True.intro
''',
        'QS.Lib.Bad': '''module
import QS.Lib.Origin
public theorem Fixture.dual : True := Fixture.exposed
''',
        'QS.Lib.More': '''module
public import QS.Lib.Origin
public section
namespace Fixture
opaque sealedProof : True := exposed
theorem viaOpaque : True := sealedProof
mutual
  inductive First : Prop where
    | mk : First
  inductive Second : Prop where
    | mk (h : exposed = exposed) : Second
end
mutual
  def even : Nat → Bool
    | 0 => true
    | n+1 => odd n
  def odd : Nat → Bool
    | 0 => false
    | n+1 => even n
end
end Fixture
''',
    })
    sibs = ['QS.Lib.Good', 'QS.Lib.Bad']
    targets = ['Fixture.' + n for n in ['dual', 'viaOpaque', 'First', 'Second', 'even']]
    for pair in [sibs, sibs[::-1]]:
        g, s, ax, _ = compare(d, env, pair + ['QS.Lib.More'], targets)
        v, opaque, first, second, even = g.roots
        expanded, groups, variants = (Solution(g, mode) for mode in MODES[1:])
        require(g.alts[v][0].module == pair[0] and g.entries[v].module == pair[1], 'owner')
        require(len(ax[targets[0]]) == 2 and
                all(bool(a) == (pair[0] == sibs[1]) for _, a in ax[targets[0]]), 'AX owner')
        require(bool(s.sets(v)[1]) == (pair[1] == sibs[1]) and variants.sets(v)[1], 'choice')
        require(g.entries[g.lookup('Fixture.sealedProof')].kind == 'opaque' and
                s.sets(opaque)[1], 'opaque body')
        require(not s.sets(first)[1] and s.sets(second)[1] and expanded.sets(first)[1],
                'mutual inductives')
        require(g.entries[even].batches[3] and not groups.sets(even)[1], 'mutual definitions')
        print('selected', pair[1], 'all occurrences', variants.names(variants.sets(v)[0]),
              'expanded First', expanded.names(expanded.sets(first)[0]),
              'even.all', groups.names(g.entries[even].batches[3]))


def main():
    require(Path.cwd() == PKG, 'run in lean-pressure')
    test_components()
    SCRATCH.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=SCRATCH) as tmp:
        d = Path(tmp)
        env = dict(os.environ, LEAN_PATH=tmp + os.pathsep + os.environ['LEAN_PATH'])
        export(d, ['Init'], ['Fixture.missing'], env, expect_error='unresolved dependency')
        original(d, env)
        extra(d, env)
    print('controls passed')


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as e:
        print('unfinished, child exit', e.returncode, file=sys.stderr)
        sys.exit(3)
