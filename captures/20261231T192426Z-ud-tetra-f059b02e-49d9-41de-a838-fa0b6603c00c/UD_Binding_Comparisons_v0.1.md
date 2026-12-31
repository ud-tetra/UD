# What do four charges beat?

**Unified Dynamics · Binding comparisons v0.1 · 31 December 2026**

Research addendum to [Beyond the windows v0.1, §§2, 5–7](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/20261231T162432Z-ud-tetra-f0947f71-c7c3-49c8-91c6-48d0198c3459/UD_Correlation_Beyond_the_Windows_v0.1.md) [B] and [Relations across disjoint windows v0.1, §§3, 5–6](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/20261231T015237Z-ud-tetra-f6cb289e-cb7a-4a62-a943-40b2bfaa4da3/relations/UD_Relations_Across_Disjoint_Windows_v0.1.md) [R]. Physical Promotion = 0. Constructor proofs and exact checks. External reproduction remains open.

## 1. Result and decision

**EXACT conditional.** On the nine-cell chain at the signed deletion links of [B §5],

$$
 \boxed{2e_1 < E_4 < E_{\mathrm{split}} < E_{\mathrm{product}}.}
$$

These are minima, not energies measured on the earlier dynamical launch. All use the same unit conductances and links. Each subscript counts slots or labels a comparison below.

| Energy | What the two pairs can do |
|---|---|
| $2e_1$ | Two independent copies of the entire one-pair problem. Each may use every site, even the same orbital. |
| $E_4$ | All four charges use a single graph with no matter walls. Equal signs obey exclusion. All charge interactions are included. |
| $E_{\rm split}$ | Choose the best fixed partition into two nonempty site sets. Each carries one of each sign, with arbitrary correlation across the partition. |
| $E_{\rm product}$ | Optimize over the same partitions, requiring factorization between the two sets. Each pair can still correlate internally. |

**NO-GO** for an energy below two independent full-graph pairs at these signed links. **DERIVED** strict lowering against every fixed split, including the best one, for every chain in §2 and every fixed link field. The last comparison is a genuine interaction effect even when both states have identical allowed hopping edges. The independent copies use a larger resource than two fragments on one finite graph. They do not realize a spatially separated state there.

The sign of a finite binding comparison depends on the reference. The infinite-chain dissociation threshold and physical binding are **OPEN**.

## 2. Domain, coefficients and orientation

Use $n\ge9$ tetrahedra $T_i=\{i,i+1,i+2,i+3\}$, $0\le i<n$. Sites are distinct nonempty simplices. The graph joins a simplex to each immediate nonempty facet. An initial tetrahedron contributes $2^4-1$ sites. Each new vertex belongs to $2^3$ fresh sites, so $N=(2^4-1)+(n-1)2^3$. The cover count is

$$
 m=4(2^3-1)+(n-1)\big[4(2^3-1)-3(2^2-1)\big].
$$

For each deleted vertex choose a nonempty subset of its companions. Subtract the shared triangle's covers at each extension. The maximum degree is $d=6$. A singleton has up to three neighboring labels on each side. A simplex with at least two vertices, label span $a$, and $k$ vertices has $k$ deletions and at most $7-a-k$ additions. Here $7-a$ counts labels from maximum minus three through minimum plus three. Interior vertices attain the bound.

Set $D$ to the incidence with facet minus parent columns, $L=DD^\top$, and $G$ to its inverse on neutral charges in the counting metric. Equivalently pin one vertex of the site graph and invert the remaining block, padding zero at the pin. For a neutral source different pins change potentials by a constant only. On a cover from facet to parent let $h_{\rm parent,facet}=-\exp(-i\theta_f)$ with conjugate reverse. The other sign uses $\bar h$. Unit conductances and hopping are assumptions from [B §2]. All energies use the internal action scale. No calibration or physical units enter.

Use the normalized complex amplitudes of [B §2] with electrostatic price $J(q)=q^\top Gq/2$ on each sharp configuration. The half integrates a linear potential. The signed charge $q$ is the positive occupancy vector minus the negative occupancy vector, including cancellations. The occupation pricing of superpositions is the **candidate** linear extension [B §3]. The one-pair space is $\mathbb C^X\otimes\mathbb C^X$. Four slots use $\wedge^2\mathbb C^X\otimes\wedge^2\mathbb C^X$, ordered by simplex size then lexicographically within each species. Hopping is the sum on all slots with the reordering signs. No reservoir or source is attached. The comparison is static. When dynamics are invoked in §4 use exactly [B §2] on the unrestricted carrier with real transverse momentum $p$.

