# Last updated 2026-11-27 02:15 by X47
"""Read the exact finite-field DRL basis of a thick edge and measure the surviving boundary class."""
import argparse
import hashlib
import time

from qslib import msolve, singular

def run(args):
    answer = msolve.read_answer(args.answer, mode='g2')
    assert answer.ok and answer.char == 65521
    ring = singular.ring(answer.char, list(answer.variables))
    theta = args.theta
    print('basis size', len(answer.basis), 'hash', hashlib.sha256('\n'.join(answer.basis).encode()).hexdigest(), flush=True)
    print('variables', answer.variables, flush=True)
    script = [
        ring, 'ideal B=' + ',\n'.join(answer.basis) + ';', 'attrib(B,"isSB",1);',
        f'poly mon={theta}^{args.order}; poly residue=reduce(mon,B);',
        singular.emit('residue_terms', 'size(residue)'),
        singular.emit('residue', 'string(residue)'),
        singular.emit('dim', 'dim(B)'),
        'write("stdout","residue computed");',
    ]
    for i, factor in enumerate(args.probe):
        script.append(singular.emit(f'test{i}', f'reduce(({factor})*mon,B)==0'))
    if args.colon and not args.pure:
        script += [
            'option(redSB); ideal A=std(quotient(B,ideal(mon)));',
            singular.emit('colon_dimension', 'dim(A)'), singular.emit('colon_size', 'size(A)'),
            f'write("{args.colon}","ideal A="+string(A)+";");',
        ]
    if args.pure:
        script += [
            'ideal pure=0; ideal M=ideal(mon); attrib(M,"isSB",1); int n=0; int j; poly f;',
            'for(j=1;j<=size(B);j++){ f=B[j]; if(reduce(f,M)==0){n++;pure[n]=f/mon;}}',
            'option(redSB); ideal lower=std(pure);',
            singular.emit('pure_count','n'), singular.emit('pure_dim','dim(lower)'), singular.emit('pure_size','size(lower)'),
            f'write("{args.pure}","ideal lower="+string(lower)+";");',
        ]
    start = time.monotonic()
    ans = singular.run('\n'.join(script), timeout=args.seconds, max_rss_gb=args.gb)
    print(ans.summary(), flush=True)
    if ans.ok:
        print(ans.values, flush=True)
    else:
        print('reason', ans.reason, 'tail', ans.output[-1200:], flush=True)
        raise SystemExit(3)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('answer')
    parser.add_argument('theta')
    parser.add_argument('order', type=int)
    parser.add_argument('--probe', action='append', default=[])
    parser.add_argument('--colon')
    parser.add_argument('--pure')
    parser.add_argument('--seconds', type=int, default=80)
    parser.add_argument('--gb', type=float, default=2.6)
    run(parser.parse_args())
