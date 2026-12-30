# UD integer and fraction provenance

**UD-INT-001 · v1.0 · LOCKED · 30 December 2026**  
**Authority** — Benjamin Walker Mayes, project directive.  
**Scope** — Unified Dynamics (UD), including new work and reuse of earlier results.  
**Physical Promotion = 0.**

## 1. Binding rule

**UD is integer-based at its foundation. Every native integer must have a traceable origin in tetrahedral geometry and its admissible dynamics. Every fraction must explain both integers and the operation that relates them.**

For any proposed fraction, answer three questions before using it in a native claim.

1. **Why this numerator?** Identify exactly what is counted, selected, transferred or computed. Show the labeled objects, orientation, multiplicity and exclusions that give this integer.
2. **Why this denominator?** Identify the actual whole, reference population, number of recipients, period, normalization or other divisor. Derive its integer value independently of the desired answer. Prove it cannot vanish in the claimed domain.
3. **Why this division?** State the geometric identity, dynamical update, conservation constraint or counting argument that requires this particular quotient for this observable. Explain who receives what, why those weights apply and what happens to any remainder. For a quotient that represents no allocation, identify the equation that forces division and its meaning.

Three affirmative answers are necessary for admission. A count can establish a geometric fact on its own. A coefficient controlling evolution also requires the law selecting that count for that role. Each new interpretation requires its own proof.

## 2. How to record the proof

Each claim may cite a previously verified record for the same object, version and use. Expand the full chain on first use.

| Record | Required evidence |
|---|---|
| Object | Name, version, claim type, carrier, observable, units, metric and scope |
| Integer sources | Separate derivations for the raw numerator and divisor, with source version, section or ledger ID and all dependencies |
| Division | Equation or explicit map between the two objects, selection rule, competing alternatives and the reason the selected operation applies |
| Split | For an allocation, identify the conserved quantity, recipients, weights and verification of the total. For a signed balance, document directions and cancellations. For another ratio, state its comparison or algebraic meaning. |
| Arithmetic | Preserve the raw signed pair, nonzero-domain proof, common factor, cancellation, reduced pair and sign. Keep zero's original denominator and mechanism. |
| Realization | For actual indivisible transfers, give the integer event counts, a justified batch or a remainder rule. Distinguish exact accounting from actual events, averages and probabilities. |
| Decision | Verification method, result, dependencies, status, unsupported uses and what would reopen them |

For a raw pair \(N,D\in\mathbb Z\), \(D\ne0\), record \(g=\gcd(|N|,|D|)\) and the reduced pair

\[
(n,d)=\big(\operatorname{sgn}(D)N/g,\ |D|/g\big).
\]

The common factor divides both quantities by definition. The reduction preserves the ratio. It does not change the original count domain or confer a new physical meaning on either reduced integer.

For a reduced share \(n/d\) of \(M\) indivisible units, an exact single-event allocation requires \(d\mid M\), since \(d\mid nM\) and \(\gcd(|n|,d)=1\). If this fails, the proposed event is inadmissible at that granularity. A batching or remainder mechanism needs its own derivation.

## 3. Enforcement

- Apply the rule recursively to every primitive, factor, intermediate quotient, reciprocal, exponent, normalization, implicit scale, matrix solve and final result. An integer written over one needs a source for that integer and a reason the reference unit applies.
- A decimal, percentage, fitted value, convenient step size or arithmetic expression made from approved numbers cannot bypass the rule. Preserve the exact derivation before displaying an approximation. Show why each operation enters before target comparison.
- Integer primitives may generate symbolic outputs such as roots of integer characteristic polynomials. Keep the polynomial, branch and observable. No such output becomes a free primitive. A real-valued model without native integer provenance remains conditional.
- **AUTO_FREEZE** native use whenever an integer, divider, weighting, granularity or selection law is missing. Mark the dependency **OPEN**. Carry the restriction through all dependent claims, including later exact simplifications. Reopen through a versioned derivation and verification of the missing step.
- **Preserve history.** Archive prior labels and proofs unchanged. Apply this stricter rule when an older result is reused. Isolate illustrative values, protocol controls, instrument settings, measurements and external comparisons from the native derivation. They may support conditional tests with their own provenance.
- A passing receipt establishes eligibility only for its proved use. No automatic promotion to a dynamical or physical law follows. Amend this rule explicitly by version.

