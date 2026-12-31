# What two local records can miss

**Unified Dynamics · Relations across disjoint windows · Development addendum v0.1 · 30 December 2026**

**RESULT — EXACT CONDITIONAL.** In the specified finite models, the information available to two observers separately can leave a joint measurement undecided. In the SPH chain, there is a strict energy advantage to allowing correlations across two disjoint windows even with identical confinement. The number of independent boundary contrasts remains six for every finite chain in this family. Their influence tends to zero as the chain grows.

**Physical Promotion = 0.** These are internal mathematical results. The optical intervention is a proposed experiment. Independent review, physical calibration, macroscopic binding, biological interpretation and any quantum identification remain open.

## 1. One question, three different experiments

A network engineer can have a complete traffic counter at each port and still need a trace to tell which sends went with which receives. The same issue can be stated without picking an implementation. Fix a domain of possible histories or states. Let $R$ record everything the observer receives and $T$ denote the question. A deterministic rule $f$ with $T=f(R)$ exists on the observed range exactly when

$$
 R(x)=R(y)\quad\Longrightarrow\quad T(x)=T(y).
$$

Necessity follows by applying $f$. For sufficiency choose any representative of an observed record. The implication makes the answer independent of that choice. Two readers with different addresses can agree on a question whenever its answer factors through both records. This statement concerns what is inferable in principle. It supplies no guarantee that an agent implements the rule.

| Model | Identical record | Question still undecided | Additional evidence |
|---|---|---|---|
| Shared Signals v0.4, §4 | Entire face history | Did the mediator participate in the specified launch? | One old-cell reading at the registered endpoint |
| Closed PB5, §2 below | All coordinate stocks, all current magnitudes and isolated band powers | Which way does the selected signed circulation run at launch? | Compare two vertex stocks after a specified gate |
| SPH chain, §§3–6 below | Both complete single-window reduced states at preparation | Which joint interaction energy does the state have? | Paired charge contrasts across windows |

**A small example inside the SPH model.** Hold one possible dipole $a$ on the left and one $b$ on the right, with $a^\top G_{LR}b=c\ne0$. Compare an equal-weight record of $(a,b),(-a,-b)$ to one of $(a,-b),(-a,b)$. Each local reader sees each orientation once in two entries. The joint energies from the cross term are $c$ throughout the first record and $-c$ throughout the second. The equal weights here count two deliberately paired entries, without assigning a law of spontaneous occurrence. This example already works with classical records. Section 4 establishes the stronger statement for the model's full local reduced states.

The equalities are different. A history in the first two rows is stronger than a snapshot. The last row includes all local observables on each window at one event. It does not assert the same local histories under subsequent interaction. The examples use three operators with distinct domains. No identification of optical phase, matter energy or a human thought is made.

## 2. PB5 · The missing signs are circulations

**EXACT under the closed unweighted model.** Take the five tetrahedra $\{i,i+1\bmod 5,5,6\}$, $i=0,\ldots,4$. Store each nonempty simplex once, in increasing order. Let $B$ delete vertex $j$ with sign $(-1)^j$ from a simplex of positive dimension, counting from zero. Use $A=B-B^\top$, $x'=Ax$ and Euclidean squared support. The parameter $s$ is dimensionless. Using the opposite generator reverses the time convention. With positive flow from $b$ to $a$, set $J_{ab}=2A_{ab}x_ax_b$. The factor of two arises by differentiating $x_a^2$. This convention fixes the signs below [P, L, S].

Use the integer test vectors of [S, §3, Test B]. On simplices containing two equatorial vertices, set $u=1$ except for the wrap pair $04$ and its cofaces, where $u=-1$. Elsewhere $u=0$. Take $v=0$ wherever $u$ is nonzero. Elsewhere put $-2$ on each equatorial vertex, $5$ on each pole and $1$ on each remaining simplex. The vertex populations balance. These are declared preparations. Integer incidence gives

$$
 -A^2u=2u,\qquad -A^2v=7v,\qquad x_\pm=v\pm u.
$$

