# Last updated 2026-11-22 15:30 by X41 (Codex), bounded-inverse assistant
"""Bounded-degree exact left inverse of X41's reduced normal block.

No Groebner solver is invoked. For degrees D=0..maxdegree, solve the coefficient
linear system for L*A=I with multipliers of total degree <=D in all background
variables occurring in the normal block (determined dynamically).
Use exact fmpq_mat RREF, choose every free coefficient zero, then independently
verify the polynomial matrix product. Apply u=-L*b to ALL stage<=11 residuals.
Emit (but do not run) Singular std inputs for the three resonance ideals.

Usage: swarm/sw run X41 swarm/X41/bounded_inverse.py [--maxdegree 3]
        [--h 1 --g 6] [--tag bounded_1_6] [--stagesolve 9|10]
Output: runs/<tag>.json and runs/<tag>_L{9,10,11}.sing.
"""
import argparse, gzip, hashlib, itertools, json, re, subprocess, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, Ordering

HERE = Path(__file__).resolve().parent
NORMAL = ['s1v', 'nr2', 'nr3']
TERMS = re.compile(r'([+-]?)([^+-]+)')


def parse_specialized(text, ctx, avars, h, g):
    """Parse the expanded flint polynomial display; substitute h,g over Q.

    Deliberately no eval or symbolic-parser dependency. Every factor must be a
    rational number or a declared variable raised to a nonnegative integer.
    """
    positions = {n: i for i, n in enumerate(avars)}
    terms = {}
    source = text.replace(' ', '')
    assert ''.join(sign + body for sign, body in TERMS.findall(source)) == source
    for sign, body in TERMS.findall(source):
        coeff = Fraction(-1 if sign == '-' else 1)
        mon = [0] * len(avars)
        for fac in body.split('*'):
            if not fac:
                raise ValueError('empty monomial factor')
            if '^' in fac:
                name, power = fac.split('^')
                power = int(power)
                assert power >= 0
            else:
                name, power = fac, 1
            if name in ('h0', 'g0'):
                coeff *= (h if name == 'h0' else g) ** power
            elif name in positions:
                mon[positions[name]] += power
            else:
                assert power == 1
                coeff *= Fraction(name)
        ex = tuple(mon)
        terms[ex] = terms.get(ex, Fraction(0)) + coeff
    return ctx.from_dict({m: fmpq(c.numerator, c.denominator) for m, c in terms.items() if c})


def multiplier_monomials(degree, nvars, active):
    out=[]
    for total in range(degree+1):
        for indices in itertools.combinations_with_replacement(active,total):
            mon=[0]*nvars
            for index in indices:
                mon[index]+=1
            out.append(tuple(mon))
    return out


def add_monomials(a,b):
    return tuple(x+y for x,y in zip(a,b))


