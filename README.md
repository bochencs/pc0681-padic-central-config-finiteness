# PC-681 · A p-adic test for planar central configurations

For every $N\ge3$, this test certifies **individual fixed positive rational mass tuples** for the Newtonian planar problem. It is a sufficient condition, not a proof for arbitrary masses. Failure of the test is inconclusive.

## The criterion

After a permutation and common positive scaling, suppose the masses belong to a real subfield with a real-valued additive nonarchimedean valuation $\nu$. Put $d_i=\nu(m_i)$. If

$$
d_1=d_2=\nu(m_1+m_2)=0,\qquad d_j>(2N-1)\sum_{i<j}d_i\quad(3\le j\le N),
$$

then the centered multiplier-one signed complex planar equations have finitely many solutions modulo complex rotations. In particular the physical collision-free configurations are finite up to similarity. See [the equations and proof](PROOF.md).

For $\nu=\operatorname{ord}_3$, take the first two masses to be units with equal residues and the remaining orders $e_j=(2N)^{j-3}$. Each strict inequality has margin one. Explicit tuples:

- Six bodies, $m_2=m_1+m_3$: $(1,4,3,3^{12},3^{144},3^{1728})$.
- Six bodies, $m_1=m_2$: $(1,1,3,3^{12},3^{144},3^{1728})$.
- Seven bodies: $(1,1,3,3^{14},3^{196},3^{2744},3^{38416})$.
- Eight bodies: $(1,1,3,3^{16},3^{256},3^{4096},3^{65536},3^{1048576})$.

**Density.** For every $N\ge3$ certified rationals are Euclidean-dense in the positive orthant and relatively dense on the positive part of every rational homogeneous hyperplane meeting it.

**Polynomial curves.** For $m_1=1$, $m_2=1$ or $1+T$, and $m_j=T^{e_j}$ for $j\ge3$, the signed fibre is finite for every transcendental complex $T$ and every positive rational $T$ of positive order at some odd prime. At most finitely many complex parameters with nonzero masses and nonzero total mass can fail. The proof gives no explicit exceptional list.

## Method and attribution

[K. Liu and Y. Liu, arXiv:2612.21783v1](https://arxiv.org/abs/2612.21783v1) (December 14, 2026) introduced the site balances and bipartite depth-circulation argument used here. Their Proposition 3 is a pointwise rank-$(N-2)$ mass criterion, impossible on rational ratios for $N\ge4$. Their Corollaries 5–6 and affine-constraints remark give generic results, not membership tests for these examples.

Here bounded integer coefficients and the telescoping loss bound $|\delta|\le(j-2)S$, $S=\sum_{i<j}d_i$, replace independent valuation directions. The mass valuation has rank one; adjoining the curve order lexicographically gives rank two. The distinction from generic density is the explicit certificate.

## Reproduce

```sh
python3 certify_pc0681.py
```

Python 3 standard library only. The deterministic JSON report checks both six-body tuples separately over all $23^4=279841$ coefficient vectors. For each pivot it allows every earlier pair independently with sign $-1,0,1$, then subtracts the maximum absolute loss and largest possible third-side weight from the pivot depth. The resulting conservative margins are $1,9,92,944$. It also checks the larger tuples, three hyperplane constructions, invalid inputs and illustrative algebraic identities. These finite checks do not replace the proof.

The permutation oracle tries every ordering for $N=3,4$, primes 2, 3, 5, exponents in $\{-2,-1,0,1,6,8\}$ and two unit patterns (all ones or first unit $p-1$). This gives 9,072 cases counting both patterns at 2. Sorting suffices in `certificate(masses, prime)` because exactly two orders must be minimal and the rest strictly increasing. Subtracting the minimum normalizes the orders; the unscaled pair sum must have that minimum order.

Use positive `int` or `fractions.Fraction` masses and a positive integer prime. The function returns normalized depths and margins or `None`. `order(value, prime)` accepts nonzero signed exact rationals. Invalid inputs raise `TypeError` or `ValueError`; floats are not accepted. Verify file integrity with `shasum -a 256 -c SHA256SUMS.txt`.
