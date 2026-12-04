# Fixed-state characteristicness boundary

## Status

This note records a design constraint derived from established mathematics. It
is not an algorithm, a new theorem, or an originality claim. It does not admit
a candidate to the KSKBL core.

## Question

Can a fixed-size continuous state preserve the identity of every probability
law over arbitrary finite histories from an open continuous token domain?

## Assumptions and definitions

Let \(U\subset\mathbb{R}^d\) be nonempty and open. Fix a history length
\(n\geq 1\), and let the state encoder be continuous:

\[
  s_n: U^n \to \mathbb{R}^H,
\]

where the finite state dimension \(H\) does not grow with the history length.
Let \(\kappa\) be a positive-definite kernel on \(\mathbb{R}^H\), and
induce a kernel on histories by

\[
  k_n(x,y)=\kappa(s_n(x),s_n(y)), \qquad x,y\in U^n.
\]

Assume \(k_n\) is characteristic over all Borel probability measures on
\(U^n\), including point masses. Characteristicness means that the kernel
mean embedding is injective on the stated family of probability laws.

## Claim and proof

Under these assumptions, \(s_n\) must be injective. Suppose instead that
\(s_n(x)=s_n(y)\) for two histories \(x,y\in U^n\). Then, for every
\(z\in U^n\),

\[
  k_n(z,x)=\kappa(s_n(z),s_n(x))
          =\kappa(s_n(z),s_n(y))=k_n(z,y).
\]

Thus the two RKHS kernel sections coincide, so the mean embeddings of the
Dirac measures \(\delta_x\) and \(\delta_y\) coincide. Characteristicness
forces \(\delta_x=\delta_y\), hence \(x=y\).

Now suppose \(nd>H\). The Cartesian product \(U^n\) is a nonempty open subset
of \(\mathbb{R}^{nd}\). Compose \(s_n\) with the standard linear inclusion
\(\iota:\mathbb{R}^H\hookrightarrow\mathbb{R}^{nd}\). The map
\(\iota\circ s_n:U^n\to\mathbb{R}^{nd}\) would be continuous and
injective. Brouwer's invariance-of-domain theorem says its image must be
open in \(\mathbb{R}^{nd}\). But this image lies in the proper linear
subspace \(\iota(\mathbb{R}^H)\), which has empty interior. This
contradiction proves that no such \(s_n\) exists when \(nd>H\).

## Consequence and scope

With \(H\) fixed independently of \(n\), a continuous state encoder cannot
induce a characteristic kernel over all probability laws on every finite
history length from an open continuous token domain. Standard neural state
updates are continuous when built from continuous operations, so such updates
cannot meet this universal identity-preservation requirement for all
sufficiently long histories.

This is not a general impossibility result for fixed-state sequence
prediction or learning. It does not rule out task-specific predictive
sufficiency, restricted law families, a finite maximum history length, a
state dimension that grows with the horizon, discrete domains,
discontinuous encodings, or non-characteristic history kernels. The
characteristicness requirement is much stronger than preserving only the
information needed for one specified prediction task.

For example, under an i.i.d. Bernoulli source with parameter \(p\), the
conditional law of the next token is always \(\operatorname{Bernoulli}(p)\).
A predictor can use a constant recurrent state and a learned scalar \(p\);
it is predictively sufficient for that process family but does not encode
history identity. This simple case confirms that the obstruction is not a
general impossibility for fixed-state learning.

## Relation to existing project constraints

This differs from P36 in `research/PITFALLS.md`. P36 says a fixed finite-rank
kernel's linear RKHS cannot be dense in \(C(K)\) for an infinite compact
history domain. The present argument concerns injective representation of
all probability laws on continuous finite histories through a continuous
lower-dimensional state. It also differs from P19's finite-bit
prediction-risk bounds. These arguments have related resource motivation,
but different assumptions and conclusions.

The proof is a direct application of characteristic-kernel injectivity and
invariance of domain. Neither result is new here, and their application does
not establish a KSKBL contribution.

## Prior sources inspected

- L. E. J. Brouwer, “Beweis der Invarianz des n-dimensionalen Gebiets,”
  *Mathematische Annalen* 71, 305–313 (the Göttingen scan labels the issue
  1912). [Original journal scan](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0071?tify=%7B%22pages%22%3A%5B319%5D%7D).
- Bharath K. Sriperumbudur, Arthur Gretton, Kenji Fukumizu, Bernhard
  Schölkopf, and Gert R. G. Lanckriet, “Hilbert Space Embeddings and Metrics
  on Probability Measures,” *Journal of Machine Learning Research* 11
  (2010): 1517–1561. [Official JMLR article](https://www.jmlr.org/papers/v11/sriperumbudur10a.html).
- Robert Jenkinson Alvarez, “Prediction Is Not a Sufficient Memory State,”
  arXiv:2610.13881v1 (2026). Lemma 11 and Appendix A.1 apply invariance of
  domain to continuous encoders of open, continuation-distinguishable
  history families. [arXiv full text](https://arxiv.org/html/2610.13881).

The journal volume/year metadata for Brouwer's article vary across indexed
records. The record above preserves the exact title, volume, pages, and
archive link without asserting a DOI. No AI-generated or secondary statement
was used as a theorem source.

Alvarez's Lemma 11 is the closest inspected mathematical prior art for the
dimension argument. The present kernel statement follows the same
invariance-of-domain proof pattern: characteristicness ensures distinct
histories are distinguishable by kernel-section readouts, creating the
injective family to which the dimension argument applies. The task setup and
state semantics differ, but this is not a novel topological technique or a
new general state-capacity theorem. Alvarez's result is a preprint and was
inspected here for its abstract, Lemma 11, Appendix A.1, and stated scope;
it was not independently reproduced.

## Research disposition

This boundary narrows what future designs may claim. It does not provide an
unsolved task-level gap, a learning objective, a state update, or a
falsifiable model capability. Therefore, it is a Phase 2 design constraint,
not K9 and not a candidate for Phase 3 originality review. Phases 3–6 remain
open or incomplete until a distinct, admissible algorithm is derived and
reviewed.
