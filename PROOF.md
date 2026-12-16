# A rank-one mass criterion for planar Newtonian central configurations

## 1. Statement and scope

Fix $N\ge3$. For a column $x$ put $x_{ij}=x_i-x_j$. The **signed fibre** consists of independent complex columns $z,w$ and symmetric, nonzero complex distances $r_{ij}=r_{ji}$, one for each distinct pair, satisfying

$$
r_{ij}^2=z_{ij}w_{ij},\qquad
\sum_i m_i x_i=0,\qquad
x_i=\sum_{j\ne i}m_j\frac{x_{ij}}{r_{ij}^3}\quad(x=z,w),
\qquad z_{21}=w_{21}=r_{12}.
$$

Both signs of each square root are allowed subject to the equations. The last condition fixes complex rotations: reciprocal scaling $(z,w)\mapsto(qz,q^{-1}w)$ preserves the equations before slicing, and exactly $q=r_{12}/z_{21}$ gives the slice since $z_{21}w_{21}=r_{12}^2$.

**Theorem.** Suppose that after relabeling and common positive scaling the fixed positive masses lie in a subfield $K\subseteq\mathbb R$ with an additive nonarchimedean valuation $\nu:K^\times\to\mathbb R$. Write $d_i=\nu(m_i)$. Assume

$$
d_1=d_2=\nu(m_1+m_2)=0,\qquad
d_j>(2N-1)\sum_{i<j}d_i\quad(3\le j\le N). \tag{A}
$$

Then the signed fibre is finite. In particular there are only finitely many collision-free physical planar central configurations up to similarity for these masses. No genericity assumption on the remaining coordinates of the mass vector is implicit.

Indeed, translate the physical center of mass to zero and use $z_i=X_i+\mathrm iY_i$, $w_i=\overline{z_i}$ and positive distances. For positions $Q_i=(X_i,Y_i)$ the physical equation has $\lambda Q_i$ on the left. Taking scalar products with $m_iQ_i$ and summing in pairs gives $\lambda\sum_i m_i|Q_i|^2=\sum_{i<j}m_im_j/r_{ij}>0$. Scaling lengths by $s$ divides the multiplier by $s^3$, so $s=\lambda^{1/3}$ normalizes it. The slice rotation has modulus one. Inertia one, if desired, fixes scale uniquely again. Passing to a further reflection quotient cannot increase the count. Scaling all masses by $c>0$ scales multiplier-one positions and distances by $c^{1/3}$ bijectively, also for signed solutions. Relabeling followed by the unique new slice is likewise harmless.

### What changes from Liu–Liu

K. Liu and Y. Liu [LL], §§2–3, especially Lemma 2, Proposition 3, Lemma 4 and §3.4, supply the curve construction, composite valuation, site and subclass balances, bipartite depth-circulation graph, alternating cycle argument, third side and parallel-edge contradiction. Their Proposition 3 (p. 12, (9)) is **already pointwise**: the first two masses and their sum have value zero and the others have values the separate standard basis vectors of lexicographic $\mathbb Z^{N-2}$. Here finite separation of bounded integer relations replaces independence, and a largest-label argument bounds the accumulated error on an intervening path instead of projecting away other coordinates.

For $N=3$ their mass rank is already one. For $N\ge4$ their independent directions are impossible on rational masses. Every nonzero integer has nonnegative value by repeated addition; two distinct primes of positive value would give $1$ positive value by Bézout. Factorization therefore makes the image of $\mathbb Q^\times$ cyclic or trivial, even in a larger valued field. A common irrational factor cannot help: the values of the rational ratios $m_j/m_1$ would still be the basis vectors. In (A) the mass valuation has rank one; the **composite** valuation below has rank two.

[LL], Theorem 1 and Corollaries 5–6 (pp. 18–20), give generic finiteness: a single homogeneous polynomial suffices off its zero set and restricts nontrivially to each homogeneous hyperplane meeting the positive orthant and each slice fixing two positive masses. Their affine-constraints remark includes affine subspaces of codimension at most two with a positive point and not through zero. After fixing two positive masses, at most the polynomial degree many third values need be excluded **with the rest still generic**. A nonempty Zariski open already implies Euclidean density of good rational points in these rational settings. It does not by itself test the tuples here; we do not claim they lie outside that open or that its complement is the bad locus. The gain is an explicit uniform arithmetic test, not density alone or universal finiteness.

