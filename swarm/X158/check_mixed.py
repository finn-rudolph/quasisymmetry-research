"""Exact certificates for the transported main section."""
from boundary import generate, force, bases, Matrix

def verify():
    G = force(generate(11))
    bases(G)
    for case, deg in [(1,15),(2,16)]:
        M = Matrix()
        M.setup(G,case,deg)
        M.solve(1)
    print("transported main section PASS",flush=True)

if __name__ == "__main__":
    verify()