def bounded_rref(A, monomials, ctx, nvars):
    """Coefficient system: rows (normal-column, a-monomial), columns (input-row,m).

    Three right-hand sides are reduced together. This is our own formulation
    and solution extraction, with FLINT performing exact rational RREF only.
    """
    nrows = len(A)
    nunknown = nrows*len(monomials)
    zero = tuple([0]*nvars)
    supports = {(k, zero) for k in range(3)}
    cols = []
    for row in A:
        for shift in monomials:
            column = {}
            for k, f in enumerate(row):
                for mon, coeff in f.to_dict().items():
                    key = (k, add_monomials(mon,shift))
                    column[key] = column.get(key,fmpq(0)) + coeff
                    supports.add(key)
            cols.append(column)
    labels = sorted(supports)
    positions = {key:i for i,key in enumerate(labels)}
    aug = fmpq_mat(len(labels), nunknown+3)
    for j,column in enumerate(cols):
        for key,c in column.items():
            aug[positions[key],j] = c
    for k in range(3):
        aug[positions[k,zero],nunknown+k] = 1
    print('coefficient system', len(labels), 'x', nunknown,
          'with 3 RHS; nonzeros',sum(len(c) for c in cols),flush=True)
    started=time.time()
    R, augmented_rank = aug.rref()
    pivots=[]
    for i in range(augmented_rank):
        pivot=next(j for j in range(nunknown+3) if R[i,j])
        pivots.append(pivot)
    coefficient_rank=sum(j<nunknown for j in pivots)
    consistent=coefficient_rank==augmented_rank
    print('ranks A,augmented',coefficient_rank,augmented_rank,
          'consistent',consistent,'RREF seconds',round(time.time()-started,3),flush=True)
    if not consistent:
        return None
    # Every free unknown is set to zero. The RHS entry in each pivot row
    # is then that pivot unknown, since R has an identity in pivot columns.
    solution=[[fmpq(0) for j in range(nunknown)] for k in range(3)]
    for i,pivot in enumerate(pivots):
        for k in range(3):
            solution[k][pivot]=R[i,nunknown+k]
    L=[]
    for k in range(3):
        row=[]
        for r in range(nrows):
            row.append(ctx.from_dict({mon:solution[k][r*len(monomials)+j]
                                      for j,mon in enumerate(monomials)
                                      if solution[k][r*len(monomials)+j]}))
        L.append(row)
    return L


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--maxdegree',type=int,default=3)
    ap.add_argument('--h',default='1')
    ap.add_argument('--g',default='6')
    ap.add_argument('--tag',default='bounded_1_6')
    ap.add_argument('--stagesolve',type=int,choices=(9,10),default=9)
    args=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_]+',args.tag)
    started=time.time()
    source=HERE/'runs'/'reduced_L11.json.gz'
    data=json.loads(gzip.decompress(source.read_bytes()))
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    print('source sha256',digest,flush=True)
    print('script sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),flush=True)
    h,g=Fraction(args.h),Fraction(args.g)
    avars=data['par'][2:]
    assert avars[:3]==['a2v','a3v','a4v']
    ctx=fmpq_mpoly_ctx.get(avars,ordering=Ordering.lex)
    zero,one=ctx.constant(0),ctx.constant(1)
    for guard in data['guards']:
        z=parse_specialized(guard,ctx,avars,h,g)
        assert z.is_constant() and z, ('guard vanishes',guard,h,g)
    rows=[]
    for row in data['residual']:
        assert set(row['r']) <= set(NORMAL+['s0'])
        poly=[parse_specialized(row['r'].get(n,'0'),ctx,avars,h,g) for n in NORMAL+['s0']]
        rows.append({'stage':row['st'],'label':row['lab'],'poly':poly})
    low=[row for row in rows if row['stage']<=args.stagesolve]
    A=[row['poly'][:3] for row in low]
    b=[row['poly'][3] for row in low]
    active=sorted({i for row in A for f in row for i,d in enumerate(f.degrees()) if d>0})
    print('normal block',len(A),'x 3; inverse input stage',args.stagesolve,'h,g',str(h),str(g),
          'normal maxdegree',max(f.total_degree() for row in A for f in row if f),flush=True)
    print('active multiplier variables',[avars[i] for i in active],flush=True)
    L=None
    for degree in range(args.maxdegree+1):
        print('TRY MULTIPLIER DEGREE',degree,flush=True)
        L=bounded_rref(A,multiplier_monomials(degree,len(avars),active),ctx,len(avars))
        if L is not None:
            break
    if L is None:
        print('NO BOUNDED INVERSE through degree',args.maxdegree,
              '; this is a support bound, not nonexistence of a polynomial inverse',flush=True)
        return
    for i in range(3):
        for j in range(3):
            identity=sum((L[i][k]*A[k][j] for k in range(len(A))),zero)
            assert identity==(one if i==j else zero),('inverse identity FAILED',i,j)
    print('L*A=I VERIFIED by exact polynomial multiplication',flush=True)
    # Fault injection must corrupt an identity, not merely another left inverse.
    nonzero=next((r,k) for r,row in enumerate(A) for k,f in enumerate(row) if f)
    r,k=nonzero
    fault=sum((L[0][j]*A[j][k] for j in range(len(A))),zero)+A[r][k]
    assert fault!=(one if k==0 else zero)
    print('negative control L[0,%d]+=1 REJECTED'%r,flush=True)
    u=[-sum((L[i][j]*b[j] for j in range(len(A))),zero) for i in range(3)]
    print('normal solution term counts',[len(f) for f in u],flush=True)
    residual=[]
    for row in rows:
        f=row['poly'][3]+sum((row['poly'][j]*u[j] for j in range(3)),zero)
        residual.append({'stage':row['stage'],'label':row['label'],'poly':str(f)})
    # The residuals and LA=I give both implications: A*u+b=0 iff every
    # residual vanishes, and any solution has u=-L*b. No added guard.
    stamp=subprocess.check_output(["date","+%Y-%m-%d %H:%M"],text=True).strip()
    output={'updated':stamp+' by X41 (Codex)', 'source_sha256':digest,
            'h':str(h),'g':str(g),'avars':avars,'normal':NORMAL,
            'inverse_degree':degree,
            'inverse_input_stage':args.stagesolve,
            'multiplier_variables':[avars[i] for i in active],
            'inverse_input_labels':[(r['stage'],r['label']) for r in low],
            'left_inverse':[[str(f) for f in row] for row in L],
            'normal_solution':dict(zip(NORMAL,map(str,u))),
            'residual':residual}
    dest=HERE/'runs'/f'{args.tag}.json'
    text=json.dumps(output,separators=(',',':'))+'\n'
    if len(text.encode())>1900000:
        dest=Path(str(dest)+'.gz')
        with gzip.open(dest,'wt') as fh:fh.write(text)
    else:
        dest.write_text(text)
    print('wrote',dest,'bytes',dest.stat().st_size,
          'sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)
    for stage in (9,10,11):
        if stage<args.stagesolve:
            print('SKIP stage',stage,'below inverse input stage',args.stagesolve,
                  ': using later equations would not preserve the earlier-stage ideal',flush=True)
            continue
        polys=[r['poly'] for r in residual if r['stage']<=stage and r['poly']!='0']
        # Keep precisely all occurring a variables. A nonexistent trailing
        # variable would spuriously inflate dimension; a7 is free at L10.
        used=[v for v in avars if any(re.search(r'\b'+re.escape(v)+r'\b',f) for f in polys)]
        if not used:used=[avars[0]]
        sing=HERE/'runs'/f'{args.tag}_L{stage}.sing'
        basis=HERE/'runs'/f'{args.tag}_L{stage}.basis.txt'
        body=[f'// Last updated {stamp} by X41 (Codex)',
              'option(redSB); short=0;',
              'ring R=0,('+','.join(used)+'),dp;',
              'ideal I='+(',\n'.join('('+f+')' for f in polys) if polys else '0')+';',
              'ideal S=std(I);',
              f'print("STAGE {stage} DIM "+string(dim(S))+" MULT "+string(mult(S))+" SIZE "+string(size(S)));',
              f'write("{basis}",S);','quit;']
        sing.write_text('\n'.join(body)+'\n')
        print('emitted NOT RUN',sing,'variables',used,'rows',len(polys),flush=True)
    print('DONE seconds',round(time.time()-started,3),flush=True)

if __name__=='__main__':
    main()
