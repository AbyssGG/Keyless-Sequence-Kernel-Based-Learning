# Generalized Residual Closure prior-art screen

## Review status

This is a scoped review of a recent theory preprint and its relation to the
KSKBL research boundary. It is not a complete originality review of the
source paper and does not establish a KSKBL candidate. The official arXiv
HTML was inspected on 2026-12-06. No source code, data, model weights, or
reported experiment was copied or reproduced. No candidate or implementation
was opened.

## Source

DongXu Li, [“Generalized Residual Closure: A Unified Theory of Continual
Learning and Recursive Self-Improvement”](https://arxiv.org/abs/2612.04596),
arXiv:2612.04596v1, submitted 2026-12-02. The inspected manuscript describes
itself as a theory paper and specifies a backend-agnostic continual-learning
procedure. See the [official full text](https://arxiv.org/html/2612.04596).

## Research question

Does Generalized Residual Closure (GRC) define a kernel-dependent causal
operator for learning from ordered input prefixes, or does it use “kernel”
for a broader callable-relation object and for a response-space operator?

## Mechanisms inspected

GRC defines a persistent callable relation “kernel,” a temporary active ring,
and a contract-relative residual. Its central update selects a least lawful
change under old-capability and resource constraints. A local differentiable
form uses a protected metric/projector, a model Jacobian, a weighted residual,
and an optional routing term. The executable GRC-Continual procedure wraps an
arbitrary backend, which may itself be recurrent or transformer-based.

The paper's finite Hankel–Schur section builds a matrix from registered past
histories and future tests, predicts a new entry using
\(c^\top H^{-1}b\), and identifies the Schur residual as the rank-increase
condition for the augmented matrix. This is the standard block-elimination
rank identity under the paper's invertibility assumption. The paper itself
connects this result to predictive-state representations, spectral system
identification, and weighted automata.

Its stable–plastic theorem solves a constrained regularized least-squares
problem and forms \(K_{\rm plast}=BP_HB^\top\). This matrix is positive
semidefinite and reduces to the neural tangent kernel when the protection
constraint is absent, the metric is the identity, and \(B\) is the model
Jacobian. In the inspected equations, this is a response-space operator;
the paper does not define it as a scalar Mercer kernel on pairs of complete
ordered prefixes.

## Local algebra check

The block-rank identity in Theorem 4.5 follows by invertible block row and
column elimination. The old block must be invertible as stated; with a
singular old block, the displayed inverse and rank formula do not apply
without a separately derived generalized-inverse condition. This check does
not extend the result beyond the registered finite probe matrix.

For Theorem 4.6, assume the learning metric is positive definite and the step
size is positive. The KKT system for the displayed constrained least-squares
objective gives the feasible projector, then the Woodbury identity yields
the stated closed-form update. The residual after this step is the resolvent
of the positive-semidefinite plasticity operator. This is non-expansive in
Euclidean norm, and in a positive-semidefinite weighted norm when the weight
commutes with that operator, as the source states. These are properties of
this quadratic local update, not a stability result for every backend or for
updates with changing constraints and metrics. This local algebra review
does not verify every theorem or the paper's broader system-level claims.

## Adversarial comparison with KSKBL

The word “kernel” has multiple roles in the paper. The callable relation
kernel in the system definition is not shown to be a symmetric positive-
definite function on sequence prefixes. The positive-semidefinite
\(K_{\rm plast}\) is an operator on residual coordinates derived from a
constrained update; its positivity does not make it a sequence kernel. The
finite Hankel–Schur construction is adjacent to established predictive-state
and realization methods, not a new KSKBL history-read rule by itself.

The inspected material specifies a general continual-learning wrapper, not a
complete causal sequence prediction layer with a token-level state update,
prefix-kernel feature map, and prediction readout that could be compared
equation by equation with a KSKBL core. No direct token-indexed key–value
read was identified in the reviewed equations, but strict KSKBL Keyless
compliance is not established by that absence. The source's full-system
originality and its relation to the full cited literature were not assessed.

## Disposition

Classification for this audit: adjacent theory with component-level overlap
and terminology requiring care. The Schur-complement update and finite
Hankel rank test do not supply a KSKBL sequence mechanism. This is not a claim
that the complete GRC paper is equivalent to prior work or lacks an original
contribution. No KSKBL candidate is admitted, and no originality or
performance claim follows. Human review remains pending. See P212 and the
existing `KERNEL_CAUSAL_STATE_SCREEN.md` for the broader predictive-state,
RKM, kernel-filter, and automata boundary.

## Remaining checks

- Recheck the source's version history before making any public-priority
  statement about later revisions.
- For a future KSKBL proposal, compare its finite past–future rank claims
  against predictive-state, weighted-automata, and realization results under
  the same probe family and rank assumptions.
- Require any use of “kernel-based” to identify the domain, positive-
  definiteness or feature map, and operational dependency in the causal
  state update or readout.
