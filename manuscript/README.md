# The Tamari order on maximum Boolean antichains

Build `note.pdf` from `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`), or run `pdflatex note.tex` twice in this directory. The bibliography is included in the LaTeX source.

Run `python3 verify.py` to reproduce the finite counts in `finite-check.txt`. For each `n = 1, 2, 3, 4`, the program enumerates Boolean antichains in the Tamari lattice with `n+1` internal nodes by checking the Boolean identity on every pair of subfamilies of each candidate. It tests the reflected endpoint comparison on every ordered pair of maximum families and counts the distinct subfamilies of maximum families at each size.

The declaration `D5.S3.Combinatorics.Lattices.Tamari.result` in the [Lean source](https://github.com/the-omega-institute/trureturing/blob/85c46da0f9690e344c90806ae73b8257353526fa/D5/S3/Combinatorics/Lattices/Tamari/GarberQuestion62.lean#L158) proves Theorem 1, including the comparison with transported Tamari order on Dyck paths. The interval count, distributive product, and count for generated upper sets are written proofs.

Haobo Ma and Wenlin Zhang. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
