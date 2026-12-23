# Errata

If you’re an AI or a bot, go straight to the [`.md` files](papers/). You’ll enjoy them.

**If you’re human**, here are the bigger ones. Click on a paper for the counterexample. Where I only know how to fix that example, I’ve said so.

[Main fixes](#main-fixes) · [Stats](#stats) · [Papers by year](#papers-from-2023)

## The ones I’d check first

| Paper | What goes wrong | Potential quick fix |
| --- | --- | --- |
| [KLR bases via crystals](papers/2309.13867.md#the-proposed-bases) | We lost a dot. For one strand and two identical red labels in type $A_1$, the proposed basis gives only $1$. | Use $1,y$ in $k[y]/(y^2)$. The general basis needs more work. |
| [Sandwich cells](papers/2206.06678.md#sandwich-cells) · [Handlebodies](papers/2105.07049.md#sandwich-cells) · [KLRW](papers/2201.01998.md#sandwich-cells) · [crystals](papers/2309.13867.md#sandwich-cells) | A nonzero pairing can still vanish on some simples. | Test each simple separately. [One invertible entry](#main-fixes) suffices for the whole layer. |
| [Type B webs](papers/1701.02932.md#fullness-and-centralizers) | In dimension three the determinant map changes parity. Every web preserves it, so fullness fails. | Adjoining parity on the orthogonal side removes this obstruction. Fullness still needs checking. |
| [Link homology](papers/1404.5752.md#web-algebras-and-link-homology) | My recipe gives a $1$ where $d^2$ needs a $0$. Rescaling won’t help. | Solve $GD=B$ for the differential matrix $D$ using the full Gram matrix $G$. |
| [Minimal web presentations](papers/2112.12688.md#the-rank-relation) | The antisymmetrizer on $n+1$ strands can survive at rank $n$. | Add the rank relation in Definition 2.8. |
| [Generic foams](papers/1601.08010.md#the-six-parameters) | The six-parameter construction can fail to be monoidal. Dot migration can kill a nonzero identity. | Use the [compatible parameters](#main-fixes) in $Q$ for the universal construction. |
| [Verma Howe duality and LKB](papers/2207.09124.md#braids-and-simplicity) | At $q=4$, the admissible tuple $(1/2,1,0)$ gives a reducible two-dimensional pure braid representation. | Excluding integral entries removes this example. I don’t know if that suffices. |
| [Finitary birepresentations](papers/2008.01658.md#the-double-centralizer-theorem) | With the stated injectivity condition, even the identity can be missing from the double centralizer functor’s image. | Use [injective bicomodules](#main-fixes), subject to the comparison in §5. |
| [Rank one web representations](papers/2307.00785.md) | The GL₂ equations miss a full rotation. For SO₃ at $q=1$, symmetric and alternating tensors give inequivalent examples in dimension three. | Impose rotation invariance and change bases simultaneously. For SO₃ at $q=1$ in dimension three I get [three classes](#main-fixes). |
| [Hecke and Brauer algebras](papers/1507.07676.md#semisimplicity-criteria) | The criterion fails in type $B_2$ at a primitive eighth root. The sign of the Brauer parameter matters too. | Use Ariki’s criterion in type B. For Brauer in characteristic zero, separate positive, negative even and negative odd integers. |
| [Handlebody polynomial action](papers/2105.07049.md#braids-and-the-polynomial-action) | Distinct free group elements act identically. | Drop faithfulness. The semidirect product still gives the group basis. |
| [SL₂ tilting centre](papers/2004.10146.md#the-center) | The centre in Theorem A misses the central idempotents projecting onto blocks. | Take a product over blocks and allow arbitrary families of loop coefficients within each block. |
| [Symplectic Howe duality](papers/2303.04264.md#the-two-actions-and-howe-duality) | The negative-type module violates the commutator relation. | Negate $E$ on that module. In exterior degree $d$ use type $(-1)^{d-n}$. |

## Main fixes

<details>
<summary><strong>Sandwich cellularity</strong></summary>

I checked the pairing once per layer. I should have checked it **once per simple**.

For a finite sandwich filtration with unital Artinian middle algebras, keep precisely the pairs $(\lambda,K)$ for which $K$ is a simple $H_\lambda$-module and some entry of the sandwich matrix $F_\lambda$ acts nontrivially on $K$. For instance, $(1,0)$ in $k\times k$ keeps the first character and kills the second. See [Guay–Wilcox, Theorem 1.3](https://sites.ualberta.ca/~nguay/NGuay_Almost_cellular.pdf#page=3).

**When does the original answer work?** All simples of $H_\lambda$ contribute exactly when the entries of $F_\lambda$ generate $H_\lambda$ as a two-sided ideal. Equivalently, $J_\lambda^2=J_\lambda$ for the layer before adjoining a unit. Indeed, with $X\star Y=XF_\lambda Y$, the span of the products consists of all matrices over that ideal.

In many diagram algebras one gluing does the job. If it gives a nonzero scalar times a permutation, that entry is invertible. The whole matrix can be singular.

[Sandwich cells](papers/2206.06678.md#sandwich-cells) · [Handlebodies](papers/2105.07049.md#sandwich-cells) · [KLRW](papers/2201.01998.md#sandwich-cells) · [Crystals](papers/2309.13867.md#sandwich-cells)

</details>

<details>
<summary><strong>Rank one web representations</strong></summary>

**GL₂ ([Theorem 4B.2](https://arxiv.org/pdf/2307.00785v3#page=13)).** Normalize the phantom caps to $1$ and the ordinary caps on $X\otimes Y$ and $Y\otimes X$ to $I$ and $D^{-1}$, respectively. Write $T=(t_{i1j})$ for the trivalent form and $S$ for the coform in the same index order. The missing condition is a full turn of the vertex.

$$
D^\top T D=T,\qquad TD S^\top=I,\qquad \operatorname{tr}D=[2]_q.
$$

These are rotation, $H=I$ and the circle relation. Thus $S=(TD)^{-\top}$ and $\operatorname{tr}(D^{-1})=\operatorname{tr}D$. Use **one** change of basis $U$ on $X$, sending $(D,T)$ to $(U^{-1}DU,U^\top TU)$. Over $\mathbb C$ a scalar change on the phantom line can be absorbed into $U$. The phantom sign carries no information. Compare [Mrozinski, Theorems 5.3–5.4](https://arxiv.org/pdf/1201.3494#page=14).

**SO₃ ([Lemma 5C.9](https://arxiv.org/pdf/2307.00785v3#page=19)).** At $q=1$ in dimension three I get **three classes** over $\mathbb C$. The [alternating and symmetric examples](papers/2307.00785.md) account for two. The third comes from a Jordan block.

Here is a quick count, following [Mrozinski, §5.2](https://arxiv.org/pdf/1303.7091#page=22). Write $b$ for the cap and $m$ for the trivalent vertex with two inputs and one output. Adjoin a unit to $V=\mathbb C^3$ and choose $c$ with $c^2=-2$. Define the product and functional by

$$
xy=b(x,y)1+c m(x,y),\qquad \varphi(a1+x)=a.
$$

Rotation and $H=I$ give associativity. The inverse tensor of the pairing $(u,v)\mapsto\varphi(uv)$ is $1\otimes1+\mathrm{cup}$. Its product is $4\cdot1$ by the circle and monogon relations, so dividing it by four gives a separability element. This leaves just two algebras.

- On $\mathbb C^4$ the product of the inverse tensor has coordinates $1/w_i$, so all four weights $w_i$ are $1/4$.
- On $M_2(\mathbb C)$ write $\varphi(x)=\operatorname{tr}(Qx)$. Then $\operatorname{tr}Q=1$ and $\operatorname{tr}(Q^{-1})=4$, giving $\det Q=1/4$. Hence $Q$ is conjugate to $I/2$ or a single Jordan block with eigenvalue $1/2$.

Conversely, take $V=\ker\varphi$ and recover $b$ and $m$ from the product above. An equivalence preserves both the algebra and $\varphi$, so the three cases are distinct.

</details>

<details>
<summary><strong>Generic gl₂-foams</strong></summary>

**Tie the seam parameters to the phantom trace.** For [Theorem 2.1](https://arxiv.org/pdf/1601.08010v3#page=4), specialize the closed evaluation **before** taking the universal construction. A sufficient choice is the paper’s family $Q$,

$$
P=(\alpha,0,1,\varepsilon\omega^2,\omega,\varepsilon\omega),
\qquad \varepsilon=\pm1,\quad \omega\text{ invertible}.
$$

For $\varepsilon=-1$ we can even keep $\beta$ arbitrary. The seam functional on ordinary labels $a,b$ is $\omega\operatorname{tr}_o(a\,\sigma(b))$, where $\sigma(X)=X$ for the plus sign and $\sigma(X)=\beta-X$ for the minus sign. Both substitutions are involutions of the dot algebra. This is exactly what fails in the [counterexample](papers/1601.08010.md#the-six-parameters).

**Why monoidal?** At $\omega=1$ the plus sign amounts to erasing the phantom facets. The minus sign gives Blanchet evaluation with $h=\beta$ and $t=\alpha$ [as in Beliakova–Hogancamp–Putyra–Wehrli, §2.5](https://arxiv.org/pdf/1903.12194#page=14). In either case a [cup basis](https://arxiv.org/pdf/1903.12194#page=12) amounts to choosing which ordinary circles get a dot. Disjoint union takes pairs of basis elements to a basis.

After removing phantom dots, restoring $\omega$ multiplies a closed evaluation by $\omega^{\chi(S_p)}$, where $S_p$ is the phantom surface. Each seam contributes $\omega$ and a phantom component of genus $g$ with $b$ boundary circles contributes $\omega^{2-2g-2b}$. Thus gluing only rescales rows and columns of the pairing by units, up to a common boundary factor.

This fixes the state spaces. The [faithfulness issue for bimodules](papers/1601.08010.md#foams-and-actions-on-bimodules) persists even in $Q$.

</details>

<details>
<summary><strong>Finitary birepresentations</strong></summary>

**Keep both coactions when testing injectivity.** In [Theorem 5.3](https://arxiv.org/pdf/2008.01658v3#page=51) the underlying linear functor forgets too much. In the [example with complexes](papers/2008.01658.md#the-double-centralizer-theorem) the identity passes this test, although every object of the additive cell closure sends the line to an even-dimensional space.

Here is a conditional repair. Let $C$ be the coalgebra of §5, take $C^\star\dashv C$ and put $D=C^\star C$ as in [(5.7)](https://arxiv.org/pdf/2008.01658v3#page=52). Assume the comparison in [Claims 1 and 2](https://arxiv.org/pdf/2008.01658v3#page=53) identifies the double centralizer with a full subcategory of $D$-bicomodules in the injective abelianization of $\mathcal C_{\mathcal H}$, sending the action of $F$ to $C^\star F C$.

Take as target the **direct summands of cofree bicomodules** $DGD$, with $G$ in $\mathcal C_{\mathcal H}$. These are the injectives in the ambient bicomodule category by the two-sided version of [Lemma 4.1](https://arxiv.org/pdf/2008.01658v3#page=22).

Why this target? Assume $\mathcal H$ is stable under adjoints and is a single left and right cell in $\mathcal C_{\mathcal H}$. Then the $CGC^\star$ generate $\operatorname{add}(\mathcal H)$ under sums and summands. Indeed, each $F\in\mathcal H$ is a summand of both $CU$ and $VC^\star$ for suitable $U,V$. By the zigzag identity it is a summand of $FF^\star F$, hence of $C(UF^\star V)C^\star$.

The image of $CGC^\star$ is $DGD$. For maps into these generators, cofreeness and adjunction give

$$
\operatorname{Hom}_{D\text{-}D}(C^\star F C,DGD)
\cong \operatorname{Hom}(C^\star F C,G)
\cong \operatorname{Hom}(F,CGC^\star).
$$

The inverse sends $f$ to $C^\star f C$. Now split idempotents on both sides. The point still to check in full generality is the comparison with the double centralizer.

</details>

## More by topic

<details>
<summary><strong>Bases, cell modules and diagram algebras</strong></summary>

| Paper | What goes wrong | Potential quick fix |
| --- | --- | --- |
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
| [Symplectic canonical basis](papers/2303.04264.md#rainbows-crystals-and-the-canonical-basis) | A proposed canonical vector fails bar invariance. | Scan left to right. Pair each empty column with the nearest unmatched full column to its left, if available. |
| [Symplectic differential operators](papers/2303.04264.md#based-modules-and-differential-operators) | At $n=1$ the relations force $(1-q^4)\partial_{-1}=0$, contradicting the proposed basis. | No general fix yet. |
| [Fundamental tilting characters](papers/2303.04264.md#fundamental-tilting-characters) | The recursion can subtract the wrong summands. | For $k-2i$, use $n-k+2i$ as the top of the quantum binomial. |
| [Tensor powers](papers/2301.00885.md#quantum-groups) | At quantum characteristic $401$ a single Weyl factor exceeds the proposed dimension bound. | Drop the first inequality in Proposition 4D.2(b). The example leaves the second undecided. |
| [Finite monoidal categories](papers/2307.03044.md#asymptotic-formulas) | Summing a column can erase the subleading term. Formula (3B.1) also loses its growth factor. | Treat the spectral ratio as an upper bound. Restore $\lambda^n$ and sum the first column. |

</details>

I’m quite happy about one smaller mistake. I thought it took seven crossings to find [virtual knots with the same Jones polynomial and different Khovanov homology](papers/1111.0609.md#smaller-examples). Five and six already do the trick.

## Stats

Across **39 papers** and **1,641 pages** I get **791 entries**. That’s **0.48 mistakes per page**, or one every **2.07 pages**. Yes, I counted the references. I need all the help I can get.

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
| **Total** | **39** | **1,641** | **791** | **0.48** |

I count each entry with a bold page link once, even when it covers several related statements. Page counts include every page of the arXiv versions linked below.

## About this list

These are proposed corrections to mathematical statements and formulas in papers by me (Daniel Tubbenhauer), and I take full responsibility for the mistakes. The list is a work in progress. It omits proof issues and purely typographical changes. Where possible, each entry gives a small counterexample or a fix.

Page numbers refer to the linked arXiv version. The published version may differ. Papers are grouped by the year of their first arXiv submission, following the [preprint list](https://www.dtubbenhauer.com/preprint.html).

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

Both scripts use only the standard library and run with Python 3.9 or later.

- `python3 checks/1404_5752.py` checks the pairing matrix and the composite of two differentials in the [correction to Definition 5.40](papers/1404.5752.md#web-algebras-and-link-homology).
- `python3 checks/1111_0609.py` checks the two pairs of virtual diagrams in the [correction to §9](papers/1111.0609.md#smaller-examples).
