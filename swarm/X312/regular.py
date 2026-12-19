"""Use regularity at K=0 to prune the last two solves in curl.py."""
import traceback
from flint import fmpq as Q
from curl import Disk


def xy2(s):
    A, B, K, I, u, v = s.A, s.B, s.K, s.I, s.u, s.v
    return (((A-K)*I**2/2-s.one/4)*(u*u-v*v)+B*I**2*u*v,
            B*I**2*(u*u-v*v)/2+((K-A)*I**2-s.one/2)*u*v, s.O)


def polar(s, j, p, V2):
    """Only orders 1, 2 and j contribute to this response at j+1."""
    s.V[2] = V2
    s.source["j2"] = s.source["j4"] = s.O
    s.density = s.SG = s.Sb = s.SJ = {i:s.O for i in range(6)}
    for h in range(3,j):
        s.V[h] = (s.O,)*3
    for h in range(1,j):
        s.forward(h)
    s.V[j] = (s.O, p*s.u**j, s.O)
    s.step(j+1)
    return s.last[-1]


def pole_test():
    for j in (3,4):
        s = Disk(1)
        K, B, Ki, A, I, n = s.K, s.B, s.g["Ki"], s.A, s.I, s.n
        z = polar(s, j, (s.g["U"]+B*s.g["V"])*Ki, xy2(s))
        Qnext = s.reduce((j*n*s.disk(z,j,0)+s.D(s.disk(z,j,1)))/(j+2))
        high = 4*j*n*n*I**2*Q(1,j+2)
        low = j*n*n*Q(1,j+2)
        U, V = s.g["U"], s.g["V"]
        expected = (B*U-V)*high*Ki**2 + low*Ki*(
            (2*j*A*I**2-(j+2))*B*U+((j+2)-2*(j-2)*A*I**2)*V)
        assert Qnext-s.cut(Qnext, "Ki") == expected
        print("Pole test j =", j, "verified:",expected)


class Regular(Disk):
    def invert(self, f):
        (m,c), = f.to_dict().items()
        assert sum(m) == sum(m[3:7])
        powers = list(m)
        powers[3:7] = [m[4],m[3],m[6],m[5]]
        u = self.ctx.from_dict({tuple(powers):1/c})
        assert self.reduce(u*f) == 1
        return u

    def pivot(self, nm, k, b, var):
        z = self.ku(self.data[nm], k,b)
        c = self.d(z,var)
        assert not self.d(c,var)
        y = self.reduce((self.g[var]*c-z)*self.invert(c))
        assert not self.d(y,var)
        assert not self.replace(z,{var:y})
        for tab in (self.source, self.data):
            for name in tab:
                tab[name] = self.replace(tab[name], {var:y})
        self.moves.append((nm,k,b,var,c))
        print("pivot",nm,(k,b),var,c,"to",len(y),"terms")

    def update(self):
        for tab in (self.V, self.F, self.W):
            for k, vec in tab.items():
                tab[k] = tuple(self.replace(z,self.source) for z in vec)
        self.prepare()

    def strip(self, j):
        x, y, t = self.V[j]
        assert not self.d(t,"Ki") and not self.d(x,"Ki")
        residue = self.ku(self.disk(y,j,0), -1,1)
        assert residue
        regular = self.cut(y,"Ki")
        assert y == regular + self.u**j*self.g["Ki"]*self.B*residue
        self.V[j] = (x,regular,t)
        return residue

    def complete3(self):
        self.prepare()
        self.step(2)
        self.step(3)
        common = [("Q2",0,1,"b11"), ("C32",0,1,"c21"), ("Q2",1,0,"b02")]
        cases = {
            1: [("Q3",-1,0,"b20"), ("C32",1,0,"j2"), ("Q3",1,0,"c12"),
                ("Q2",0,0,"pp"), ("C32",0,0,"I4"), ("Q3",0,0,"c30"),
                ("Q3",0,1,"U")],
            2: [("C32",1,0,"j2"), ("Q3",1,0,"c12"), ("Q2",-1,0,"b20"),
                ("Q2",0,0,"pp"), ("Q3",-1,0,"c30"), ("C32",0,0,"I4")]}
        for key in common+cases[self.a]:
            self.pivot(*key)
        self.update()
        if self.a == 1:
            assert self.V[2] == xy2(self)
            assert all(not z for z in self.data.values())
            assert not self.source["U"]
            assert self.source["j2"] == self.n*(1-2*self.A*self.I**2)/4-self.g["V"]
            self.y3 = self.strip(3)
            assert not self.d(self.y3, "V")
            f = self.cut(self.y3,"I2")
            assert self.reduce(f-((self.A-self.g["Ai"])*self.om**2/3+self.one/2)) == 0
            print("Third binormal pole", len(self.y3), "terms; I=0 gives",f)
        else:
            assert all(not self.d(z,"Ki") for v in self.V.values() for z in v)

    def complete4(self):
        self.step(4)
        for key in [("C43",0,0,"e13"), ("C42",0,1,"e31"),
                    ("C43",0,1,"e04"), ("C42",1,0,"e22"),
                    ("Q4",1,0,"e40"), ("Q4",0,0,"pp2")]:
            self.pivot(*key)
        if self.a == 2:
            self.pivot("C43",1,0,"U")
            assert not self.source["U"]
        self.update()
        if self.a == 1:
            self.y4 = self.strip(4)
            self.d4 = self.ku(self.data["C42"],0)
            print("Regular shape 4; y4 pole",len(self.y4),"D",len(self.d4))
        for key,p in self.data.items():
            if p:
                print("remaining",key,"terms",len(p),"degrees",p.degrees()[:3])
        for j,V in self.V.items():
            print("shape",j,"terms",*[len(p) for p in V], "degrees",*[p.degrees()[:3] for p in V])

    def complete5(self):
        self.step(5)
        print("last work", *[len(f) for f in self.last])
        tests = self.projections()
        if self.a == 1:
            assert not tests["H"]
            assert all(not self.d(z,"Ki") for z in self.last)
            self.top = tests["L"]
        else:
            self.top = tests["B"]
            I, A, o = self.I, self.A, self.om
            assert not self.reduce(self.top+2*o**3*(A*((I-A*o)**2+13*o**2)-10*(I-A*o)*o-2)/3)
        print("last projection",len(self.top), "terms, variables",
              [n for n,d in zip(self.names,self.top.degrees()) if d>0])

    def run(self):
        self.complete3()
        self.complete4()
        self.complete5()


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        pole_test()
        for a in (1,2):
            print("Speed",a)
            p = Regular(a)
            p.run()
        print("PASS. Pole responses and regularity-pruned calculations.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
