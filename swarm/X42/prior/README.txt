Last updated 2026-11-26 17:16 by the prior-art check of X42 (Claude Opus 5.5)

X42 first test: E_T's ideal on one line mod 65521 (M70's kernel form), plain and weighted. CLAIM-level measurements,
one engine (msolve master build of the workstation, "0.11.0+dev"), cores 0-3, 4 threads, -g 1 -l 44.
Run from the repository root. M70's exact cores were read from the cached build in swarm/M79/scratch/tmp
(read-only; it reproduces M70's L31 input byte for byte, sha256 61732ae3..., as in swarm/M70/cluster/README.md).

Inputs (written to swarm/X42/scratch/, git-ignored; regenerate with these commands):
  M70_TMP=swarm/M79/scratch/tmp swarm/sw run X42 swarm/M70/et_line2.py 2147483647 3,7,0 0,0,1 --variant ker --write swarm/X42/scratch/L31.ms
      sha256 61732ae39dffb5187e009699034705ed5d49ee8b3a865a6eb4a61f4009e09d9f  (= M70's L31: the cores are M70's)
  ... et_line2.py 43 23,26,0 0,0,1 --variant ker --write swarm/X42/scratch/ctl43.ms
      sha256 875a304bd99941bf2389b89ecedd7545cf9646f84edffc05192ec8e452b29835  (= M70's L43; written, not run)
  ... et_line2.py 65521 3,7,0 0,0,1 --variant ker --write swarm/X42/scratch/ls_65521.ms
      sha256 5a34e4e2dcedbddf6ea2843ee5e4ae72e1cce215927d4ccd0980684ee57d0953  (the s-line (3, 7, t), expected empty)
  ... et_line2.py 65521 3,7,0 0,0,1 --variant ker --weights e3_1=1,e3_2=2,e3_3=1,e4_2=4,e4_4=3 --write swarm/X42/scratch/ls_65521_jw.ms
      sha256 9b1b67a7e0a15433f3c3883f0d1ec666ff4ee307d15c7abf5eef26ba5df629d6  (jet weights: the best of --wsearch 4)
  ... et_line2.py 65521 3,7,2 5,11,13 --variant ker --write swarm/X42/scratch/gl_65521.ms
      sha256 5bfc9efdd396d50da028031ab4c5ce4001a185ba28dc2958918b681eb319a1cd  (a generic line; written, not run)
  All inputs lint clean (python -m qslib.msolve lint).

Runs (M104's calibration tool, read-only; variants are Kummer substitutions, so a [1] of a variant is a [1] of the input):
  runs/cal_ls_65521.txt      swarm/sw run X42 swarm/M104/cal104.py swarm/X42/scratch/ls_65521.ms --par t --guard z
                             --out swarm/X42/scratch/cal/ls --timeout 420 --threads 4 --slack 2        (2.6 GB cap)
  runs/cal_ls_65521_m300.txt SW_MEM_GB=5 ... cal104.py swarm/X42/scratch/ls_65521.ms --par t --guard z
                             --out swarm/X42/scratch/cal/ls_m300 --scales 2 --guards 2,4 --no-extend --pairs 300
                             --cap 4.5 --timeout 600 --slack 0 --threads 4                             (4.5 GB cap)
  runs/cal_ls_65521_jw.txt   ... cal104.py swarm/X42/scratch/ls_65521_jw.ms --par t --guard z --out swarm/X42/scratch/cal/ls_jw
                             --scales 1 --guards 1,4 --no-extend --timeout 300 --slack 0 --threads 4   (2.6 GB cap)
  runs/results_*.jsonl.txt   the tool's result rows (input sha256, wall, CPU, peak, degree, build) for the three runs.
  Jet-weight search: et_line2.py 65521 3,7,0 0,0,1 --variant ker --wsearch 4 (with and without w0..w3 = 2): no jet
  weighting in 1..4 puts every unknown into the top forms; the best leave w0..w3 (or three of them) and one jet out.
