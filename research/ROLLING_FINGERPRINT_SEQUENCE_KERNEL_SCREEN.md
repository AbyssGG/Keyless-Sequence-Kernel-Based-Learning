# Rolling fingerprint sequence-kernel direction screen

## Status

- **Record type:** Phase 1–3 direction screen, P186.
- **Candidate:** None; K19 is not opened.
- **Disposition:** Reject this direction before candidate registration. Its
  proposed pieces are established hashing and kernel constructions, and no
  distinct learning rule or falsifiable sequence-learning property was
  derived.
- **Originality classification:** Component overlap plus a likely mechanical
  combination. No complete-model equivalence to one prior work is asserted.
- **Human review:** Pending.
- **Scope:** Finite alphabet encoded injectively as nonzero elements of a
  finite field. This is a targeted screen, not a global novelty search.

## Problem hypothesis

The direction asked whether a causal, fixed-bit prefix summary can preserve
order-sensitive information and induce a positive-semidefinite (PSD)
similarity for complete token sequences. The possible learner was left as
either a kernel classifier over stored fingerprints or a linear model over
hashed features.

This formulation defines a representation and a similarity, but it does not
yet specify which learner is used, how that learner is trained, or what
sequence-learning capability should follow from the kernel. The two learner
options have materially different memory, parameter, and query costs.

## Mathematical construction considered

Let the finite alphabet be \(\Sigma\), let \(\mathbb{F}_p\) be a prime field
with \(p>|\Sigma|\), and let \(c:\Sigma\to\mathbb{F}_p\setminus\{0\}\) be
injective. For a word \(w=(x_1,\ldots,x_T)\) and \(a\in\mathbb{F}_p\), define

\[
h_a(\varnothing)=0,\qquad
h_a(x_1,\ldots,x_T)=\sum_{t=1}^{T}c(x_t)a^{T-t}\pmod p.
\]

Horner evaluation gives the causal update

\[
h_{a,t}=a h_{a,t-1}+c(x_t)\pmod p.
\]

For distinct words \(u,v\), their encoded polynomials are distinct: equal
length words differ in at least one coefficient, and unequal lengths have
different degrees because all encoded symbols are nonzero. Therefore their
difference is a nonzero polynomial of degree at most
\(\max(|u|,|v|)-1\). With \(a\) uniform in \(\mathbb{F}_p\), the usual
polynomial root bound gives

\[
\Pr_a[h_a(u)=h_a(v)]
\leq \frac{\max(|u|,|v|)-1}{p}.
\]

This is a fixed-pair bound when the pair is independent of the sampled seed;
it is not a guarantee against an adaptive party that observes the seed and
then chooses inputs.

Define the collision kernel

\[
K(u,v)=\mathbb{E}_{a}\,\mathbf{1}\{h_a(u)=h_a(v)\}.
\]

For each fixed \(a\), the feature map
\(\phi_a(w)=e_{h_a(w)}\), where \(e_b\) is the one-hot vector for field
element \(b\), satisfies
\[
\mathbf{1}\{h_a(u)=h_a(v)\}
=\langle\phi_a(u),\phi_a(v)\rangle.
\]
Thus, for any finite words \(w_i\) and scalars \(\alpha_i\),

\[
\sum_{i,j}\alpha_i\alpha_j K(w_i,w_j)
=\mathbb{E}_a\left\|\sum_i\alpha_i\phi_a(w_i)\right\|_2^2\geq 0.
\]

The collision function is PSD. An empirical average over a fixed finite
collection of seeds is PSD by the same argument. This proof establishes
kernel validity; it does not establish a useful sequence learner or a
KSKBL-specific contribution.

## Adversarial prior-art comparison

1. **Polynomial fingerprint and update.** Karp and Rabin's randomized
   pattern-matching work uses polynomial fingerprints for strings. The
   Horner update above is the same polynomial-evaluation fingerprint family.
   Applying it to the whole prefix instead of a fixed matching window changes
   the use case, not the underlying fingerprint mechanism.
2. **Hash-based kernels.** Shi et al. (AISTATS 2009) propose Hash Kernels for
   efficient kernel computation on data streams and sparse feature spaces,
   with applications including strings and graphs. This is direct prior art
   for using randomized hashing to form or approximate kernels. It is not
   asserted to use the exact prefix-residue collision kernel written here.
