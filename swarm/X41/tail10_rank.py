# Last updated 2026-11-22 20:01 by X41 (Codex), moving-family assistant
"""All-nine h0,g1 stage10 kernel ranks at two good primes; no GB."""
import gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx,fmpz_mod_poly_ctx,fmpz_mod_ctx,fq_default_ctx,Ordering
from schur import parse_generic
from algebra_quadratic import rank_minor
HERE=Path(__file__).resolve().parent

def main():
    started=time.time();mp=HERE/'runs/candidate_regular.json';maps=json.loads(mp.read_text())
    quad=json.loads((HERE/'runs/quadratic_elimination.json').read_text());names=maps['names']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);parse=lambda s:parse_generic(s,ctx,names)
    def xy(s):
        dd={}
        for m,c in parse(s).to_dict().items():
            if m[0] or m[4]:continue
            key=(int(m[2]),int(m[3]));dd[key]=dd.get(key,Fraction(0))+Fraction(str(c))
        return {k:v for k,v in dd.items() if v}
    def univariate(s):
        dd=xy(s);assert all(j==0 for i,j in dd)
        return fmpq_poly([fmpq(dd.get((i,0),0).numerator,dd.get((i,0),Fraction(0)).denominator) for i in range(max(i for i,j in dd)+1)])
    Pq,Uq,Vq=[univariate(quad[k]) for k in ['P','U','V']];Pq=Pq/Pq[Pq.degree()]
    assert Pq.degree()==9 and Pq.gcd(Pq.derivative()).degree()==0 and Pq.gcd(Uq).degree()==0
    bmaps={n:(xy(v['numerator']),xy(v['denominator'])) for n,v in maps['background_maps'].items()}
    nmaps={n:(xy(v['numerator']),xy(v['denominator'])) for n,v in maps['normal_maps'].items()}
    source=HERE/'prior/runs/J_L10.json.gz';orig=json.loads(gzip.decompress(source.read_bytes()));cols=orig['cols'];av=orig['avars']
    ix={n:orig['names'].index(n) for n in ['h0','g0']+av};data=[]
    for stage,label,row in orig['rows']:
        rr={}
        for col,ts in row.items():
            dd={}
            for key,text in ts.items():
                m=tuple(map(int,key.split(',')))
                if m[ix['h0']]:continue
                ex=tuple(m[ix[n]] for n in av);dd[ex]=dd.get(ex,Fraction(0))+Fraction(text)
            rr[col]={m:c for m,c in dd.items() if c}
        data.append((stage,label,rr))
    reports=[]
    for p in [65521,65519]:
        def mod(c):
            c=Fraction(str(c));assert c.denominator%p
            return c.numerator*pow(c.denominator,-1,p)%p
        Rp=fmpz_mod_poly_ctx(fmpz_mod_ctx(p));P=Rp([mod(c) for c in Pq.coeffs()]);U=Rp([mod(c) for c in Uq.coeffs()]);V=Rp([mod(c) for c in Vq.coeffs()])
        assert P.degree()==9 and P.gcd(P.derivative()).degree()==0 and P.gcd(U).degree()==0
        factors=[];total=0
        for phi,power in P.factor()[1]:
            assert power==1;K=fq_default_ctx(modulus=phi)
            field=lambda f:K([int(c) for c in (f%phi).coeffs()])
            X=field(Rp([0,1]));Y=-field(V)*field(U).inverse();xp={0:K(1)};yp={0:K(1)}
            def ev_xy(dd):
                z=K(0)
                for (i,j),c in dd.items():
                    if i not in xp:xp[i]=X**i
                    if j not in yp:yp[j]=Y**j
                    z+=K(mod(c))*xp[i]*yp[j]
                return z
            coordinates={'a2v':X,'a3v':Y}
            for n,(num,den) in bmaps.items():coordinates[n]=ev_xy(num)*ev_xy(den).inverse()
            normal={n:ev_xy(num)*ev_xy(den).inverse() for n,(num,den) in nmaps.items()}
            aa=[coordinates[n] for n in av];vv=[normal[n] for n in cols];moncache={}
            def ev_a(dd):
                z=K(0)
                for m,c in dd.items():
                    if m not in moncache:
                        v=K(1)
                        for a,e in zip(aa,m):
                            if e:v*=a**e
                        moncache[m]=v
                    z+=K(mod(c))*moncache[m]
                return z
            J=[[ev_a(row.get(n,{})) for n in cols] for st,lab,row in data]
            assert all(sum((a*b for a,b in zip(row,vv)),K(0)).is_zero() for row in J)
            si,ii,ri,s0=map(cols.index,['s6v','ni7','nr7','s0'])
            assert all((-7*row[si]+row[ii]).is_zero() for row in J)
            rank,rr,cc=rank_minor(J,K);assert rank==17,rank
            M=[[J[i][j] for j in cc] for i in rr];det=K(1)
            for j in range(rank):
                k=next(k for k in range(j,rank) if not M[k][j].is_zero())
                if j!=k:M[k],M[j]=M[j],M[k];det=-det
                pivot=M[j][j];det*=pivot;inv=pivot.inverse()
                for k in range(j+1,rank):
                    c=M[k][j]*inv;M[k]=[x-c*y for x,y in zip(M[k],M[j])]
            assert not det.is_zero()
            augmented=[row+[-2*row[ri]] for row in J];arank=rank_minor(augmented,K)[0];assert arank==17
            shifted=[row[:] for row in J]
            for row in shifted:row[s0]-=2*row[ri]
            vshift=vv[:];vshift[ri]+=2
            assert all(sum((a*b for a,b in zip(row,vshift)),K(0)).is_zero() for row in shifted)
            factors.append({'factor':[int(c) for c in phi.coeffs()],'degree':int(phi.degree()),'rank_J':rank,'rank_J_Da7':arank,
                            'minor_rows':rr,'minor_columns':cc,'minor_determinant':str(det),
                            'kernel_dimension':len(cols)-rank,'normalized_kernel_dimension':len(cols)-rank-1,
                            'a7_shift_one_kernel_check':True})
            total+=phi.degree();print('PRIME',p,'factor_degree',phi.degree(),'rank17','kernel2','normalizedaffineline',flush=True)
        assert total==9;reports.append({'prime':p,'factors':factors,'all_nine_covered':True})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_original_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_maps_sha256':hashlib.sha256(mp.read_bytes()).hexdigest(),
         'point_parameters':{'h0':0,'g0':1},'monic_P_Q':[str(c) for c in Pq.coeffs()],'P_squarefree_Q':True,'U_coprime_P_Q':True,
         'normal_columns':cols,'background_columns':av,'original_rows':[(st,lab) for st,lab,row in data],'reports':reports,
         'scope':'Allnine candidate points at h0,g1: two good-prime lower-bound certificates, exact upperbound17 from independent normalized kernel and homogeneous tail. Finite-algebra/Nakayama argument lifts rank17 toQ. Exact column transport extends each to arbitrarya7.',
         'elapsed_seconds':time.time()-started,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs/tail10_rank.json';dest.write_text(json.dumps(out,indent=2)+'\n');print('DONE seconds',round(time.time()-started,3),'rss',out['rss_kb'],flush=True)

if __name__=='__main__':main()