The two planes spanned by $u,Au$ and $v,Av$ occupy disjoint coordinates. The recurrence for their second derivatives keeps them there. Consequently every coordinate stock of the two preparations agrees throughout closed evolution. Every magnitude $|J_{ab}|$ also agrees.

**Where the difference went.** Choose any subset $P$ of the two poles. The ordered loop alternates between $\{i\}\cup P$, $\{i,i+1\bmod5\}\cup P$ and $\{i+1\bmod5\}\cup P$ as $i$ advances. There are four choices of $P$, each giving five two-step turns. At launch, all ten forward links of the empty-pole loop carry $-4$ for $x_+$, and each link on the other three loops carries $+2$. All four signs reverse for $x_-$. These are precisely the 40 incidences that differ among 97. Opposing changes cancel at every site. The total net flow across every cut agrees. The loop sums change, while the product of the sign ratios around any loop is one because each endpoint sign occurs twice. This is not evidence for a change of Wilson holonomy.

### 2.1 A binary intervention that exposes the sign

**DERIVED probe, CANDIDATE implementation.** Mark every simplex containing edge $01$. Keep all 43 addresses. In $B$ turn off precisely the incidences crossing the mark to obtain $B_0$. A marked upper simplex can lose the mark by dropping one of two endpoints, with four possible pole subsets. This removes eight incidences. For any two-step boundary the number of mark changes depends only on the endpoints, so both routes are deleted together or both survive. Hence $B_0^2=0$. The probe generator $A_0=B_0-B_0^\top$ preserves total support. The marked portion is a relative chain complex. The gate is a proposed control and changes the dynamics.

Prepare the same two alternatives at $s=0$. Measure $D=x_1^2-x_0^2$ using just vertices 1 and 0.

| Preparation | Closed stock slopes at vertices 0, 1 | Gated stock slopes at vertices 0, 1 | Gated $D'(0)$ |
|---|---|---|---:|
| $x_+$ | 8, 8 | 4, 12 | +8 |
| $x_-$ | 8, 8 | 12, 4 | −8 |

**A finite observation interval.** In the gated vertex equation $y''=-L_g y$, $L_g$ is the vertex block of $-A_0^2$. Both the vertex initial profile of $v$ and its initial velocity are 7-eigenvectors. The latter includes the pole correction $e_6-e_5$. Their common solution at vertices 0 and 1 is $a=-2[\cos(\sqrt7s)+\sin(\sqrt7s)/\sqrt7]$. For $u$ the vertex initial position vanishes and velocity is $d=e_0-e_1$. Set $g=e_4-e_2$. The equations are $L_gd=3d-g$, $L_gg=-d+4g$. The two basis vectors are orthogonal with equal squared norm two. The block has polynomial $z^2-7z+11$, hence roots $(7\pm\sqrt5)/2$ by completing the square. Both lie strictly between zero and seven.

The coefficient $b$ of $d$ in the solution from $u$ is a weighted sum of $\sin(s\sqrt\lambda)/\sqrt\lambda$ with nonnegative squared projection weights summing to one. The divisor enforces unit initial velocity. Therefore $b>0$ and $a<0$ for $0<s\le\pi/(2\sqrt7)$. The upper limit is the first cosine zero for the common branch, a quarter turn. The two vertex pairs are $(a+b,a-b)$ and $(a-b,a+b)$. Thus **$D_+=-4ab>0$ and $D_-=4ab<0$** throughout this interval. The four comes from subtracting the two expanded squares. Without the gate $D$ stays zero. One binary contrast suffices to distinguish these two known alternatives. Passive stocks alone cannot do so.

A physical test needs a calibrated implementation of the gate, orientation, timing, preparation equality, uncertainty and leakage. Blind the sign, retain the ungated null, and predeclare an interval strictly inside the predicted range. Require the uncertainty intervals of the gated contrasts to have their predicted signs and the null to stay within a separately established tolerance. No tolerance or calibration is inferred here. No change to the preregistered spatial QuiX assignment follows.

## 3. How disjoint endpoints communicate mathematically

