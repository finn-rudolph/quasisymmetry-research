"""The Hilbert polynomial at velocity infinity over the full G function field."""
from velocity_ends_finite import normalized_rows
from qslib import singular
import sympy as s


def main():
    (y,z,b,g),deriv,rows=normalized_rows()
    names=('a','u','v','w')
    # u, v are the sum and difference of the unnormalized velocities.
    # The original square-root coordinate was scaled to remove i, so b=w²/a².
    nominal=[4,5,5,6,6,6,6,6]
    assert len(nominal)==len(rows)
    def homogeneous(p,d):
        terms=[]
        for (ny,nz,nb,ng),co in p.terms():
            da=d-ny-nz-2*nb
            assert da>=0
            term=[f'({co})']
            for var,ex in zip((*names,'g'),(da,ny,nz,2*nb,ng)):
                if ex:
                    term.append(f'{var}^{ex}')
            terms.append('*'.join(term))
        return '+'.join(terms) or '0'
    pol=[]
    for deg,f in zip(nominal,rows):
        for h in range(3):
            pol.append(homogeneous(f,deg+h))
            f=deriv(f)
    for label,params in [('generic',('g',)),('zero',())]:
        src=singular.ring(0,names,params=params)+'\n'
        if not params:
            src+='number g=0;\n'
        src+='ideal I='+',\n'.join(pol)+';\nideal G=std(I);\n'
        src+=singular.emit('cone','dim(G)')+'\n'+singular.emit('hilbert','hilb(G,2)')+'\n'
        res=singular.run(src,timeout=150,max_rss_gb=2)
        print(label,res.summary(),res.values,flush=True)
        if not res.ok:
            print(res.error_lines[:3],flush=True)
            raise SystemExit(3)
        cf=list(map(int,res.values['hilbert'].split(',')))
        coeffs=sum(cf),sum((1-j)*v for j,v in enumerate(cf))
        assert res.values['cone']=='2' and coeffs[0]==4
        print(label,'projective Hilbert polynomial',coeffs,flush=True)
        assert coeffs==(4,26 if params else 30)


if __name__=='__main__':
    main()
