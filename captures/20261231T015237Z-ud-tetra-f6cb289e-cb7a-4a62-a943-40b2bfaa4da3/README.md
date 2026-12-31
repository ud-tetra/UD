# UD · Correlation persistence v0.1

**30 December 2026 · Physical Promotion = 0 · Constructor record**

Start with [Can correlations persist without a minimization rule?](UD_Correlation_Persistence_v0.1.md) and the [claim ledger](claims.csv). The field law and hard walls are declared model choices. The identical-amplitude preparation requires no optimized input. The proof separates a positive time average from a permanent pointwise lower bound.

## Reproduce

Use Python 3.10 or later with SymPy 1.14.0. Run the following from this directory with optimizations disabled, the Python default.

    python3 -B verify_dynamics.py
    python3 -B relations/replay.py
    python3 -B spectral/replay.py

The first command checks SHA256SUMS and [the finite receipt](dynamics.json). The other commands verify their own inventories and rebuild the preceding calculations. No proprietary or measured data, external solver, network or prior archive is needed. The proofs of infinite-time statements are analytical. No time integration is claimed.

1. [Spectral and endpoint evidence](spectral/UD_Spectral_Readout_and_SPH_v0.1.md) includes the PB5 sign example, the [hard-sector lower certificate](spectral/SPH_Endpoint_Lower_v0.1.md), an exact product trial and a seven-site domain relaxation.
2. [Relations across disjoint windows](relations/UD_Relations_Across_Disjoint_Windows_v0.1.md) establishes the PB5 intervention, the rank of the neutral cross term and the fixed-wall product comparison.
3. [Persistence](UD_Correlation_Persistence_v0.1.md) specifies the separate dynamic extension. The cross-interaction control, moving preparation and edge-code obstruction are new to this addendum.

Public copies of the two prior records keep the mathematics and computation, omit personal access URLs, and use local references. The earlier witness is repeated unchanged in both subdirectories to preserve standalone verification. Updated local file inventories cover those distribution changes. The primary proof requires no private references. Source and claim scopes are recorded in each manuscript. The public ledger adds claims without superseding older records.

## Limits and costs

The full compressed space has 31⁴ amplitudes. The onset replay instead solves an integer grounded system with 15 + 8(n−1) sites, evaluates two equivalent dipole sums and solves small face systems. Dense inversion has cubic arithmetic cost in the site count before accounting for integer bit growth. Two independent summation formulas require at most quartic work in the window size. Exact checks avoid mesh or time-step effects. Display values are rounded. The finite entropy probe is a proof choice and is uncalibrated. No empirical prediction, instrument result, autonomous formation of a bound object, emission law or physical time conversion is established.