**Model, inherited assumptions [M, H, S].** Take $n=m+6$ consecutive tetrahedra $T_i=\{i,i+1,i+2,i+3\}$, $0\le i<n$, with $m\ge3$ intervening tetrahedra. Use the undirected graph of nonempty simplices linked by one-step inclusion. Give each link unit conductance. The hard left and right windows are the downward closures of the first and last three tetrahedra. Each has 31 sites. There are 15 sites initially and eight new simplices containing each fresh vertex, giving $15+8(n-1)$ overall. On M9 this gives 79 sites and 180 links. Each window holds one positive and one negative slot. Neither the sites nor the allowed hopping links connect the two windows directly.

Let $G$ solve the **full** graph Laplacian equation on neutral charges, with one potential fixed to zero. Write $G_{LR}$ for its block between windows. A different ground changes the potential by a constant for a neutral source and leaves neutral pairings invariant. With $a_{ij}=e_i-e_j$ and $b_{kl}=e_k-e_l$ on the respective windows, the diagonal cross interaction is

$$
 V_{ij,kl}=a_{ij}^{\top}G_{LR} b_{kl}.
$$

It comes from the two cross terms of the inherited quadratic energy $q^\top Gq/2$. Here $V$ also denotes multiplication by these entries on the four-slot state. Distinguish the rank of the rectangular table from the operator norm $v_m=\max_{ij,kl}|V_{ij,kl}|$ of that multiplication. The inverse graph operator is a model assumption. Its use supplies no causal propagation speed.

### 3.1 Exactly six independent contrasts at every finite length

The left interface is the triangle $345$ with its seven nonempty subsimplices. Removing these sites separates the left interior from the suffix. For a source in the left window the suffix is harmonic, so these seven potential values determine the entire suffix by the finite maximum principle. Neutral measurements discard their one common offset. This proves the upper bound $2^3-1-1=6$.

For the reverse inequality, arbitrary neutral charges placed on the seven sites generate every potential contrast there. The map between these six-dimensional spaces is injective because a nonzero neutral source has strictly positive Dirichlet energy, whereas a constant reading on its support gives zero. To propagate one step take incoming $abc$ and outgoing $bcd$. Suppose the outgoing values are constant. Subtract that constant. The later suffix vanishes by the maximum principle. For each $T\subseteq\{b,c\}$ the harmonic equation at $\{d\}\cup T$ has only one possibly nonzero neighbor, $\{a,d\}\cup T$. All four such bridge values vanish. Their own equations now force $\{a\}\cup T$ to vanish. The other three incoming sites already vanish on the outgoing face. The transfer on contrasts is injective and hence invertible. Repeating across $m$ shifts proves rank six. Terminal dipoles read all terminal contrasts.

This proves that the minimal number of terms in a real bilinear decomposition $\sum_r f_r(a)g_r(b)$ with linear factors is six. Each term has rank at most one and a rank factorization attains six. This count is unrelated to an optical port count or a choice of spatial axes.

### 3.2 Full rank survives attenuation

For the unit-weight chain, the contrast range contracts uniformly. Here is a reproducible short-block certificate. Consider $k$ intervening tetrahedra with incoming face $A$ and outgoing face $B$. Take all block sites except $A$ as $I$. Let $M$ be their principal Laplacian with full degrees, $E$ the adjacency to $A$, and $F$ that to the remaining exterior. With $X$ the incoming potentials and $Y$ the further suffix values,

$$
 f_I=M^{-1}EX+M^{-1}FY .
$$

The inverse is nonnegative by the maximum principle. Every row of the combined two maps sums to one by constant extension. The exterior values are within the range on $B$ because the suffix is source-free. On $B$ call the first block of weights $H$. Divide each of its seven rows by its own positive sum to obtain $R$. At the maximum on $B$, the exterior contribution is no greater than its weight times that maximum. Moving it across the inequality leaves that row sum as the divisor. The minimum obeys the reverse inequality. Subtracting the shared weight of two normalized rows therefore gives

$$
 \operatorname{osc}(B)\le q_k\operatorname{osc}(A),\qquad
 q_k=\max_{i,j}\left(1-\sum_a\min(R_{ia},R_{ja})\right).
$$

