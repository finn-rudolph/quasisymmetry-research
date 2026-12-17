# X273 · Memory assessment for ORCH

At abcd6dc, ORCH reported 253003324 KiB and rising for ClockProfileIdentity
in 33403879 (259.1 GB, 241.3 GiB). The preceding ClockProfileSteps
completed at 135703660 KiB (139.0 GB, 129.4 GiB). These are separate
module measurements in a sequential build with one Lean thread.
768 GiB is the reservation. Neither the final peak nor an arithmetic
verdict was available. Leave that job running.

**One simple split.** The likely driver is M through order six. Its
packed row has 763 decoded terms, compared with 241 for the cubic
row and 45 for the quadratic. U² times that series at order six
already needs orders zero through six. Checking the seven projected
rows one at a time would repeat lower mixed orders while retaining
the largest calculation. Instead separate the terms involving slots
25 and above from the earlier terms, retaining the original right fold.
One auxiliary input for the seven coefficients of that suffix per
profile allows two successive exact kernel decisions. No need to
recheck the triangular solves or either downstream computation from
scratch. Preserve the running pin as fallback.
