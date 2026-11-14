#!/usr/bin/env bash
# compact view of a boz3 log: tl.sh LOG [N]  -> last N iterations: it, per-line rms breaking, total, lin floor, dB_in, |da|, secs
f=$1; n=${2:-5}
head -2 "$f" | cut -c1-160
grep "  it " "$f" | tail -n "$n" | awk '{ s=$1" "$2; for(i=1;i<=NF;i++){ if($i=="breaking/line"){ s=s" ["$(i+1)" "$(i+2)" "$(i+3)" "$(i+4)" "$(i+5)" "$(i+6)"]" } if($i=="total"){s=s" tot "$(i+1)} if($i=="floor"){s=s" lf "$(i+1)} if($i=="in/all"){s=s" dB "$(i+1)} if($i=="|da|"){s=s" da "$(i+1)} } print s" "$NF }'
grep -E "done|Traceback|Error|stopped|no damping" "$f" | tail -2