The replay computes both the three-shift and six-shift blocks, with 24 and 48 unknowns. For six shifts the exact rational upper factor is

$$
 q_6=\frac{994039025530719250705256091905482696068851197648453}
 {16715594057523656781501689866323242199135943491687880}
 \simeq 0.0594678.
$$

The numerator before cancellation is the product of the two integer row sums minus their common mass on this common denominator. The raw counts, divisor and gcd are in the receipt. Six shifts are a proof block, independent of the rank count. A unit dipole in the first window generates a global oscillation bounded by its resistance, at most the length of a shortest path inside the window. The diameter is six, checked by powers of the adjacency matrix with the identity added to permit waiting. The remaining incomplete block cannot enlarge the range. Hence

$$
 0<v_m\le 6 q_6^{\lfloor m/6\rfloor}.
$$

The quotient counts complete blocks, leaving the remaining shifts under the maximum principle. This is a bound, not an inferred decay constant. A nonzero mathematical distinction may fall below a receiver's resolution.

## 4. Same local evidence, different joint energy

**EXACT CONDITIONAL.** Freeze all link phases, the same hard domains and the full graph. In each window the positive slot hops with a Hermitian matrix $T$, with one entry of modulus one per allowed adjacency and zero diagonal. The negative slot has the conjugate hopping matrix. Inherited magnetic storage $W$ is a common scalar. The two local electrostatic terms are retained. Define the comparison

$$
 H_{\rm off}=h_L\otimes I+I\otimes h_R+WI,\qquad
 H_{\rm on}=H_{\rm off}+V.
$$

Only the cross term is removed in the control. The comparison requires no release of hard endpoints. All energies in a comparison use the same zero reference. The scalar storage is counted once. The SPH model's existing hopping and Wilson coefficients are conditional inputs. This calculation does not select native units or their values.

Let $Y,Z$ be unit Frobenius norm Hermitian pair matrices. Entries $Y_{ij}$ index the positive and negative sites within the left window, and similarly on the right. These are amplitudes, not density matrices. Both have zero mean charge since $|Y_{ij}|^2=|Y_{ji}|^2$. Write

$$
 \psi=Y\otimes Z,\quad \phi=V\psi,\quad
 \sigma^2=\|\phi\|^2,\quad
 \psi_\pm=\frac{\psi\pm t\phi}{\sqrt{1+t^2\sigma^2}} .
$$

Assume $\sigma^2>0$ and $t>0$. The test displacement has reciprocal internal energy units. It is not a tick. Contracting $\phi$ against $Y$ on the left gives zero for every right entry, by vanishing mean charge. The right contraction also vanishes. Thus $\psi,\phi$ are orthogonal, explaining the normalization. Both cross terms disappear on either partial trace. In particular the two states have identical **full reduced states** on each respective window, including local coherences. Their records agree for every single-window observable at preparation.

All terms of $H_{\rm off}$ therefore agree. The cross term has opposite linear contributions because $\langle\psi,V\phi\rangle=\sigma^2$. Subtracting the two expectation values gives

$$
 \boxed{\langle H_{\rm on}\rangle_+-\langle H_{\rm on}\rangle_-
          =\frac{4t\sigma^2}{1+t^2\sigma^2}>0.}
$$

Each expectation contains two conjugate cross terms. Subtraction doubles their effect. The denominator is the same squared length used to normalize both alternatives. This formula needs neither an eigensolver nor a measurement model. Joint site occupations suffice to evaluate the cross energy. Optical phase and electrostatic energy have different meanings.

### 4.1 Replay against the prior M9 witness

The archive carries the unchanged trial.json from [S]. Reconstruct Hermitian matrices from their complex integer upper triangles in degree/lexicographic site order. Their squared norms are 9999999859985451 and 10000000083638965. All $31^2$ entries of each are nonzero. For pre-normalized integer weights $w_{ij}=|Y^{\rm raw}_{ij}|^2$ the normalized dipole second moment is

$$
 S_Y=\frac{\sum_{ij}w_{ij}a_{ij}a_{ij}^\top}{\sum_{ij}w_{ij}}
     =\frac{2[\operatorname{diag}(w\mathbf1)-w]}{\sum_{ij}w_{ij}} .