At fixed links the displayed energies are matter values. A common field adds $W=\kappa\sum_{\diamond}(1+\cos\Phi)$ once to each comparison and momentum minimizes at zero. The inherited $\kappa=1/100$ has no native selection claim. For the main numerical search and integer sign proof use $\exp(-i\theta_f)=(-1)^j$ where $j$ is the zero-based deletion position. The two deletion orders differ by one sign. All diamond products are negative. On nine cells $W=138(1+(-1))/100=0/100$ by counting distinct two-deletion endpoints, retaining the inherited divisor. Counting each copy's storage separately would be a different convention away from these links.

## 3. Comparing all disjoint supports

### 3.1 A ground amplitude with positive diagonal

Represent the four-slot amplitude as a matrix $X$ between the positive and negative two-site subsets, with the Frobenius inner product. Write $z_a=e_i+e_j$ for subset $a=\{i,j\}$. With $K$ the positive wedge hop, put $A=K+\operatorname{diag}(z_a^\top G z_a/2)$ and $D_r=\operatorname{diag}((G^{1/2}z_a)_r)$. Use a positive semidefinite pinned Green matrix. The square root is its nonnegative Hermitian root. Direct expansion and conjugate hopping give the self-adjoint map

$$
 \mathscr H X=AX+XA-\sum_r D_r X D_r .
$$

The same representation holds for one pair with $z_i=e_i$. The two equal mixed terms remove the quadratic half. Ground eigenmatrices can be taken Hermitian, since adjoint commutes with the map and the Hermitian and anti-Hermitian parts split. In an eigenbasis of a Hermitian ground matrix, replacing its eigenvalues by their absolute values preserves its norm and the $A$ contribution. Each mixed summand has the form $-|D_{r,ij}|^2\lambda_i\lambda_j$ and cannot increase. Thus a nonzero positive semidefinite ground matrix $C$ exists.

On a connected carrier $C$ is positive definite. For $v\in\ker C$, sandwich the eigen-equation to get $\sum_r\|C^{1/2}D_rv\|^2=0$. Every $D_r$ preserves this kernel, and the equation then implies invariance under $A$. Joint diagonal tuples distinguish all subsets, since for distinct $a,b$ the nonzero neutral difference $z_a-z_b$ has positive energy. Polynomial interpolation on the finite tuples gives each coordinate projector. Thus the kernel is a coordinate subspace. Edge transpositions of a connected graph generate all permutations. Their action connects all two-site subsets by allowed hops, skipping transpositions fixing the subset. No such hop has zero weight. Hence the kernel is trivial. This argument does not require a full-rank Gram matrix on the larger subset space.

The ground eigenspace is simple. An independent Hermitian ground direction would allow a nonzero singular positive semidefinite ground matrix by moving from $C$ to the boundary of that cone. To see this, conjugate the direction by $C^{-1/2}$ and move until its first nonzero extremal eigenvalue makes the identity singular. A nonproportional direction leaves another eigenvalue positive. This contradicts the kernel result. Taking Hermitian parts also excludes complex degeneracy.

### 3.2 Products, disconnected supports and the singleton test

For any bipartition $U,V$ retain only configurations with one slot of each sign on each side. A disjoint pair of smaller supports can be extended to a partition by assigning unused sites and extending amplitudes by zero. The potential always uses the **full** $G$. For interlaced sets identify each species in side order by $e_u\otimes e_v\mapsto e_u\wedge e_v$ for $u\in U$, $v\in V$, gaining a minus sign when $u>v$ in the global sort. This is a signed permutation. The tensor products below use side order on both species. Write $e_1(U)$ for the one-pair minimum with matter restricted to $U$.

At this cut the product minimum is exactly $e_1(U)+e_1(V)$. For clarity, the singular-value argument of [R §5.1] works here even on disconnected sides. For $X=U_0\Sigma V_0^\dagger$ the positive factors $P=U_0\Sigma U_0^\dagger$, $Q=V_0\Sigma V_0^\dagger$ have the same norm. The original energy minus their average equals

$$
 \frac12\sum_r\|\sqrt\Sigma(U_0^\dagger D_rU_0-V_0^\dagger D_rV_0)\sqrt\Sigma\|_F^2.
$$

