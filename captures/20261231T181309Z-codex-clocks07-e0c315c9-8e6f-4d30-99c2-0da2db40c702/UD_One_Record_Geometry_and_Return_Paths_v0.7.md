# What can one observer recover?

**Unified Dynamics · Observer clocks v0.7 · 31 December 2026**  
Development addendum to v0.6 [O]. Exact conditional mathematics, finite synthetic cases and numerical checks. No registry entry. Physical Promotion = 0.

## 1. Three answers

A reader can listen to one signal, keep a list of changes of sign, or save only a count. The first retains the shape of the signal. The second can retain how the events at different sensors fit together. The third loses their positions in time. Every inference below specifies which record it needs.

1. **EXACT, conditional.** The slowest active oscillation bounds how slowly a readout can reverse on one persistent trajectory. An observer can recover the common mode from one sampled signal when it is present and the spectral assumptions hold. Two mixed signals can keep the same average rate. A six-cell example even hides a second oscillation behind identical ticks.
2. **EXACT, finite.** Four named sensors reporting reversal intervals suffice to identify the entire labeled shared-face graph in 1,111 of 1,280 specified admissible preparations at the finer resolution, including a disclosed post-panel refinement. Each of the other 169 has a constructive rival for the available evidence. This is a result about a finite panel with an explicit time reference.
3. **NO-GO and DERIVED.** Exact deterministic symmetry persists. Yet cancellation at a receiver can fail when quiet neighboring cells are included from the outset. The first nonzero response is proportional to the number of exterior connections to the common boundary. A symmetric example approaches 24/25 of the initial quadratic support in a receiving pattern with unit couplings throughout. This is a different object from the electrical energy in [O §5].

No independent experimental data were used. For a human and a machine the transferable point is operational. Agreement is possible when their records retain a common feature and they apply compatible decoding rules. The model supplies no observation of cognition or of a universal electrical network.

## 2. The clock available in one record

### 2.1 States and observable

Use [P §§4–5], [L Q165, Q169–172] and [O §2]. The finite pure tetrahedral complex is connected through triangular faces, has a boundary, at most two incident cells per face, and coherent orientations of top simplices. It has n cells. Each nonempty subsimplex occurs once. We take real unit-weight chain coordinates through grade 3, alternating deletion signs starting with +1, zero vertex boundary, and transpose adjoint. With B the lowering boundary, $D=B_3$, and A the shared-face adjacency, the fixed, unforced evolution is

$$
 x'=(B^\top-B)x,\quad S=\|x\|^2,\quad
 t''=-Mt,\quad M=D^\top D=4I-A .
$$

