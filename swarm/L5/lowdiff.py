"""How much the low-degree part moves between consecutive chain stages: |y_N - pad(y_{N-1})| restricted to degree <= K."""
import sys, numpy as np
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart
tag, N = sys.argv[1], int(sys.argv[2])
So, S = Chart(N - 1, fix_Xe=1.0, fix_C=0.7), Chart(N, fix_Xe=1.0, fix_C=0.7)
fo = f'swarm/L5/chain_{tag}_N{N-1}.npy' if N - 1 > 5 else 'swarm/L5/sol_N5_ge_c0.7_s4.npy'
yo, y = S.pad_from(So, np.load(fo)), np.load(f'swarm/L5/chain_{tag}_N{N}.npy')
print(f"N={N}: |dy| on degree<=K:", " ".join(f"{K}:{np.linalg.norm((y - yo)[S.degy <= K]):.1e}" for K in range(1, N + 1)))