## 2. A curve and a place

Take $k$ to be the algebraic closure of $K$ inside $\mathbb C$. Adjoining all inverse distances gives an affine scheme of finite type over $k$. If it were zero-dimensional, its coordinate algebra would be Artinian and finite-dimensional over $k$, still finite-dimensional after extending to $\mathbb C$. Thus infinitely many complex solutions imply a positive-dimensional reduced irreducible component over $k$. It contains an integral curve: take a finite surjective Noether normalization to affine space and a reduced irreducible component over a line dominating that line (finite maps are closed and preserve dimension of the image). Work in the function field of this curve.

Put $r=r_{12}$, $Z=z_{i1}$ and $W=w_{i1}$ for $i\ge3$. Since $ZW=r_{i1}^2$ and $(Z-r)(W-r)=r_{i2}^2$, both $Z,W$ solve the monic quadratic

$$
T^2-\frac{r_{i1}^2+r^2-r_{i2}^2}{r}\,T+r_{i1}^2=0. \tag{1}
$$

If all distances were constant, these roots would be constant since $k$ is algebraically closed. Body 2 is fixed relative to 1 by the slice, and $x_1=-\sum_i m_i x_{i1}/\sum_i m_i$ fixes both translations. This would give a point, not a curve. Moreover, at **any** place where all distances are units for the curve order, (1) is integral with unit constant term. A root of negative order would make its square the unique term of least order, impossible. The product is a unit, so both roots are units. Centering preserves integrality. Thus a coordinate pole with every distance a unit cannot account for a singularity.

Normalize the projective closure to obtain a smooth projective curve. Each nonconstant distance maps it onto the projective line (the image is closed, irreducible and not a point). **Choose a zero** $P$ of $r_{12}$ if it varies, otherwise a zero of another varying distance. Thus $\operatorname{ord}_P r_{12}\ge0$ and some distance has strictly positive order. This choice matters: (1) alone does not turn an arbitrary pole of a distance into a zero.

Extend $\nu$ to $k$ by the valuation extension theorem. Its values still embed in $\mathbb R$: for an algebraic nonzero element two terms of its minimal polynomial tie for minimum value, so a nonzero integer multiple of its value belongs to the original group. At $P$ the local ring is a discrete valuation ring with residue field $k$. For a uniformizer $t$ set

$$
v(f)=(n,\nu((t^{-n}f)(P))),\quad n=\operatorname{ord}_P f,\qquad v(0)=+\infty.
$$

Leading coefficients multiply. In a sum the smaller order persists, or at equal orders the leading coefficients add or cancel, giving the valuation inequality in lexicographic order. The image is $\mathbb Z\times_{\rm lex}\nu(k^\times)$ by using $t^n c$ for constants $c\ne0$. Put $D_i=v(m_i)=(0,d_i)$. For elements of nonnegative value, $\operatorname{res}$ kills positive curve orders and reduces order-zero leading coefficients modulo the mass valuation. This final residue field may have positive characteristic.

## 3. From sites to a circulation

Adjoin an auxiliary index $0$ with $z_0=w_0=0$. Define symmetric weights

$$
U_{ij}=m_i m_j/r_{ij}\quad(i,j\ne0),\qquad U_{0i}=-m_i z_iw_i,
\qquad \gamma=\max_{U_{ij}\ne0}(-v(U_{ij})).
$$

At any singular place with a distance zero, in particular our chosen $P$, the corresponding ordinary weight gives $\gamma_{\rm first}\ge-\operatorname{ord}_P U_{ij}=\operatorname{ord}_P r_{ij}>0$. Let $E$ be all maximizing pairs. Choose one maximizing weight $U_*$; then $u_{ij}=\operatorname{res}(U_{ij}/U_*)$ is nonzero exactly on $E$. Write $a_{ij}=v(z_{ij})$, $b_{ij}=v(w_{ij})$; both are finite on selected pairs.

For either column $x$, a site is a set of all indices with the same coordinate. At every site $C$,