It follows by expanding the squared difference and cyclically tracing. Both factors remain window products when $X$ is one. Their two Hermitian factors have zero mean dipoles, so the cross expectation vanishes. Conversely positive one-pair ground matrices attain the sum. On a disconnected side, a nonzero diagonal component block of a positive ground matrix is itself a ground eigenmatrix since hopping never mixes components. Pick one minimizing connected component on each side, then assign unused sites along incident edges until the graph is covered. Rayleigh values can only decrease under extension. Thus a product optimum exists on a connected bipartition.

**The optimum cannot isolate a singleton.** A singleton contributes zero, so such a cut costs at least $e_1$. To beat it let $\psi$ attain $e_1$ and, for each cover $f$, project both slots away from its endpoints with $P_f$. Each configuration survives at least $m-2d$ projections. If $T_1$ denotes one-pair hopping, then

$$
 \langle P_f\psi,(H_1-e_1)P_f\psi\rangle
 =-\operatorname{Re}\langle P_f\psi,T_1(I-P_f)\psi\rangle.
$$

Each directed hop crossing this projection boundary occurs for at most $d-1$ removed edges, since an edge must contain the lost endpoint but avoid the retained endpoint and spectator. The sum of absolute directed hop products is at most $2d$ from the two slots and $2|ab|\le|a|^2+|b|^2$. Divide the summed excess by total surviving squared norm. Some complementary pair costs at most $e_1+(d-1)2d/(m-2d)$.

On the removed edge take the normalized bonding orbital for one sign and its conjugate for the other. Each hop energy is $-1$ after choosing the relative phase. Each of the $2^2$ ordered positions has equal probability. Two are separated with resistance at most one by direct routing. The mean dipole vanishes. The combined excess over $e_1$ is at most

$$
 \frac{(d-1)\,2d}{m-2d}-2+\frac{2}{2\cdot2^2}<0.
$$

At the smallest $m=28+(9-1)(28-9)=180$ cross multiplication gives $816<2688$. The first positive term decreases thereafter. The second denominator contains the energy half and the ordered positions. Hence both optimal connected sides have at least two sites.

### 3.3 Why the interaction helps even with the same walls

Let $B$ be the unsigned cut adjacency from $V$ to $U$. For sources on $U$ the potential on $V$ is $L_{VV}^{-1}B^\top u_U$. Conversely any data on $U$ extend harmonically to $V$ and applying $L$ yields a neutral source on $U$. Constants extend to constants. Neutral readouts on $V$ discard exactly this direction. Therefore the dipole cross table has rank $\operatorname{rank}(B)-1$.

A rank-one nonzero zero-one cut matrix gives a complete bipartite graph between the boundary sets. The carrier stays connected after deletion of any two sites. Indeed the four-dimensional cube is four-connected, by induction splitting a cube into two smaller cubes joined by a matching. If too many deletions fall in one half, the other is intact and each survivor has a matching neighbor. Removing the empty simplex leaves three-connectivity, and successive tetrahedra overlap on seven sites. Each boundary set must have at least two members since otherwise its sole site would separate a nonsingleton side. Two distinct subsets have at most two common one-deletion or one-addition neighbors, by Boolean cube distance. Thus both boundary sets would have size two. Their two vertices have the same parity and cannot be the whole connected side. Removing them disconnects that side's remaining interior, a contradiction.

At the minimizing connected cut take the positive ground factors $Y,Z$ and $\psi=Y\otimes Z$. The nonzero-entry graph of each factor is connected. Otherwise two positive definite diagonal blocks would force the intervening hop block $T$ to vanish from $Y_1T+TY_2=0$, by diagonalizing both blocks. Thus the occupied dipoles span the neutral spaces. For the cross multiplier $V_\times=a^\top G b$ the vector $\phi=V_\times\psi$ is nonzero by the cut-rank argument and orthogonal to $\psi$ by vanishing mean dipoles. Writing $H_{\rm split}\psi=E_{\rm product}\psi+\phi$, the normalized energy derivative along $\psi-t\phi$ at zero equals $-2\|\phi\|^2<0$. This proves $E_{\rm split}<E_{\rm product}$. With the cross term removed on each cut the two optimized values agree. This control keeps every hopping restriction identical.

Every split excludes at least one diagonal configuration $a,a$ with the two sites on one side. The unrestricted simple ground has $C_{aa}>0$ for every $a$. A finite family of proper compressions therefore gives $E_4<E_{\rm split}$. Both strict inequalities hold at each fixed field. Choosing a minimizing field of the higher energy on the compact link torus preserves strictness after separate minimizations with the same scalar $W$ added once. This last step does not compare two independent full-graph pairs.

