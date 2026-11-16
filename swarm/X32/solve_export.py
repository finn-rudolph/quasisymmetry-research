"""Canonicalize/saturate an X32 export and run bounded msolve.

Run only through swarm/sw run X32.  No additional low or high jet
coefficient is fixed.  Characteristic-zero models may be reduced modulo
a specified prime; already modular models cannot change characteristic.
"""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import subprocess
import sys
import time

from flint import fmpq_mpoly, fmpq_mpoly_ctx, nmod_mpoly_ctx


ROOT = Path('swarm/X32')
CHUNK = 1400000
ORIGIN = (0, 0, 0)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def bounded_write(path, data):
    if isinstance(data, str): data = data.encode()
    assert len(data) < 1900000, ('artifact too large', str(path), len(data))
    Path(path).write_bytes(data)


def chunks(stem, kind, data):
    paths = []
    for j, start in enumerate(range(0, max(1, len(data)), CHUNK)):
        path = Path(str(stem) + f'.{kind}.part{j:04d}.txt')
        bounded_write(path, data[start:start+CHUNK])
        paths.append(str(path))
    return paths


def parse_input(data):
    names, characteristic, remainder = data.decode().split('\n', 2)
    names = [name.strip() for name in names.split(',')]
    assert len(set(names)) == len(names)
    assert names and all(re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', n) for n in names)
    equations = [f.strip() for f in remainder.strip().split(',') if f.strip()]
    assert equations
    return names, int(characteristic), equations


def read_saved_jet(model):
    stem = model.with_suffix('')
    paths = sorted(stem.parent.glob(stem.name + '.jet*.json.gz'),
                   key=lambda p: int(re.search(r'\.jet(\d+)\.json\.gz$', p.name)[1]))
    if not paths:
        raise ValueError('Saturation requires matching --savejet .jetN.json.gz files')
    pieces = []
    records = []
    for path in paths:
        blob = path.read_bytes()
        records.append(dict(path=str(path), sha256=digest(blob), bytes=len(blob)))
        pieces.append(gzip.decompress(blob).decode())
    return json.loads(''.join(pieces)), records


def low_guard_polynomials(metadata, jet, ctx):
    """Differentiate low B directly and reconstruct normalized strain."""
    # Cart supplies only coefficient descriptors.  No other lane is run.
    sys.path.insert(0, 'swarm/M19')
    from cart import Cart
    S = Cart(int(metadata['target']), p=None)
    assert len(jet['X']) == len(S.cols)
    z, one = ctx.constant(0), ctx.constant(1)
    B = [{}, {}, {}]
    p, profiles = {}, {'c':{}, 'd':{}}
    for i, (kind, level, component, index) in enumerate(S.cols):
        if kind == 'B' and level <= 3:
            value = fmpq_mpoly(jet['X'][i], ctx)
            if value: B[component][tuple(S.R.mons[index])] = value
        elif kind == 'p' and level <= 2:
            p[tuple(S.R.mons[index])] = fmpq_mpoly(jet['X'][i],ctx)
        elif kind in profiles and level <= 2:
            profiles[kind][index] = fmpq_mpoly(jet['X'][i],ctx)

    def add(*fields):
        out = {}
        for field in fields:
            for m, value in field.items(): out[m] = out.get(m, z) + value
        return {m:v for m,v in out.items() if v}

    def mul(f, g, degree):
        out = {}
        for m, a in f.items():
            for n, b in g.items():
                k = tuple(m[j]+n[j] for j in range(3))
                if sum(k) <= degree: out[k] = out.get(k, z) + a*b
        return {m:v for m,v in out.items() if v}

    def derivative(f, axis):
        out = {}
        for m, value in f.items():
            if m[axis]:
                k = list(m); k[axis] -= 1
                out[tuple(k)] = value*m[axis]
        return out

    assert [b.get(ORIGIN,z) for b in B] == [z,z,one], 'Requires B0=e_z'
    F = add(*(mul(b,b,2) for b in B))
    gradF = [derivative(F,j) for j in range(3)]
    G = add(*(mul(B[j],gradF[j],1) for j in range(3)))
    dF = [field.get(ORIGIN,z) for field in gradF]
    dG = [derivative(G,j).get(ORIGIN,z) for j in range(3)]
    W = dF[0]*dG[1] - dF[1]*dG[0]
    delta = B[2].get((1,0,0),z)
    alpha = B[0].get((0,1,0),z)
    bzyz = B[2].get((0,1,1),z)
    assert dF == [2*delta,z,z]
    difference = W - 4*delta*(alpha*(2*delta+1)+bzyz)
    source_prime = int(metadata['prime'])
    if source_prime:
        # Saved modular coefficients are canonical integer representatives;
        # their low normal-form identities hold in F_p, not literally in Q.
        assert all(int(v.numerator)*pow(int(v.denominator),-1,source_prime)%source_prime == 0
                   for v in difference.to_dict().values()), 'Independent modular rank formula mismatch'
    else:
        assert not difference, 'Independent rational rank formula mismatch'
    c = profiles['c'][0]
    assert c.is_constant() and c, 'C0 must be a fixed nonzero rational'
    cvalue = next(iter(c.to_dict().values()))
    gamma = B[1].get((1,0,0),z)
    r, q = 2*p.get((2,0,0),z), 2*p.get((0,2,0),z)
    c1, d = profiles['c'].get(1,z), profiles['d'].get(0,z)
    strain = (c*(alpha+gamma)+q-r+delta+(c1-d)/cvalue)/2
    return {'rank':W,'strain':strain}, dict(
        rank=dict(formula='B0 dot (grad F cross grad(B.grad F))',
                  normal_form_formula='4*delta*(alpha*(2*delta+1)+Bz_yz_coefficient)',
                  independent_normal_form_crosscheck=True, low_expression=str(W),
                  no_W_value_fixed=True),
        strain=dict(formula='(c*(alpha+gamma)+q-r+delta+(c1-d)/c)/2',
                    tensor='[[0,t,0],[t,0,0],[0,0,0]]',low_expression=str(strain),
                    normalization='a_prime/a=(C_prime-D)/C; strain=sym Du-kappa sym(u tensor dp)'))


def polynomial_text(polynomial, names, prime):
    terms = []
    for monomial, coefficient in polynomial.to_dict().items():
        if prime:
            coefficient = int(coefficient) % prime
        factors = [str(coefficient)]
        for name, power in zip(names, monomial):
            if power: factors.append(name if power == 1 else name+'^'+str(power))
        terms.append('*'.join(factors))
    return '+'.join(terms).replace('+-','-') or '0'


def prepare(model, prime=None, saturate=''):
    metadata_blob = model.read_bytes()
    metadata = json.loads(metadata_blob)
    input_records = []
    source_pieces = []
    for item in metadata['input_parts']:
        path = Path(item)
        blob = path.read_bytes()
        source_pieces.append(blob)
        input_records.append(dict(path=str(path), bytes=len(blob), sha256=digest(blob)))
    source = b''.join(source_pieces)
    names, source_prime, equation_texts = parse_input(source)
    assert source_prime == int(metadata['prime'])
    assert names == metadata['variables']
    prime = source_prime if prime is None else prime
    if source_prime not in (0,prime):
        raise ValueError('Cannot change characteristic of an already modular model')
    if prime < 0 or prime in (1,2):
        raise ValueError('Use characteristic zero or an odd prime')
    selected_guards = [s for s in saturate.split(',') if s]
    if len(selected_guards)!=len(set(selected_guards)) or not set(selected_guards)<={'rank','strain'}:
        raise ValueError('Select --saturate rank, strain, or rank,strain')
    jet_records, guard_record = [], None
    if selected_guards:
        if not int(metadata['stage']) >= 3: raise ValueError('Rank guard needs stage >=3')
        from fractions import Fraction
        if not Fraction(metadata['pars'][0]):
            raise ValueError('The stated W rank-two equivalence requires C0 != 0')
        jet, jet_records = read_saved_jet(model)
        names = list(dict.fromkeys(names + jet['names'] + metadata.get('free',[])))
        inverse_name = 'ivGuard'
        if inverse_name in names: raise ValueError('Fresh inverse variable ivGuard is already present')
        names.append(inverse_name)
    else:
        names = list(dict.fromkeys(names + metadata.get('free',[])))
    CQ = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    polynomials = [fmpq_mpoly(text,CQ) for text in equation_texts]
    if selected_guards:
        guards, guard_record = low_guard_polynomials(metadata, jet, CQ)
        product = CQ.constant(1)
        for name in selected_guards: product *= guards[name]
        guard_record['selected'] = selected_guards
        guard_record['inverse_variable'] = inverse_name
        guard_record['product_expression'] = str(product)
        guard_record['note'] = 'Rank guard already contains delta; no separate delta inversion is needed.'
        polynomials.append(CQ.gen(names.index(inverse_name))*product - 1)

    if prime:
        C = nmod_mpoly_ctx.get(names, prime, ordering='degrevlex')
        reduced = []
        for polynomial in polynomials:
            terms = {}
            for m,c in polynomial.to_dict().items():
                den = int(c.denominator) % prime
                if not den: raise ValueError('Input denominator vanishes at requested prime')
                terms[m] = int(c.numerator) * pow(den,-1,prime) % prime
            reduced.append(C.from_dict(terms))
        polynomials = reduced
    else:
        C = CQ

    # Retain requested projection coordinates even if the ideal is independent
    # of them, but omit unrelated high-tail names absent from all equations.
    active = {names.index(n) for n in metadata.get('free',[])}
    for polynomial in polynomials:
        active.update(j for j,d in enumerate(polynomial.degrees()) if d>0)
    if not active: active.add(0)
    indices = sorted(active)
    short_names = [names[j] for j in indices]
    D = (nmod_mpoly_ctx.get(short_names,prime,ordering='degrevlex') if prime else
         fmpq_mpoly_ctx.get(short_names,ordering='degrevlex'))
    polynomials = [D.from_dict({tuple(m[j] for j in indices):c
                                for m,c in f.to_dict().items()}) for f in polynomials if f]
    if not polynomials: polynomials = [D.constant(0)]
    texts = [polynomial_text(f,short_names,prime) for f in polynomials]
    # Reparse the literal emitted input, in Q and then reduce.  This checks the
    # output coefficient bounds and prevents reliance on msolve's large-int parser.
    auditQ = fmpq_mpoly_ctx.get(short_names,ordering='degrevlex')
    for f,text in zip(polynomials,texts):
        assert '(' not in text and ')' not in text
        parsed = fmpq_mpoly(text,auditQ)
        terms = parsed.to_dict()
        if prime:
            assert all(int(c.denominator)==1 and 0<=int(c.numerator)<prime for c in terms.values())
            terms = {m:int(c.numerator) for m,c in terms.items()}
        assert D.from_dict(terms) == f
    prepared = (','.join(short_names)+'\n'+str(prime)+'\n'+',\n'.join(texts)+'\n').encode()
    record = dict(model=str(model),model_sha256=digest(metadata_blob),
                  source_characteristic=source_prime,solver_characteristic=prime,
                  source_input_parts=input_records,source_input_sha256=digest(source),
                  source_jet_parts=jet_records,stage=metadata['stage'],target=metadata['target'],
                  pars=metadata['pars'],free=metadata.get('free',[]),
                  saturated_rank_two='rank' in selected_guards,
                  saturated_nonzero_normalized_strain='strain' in selected_guards,
                  guard_data=guard_record,
                  variables=short_names,equations=len(polynomials),
                  source_scope=metadata.get('coverage'),
                  prepared_input_sha256=digest(prepared),prepared_input_bytes=len(prepared),
                  all_polynomials_expanded=True,modular_coefficients_canonical=bool(prime),
                  literal_input_reparse_passed=True,no_additional_slices=True)
    return prepared,record


def child_limits():
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    soft,hard = resource.getrlimit(resource.RLIMIT_FSIZE)
    cap = 64*1024*1024
    if hard != resource.RLIM_INFINITY: cap=min(cap,hard)
    if soft != resource.RLIM_INFINITY: cap=min(cap,soft)
    resource.setrlimit(resource.RLIMIT_FSIZE,(cap,cap))


def read_fd(fd):
    os.lseek(fd,0,os.SEEK_SET)
    pieces=[]
    while True:
        block=os.read(fd,CHUNK)
        if not block: break
        pieces.append(block)
    return b''.join(pieces)


def run_solver(prepared,stem,seconds,prime,groebner=1,threads=6,pair_cap=None):
    assert groebner in (1,2)
    descriptors=[]
    try:
        for label in ('input','answer','diagnostics'):
            descriptors.append(os.memfd_create('X32_msolve_'+label,flags=0))
        infd,outfd,logfd=descriptors
        with os.fdopen(os.dup(infd),'wb') as stream: stream.write(prepared)
        os.lseek(infd,0,os.SEEK_SET)
        command=['msolve','-f',f'/proc/self/fd/{infd}','-o',f'/proc/self/fd/{outfd}',
                 '-t',str(threads),'-v','2','-g',str(groebner)]
        if pair_cap is not None: command += ['-m',str(pair_cap)]
        started=time.monotonic();timed_out=False
        print('RUN',json.dumps(dict(command=command,timeout_seconds=seconds)),flush=True)
        try:
            completed=subprocess.run(command,stdout=logfd,stderr=subprocess.STDOUT,
                                     timeout=seconds,pass_fds=tuple(descriptors),preexec_fn=child_limits)
            rc=completed.returncode
        except subprocess.TimeoutExpired:
            rc=124;timed_out=True
        elapsed=time.monotonic()-started
        answer=read_fd(outfd);diagnostics=read_fd(logfd)
        answer_paths=chunks(stem,'answer',answer)
        log_paths=chunks(stem,'solver',diagnostics)
        text=answer.decode(errors='replace')
        body=''.join(line.strip() for line in text.splitlines() if not line.lstrip().startswith('#'))
        body=re.sub(r'\s+','',body)
        characteristic=re.search(r'field characteristic:\s*(\d+)',text)
        expected_header=bool(characteristic and int(characteristic[1])==prime)
        expected_basis=bool(expected_header and re.fullmatch(r'\[.*\]:?',body))
        unit=bool(rc==0 and not timed_out and expected_basis and re.fullmatch(r'\[1\]:?',body))
        if unit: outcome='completed_unit_ideal'
        elif timed_out: outcome='timeout_no_decision'
        elif rc!=0: outcome='solver_failure_no_decision'
        elif expected_basis: outcome=('completed_nonunit_leading_basis' if groebner==1 else
                                     'completed_nonunit_full_basis')
        else: outcome='unexpected_output_no_decision'
        return dict(command=command,threads=threads,groebner_output=groebner,pair_cap=pair_cap,timeout_seconds=seconds,returncode=rc,
                    timed_out=timed_out,seconds=elapsed,outcome=outcome,
                    expected_completed_basis_format=bool(rc==0 and expected_basis),
                    unit_ideal_certified=unit,answer_parts=answer_paths,diagnostic_parts=log_paths,
                    answer_sha256=digest(answer),answer_bytes=len(answer),
                    diagnostic_sha256=digest(diagnostics),diagnostic_bytes=len(diagnostics),
                    inherited_affinity=sorted(os.sched_getaffinity(0)),
                    memory_limit_inherited=True)
    finally:
        for fd in descriptors: os.close(fd)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('model',type=Path)
    ap.add_argument('--saturate',nargs='?',const='rank',default='',
                    help='Explicit guards: rank (default when flag alone), strain, or rank,strain')
    ap.add_argument('--timeout',type=int,default=60)
    ap.add_argument('--prime',type=int)
    ap.add_argument('--groebner',type=int,choices=[1,2],default=1)
    ap.add_argument('--threads',type=int,default=6)
    ap.add_argument('--pair-cap',type=int)
    ap.add_argument('--tag')
    ap.add_argument('--export-only',action='store_true')
    args=ap.parse_args()
    assert args.model.resolve().is_relative_to(ROOT.resolve())
    assert 1<=args.timeout<=10800
    assert 1<=args.threads<=len(os.sched_getaffinity(0))
    assert args.pair_cap is None or args.pair_cap>=1
    tag=args.tag or args.model.stem+'_solve'+('_sat_'+args.saturate.replace(',','_') if args.saturate else '')
    assert re.fullmatch(r'[A-Za-z0-9_-]+',tag)
    stem=ROOT/'runs'/tag
    prepared,record=prepare(args.model,args.prime,args.saturate)
    record['input_parts']=chunks(stem,'input',prepared)
    manifest=Path(str(stem)+'.manifest.json')
    bounded_write(manifest,json.dumps(record,indent=2)+'\n')
    print('EXPORTED '+str(manifest),flush=True)
    for path in record['input_parts']: print('EXPORTED '+path,flush=True)
    if args.export_only:
        print('EXPORT_ONLY_NO_SOLVER_DECISION',flush=True)
        return
    solver=run_solver(prepared,stem,args.timeout,record['solver_characteristic'],args.groebner,args.threads,args.pair_cap)
    record.update(solver)
    status=Path(str(stem)+'.status.json')
    bounded_write(status,json.dumps(record,indent=2)+'\n')
    print('SOLVER_STATUS',json.dumps(dict(status=str(status),outcome=solver['outcome'],
                                        returncode=solver['returncode'],seconds=solver['seconds'],
                                        unit_ideal_certified=solver['unit_ideal_certified'])),flush=True)


if __name__=='__main__':main()
