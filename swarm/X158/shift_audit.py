"""Cross-check the two singular comparisons in a common Laurent ring.

Start with X160's complex exporter and its certificates for Q,C,M,N.
Never import X158's section, signed-jet or perturbation code. The only
interface to the first calculation is two checked-in transcripts.
"""
from pathlib import Path
import sys
from flint import fmpq_mpoly_ctx, fmpq_mpoly

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "X160" / "review"))
from disk import equations


class Check:
    def __init__(self):
        names = 'u iu v iv J e n h z A ca D cd w cw G cg d'.split()
        names += 'I2 I4 pp pp2'.split()
        names += [s + str(i) for s in 'PQpq' for i in range(10)]
        names += [f'{s}{l-i}{i}' for l, s in enumerate('bce', 2) for i in range(l+1)]
        names += 'Y t a b s B U V F T H'.split()
        self.names = names
        self.ring = fmpq_mpoly_ctx.get(names)
        self.g = dict(zip(names, self.ring.gens()))
        self.one = self.ring.constant(1)
        self.zero = self.ring.constant(0)
        self.relations = [a*b-1 for a, b in (self.get(k) for k in ('u iu','v iv','n h'))]
        J, e = self.get('J e')
        self.relations += [J**2+1, e**2-1]

    def get(self, s):
        return [self.g[x] for x in s.split()]

    def red(self, f):
        for p in self.relations:
            f %= p
        return f

    def dif(self, f, k):
        return f.derivative(self.names.index(k))

    def at(self, f, sub):
        return self.red(f.compose(*(sub.get(k, v) for k, v in self.g.items())))

    def deriv(self, f, field):
        return self.red(sum((a*self.dif(f,k) for k, a in field.items()), self.zero))

    def laurent(self, disk, rows):
        u,iu,v,iv,J,e,n,z,A,ca,D,cd,w,cw,G,cg = self.get('u iu v iv J e n z A ca D cd w cw G cg')
        K = v*iu**2
        L = iv*u**2
        I = J*e
        g = (L*u)**2
        env = dict(X=J*n*(L*z-e),
                   a=A*K*iu*(1+ca*g), b=-I*A*K*iu*(1-ca*g),
                   d=J*D*K*iu**3*(1+cd*g**2), c=-e*D*K*iu**3*(1-cd*g**2),
                   a3=G*K*iu*(1+cg*g), b3=-I*G*K*iu*(1-cg*g),
                   c3=w*K*iu**5*(1+cw*g**3), d3=-I*w*K*iu**5*(1-cw*g**3))
        for i in range(10):
            p, q = self.get(f'P{i} Q{i}')
            env[f'P{i}'] = p*iu**(i+1)
            env[f'T{i}'] = -J*(p-v*q)*iu**(i+1)
        # Replace the k and L exponents by half their values before
        # composition. All other substitutions are direct.
        env.update(k=K, L=L)
        ids = [disk.names.index(k) for k in ('k','L')]
        self.scaled = {}
        for lab, factor in zip('QCMN', (L*u**2, -J*L*u**3, u**4, L*u**5)):
            def half(m):
                assert all(m[i] % 2 == 0 for i in ids)
                return tuple(a//2 if i in ids else a for i,a in enumerate(m))
            row = disk.ring.from_dict({half(m):c for m,c in rows[lab].to_dict().items()})
            for k,a0 in zip(disk.names, row.degrees()):
                assert a0<=0 or k in env or k in self.g
            args = [env.get(k, self.g.get(k,self.zero)) for k in disk.names]
            f = self.red(factor*row.compose(*args))
            # u^a v^(-b) = u^(a-2b) ell^b. This check includes
            # all opposite phases and the index-one cubic.
            for m in f.monoms():
                i, inv, _, neg = m[:4]
                assert inv==0 and i>=2*neg, (lab,m)
                if any(m[self.names.index(k)] for k in ('ca','cd','cw','G','cg')):
                    assert i>=2*neg+2
            self.scaled[lab] = f
            print('Laurent substitution', lab, len(f), 'terms, regular', flush=True)

    def regular(self):
        # At u=r, v=Y(1-t^2). A,D are B/Y,-V/Y. Unscale
        # each opposite sign separately. Its amplitude need not
        # involve a division by B,V. The direct cubics are omitted.
        for lab,f in self.scaled.items():
            terms=0
            for m in f.subs(dict(w=0,G=0)).monoms():
                i,_,pos,neg=m[:4]
                a,b,d,c,z=[m[self.names.index(x)] for x in ('A','ca','D','cd','z')]
                assert a>=b and d>=c
                # Replace A ca r^6/v^2 by h r^3/v times the
                # decaying cosine coefficient. Similarly D cd r^12/v^4
                # becomes h^2 r^5/v times a constant.
                g=a-b+d-c
                i-=3*b+7*c
                k=pos-neg+b+3*c
                q=sum(m[self.names.index(f'Q{l}')] for l in range(10))
                # Y*row, Q_i has at most one factor 1/Y and
                # a 1/(1+t) unit. Use r^2=ell*v and z B=-F,
                # z V=U, z ell=Lambda/j.
                pairs=max(0,-k,q+g-1-k,z-g)
                assert i>=2*pairs, (lab,dict(zip(self.names,m)),i,k,q,g,z,pairs)
                terms+=1
            print('Projected regularity',lab,terms,'monomials',flush=True)

    def normal(self):
        # Use variations of the two original velocities up, juT. Only
        # after differentiating them form (delta P_i - delta(jT_i))/v.
        u,v,J,e,n,d,p,q,b20 = self.get('u v J e n d p0 q0 b20')
        field = {'u':2*u, 'v':6*v, 'd':2*d+2*v*q}
        field.update({s+str(i):self.g[s+str(i+1)] for s in 'pq' for i in range(9)})
        E = lambda x: self.deriv(x,field)
        base = dict(A=2*self.one, u=self.zero, z=self.one, D=self.zero, w=self.zero,
                    b11=self.zero, b02=b20-3*self.one/2)
        variation = dict(u=u, z=d)
        l, a, c = self.one, p, p-v*q
        for i in range(9):
            base[f'P{i}'], base[f'Q{i}'] = l, self.zero
            variation[f'P{i}'] = a
            variation[f'Q{i}'],rem = divmod(a-c,v)
            assert not rem
            def step(f):
                return E(f)-(i+1)*(2*f+(2*p+J*e*n*u)*l)
            a,c = step(a),step(c)
            l *= -2*(i+1)
        logged = {}
        for line in (here/'shift_linear.txt').read_text().splitlines():
            if line.startswith('norm '):
                _,lab,count,val = line.split(' ',3)
                logged[lab] = fmpq_mpoly(val,self.ring)
                assert len(logged[lab])==int(count)
        out = {}
        for lab, f in self.scaled.items():
            # v^{-1} may appear in the Laurent image, but only with u^2.
            assert not self.at(f,base)
            g = self.red(sum((a*self.at(self.dif(f,k),base)
                              for k,a in variation.items()), self.zero))
            assert g==logged[lab], (lab,g-logged[lab])
            out[lab] = g
            print('First correction', lab, len(g), 'coefficients agree', flush=True)
        L = 3*out['Q']/2
        H = 8*(E(q)+2*q)+v*q
        assert L==E(p)-2*p+4*(E(E(q))-4*q)
        assert E(L)-10*L-4*out['C']==E(E(H)-2*H)
        print('Euler operator identity agrees', flush=True)

    def angular(self):
        # Set u=1/p in the universal substitution at generic angle.
        # z=K(X/n+I)/j, so F=-z B and U=z V. Treat B,V as
        # independent on this larger formal chart.
        Y,t,a,b,s,U,V,F,B,z,J,e,b11,b02,b20 = self.get('Y t a b s U V F B z J e b11 b02 b20')
        coords = 'y v a b s u z c m H'.split()
        ctx = fmpq_mpoly_ctx.get(coords)
        vals = (Y,t,a,b,s,z*V,V,-z*B,B,b02-b20+J*e*b11+13*self.one/4)
        table = {}
        for line in (here/'shift.txt').read_text().splitlines():
            if line.startswith('form '):
                _,k,f = line.split(' ',2)
                table[k] = self.red(fmpq_mpoly(f,ctx).compose(*vals))
        field = {k:table[l] for k,l in zip('YtabsVB','yvabszm')}
        field['z'] = 2*(z-t)
        D = lambda f:self.deriv(f,field)
        lam = a-b*t
        assert D(-z*B)==table['c'] and D(z*V)==table['u']
        A,C = self.one,t
        # Q_i = (P_i-jT_i)/(Y(1-t^2)). After the exact 1-t
        # division keep (Y(1+t))^{-1} as T.
        T = self.g['T']
        env = dict(v=Y*(1-t**2), A=B*(1+t)*T, D=-V*(1+t)*T, w=self.zero)
        for i in range(6):
            env[f'P{i}'] = A
            g, rem = divmod(A-C,1-t)
            assert not rem
            env[f'Q{i}'] = T*g
            A,C = D(A)+(i+1)*lam*A,D(C)+(i+1)*lam*C
        for lab,key in zip('QCMN', (None,None,'R','N')):
            face = self.scaled[lab].subs({'u':0})
            assert not self.dif(face,'iv')
            val = Y*self.at(face,env)
            target = self.zero if key is None else table[key]
            rem = (val-target)%(Y*(1+t)*T-1)
            if rem:
                print(lab, 'difference',len(rem), str(rem)[:380], flush=True)
            assert not rem
            print('Generic projected row',lab,'agrees',flush=True)


if __name__=='__main__':
    try:
        q=Check()
        q.laurent(*equations())
        q.regular()
        q.normal()
        q.angular()
        print('Both comparisons passed')
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
