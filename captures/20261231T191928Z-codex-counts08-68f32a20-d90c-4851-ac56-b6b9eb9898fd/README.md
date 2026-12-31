# Unified Dynamics · What the counts reveal · v0.8

**31 December 2026 · Constructor-checked research addendum · Physical Promotion = 0**

Read [the manuscript](UD_What_the_Counts_Reveal_v0.8.md) first. For the new result start at §5.4. For the coefficient audit use §2 and [audit.csv](audit.csv). For the boundary-coordinate question use §4.2. [claims.csv](claims.csv) records scope, dependencies and reopening tests. No frozen source was replaced.

## Exact replay

Use Python 3.12 with SymPy 1.14.0. From the extracted directory, with those dependencies available, run

```sh
python3 -B replay.py
python3 -B controls.py
```

The first command verifies the artifact hashes and regenerates the four outputs in a temporary directory. It requires every output byte to agree. The second uses a separate incidence construction to check the two 90-contact examples through the face operator, including all 36 nonconstant moments. It also checks negative cases. Do not disable Python assertions. No network access, measurement data or randomness is required.

The optional archive check takes a separate local UD repository root containing the complete pinned bootstrap snapshot. It reads 59 split parts. It verifies the 35 named historical text records against the index and re-extracts the 70 early receipts, executing no archived code.

```sh
python3 -B verify_sources.py /path/to/UD
```

## What the files mean

- [SOURCES.md](SOURCES.md) and [sources.json](sources.json) identify exact revisions, file paths, sections and content digests. The three ledger inputs are preserved verbatim. Their legacy decimals and reduced fractions are evidence of historical usage.
- [rules.tsv](rules.tsv) assigns a treatment to each historical ID. [ancestry.json](ancestry.json) contains only the two historical fields drawn from the earlier detailed ledger. [changes.json](changes.json) retains all field-level differences in the six-column comparison, plus the unresolved predecessor hash. The original version labels remain intact.
- [raw_pairs.json](raw_pairs.json) keeps each parent expression, its uncontracted pair and the two integer cross-products. Equality compares a value with a named historical literal or subexpression. It cannot authenticate an interpretation. [results.json](results.json) contains matrix entries, branch intervals, counting records and integer error certificates. Parse large integers with arbitrary precision.
- [VERIFICATION.md](VERIFICATION.md) separates executable checks, proof scope and unresolved questions. [SHA256SUMS](SHA256SUMS) covers every package member except itself and the repository's outer capture manifest.

## Reuse boundary

The model parameter has no calibrated duration. The 90-contact witness uses a temporary abstract event register allowing many incident cells per triangle. The amplitude test compares exactly two constructed possibilities. Its dyadic cut is a designed decision rule after exposure to both cases. There is no claim of general reconstruction, hardware accuracy, or a new physical coupling. Read the sign amendment before using any directed current.
