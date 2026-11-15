"""Bounded exact Singular elimination for X29 parameter models.

Use through swarm/sw run X29. Modes:
  eliminate: retain low parameters as variables, return their elimination ideal;
  generic:   put low parameters in the rational-function coefficient field.
The latter only tests the generic fiber, and never excludes all special fibers.
No characteristic is changed unless --prime explicitly requests Q reduction.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import subprocess
import sys
import time

sys.path.insert(0, 'swarm/X13')
from artifacts import read_json, equations

ROOT = Path('swarm/X29').resolve()


def own(path):
    p = Path(path)
    if not p.resolve().is_relative_to(ROOT):
        raise ValueError('All input/output paths must be inside swarm/X29: ' + str(path))
    return p


def certificate_code():
    # If G=(1), lift gives a coefficient vector over the exact current field.
    # Full coefficients plus all coefficient denominators are retained. This
    # finds an explicit exceptional algebraic set in generic mode; it does not
    # assert anything about fibers on that set.
    return r'''
if (x29unit == 1)
{
  matrix x29lift = lift(I,ideal(1));
  poly x29check = -1;
  int x29i;
  for (x29i=1; x29i<=size(I); x29i++)
  {
    x29check = x29check + I[x29i]*x29lift[x29i,1];
  }
  if (x29check != 0)
  {
    print("CERTIFICATE_FAILED");
    quit;
  }
  print("BEZOUT_VERIFIED:1");
  list x29dens;
  poly x29tmp;
  number x29den;
  int x29j;
  int x29seen;
  for (x29i=1; x29i<=size(I); x29i++)
  {
    if (x29lift[x29i,1] != 0)
    {
      print("CERT_COEFF:"+string(x29i)+":"+string(x29lift[x29i,1]));
    }
    x29tmp=x29lift[x29i,1];
    while (x29tmp != 0)
    {
      x29den=denominator(leadcoef(x29tmp));
      if (x29den != 1)
      {
        x29seen=0;
        for (x29j=1; x29j<=size(x29dens); x29j++)
        {
          if (x29dens[x29j] == x29den) { x29seen=1; }
        }
        if (x29seen == 0) { x29dens[size(x29dens)+1]=x29den; }
      }
      x29tmp=x29tmp-lead(x29tmp);
    }
  }
  for (x29j=1; x29j<=size(x29dens); x29j++)
  {
    print("EXCEPTION_FACTOR:"+string(x29dens[x29j]));
  }
  print("CERTIFICATE_END");
}
'''


def build_source(d, low, mode, prime, engine, certificate, show_basis):
    names = list(dict.fromkeys(d['variables']))
    for name in low:
        if name not in names:
            names.append(name)
    if any(not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', n) for n in names):
        raise ValueError('unsupported Singular variable name')
    if any(n.startswith('x29') for n in names):
        raise ValueError('model variable collides with reserved x29 prefix')
    high = [n for n in names[::-1] if n not in low]
    eqs = equations(d)
    if not high:
        high = ['x29dummy']
        eqs.append('x29dummy')
    if mode == 'eliminate':
        variables = high + low
        order = f'(dp({len(high)}),dp({len(low)}))'
        ring = f'ring x29ring={prime},({",".join(variables)}),{order};\n'
    else:
        ring = f'ring x29ring=({prime},{",".join(low)}),({",".join(high)}),dp;\n'
    source = ring + 'short=0;\noption(redSB);\nideal I=' + ',\n'.join(eqs or ['0']) + ';\n'
    source += f'ideal G={engine}(I);\n'
    source += '''
int x29unit=0;
if (reduce(1,G) == 0) { x29unit=1; }
print("GROEBNER_READY");
print("UNIT:"+string(x29unit));
print("MODEL_DIM:"+string(dim(G)));
print("BASIS_SIZE:"+string(size(G)));
'''
    if mode == 'eliminate':
        # In the high-first block order, the low-only elements of G form a
        # Groebner basis of I intersect K[low]. No second costly elimination
        # computation is required. Setting every high variable to zero tests
        # low-only membership exactly, not by evaluation at random points.
        source += f'''
ideal E=0;
int x29i;
int x29j;
poly x29lowpart;
for (x29i=1; x29i<=size(G); x29i++)
{{
  x29lowpart=G[x29i];
  for (x29j=1; x29j<={len(high)}; x29j++)
  {{
    x29lowpart=subst(x29lowpart,var(x29j),0);
  }}
  if ((x29lowpart == G[x29i]) && (G[x29i] != 0))
  {{
    E[size(E)+1]=G[x29i];
  }}
}}
E=std(E);
print("ELIMINATION_BEGIN");
print("ELIM_GENERATORS:"+string(size(E)));
int x29edim=dim(E);
if (x29edim != -1) {{ x29edim=x29edim-{len(high)}; }}
print("PROJECTED_CLOSURE_DIM:"+string(x29edim));
for (x29i=1; x29i<=size(E); x29i++)
{{
  print("ELIM_POLY:"+string(E[x29i]));
}}
print("ELIMINATION_END");
'''
    else:
        source += 'print("GENERIC_FIBER_ONLY");\n'
    if show_basis:
        source += 'print("FULL_BASIS_BEGIN");\nG;\nprint("FULL_BASIS_END");\n'
    if certificate:
        # Distinct variable names prevent collisions with the elimination
        # loop's globally declared counters in Singular.
        code = certificate_code().replace('x29i', 'x29ci').replace('x29j', 'x29cj')
        source += code
    source += 'print("X29_COMPLETED");\nquit;\n'
    return source, high


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('model')
    ap.add_argument('--parameters', default='', help='selected projection parameters; default model metadata')
    ap.add_argument('--mode', choices=['eliminate', 'generic'], default='eliminate')
    ap.add_argument('--prime', type=int, default=None, help='default preserves model characteristic; explicit Q reduction allowed')
    ap.add_argument('--engine', choices=['std', 'slimgb'], default='std')
    ap.add_argument('--seconds', type=int, default=300)
    ap.add_argument('--certificate', action='store_true', help='if unit, recover and verify lift(I,1), including parameter denominators')
    ap.add_argument('--show-basis', action='store_true')
    ap.add_argument('--emit-only', action='store_true')
    ap.add_argument('--label', default='')
    args = ap.parse_args()
    if not 1 <= args.seconds <= 10800:
        raise ValueError('timeout must lie in 1..10800 seconds')
    if args.label and not re.fullmatch(r'[A-Za-z0-9_-]+', args.label):
        raise ValueError('label must be a basename fragment')
    model = own(args.model)
    d = read_json(model)
    char = int(d.get('prime', 0))
    prime = char if args.prime is None else args.prime
    if char and char != prime:
        raise ValueError('cannot change characteristic of an already modular model')
    low = ([n for n in args.parameters.split(',') if n] if args.parameters else
           d.get('invariant_chart', {}).get('low_parameter_names', []))
    low = list(dict.fromkeys(low))
    if not low:
        raise ValueError('specify at least one genuine free low parameter')
    recorded = d.get('invariant_chart', {}).get('low_parameter_names')
    allowed = set(d['variables']) | set(recorded or [])
    if not set(low) <= allowed:
        raise ValueError('requested projection includes a coordinate absent from the model')
    source, high = build_source(d, low, args.mode, prime, args.engine,
                                args.certificate, args.show_basis)
    stem = model.with_suffix('')
    tag = str(stem) + f'_projection_{args.mode}_p{prime}_{args.engine}'
    if args.label:
        tag += '_' + args.label
    own(tag + '.json')
    metadata = dict(model=str(model), model_sha256=hashlib.sha256(model.read_bytes()).hexdigest(),
                    mode=args.mode, parameters=low, high_variables=high,
                    parameter_roles={name: ('second_jet_parameter' if name in (recorded or [])
                                            else 'other_model_coordinate') for name in low},
                    model_characteristic=char, calculation_characteristic=prime,
                    q_reduced_mod_p=(char == 0 and prime != 0),
                    inverse_relations=d.get('invariant_chart', {}).get('inverse_relations', []),
                    source_sha256=hashlib.sha256(source.encode()).hexdigest(),
                    coefficient_field=(f'F_{prime}' if prime else 'Q') +
                        ('(' + ','.join(low) + ')' if args.mode == 'generic' else ''),
                    interpretation=('Elimination ideal gives the Zariski closure of the parameter projection; '
                                    'its zeros need not all lift, and the specified localizations remain in force.'
                                    if args.mode == 'eliminate' else
                                    'Only the generic parameter fiber is tested. Every nonzero polynomial in '
                                    'the selected parameters is inverted. A generic unit ideal does not exclude '
                                    'special fibers. Lift denominators, if recovered, give an explicit exceptional superset.'),
                    seconds_limit=args.seconds, certificate_requested=args.certificate)
    src = Path(tag + '.sing')
    if len(source.encode()) < 1700000:
        src.write_text(source)
        cmd = ['Singular', '-q', str(src)]
        fds = ()
        metadata['source_file'] = str(src)
    else:
        # Reproducible source is determined by the saved model and arguments;
        # use a seekable memory file instead of making an artifact >2MB.
        fd = os.memfd_create('X29_parameter_eliminate')
        os.write(fd, source.encode())
        os.lseek(fd, 0, 0)
        cmd = ['Singular', '-q', f'/proc/self/fd/{fd}']
        fds = (fd,)
        metadata['source_file'] = None
        metadata['source_bytes'] = len(source.encode())
    if args.emit_only:
        metadata['executed'] = False
        Path(tag + '.status.json').write_text(json.dumps(metadata, indent=2))
        for fd in fds:
            os.close(fd)
        print(json.dumps(metadata, indent=2))
        return

    def limits():
        resource.setrlimit(resource.RLIMIT_FSIZE, (1900000, 1900000))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))

    start = time.monotonic()
    print('RUN', cmd, 'timeout', args.seconds, flush=True)
    with open(tag + '.txt', 'w') as out:
        try:
            result = subprocess.run(cmd, stdout=out, stderr=subprocess.STDOUT,
                                    timeout=args.seconds, pass_fds=fds, preexec_fn=limits)
            rc = result.returncode
        except subprocess.TimeoutExpired:
            rc = 124
    for fd in fds:
        os.close(fd)
    log = Path(tag + '.txt').read_text(errors='replace')
    metadata.update(executed=True, command=cmd, returncode=rc,
                    elapsed_seconds=time.monotonic() - start,
                    completed=(rc == 0 and 'X29_COMPLETED' in log and '   ?' not in log),
                    unit=('UNIT:1' in log if 'GROEBNER_READY' in log else None),
                    bezout_identity_verified=('BEZOUT_VERIFIED:1' in log),
                    certificate_complete=('CERTIFICATE_END' in log),
                    exception_factors=[line[len('EXCEPTION_FACTOR:'):]
                                       for line in log.splitlines() if line.startswith('EXCEPTION_FACTOR:')],
                    elimination_polynomials=[line[len('ELIM_POLY:'):]
                                             for line in log.splitlines() if line.startswith('ELIM_POLY:')])
    for key, prefix in [('model_dimension', 'MODEL_DIM:'),
                        ('projected_closure_dimension', 'PROJECTED_CLOSURE_DIM:')]:
        values = [line[len(prefix):] for line in log.splitlines() if line.startswith(prefix)]
        if values:
            metadata[key] = int(values[-1])
    # Cap duplication: potentially large bases remain in the bounded text log.
    if len(json.dumps(metadata)) > 1500000:
        metadata['elimination_polynomials_saved_in_text_log'] = True
        metadata.pop('elimination_polynomials', None)
        metadata.pop('exception_factors', None)
    Path(tag + '.status.json').write_text(json.dumps(metadata, indent=2))
    print('DONE', rc, 'seconds', metadata['elapsed_seconds'], flush=True)
    print(log[-5000:])


if __name__ == '__main__':
    main()
