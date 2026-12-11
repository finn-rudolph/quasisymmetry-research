# Kernel timing requests

## series_profile

In a cluster checkout of X134 with the data cache of X118, use two cores, 256 GiB total, two hours. Build QS.Data.M152CurveIiAlt2SeriesDe and QS.Data.M152CurveIiAlt2SeriesR3H04 first. From lean/ run the following loop once for each row in parallel, with separate output per phase. The local lane also measures the small phases. Keep the output of all completed commands if one exceeds memory.

```sh
for row in De R3H04; do
  (
    for phase in import speed expected comparison chart_u chart_e structure computed; do
      bash ../swarm/X134/cluster/profile.sh "$row" "$phase" > "profile_${row}_${phase}.log" 2>&1
    done
  ) &
done
wait
```

These distinguish import, input and speed checks, proposed coefficients, the cost of comparing equal explicit polynomials, chart intermediates, residual computation forcing the window, and forcing every computed polynomial. The previous end-to-end benchmark is in X118/timeout_measure. Return the timing lines and any errors. All probes use a finite heartbeat limit.

## curve_de

Build the actual public De proof modules with the finite limit and sharing on branch X134. In lean/ run `LEAN_NUM_THREADS=1 /usr/bin/time -v lake build QS.Proofs.M152CurveIiFullSeriesDeAccept`. One core, 96 GiB, one hour, using the X118 data cache. This builds the Alt2 theorem first. The original measured De ran in 14:39 at 60.2 GB. Return both built proof modules and the timing/build logs. This gives two completed kernel proofs while the lane tests faster expansion.