## 4. A coherent separation test and its limitation

Optimizing over a fixed but freely chosen split is different from taking the linear span of every possible split. In fact every sharp configuration fits some partition, pairing coincidences first. The unrestricted span would give the original problem back.

Instead let $r(x)=\max x$ denote the latest label of a simplex, as in [B §6]. Select all configurations with $\max r-\min r\ge1$ across the four slots and allow arbitrary coherent superposition **within this single sector**. Denote its projector by $P$ and the minimum including the field once by $E_{\rm span}$. Any two groups with a positive label gap belong to this sector. It excludes, for example, the neutral diagonal with both species on $\{1\}$ and $\{0,1\}$. Section 3.1 therefore shows $E_{\rm span}>\min_\theta(E_4+W)$.

For any unrestricted conserved trajectory of [B §2] with $\mathcal H\le E_{\rm span}-\delta$, $\delta>0$, one has at every time

$$
 \Pr\{\text{all four latest labels agree}\}
 =1-\|P\psi\|^2\ \ge\
 \left[\frac{\delta}{2\cdot4\cdot6+2(N-1)}\right]^2.
$$

When $P\psi\ne0$, compare with its normalization at the same field and momentum. The two pure-state projectors differ by eigenvalues $\pm\sqrt{1-\|P\psi\|^2}$ in their span, so their energy difference is bounded by this root times the spectral width. Four degree bounds on either side give the first width term. Two dipoles each have resistance at most $N-1$ from a simple path, and the squared triangle inequality with the energy half gives $J\le2(N-1)$. For $P\psi=0$ compare with any unit vector of the nonempty sector instead. The bound follows and has a nonempty low-energy range by strictness. No width of the protected energy range has been computed.

**Negative control.** The very same positive diagonal includes the configuration with coincident pairs at the two extreme labels. Thus compact contact and extremely separated tails both occur in a finite ground state. This proof gives neither a size-independent contact probability nor permanent partners. It does not put the earlier uniform launch below the threshold.

## 5. Testing the independent-copy comparison

Now fix $n=9$ and the signed links of §2 with zero momentum. There are $15+(9-1)2^3=79$ sites, $\binom{79}{2}=3081$ unordered two-site subsets per species and $\binom{79}{2}^2=9492561$ four-slot configurations.

**Target exposure.** Preliminary binary64 searches suggested a positive $E_4-2e_1$. The separator $\mu=P_0/Q_0$ with $(P_0,Q_0)=(-2750,2^8)$ was chosen after inspecting the energies on the eight-bit fractional grid. This is an arithmetic witness, never a native coefficient, fitted physical parameter or blind prediction. Only the inequalities below decide the sign.

### 5.1 Upper side for two full-graph copies

Pin the last site in the declared order. Write $M$ for the pinned Laplacian, $\Delta=\det M>0$, and $A$ for the adjugate padded with zeros at the pin. Set $R_{ij}=A_{ii}+A_{jj}-A_{ij}-A_{ji}$. In this section $R$ is a resistance **numerator**. The price at $(i,j)$ is $R_{ij}/(2\Delta)$. The determinant counts spanning trees of the unit graph. For exact linear algebra the implementation permits the solver to canonicalize its inverse internally, restores the determinant scale immediately, verifies integrality and checks $M\operatorname{adj}(M)=\Delta I$. A second pin gives the same determinant.

[The integer trial](pair_and_cuts.py) starts at $Y=SI$ with $S=2^{18}$. Repeat $2^8$ times

$$
 Z=S(2Y-hY-Yh)-\lfloor SR/(2\Delta)\rfloor\circ Y,\qquad
 Y\leftarrow\left\lfloor SZ/\max_{ij}|Z_{ij}|\right\rfloor .
$$

These are entrywise floors, including for negative numbers. The shift favors lower energies, the grid keeps integer intermediates in range, and each positive normalization peak is stored in the [receipt](pair_and_cuts.json). The iteration count and scale are search controls. There is no convergence assumption. Only the final integer direction is used, evaluated on the original exact operator.

Let $m_Y=\sum Y_{ij}^2$, $t_Y=\langle Y,hY+Yh\rangle$ and $v_Y=\sum R_{ij}Y_{ij}^2$. Define

$$
 A_Y=2\Delta\,t_Y+v_Y,\qquad B_Y=2\Delta\,m_Y,\qquad
 2e_1\le\frac{2 A_Y}{B_Y}<\frac{P_0}{Q_0}.
