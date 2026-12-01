# The Tamari order on maximum Boolean antichains: Garber et al.'s question

**Authors:** Haobo Ma, Wenlin Zhang

In answer to the first sentence of Question 6.2 of Garber, Goltermann, Horiatakis, König and Gottesman’s Counting Boolean Antichains (§6, p. 22, arXiv:2608.27126v2), a nested-interval encoding identifies the maximum Boolean antichains on trees with n+1 internal nodes, ordered by inclusion of their generated ideals, with the Tamari lattice on n internal nodes. This order agrees with noncrossing refinement and with Dyck-path height order only for n=1,2. The same intervals count the size-k families contained in a maximum family. We also describe the maximum-family order in any finite distributive lattice.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24637598](https://doi.org/10.5281/zenodo.24637598)
- Concept DOI: [https://doi.org/10.5281/zenodo.24637597](https://doi.org/10.5281/zenodo.24637597)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [garber-et-al-2026-tamari-boolean-antichains](https://mathesis-omega-research.apps.chrono-ai.fun/papers/garber-et-al-2026-tamari-boolean-antichains?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The Tamari order on maximum Boolean antichains: Garber et al.'s question. Mathesis, version 2. https://doi.org/10.5281/zenodo.24637598

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S3/Combinatorics/Lattices/Tamari/GarberQuestion62.lean#L158) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S3/Combinatorics/Lattices/Tamari/GarberQuestion62.lean#L158) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S3/Combinatorics/Lattices/Tamari/GarberQuestion62.lean#L158) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S3/Combinatorics/Lattices/Tamari/GarberQuestion62.lean#L158) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S3/Combinatorics/Lattices/Tamari/GarberQuestion62.lean#L158) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