$$
\sum_{i\in C,\ j\notin C} U_{ij}/x_{ij}=0. \tag{2}
$$

A nonzero $z$-site is a single body because ordinary differences are nonzero. Its ordinary sum is $\sum_{j\ne i,\ j>0}m_im_jw_{ij}/r_{ij}^3=m_iw_i$ by the other column equation. The term from 0 is $-m_iw_i$. The zero site follows by summing over sites, since opposite directions cancel. Interchange $z,w$ for the second column. No division within a site occurs.

Fix a selected $x$-depth $\ell$ and take $\eta$ to be a difference of this value. Partition indices by $v(x_{ij})\ge\ell$, then subdivide each class by $v(x_{ij})>\ell$; ultrametricity gives equivalence relations. Each subclass $D$ is a union of sites. Sum (2) over its sites, cancel internal terms and multiply by $\eta/U_*$. On each nonzero crossing term the value is

$$
(\gamma+v(U_{ij}))+(\ell-v(x_{ij}))\ge0.
$$

Both summands are nonnegative, so reduction gives exactly

$$
\sum_{i\in D,\ j\notin D,\ ij\in E,\ v(x_{ij})=\ell}
u_{ij}\operatorname{res}(\eta/x_{ij})=0. \tag{3}
$$

Within each class choose a base index $s$ and multiply (3) by $q_D=\operatorname{res}((x_i-x_s)/\eta)$ for any $i\in D$. The quotient is integral and changing representative adds positive value. Sum over subclasses. Each depth-$\ell$ edge from $D$ to $F$ receives multiplier $(q_D-q_F)\operatorname{res}(\eta/x_{ij})=1$, not two. Summing over classes gives $\sum_{ij\in E:\,v(x_{ij})=\ell}u_{ij}=0$ once per unordered pair.

Make separate left and right vertex sets of selected $a$- and $b$-depths, with one edge per selected pair joining its two depths. Orient left to right; negating right balances gives conservation. A bridge would give a cut with a single crossing edge, whose nonzero weight would have to vanish by summing conservation on one side. Thus **every edge lies on a simple cycle**: delete it and take a shortest return path between its endpoints. Two distinct parallel edges count as a simple cycle of length two. These arguments work also in characteristic two.

On selected ordinary pairs $v(r_{ij})=\gamma+D_i+D_j$; on selected auxiliary pairs $v(z_j)+v(w_j)=-\gamma-D_j$. Hence

$$
a_{ij}+b_{ij}=2\gamma+2D_i+2D_j,\qquad
a_{0j}+b_{0j}=-\gamma-D_j. \tag{B}
$$

For **every** ordinary pair the first equality holds with $\le$ in place of $=$ by maximality of $\gamma$.

## 4. Finite separation and the path loss

Traverse any simple cycle, assigning sign $+1$ to left-to-right traversals and $-1$ to the others. Write $O,A$ for the sums of signs on ordinary and auxiliary edges, respectively. Write $O_i$ for the signed ordinary incidence at body label $i$ and $A_i$ for the sign of $0i$ if present, zero otherwise. Alternation and cancellation of the two occurrences of each graph vertex in the signed sum of (B) give

$$
O+A=0,\qquad (2O-A)\gamma+\sum_i(2O_i-A_i)D_i=0,
\qquad (2O-A)\gamma_{\rm first}=0.
$$

Thus $2O-A=0$, $3O=0$ and $O=A=0$ **in the integers**. In the second coordinate we obtain

$$
\sum_i c_i d_i=0,\qquad c_i=2O_i-A_i,\qquad |c_i|\le2(N-1)+1=2N-1.
$$

Indeed a simple cycle repeats no edge, even at length two; there are at most $N-1$ ordinary partners and one auxiliary edge per label. All depths are nonnegative by (A). If $j\ge3$ is the largest label with $c_j\ne0$, then $|c_j|d_j\ge d_j>(2N-1)\sum_{i<j}d_i$, exceeding the absolute sum available earlier. Hence $c_i=0$ for every $i\ge3$. Integer parity excludes $A_i=\pm1$ there. Since $A=0$, a cycle with any auxiliary edge uses **both** $01$ and $02$ with opposite signs.

