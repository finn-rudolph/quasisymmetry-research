import sys, numpy as np
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart
N, f = int(sys.argv[1]), sys.argv[2]
S = Chart(N, fix_Xe=1.0, fix_C=0.7, extra=tuple(sys.argv[3:]))
y = np.load(f)
print("max |coef| by degree (X,beta,C,D):", " ".join(f"{k}:{np.max(np.abs(y[S.degy == k])):.2e}" for k in range(1, N + 1)))
