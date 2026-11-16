"""M22 route 4: exact-Q certificate on a fixed second jet with non-zero strain off the helical hypersurface:
1 lies in the ideal of the stage-L compatibility equations with the conditions W = 0 along the line.
  export: build over Q, write a Singular script computing  matrix T = lift(I, ideal(1)).
  verify: parse Singular's output and check  sum_i T[i] * E_i == 1  exactly with python-flint (independent of Singular).
Usage:
   swarm/sw run M22 swarm/M22/slice_cert_w.py export 9 1,1,1,1,1 swarm/M22/runs/certw_11111_L9
   taskset -c 12-15 timeout 600 Singular -q swarm/M22/runs/certw_11111_L9.sing > swarm/M22/runs/certw_11111_L9.out
   swarm/sw run M22 swarm/M22/slice_cert_w.py verify 9 1,1,1,1,1 swarm/M22/runs/certw_11111_L9
"""
import sys, json, re
sys.path.insert(0, 'swarm/M22')
from wline_model import build
from slice_cert import qstr


def main():
    mode, L, pars, stem = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(','), sys.argv[4]
    M = build(L, pars, 0, 'all', False, verbose=False)
    names = list(M.names); C = M.ctx
    eqs = [e for e in M.eqs if e]
    const = [e for e in eqs if e.is_constant()]
    active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
    vs = [names[j] for j in active] or ['dummy']
    if mode == 'export':
        if const:
            print('a non-zero constant equation appears during the exact elimination over Q:', const[0],
                  '-> the ideal is (1) without any solver'); return
        txt = ('ring r=0,(%s),dp;\nideal I=%s;\nmatrix T=lift(I,ideal(1));\nint i;\n'
               'for(i=1;i<=nrows(T);i++){print("ENTRY");i;print(string(T[i,1]));}\nquit;\n'
               % (','.join(vs), ',\n'.join(qstr(e, names) for e in eqs)))
        open(stem + '.sing', 'w').write(txt)
        print('written', stem + '.sing', 'variables', vs, 'equations', len(eqs)); return
    from flint import fmpq
    out = open(stem + '.out').read().split('\n')
    T = {}; k = 0
    while k < len(out):
        if out[k].strip() == 'ENTRY':
            T[int(out[k + 1])] = out[k + 2].strip(); k += 3
        else:
            k += 1
    env = {n: C.gen(names.index(n)) for n in vs if n != 'dummy'}

    def parse(s):
        if s in ('0', ''):
            return C.constant(0)
        s2 = re.sub(r'(?<![\w.])(\d+)/(\d+)', r'Q(\1,\2)', s)
        s2 = re.sub(r'(?<![\w.,(^])(\d+)(?![\d,)])', r'Q(\1,1)', s2)
        return eval(s2.replace('^', '**'), {'Q': lambda a, b: C.constant(fmpq(a, b)), **env})
    acc = C.constant(0); nz = 0; terms = 0
    for i, e in enumerate(eqs, start=1):
        c = T.get(i, '0')
        if c not in ('0', ''):
            q = parse(c); acc += q * e; nz += 1; terms += len(q)
    ok = (acc - 1) == 0
    print(f'stage {L} pars {pars}: {len(eqs)} equations in {vs}; multipliers used {nz} ({terms} terms); '
          f'sum_i T_i E_i == 1 over Q: {bool(ok)}')
    print('CERTIFICATE', 'PASSED' if ok else 'FAILED')
    json.dump(dict(stage=L, pars=pars, variables=vs, equations=len(eqs), multipliers=nz, multiplier_terms=terms,
                   passed=bool(ok)), open(stem + '.verify.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