Suppose now a simple cycle is entirely ordinary. Its largest body label $j$ is at least 3 since only one edge can bear the pair $12$. As $O_j=0$, in the cyclic subsequence of edges bearing $j$ some positive $jh$ is followed by a negative $jk$, with $h\ne k$ by distinctness. The intervening path starts at the right depth of $jh$ and ends at the right depth of $jk$. It has even length and no label $j$. Each successive negative/positive pair shares a left depth. Put $q_{st}=d_s+d_t$. Subtracting (B) gives the right-depth increment $(0,2(q_{\rm positive}-q_{\rm negative}))$ for each such pair. Telescoping gives

$$
b_{jk}-b_{jh}=(0,2\delta),\qquad
\delta=\sum_{st\text{ on path}}\operatorname{sign}(st)q_{st},\qquad
|\delta|\le\sum_{st\text{ on path}}q_{st}\le(j-2)S,\quad S=\sum_{i<j}d_i.
$$

The empty path gives zero. Each earlier body has at most $j-2$ distinct earlier partners on the path. This counts body pairs, not visits to depth vertices.

Choose $e=js$ among $jh,jk$ realizing the smaller left depth. Replacing its right depth by the smaller right depth loses at most $(0,2|\delta|)$, regardless of which edge minimizes either depth. Ultrametricity in both columns now gives

$$
\begin{aligned}
a_{hk}+b_{hk}&\ge\min(a_{jh},a_{jk})+\min(b_{jh},b_{jk})\\
&\ge a_e+b_e-(0,2|\delta|)\\
&=2\gamma+(0,2(d_j+d_s-|\delta|))\\
&>2\gamma+2D_h+2D_k.
\end{aligned}
$$

Indeed $d_h+d_k\le S$, so the excess is at least $(0,2(d_j-(j-1)S))>0$ by (A), including $S=0$. This contradicts the upper bound for the third side $hk$ even if unselected. There are no ordinary simple cycles.

## 5. The last two edges

Since $E$ is nonempty and every edge lies on a simple cycle, $01,02$ both occur. Their depth sums are both $-\gamma$. If their left depths differ, their right depths differ in reverse order. Unequal values force equality with the minimum in each difference, giving

$$
2v(r_{12})=\min(a_{01},a_{02})+\min(b_{01},b_{02})
=-\gamma-|a_{01}-a_{02}|.
$$

The absolute value is the ordered-group maximum of a difference and its negative. The right side has strictly negative first coordinate even if the left depths differ only in the second coordinate, contrary to $\operatorname{ord}_P r_{12}\ge0$. Thus the two edges are parallel. Any simple cycle using one must use both. They exhaust degree two at both endpoints in that cycle, so connectedness leaves no other edge in it. Every further selected edge, even in another component, would itself lie on a simple cycle, neither ordinary nor possible with auxiliaries. Therefore $E=\{01,02\}$.

At their common left depth $a$, index 0 is outside the strict subclass of 1. With $\eta=z_1$, the $10$ term of (3) is exactly $u_{01}\ne0$. Thus 2 must belong to that subclass, or there would be no other term. Consequently $v(z_{12})>a=v(z_2)$ and $\operatorname{res}(z_1/z_2)=1$. The right column gives $\operatorname{res}(w_1/w_2)=1$ likewise. The depth balance gives $u_{01}+u_{02}=0$. The minus signs in the quotient of auxiliary weights cancel:

$$
-1=\frac{u_{01}}{u_{02}}=\operatorname{res}\left(\frac{m_1}{m_2}\frac{z_1}{z_2}\frac{w_1}{w_2}\right)
=\operatorname{res}(m_1/m_2).
$$

Hence $\operatorname{res}((m_1+m_2)/m_2)=0$, impossible for a unit since $\nu(m_1+m_2)=\nu(m_2)=0$. This uses no division by 2 or 3 in residues and works in every residue characteristic, including 2. For the rational 2-adic valuation two units always sum to a nonunit, so (A) there is empty. This proves the theorem.

## 6. Explicit families

Set $e_1=e_2=0$ and $e_j=(2N)^{j-3}$ for $3\le j\le N$. Geometric summation gives

$$
(2N-1)\sum_{i<j} e_i=(2N)^{j-3}-1=e_j-1\quad(j\ge3).
$$

