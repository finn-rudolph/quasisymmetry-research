STATUS 14:16 | now: tracking C43 tables and row-lift generator provenance | since last: read rules and traced keyed and whole-table consumers | next: verify grouping on reconstructed literals, then request cached cluster checks

Branch X262 from 4adc7b5. Pressure project only. M213/M220 audit entry points under cert/.
Keep the C43 keyed comparisons, controls, and whole-table replay. PressureQuarticKeyA/B, KeySound
and Tests/PressureQuarticKeyControls also read the concatenations. The rowlift generator embeds
its own hash in generated headers. RowLiftBase in turn appears in pressure input headers.