3. **Sequence kernels.** Király and Oberhauser (JMLR 2019) give a general
   sequentialization that turns a domain kernel into a PSD kernel for ordered
   sequences and relates classical sequence kernels to the framework. This
   occupies the broad sequence-kernel construction space, but it does not
   establish equation-level equivalence to this hash family.
4. **Random string features and learning.** Wu et al. (KDD 2019) define
   positive-definite global string kernels through random feature maps and
   produce Random String Embeddings for linear classifiers. This is prior art
   for random sequence features coupled to a learner, while using different
   features and kernel definitions.

The record supports overlap in the fingerprint, hashing-to-kernel, and
randomized sequence-feature components. The retrieved sources do not show
that the exact combination above is a full-model reproduction of any one
paper. Conversely, no independent learning mechanism, capability theorem,
or resource-matched advantage distinguishes the combination from those
established components. Under the project's rule against presenting
mechanical combinations as the core contribution, this direction is rejected
before a numbered candidate is opened.

## Learning and resource gaps

- With \(m\) fixed seeds, the causal fingerprint state uses \(m\) residues,
  or \(m\lceil\log_2 p\rceil\) bits per sequence. Each token costs \(O(m)\)
  modular multiply-add operations; comparing two states for the empirical
  collision kernel costs \(O(m)\).
- The exact expectation over all \(p\) seeds costs \(O(p)\) updates per token
  if maintained incrementally. A small seed sample defines a different,
  empirical PSD kernel.
- A kernel classifier over training examples must specify support storage and
  query-to-support kernel work; storing training fingerprints grows with the
  number of training examples.
- A one-hot feature map has \(p\) buckets per seed. A trainable table over
  those buckets has corresponding parameter and access costs. Treating the
  integer residue itself as a numeric feature changes the kernel and is not
  justified by the PSD proof above.
- The direction gives no objective, gradient rule for the random seeds,
  bounded-memory learner, generalization result, or task-specific
  prediction guarantee. Fixed-width hashing is lossy, and the collision
  bound weakens as maximum sequence length grows relative to \(p\).
- No experiment was run. No performance, accuracy, or learning claim follows.

## Decision and follow-up constraint

Do not open K19 or add this mechanism to the KSKBL core. Do not use
“keyless” to imply originality: the update needs no explicit Key projection,
but that fact is not a distinct kernel-learning mechanism.

Future hashing directions must begin with a learning problem that requires a
specific kernel-induced operation, prove a property not inherited directly
from polynomial fingerprinting or established hash-kernel methods, and
account for the learner's complete state, parameters, and per-token compute.
If the learner uses an indexed table or stored support set, audit that access
against the KSKBL no query-to-history retrieval rule.

No code, tests, experiments, or benchmark results were added or run.
K0–K18 remain rejected; Phase 1 and Phase 3 remain open; Phases 4–6 remain
incomplete. This direction screen is not a global originality determination.

## References

- Richard M. Karp and Michael O. Rabin. 1987. “Efficient Randomized
  Pattern-Matching Algorithms.” *IBM Journal of Research and Development*,
  31(2), 249–260. [DOI](https://doi.org/10.1147/rd.312.0249).
- Qinfeng Shi, James Petterson, Gideon Dror, John Langford, Alex Smola,
  Alex Strehl, and S. V. N. Vishwanathan. 2009. “Hash Kernels.”
  *Proceedings of the Twelfth International Conference on Artificial
  Intelligence and Statistics*, PMLR 5, 496–503.
  [PMLR paper](https://proceedings.mlr.press/v5/shi09a.html);
  [full text](https://jmlr.org/papers/volume10/shi09a/shi09a.pdf).
- Franz J. Király and Harald Oberhauser. 2019. “Kernels for Sequentially
  Ordered Data.” *Journal of Machine Learning Research*, 20(31), 1–45.
  [JMLR paper](https://www.jmlr.org/papers/v20/16-314.html).
- Lingfei Wu, Ian En-Hsu Yen, Siyu Huo, Liang Zhao, Kun Xu, Liang Ma,
  Shouling Ji, and Charu Aggarwal. 2019. “Efficient Global String Kernel
  with Random Features: Beyond Counting Substructures.” *Proceedings of the
  25th ACM SIGKDD Conference on Knowledge Discovery and Data Mining*.
  [DOI](https://doi.org/10.1145/3292500.3330923);
  [arXiv full text](https://arxiv.org/abs/1911.11121).
