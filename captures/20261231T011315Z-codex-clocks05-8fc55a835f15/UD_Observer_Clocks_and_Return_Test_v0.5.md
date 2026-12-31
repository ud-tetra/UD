# What do two observers count?

**Unified Dynamics · Observer clocks and the return test · v0.5 · 30 December 2026**  
Development addendum to Shared Signals v0.4. Constructor mathematics and synthetic tests. Independent review pending. Physical Promotion = 0.

## 1. Result and scope

Two readers watch different cells of the same chain. Given ideal histories, either can predict the other's signal exactly. Give both the same instruction to count each reversal of sign. At a common observation cut, their clocks read **14 and 12**. Their long-run rate ratio is irrational. If both count the same chosen oscillation within the signal instead, they can agree exactly. This separates the information available at a port from the rule the observer uses to mark time.

The earlier cell-commit model has a stronger synchronization rule. On these cells its counts can differ by at most one. Treating each signal reversal as a commit would violate that law. We preserve both definitions in distinct branches.

A second test revisits v0.4's proposed transfer. A return of the measured voltage difference supplies an event marker. Two independent electrical oscillators can reproduce the entire pair of voltage curves for the proposed coupled sector. A match alone cannot identify what moved between cells. This limits the interpretation of the experiment.

| Type | Established here | Boundary |
|---|---|---|
| EXACT | Equal predictive spaces, different rates and an exact finite discrepancy | Fixed chain, particular preparation and declared crossing rule |
| NO-GO | A one-to-one assignment of those reversals to the initialized vertex–cell commits fails | A different detector or a new event law is a different claim |
| EXACT | Passive circuit equivalents and an internally observable return | Selected sector and initial conditions |
| CANDIDATE | Calibration, acquisition and blind comparison of two-port traces | Requires independent hardware and custody |
| NUMERICAL | 20 nominal synthetic records and a 40-case sweep | No physical observations |

## 2. The same information at two ports

### 2.1 Typed model

Use Paper I v1.1.1 §§4.1–4.2 and 5 [P]. The four increasing tetrahedra are ABCD, BCDE, CDEF and DEFG. Retain all nonempty subsimplices once, with unweighted orthonormal coordinates. Adding each cell after the first adds a new vertex and the seven other simplices containing it. There are $15+3(8)=39$ slots. With zero vertex boundary and signed deletion $(-1)^j$ from position $j$ counted from zero, let $B$ be the full boundary and $D=B_3$ the face-by-cell block. On this fixed finite real chain space, set

$$
 x'=Gx,\qquad G=B^\top-B,\qquad s\ge0,\qquad S=x^\top x .
$$

The prime means differentiation in dimensionless $s$. No external drive, topology changes or ports absorbing energy are present. Skew symmetry conserves $S$. For top amplitudes $t\in\mathbb R^4$, cancellation of paired deletions gives $B_2D=0$ and

$$
 t''=-Mt,\quad M=D^\top D=4I-A .
$$

Here $A$ joins consecutive cells sharing a triangle. Each cell has four faces, and the two incidence signs on each common face are opposite. The cell-overlap graph in §4 uses a different relation. Initialize $t(0)=(3,3,1,-1)^\top$, every lower grade zero, hence $t'(0)=0$ and $S=20$. The integer preparation is a designed witness whose selection is given in §3. It is not a spontaneous formation law.

### 2.2 An exact translation between observers

Let the measured scalar signals be $y_1=t_1$ and $y_2=t_2$. For a row $Z$ the predictive space of [S §5] is the span of the initial-state rows $ZG^k$ for $0\le k<39$. Analyticity and Cayley–Hamilton identify it with all recoverable linear data in an ideal history. Set $X=d^2/ds^2+4$ on these signals. The path equation gives $Xt=At$ and the path characteristic polynomial gives $A^4-3A^2+I=0$. Expansion of the tridiagonal determinant follows $p_n(z)=zp_{n-1}(z)-p_{n-2}(z)$ with $p_0=1,p_1=z$. Therefore

$$
 \boxed{y_2=X y_1,\qquad y_1=(3X-X^3)y_2.}
$$

This holds for **all** initial states on this carrier. Exact row elimination gives individual and joint ranks $8,8,8$. Only eight of the 39 initial directions can be inferred from either port. The signals themselves can differ. High-order differentiation is not proposed as a noise-tolerant measurement procedure.