$$

The divisor restores unit Frobenius norm squared. The factor of two counts both orders of the same unordered pair. The identical construction gives $S_Z$. The replay verifies the exact variance twice, through $\operatorname{tr}(S_YG_{LR}S_ZG_{LR}^\top)$ and by summing $V_{ij,kl}^2$ weighted by the two occupation laws. The direct sum groups the four equal orientation choices for noncoincident sites. Coincident dipoles give zero.

| M9 diagnostic | Value for reading |
|---|---:|
| $\sigma^2$ | $2.07622110\,10^{-6}$ |
| Energy difference at $t=1$ | $8.30486717\,10^{-6}$ |

The unit displacement is a demonstration control in inherited coordinates. Raw integer pairs, gcd and exact rational values are in verified.json. The difference between two trials is neither a minimum-energy gap nor a barrier.

## 5. The interaction lowers the optimum with both windows fixed

Define $E_{\rm off}$ and $E_{\rm on}$ as the minimum normalized expectations of the corresponding Hamiltonians. Let $E_{\rm prod}$ minimize **the full interaction included** over products between the two windows, allowing arbitrary within-window correlations. Mixtures of those products have the same minimum by linearity.

**Theorem.** For every finite chain above and every fixed admissible link assignment,

$$
 \boxed{E_{\rm on}<E_{\rm prod}=E_{\rm off}.}
$$

This is a statement about factorization across the two fixed windows. In particular, the equality to the switched-off minimum requires a proof. A polarized product could otherwise exploit a nonzero mean cross interaction.

### 5.1 A matrix inequality rules out that loophole

Index the four-slot amplitude matrix $X$ by the two positive sites $p=(i,k)$ as row and two negative sites $q=(j,l)$ as column. The hard windows are disjoint, so choosing left then right as the fixed slot order identifies the restricted like-charge wedge states isometrically. There is no exchange hop between the windows. A product across windows reads $X=Y\otimes Z$ in this ordering.

Write $d_p=e_i+e_k$ in full site coordinates. The electrostatic term is $(d_p-d_q)^\top G(d_p-d_q)/2$. Ground $G$ at a site outside the windows and set its ground row and column to zero. This symmetric matrix is positive semidefinite. Define $K_{pq}=d_p^\top Gd_q$ and $B_+$ as the positive two-slot hopping plus the diagonal $K_{pp}/2$. The inherited half counts the quadratic self terms once. With conjugate negative hopping the matter operator reads

$$
 \mathcal H(X)=B_+ X+X B_+-K\circ X.
$$

Here $\circ$ multiplies entries. In a Gram representation $K_{pq}=\sum_r d_{rp}d_{rq}$ with real coordinates, $K\circ X=\sum_r D_r X D_r$ for real diagonal $D_r$. For a normalized singular value decomposition $X=U\Sigma V_0^\dagger$, put $P=U\Sigma U^\dagger$ and $Q=V_0\Sigma V_0^\dagger$. Both have the same norm as $X$. The sum of the two $B_+$ terms equals its average on $P,Q$ by cyclicity of trace. For each Gram term put $C_r=\sqrt\Sigma U^\dagger D_r U\sqrt\Sigma$, $F_r=\sqrt\Sigma V_0^\dagger D_r V_0\sqrt\Sigma$. The energy comparison is exactly

$$
 \mathcal E(X)-\frac{\mathcal E(P)+\mathcal E(Q)}{2}
 =\frac12\sum_r\|C_r-F_r\|_F^2\ge0 .
$$

Indeed the individual traces are $\operatorname{tr}(C_r F_r)$ versus $\operatorname{tr}(C_r^2)$ and $\operatorname{tr}(F_r^2)$, with minus sign in the energy. The halves follow by expanding a square and balancing its two sides. The Wilson scalar cancels.