**Corollary 1 (Euclidean density with certificates).** For each $N\ge3$ the positive rational tuples satisfying (A) for some prime are Euclidean-dense in $\mathbb R_{>0}^N$. For **every** rational homogeneous hyperplane $H$ meeting that orthant, such tuples lying on $H$ are relatively Euclidean-dense in $H\cap\mathbb R_{>0}^N$. One prime and one labeling suffice throughout each construction, independently of the target and tolerance.

**Proof.** To approximate $y>0$ with prescribed order $e\ge0$ and nonzero unit residue $u$ modulo $p$, choose arbitrarily large positive $q$ prime to $p$, for instance $q=1+kp$. Take the integer $a$ nearest $qy$ in the progression

$$
a\equiv p^e u q\pmod{p^{e+1}}.
$$

Then $|a/q-y|\le p^{e+1}/(2q)$, so eventually $a/q>0$. Its order is exactly $e$ and the residue after dividing by $p^e$ is $u$. In the ambient orthant use $p=3$, orders $e_i$ and residues 1 independently. The first two units sum to a unit, and every separation margin is one.

On $H$ clear denominators to write $\sum_i c_i m_i=0$ with integer coefficients not all zero. A positive point forces both signs. Relabel so $c_1>0>c_2$, and take any odd prime not dividing $c_1c_2(c_2-c_1)$; only finitely many primes are excluded. Approximate coordinates $1,3,\ldots,N$ of any positive target on $H$ as above with orders $e_i$ and unit residues 1. Set

$$
m_2=-\frac{c_1 m_1+\sum_{j\ge3}c_j m_j}{c_2}.
$$

The dependent error is at most $\sum_{i\ne2}|c_i|\,|m_i-y_i|/|c_2|$, so all coordinates converge and become positive. Modulo $p$, $m_2/m_1\equiv-c_1/c_2$ is neither zero nor $-1$. Thus $m_2$ and $m_1+m_2$ are units, proving (A). This includes $m_2=m_1+m_3$ and $m_1=m_2$ at 3, and $m_1+2m_2=3m_3+m_4$ at 5 after relabeling. It does not cover arbitrary simultaneous relations: three forced equal masses preclude (A). Nor does density imply finiteness at limit points.

**Corollary 2 (polynomial mass curves).** For each $N\ge3$ and each $\epsilon\in\{0,1\}$ take

$$
m_1=1,\qquad m_2=1+\epsilon T,\qquad m_j=T^{e_j}\quad(3\le j\le N).
$$

The signed fibre is finite for every complex $T$ transcendental over $\mathbb Q$, and for every positive rational $T$ with $\operatorname{ord}_p(T)>0$ at some odd prime $p$. In particular the physical conclusion holds for all positive real transcendental parameters and those rational parameters. For each curve at most finitely many admissible complex parameters have infinite signed fibre, where admissibility means no mass and no total mass vanishes.

**Proof.** For positive transcendental $T$, identify $\mathbb Q(T)$ with a rational function field and use order at zero in its indeterminate, not evaluation at the real parameter. The first two masses and their sum have order zero, and the other orders are $e_j$. For the specified rational $T$ use the indicated prime: $1+\epsilon T$ and $2+\epsilon T$ are units and all later depths are multiplied by the same positive $\operatorname{ord}_p(T)$. Apply the theorem.

For the complex assertion let $R=\mathbb Q[T,1/((\prod_i m_i)\sum_i m_i)]$ and let $B$ be the finite-type $R$-algebra of the sliced equations with distances inverted. Embedding $\mathbb Q(T)$ in $\mathbb C$ by a positive transcendental value gives a finite fibre by the preceding argument. A finite-type algebra over an algebraically closed field with finitely many points is finite-dimensional (Nullstellensatz and the Artinian criterion), including possible nilpotents. Since a vector space basis persists under field extension, $B\otimes_R\mathbb Q(T)$ is finite-dimensional. Every transcendental complex specialization is another such field extension, proving that part.