The prime uses a dimensionless parameter s. No topology change, external flux, stochastic forcing or absorbing boundary is active. Skew symmetry conserves S. The top equation follows from $B^2=0$. Four counts triangular faces, and each shared face supplies a negative off-diagonal product. Exterior faces remain in D. All $(t(0),t'(0))$ are possible. The quadratic form sums squared differences across shared faces and one squared value per exterior face. Connectedness and boundary make it positive definite, so the initial face vector $DM^{-1}t'(0)$ realizes any desired velocity. The full lower-grade initial state can be more general.

Let $\lambda_1$ be the smallest eigenvalue. Its normalized eigenvector v can be chosen strictly positive and is simple. Indeed the Rayleigh minimizer can be made nonnegative by absolute values. The eigen-equation propagates any zero to every neighbor. A second independent minimizer would allow a linear combination with a zero. The same argument excludes any other all-positive eigenvector by orthogonality. Every squared frequency belongs to $(0,8]$ because $\|A\|\le4$ by the maximum absolute row sum.

Observe $y=u^\top t$ with fixed real u. In a particular trajectory collect equal frequencies and drop zero components. Then

$$
 y(s)=\sum_{\ell=1}^{m}a_\ell \cos(\omega_\ell s+\phi_\ell),\qquad
 0<\omega_1<\cdots<\omega_m,\quad a_\ell>0 .
$$

Here $\omega_1$ is the slowest **visible** frequency. It equals $\sqrt{\lambda_1}$ at every cell if the v component is excited, since every $v_i>0$. Sufficient preparation is a nonzero nonnegative top vector in coherent orientation, with any compatible initial velocity. This is a condition on a state, not a distribution. It is unnecessary when excitation is otherwise known.

We count transverse zeros in $(0,T]$ as in [O]. For the density assertion require all zeros of the recorded y to be simple, or explicitly count all sign changes including odd multiple zeros under a new convention. A silent record is excluded. A clock here consumes a common parameter scale. No map to seconds or discrete commits is assumed.

### 2.2 One trajectory gives a sharp lower bound

**EXACT.** For the above finite signal with simple zeros,

$$
 \frac{\omega_1}{\pi}\le
 \liminf_{T\to\infty}\frac{N_y(T)}T
 \le\limsup_{T\to\infty}\frac{N_y(T)}T
 \le\frac{\omega_m}{\pi}.
$$

This statement does not require a limit to exist. No frequencies need be commensurate.

**Proof.** Choose an integer K large enough that $\sum_{\ell>1}(a_\ell/a_1)(\omega_1/\omega_\ell)^{2K}<1$. Replace each amplitude by $a_\ell\omega_\ell^{-2K}$ to form an even-order primitive f with $f^{(2K)}=(-1)^K y$. At successive extrema of the slow term, f has alternating signs. This gives at least $\omega_1T/\pi-O(1)$ changes. Between opposite sample values the mean value theorem supplies a derivative of the corresponding sign. Iterating loses at most one alternation at each step. K is fixed before T increases. This proves the lower bound, with simple zeros ensuring the original detector counts all those changes.

For the upper bound differentiate y an even number of times so that the fastest term dominates. After normalization its residual amplitude sum is less than one. In each half-cycle the endpoints then have opposite signs. At an intervening zero the residual value and its derivative divided by $\omega_m$ have squared norm below one, by the triangle inequality and the slower frequency ratios. Consequently every crossing there has the main term's direction, so there is exactly one. Rolle's theorem bounds the number of distinct zeros of y by those of its high derivative plus the fixed differentiation order. Divide by T. This is a finite real-frequency argument. The classical periodic Sturm–Hurwitz result [H] provides comparison.

**Consequence.** Provided the slow common mode is excited, $v^\top t$ attains the minimum long-run rate $\sqrt{\lambda_1}/\pi$ over the eligible instantaneous linear readouts. There is no random-start premise. There is also no unique minimizer of a rate alone. On the two-cell pair launch $(1,0)$ with zero velocity. The row $(2,1)$ gives a positive multiple of $\cos(\sqrt3 s)+(1/3)\cos(\sqrt5 s)$, while $(1,1)$ isolates $\cos(\sqrt3 s)$. The first signal has exactly one reversal per slow half-cycle since $\sqrt{5/3}/3<1$ by the same norm test. Its first zero differs from the pure clock's, since $\sqrt{5/3}$ is irrational. Both have the same asymptotic rate.

### 2.3 What regularity adds, and a sharp exception

**EXACT under a frequency bound.** Suppose the common mode is excited, every active frequency is strictly below $2\sqrt{\lambda_1}$, and the readout has simple zeros. Among readouts with exactly regular reversals, the longest possible spacing is $L=\pi/\sqrt{\lambda_1}$. Every readout attaining it is a pure common oscillation along this trajectory. The corresponding **row** is unique up to scale if the span of the observed top trajectory is all of $\mathbb R^n$. Otherwise rows invisible on the trajectory remain free.

The density bound excludes a longer spacing. At times $s_0+kL$ the complex exponentials at the slow conjugate pair both have multiplier −1. Every other signed-frequency multiplier is distinct from it and from the others under the strict band bound. The evaluated zero sequence is a sum of powers of distinct multipliers. A square Vandermonde matrix on as many successive zeros as there are distinct multipliers forces every combined coefficient to vanish. Only the slow conjugates can cancel each other. The proof uses an infinite regular record or the specified number of **exactly** placed zeros. A finite nearly regular sequence needs a stability test. The band bound holds throughout a finite path since its squared frequencies lie strictly between 2 and 6.

**EXACT counterexample at the factor two.** Take the oriented join of cycle edges 01, 12, 20 with path edges 34, 45. Each pair of edges gives one tetrahedron, with cycle edge first. The six-cell adjacency is a triangular prism. In the order of cycle edges followed by the two path choices let $e=(1,1,1,1,1,1)^\top$ and $z=(1,1,-1,-1,0,0)^\top$. The boundary calculation gives $Me=e,\ Mz=4z$. The state

$$
 t(s)=e\sin s+\tfrac14 z\sin(2s)
$$

is realized by zero initial top and initial faces $D(e+z/8)$. Each signal is $\sin s$ times $1+(z_i/2)\cos s$, a strictly positive factor multiplying the common clock. Every cell has exactly the pure clock's directed zero record. The extra oscillation remains visible in amplitudes. The factor 1/4 is a designed perturbation. Any nonzero absolute amplitude below 1/2 works because the double-angle identity contributes two. This is a counterexample to uniqueness without an additional spectral premise.

### 2.4 One local signal with no graph supplied

**DERIVED.** Suppose the observer knows an upper bound n on cells and can take $4n$ exact amplitude samples of one top coordinate at known spacing $0<\Delta<\pi/\sqrt8$. This spacing is an observation choice. The lightest active mode can be recovered without other sensors. To call it the global common mode one must know it is excited, or resolve n distinct positive frequencies on a carrier of at most n cells. An antisymmetric launch on a pair hides the slow mode forever.

Apply the classical Prony construction [R §2.1]. A sequence $y_k$ is a sum of $r=2m\le 2n$ powers $c_j z_j^k$ with nonzero coefficients and distinct $z_j=\exp(\pm i\omega_\ell\Delta)$. The frequency bound prevents aliasing. The $2n$ by $2n$ Hankel matrix $(y_{a+b})_{0\le a,b<2n}$ factors as $V\operatorname{diag}(c)V^\top$ with a full column rank Vandermonde matrix V. Its rank is r and the leading r-square block is invertible. Solving

$$
 \sum_{b=0}^{r-1} y_{a+b}p_b=-y_{a+r},\qquad 0\le a<r
$$

gives the monic polynomial with those r roots. Degree r and the distinct-root factorization establish uniqueness. Invert the Vandermonde system for amplitudes and phases. Absolute principal arguments divided by the known step give frequencies. A rank-zero record cannot operate a clock. If the bound were removed, adding a multiple of $2\pi/\Delta$ would preserve all samples [A]. No clock is created from unordered observations.

**NUMERICAL.** In the prior four-cell path launch $(3,3,1,-1)$ with zero velocity, four exact Krylov columns have determinant −16 for the launch and 1 for each coordinate row. This certifies visibility of the four simple modes. Using 16 samples from cell 0 with spacing 1, single.py estimates the common angular frequency as 1.54336191842548 versus $\sqrt{(7-\sqrt5)/2}$. The absolute error is about $1.34\times10^{-12}$. At fixed sample count, shortening the spacing to 1/4 increases the Hankel condition number from about $1.18\times10^5$ to $9.68\times10^{11}$. A numerical diagnostic requiring conjugate pairs and unit-modulus error below $10^{-5}$ then fails even without added noise. Alternating errors of magnitude $10^{-8}$ also fail that diagnostic at spacing 1/2. This is a constructed sensitivity check with known order eight. It gives no general noise guarantee.

**Disposition.** Repeated observation can expose the slow mode in one deterministic history. Choosing to report it, measuring regular intervals, and generating a physical oscillator are separate operations. The conserved mode strengths in [O §2] still exclude autonomous attraction to a missing common oscillation.

## 3. From reversal intervals to the labeled graph

### 3.1 What the observer receives

Here all four named sensors share a calibrated dimensionless time axis. The input is only a list of pairs $(i,[l_j,r_j])$ each attesting at least one transverse zero of a specific coordinate in that interval. Missing events are allowed. There is no launch, amplitude, slope, polarity, candidate ordering or proof of silence in the decoder input. Counts and the order of events without intervals are different observation models. A list of times already assumes a scale. The clock result of §2 does not supply that scale for free.

Let G here denote a candidate adjacency A with a fixed sensor labeling, and set $M=4I-A$ as in §2. For the eight real unknowns $\xi=(t(0),t'(0))$ the observation row is

$$
 R_i(s)=e_i^\top[\cos(s\sqrt M),\ M^{-1/2}\sin(s\sqrt M)] .
$$

This maps positions and velocities to the signed amplitude at i. A witness must be nonzero. An identically zero sensor cannot emit a reversal. Because a simple graph on four vertices has maximum degree three, $I\preceq M\preceq7I$. In its eigenbasis the squared norm of a derivative row is a convex combination of $\lambda\sin^2(s\sqrt\lambda)+\cos^2(s\sqrt\lambda)$, at most seven. Hence the Euclidean row variation from midpoint to any point in a width h interval is below $3h/2$.

### 3.2 A proof of exclusion allowing arbitrary unknown initial data

**EXACT.** Suppose each midpoint row is approximated within $\epsilon$ in Euclidean norm. Stack the approximations in W, with m rows, and put $\delta=3h/2+\epsilon$. Then

$$
 W^\top W-m\delta^2 I\succ0
 \quad\Longrightarrow\quad
 \text{no nonzero initial state of this graph fits the reports}.
$$

Indeed a fitting unit vector would obey $|(W\xi)_j|\le\delta$ at every reported event. Squaring and summing contradicts the positive quadratic form. Positivity is certified with integer leading principal minors after clearing rounding denominators. An inconclusive matrix does not prove compatibility. In the panel the synthetic generator gives a positive witness for the true graph. With unknown external data an unexcluded graph would still require an independent existence check.

**Interval implementation.** The proof uses an exact integer enclosure. Define $F=\begin{pmatrix}0&I\\-M&0\end{pmatrix}$. Its norm is at most seven and $\|\exp(sF)\|\le\sqrt7<3$ for all s by scaling position by $\sqrt M$, evolving orthogonally, then undoing the scaling. Compute the degree-12 Taylor polynomial at $F/512$ as rationals. With $Q=2^{64}$ the operator tail is at most $2(7/512)^{13}/13!<1/Q$ by the decreasing ratio. Round entries to nearest multiples of $1/Q$. An 8 by 8 rounding has norm at most $8/(2Q)=4/Q$ by its Frobenius bound. Thus the stored step has error below $5/Q$.

Start at the identity, multiply rightward and round after every step. As long as the running matrix norm is at most four, each local defect relative to the exact step is at most $(4\cdot5+4)/Q=24/Q$. Telescoping with exact propagators multiplies by at most three, giving $72k/Q<2^{-44}$ through $k=6144=12\cdot512$. This proves the norm hypothesis by induction. Rounding to $2^{-24}$ for the Gram calculation leaves a total error below $\epsilon=2^{-20}$. The producer tests both endpoint signs with margin $\epsilon\|t(0)\|_1$. It retains only opposite signs with midpoint speed above $(7h/2+\epsilon)\|t(0)\|_1$. For zero launch velocity, $\|t''\|\le7\|t(0)\|$, so the crossing is unique and transverse within that bin. This extra certification is used only by the synthetic source.

The rounded position-row entries have integer magnitude at most $2^{24}+16$ in the scaled calculation. Gram accumulation fits signed 64-bit arithmetic as checked before every product. The positivity calculation then uses arbitrary-precision fraction-free elimination with exact divisions. No floating-point eigenvalue is used to exclude a graph.

### 3.3 Frozen panel, then labeled analysis

**EXACT, original panel.** PLAN.md was hashed before running the comparison. It is a constructor plan with known models, outside independent preregistration. Use the six possible undirected edges 01, 02, 03, 12, 13, 23 as increasing binary positions. Of the $2^6$ masks, 38 are connected. Take all $(3^4-1)/2=80/2=40$ nonzero ternary top starts up to a global sign, represented with first nonzero positive, all lower coordinates zero. The sign quotient pairs exactly two states because the excluded zero state is the only fixed point. This makes $38\cdot40=1520$ cases. Each uses $0\le s\le12$.

| Bin width | Matrix certificate unique | Abstentions | Count-only unique within the finite catalog |
|---|---:|---:|---:|
| 1/64 | 1,246 | 274 | 77 |
| 1/256 | 1,324 | 196 | 59 |

There were no exclusions of a generating graph. Every record had 16–36 reports. The count comparator keeps only the four totals and looks up the graphs observed with those totals in the whole panel. It is a catalog comparison, with extra knowledge of this restricted population. The two resolutions can retain different events. The table does not assert monotone count-only performance. The primary decoder allows arbitrary real initial positions and velocities for every rival.

The separate earlier launch $(3,3,1,-1)$ gives 26 reports for the path and 28 for the ring at the finer resolution. Each identifies its labeled graph against all 37 rivals. The ring has two shortest routes between opposite cells. The path has one. The observation therefore resolves this overlap in these two cases, including which labels are joined. On a retrospective display grid at multiples of 1/4, the first uniquely identifying cuts are 19/4 for the path (11 reports) and 9/2 for the ring (10 reports) (prefix.py). These are the first successes of this specific test on this grid. They need not be the earliest possible inferences.

**NUMERICAL cross-check.** audit.py regenerates sensor observations from spectral decompositions and tests smallest singular values directly. It matches all 3,040 finite-panel survivor sets and both count baselines. This is a second algorithm by the same constructor.

### 3.4 Which graphs are tetrahedral?

**EXACT, post-panel scope correction.** The original panel deliberately included all connected simple graphs. Six masks are diamonds, each obtained from the complete graph by deleting one of its six edges. Such a graph cannot occur as a four-tetrahedron shared-triangle graph with at most two cells per face. Let the two central cells be $F\cup\{a\}$ and $F\cup\{b\}$ for a triple F. A further tetrahedron adjacent to both cannot contain F. It must contain a, b and two vertices of F. Any two such distinct choices share a, b and one vertex of F. Hence they are also adjacent, contradicting the missing edge.

The remaining 32 labeled graphs all occur. Starting with four vertices, adding three face-connected cells introduces at most one fresh vertex each. Enumerate the $\binom{35}4=52\,360$ subsets of four distinct tetrahedra on seven possible labels, since $\binom74=35$. Enforce face degree, connectedness and coherent orientability and use all sensor relabelings. admissible.json records a witness for each graph. This is an abstract simplicial test without a Euclidean embedding claim.

### 3.5 Resolve the abstentions

**EXACT, exploratory refinement after exposure.** At width 1/256 the matrix certificate by itself identifies 1,108 of the $32\cdot40=1280$ admissible starts even against the larger candidate list. At 1/64 the corresponding figure is 1,036. The following analysis concerns the finer bins. It is additional mathematics with exposed targets. The frozen test remains unchanged.

**Why a graph can fool the recorder.** For a generating adjacency A and top start x, let $Z=[x,Ax,A^2x,A^3x]$. For a rival adjacency C, any nonsingular diagonal L satisfying

$$
 CLZ=LAZ
$$

produces the alternative start Lx with zero velocity and the entire history $Lt(s)$. The span of Z is A-invariant by Cayley–Hamilton, so the displayed intertwining identity propagates through every power of $4I-A$. Multiplying each sensor by its own nonzero signed constant preserves every reversal time. These constants describe actual alternative state histories. The alternative is allowed even if Lx is outside the ternary starting catalog.

We solve the linear equations in the four diagonal entries over the rationals. A nullspace contains a vector with all entries nonzero exactly when no coordinate vanishes identically on that space. For a basis of size r, a combination with powers $1,t,\dots,t^{r-1}$ has at most $4(r-1)$ exceptional integer values of t by the union bound on polynomial roots. The script verifies an explicit rational witness. Identity L is checked first.

**Why a silent sensor is insufficient.** For one candidate and sensor i let $K_i$ be the span of the four columns $A^ke_i$ for $0\le k<4$. All observation rows at that sensor lie in $K_i\oplus K_i$. Let B contain a basis for this direct sum. If, on the rows of just that sensor,

$$
 B^\top(W_i^\top W_i-m_i\delta^2I)B\succ0,
$$

a fitting state must have zero projection onto that subspace. The orthogonal complement is always invisible to the sensor, and the same row-error proof applies to the projection. The observed signal would be identically zero. It cannot supply the required transverse reversals. This refinement excludes every remaining rival in three complete-graph cases. The sign-invariant reversal recorder can now identify those graphs too.

**Final split of the admissible panel**

| Cases | What the evidence proves |
|---:|---|
| 1,108 | Unique via the original simultaneous matrix bound |
| 3 | Unique after excluding identically silent sensor explanations |
| 105 | Another admissible graph yields exactly the same four signed amplitude histories |
| 63 | A further graph yields the same reversal times under nonzero per-cell amplitude factors |
| 1 | A rival gives every reported event plus unreported events |
| **1,280** | **1,111 unique, 169 with a constructive alternative** |

For the last case, complete-graph launch $(1,1,1,1)$ gives four copies of $\cos s$. On the cycle 01–12–23–30 the vector $(1,1,-1,-1)$ is in the adjacency kernel. Taking it times $\sin(2s)$ yields the required reversals at every $\pi/2+k\pi$ and extra reversals at multiples of π. This ambiguity needs the stated permission to miss ticks. The other 168 rivals survive even with complete undirected timing. Precision alone cannot separate them. A second preparation or a different observable is a genuine new source of information.

**What remains invisible.** Even full recovery of A need not recover the complex. The paths $(0123,1234,2345,3456)$ and $(0123,1234,2345,0345)$ have different vertex counts, seven and six. Each has exactly the same three consecutive face adjacencies. In coherent coordinates the top equations coincide for all starts matched by position and velocity. Lower-dimensional overlaps, metric lengths and spatial volume cannot be deduced from that top record alone.

## 4. Can balance change without a gain change?

### 4.1 Preserve the symmetry obstruction

**NO-GO.** If an operator P preserves the full initial state and commutes with a fixed finite generator G, then $P\exp(sG)x_0=\exp(sG)x_0$ by the power series. A covariant scalar that changes sign under P must vanish. Exchanged candidates have equal scores when the complete setup is invariant under their exchange [S §§3, 8]. Equivariant deterministic evolution cannot spontaneously choose a side from that tie. For a skew generator even the distance between two trajectories is preserved. No initial asymmetry grows in the full norm.

On the isolated balanced event model [O §5.1], every top coordinate satisfies $t''=-5t$. A quiet top receiver with zero initial velocity stays quiet forever. Merely leaving this system alone cannot produce the intervention of v0.6.

**New branch.** Keep all incidence weights at one, but include a fixed, initially quiet neighborhood. The 3-to-2 sides have different cardinalities. Exchange of these sides is not an assumed symmetry. We ask whether the cancellation of two specific paths at the receiver still rules out every longer path.

### 4.2 Specify the ambient carrier

Following [T §§3, 6–7, 11–13] and the type repair [C §§2–6], use five tetrahedral address seats of the event frame 01234 in lexicographic order. Let the three-seat and two-seat signed patterns be

$$
 U=(0,0,-1,1,-1)^\top,\quad V=(1,-1,0,0,0)^\top,\qquad
 w=U-V=-\partial[01234].
$$

Pad these columns with zeros on all additional tetrahedra. Keep one event mediator with column w. It has type $C_4^{\rm evt}$, with no active four-cell or homology assertion. Allow finitely many other distinct tetrahedra, each outside the core five seats. Use one coordinate per triangle, with D the signed triangle-by-tetrahedron boundary for the combined list. The temporary address union can have three incidents at a face. This branch is distinct from the two-incidents-per-face bound of §§2–3. No additional grade-four columns are present.

On faces Z, top amplitudes t, and scalar mediator c use

$$
 Z'=-Dt,\qquad t'=D^\top Z-wc,\qquad c'=w^\top t,\qquad
 (Z,t,c)(0)=(0,U,0).
$$

All other grades start at zero and remain decoupled by $\partial_2D=0$. In particular $Z$ stays in the image of D. This fixed unforced law is skew, conserving $S=\|Z\|^2+\|t\|^2+c^2=3$. It reuses the unit incidence rule on a declared enlarged carrier. No gain, source, drive or switch is applied during the run. It tests a donor-only perturbation. The required matched launch of [T] includes different initial data. Holding the address equations open for an arbitrary observation interval is a development assumption about duration. No trigger, legality of a commit, spontaneous neighbor formation or physical delivery is claimed.

Define
$$
 H=D^\top D+ww^\top,\quad t''=-Ht,\quad
 X=(2U+3V)/5,\quad Y=DU=DV .
$$

The observation is the signed coefficient $b=V^\top t/2$ and the receiving **projection share**
$\eta=\|\operatorname{proj}_{V}t\|^2/S=2b^2/3$.
Here the 2 and 3 count the occupied entries of V and U. This is support of the coherent pattern, which may differ from total support at its two seats. It is unrelated to the equal-star accounting stock [L Q177–179] unless a further relation is proved.

### 4.3 Exact criterion for a return through the surroundings

**EXACT on this carrier.** Let r count exterior tetrahedra meeting one of the six triangles of the common boundary Y. Each exterior tetrahedron meets at most one such triangle because two distinct triples from the five labels would require at least four internal vertices. For these simple distinct tetrahedra,

$$
 b(s)\equiv0\quad\Longleftrightarrow\quad r=0,\qquad
 b(s)=\frac{r}{48}s^4+O(s^6).
$$

In fact the entire pair V stays empty when r is zero.

**Proof.** Deletion gives $Dw=0$, $\|w\|^2=5$ and the core block of H is $5I$. The latter follows from the four faces per tetrahedron and the cancellation of each signed shared-face entry by the w column. Consequently $Hw=5w$. The vectors U,V project to the same X orthogonal to w, since $U=X+3w/5$ and $V=X-2w/5$. The denominator is the nonzero squared length of w. Also $\|X\|^2=(4\cdot3+9\cdot2)/25=30/25=6/5$.

Set $E=HX-5X$. It vanishes on the core and equals $D_{\rm ext}^\top Y$ outside. The six signed triangles of Y have unit magnitude. Exterior entries therefore have magnitude one exactly at the counted contacts, independently of their chosen orientation. Thus $\|E\|^2=r$ and
$$
 HU=5U+E,\qquad HV=5V+E.
$$
The zeroth-order and second-order terms of $V^\top\cos(s\sqrt H)U$ vanish. The fourth derivative is $(HV)^\top HU=r$. Division by the Taylor factorial $4!=24$ and V's squared length two yields the coefficient $r/48$. If r vanishes, U itself is an eigenvector and the zero response persists at both receiving seats. If r is positive the displayed positive leading coefficient forces a response for sufficiently small positive s. This proves necessity and sufficiency. It gives no finite waiting interval.

The original direct paths still cancel. The perturbation first reaches exterior top seats through the common triangles and then returns to the receiving seats. This is deterministic communication through additional degrees of freedom. A symmetric environment can realize it without selecting one of two equivalent candidates.

### 4.4 A ceiling, a strict obstruction to attaining it, and a symmetric example

**EXACT.** With
$$
 F(s)=\frac{X^\top\cos(s\sqrt H)X}{\|X\|^2},
 \qquad c_5=\cos(\sqrt5s),
$$
orthogonality gives
$$
 b=\frac35(F-c_5),\qquad
 \boxed{\eta=\frac6{25}(F-c_5)^2\le\frac{24}{25}} .
$$

The new factor is $(2/3)(3/5)^2=18/75=6/25$ from the two projection norms and the decomposition. F is a convex average of cosines. The maximum squared difference of two numbers in $[-1,1]$ is four. The bound is numerically identical to the detuned circuit ceiling in [O §5.2], with different states and different units.

**NO-GO for equality at finite s with $r\le6$.** This scope includes at most one extra tetrahedron per exterior triangle. Let $\lambda$ range over the eigenvalues carrying positive spectral weight in X. Their weighted mean is five and variance $r/(6/5)\le5$, by $HX=5X+E$ and $X\perp E$. Equality requires each contributing cosine to equal $-c_5=\pm1$. Therefore $s=k\pi/\sqrt5$ for a positive integer k, and every $\lambda=5n_\lambda^2/k^2$ with integer $n_\lambda\ge0$ of parity opposite to k.

H has integer entries, hence its characteristic polynomial is monic integral and a rational eigenvalue must be an integer. Then $k^2$ divides $5n_\lambda^2$. Five is square-free. Comparing prime exponents gives $k\mid n_\lambda$, including the zero case. Even k is impossible by parity. For odd k, each quotient is even, forcing each $\lambda$ to be zero or at least 20. That would give mean square at least 20 times the mean, hence variance at least $100-25=75$. This contradicts the bound five. The proof does not apply to arbitrary additional mediators or changed gains.

**Symmetric construction.** Cone all six triangles of Y to one new vertex 5. Explicitly join 5 to 013, 014, 023, 024, 123 and 124. Even permutations of the five core vertices preserving the two groups 012 and 34 act transitively on those six triangles. They fix U and V with the induced orientation signs and fix the apex. For example, a swap of two labels in 012 can be paired with the swap of 3 and 4. The initial state and incidence dynamics respect that action. Thus even a transitive symmetry of the contacts survives the response.

In this particular configuration $DE=Y$. Each exterior tetrahedron contributes its base triangle once with the required sign. The other faces cancel by $\partial_2Y=0$. As a result $HE=2U+3V+E=5X+E$. On the X,E span, $HX=5X+E$ and $HE=5X+E$ imply $H^2=6H$. Thus

$$
 F=\frac{1+5\cos(\sqrt6s)}6,\qquad
 b=\frac{1+5\cos(\sqrt6s)-6\cos(\sqrt5s)}{10}.
$$

The 1/6 constant term is the projection onto a zero eigenvalue, not an extra drive. Define integers from $(n,k)=(0,1)$ by
$$
 (n',k')=(11n+12k,\ 10n+11k) .
$$
These coefficients follow from the norm-one multiplier $11+2\sqrt{30}$, since $11^2-30\cdot2^2=1$, acting on $6k+n\sqrt{30}$. Direct substitution preserves $6k^2-5n^2=6$ and even n, odd k. At $s=n\pi/\sqrt6$ we have $F=1$ and $\sqrt5s=\pi\sqrt{k^2-1}$. Its gap to odd $k\pi$ is $\delta=\pi/(k+\sqrt{k^2-1})$. Hence
$$
 \eta=\frac6{25}(1+\cos\delta)^2,\qquad
 0<\frac{24}{25}-\eta\le\frac{12}{25}\delta^2\longrightarrow0 .
$$

The inequality uses $1-\cos\delta\le\delta^2/2$ and $3+\cos\delta\le4$. This sequence of observation times proves sharpness. It chooses no evolution step and adds no oscillator. The closed form gives the following rounded projection shares.

| n | k | Fraction of initial support |
|---:|---:|---:|
| 12 | 11 | 0.9502131373 |
| 264 | 241 | 0.9599796086 |
| 5,796 | 5,291 | 0.9599999577 |

**Checks.** return_path.py verifies all 64 subsets with separate fresh apices, all 203 partitions of the six apex labels and the zero response for attachments solely to the four other core triangles. These are overlapping test panels. It also compares the full first-order matrix flow to closed forms for isolation, one contact, six distinct apices and one common apex. In the one-contact case the two coupled squared frequencies besides the core value are 3 and 6. With six distinct apices $HE=5X+4E$, giving squared frequencies $(9\pm\sqrt{21})/2$ on X,E. The largest observed coefficient discrepancy on the stated sample grid was below $3\times10^{-14}$ in the recorded run.

**Interpretation.** This answers the third question in two parts. True deterministic exchange-symmetry breaking from an exactly symmetric full state stays excluded. A previously silent receiving pattern can respond under the same local rule when the environment already supplies additional routes. Treating that response as spontaneous creation of a new route, or asserting an admitted topology change, would exceed the calculation.

## 5. Claim boundary and sources

**AUTO_LOCK in the development record** applies only to the proved results and enumerated exact cases. The code, data, failure counts and dependencies are in claims.csv, sources.json and README.md. The original timing screen is in PLAN.md. The subsequent admissibility, silence and alias checks are labeled exploratory. Exact algebraic proofs of specific cases stand on their own. This workflow has no independent blinded accuracy estimate.

**AUTO_FREEZE** universal clock selection from counting, arbitrary identification of a tetrahedral complex from top-level reversals and spontaneous deterministic tie-breaking without new structure. Preserve the earlier terminal obstruction at balance. The present return path changes the declared neighborhood. No claim of finite attainment of the ceiling is admitted on the bounded-contact branch.

**OPEN_GATED.** Independent time calibration, detection at finite signal-to-noise ratio, identification without a common timing scale, choice of observation law, natural admission of the ambient contacts, physical coupling and the relation to a committed event all await additional evidence. No physical promotion or changes to prior releases.

- **P** · [Paper I v1.1.1](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-07T191951Z-codex-ud-bootstrap-5170f8b8/browse/dist/papers/UD_PAPER_I_REVIEW_DRAFT_v1.1.1.md) §§4–5 and 6.1, 6.5, 7.4. Unit chain flow, signed boundary, ambient jump limits and external receipt requirements.
- **L** · [Coefficient ledger v0.39](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-17T173305Z-codex-record-only-spectrum-fc6e3b97/governance/UD_COEFFICIENT_PROVENANCE_LEDGER_v0.39.md) Q165, Q169–179. [CRL-2 subdivision proposal v1.0](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-17T173305Z-codex-record-only-spectrum-fc6e3b97/governance/UD_GOVERNANCE_CRL2_SUBDIVISION_v1.0.md) §§1–5. Both hashes match the supplied project copies.
- **O** · [Observer Clocks v0.6](https://github.com/ud-tetra/UD/blob/7f4d8e457cc1782d02aff3c8e7f188b7ffe12567/captures/20261231T173208Z-codex-clocks06-20cc33b4-d464-4b64-9967-943daea6e911/UD_Clock_Selection_Distance_and_Transfer_v0.6.md) §§2–5. Verified against the pinned development revision of [PR 630](https://github.com/ud-tetra/UD/pull/630). No dependence on a merge into main.
- **A** · [Native clock audit v0.1](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-12T134736Z-codex-native-clock-audit-cfb6e43b/CLOCK_AUDIT.md), trigger scope and alias example, and [record-only theorems](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-17T173305Z-codex-record-only-spectrum-fc6e3b97/RECORD_ONLY_THEOREMS.md), “No-go” on continuous generator identification. The frequency bound in §2 is essential.
- **T** · [Pachner transition packet v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/files/boundaryPachnerC4/UD_PACHNER_2_3_C4_TRANSITION_PACKET_v0.1.md) §§3, 6–7, 9–13. The launch here differs explicitly from the matched packet.
- **C** · [C4 carrier type repair v0.3](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/files/openConnectedPachner/UD_C4_CARRIER_TYPE_REPAIR_v0.3.md) §§2–6. Compare [Connected coupled simulation v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/files/openConnectedPachner/UD_CONNECTED_COUPLED_PACHNER_COMPLEX_SIMULATION_v0.1.md) §§4, 7 and 11. That simulation uses an event router. This addendum instead uses one fixed event column and exterior tetrahedra.
- **S** · [Contextual symmetry-breaking source selector v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/files/contextRecursivePachner/UD_CONTEXTUAL_SYMMETRY_BREAKING_SOURCE_SELECTOR_v0.1.md) §§3, 8–9. An exact exchange tie is held.
- **R** · G. Plonka, K. Stampfer and I. Keller, [Reconstruction of Stationary and Non-stationary Signals by the Generalized Prony Method](https://num.math.uni-goettingen.de/~gplonka/pdfs/general-Prony-revised-sw.pdf), July 19, 2018, §2.1. Only finite exponential sums with a known anti-alias bound enter the exact argument.
- **H** · S. Tabachnikov, [Proofs (not) from The Book](https://www.math.stonybrook.edu/Videos/Colloquium/PDFs/20150204-Tabachnikov.pdf#page=24), periodic Sturm–Hurwitz example. The real-frequency bound in §2.2 is proved directly.
- **Governance** · [UD-MISSION-002 v0.2](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD-MISSION-002-v0.2-computational-modeling-first.md) evidence contract, [UD-SCOPE-001](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD-SCOPE-001-observable-domain-falsifiability.md) claims and falsifiability, [UD-INT-001 v1.0](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md) §§1–4. Fractions from operator solves, event rates, norm ratios and test resolution have different roles. Numerical safety margins, tick widths and demonstration preparations are protocol choices. None are native allocation or unit laws.