When $X$ is a product, $P=\sqrt{XX^\dagger}$ and $Q=\sqrt{X^\dagger X}$ remain products of positive Hermitian factors. Their mean charges vanish, so each has full energy at least $E_{\rm off}$. Conversely the same inequality on a single pair with $d_i=e_i$ supplies a positive semidefinite minimizing amplitude in each window. Their product reaches $E_{\rm off}$ with zero mean cross term. Thus $E_{\rm prod}=E_{\rm off}$.

### 5.2 Why the interaction acts on that product

Take a single window and its positive semidefinite minimizing pair amplitude $Y$. The single-window matrix equation is

$$
 BY+YB-G_W\circ Y=eY ,
$$

where $B=T+\operatorname{diag}((G_W)_{ii})/2$ and $G_W$ is the grounded principal Green block. It is positive definite because the ground is outside the window. If $w$ belongs to the kernel of $Y$, the equation implies $w^\dagger(G_W\circ Y)w=0$. For $c$ the smallest eigenvalue of $G_W$, we have $G_W\circ Y\succeq c\,\operatorname{diag}(Y_{ii})$. To see this, expand $G_W-cI$ as a sum of rank-one positive matrices. Each entrywise product with $Y$ is a diagonal congruence of $Y$. Hence the kernel uses only zero diagonal indices, which themselves have zero rows by positivity. The complementary block is invertible. The off-block equation would force all hopping between the zero and positive blocks to vanish. This contradicts connectivity unless the kernel is empty.

The graph of nonzero entries of $Y$ is also connected. Otherwise, take its two blocks $Y_1,Y_2>0$. The off-block equation $Y_1T_{12}+T_{12}Y_2=0$ forces $T_{12}=0$ by diagonalizing both blocks and using positivity of the eigenvalue sums. Again this contradicts connectivity.

Thus the occupied dipoles span the neutral space, since differences along a connected path telescope to every site difference. The same holds for $Z$. Acting with the cross term on the minimizing product now gives $\phi$ of matrix rank six across the windows. Indeed the table of pairings factors through the two occupied dipole spans. Multiplication by nonzero amplitudes on these supports does not change its rank. In particular $\sigma^2>0$. Since both partial contractions vanish, the product direction and the six directions of $\phi$ occupy orthogonal row and column spans. The rank of $\psi_\pm$ is seven for $t\ne0$. This describes a trial family, without fixing the rank of the exact ground state.

At the product minimum $\psi$ is an eigenvector of $H_{\rm off}$. Along $\psi_-$ the derivative of the full normalized energy at $t=0$ is $-2\sigma^2<0$. The two contributions come from the bra and ket, and normalization has zero derivative there. This proves strict improvement. With the same nonempty compact admissible link set on both sides, evaluate the interacting trial at a minimizing product link assignment. Strictness survives separate phase optimization.

**Interpretation.** There is a rigorous energetic effect of jointly varying the two endpoint states while the walls stay fixed. The earlier result [S, §5] varies the walls themselves. Both effects can occur. The argument gives no free composite minimum, escape path, measured binding energy or physical entanglement certification.

## 6. How the correlation energy changes with separation

**DERIVED under the fixed three-cell window assumptions.** Let $\Delta_m=E_{\rm prod}-E_{\rm on}$. For the sliding chains above there exist positive constants independent of the length and allowed unit phases such that, for sufficiently many intervening cells,

$$
 c_1 v_m^2\le\Delta_m\le c_2 v_m^2 .
$$

In particular the strictly positive gain vanishes in the long-chain limit. This compares two endpoint-constrained problems at each length. No rate for a three-dimensional infinite lattice is claimed.

**Uniform local gap.** The single-window lowest eigenvalue is simple. Otherwise there is a second linearly independent Hermitian minimizer, since the matrix operator commutes with adjunction and any matrix splits into Hermitian and skew-Hermitian parts. Moving from a positive definite minimizing amplitude in that Hermitian direction reaches a nonzero singular positive semidefinite minimizer. To see this, conjugate by the inverse square root of the positive amplitude and move to the first zero of an eigenvalue of $I+tD$ in a direction where a zero occurs. Independence excludes simultaneous collapse. This contradicts §5.2.