## 4. First decisions under the rule

### PASS for ownership only — one shared face

In the pair ABCD and ABCE there is one unique shared triangle ABC and two incident tetrahedra. Assign its accounting weight once. If the ownership rule is invariant under exchange of the two incident cells, the weights satisfy

\[
w_D+w_E=1,\qquad w_D=w_E,\qquad 2w_D=1.
\]

Thus each weight is \(1/2\). The numerator counts one face contribution. The denominator counts its two owners. Conservation and equal treatment force the split, with common factor one. The weights sum to one. A single indivisible packet cannot be assigned half to each in a single event. No clock step follows from this calculation.

**Source** — UD Coefficient Provenance Ledger v0.39, Q165, Q169, Q174 and Q177–179.

### AUTO_FREEZE for native use — the demonstration step

In Shared Logic and Local Ticks v0.2, \(h=1/2\) was selected for a demonstration. No source law established a reference step or required its bisection. All three displayed step choices remain protocol controls. The Cayley update and transfer also remain modeling assumptions.

**Conditional arithmetic check.** For \(h=p/q\), \(q>0\), the signed DE response to a unit D pulse is \(-2pq/(q^2+5p^2)\). The factor two comes from combining the opposite terms in the proposed update. Five is the contrast eigenvalue of the new complete graph on the five vertices. The sign comes from orientation. The choices \(p=1,q=2\) were supplied. They produce the raw pair \((-4,9)\). Squaring gives omitted support \(16/81\). Conservation relative to unit input gives retained support \((81-16)/81=65/81\). All three pairs are coprime. This explains the arithmetic conditional on the step without selecting the step.

The determinant in §4 of that note evaluates to \(6270/39366\), reduced by the common factor 6 to \(1045/6561\). It measures invertibility in this test. It is not an allocation fraction. These test values remain **EXACT conditional** and **AUTO_FREEZE as native constants**. The general algebraic identities retain their stated hypotheses.

**Source** — UD Shared Logic and Local Ticks v0.2, §§2–5 and 7, companion replay functions tick_test and exact. UD Coefficient Provenance Ledger v0.39, O03, Q174–175.

### OPEN for a new interpretation — count domains

The four vertices of the tetrahedron admit \(4!=24\) permutations. Its six edges form three opposite pairs. With one binary label per pair, the declared fiber has \(2^3=8\) labels. Given a designated reference, seven labels remain. The full frame–fiber product contains \(24\cdot8=192\) pairs. Taking all seven nonreference labels in every frame selects \(24\cdot7=168\) pairs. Its counting fraction \(168/192\) reduces by 24 to \(7/8\). This is the uniform count of that specified subset. It supplies no empirical frequency.

Preserve the separately recorded \(7/192\) structural ratio. Calling it the fraction of selected pairs would require identifying seven actual pairs or proving a different weighting rule. A count of five response dimensions likewise requires a separate allocation law before it can divide a dynamical coefficient. Neither historical result is silently replaced.

**Source** — UD Coefficient Provenance Ledger v0.39, P03–06, F06, C01, C05–06. The v0.44 continuation delta H07–10 also distinguishes arithmetic factorization from a composition law.

## 5. Record of adoption

This amendment implements the project owner's directive. It supplements the provenance ledger and is consistent with the dependency and history safeguards in the UD Governance CRL-2 Subdivision proposal v1.0, §§2, 4–5. The lock concerns admissibility of claims. It certifies no physical mechanism. The examples are a targeted audit, not a completed reclassification of the entire ledger.
