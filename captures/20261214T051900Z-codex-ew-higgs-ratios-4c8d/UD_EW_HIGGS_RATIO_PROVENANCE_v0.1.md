# UD electroweak and Higgs ratio provenance amendment v0.1

**Status.** Exact conditional mathematics, candidate carrier and projector. Physical Promotion = 0. Target values and expressions were already known. This construction is exploratory and makes no independent prediction.

## Electroweak candidate

Let \(P=\mathbb{Q}^4\) be the \(S_4\) permutation representation on the four \(K_4\) vertices and \(T=\{x:\sum_i x_i=0\}\). Let \(E\) denote the two-dimensional irreducible representation. With the canonical permutation metric, \(\operatorname{Sym}^2_0(T)=E\oplus T\). Its dimension five agrees with the type recorded by C05. This decomposition supplies a three-dimensional summand. Using that summand as a tensor factor for a new carrier is a separate assumption.

**Candidate carrier.** Take \(W=\operatorname{End}(P)\otimes T\) with conjugation on \(\operatorname{End}(P)\) and diagonal action on the tensor product. Its dimension is \(16\cdot3=48\). Neither the matrix-space factor nor its coupling to the shear summand is selected by C05 alone.

Let \(N=\{1,(12)(34),(13)(24),(14)(23)\}\), and write \(P_H=|H|^{-1}\sum_{h\in H}\rho(h)\) for the fixed-space projector of subgroup \(H\). Define
\[
Q=P_N-P_{A_4}+P_{S_4}.
\]
Nested normalized averages commute and have nested images. Hence \(Q^2=Q\). This retains the \(N\)-fixed sector after removing the sign-isotypic sector \(W^{A_4}\ominus W^{S_4}\). The operator is an explicitly chosen projector. The subgroup chain alone supplies no physical reason to remove the sign sector.

In class order \(1,(12),(12)(34),(123),(1234)\), with sizes \(1,6,3,8,6\), the character of \(W\) is \((48,4,0,0,0)\). Thus the fixed ranks for \(N,A_4,S_4\) are \(12,4,3\). The rank of \(Q\) is \(11\), and the complement in \(W\) has rank \(37\). The count \(5\) cannot be the complement of \(11\) in this carrier. The same ranks follow without the character table by counting subgroup orbits on ordered triples and subtracting the orbit counts on ordered pairs, since \(P=T\oplus\mathbf 1\).

The resulting \(\operatorname{rank}Q/\dim W=11/48\) is **EXACT_CONDITIONAL**. A uniformly weighted state on \(W\) gives this fraction as the trace of \(Q\) against \(I/48\). For any density operator \(\rho\), the response is \(\operatorname{tr}(\rho Q)\), which can vary even among \(S_4\)-invariant states (use unit-trace normalized projectors on the retained and discarded subspaces). Uniform weighting is consequently a further choice if the fraction is read as a response.

**Selection controls.** Retaining the entire \(N\)-fixed sector gives \(12/48\) on the same carrier. Keeping the projector rule but taking the equally dimensional sign-twisted carrier \(\operatorname{End}(P)\otimes(T\otimes\mathrm{sgn})\) changes the fixed ranks to \(12,4,1\) and gives \(9/48\). The twist is an alternative symmetry-only carrier; this does not claim it is the shear \(T\) in C05. These controls establish underdetermination by the dimension and abstract symmetry. No friction action, coupling normalization, or transport law into a specified electroweak observable has been derived. Screening remains **OPEN**. A numeric shift to a known target would be a fit.

## Higgs candidate screen

The structural dimension \(\dim\operatorname{Sym}^3(E\oplus T)=\binom{7}{3}=35\) is exact for the designated cubic shear space. Its character is \((35,3,3,2,-1)\), with irreducible multiplicities \((3,2,3,5,3)\) in order \((\mathbf1,\mathrm{sgn},E,T,T\otimes\mathrm{sgn})\). All copies of \(E\) together have rank six. Selecting a rank-two copy in the three-copy \(E\)-isotypic block requires specifying a multiplicity-space direction. Symmetry alone permits many such projectors. Hence \(35-2=33\) is conditional on a rank-two removal rule. The ledger excerpt and the historical Higgs expressions do not identify the chosen operator with this cubic construction.

A separate natural candidate for dimension \(256\) is \(H=\operatorname{End}(P)^{\otimes2}\). Its character \((256,16,0,1,0)\) gives isotypic ranks \((15,7,42,108,84)\). No sum of whole isotypic blocks has rank \(33\) or \(35\). This excludes those ranks for projectors built solely from the central isotypic projectors on this particular \(H\). Equivariant projectors that select within multiplicity spaces remain possible. A map relating the cubic sector to the 256-dimensional carrier and a dynamical reason to select that sector are both **OPEN**. Arithmetic and representation dimensions do not determine a quartic coefficient.

The alternative product is exactly \((185/192)(3/4)=185/256\). Multiplying a mass by this dimensionless ratio assumes the claimed mass map and is a distinct typed operation from a quartic coupling. The breathing-mode square-root proposal remains **OPEN** until the breathing operator, its \(\lambda\), normalization, retention-factor placement, and the map to a mass readout are fixed. The reported form was not supplied in full in the input. This amendment neither chooses among mass candidates nor infers a mass.

## Ledger dispositions and dependencies

- **B01 \(3/13\)** stays **SOURCE_STRATUM / REBUILD-REBASE**. The recovered v0.85 portal ledger explicitly records this status.
- **Historical \(3/11\)** is **SOURCE_STRATUM** for electroweak use. The arithmetic \(9/(9+24)=3/11\) follows from the weights in the historical manuscript. The implication that those weights define a physically normalized coupling remains open. This amendment sets no precedence between the legacy ratios.
- **\(11/48\)** enters as **EXACT_CONDITIONAL** for the displayed carrier and projector and **CANDIDATE / OPEN** as a UD electroweak relation. The versioned entry retires any unqualified claim that the written counts establish uniqueness or a screened electroweak value.
- **\(33/256\)** stays **CANDIDATE / OPEN** as quartic identification. The cubic multiplicity and the central-projector obstruction are exact within the stated carriers. Both mass alternatives retain their separate dependencies.
- **Reopen physical claims** with an action or independently specified operator that selects the carrier, subspace and weights. Then derive the matching and screening law in a declared scheme and test independently. No target comparison was used in the replay.

Sources at UD revision a1cda17a7101c6073ea1077de8f1ebe1e5327879 are the recovered [portal ledger v0.85, C05 and B01](https://github.com/ud-tetra/UD/blob/a1cda17a7101c6073ea1077de8f1ebe1e5327879/captures/2026-10-21T151000Z-codex-exit03-recovery-98dc7b12/portal_LEDGER_v0.85.json) and [historical Master Full manuscript, Weinberg-angle theorem](https://github.com/ud-tetra/UD/blob/a1cda17a7101c6073ea1077de8f1ebe1e5327879/docs/UD_Master_Full.tex#L303-L320). The three Higgs expressions, the prior \(11/48\) claim, and the proposed screened value are treated as user-supplied expressions. No source gap is treated as a universal absence claim. Constructor replay is in this capture.