Write $P$ for orthogonal projection off constants on 31 sites, subtracting the sum divided by the site count. The division enforces zero remaining sum. The local kernel $K_W=PG_WP$ determines all local dipole data. On neutral vectors its eigenvalues lie between $1/12$ and $93$. Indeed the full Laplacian has upper norm at most twice the maximum degree, by bounding each squared edge difference by twice the two endpoint squares. The maximum degree is six. At a vertex there are at most three earlier and three later neighbors in the underlying vertex graph. For a simplex of at least two vertices, downward deletions and upward additions together are bounded by seven minus the difference between its largest and smallest labels, hence at most six. Inverting on the neutral space gives the lower bound. Window resistances are at most six along internal paths. The resistance identity for neutral $u$ gives

$$
 u^\dagger K_Wu=-u^\dagger R u/2\le 3\|u\|_1^2\le 3\cdot31\|u\|^2.
$$

The half removes the two copies of the Green off-diagonal term after the two additive diagonal terms vanish. We may add the orthogonal constant projector to $K_W$ to make it positive definite without changing any dipole energy. Every limit in this compact family therefore satisfies the same positivity proof. The unit link phases also form a compact family. Continuity, simplicity and the connected-support result give a uniform positive lower bound $\gamma$ on the gap above the off-product ground and a uniform lower bound $s_0>0$ on both dipole second moments on neutral vectors. For the latter, a zero moment would mean a vector constant along all occupied dipoles, hence constant by connectivity. The constants are existence bounds. No numerical gap threshold is selected.

Put $C=PG_{LR}P$. The second-moment identity gives
$\sigma^2\ge s_0^2\|C\|_F^2\ge s_0^2v_m^2/4$,
since each nonzero dipole has squared norm two and $v_m\le2\|C\|_F$. Also $\sigma^2\le v_m^2$.

**Energy bounds.** Subtract the common Wilson scalar at fixed phases. Four hopping slots contribute at most $4\cdot6=24$ in norm. The two within-window potentials are nonnegative and together at most $2\cdot6/2=6$. Thus the off minimum $e$ is at least $-24$, and the on spectrum is bounded above by $30+v_m$. Its variance at the off ground is $\sigma^2$. The expectation of the positive operator $(H_{\rm on}-E_{\rm on}I)((30+v_m)I-H_{\rm on})$ gives $\sigma^2\le(30+v_m-e)\Delta_m$. On the orthogonal complement to the off ground the shifted on operator is bounded below by $\gamma-v_m$. For a unit vector with complementary norm $r$ the off-diagonal contribution is bounded below by $-2r\sigma$. Completing the square in $(\gamma-v_m)r^2-2r\sigma$ yields

$$
 \frac{\sigma^2}{54+v_m}\le\Delta_m
 \le\frac{\sigma^2}{\gamma-v_m}\qquad(v_m<\gamma).
$$

The lower bound holds without the smallness condition. Since $v_m\to0$, both denominators are eventually bounded away from zero and above. The same two-sided order survives separate optimization over identical compact phase choices by evaluating each comparison at the other's optimum. The estimates leave monotonicity of the energy gain open.

### 6.1 What the replay computes

| Total cells | Intervening cells | Sites | Cross rank | Maximum absolute dipole interaction $v_m$ |
|---:|---:|---:|---:|---:|
| 9 | 3 | 79 | 6 | 0.05014344463 |
| 12 | 6 | 103 | 6 | 0.004155880844 |
| 15 | 9 | 127 | 6 | 0.0003312713611 |
| 18 | 12 | 151 | 6 | 0.00002584213155 |

The decimals are rounded displays of rational maxima in internal units. They are **not** values of $\Delta_m$. No exponential law was fitted. For each left dipole the greatest right contrast is the range of its potential over the right sites. The code maximizes over these ranges. As a finite check separate from the transfer proof, it inverts the grounded integer Laplacian, verifies the inverse identity, checks a nonsingular six-by-six separator minor and reconstructs the full neutral block from it with integer cross multiplication. The 30 coordinates of each neutral space use differences to a reference site. The chosen M9 ground is the edge $56$ outside both windows.

## 7. What this resolves and what it leaves open

