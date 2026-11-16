"""Clear known s denominators for the a=0 one-parameter line.

Output is equivalent to the source ONLY after inverting s.  Use with
parameter_eliminate.py --parameters s --mode generic, which works in
Q(s), or reinsert s*iv_s-1 before a full-line polynomial computation.
Every Laurent rewrite is checked in the original localized ring.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

from flint import fmpq_mpoly, fmpq_mpoly_ctx
from compact_model import compact, write_model
from artifacts import equations, read_json
from model import laurent_reduce


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source', nargs='?', default='swarm/X29/runs/a0_s_Q_L10.json')
    ap.add_argument('--tag', default='restart_cert_a0_s_L10_generic')
    args = ap.parse_args()
    assert re.fullmatch(r'restart_cert_[A-Za-z0-9_.-]+', args.tag)
    assert Path(args.source).resolve().is_relative_to(Path('swarm/X29').resolve())
    original = read_json(args.source)
    assert original['prime'] == 0
    assert original['invariant_chart']['physical_low_map'] == {
        'a':'0','h':'1','k':'1','r':'2','t':'2*s - 2'}
    data = compact(original)
    names = data['variables']
    assert set(names) == {'s','iv_s','k3v0','k3v2','k3v3','k4v0','k4v4'}
    C = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    si, ii = names.index('s'), names.index('iv_s')
    s, iv = C.gen(si), C.gen(ii)
    output_names = [name for name in names if name != 'iv_s']
    D = fmpq_mpoly_ctx.get(output_names, ordering='degrevlex')
    out = []
    audits = []
    for index, text in enumerate(equations(data)):
        f = fmpq_mpoly(text, C)
        terms = {}
        for mon, coeff in f.to_dict().items():
            new = list(mon)
            new[si] -= new[ii]
            new[ii] = 0
            key = tuple(new)
            terms[key] = terms.get(key, 0)+coeff
        terms = {m:c for m,c in terms.items() if c}
        if not terms:
            assert not laurent_reduce(f, [(si,ii)], C)
            audits.append(dict(source_equation_index=index, zero_in_localization=True))
            continue
        # The signed shift can remove a common s factor as well as clear
        # a denominator, since s is an explicit unit in the source.
        shift = int(-min(mon[si] for mon in terms))
        shifted = {}
        for mon, coeff in terms.items():
            new = list(mon)
            new[si] += shift
            assert min(new) >= 0
            shifted[tuple(new)] = coeff
        g = C.from_dict(shifted)
        factor = s**shift if shift >= 0 else iv**(-shift)
        assert not laurent_reduce(g-factor*f, [(si,ii)], C)
        newterms = {tuple(m[j] for j in range(len(names)) if j != ii):c
                    for m,c in g.to_dict().items()}
        output = D.from_dict(newterms)
        out.append(str(output))
        audits.append(dict(source_equation_index=index, source_terms=len(f),
                           output_terms=len(output), multiply_by_s_power=shift,
                           exact_Laurent_pullback_verified=True))
    chart = dict(data['invariant_chart'])
    chart['inverse_relations_implemented_in_coefficient_field'] = ['s*iv_s=1']
    chart['inverse_relations'] = []
    output = dict(prime=0, variables=output_names, equations=out, ranktwo='-4',
                  stage=original['stage'], invariant_chart=chart,
                  required_coefficient_field='Q(s), with s invertible',
                  generic_only_scope=(
                      'The absent inverse coordinate has been eliminated in Q[s,s^-1]. '
                      'For polynomial full-line use add s*iv_s-1. No statement at s=0.'),
                  source_model=args.source,
                  source_sha256=hashlib.sha256(Path(args.source).read_bytes()).hexdigest(),
                  constant_compaction=data['compaction'], Laurent_audits=audits)
    stem = Path('swarm/X29/runs')/args.tag
    write_model(output, stem)
    print(json.dumps(dict(output=str(stem)+'.json', high_variables=len(output_names)-1,
                          equations=len(out), terms=sum(a.get('output_terms',0) for a in audits),
                          all_localized_identities_verified=True)), flush=True)


if __name__ == '__main__':
    main()
