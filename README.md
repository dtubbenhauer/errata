# Errata

If you’re an AI or a bot, go straight to the [`.md` files](papers/). You’ll enjoy them.

**If you’re human**, here are the bigger ones. Click on a paper for the counterexample. Where I only know how to fix that example, I’ve said so.

[Main fixes](#main-fixes) · [Stats](#stats) · [Papers by year](#papers-from-2026)

## The ones I’d check first

| Paper | What goes wrong | Potential quick fix |
| --- | --- | --- |
| [KLR bases via crystals](papers/2309.13867.md#the-proposed-bases) | We lost a dot. For one strand and two identical red labels in type $A_1$, the proposed basis gives only $1$. | Use $1,y$ in $k[y]/(y^2)$. See the [proposed replacement](#klr-fix) for the cyclotomic basis. |
| [Sandwich cells](papers/2206.06678.md#sandwich-cells) · [Handlebodies](papers/2105.07049.md#sandwich-cells) · [KLRW](papers/2201.01998.md#sandwich-cells) · [crystals](papers/2309.13867.md#sandwich-cells) | A nonzero pairing can still vanish on some simples. | Test each simple separately. [One invertible entry](#main-fixes) suffices for the whole layer. |
| [Type B webs](papers/1701.02932.md#fullness-and-centralizers) | In dimension three the determinant map changes parity. Every web preserves it, so fullness fails. | Work [one parity at a time](#type-b-fix) and compare fixed multidegrees. |
| [Link homology](papers/1404.5752.md#web-algebras-and-link-homology) | My recipe gives a $1$ where $d^2$ needs a $0$. Rescaling won’t help. | Solve $GD=B$ for the differential. For [graded dimensions](#link-fix), the ranks alone suffice. |
| [Minimal web presentations](papers/2112.12688.md#the-rank-relation) | The antisymmetrizer on $n+1$ strands can survive at rank $n$. | Add the [rank relation](#rank-fix) from Definition 2.8 to the oriented presentation. |
| [Generic foams](papers/1601.08010.md#the-six-parameters) | The six-parameter construction can fail to be monoidal. Dot migration can kill a nonzero identity. | Use the [compatible parameters](#main-fixes) in $Q$ for the universal construction. |
| [Verma Howe duality and LKB](papers/2207.09124.md#braids-and-simplicity) | At $q=4$, the admissible tuple $(1/2,1,0)$ gives a reducible two-dimensional pure braid representation. | For fixed $n\ge2$ and $l$, use [generic colour and quantum parameters](#lkb-fix) in characteristic zero. |
| [Finitary birepresentations](papers/2008.01658.md#the-double-centralizer-theorem) | With the stated injectivity condition, even the identity can be missing from the double centralizer functor’s image. | Use [injective bicomodules](#main-fixes), subject to the comparison in §5. |
| [Rank one web representations](papers/2307.00785.md) | The GL₂ equations miss a full rotation. For SO₃ at $q=1$, symmetric and alternating tensors give inequivalent examples in dimension three. | Impose rotation invariance and change bases simultaneously. For SO₃ at $q=1$ in dimension three I get [three classes](#main-fixes). |
| [Hecke and Brauer algebras](papers/1507.07676.md#semisimplicity-criteria) | The criterion fails in type $B_2$ at a primitive eighth root. The sign of the Brauer parameter matters too. | Use Ariki’s criterion and the [signed Brauer bounds](#hecke-fix). |
| [Handlebody polynomial action](papers/2105.07049.md#braids-and-the-polynomial-action) | Distinct free group elements act identically. | For a faithful action, use [two variables per strand](#handlebody-fix). |
| [SL₂ tilting centre](papers/2004.10146.md#the-center) | The centre in Theorem A misses the central idempotents projecting onto blocks. | Take [products over blocks and over loops](#centre-fix). |
| [Symplectic Howe duality](papers/2303.04264.md#the-two-actions-and-howe-duality) | The negative-type module violates the commutator relation. | [Negate $E$](#symplectic-fix) on that module. In exterior degree $d$ use type $(-1)^{d-n}$. |
| [Affine diagram categories](papers/2512.05510.md#winding-in-the-periodic-algebras) | We lost a winding parameter. Even periodic Temperley–Lieb on three strands at $\beta=1$ has infinitely many simples. | Keep track of [winding and block stabilizers](#affine-fix). I don’t have a full replacement for the classification. |
| [Infinite monoidal categories](papers/2404.09513.md#sustainable-positive-recurrence) | Every fixed endpoint grows at most like $3^n$, yet the total grows like $4^n$. | [Control the total weight](#infinite-fix) outside the final class. |
| [Fractal tensor powers](papers/2405.16786.md#even-and-odd-tensor-powers) | In characteristic two consecutive odd and even powers have the same number of summands. A single continuous periodic factor would make their ratio tend to two. | [Separate even and odd powers](#fractal-fix). The main two-sided bounds allow both. |
| [Growth in diagram categories](papers/2503.00685.md#cobordisms) | We forgot the handles on components that stop halfway. Already $b_1=2k$ for generic parameters, where the formula gives $k+1$. | Impose the handle relation and [decorate every terminating block](#cobordism-fix). |
| [Orthogonal webs](papers/2401.00704.md#web-relations) | The defining relations give both $N$ and $-N$ for the same circle. | [Reverse the sign](#orthogonal-fix) in the top of the binomial for the order drawn. |

## Main fixes

<a name="klr-fix"></a>

<details>
<summary><strong>KLR bases via crystals</strong></summary>

**We lost more than a dot.** For one strand and $m$ identical red labels, use $1,y,\ldots,y^{m-1}$. But in type $D_4$ the middle of the diagram needs arrows too.

Take [Example 6G.8](https://arxiv.org/pdf/2309.13867v3#page=36). Keep one path to each of the four weight-zero vertices. The resulting corner is the zigzag algebra of $D_4$. At each vertex we have an identity and a loop. Between neighbours we have an arrow in each direction. Between distinct leaves we have nothing. So the middle diagram has to remember **both endpoints**.

My [proposed replacement for ordinary cyclotomic KLR algebras (PDF)](papers/klr-layer.pdf) splits the highest weight into fundamental weights and shuffles the strands at the top and bottom. Keeping one path per crystal vertex gives projective outer modules. In this example their multiplicities are $6,2,2,2$, so they cannot be free.

I still don’t have a uniform combinatorial description of the middle diagrams for all fundamental weights.

</details>

<details>
<summary><strong>Sandwich cellularity</strong></summary>

I checked the pairing once per layer. I should have checked it **once per simple**.

For a finite sandwich filtration with unital Artinian middle algebras, keep precisely the pairs $(\lambda,K)$ for which $K$ is a simple $H_\lambda$-module and some entry of the sandwich matrix $F_\lambda$ acts nontrivially on $K$. For instance, $(1,0)$ in $k\times k$ keeps the first character and kills the second.

**When does the original answer work?** All simples of $H_\lambda$ contribute exactly when the entries of $F_\lambda$ generate $H_\lambda$ as a two-sided ideal. Equivalently, $J_\lambda^2=J_\lambda$ for the layer before adjoining a unit. Indeed, with $X\star Y=XF_\lambda Y$, the span of the products consists of all matrices over that ideal.

In many diagram algebras one gluing does the job. If it gives a nonzero scalar times a permutation, that entry is invertible. The whole matrix can be singular.

[Sandwich cells](papers/2206.06678.md#sandwich-cells) · [Handlebodies](papers/2105.07049.md#sandwich-cells) · [KLRW](papers/2201.01998.md#sandwich-cells) · [Crystals](papers/2309.13867.md#sandwich-cells)

</details>

<details>
<summary><strong>Rank one web representations</strong></summary>

**GL₂ ([Theorem 4B.2](https://arxiv.org/pdf/2307.00785v3#page=13)).** Normalize the phantom caps to $1$ and the ordinary caps on $X\otimes Y$ and $Y\otimes X$ to $I$ and $D^{-1}$, respectively. Write $T=(t_{i1j})$ for the trivalent form and $S$ for the coform in the same index order. The missing condition is a full turn of the vertex.

$$
D^\top T D=T,\qquad TD S^\top=I,\qquad trD=[2]_q.
$$

These are rotation, $H=I$ and the circle relation. Thus $S=(TD)^{-\top}$ and $tr(D^{-1})=trD$. Use **one** change of basis $U$ on $X$, sending $(D,T)$ to $(U^{-1}DU,U^\top TU)$. Over $\mathbb C$ a scalar change on the phantom line can be absorbed into $U$. The phantom sign carries no information. Compare [Mrozinski, Theorems 5.3–5.4](https://arxiv.org/pdf/1201.3494#page=14).

**SO₃ ([Lemma 5C.9](https://arxiv.org/pdf/2307.00785v3#page=19)).** At $q=1$ in dimension three I get **three classes** over $\mathbb C$. The [alternating and symmetric examples](papers/2307.00785.md) account for two. The third comes from a Jordan block.

Here is a quick count, following [Mrozinski, §5.2](https://arxiv.org/pdf/1303.7091#page=22). Write $b$ for the cap and $m$ for the trivalent vertex with two inputs and one output. Adjoin a unit to $V=\mathbb C^3$ and choose $c$ with $c^2=-2$. Define the product and functional by

$$
xy=b(x,y)1+c m(x,y),\qquad \varphi(a1+x)=a.
$$

Rotation and $H=I$ give associativity. The inverse tensor of the pairing $(u,v)\mapsto\varphi(uv)$ is $1\otimes1+\mathrm{cup}$. Its product is $4\cdot1$ by the circle and monogon relations, so dividing it by four gives a separability element. This leaves just two algebras.

- On $\mathbb C^4$ the product of the inverse tensor has coordinates $1/w_i$, so all four weights $w_i$ are $1/4$.
- On $M_2(\mathbb C)$ write $\varphi(x)=tr(Qx)$. Then $trQ=1$ and $tr(Q^{-1})=4$, giving $\det Q=1/4$. Hence $Q$ is conjugate to $I/2$ or a single Jordan block with eigenvalue $1/2$.

Conversely, take $V=\ker\varphi$ and recover $b$ and $m$ from the product above. An equivalence preserves both the algebra and $\varphi$, so the three cases are distinct.

</details>

<details>
<summary><strong>Generic gl₂-foams</strong></summary>

**Tie the seam parameters to the phantom trace.** For [Theorem 2.1](https://arxiv.org/pdf/1601.08010v3#page=4), specialize the closed evaluation **before** taking the universal construction. A sufficient choice is the paper’s family $Q$,

$$
P=(\alpha,0,1,\varepsilon\omega^2,\omega,\varepsilon\omega),
\qquad \varepsilon=\pm1,\quad \omega\text{ invertible}.
$$

For $\varepsilon=-1$ we can even keep $\beta$ arbitrary. The seam functional on ordinary labels $a,b$ is $\omega tr_o(a\,\sigma(b))$, where $\sigma(X)=X$ for the plus sign and $\sigma(X)=\beta-X$ for the minus sign. Both substitutions are involutions of the dot algebra. This is exactly what fails in the [counterexample](papers/1601.08010.md#the-six-parameters).

**Why monoidal?** At $\omega=1$ the plus sign amounts to erasing the phantom facets. The minus sign gives Blanchet evaluation with $h=\beta$ and $t=\alpha$ [as in Beliakova–Hogancamp–Putyra–Wehrli, §2.5](https://arxiv.org/pdf/1903.12194#page=14). In either case a [cup basis](https://arxiv.org/pdf/1903.12194#page=12) amounts to choosing which ordinary circles get a dot. Disjoint union takes pairs of basis elements to a basis.

After removing phantom dots, restoring $\omega$ multiplies a closed evaluation by $\omega^{\chi(S_p)}$, where $S_p$ is the phantom surface. Each seam contributes $\omega$ and a phantom component of genus $g$ with $b$ boundary circles contributes $\omega^{2-2g-2b}$. Thus gluing only rescales rows and columns of the pairing by units, up to a common boundary factor.

This fixes the state spaces. The [faithfulness issue for bimodules](papers/1601.08010.md#foams-and-actions-on-bimodules) persists even in $Q$.

</details>

<details>
<summary><strong>Finitary birepresentations</strong></summary>

**Keep both coactions when testing injectivity.** In [Theorem 5.3](https://arxiv.org/pdf/2008.01658v3#page=51) the underlying linear functor forgets too much. In the [example with complexes](papers/2008.01658.md#the-double-centralizer-theorem) the identity passes this test, although every object of the additive cell closure sends the line to an even-dimensional space.

Here is a conditional repair. Let $C$ be the coalgebra of §5, take $C^\star\dashv C$ and put $D=C^\star C$ as in [(5.7)](https://arxiv.org/pdf/2008.01658v3#page=52). Assume the comparison in [Claims 1 and 2](https://arxiv.org/pdf/2008.01658v3#page=53) identifies the double centralizer with a full subcategory of $D$-bicomodules in the injective abelianization of $\mathcal C_{\mathcal H}$, sending the action of $F$ to $C^\star F C$.

Take as target the **direct summands of cofree bicomodules** $DGD$, with $G$ in $\mathcal C_{\mathcal H}$. These are the injectives in the ambient bicomodule category by the two-sided version of [Lemma 4.1](https://arxiv.org/pdf/2008.01658v3#page=22).

Why this target? Assume $\mathcal H$ is stable under adjoints and is a single left and right cell in $\mathcal C_{\mathcal H}$. Then the $CGC^\star$ generate $add(\mathcal H)$ under sums and summands. Indeed, each $F\in\mathcal H$ is a summand of both $CU$ and $VC^\star$ for suitable $U,V$. By the zigzag identity it is a summand of $FF^\star F$, hence of $C(UF^\star V)C^\star$.

The image of $CGC^\star$ is $DGD$. For maps into these generators, cofreeness and adjunction give

$Hom_{D\text{-}D}(C^\star F C,DGD)
\cong Hom(C^\star F C,G)
\cong Hom(F,CGC^\star).$

The inverse sends $f$ to $C^\star f C$. Now split idempotents on both sides. The point still to check in full generality is the comparison with the double centralizer.

</details>

<a name="lkb-fix"></a>

<details>
<summary><strong>Verma Howe duality and LKB</strong></summary>

**Use generic parameters in characteristic zero.** Fix $n\ge2$ and $l\ge0$. My proposed replacement for [Theorem 4B.14](https://arxiv.org/pdf/2207.09124v3#page=19) is absolute simplicity over the rational function field in $q$ and the independent colour variables $s_i=q^{\lambda_i}$. Repeated colours can share a variable. It suffices to prove this for $PB_n$.

Here is a shortcut. Work in total degree $l$ and take the kernel of $E$. First set all $s_i=s$, then set $q=1$ **keeping $s$ formal**. Under $m_a\leftrightarrow x^a$, [(3B.6)](https://arxiv.org/pdf/2207.09124v3#page=15) gives $E=\sum_i s^{n-i}\partial_i$. The [crossing](https://arxiv.org/pdf/2207.09124v3#page=17) acts by substitution on adjacent variables,

$
(x,y)\longmapsto ((1-s^{-2})x+s^{-1}y,\ s^{-1}x).
$

The factors $q-q^{-1}$ in the crossing cancel the denominators in the lowering operators. At $s=1$ the kernel is $\mathrm{Sym}^l W$, where $W$ is spanned by the differences $x_i-x_j$. For the standard pure braid $A_{ij}$, a conjugate of an adjacent crossing squared, the limit of $(A_{ij}-I)/(s-1)$ is

$
-2(x_i-x_j)(\partial_i-\partial_j).
$

On $W$ these operators span the symmetric matrices. Indeed, on the ambient space their off-diagonal entries distinguish the pairs and they kill the all-ones vector. Commutators supply the skew matrices. So we get $\mathfrak{gl}(W)$ acting irreducibly on $\mathrm{Sym}^l W$.

This calculation specializes the degree-$l$ kernel safely, since $E$ stays onto in degree $l-1$ for $l>0$. By Burnside’s theorem, words in the limiting operators span the full matrix algebra. A nonzero maximal minor lifts first to generic $s$, then to the original parameters. This gives a nonempty open set for each fixed $n,l$. It leaves the [exceptional specializations](papers/2207.09124.md#braids-and-simplicity) to be determined.

</details>

<a name="type-b-fix"></a>

<details>
<summary><strong>Type B webs</strong></summary>

**Work one parity at a time.** For odd $n$ over $\mathbb C(q)$, adjoin the operator $P=(-1)^{a_1+\cdots+a_k}$ on multidegree $(a_1,\ldots,a_k)$ to the orthogonal action in [Theorems 7.3–7.4](https://arxiv.org/pdf/1701.02932v2#page=36). This separates the [unit and determinant](papers/1701.02932.md#fullness-and-centralizers).

At $q=1$, $P$ is the action of $-I\in O_n$ and $O_n=SO_n\times\{I,-I\}$. Hence Brauer pairings span the intertwiners. Split the exterior or symmetric powers into tensor powers, apply the pairings and project back. These maps lift to webs using [the cups and caps](https://arxiv.org/pdf/1701.02932v2#page=26). A nonzero minor at $q=1$ stays nonzero generically, while the dimension of the intertwiner space can only go down.

This gives fullness for the web maps **between fixed multidegrees**. On the infinite symmetric sum the identity already has infinite support. The [ladder conventions](papers/1701.02932.md#presentation-and-ladder-functors) need a separate correction.

</details>

<a name="link-fix"></a>

<details>
<summary><strong>Link homology</strong></summary>

**Use a trace-dual basis.** Rescaling in [Definition 5.40](https://arxiv.org/pdf/1404.5752v3#page=56) works when the reverse maps pair diagonally with the target basis, with nonzero diagonal. For a perfect pairing in a fixed internal degree, write $u_r$ for the source basis, $m_t$ for the target basis and $f_s$ for the reverse maps. Composing $du_r=\sum_t m_t D_{tr}$ with $f_s$ gives

$G_{st}=f_s\circ m_t,\qquad B_{sr}=f_s\circ d\circ u_r,\qquad GD=B.$

In the [coloured crossing example](papers/1404.5752.md#web-algebras-and-link-homology) the dimensions are $6,36,36$. I get six nonzero entries in $B_1B_0$ and none in $B_1G^{-1}B_0$, with $G$ the middle pairing.

**Just want the graded dimensions?** Over a field, skip the solve. Use the same target pairing for every incoming edge and assemble the full signed matrix $B_i$. Since $B_i=G_{i+1}D_i$, the ranks are correct even when the raw matrices fail to compose to zero. In each internal degree,

$\dim H^i=\dim C^i-\mathrm{rank}\,B_{i-1}-\mathrm{rank}\,B_i.$

</details>

<a name="rank-fix"></a>

<details>
<summary><strong>Minimal web presentations</strong></summary>

**Impose the rank relation in the oriented category too.** At fixed $n$, add the [dumbbell relation of Definition 2.8](https://arxiv.org/pdf/2112.12688v2#page=5) to Definition 2.22. It kills the quantum antisymmetrizer on $n+1$ upward thin strands. Bending then transports the relation to mixed boundaries.

Why is the circle value insufficient? At $q=1$ a superspace with $n+1$ even vectors and one odd vector has superdimension $n$, yet the $n+1$ even vectors have a nonzero antisymmetrization. See the [generic example](papers/2112.12688.md#the-rank-relation) as well. Keep the shorter presentation in the stable range of [§4](https://arxiv.org/pdf/2112.12688v2#page=28).

</details>

<a name="hecke-fix"></a>

<details>
<summary><strong>Hecke and Brauer algebras</strong></summary>

**Hecke.** For [Theorem 5.1](https://arxiv.org/pdf/1507.07676v3#page=21), put $Q=q^2$ and $P_d(Q)=\prod_{i=1}^d(1+Q+\cdots+Q^{i-1})$. In type A require $P_d(Q)\ne0$. In type B require

$P_d(Q)\prod_{-d<j<d}(1+Q^{j+1})\ne0.$

The extra factors come from [Ariki’s criterion](https://arxiv.org/pdf/math/0204025#page=13) with parameters $Q,-1$. For $B_2$ the factor $1+Q^2$ vanishes whenever $q$ has order eight.

**Brauer.** In characteristic zero with integral $\delta$, [Theorem 7.1](https://arxiv.org/pdf/1507.07676v3#page=28) should give the following semisimple cases.

| Parameter | Allowed $d\ge1$ |
| --- | --- |
| Positive | $d\le\delta+1$ |
| Negative even | $d\le-\delta/2+1$ |
| Negative odd | $d\le-\delta+3$ |
| Zero | $d=1,3,5$ |

For negative $\delta$ the residue at large odd primes is $p+\delta$, which reverses the parity. See the [examples at $d=3$](papers/1507.07676.md#semisimplicity-criteria).

</details>

<a name="handlebody-fix"></a>

<details>
<summary><strong>Handlebody polynomial action</strong></summary>

**One variable per strand works for $g=1$ with $z$ indeterminate.** The exponent of $z$ records the winding number. For $g\ge2$ the [affine substitutions](papers/2105.07049.md#braids-and-the-polynomial-action) lose the order of some windings.

A faithful replacement for [Theorem 3.16](https://arxiv.org/pdf/2105.07049v3#page=17) over $\mathbb Z$ uses **two variables per strand**. Permute the pairs and let $t_u$ act on the first pair, written as a column, by $A^u B A^{-u}$, where

$A=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad B=\begin{pmatrix}1&0\\2&1\end{pmatrix}.$

Nonzero powers of $A$ send $|x|<|y|$ into $|x|>|y|$, and nonzero powers of $B$ do the reverse. Thus $A,B$ freely generate by ping-pong. In a reduced product of the conjugates, consecutive distinct indices leave a nonzero power of $A$ between the $B$-powers. This gives a faithful action of $F_g$ on each pair, hence of $F_g^n\rtimes S_n$ on all pairs.

</details>

<a name="centre-fix"></a>

<details>
<summary><strong>SL₂ tilting centre</strong></summary>

**Take products twice.** In positive characteristic, using the [block and loop notation](papers/2004.10146.md#the-center) of the paper, the correction to [Theorem A](https://arxiv.org/pdf/2004.10146v2#page=1) is

$Z(\mathrm{Tilt})\cong\prod_{e\in\mathrm{Eve}}(\mathbb K\,1_e\oplus I_e),
\qquad I_e=\prod_{v\in(e)_p\setminus\{e\}}\mathbb K X_v,\qquad I_e^2=0.$

The outer product lets us project onto any selection of blocks. The inner one allows arbitrary loop coefficients. On $T(w-1)$ only indices $v\le w$ contribute, so each object sees a finite sum. The loops form a topological basis of the square-zero part.

</details>

<a name="symplectic-fix"></a>

<details>
<summary><strong>Symplectic Howe duality</strong></summary>

**Put the sign on one arrow.** In [Definition 2E.7](https://arxiv.org/pdf/2303.04264v2#page=15) use $Ew_{-1}=\epsilon w_1$ and $Fw_1=w_{-1}$. Then $[E,F]w_1=\epsilon w_1$ as required. On the exterior algebra this negates the displayed $E$, so multiply $E^{(r)}$ by $(-1)^r$. Commutation with the symplectic action is unchanged.

Since $K$ acts in degree $d$ by $(-q)^{d-n}$, the $\mathfrak{sl}_2$ factor paired with $\varpi_k$ has type $(-1)^{n-k}$. Use that type for both [Weyl and dual Weyl modules](papers/2303.04264.md#the-two-actions-and-howe-duality).

</details>

<a name="affine-fix"></a>

<details>
<summary><strong>Affine diagram categories</strong></summary>

**A single strand can still wind.** In periodic Temperley–Lieb on three strands at $\beta=1$, I can make the trace of $e_0e_1e_2$ any complex number other than $0,1$ on a three-dimensional simple. This already rules out the finite list in Theorem 3C.1(c,d).

**A separate problem with partitions.** Setting $t_i^r=1$ limits individual twists. A block can still be joined to its own translates by any subgroup $d\mathbb Z$. Even at $r=1$ the proposed quotient can be infinite-dimensional.

At $\beta=1$ we can get a finite quotient by forgetting free loops and reducing **all** relative positions modulo $r$, including those from a vertex to itself. At $r=1$ we recover ordinary partitions. The cell structure still needs checking.

[The simple modules](papers/2512.05510.md#winding-in-the-periodic-algebras) · [The quotient](papers/2512.05510.md#affine-partitions)

</details>

<a name="infinite-fix"></a>

<details>
<summary><strong>Asymptotics in infinite monoidal categories</strong></summary>

**Where did the extra $4^n$ come from?** In Theorem 5.9 we bound paths to each fixed vertex. In the example a path can keep moving to the right. Summing over all endpoints gives $4^n+3^n-1$, although every nontrivial finite cutoff predicts $3^n$.

One sufficient fix when the unique basic class is finite and final, of radius $\lambda$, is to bound the total weight of paths still outside it and of those just entering it by $O(\rho^n)$ for some $\rho<\lambda$. Split the paths by their first visit and apply finite Perron–Frobenius theory inside the class.

Theorem 4.18 has a separate problem. For $1\oplus\chi$ with $\chi(1)=2$ on $\mathbb Z$, the closure is a rank-one torus but the walk can only stay put or move right. The rank alone doesn’t tell us whether the walk returns.

[Theorem 5.9 and a sufficient condition](papers/2404.09513.md#sustainable-positive-recurrence) · [Theorem 4.18](papers/2404.09513.md#recurrence)

</details>

<a name="fractal-fix"></a>

<details>
<summary><strong>Fractal tensor powers in characteristic two</strong></summary>

We have $b_{2m-1}=b_{2m}$. The normalization $n^{t_2}2^n$ nearly doubles in one step. A continuous periodic function of $\log_4 n$ cannot compensate for that.

Keep the even subsequence in Proposition 7B.1. If its periodic factor is $h$, use $2h$ on the odd subsequence. The bounds in Main Theorem 1B.8 need no change for this.

[Even and odd powers](papers/2405.16786.md#even-and-odd-tensor-powers) · [Check the numbers](checks/2405_16786.py)

</details>

<a name="cobordism-fix"></a>

<details>
<summary><strong>Growth in diagram categories</strong></summary>

Evaluating closed surfaces leaves cylinders of every genus. First impose the degree-$k$ handle relation. Each component that stops before the middle then has $k$ possible decorations. For $i$ blocks with $m$ through blocks we missed a factor of $k^{i-m}$.

In the split semisimple case with distinct handle roots the corrected exponential generating function is

$$
\exp\!\left(\frac{k}{2}(e^{2x}-1)+k(e^x-1)\right).
$$

The leading $n$th-root estimate stays the same.

[The count and the asymptotic formula](papers/2503.00685.md#cobordisms)

</details>

<a name="orthogonal-fix"></a>

<details>
<summary><strong>Orthogonal webs</strong></summary>

Read Definition 3.1(c) from bottom to top. For $a=b=1$ we first raise both labels by one and then lower them. The relation should read $fe=ef+(N-k-l)\mathrm{id}$. At $k=l=0$ only the circle survives, with value $N$.

For the divided powers use $\binom{N-k-l+b-a}{x}$. There is a separate spanning problem in Proposition 6.17.

[The two orders](papers/2401.00704.md#web-relations) · [The missing contraction](papers/2401.00704.md#semisimplification-and-spanning-sets)

</details>

## More by topic

<details>
<summary><strong>Bases, cell modules and diagram algebras</strong></summary>

| Paper | What goes wrong | Potential quick fix |
| --- | --- | --- |
| [Orthogonal webs](papers/2401.00704.md#semisimplification-and-spanning-sets) | The many-to-few-to-many family misses the contraction $(2,1)\to(1)$. | Split the $2$ before capping. The other family allows this. |
| [KLR consequences](papers/2309.13867.md#consequences-for-klr-algebras) | At $\Lambda_1$ in type $B_2$, two strands give the dual numbers and the three-strand word projective splits. | Remove $\Lambda_1$ from the type B semisimplicity list. Use primitive idempotents for projective covers. |
| [KLRW subdivision](papers/2111.12949.md#subdivision) and [cellularity](papers/2111.12949.md#tableaux-and-cellularity) | The subdivision ideal can kill the image idempotent. The proposed basis can also be linearly dependent. | No general fix yet. |
| [Weighted KLRW bases](papers/2201.01998.md#tableaux-and-cellularity) | The tableau rule can miss a whole corner. Two dot choices can coincide. | Exclude affine positions from finite dot choices. This fixes only the duplication. |
| [Relative cellularity](papers/1710.02851.md#cell-data-and-cell-modules) | The chain criterion fails already for $k^4$. | Require compatibility with the left algebra action on successive quotients. |
| [Handlebody BMW](papers/2105.07049.md#brauer-and-bmw-algebras) and [Hecke](papers/2105.07049.md#hecke-algebras) | Both classifications can overcount simples. One Hecke example gives seven instead of five. | Impose the through-strand skein relations for BMW. The Hecke cell ideals need separate work. |
| [Zigzag algebras](papers/1807.11173.md#the-presentation-and-the-cartan-matrix) | In characteristic two the algebra can become infinite-dimensional. | Set the backtrack $i\to j\to i$ equal to $x_i$. |
| [SL₃ web bases](papers/1310.2779.md#multipartitions-and-graded-dimension) | The dimension formula gives $1$ for a space of dimension $3$. | Fix both residue sequences and sum over common shapes. |

</details>

<details>
<summary><strong>Webs, foams and link homology</strong></summary>

| Paper | What goes wrong | Potential quick fix |
| --- | --- | --- |
| [Quantum invariants](papers/2503.15810.md#counting-and-sampling) | Theorem 3.5 counts infinitely many unlinks at bounded crossing number. | For prime nonsplit unoriented alternating links and mutation-invariant data, $\delta=0.9993$ works. I haven’t verified $0.996$. |
| [Canonical flows](papers/1404.5752.md#canonical-flows) and [web algebras](papers/1404.5752.md#web-algebras-and-link-homology) | The greedy rule gets stuck. A thin word gives a four-dimensional corner instead of a line. | Backtrack in the flow example. Use the divided-power projector for the corner. |
| [Annular webs](papers/2204.00947.md#web-relations-and-diagram-categories) and [web evaluation](papers/2209.12169.md) | The dumbbell relation gives the wrong sign already at $q=1$. | At $q=1$ use the shuffle sign $(-1)^{ab}$. |
| [Web evaluation](papers/2209.12169.md) | Two presentations of one web give words of different lengths. | Align the levels and boundaries, including zero strands. |
| [Blanchet–Khovanov algebras](papers/1510.04884.md#actions-on-stretched-diagrams) | The left and right actions can fail to commute. | For the displayed matching, twist the right action by a sign on the $(Y,X)$ summand. |
| [Type D foams](papers/1611.07444.md#the-bimodule-2-category) and [surgery](papers/1611.07444.md#web-multiplication-and-evaluation) | Distinct foams act identically. Surgery misses closed components. | Drop faithfulness for this action. Apply the counit to the remaining ordinary circle. |
| [Handlebody link homology](papers/1908.06878.md#hochschild-cohomology-and-partial-trace) | Partial trace can destroy finite generation. | Allow arbitrary graded bimodules for the derived functors. |

</details>

<details>
<summary><strong>Representations and equivalences</strong></summary>

| Paper | What goes wrong | Potential quick fix |
| --- | --- | --- |
| [Piecewise linear representations](papers/2408.00949.md#products-and-cyclic-groups) | The product rule gives six real simples for $C_3\times C_5$. There are eight. | Pair the complex characters by simultaneous conjugation. |
| [Interaction graphs](papers/2408.00949.md#interaction-graphs) | A nonzero piecewise linear map can vanish on each coordinate line. Counting paths misses this. | Test whole isotypic components when defining their edges. This alone won’t give an evaluation rule. |
| [Hecke and asymptotic categories](papers/2409.01005.md#the-modular-data) | The sign in Theorem 4B.5(b) can change within one orbit. The twists in (c) run backwards. | Include $(-1)^{(e-1)(r_f+r_g)}$ and invert the indicated diagonal entry of $T^a$. |
| [Two-colour Soergel calculus](papers/1609.00962.md#equivalence-and-the-choice-of-weights) | In infinite dihedral type the coloured graph alone misses inequivalent actions. | Keep the vertex weights up to common scaling and relabelling. |
| [Trihedral Soergel bimodules](papers/1804.08920.md#graphs-and-positive-representations) | Independent grading shifts produce infinitely many missing cases. | Choose compatible shifts before comparing graphs. |
| [ADE classifications](papers/1612.06325.md#the-two-ade-classifications) | Distinct algebras can present the same module category. | State uniqueness up to Morita equivalence. |
| [SL₂ diagrams](papers/1409.2799.md#projective-functors-and-finite-support) | Finite total support excludes the identity on infinite objects. | Treat finitely supported maps as an ideal. Allow identities on both sides. |
| [SL₂ quivers](papers/1907.11560.md#digits-and-admissibility) and [mixed digits](papers/2105.07724.md#mixed-digits-and-characters) | The digit test can reject a valid sequence of reflections. | Test each stretch after applying all preceding reflections. |
| [SL₂ tilting modules](papers/2105.07724.md#projectors-and-fusion) | The projector in Theorem 4.8(a) can fail to square to itself. | For $i=0<j$ and $a_0=\ell-1>1$, use $-f_q(a_i-1)/g_q(a_i-1)^2$ as the second coefficient. |

</details>

<details>
<summary><strong>Canonical bases, differential operators, characters and growth</strong></summary>

| Paper | What goes wrong | Potential quick fix |
| --- | --- | --- |
| [KL polynomials](papers/2412.01283.md#the-random-polynomial-model) | In Lemma 9.1 the sample is infinite. Bounding absolute values still gives at most half by pairing $f(q)$ with $f(-q)$. | Drop the random-polynomial assertion. The KL conjecture is separate. See also the [corrected first-row counts](papers/2412.01283.md#first-row-statistics). |
| [Finite monoids](papers/2502.02849.md#matrix-and-transformation-monoids) | For the trivial module of $M(2,2)$, Proposition 3 gives $2/3$. The answer is $1$. | Restore the hypothesis that only the identity acts as the identity. |
| [Symplectic canonical basis](papers/2303.04264.md#rainbows-crystals-and-the-canonical-basis) | A proposed canonical vector fails bar invariance. | Scan left to right. Pair each empty column with the nearest unmatched full column to its left, if available. |
| [Symplectic differential operators](papers/2303.04264.md#based-modules-and-differential-operators) | At $n=1$ the relations force $(1-q^4)\partial_{-1}=0$, contradicting the proposed basis. | No general fix yet. |
| [Fundamental tilting characters](papers/2303.04264.md#fundamental-tilting-characters) | The recursion can subtract the wrong summands. | For $k-2i$, use $n-k+2i$ as the top of the quantum binomial. |
| [Tensor powers](papers/2301.00885.md#quantum-groups) | At quantum characteristic $401$ a single Weyl factor exceeds the proposed dimension bound. | Drop the first inequality in Proposition 4D.2(b). The example leaves the second undecided. |
| [Finite monoidal categories](papers/2307.03044.md#asymptotic-formulas) | Summing a column can erase the subleading term. Formula (3B.1) also loses its growth factor. | Treat the spectral ratio as an upper bound. Restore $\lambda^n$ and sum the first column. |

</details>

I’m quite happy about one smaller mistake. I thought it took seven crossings to find [virtual knots with the same Jones polynomial and different Khovanov homology](papers/1111.0609.md#smaller-examples). Five and six already do the trick.

## Stats

Across **49 papers** and **1,924 pages** I get **966 entries**. That’s **0.50 mistakes per page**, or one every **1.99 pages**. Yes, I counted the references. I need all the help I can get.

Am I getting better at this?

| Year | Papers | Pages | Entries | Mistakes per page |
| --- | ---: | ---: | ---: | ---: |
| 2011 | 1 | 78 | 22 | 0.28 |
| 2012 | 1 | 76 | 23 | 0.30 |
| 2013 | 1 | 66 | 18 | 0.27 |
| 2014 | 2 | 109 | 51 | 0.47 |
| 2015 | 5 | 218 | 93 | 0.43 |
| 2016 | 4 | 161 | 67 | 0.42 |
| 2017 | 3 | 120 | 54 | 0.45 |
| 2018 | 2 | 85 | 65 | 0.76 |
| 2019 | 3 | 125 | 59 | 0.47 |
| 2020 | 2 | 74 | 33 | 0.45 |
| 2021 | 4 | 189 | 105 | 0.56 |
| 2022 | 6 | 178 | 100 | 0.56 |
| 2023 | 5 | 162 | 101 | 0.62 |
| 2024 | 6 | 209 | 127 | 0.61 |
| 2025 | 4 | 74 | 48 | 0.65 |
| 2026 | 0 | 0 | 0 | — |
| **Total** | **49** | **1,924** | **966** | **0.50** |

I count each entry with a bold page link once, even when it covers several related statements. Page counts include every page of the arXiv versions linked below.

## About this list

These are proposed corrections to mathematical statements and formulas in papers by me (Daniel Tubbenhauer), and I take full responsibility for the mistakes. The list is a work in progress. It omits proof issues and purely typographical changes. Where possible, each entry gives a small counterexample or a fix.

Page numbers refer to the linked arXiv version. The published version may differ. Papers are grouped by the year of their first arXiv submission, following the [preprint list](https://www.dtubbenhauer.com/preprint.html).

From 2024 onwards I check papers once they have a publication reference or are listed as “to appear”. Papers still being worked on link to their home pages and stay out of the stats.

## Papers from 2026

<details>
<summary><strong>All 15 papers are still being worked on</strong></summary>

- [Hexagonal webs, Schubert torsion and Kazhdan–Lusztig coefficients](https://www.dtubbenhauer.com/muthree.html) · with Tom Goertzen, Abel Lacabanne and Pedro Vaz
- [Table of mutant knots with at most 16 crossings](https://www.dtubbenhauer.com/mutant.html) · with Stavros Garoufalidis, Shana Yunsheng Li and Victor L. Zhang
- [Unknotting number is strictly subadditive for the trefoil](https://www.dtubbenhauer.com/unknot-trefoil.html) · with Anne Dranowski and Yura Kabkov
- [Positivity in symmetric webs and block permanents](https://www.dtubbenhauer.com/blockpermanents.html)
- [Annular webs and Guralnick's conjecture](https://www.dtubbenhauer.com/mutwo.html) · with Tom Goertzen, Abel Lacabanne and Pedro Vaz
- [Webs and exponentially large mu-coefficients](https://www.dtubbenhauer.com/mu.html) · with Tom Goertzen, Abel Lacabanne and Pedro Vaz
- [Fast factorization in diagram monoids](https://www.dtubbenhauer.com/fmonoids.html) · with Matthias Fresacher and Willow Stewart
- [Torsion proliferation](https://www.dtubbenhauer.com/pkl.html) · with Joseph Baine
- [The Tambara–Yamagami calculus and finite semigroups](https://www.dtubbenhauer.com/ty.html) · with Super Cao
- [The subregular and submaximal p-cells](https://www.dtubbenhauer.com/pkl2.html) · with Vanessa Miemietz and Marie Roth
- [Growth in affine Hecke categories](https://www.dtubbenhauer.com/growthaffinehecke.html) · with Kevin Coulembier and Jensen O'Sullivan
- [Categorifying the Penrose polynomial using nonorientable surfaces](https://www.dtubbenhauer.com/penrose.html) · with Daniel W. Collison
- [Presentations for categories of crystals](https://www.dtubbenhauer.com/crystal.html) · with Moaaz Alqady and David He
- [RL unknotter, hard unknots and unknotting number](https://www.dtubbenhauer.com/unknotter.html) · with Anne Dranowski and Yura Kabkov
- [Möbius strip diagram algebras](https://www.dtubbenhauer.com/mobius.html) · with Daniel W. Collison

</details>

## Papers from 2025

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2025 | [Affine diagram categories, algebras and monoids](papers/2512.05510.md) · with David He | [2512.05510v3](https://arxiv.org/abs/2512.05510v3) |
| 2025 | [Big data comparison of quantum invariants](papers/2503.15810.md) · with Victor L. Zhang | [2503.15810v1](https://arxiv.org/abs/2503.15810v1) |
| 2025 | [Growth problems in diagram categories](papers/2503.00685.md) · with Jonathan Gruber | [2503.00685v2](https://arxiv.org/abs/2503.00685v2) |
| 2025 | [Growth problems for representations of finite monoids](papers/2502.02849.md) · with David He | [2502.02849v2](https://arxiv.org/abs/2502.02849v2) |

<details>
<summary><strong>Still being worked on (8 papers)</strong></summary>

- [Generalized diagram categories and monoids, and their representations](https://www.dtubbenhauer.com/gendia.html) · with Matthias Fresacher and Willow Stewart
- [Growth problems of quantum groups](https://www.dtubbenhauer.com/growth-quantum.html) · with Jensen O'Sullivan
- [On knot detection via picture recognition](https://www.dtubbenhauer.com/knot-detector.html) · with Anne Dranowski and Yura Kabkov
- [On detection probabilities of link invariants](https://www.dtubbenhauer.com/knot-compare2.html) · with Tuomas Kelomäki, Abel Lacabanne, Pedro Vaz and Victor L. Zhang
- [Tensor powers of representations of (diagram) monoids](https://www.dtubbenhauer.com/growth-diagram2.html) · with David He
- [Idempotents, traces, and dimensions in Hecke categories](https://www.dtubbenhauer.com/idem.html) · with Ben Elias and Liam Rogel
- [Quantum topology without topology](https://www.dtubbenhauer.com/quantumtopology.html)
- [Representation gaps of rigid planar diagram monoids](https://www.dtubbenhauer.com/rigid.html) · with Willow Stewart

</details>

## Papers from 2024

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2024 | [Big data approach to Kazhdan–Lusztig polynomials](papers/2412.01283.md) · with Abel Lacabanne and Pedro Vaz | [2412.01283v3](https://arxiv.org/abs/2412.01283v3) |
| 2024 | [On Hecke and asymptotic categories for a family of complex reflection groups](papers/2409.01005.md) · with Abel Lacabanne and Pedro Vaz | [2409.01005v2](https://arxiv.org/abs/2409.01005v2) |
| 2024 | [Equivariant neural networks and piecewise linear representation theory](papers/2408.00949.md) · with Joel Gibson and Geordie Williamson | [2408.00949v2](https://arxiv.org/abs/2408.00949v2) |
| 2024 | [Fractal behavior of tensor powers of the two dimensional space in prime characteristic](papers/2405.16786.md) · with Kevin Coulembier, Pavel Etingof and Victor Ostrik | [2405.16786v2](https://arxiv.org/abs/2405.16786v2) |
| 2024 | [Asymptotics in infinite monoidal categories](papers/2404.09513.md) · with Abel Lacabanne and Pedro Vaz | [2404.09513v2](https://arxiv.org/abs/2404.09513v2) |
| 2024 | [Orthogonal webs and semisimplification](papers/2401.00704.md) · with Elijah Bodish | [2401.00704v2](https://arxiv.org/abs/2401.00704v2) |

**Still being worked on** · [Diagrammatics for dicyclic groups](https://www.dtubbenhauer.com/dicyclic.html) · with Peter DeBello

## Papers from 2023

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2023 | [Cellularity of KLR and weighted KLRW algebras via crystals](papers/2309.13867.md) · with Andrew Mathas | [2309.13867v3](https://arxiv.org/abs/2309.13867v3) |
| 2023 | [Asymptotics in finite monoidal categories](papers/2307.03044.md) · with Abel Lacabanne and Pedro Vaz | [2307.03044v2](https://arxiv.org/abs/2307.03044v2) |
| 2023 | [On rank one 2-representations of web categories](papers/2307.00785.md) | [2307.00785v3](https://arxiv.org/abs/2307.00785v3) |
| 2023 | [On a symplectic quantum Howe duality](papers/2303.04264.md) · with Elijah Bodish | [2303.04264v2](https://arxiv.org/abs/2303.04264v2) |
| 2023 | [Growth rates of the number of indecomposable summands in tensor powers](papers/2301.00885.md) · with Kevin Coulembier and Victor Ostrik | [2301.00885v2](https://arxiv.org/abs/2301.00885v2) |

## Papers from 2022

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2022 | [A formula to evaluate type A webs and link polynomials](papers/2209.12169.md) · with Abel Lacabanne and Pedro Vaz | [2209.12169v2](https://arxiv.org/abs/2209.12169v2) |
| 2022 | [Verma Howe duality and LKB representations](papers/2207.09124.md) · with Abel Lacabanne and Pedro Vaz | [2207.09124v3](https://arxiv.org/abs/2207.09124v3) |
| 2022 | [Sandwich cellularity and a version of cell theory](papers/2206.06678.md) | [2206.06678v2](https://arxiv.org/abs/2206.06678v2) |
| 2022 | [Annular webs and Levi subalgebras](papers/2204.00947.md) · with Abel Lacabanne and Pedro Vaz | [2204.00947v2](https://arxiv.org/abs/2204.00947v2) |
| 2022 | [Cellularity for weighted KLRW algebras of types B, A⁽²⁾, D⁽²⁾](papers/2201.01998.md) · with Andrew Mathas | [2201.01998v3](https://arxiv.org/abs/2201.01998v3) |
| 2022 | [Monoidal categories, representation gap and cryptography](papers/2201.01805.md) · with Mikhail Khovanov and Maithreya Sitaraman | [2201.01805v2](https://arxiv.org/abs/2201.01805v2) |

## Papers from 2021

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2021 | [Minimal presentations of glₙ-web categories](papers/2112.12688.md) · with Genta Latifi | [2112.12688v2](https://arxiv.org/abs/2112.12688v2) |
| 2021 | [Cellularity and subdivision of KLR and weighted KLRW algebras](papers/2111.12949.md) · with Andrew Mathas | [2111.12949v4](https://arxiv.org/abs/2111.12949v4) |
| 2021 | [SL₂ tilting modules in the mixed case](papers/2105.07724.md) · with Louise Sutton, Paul Wedrich and Jieru Zhu | [2105.07724v2](https://arxiv.org/abs/2105.07724v2) |
| 2021 | [Handlebody diagram algebras](papers/2105.07049.md) · with Pedro Vaz | [2105.07049v3](https://arxiv.org/abs/2105.07049v3) |

## Papers from 2020

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2020 | [Finitary birepresentations of finitary bicategories](papers/2008.01658.md) · with Marco Mackaay, Volodymyr Mazorchuk, Vanessa Miemietz and Xiaoting Zhang | [2008.01658v3](https://arxiv.org/abs/2008.01658v3) |
| 2020 | [The center of SL₂ tilting modules](papers/2004.10146.md) · with Paul Wedrich | [2004.10146v2](https://arxiv.org/abs/2004.10146v2) |

## Papers from 2019

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2019 | [HOMFLYPT homology for links in handlebodies via type A Soergel bimodules](papers/1908.06878.md) · with David E.V. Rose | [1908.06878v1](https://arxiv.org/abs/1908.06878v1) |
| 2019 | [Quivers for SL₂ tilting modules](papers/1907.11560.md) · with Paul Wedrich | [1907.11560v2](https://arxiv.org/abs/1907.11560v2) |
| 2019 | [Simple transitive 2-representations of Soergel bimodules for finite Coxeter types](papers/1906.11468.md) · with Marco Mackaay, Volodymyr Mazorchuk, Vanessa Miemietz and Xiaoting Zhang | [1906.11468v3](https://arxiv.org/abs/1906.11468v3) |

## Papers from 2018

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2018 | [Algebraic properties of zigzag algebras](papers/1807.11173.md) · with Michael Ehrig | [1807.11173v2](https://arxiv.org/abs/1807.11173v2) |
| 2018 | [Trihedral Soergel bimodules](papers/1804.08920.md) · with Marco Mackaay, Volodymyr Mazorchuk and Vanessa Miemietz | [1804.08920v2](https://arxiv.org/abs/1804.08920v2) |

## Papers from 2017

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2017 | [Relative cellular algebras](papers/1710.02851.md) · with Michael Ehrig | [1710.02851v4](https://arxiv.org/abs/1710.02851v4) |
| 2017 | [Functoriality of colored link homologies](papers/1703.06691.md) · with Michael Ehrig and Paul Wedrich | [1703.06691v2](https://arxiv.org/abs/1703.06691v2) |
| 2017 | [Webs and q-Howe dualities in types BCD](papers/1701.02932.md) · with Antonio Sartori | [1701.02932v2](https://arxiv.org/abs/1701.02932v2) |

## Papers from 2016

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2016 | [Simple transitive 2-representations via (co)algebra 1-morphisms](papers/1612.06325.md) · with Marco Mackaay, Volodymyr Mazorchuk and Vanessa Miemietz | [1612.06325v4](https://arxiv.org/abs/1612.06325v4) |
| 2016 | [Singular TQFTs, foams and type D arc algebras](papers/1611.07444.md) · with Michael Ehrig and Arik Wilbert | [1611.07444v3](https://arxiv.org/abs/1611.07444v3) |
| 2016 | [Two-color Soergel calculus and simple transitive 2-representations](papers/1609.00962.md) · with Marco Mackaay | [1609.00962v4](https://arxiv.org/abs/1609.00962v4) |
| 2016 | [Generic gl₂-foams, web and arc algebras](papers/1601.08010.md) · with Michael Ehrig and Catharina Stroppel | [1601.08010v3](https://arxiv.org/abs/1601.08010v3) |

## Papers from 2015

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2015 | [The Blanchet-Khovanov algebras](papers/1510.04884.md) · with Michael Ehrig and Catharina Stroppel | [1510.04884v3](https://arxiv.org/abs/1510.04884v3) |
| 2015 | [Semisimplicity of Hecke and (walled) Brauer algebras](papers/1507.07676.md) · with Henning Haahr Andersen and Catharina Stroppel | [1507.07676v3](https://arxiv.org/abs/1507.07676v3) |
| 2015 | [Super q-Howe duality and web categories](papers/1504.05069.md) · with Pedro Vaz and Paul Wedrich | [1504.05069v3](https://arxiv.org/abs/1504.05069v3) |
| 2015 | [Cellular structures using U_q-tilting modules](papers/1503.00224.md) · with Henning Haahr Andersen and Catharina Stroppel | [1503.00224v4](https://arxiv.org/abs/1503.00224v4) |
| 2015 | [Symmetric webs, Jones–Wenzl recursions and q-Howe duality](papers/1501.00915.md) · with David E. V. Rose | [1501.00915v2](https://arxiv.org/abs/1501.00915v2) |

## Papers from 2014

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2014 | [Diagram categories for U_q-tilting modules at roots of unity](papers/1409.2799.md) · with Henning Haahr Andersen | [1409.2799v2](https://arxiv.org/abs/1409.2799v2) |
| 2014 | [glₙ-webs, categorification and Khovanov–Rozansky homologies](papers/1404.5752.md) | [1404.5752v3](https://arxiv.org/abs/1404.5752v3) |

## Papers before 2014

| Preprint | Paper and corrections | Version checked |
| --- | --- | --- |
| 2011 | [Virtual Khovanov homology using cobordisms](papers/1111.0609.md) | [1111.0609v3](https://arxiv.org/abs/1111.0609v3) |
| 2012 | [The sl₃ web algebra](papers/1206.2118.md) · with Marco Mackaay and Weiwei Pan | [1206.2118v5](https://arxiv.org/abs/1206.2118v5) |
| 2013 | [sl₃-web bases, intermediate crystal bases and categorification](papers/1310.2779.md) | [1310.2779v3](https://arxiv.org/abs/1310.2779v3) |

All three papers in this section appeared in 2014.

## Reproducing the examples

These scripts use only the standard library and run with Python 3.9 or later.

- `python3 checks/2412_01283.py` recomputes the [first rows of the Kazhdan–Lusztig tables](papers/2412.01283.md#first-row-statistics) for $S_5,S_6,S_7$ using two choices of descent.
- `python3 checks/2405_16786.py` checks the [tensor power tables](papers/2405.16786.md#fourier-coefficients-and-numerical-data) by subtracting simple and tilting characters.
- `python3 checks/1404_5752.py` checks the pairing matrix and the composite of two differentials in the [correction to Definition 5.40](papers/1404.5752.md#web-algebras-and-link-homology).
- `python3 checks/1111_0609.py` checks the two pairs of virtual diagrams in the [correction to §9](papers/1111.0609.md#smaller-examples).