| ID | Decision | Scope |
|---|---|---|
| REL-01 | EXACT | Four closed currents explain the specified PB5 magnitude ambiguity. One binary gate and a single signed difference of stocks resolve that pair in the ideal system. |
| REL-02 | EXACT conditional | Six independent neutral contrasts propagate across every finite chain in the stated family. Their influence attenuates with increasing separation. |
| REL-03 | EXACT conditional | The constructed joint states agree on every single-window observable at preparation and differ in joint energy. |
| REL-04 | EXACT conditional | With identical hard windows and matched links the interacting optimum beats every product and mixture of products. This remains true under common-domain phase optimization. |
| REL-05 | DERIVED | With fixed window sizes the correlation advantage vanishes at quadratic order in the norm of the cross term. |
| REL-06 | OPEN | Energy advantage of an unrestricted composite relative to all physically justified far channels, dynamical persistence, and any breakup barrier. |
| REL-07 | CANDIDATE | Blinded PB5 control experiment. No optical, biological, physical, common-clock or shared-ground-state claim. |

**Proposed next discriminant.** Keep the two fixed-window references, with and without the cross term, and add independently increasing window widths. A useful comparison must control local finite-size changes, identical phases or matched phase optimization, and all distant pairing assignments. A composite claim would require an unrestricted upper witness below a valid far-sector lower certificate after those controls. A path barrier would require a separate path class. For optical work, independently validate the gated operation, the closed null and readout timing before releasing blind labels.

## 8. Provenance and replay

- **P** · [UD portal, Paper II, review draft v1.1.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/papers/UD_PAPER_II_REVIEW_DRAFT_v1.1.1.md), §§2.1–2.2, 3.3 and 5.2–5.3. Algebraic stocks and signs, reference measurement and tree identities. Consulted in the project portal snapshot v189. The binary gate above is a separate intervention.
- **L** · UD Coefficient Provenance Ledger v0.39, Q165–166, Q169–173, project copy. The present gate acts on eight specified incidences. The earlier face-gate result does not certify this new gate. [UD-INT-001 v1.0](https://github.com/ud-tetra/UD/blob/f1d8bbe2383976518e3f091ea9db9351fa23c1bb/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md), §§1–4. Fractions in the proofs normalize amplitudes, invert finite operators, compare forms or bound influence. They do not allocate indivisible transfers. Inherited real coefficients and controls remain frozen for native use pending their own selection laws.
- **Shared Signals** · Signal Selection and Overlap v0.4, §4, SS04-07 and SS04-08. The mediator comparison uses a different carrier, and its generator has the opposite boundary sign convention from §2.
- **S** · [Frequency readout and the cost of endpoint confinement v0.1](../spectral/UD_Spectral_Readout_and_SPH_v0.1.md), §§1, 3–5. The companion [replay](../spectral/) supplies the exact integer trial used only in §4.1.
- **M** · [SPH v0.31 §1](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_MATCHED_PERIODIC_v0.31.md) and [v0.33c §3](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TYPE_MATCHED_v0.33c.md). Recovered v0.33c code composite_v031.py lines 9–22 and matched_sep_v033.py lines 12–19 and applyhard. The latter has SHA-256 3c942811f2f56e6470854649fa537b858d61f1f9b8bbbd1da65147e5c56506b7. Its Green difference, conjugate hopping and hard support specify the baseline.
- **H** · [SPH v0.34 §§7–8](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md). The family with more than nine cells is the extension defined here. The finite torus Hessian certificate is outside this calculation.

**Reproduction.** Unpack the companion archive. Run **python3 -B replay.py** with Python 3.10 or later and SymPy 1.14.0. The program checks SHA256SUMS and compares fresh exact finite calculations with verified.json. Raw integers for principal reported ratios are retained before reduction. Only display fields use decimal approximations. Analytic proofs in §§2–6 cover the interval, arbitrary lengths, variational strictness and asymptotic order. The code checks the stated finite constructions and does not substitute for independent proof review. No instrument run or physical promotion was performed in this study.

**Public copy, 30 December 2026.** Personal file links were removed. The record of release is in the enclosing capture. Proofs and computation are unchanged.