Each of finitely many algebra generators therefore satisfies a monic relation over $\mathbb Q(T)$ by linear dependence of its powers. Invert a common nonzero polynomial to clear coefficient denominators and further nonzero factors killing any discrepancies in $B$ that vanish in the generic localization. The relations are now monic over the localized base. Monomials with each exponent below its relation degree span the algebra as a module. If the generic algebra is zero, clear $1=0$ instead. All admissible specializations outside the finitely many roots of the inverted polynomial thus have finite fibre. This is not a list of exceptions and does not decide $T=1$. An ambient generic open alone need not meet a prescribed curve.

## 7. Context and bibliography

Hampton–Moeckel treat four bodies; Hampton–Jensen treat **spatial** five-body configurations. Albouy–Kaloshin give planar five-body finiteness with a possible codimension-two exception. Jensen–Leykin use tropical mass valuations for generic five-body finiteness. Moczurad–Zgliczyński give computer-assisted counts for particular exceptional five-body cases. Tomar, Chen–Tong and Liu–Liu report physical planar five-body finiteness for all positive masses; **Chen–Tong's Theorem 1.1 assumes the computational statements of Appendix A**. Physical finiteness alone need not imply finiteness of the entire signed fibre.

Chang–Chen reduce planar six-body diagrams and mass relations. Chen–Tong's six-body paper (Theorem 1.1, Corollary 1.2, §6) confines first limits and obtains generic physical finiteness off the stated exceptional union using classification and computational inputs. Necessary mass loci do not establish existence of an infinite family. These are attributions, not independent validations of those computations. None of these finiteness results is needed as a black box above.

- M. Hampton and R. Moeckel, *Finiteness of relative equilibria of the four-body problem*, Invent. Math. 163 (2006), 289–312. [DOI](https://doi.org/10.1007/s00222-005-0461-0).
- M. Hampton and A. Jensen, *Finiteness of spatial central configurations in the five-body problem*, Celest. Mech. Dyn. Astron. 109 (2011), 321–332. [DOI](https://doi.org/10.1007/s10569-010-9328-9).
- A. Albouy and V. Kaloshin, *Finiteness of central configurations of five bodies in the plane*, Ann. of Math. 176 (2012), 535–588. [DOI](https://doi.org/10.4007/annals.2012.176.1.10).
- A. N. Jensen and A. Leykin, *Smale's 6th problem for generic masses*, [arXiv:2301.02305](https://arxiv.org/abs/2301.02305) (2023), Journal of Experimental Mathematics 1 (2025), 306–314. [DOI](https://doi.org/10.56994/jxm.001.002.006).
- K.-M. Chang and K.-C. Chen, *Toward finiteness of central configurations for the planar six-body problem by symbolic computations*, [I. Determine diagrams and orders](https://doi.org/10.1016/j.jsc.2023.102277), J. Symbolic Comput. 123 (2024), 102277; [II. Determine mass relations](https://doi.org/10.1137/24M1716070), SIAM J. Appl. Dyn. Syst. 24 (2025), 2369–2404.
- M. Moczurad and P. Zgliczyński, *Central Configurations with Unequal Masses: Finiteness in Several Exceptional Cases of Five Bodies*, [arXiv:2601.01165v2](https://arxiv.org/abs/2601.01165v2).
- T. S. Tomar, *Smale's sixth problem for five bodies in the plane, with a proof formalized in Lean*, [arXiv:2610.13100v2](https://arxiv.org/abs/2610.13100v2), Theorem 1.1.
- Z. Chen and Z. Tong, *Finiteness of planar central configurations of five bodies for all positive masses: On Smale's sixth problem*, [arXiv:2610.16107v4](https://arxiv.org/abs/2610.16107v4).
- Z. Chen and Z. Tong, *Generic finiteness of planar six-body central configurations: Part I, exceptional-mass first limits* (PDF title), [arXiv:2610.23329v1](https://arxiv.org/pdf/2610.23329v1).
- K. Liu and Y. Liu, *Finiteness of planar central configurations of five bodies with positive masses*, [arXiv:2610.28168v1](https://arxiv.org/abs/2610.28168v1), Theorems 1.2 and 10.1.
- [LL] Kefeng Liu and Yangshanshan Liu, *Generic finiteness of planar central configurations in the Newtonian N-body problem*, [arXiv:2612.21783v1](https://arxiv.org/abs/2612.21783v1), December 14, 2026.