$$

The norm divisor comes from the Rayleigh quotient. The outside two counts independent copies placed in the same trial, with the common field at zero storage. The unreduced integer ingredients are

| Object | Signed value |
|---|---:|
| $\Delta$ | 105018460300316445167161782401334048614823936 |
| $m_Y$ | 3176305099295 |
| $t_Y$ | -17836947546304 |
| $v_Y$ | 162411779154700409186039003131308107019409793415354671104 |

The strict comparison uses $P_0 B_Y-2 A_Y Q_0>0$, with $B_Y,Q_0>0$. See [original expressions](origins.json) for both products and their difference.

### 5.2 Lower side for the entire four-slot space

**Dual test.** Find a positive definite matrix $W_0$ on the two-site subsets such that $F=(\mathscr H-\mu)W_0$ is positive definite. The subscript distinguishes this witness from field storage $W$. With the positive ground matrix $C$ of §3.1,

$$
 (E_4-\mu)\operatorname{tr}(CW_0)=\operatorname{tr}(CF)>0 .
$$

The first trace is positive too. This compares the true minimum over all four slots with $\mu$. No basis truncation, a priori gap or ground-state approximation is used.

**Finding a witness.** In binary64 start from zero and use conjugate-gradient iterations on $(\mathscr H-\mu)Z=I$ on real symmetric matrices. Stop at a squared residual below $1/16^2$ or after 200 iterations. These choices concern computational effort only. Take the lower Cholesky factor of the candidate, multiply by $2^{22}$ and round each entry to nearest integer, ties to even, obtaining $Y_4$. Set $W_0=I+Y_4Y_4^\top$. The identity gives strict positivity even if the integer factor is singular. A failed search is inconclusive. The actual supplied factor is checked without the floating search. It is available in the [complete replay](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/ud-binding-20261231/UD_Binding_Comparisons_Replay_v0.1.zip).

**Exact primary check.** [dual.py](dual.py) uses the opposite pin from §5.1 for the following calculation. For row $a=(i,j)$ and column $b=(k,l)$, expand the neutral charge square by resistance numerators,

$$
 R^*_{ab}=R_{ik}+R_{il}+R_{jk}+R_{jl}-R_{ij}-R_{kl}.
$$

The four opposite-sign terms enter positively and the two equal-sign terms negatively. This follows by expanding $q^\top A q$ with $\sum q_i=0$, including any coincident sites. Let $T=KW_0+W_0K$ for the real signed wedge hop. Lift the one-site hopping by antisymmetric replacement on sorted pairs, omitting repeated sites. The integer matrix

$$
 J_{ab}=2\Delta Q_0 T_{ab}
       +(Q_0 R^*_{ab}-2\Delta P_0)(W_0)_{ab}
$$

is exactly $(2\Delta Q_0)F$. For each row compute $J_{aa}-\sum_{b\ne a}|J_{ab}|$ with arbitrary-precision integers. Every row is strictly positive. For the supplied witness the smallest margin, over its original divisor, is

$$
 \frac{862065625771188043488763526325227202841462616332288559529984}
 {53769451673762019925586832589483032890789855232} .
$$

This is a row test on the chosen witness. It is not the physical binding energy or a lower bound of that magnitude on $E_4-\mu$. Positive diagonal dominance of a real symmetric matrix proves positive definiteness, by bounding each off-diagonal quadratic contribution using twice the absolute product. The identity alone fails this sufficient test.

**Second check with a different pin.** Independently enclose $G$ by $B=\lfloor 2^{28}G\rfloor$ entrywise. Write $S_4=2\cdot2^{28}$ for the computational denominator, with the two from $J(q)$. Since $Q_0$ divides $S_4$, the shift is integral on this grid. Compute

$$
 U_{ab}=q_{ab}^\top Bq_{ab}-P_0(S_4/Q_0),\quad
 H_{ab}=T_{ab}+\lfloor U_{ab}(W_0)_{ab}/S_4\rfloor,\quad
 \epsilon_{ab}=1+\left\lceil 4^2|(W_0)_{ab}|/S_4\right\rceil.
$$

