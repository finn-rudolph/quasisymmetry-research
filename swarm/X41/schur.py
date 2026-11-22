# Last updated 2026-11-22 15:34 by X41 (Codex), Schur-chart assistant
"""Exact three-normal-coordinate Schur chart for the resonance equations.

Uses a nonzero 3x3 minor from stage<=9 residual rows. Computes Cramer's numerators,
checks the identities, and substitutes in every stage<=11 row. All equivalences
are on the original minor D != 0 and the earlier reduction guards.

Usage: swarm/sw run X41 swarm/X41/schur.py [--h 1 --g 6] [--generic]
          [--tag schur_1_6] [--p 0] [--factor-all]
--p chooses only the characteristic of EMITTED Singular scripts; the reduction
itself is exact over Q. --generic emits Q(h0,g0) scripts, not all-parameter claims.
No Singular subprocess is run by this script.
"""
import argparse, gzip, hashlib, itertools, json, re, subprocess, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpz, fmpq_mpoly_ctx, Ordering
from bounded_inverse import parse_specialized

HERE=Path(__file__).resolve().parent
NORMAL=['s1v','nr2','nr3']


def parse_generic(text,ctx,names):
    positions={n:i for i,n in enumerate(names)}
    terms={}
    source=text.replace(' ','')
    pieces=re.findall(r'([+-]?)([^+-]+)',source)
    assert ''.join(a+b for a,b in pieces)==source
    for sign,body in pieces:
        coeff=Fraction(-1 if sign=='-' else 1)
        mon=[0]*len(names)
        for fac in body.split('*'):
            if '^' in fac:name,ex=fac.split('^');ex=int(ex)
            else:name,ex=fac,1
            if name in positions:mon[positions[name]]+=ex
            else:
                assert ex==1
                coeff*=Fraction(name)
        m=tuple(mon)
        terms[m]=terms.get(m,Fraction(0))+coeff
    return ctx.from_dict({m:fmpq(c.numerator,c.denominator) for m,c in terms.items() if c})


def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))


