import sympy as sp
from nae import *
nae = NAE(2)
s2 = order_system(nae, 2)
print(s2["labels"])
rank, LN, conds = analyse(s2)
for c in conds:
    print("  cond:", c)
