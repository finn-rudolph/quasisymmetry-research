X81 referee, part C (reflected class T and cluster results), 5 Dec. All runs: SW_CORES=14 SW_MEM_GB=1 swarm/sw run X81 ...

1. Cluster inputs: regen_hashes.txt (all seven inputs regenerate bit for bit from their pinned commits).

2. Independent engine: indep_modes.py. Written from scratch: v = e^{lam phi}(a,b,c), div v = 0, (sym Dv)B = 0 with
   B = (s_z, 1, -s_R), s = dW, standard cylindrical strain formulas, normalized GS with arbitrary U, P series.
   It solves degree by degree for all fresh unknowns: mode coefficients with no parity assumed, all flux coefficients
   (even in y with --reflected), and profile coefficients. Options: --jordan (lam = 0, source alpha d_phi + beta d_z),
   --hjordan (lam = i, horizontal translation/rotation source, a(0) = c(0) = 0), and --real (real flux and profiles,
   mode split into real and imaginary parts).
   compare_mixed2.py / compare_charts.py: order-by-order zero sets against the lane's generators (even_exponent,
   even_exp_pure, even_rotation, reflected_jordan) at fixed rational geometries; the univariate eliminants agree
   EXACTLY, and both systems become [1] at the same order:
     mixed (ESN chart)   ell,d,lam,w = 3,2,1/2,1/3 | 2,3,2i,i/3 | 1/2,1/3,3,-2      cubic in h, then [1]
     pure diagonal       2,3,1/2 | 5,1/2,3                                         quadratic in V0, then [1]
     pure shear          2,3,1/2 | 1/4,2,2i                                        linear in V0, then [1]
     zero-angular Jordan 2,3 | 1/2,1/3   (alpha=-1, beta=d(ell-1) reproduced)       cubic in V0, then [1]
     horizontal Jordan   2,3,k=1/2 | 1/2,2,k=-3                                     cubic in h, then [1]
   control_real.py: the --real mode reproduces the lane's horizontal cubic exactly.
   forced_real.py (real flux, NOT assumed even, diagonal Hessian ell=2, d=3):
     mixed lam=2i, w=i/3 (w != L): same eliminant as the reflected run, no odd flux freedom.
     mixed at w = L = 2i/3: an extra parameter J with odd flux -J x^2y/4 + J y^3/12 (the lane's formula), J=0 forced
       at step 5, [1] at step 6.
     horizontal Jordan k=1/2 (gk != 1): same as reflected. k=1/9 (gk = 1): the same extra cubic J, forced 0 at step 5.
     pure strains lam=2i: same as reflected.
   Tilted horizontal pure charts (ell=2, d=3, b=1/3, real unrestricted flux, --hjordan --real): u=0,w=1 and u=1,w=0
     inconsistent at step 5 (numeric residuals), all profiles and Cauchy data free.
   Strict lam = i (no source), tilted, unrestricted: (u,w) = (1,0), (0,1), (1,2/7) inconsistent at step 2-3.

3. Reruns of the lane's certificates: rerun.sh, rerun2.sh, summary in rerun_summary.txt, logs rerun_*.txt.
   All identical to the lane's logs, except diagonal_exact.py at HEAD, which fails with NameError (necessary_res not
   imported; line 108 corrupted to `prenecessary_res(v,H,1)`). The five diag_*_q.txt logs reproduce identically
   with the a5303ca version of the script (rerun_a5_*.txt). Two-prime local runs were made from an archive of HEAD
   (cf11497) in the scratchpad, so the lane's scratch/ was not touched. Their input hashes equal the lane's logs.