## 3. A clock rate that depends on the readout

### 3.1 Observable and sufficient condition

**CANDIDATE convention.** For a real scalar signal $y$ count transverse zero crossings of either direction on $(0,s]$, starting at zero, denoted by $Z_y(s)$. No switch or actuator enters. Isolated tangencies are excluded. A constant zero signal supplies no clock. This rule differs from counting absolute peaks and from counting cell commits.

**EXACT lemma.** Suppose $y(s)=a\cos(\omega s)+\sum_j b_j\cos(\nu_js+\psi_j)$, with $a,\omega,\nu_j>0$, and

$$
 \eta=\sum_j\frac{|b_j|}{a}\max(1,\nu_j/\omega)<1.
$$

There is exactly one transverse zero in each interval $(n\pi/\omega,(n+1)\pi/\omega)$.

**Proof.** Let $r$ be the remainder after subtracting the first cosine. The vector $(r/a,r'/(a\omega))$ has norm at most $\eta$ by the triangle inequality. At each endpoint the main term fixes the sign. At any zero, $r/a=-\cos(\omega s)$, hence $|r'|/(a\omega)<|\sin(\omega s)|$. The main term therefore fixes the crossing direction throughout that interval. Two transverse crossings in the same direction cannot occur consecutively. Opposite endpoint signs give existence. Thus $|Z_y(s)-\omega s/\pi|<1$ and the asymptotic rate is $\omega/\pi$. These are counts per model parameter, not hertz.

### 3.2 Exact witness

Let $p$ be the positive root of $p^2-p-1=0$. The four eigenvectors of $M$, written here as rows, and squared frequencies are

$$
 \begin{array}{c|c}
 (1,p,p,1)&4-p\\
 (p,1,-1,-p)&5-p\\
 (p,-1,-1,p)&3+p\\
 (1,-p,p,-1)&4+p
 \end{array}
$$

Direct multiplication gives mutual orthogonality and squared norm $2+2p^2$ for every row. The frequencies $\omega_j$ are the positive roots in displayed order. All four enter both outputs. Projection onto each row divides its inner product with the starting state by that row's squared norm. The raw inner products for the input family $(a,a,1,-1)$ are $(P,P,R,-R)$ with $P=a(1+p)+p-1$, $R=a(p-1)-(1+p)$. This family was chosen to emphasize the first two modes. Among $a=1,2,3$ the first two fail the displayed sufficient test at port 1, and $a=3$ passes at both. No minimality outside this trial family is claimed.

At $a=3$, $P=2+4p$ and $R=2p-4$. The cosine coefficient rows, before dividing by $2+2p^2$, are

$$
 (P,pP,pR,-R),\qquad(pP,P,-R,pR).
$$

At the first port use the second frequency as dominant. At the second port use the first. For a rational check take $1618/1000<p<1619/1000$ and enclose the four frequencies by $(154,155),(183,184),(214,216),(237,238)$ divided by 100. Substitution in the polynomial and squaring certify the endpoints. Replacing each numerator by its upper bound and each positive denominator by its lower bound in the lemma gives $\eta_1<4/5$ and $\eta_2<24/25$. The unreduced operations and exact rational upper bounds are reproduced by clock.py and clock.json. These fractions are bounds, not oscillator settings.

Consequently

$$
 \boxed{\lim_{s\to\infty}\frac{Z_{y_1}(s)}{Z_{y_2}(s)}
 =\frac{\omega_2}{\omega_1}
 =\sqrt{\frac{5-p}{4-p}}
 =\sqrt{\frac{29+\sqrt5}{22}}.}
$$

Rationalization of $(9-\sqrt5)/(7-\sqrt5)$ gives $(58+2\sqrt5)/44$ and cancellation of two gives the displayed radicand. The ratio is irrational since its square is irrational. Numerically it is about 1.19156. The two rates are stable under sufficiently small changes of the modal coefficients by the strict inequalities. This is a property of the reporting rule and the preparation. A single-mode preparation gives equal rates.

**Positive translation.** The two readers can instead choose any one excited mode $j$ in advance. Apply $\prod_{\ell\ne j}(\partial_s^2+\omega_\ell^2)/(\omega_\ell^2-\omega_j^2)$ to each own history and divide by its nonzero eigenvector entry for $j$. The factors cancel other modes and take value one on the chosen mode. Both get the same signed waveform, hence identical ticks. Each denominator is forced by the projection identity. Selecting a mode is an extra protocol. There is no unique clock selected by information equivalence alone.

## 4. Why the existing event rule cannot count these reversals

**EXACT under the initialized source rule [C §§2–4].** The separate sink-reversal model puts a bit on each vertex and each cell, all initially zero. Flip a vertex when its bit matches all incident cells. Flip a cell when its bit differs from all incident vertices. One successful cell flip is one completed commit. Let $M_i$ count vertex flips and $N_c$ count cell commits. The first event on any incidence must be a vertex flip. Subsequent successful events on its ends alternate, so

$$0\le M_i-N_c\le1,\qquad i\in c.$$

Cells sharing any vertex differ by at most one. All four cells here contain D, hence $\max_c N_c-\min_c N_c\le1$. The face-adjacency chain in §2 and this vertex-overlap clique have different edges. The bound applies to arbitrary legal scheduling. Enumeration visits 544 reachable bit patterns and 1,728 directed successful transitions. The proof covers arbitrarily long histories even though the bits lose absolute offsets.

**NO-GO.** The difference of the two reversal counts grows as $(\omega_2-\omega_1)s/\pi$ with a remainder of magnitude below two. No assignment of both histories to one sequence of compatible cell-commit snapshots with bounded count error exists. Even fixed positive rational rescaling or batching on each side cannot give bounded discrepancy, since matching rates would require an irrational ratio. A common unbounded increasing reparameterization of the observation cuts cannot remove the asymptotic discrepancy. Independent re-clocking or dynamic filtering changes the hypothesis. No statement about physical time dilation follows.

### 4.1 Finite certificate and noise control

**EXACT.** The first violation starts at port 1's seventh crossing in $(352/32,353/32)$. Port 2 then has five crossings. At $s=24$ the counts are $(14,12)$. The time window is an exploratory design choice made after inspecting model trajectories.

The certificate evaluates the vector Taylor polynomial $\sum_{k=0}^{110}(-M)^k t(0)s^{2k}/(2k)!$ and its derivative using integers. At $s=m/32$, the common positive divisor is $220!\,32^{220}$, clearing all powers and factorials exactly. The first omitted power is 222. For $0\le s\le24$, $\|M\|_\infty=6$, $\|t(0)\|_\infty=3$ bound the value tail by

$$
 E=\frac{3\cdot 6^{111}\,24^{222}}{222!}
 \frac{1}{1-6\cdot24^2/(222\cdot223)}.
$$

The geometric ratio is valid for both the value and the derivative tail. Their bounds $E,222E/24$ are below $10^{-30}$. These are numerical enclosure controls and carry no physical meaning. The invariant $\|t'\|^2+t^\top Mt=58$ gives $|t'_i|<8$ and $|t''_i|\le\sqrt{M_{ii}}\sqrt{58}<16$. Every grid interval is certified either free of roots by the left value and slope bound, or strictly monotone by the left slope and acceleration bound. Endpoint signs then count every zero exactly. clock.json records the intervals. The first 12 crossings preceding the violation have ordered, nonoverlapping interiors. Later simultaneous grid brackets are unnecessary for identifying the first violation.

**EXACT sampled variant.** At the 769 grid samples allow arbitrary signed voltage error at most $1/16$ in normalized units, per port and sample. Use hysteresis with thresholds $\pm1/8$ and initially positive memory. Retain all feasible pairs of memory sign and count under the sample intervals, branching both ways when a threshold is uncertain. Exact propagation gives singleton final count sets $\{14\},\{12\}$. This certifies the chosen sampled detector. It does not assert that every noisy continuous curve has only those crossings. A sensor with unbounded bandwidth could add extra raw zeros.


## 5. What the electrical comparison actually identifies

### 5.1 The transfer and its control

Take the five facets of ABCDE. In this section $D$ is their ten-by-five face incidence, separate from §2. With the v0.4 signs let

$$
 L_o=-[ABDE]+[ACDE]-[BCDE],\quad R_o=[ABCD]-[ABCE],
 \quad w=L_o-R_o,\quad Y=DL_o=DR_o.
$$

The topological source is [T §§1–9]. Here $w=-\partial[ABCDE]$ fixes the sign of the event mediator. $Dw=0$ and $D^\top D=5I-ww^\top$ follow by oriented cancellation and one shared face per facet pair. On ten face, five cell and one transient coordinates set

$$
 z'=-Dt,\quad t'=D^\top z-\delta wm,\quad m'=\delta w^\top t
$$

with $\delta=1$ for the coupled event and $\delta=0$ for its disconnected control. Use the unweighted Euclidean product. Both skew equations conserve support. The third condition, hold, has $\delta=0$ and keeps the two new cell columns dormant. No branch is triggered automatically. For identical initial data, the two union arms satisfy the same $z''=-DD^\top z$ and the same first derivative. This recovers [S §4]. The full unrestricted face-history rank is 14 in each union arm, since the ten initial readings and four independent initial slopes determine the whole history.

**EXACT new restriction.** In the coupled case

$$
 t''=-(D^\top D+ww^\top)t=-5t .
$$

For equal initial face and mediator states, an independently varied initial old-cell amplitude has exactly zero effect on every different top cell at every model time under that imposed generator. A new cell's initial slope can already be nonzero due to the prepared face field. The endpoint alone does not show that an arbitrary message placed in the old cell was conveyed to the new one. A perturbation leaving the matched-launch family is a test of the imposed generator, not a legal committed packet.

### 5.2 A lower-dimensional electrical realization

For a nonzero signed test level $k$ restrict to

$$
 t=k(aL_o+bR_o),\quad z=k fY,\quad m=k\mu,\qquad
 (a,b,f,\mu)(0)=(1,0,1,0).
$$

The counts $3,2,6$ are the respective squared norms of $L_o,R_o,Y$. Since $D^\top Y=2L_o+3R_o$, substitution gives

$$
 a'=2f-\delta\mu,\quad b'=3f+\delta\mu,\quad
 f'=-(a+b),\quad\mu'=\delta(3a-2b).
$$

The conserved support divided by $k^2$ is $3a^2+2b^2+6f^2+\mu^2=9$. In hold set $b=\mu=0$ throughout and use $a'=2f,f'=-a$.

**EXACT electrical equivalence under ideal component laws [E].** Use dimensionless voltages $(a,-b)$ across capacitors $(3C,2C)$ and currents in units $kI_*$, with $s=t_{\rm lab}/\sqrt{LC}$ and $I_*=V_*\sqrt{C/L}$. For the coupled sector define currents **into** the two capacitors from separate reference branches

$$
 j_A=3(2f-\mu),\qquad j_B=-2(3f+\mu).
$$

The map is invertible on the sector. It gives $3a'=j_A$, $2(-b)'=j_B$, $j_A'=-15a$, $j_B'=10b$. Thus the two shunt inductances are $L/15,L/10$. The divisors are the capacitor weights multiplied by the squared frequency five. This is an exact change of state coordinates including the current energy, since

$$
 j_A^2/15+j_B^2/10=6f^2+\mu^2.
$$

The ideal stored energy in this equivalent circuit is $C(kV_*)^2(3a^2+2b^2+6f^2+\mu^2)/2$ joules. Both initially prepared coils carry current. No dynamical exchange between the two independent tanks is needed to produce either trace. The equivalence concerns the coherent sector. It does not realize ten independent face ports or a topology change.

The disconnected arm has one current $j=6f$ directed from B to A with $j'=-6(a+b)$, hence a branch $L/6$. For hold use the same branch from the reference to A with B idle. For the four-node experiment in §2, each adjacent inductor contributes one diagonal unit and one negative neighbor term to the voltage equation. The remaining $4-\deg(i)$ diagonal units require shunt inductance $L/(4-\deg(i))$ at node $i$ with one $C$ per node. The initial inductor currents are zero. This realizes $t''=-Mt$ without loading the target eigenfrequencies individually.

### 5.3 A marker shared by both union arms

Write $c=\cos(\sqrt5 s)$ and $u=\sin(\sqrt5 s)/\sqrt5$. The normalized voltage difference $d=(V_A-V_B)/(kV_*)=a+b$ equals $c+5u$ for either union arm. The signal starts at one and rises. On its first descending return to one, the trigonometric identity $c^2+5u^2=1$ and $c+5u=1$ give $u(30u-10)=0$. Excluding the launch leaves $u=1/3,c=-2/3$. The reduced pairs come from $10/30$ and $-20/30$. The return is at $\arccos(-2/3)/\sqrt5$, now identified by an observed level rather than a fitted time.

| Model | Port A curve | Peak of $d$ | $(a,b)$ at its own descending return |
|---|---|---|---|
| Coupled equivalent | $c+2u$ | $\sqrt6$ | $(0,1)$ |
| Disconnected | $c+2u+3(1-c)/5$ | $\sqrt6$ | $(1,0)$ |
| Hold | $\cos(\sqrt2s)+\sqrt2\sin(\sqrt2s)$ | $\sqrt3$ | $(1,0)$ |

For the disconnected case $3a-2b=3$ is conserved, so $a=(3+2d)/5$. These two linear constraints force the division by five. In hold $d=a$ and its own return is later. At the **common scheduled instant** of v0.4 hold reads about 1.52030. At **its own return** it reads one. The new peak check is essential. This is a different readout, with no change to the v0.4 prediction or timing convention. The return feature needs just order and normalized voltages. Acquisition qualification and the full-waveform comparison still use the external clock.

### 5.4 Deterministic tolerance proof

Assume the envelope and sampling conditions of BENCH.md §3. Each port has at most $1/32$ normalized error. Thus $d$ has at most $1/16$. The first peak lies inside the sample window, and the maximum derivative magnitude is at most $\sqrt{30}<6$. A nearest sample is at most half a gap away, so the measured peak is at least the true peak minus $6/64+1/16=5/32$ and at most the true peak plus $1/16$. The resulting bands for $\sqrt6,\sqrt3$ are disjoint and lie on opposite sides of two.

The first peak of $\cos(\sqrt v s)+\sqrt v\sin(\sqrt v s)$ is at $\arctan(\sqrt v)/\sqrt v<1$ for $v=2,5$. The first minimum lies after $1.8$. For $v=5$ use $\arctan\sqrt5>\pi/3$ and for $v=2$ use $\pi/\sqrt2>1.8$. Both values are below $1/2$ at $1.6$, checked by rational alternating series in verify.py. Thus the observed maximum precedes a sampled downward return through one. It exceeds $1.5$ even for hold. An observed value at or below one following that maximum cannot still lie on the true increasing branch.

At the first such sample $j$ we have $|d(s_j)-1|\le1/16+6/32=1/4$ by the two bracketing readings. On the descending branch for the union arms, $|d'|=\sqrt{5(6-d^2)}>4$ throughout $[3/4,5/4]$. Hence $|s_j-s_e|\le1/16$. As $|a'|\le3$ in both arms, the observed A error relative to its return target is at most $1/32+3/16=7/32$. For hold use $d=a$ to get $1/4+1/32=9/32$. These sufficient bounds apply before waveform rejection. They do not certify the real device's error envelope.

## 6. Execution and negative results

**EXACT finite checks.** clock.py constructs incidence and integer Taylor certificates and explores the bit graph. verify.py separately builds the full 39-coordinate model, the 16-coordinate event, the current transformations and observations symbolically. It checks the sensor identities, equal ranks, current metric and reduced generators. Logic and solver checks share a constructor. They are not independent scientific review.

**NUMERICAL.** bench.py generates four ideal circuit descriptions. It assembles Kirchhoff equations from the component lines in SI units and propagates them using both a matrix exponential and adaptive DOP853. All 20 nominal records matched the sealed synthetic labels. Ten adverse controls, including swapped labels, missing evidence and a correct return on a wrong trace, gave the intended rejection or abstention. The maximum observed two-solver discrepancy was below $10^{-9}$ in normalized state units. The decks were checked using this parser, without an external SPICE run.

| Sweep in bench.json | Feature consistent | Whole trace accepted |
|---|---:|---:|
| Coupled equivalent | 10 | 8 |
| Disconnected | 10 | 6 |
| Hold | 10 | 8 |
| Four-cell chain | 10 | 4 |
| Total | 40 | 26 |

The 40 cases include one zero-loss control per circuit. The other 36 use the deviations declared in BENCH.md §5. All 14 rejected cases retained their expected simple feature. For example, in the four-node chain, setting $T_0 R_j/L_j=1/200$ on each coil gave the same two counts and a maximum normalized voltage mismatch about 0.16707, beyond $1/16$. A count-only comparison would miss that loss. The sweep is deterministic. Frequencies of success are not estimates of real failure probabilities. No hardware packet was scored.

**Interpretation for two observers.** One person might count every sign reversal on a measured lead while a computer separates the waveform into modes. Even with enough information to reconstruct one another's records, the two can report different times. They can synchronize on a specified common feature if the measurements support it. This mathematical example supplies no evidence of a shared cognitive architecture, a universal electrical connection or a particular spacetime metric.

## 7. Sources, amendment and review boundary

- **P** · [UD Paper I v1.1.1](https://github.com/ud-tetra/UD/blob/f1d8bbe2383976518e3f091ea9db9351fa23c1bb/captures/2026-10-07T191951Z-codex-ud-bootstrap-5170f8b8/browse/dist/papers/UD_PAPER_I_REVIEW_DRAFT_v1.1.1.md) §§4.1–4.2, 5 and 7.4. Signed incidence and fixed flow. See also [cochain contrast clock audit v0.1](https://github.com/ud-tetra/UD/blob/f1d8bbe2383976518e3f091ea9db9351fa23c1bb/captures/2026-10-12T134736Z-codex-native-clock-audit-cfb6e43b/CLOCK_AUDIT.md), “Exact K4 relation” and scope of its trigger.
- **C** · Benjamin Walker Mayes, *Event Time and Finite Observation in a Bipartite Sink-Reversal Model*, UD_SPACETIME_JOURNAL_CORE.md, research draft v0.3.2, 29 September 2026, §§2–4, Theorems C1–C3. The needed rule and direct bound are restated in §4. The count units remain separate.
- **S** · *UD Shared Signals and Local Ticks* v0.3 §§5–7 and *UD Signal Selection and Overlap* v0.4 §§2,4,5 and BENCH.md §§1–3, 30 December 2026. The v0.5 actuator comparison uses the same signed launch. The sampled return test is a versioned additional observation rule.
- **T** · [UD Exact 2 ↔ 3 Pachner C4 Transition Packet v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/files/boundaryPachnerC4/UD_PACHNER_2_3_C4_TRANSITION_PACKET_v0.1.md), §§1–9. Transition sector, signs and launch conditions.
- **E** · C.-Z. Lee, [Capacitors and inductors](https://web.stanford.edu/class/archive/engr/engr40m.1178/slides/reactives.pdf), Stanford ENGR 40M, 21 July 2017, p. 1, “Quick reference”. The component laws $i=C\,dv/dt$ and $v=L\,di/dt$ are external engineering inputs. All reduced circuit choices here are derived from the designated mathematical models.
- **Governance** · [UD-INT-001 v1.0 §§1–4](https://github.com/ud-tetra/UD/blob/f1d8bbe2383976518e3f091ea9db9351fa23c1bb/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md), UD-SCOPE-001 rules 1–9 and UD-MISSION-002 v0.2 technical guardrails and evidence contract. Native counts, algebraic frequencies, amplitude normalizations, experimental settings and tolerances are separate. Test parameters are controlled choices. No allocation of indivisible packets or new native step is proposed.
- **Comparison only** · [UD-Physics O14 calibration schema v0.1](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/o14-lc-bundle/README.md) and [clock-map smoke trial](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/clock-map-smoke/README.md). Separate carriers and synthetic timing evidence. The prior packet-clock live fixture and bench acquisition v0.1 READMEs concern a two-tetrahedron model, so their virtual data are not substituted for either experiment.

**Decision.** Preserve all prior releases. AUTO_LOCK is scoped to the conditional proofs and verified finite calculations in claims.csv. AUTO_FREEZE the raw-reversal identification with SER commits and any inference of intercell transmission from the two terminal traces alone. OPEN_GATED for a physically supported measurement bridge, independent review, calibration and generalizations beyond these carriers. The next experiment should separate loss from timing error using independently characterized components and held-out traces. An additional claim about internal transport requires an independently measured internal intervention with a discriminating prediction.

