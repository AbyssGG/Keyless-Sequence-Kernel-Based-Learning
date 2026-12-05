# Online RKHS learning on causal prefixes

## Status

- **Record type:** Phase 1–3 mechanism-family screen, P187.
- **Candidate:** None; K19 is not opened.
- **Question:** Does applying generic online reproducing kernel Hilbert space
  (RKHS) optimization to complete causal prefixes give a new fixed-state,
  Keyless sequence architecture?
- **Disposition:** The generic update is established online RKHS learning.
  Its representer form grows a support expansion; budget and truncation
  methods are also established. A finite explicit feature map reduces to
  standard online linear optimization. None of these reductions alone gives
  a new KSKBL mechanism.
- **Originality classification:** Established generic learning reduction;
  no exact equivalence to a complete KSKBL architecture is claimed.
- **Human review:** Pending.

## Mathematical reduction

Let \(\mathcal{U}\) be the set of finite ordered prefixes and let
\(K:\mathcal{U}\times\mathcal{U}\to\mathbb{R}\) be a positive-semidefinite
kernel with RKHS \(\mathcal{H}_K\). At step \(t\), use the current history
\(u_t=(x_1,\ldots,x_t)\) as an online example with target \(y_t\). For
regularized loss

\[
R_t(f)=\ell(y_t,f(u_t))+\frac{\lambda}{2}\|f\|_{\mathcal{H}_K}^2,
\]

explicit stochastic gradient descent gives

\[
f_{t+1}=(1-\eta_t\lambda)f_t
-\eta_t\ell'_2(y_t,f_t(u_t))K(u_t,\cdot),
\]

where \(\ell'_2\) is a derivative or subgradient with respect to the
prediction. Starting from \(f_0=0\), induction yields the representer form

\[
f_t(\cdot)=\sum_{i=1}^{t-1}\alpha_i K(u_i,\cdot).
\]

The prediction at the current prefix is therefore

\[
f_t(u_t)=\sum_{i=1}^{t-1}\alpha_i K(u_i,u_t).
\]

This is ordinary online RKHS learning on examples whose inputs happen to be
causal prefixes. The kernel domain is a sequence domain, but that choice
alone does not alter the generic online learning rule.

## State, computation, and Keyless audit

1. **Unbounded representer expansion.** The number of support terms can
   increase with \(t\). Predicting requires evaluating the current prefix
   against retained training prefixes. These are support-example reads, not
   automatically token-indexed value reads under the project's narrow
   Keyless definition. The candidate must audit their representation and
   retrieval separately; the growing expansion does not itself provide a
   fixed-size recurrent state.
2. **Truncation or budget.** Keeping only a bounded support set caps storage
   in the number of examples, but still computes current-to-support kernel
   values. The support records must also be represented; storing raw prefixes
   grows with their lengths, while storing cached bounded prefix features
   does not remove the support-example lookup. Whether a specific support
   read satisfies Keyless depends on the exact state and whether it retrieves
   token-indexed past contents.
3. **Explicit finite feature map.** If
   \(K(u,v)=\langle\phi(u),\phi(v)\rangle\) for
   \(\phi(u)\in\mathbb{R}^d\), write \(f(u)=\langle w,\phi(u)\rangle\).
   Then online gradient descent is

\[
w_{t+1}=(1-\eta_t\lambda)w_t
-\eta_t\ell'_2(y_t,\langle w_t,\phi(u_t)\rangle)\phi(u_t).
\]

This primal form uses \(O(d)\) parameter storage and \(O(d)\) vector work
per update after computing \(\phi(u_t)\). It avoids querying stored training
examples and can provide a bounded online predictor when \(\phi\) has a
bounded causal implementation. It is standard online linear learning in an
explicit feature space. A causal finite-state implementation of \(\phi\)
would still need an independent prior-art and operator review; the generic
optimizer supplies no new sequence mechanism.

If the sequence feature map itself requires rescanning the raw prefix, its
feature-computation cost can grow with \(t\). If it uses a recurrent
feature-state, report that state and its update cost separately from the
online learner's \(O(d)\) parameter state. The two states together are the
model's persistent state.

## Prior-art evidence

Kivinen, Smola, and Williamson's NIPS 2001 paper derives online RKHS
updates for classification, regression, and novelty detection. Its
representer expansion grows with observations; under bounded loss-gradient
and kernel-section assumptions, it bounds the error from truncating old
terms by a geometrically decaying tail. The source's finite-memory
conclusion is therefore tied to a chosen truncation horizon and its
approximation bound, and the prediction still evaluates retained support
points. This is not a fixed-size causal state update.

Cheng et al.'s NeurIPS 2006 paper derives implicit RKHS updates and a sparse
bounded-memory variant, SILK, which approximates the predictor by truncating
past observations with insignificant weights. He and Kwok's 2014 online
kernel-learning paper studies randomized support-budget strategies,
including random discarding. These papers establish the broad mechanisms
of online RKHS updates, truncation, and budgeted support management. They
are not sequence-prefix neural architectures, and no full-model equivalence
to KSKBL is claimed.

## Decision

Do not register the generic reduction of online RKHS optimization to prefix
examples as K19. Future candidates must provide more than a sequence-domain
kernel plus a standard online optimizer. They must define an inference-time
causal operator that passes the Keyless rule, show how the kernel changes
that operator beyond a feature-coordinate reparameterization, and account
for both sequence-feature state and learner state. A bounded support set
must be audited separately from token-indexed history retrieval and from the
fixed recurrent state objective.

No code, tests, experiments, or benchmarks were added or run. K0–K18 remain
rejected; Phase 1 and Phase 3 remain open; Phases 4–6 remain incomplete.
This screen is not a global originality determination.

## References

- Jyrki Kivinen, Alex J. Smola, and Robert C. Williamson. 2001. “Online
  Learning with Kernels.” *Advances in Neural Information Processing
  Systems 14*. [Official paper](https://papers.nips.cc/paper_files/paper/2001/file/bd5af7cd922fd2603be4ee3dc43b0b77-Paper.pdf).
- Li Cheng, S. V. N. Vishwanathan, Dale Schuurmans, Shaojun Wang, and Terry
  Caelli. 2006. “Implicit Online Learning with Kernels.” *Advances in Neural
  Information Processing Systems 19*, 249–256.
  [Official paper](https://proceedings.neurips.cc/paper_files/paper/2006/file/a92c274b8be496fb05d95033552eeddd-Paper.pdf).
- Wenwu He and James T. Kwok. 2014. “Simple Randomized Algorithms for Online
  Learning with Kernels.” *Neural Networks* 60, 17–24.
  [DOI](https://doi.org/10.1016/j.neunet.2014.07.006);
  [author-hosted paper](https://www.cse.ust.hk/~jamesk/papers/nn14.pdf).
