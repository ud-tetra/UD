# Binding comparisons · UD v0.1

31 December 2026 · Physical Promotion = 0 · Internal mathematical development

The [addendum](UD_Binding_Comparisons_v0.1.md) defines four different comparison classes. Start with §1, then see §3 for all bipartitions and §5 for the exact nine-cell certificate. The [claim ledger](claims.csv) lists the limits. [Governance record](governance.json) identifies the two pinned source revisions of UD-INT-001 v1.1.

## Reproduce the fixed-link sign

Use the [complete archive](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/ud-binding-20261231/UD_Binding_Comparisons_Replay_v0.1.zip) for the saved matrix. The GitHub capture contains its SHA-256 and the code to reconstruct a witness. All scripts run offline after installing dependencies. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. Allow 2 GiB of available memory. Keep assertions enabled.

```sh
python3 -m pip install numpy==2.3.5 scipy==1.17.0 sympy==1.14.0
python3 -B replay.py
```

The default run checks the supplied witness with integer arithmetic and exact matrix solves. It requires no floating-point search. Recompute a witness from the source-only GitHub folder or compare with a new search using

```sh
OPENBLAS_NUM_THREADS=3 OMP_NUM_THREADS=1 python3 -B replay.py --search
```

In search mode, binary64 solver and Cholesky roundoff may change the candidate. Only the strictly positive integer row tests decide. A different successful witness proves the same sign. A failed candidate proves nothing. No fresh random input, hardware data or hidden calibration is needed. The analytic results are proofs for review, with finite checks, and have no external review receipt here.

## What is preserved

- [pair_and_cuts.py](pair_and_cuts.py) and [receipt](pair_and_cuts.json) construct an integer one-pair trial, recompute the exact Rayleigh comparison and test the cut counting argument on four chain sizes.
- [dual.py](dual.py) and [receipt](dual.json) certify the opposite side with different pins and two potential calculations. There are 3,081 rows on the space of same-sign pairs. Dense storage scales as the square of this row count. The Gram multiplication scales as its cube. No square matrix on the entire four-slot space is constructed.
- The archive's Y.i32 stores the lower triangle of the integer Gram factor in increasing row order, then increasing column order including the diagonal, signed little-endian 32-bit entries and no header. The dimension is the number of unordered distinct site pairs. Its SHA-256 is in dual.json. No pickle or executable serialization is used.
- [origins.py](origins.py) rebuilds the [expression record](origins.json) from its exact parents. [arithmetic.txt](arithmetic.txt) is the pinned checker's output. The checker file is copied byte for byte from the two source revisions in governance.json.
- SHA256SUMS covers the common text files. The saved factor is verified using the digest in dual.json. The repository manifest and event are external capture metadata.

## Negative controls

The identity-only witness fails the sufficient dominance test. The interaction gain at a fixed split disappears when its cross term is removed. The positive ground diagonal includes both compact and widely separated coincidences. Neither the finite split comparison nor a copy comparison is a proof of bulk binding.