def primitive(f):
    if not f:return f
    den,num=fmpz(1),fmpz(0)
    for c in f.coeffs():den=den.lcm(c.q)
    for c in f.coeffs():num=num.gcd(c.p*(den//c.q))
    out=f*fmpq(den,num)
    return -out if out.leading_coefficient()<0 else out


def factor_summary(f,label):
    if not f:
        print('FACTOR',label,'ZERO',flush=True)
        return {'content':'0','factors':[]}
    content,factors=f.factor()
    print('FACTOR',label,'content',content,'degree',f.total_degree(),'terms',len(f),flush=True)
    for factor,exponent in factors:
        text=str(factor)
        print(' factor exponent',exponent,'degree',factor.total_degree(),'terms',len(factor),
              'polynomial',text if len(text)<400 else '(saved in JSON)',flush=True)
    return {'content':str(content),'factors':[(str(f),int(e)) for f,e in factors]}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--h',default='1');ap.add_argument('--g',default='6')
    ap.add_argument('--generic',action='store_true')
    ap.add_argument('--tag',default='schur_1_6')
    ap.add_argument('--p',type=int,default=0)
    ap.add_argument('--factor-all',action='store_true')
    args=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_]+',args.tag)
    started=time.time()
    source=HERE/'runs'/'reduced_L11.json.gz'
    data=json.loads(gzip.decompress(source.read_bytes()))
    sha=hashlib.sha256(source.read_bytes()).hexdigest()
    print('input sha256',sha,flush=True)
    print('script sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),flush=True)
    names=data['par'] if args.generic else data['par'][2:]
    avars=data['par'][2:]
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    zero,one=ctx.constant(0),ctx.constant(1)
    h,g=Fraction(args.h),Fraction(args.g)
    parse=(lambda text:parse_generic(text,ctx,names)) if args.generic else (lambda text:parse_specialized(text,ctx,names,h,g))
    if not args.generic:
        for guard in data['guards']:
            f=parse(guard)
            assert f.is_constant() and f,('earlier guard vanishes',guard)
    rows=[]
    for row in data['residual']:
        assert set(row['r'])<=set(NORMAL+['s0'])
        rows.append({'stage':row['st'],'label':row['lab'],
                     'p':[parse(row['r'].get(n,'0')) for n in NORMAL+['s0']]})
    low=[i for i,row in enumerate(rows) if row['stage']<=9]
    preferred=['T[3,1,0]','T[2,3,0]','T[0,2,3]']
    index=[next((i for i in low if rows[i]['label']==lab),None) for lab in preferred]
    choices=[]
    if None not in index:choices.append(tuple(index))
    ranked=sorted(low,key=lambda i:(sum(len(f) for f in rows[i]['p'][:3]),rows[i]['stage'],rows[i]['label']))
    choices.extend(t for t in itertools.combinations(ranked,3) if t not in choices)
    selected=None
    for ids in choices:
        A=[rows[i]['p'][:3] for i in ids]
        D=det3(A)
        if D:
            selected=ids;break
    assert selected is not None,'normal block has generic rank below three'
    b=[rows[i]['p'][3] for i in selected]
    print('MINOR ROWS',[(rows[i]['stage'],rows[i]['label']) for i in selected],flush=True)
    print('MINOR degree',D.total_degree(),'terms',len(D),flush=True)
    factorD=factor_summary(D,'D_original')
    nums=[]
    for j in range(3):
        replaced=[[(-b[i] if k==j else A[i][k]) for k in range(3)] for i in range(3)]
        nums.append(det3(replaced))
    for i in range(3):
        assert sum((A[i][j]*nums[j] for j in range(3)),zero)+D*b[i]==zero
    print('A*u_num+D*b=0 VERIFIED exactly',flush=True)
    common=D
    for f in nums:common=common.gcd(f)
    denominator=D/common
    numerators=[f/common for f in nums]
    for i in range(3):
        assert sum((A[i][j]*numerators[j] for j in range(3)),zero)+denominator*b[i]==zero
    print('common rational-solution factor degree',common.total_degree(),'terms',len(common),
          'reduced denominator degree',denominator.total_degree(),'terms',len(denominator),flush=True)
    residual=[]
    for i,row in enumerate(rows):
        N=denominator*row['p'][3]+sum((row['p'][j]*numerators[j] for j in range(3)),zero)
        original=N
        removed=one
        if N:
            # Cancel only factors of the explicitly nonzero original minor.
            # No new chart condition is introduced; the saved product verifies it.
            while True:
                common_guard=N.gcd(D)
                if common_guard.is_constant():break
                N=N/common_guard;removed*=common_guard
            assert N*removed==original
            N=primitive(N)
        entry={'stage':row['stage'],'label':row['label'],'poly':str(N),
               'removed_guard_factor':str(removed)}
        print('RESIDUAL',i,row['stage'],row['label'],'degree',N.total_degree() if N else -1,
              'terms',len(N),flush=True)
        if row['stage']<=9 or args.factor_all:
            entry['factorization']=factor_summary(N,str(i)+':'+row['label'])
        residual.append(entry)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    output={'updated':stamp+' by X41 (Codex)','source_sha256':sha,
            'scope':'generic over Q(h0,g0)' if args.generic else f'fixed h={h},g={g}',
            'names':names,'normal':NORMAL,'prior_guards':data['guards'],
            'minor_rows':[(rows[i]['stage'],rows[i]['label']) for i in selected],
            'minor_original':str(D),'minor_factorization':factorD,
            'cancelled_solution_factor':str(common),'denominator':str(denominator),
            'normal_numerators':dict(zip(NORMAL,map(str,numerators))),
            'residual':residual}
    text=json.dumps(output,separators=(',',':'))+'\n'
    dest=HERE/'runs'/f'{args.tag}.json'
    if len(text.encode())>1900000:
        dest=Path(str(dest)+'.gz')
        with gzip.open(dest,'wt') as f:f.write(text)
    else:dest.write_text(text)
    print('saved',dest,'bytes',dest.stat().st_size,'sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)
    assert dest.stat().st_size<2000000,'compressed result exceeds commit size cap; do not cite until reduced'
    for stage in (9,10,11):
        polys=[e['poly'] for e in residual if e['stage']<=stage and e['poly']!='0']
        used=[n for n in avars if re.search(r'\b'+n+r'\b',str(D)) or any(re.search(r'\b'+n+r'\b',p) for p in polys)]
        coeff=f'({args.p},h0,g0)' if args.generic else str(args.p)
        sing=HERE/'runs'/f'{args.tag}_L{stage}_p{args.p}.sing'
        basis=HERE/'runs'/f'{args.tag}_L{stage}_p{args.p}.basis.txt'
        script=[f'// Last updated {stamp} by X41 (Codex)',
                '// Chart: original minor D != 0; prior guards apply. Generated, not executed.',
                'option(redSB);short=0;',
                'ring R='+coeff+',('+','.join(['invd']+used)+'),dp;',
                'ideal I='+',\n'.join(['invd*('+str(D)+')-1']+['('+s+')' for s in polys])+';',
                'ideal S=std(I);',
                f'print("CHART STAGE {stage} DIM "+string(dim(S))+" MULT "+string(mult(S))+" SIZE "+string(size(S)));',
                f'write("{basis}",S);','quit;']
        sing.write_text('\n'.join(script)+'\n')
        print('emitted NOT RUN',sing,'variables',used,'rows',len(polys)+1,flush=True)
    print('DONE seconds',round(time.time()-started,2),flush=True)

if __name__=='__main__':main()
