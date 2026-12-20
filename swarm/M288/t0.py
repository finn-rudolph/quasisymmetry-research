import sys, sympy
print(sys.version, sympy.__version__)
try:
    import flint
    print("flint", flint.__version__)
except Exception as e:
    print("no flint", e)