The charge has absolute sum at most four. Each inverse entry loses less than one grid step, and the final floor costs less than one. Thus $|F_{ab}-H_{ab}|\le\epsilon_{ab}$. All $2H_{aa}-\sum_b(|H_{ab}|+\epsilon_{ab})$ are positive, with minimum 16031851738830 in witness units. This expression is a conservative row test even if a diagonal had the wrong sign. The code bounds signed integer intermediates before use and splits wide products by Euclidean quotient and remainder. It also compares a second construction of the kinetic action. The [receipt](dual.json) binds both tests to the same integer array. These are internal checks.

## 6. How far the negative result extends

Put $g=(P_0B_Y-2 A_Y Q_0)/(Q_0 B_Y)>0$. Then $E_4-2e_1>g$ for the fixed signed nine-cell comparison. If a second set of links differs by at most $\epsilon$ in the magnitude of the difference of complex link factors, after one common gauge alignment, the operator norm change of one slot is at most $d\epsilon$ by the absolute row sums. Hence the new gap is greater than

$$
 g-(4+2\cdot2)d\epsilon .
$$

Four slots enter the shared system and two slots in each independent copy enter the other side. In particular $(4+2\cdot2)d\epsilon<g$ is a certified neighborhood with the same sign. This compares matter at common prescribed fields, or total values with the common field counted once. It does not determine the sign for separately optimized fields, long chains, periodic bulk geometry or calibrated physical systems.

**Interpretation.** The unrestricted system can beat the best separated regions, even after those regions choose their locations and shapes. It still loses to the independent-copy benchmark at the signed nine-cell point. The finite energy cost of partitioning and the gain from correlation must be kept separate. The remaining question is whether the gain survives a separation limit that gives both fragments room to relax.

## 7. Governance, reuse and decision record

Applied the common [UD rule, #632 at 82185d5](https://github.com/ud-tetra/UD/blob/82185d5124fb8cca1101e38a6a1b45b8df4e4ecc/docs/governance/UD_Integer_and_Fraction_Provenance_v1.1.md) and [UD-Physics rule, #498 at 404df2c](https://github.com/ud-tetra/UD-Physics/blob/404df2ce39bda8bfda2b46190c4c336a82834c8f/docs/governance/UD_Integer_and_Fraction_Provenance_v1.1.md), **UD-INT-001 v1.1 §§1–7**. The directive controls over v1.0 §§2–3 and the reduced-first guidance in Discovery v1.3 and Mathematical Method v1.0. The two development revisions supplied identical rule, example, checker and test files. The [governance receipt](governance.json) distinguishes those revisions from the integrated bases inspected. No adoption of a physical interpretation follows from these checks. The support ledger v0.39 Q169–Q171 and Q179 concerns incidence support and continuity. It does not identify that support with the present interaction energy.

**Audit on reuse.** In [B §5.1], count two signs, two windows and $4\cdot1+2\cdot2+1\cdot3$ exits per choice. The interface subsets have minimum vertex $3,4,5$ respectively. Each exit leaves three spectator positions, and four ordered positions define the launch population. Set $b=(2^4-1)+2\cdot2^3$. The escape coefficient is recorded here as

$$
 \frac{2\cdot2\cdot(4\cdot1+2\cdot2+1\cdot3)\cdot b^3}{b^4}
 =\frac{1310804}{923521}.
$$

The numerator counts outgoing amplitudes with their spectator multiplicities, so this coefficient can exceed unity. It multiplies $s^2$ in a short-time expansion. No earlier reduced display is used as a source. The launch does not enter the spectral proof. The original record remains unchanged.

**Evidence and free choices.** The geometry, signs, exclusion, metric, action coefficients and pair control were taken from [B §§2, 5–6]. Positive-root operations in §3 are on positive semidefinite matrices by spectral calculus. The shift, grids, iteration counts and comparison point in §5 are numerical proof controls. No claim uses a rounded eigenvalue. Initial search accuracy and conditioning are immaterial to a successful certificate because the integer candidate is verified anew. A failed row, inconsistent source pair, singular normalization, overflow risk or bad hash stops this replay. There is no assertion of experimental reliability, held-out predictive performance, further physical mapping, or independent external review.

**Reopening criterion.** To test bulk binding, fix the limiting graph, link and field-cost convention, common boundary subtraction and separation sequence before testing a new length. Compare a four-slot variational upper bound with a common lower bound on **all** escaping neutral channels, or produce the opposite certificate. Track boundary-localized and translated bulk competitors separately. A finite positive gap against a wall need not survive that limit.

See the [claim ledger](claims.csv) and [replay instructions](README.md). The finite results are append-only additions to [B]. No prior result, archived claim, hardware protocol or physical status changes.
