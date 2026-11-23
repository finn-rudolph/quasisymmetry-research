# Last updated 2026-11-22 21:27 by X41 (Codex), moving-family assistant
"""Exact q-adic norm divisibility using truncated polynomial arithmetic.

No parameter field inverses and no full resultant are constructed. Every
discarded term is a multiple of the recorded truncation power of q.
"""
import gzip,hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();oldnames=['b','r','z'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    bb,rr,zz=old.gens();q=2*rr-3*zz+6
    names=['b','r','t'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,t=c.gens();zero,one=c.constant(0),c.constant(1)
    paths=[HERE/'runs'/s for s in ['scaled_offset_T_compact.json.gz','scaled_offset_T_compact_row0.json.gz',
             'scaled_offset_T_compact_row4.json.gz','scaled_offset_T_compact_row7.json.gz']]
    model,f0,g4,g7=[json.loads(gzip.decompress(p.read_bytes())) for p in paths]
    records=[]
    for row,source,needed,raw_power in [(4,g4,3,5),(7,g7,4,4)]:
        def trunc(f):return c.from_dict({m:v for m,v in f.to_dict().items() if m[2]<needed})
        def mul(a,d):return trunc(a*d)
        cache={}
        def transform(f):
            out=zero
            for (k,i,j),co in f.to_dict().items():
                if j not in cache:
                    cache[j]=sum((math.comb(j,l)*(-t)**l*(2*r+6)**(j-l) for l in range(min(j+1,needed))),zero)/3**j
                out+=co*b**k*r**i*cache[j]
            return trunc(out)
        def unitpart(f):
            power=0
            while f:
                quotient,remainder=divmod(f,q)
                if remainder:break
                power+=1;f=quotient
            return power,f
        P=transform(parse(model['P'],old,oldnames));lc=c.from_dict({(0,m[1],m[2]):co for m,co in P.to_dict().items() if m[0]==3})
        assert c.from_dict({m:co for m,co in lc.to_dict().items() if m[2]==0})
        lpower,Lold=unitpart(parse(f0['delta_coefficients'][1],old,oldnames));qpower,Qold=unitpart(parse(f0['delta_coefficients'][2],old,oldnames))
        L=transform(Lold);Q=transform(Qold);S=zero;terms=[]
        def powtrunc(f,k):
            out=one
            for _ in range(k):out=mul(out,f)
            return out
        for j,text in enumerate(source['delta_coefficients']):
            gp,g=unitpart(parse(text,old,oldnames));power=gp+j*lpower+(3-j)*qpower-raw_power;assert power>=0
            term=mul(mul(transform(g),powtrunc(-L,j)),powtrunc(Q,3-j));S+=trunc(t**power*term)
            terms.append({'delta_power':j,'g_q_power':gp,'remaining_q_power':power})
        S=trunc(S)
        def reduce(f):
            count=0;f=trunc(f)
            while f and int(f.degrees()[0])>=3:
                k=int(f.degrees()[0]);top=c.from_dict({(0,m[1],m[2]):co for m,co in f.to_dict().items() if m[0]==k})
                f=trunc(mul(lc,f)-mul(top*b**(k-3),P));count+=1
            return count,f
        count,R=reduce(S);columns=[]
        for i in range(3):
            power,rem=reduce(R*b**i);columns.append((power,rem))
        common=max(power for power,rem in columns);M=[]
        for power,rem in columns:
            rem=mul(rem,powtrunc(lc,common-power))
            M.append([c.from_dict({(0,m[1],m[2]):co for m,co in rem.to_dict().items() if m[0]==i}) for i in range(3)])
        det=zero
        for perm,sign in [((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((1,0,2),-1),((2,1,0),-1)]:
            det+=sign*mul(mul(M[0][perm[0]],M[1][perm[1]]),M[2][perm[2]])
        det=trunc(det);assert not det
        record={'row':row,'q_truncation':needed,'raw_scalar_q_power':raw_power,'L_q_power':lpower,'Q_q_power':qpower,
            'scalar_terms':terms,'P_truncated':str(P),'P_lc_truncated':str(lc),'S_normalized_truncated':str(S),
            'S_pseudo_steps':count,'S_remainder':str(R),'multiplication_matrix_common_lc_power':common,
            'matrix_by_columns':[[str(f) for f in col] for col in M],'determinant_mod_q_power':'0',
            'raw_norm_q_divisibility':3*raw_power+needed}
        records.append(record)
        print('Q_DIVISIBILITY',row,record['raw_norm_q_divisibility'],'truncation',needed,'pseudo_steps',count,
              'matrix_terms',sum(len(f) for col in M for f in col),'seconds',round(time.monotonic()-start,3),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
        'names':names,'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'records':records,
        'identity':'t=2r-3z+6. Arithmetic is modulo t^N. The determinant represents the cubic-algebra norm after multiplication by a power of its leading coefficient, a t-adic unit over Q(r).',
        'scope':'Proves the stated global q divisibilities of the raw scalar resultants. No invertibility is asserted at q=0.'}
    print('OUTPUT',save_payload('scaled_offset_T_qvaluation',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
