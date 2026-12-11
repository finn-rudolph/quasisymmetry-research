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
