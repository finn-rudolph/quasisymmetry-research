# Round close: knowledge graph

You tidy the structure of the knowledge graph after round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch
`swarm`). Read `rules/COMMON.md` and `knowledge/graph/README.md`. Cores <a-b>.

Look at the facts the round added or changed (`git log` of the round on `knowledge/graph/`), and at the facts they
touch:
- duplicates and restatements that should be merged or marked `supersedes`;
- missing or wrong `depends_on` links;
- open facts that a later fact has settled;
- statements whose wording no longer matches their evidence.

Do not change grades; the record's referee checks them. Run `swarm/sw facts check` until it passes.

Do not commit. End with a table: fact -> merged / linked / closed / reworded / kept, with the reason.
