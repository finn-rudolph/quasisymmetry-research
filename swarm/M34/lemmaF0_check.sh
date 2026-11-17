#!/usr/bin/env bash
# All machine checks behind Lemma F0 (theorem.md Sec. 2), about 6 minutes on cores 10-12; prints the decisive lines.
cd "$(dirname "$0")/../.."
run() { SW_MEM_GB=2 swarm/sw run M34 "$@" 2>&1 | grep -v '^\[sw\]'; }
echo "== sanity: g(x0) != 0 reproduces M27's table (first rows)"
run swarm/M34/f0_fuchs.py --M 0 --K 2 --C 1 --NA 2 --tag chk --eqs R1_im,T11_im | grep -E "sig0  \* 8\*\(10\*h0 \+ a1\)\*\(j\)|sig0  \* 128\*\(h0\)\*\(2\*h0 \+ a1\)\*\(j\)\*\(j - 1\)"
echo "== table (iv), all a_i symbolic (j, h0, a2..a8), then the assertions"
SW_TIMEOUT=1800 SW_MEM_GB=2 swarm/sw run M34 swarm/M34/f0_fuchs.py --M 1 --K 4 --C 4 --NA 8 --tag s1full --quiet 1 --eqs R1_im,T11_re,T11_im | grep -E "background check|saved"
run swarm/M34/f8_assert.py swarm/M34/runs/s1full_M1_K4_C4_NA8.pkl | tail -1
echo "== remainder orders (2.2): situations S0, S1, S2"
for cfg in "1 1 0 1" "1 1 1 1" "2 1 1 1"; do run swarm/M34/f3_remainder.py $cfg | grep -E "offsets|R1_im|T11" | cut -c1-70; done
echo "== nonlinear end-to-end checks (needs runs/s1_M1_K5_C5_NA4.pkl: f0_fuchs.py --M 1 --K 5 --C 5 --NA 4 --tag s1 --quiet 1)"
[ -f swarm/M34/runs/s1_M1_K5_C5_NA4.pkl ] || SW_TIMEOUT=1800 SW_MEM_GB=2 swarm/sw run M34 swarm/M34/f0_fuchs.py --M 1 --K 5 --C 5 --NA 4 --tag s1 --quiet 1 > /dev/null
for j in 2 3 4 5; do for st in 0 1 2 3; do
  run swarm/M34/f4_check.py swarm/M34/runs/s1_M1_K5_C5_NA4.pkl $j 4 $st | tr '\n' ' ' | sed -E 's/ +/ /g' | cut -c1-330; echo
done; done
