# Signature-feature baseline

## Status

This document describes an attributed implementation of truncated path
signatures. It is a research baseline, not a claim that the signature
mechanism is original to KSKBL. K13 remains rejected as a novel core. The
implementation follows the standard signature feature recurrence described
by Király and Oberhauser (2019), with related recurrent feature and decay
methods documented in the prior-art register.

## Scope and terminology

This baseline treats a sequence as an ordered path of token-derived
increments. Its causal state summarizes the complete processed prefix through
the truncated signature product. It is keyless in the operational sense
that it performs no query-addressed retrieval of stored token values; this
property follows from the established signature construction and is not a
novelty claim. “Kernel-based” refers to the positive-semidefinite inner
product of explicit prefix features. The implementation uses this primal
feature map rather than materializing a pairwise kernel matrix. Learning
updates the token embedding and classifier parameters end to end.

## Inputs and outputs

The core accepts path increments with shape [batch, length, path_dim].
It emits one feature vector after every increment. The optional classifier
maps token IDs to path increments and predicts one label from the final
valid prefix.

The classifier can append a unit clock increment to each valid token. This
records token position and changes the path domain used by the signature.
Padding positions do not update the state.

Token IDs must be integer tensors. The model requires positive batch and
sequence dimensions; supplied lengths must be in [1, N]. Callers must pass
lengths when a batch contains right-padding, because omitted lengths cause all
positions to be treated as valid. The core accepts floating-point increments
and a state with matching batch size, device, dtype, and depth. Create or reset
a stream with init_state. The core exposes step and chunk APIs; the classifier
currently exposes only full-sequence prediction.

## State update

For a truncation depth \(M\), let \(S_t^{(k)}\) be the signature feature at
level \(k\), and let \(\Delta x_t\) be the path increment. The level update is

\[
S_t^{(k)}
=\sum_{j=0}^{k} S_{t-1}^{(k-j)}
\otimes \frac{(\Delta x_t)^{\otimes j}}{j!},
\qquad 0\leq k\leq M,
\]

with \(S_t^{(0)}=1\). The finite feature map is

\[
\phi_M(x_{1:t})=(S_t^{(0)},\ldots,S_t^{(M)}).
\]

For fixed embedding parameters \(\theta\), the induced kernel is
\(K_{M,\theta}(u,v)=
\langle\phi_M(E_\theta(u)),\phi_M(E_\theta(v))\rangle\), where \(E_\theta\)
maps tokens to path increments. It is positive semidefinite because it is an
inner product in the explicit feature space. The readout is a learned linear
classifier over the explicit feature vector. The recurrence does not store
token addresses or retrieve past token values with a query.

## Complexity

Let \(B\) be batch size, \(N\) sequence length, \(D\) token-embedding width,
\(d=D+1\) when the clock is enabled (otherwise \(d=D\)), and \(M\) signature
depth. The recurrent state width is

\[
H=\sum_{k=0}^{M}d^k.
\]

One token update forms \(k+1\) tensor products at level \(k\), so the dense
reference cost is

\[
O\!\left(B\sum_{k=0}^{M}(k+1)d^k\right)=O(BMH).
\]

The equality in asymptotic order treats \(M\geq 1\); the explicit sum is the
more informative bound for small \(d\) and \(M\). Processing a full sequence
costs \(O(BNMH)\), in addition to \(O(BND)\) token embedding and
\(O(BCH)\) final classification for \(C\) classes. Reverse-mode
backpropagation has the same asymptotic arithmetic order,
\(O(BNMH+BND+BCH)\), with a larger constant from saved intermediates.
Training one model update uses one signature core (\(L=1\)); stacking \(L\)
cores is not implemented or evaluated.

The recurrent inference state uses \(O(BH)\) values. The current full-sequence
API also materializes \(O(BNH)\) prefix features. Autograd retains
intermediates on the order of \(O(BNMH)\), in addition to token embeddings
and the returned prefix features. The model has \(VD+C(H+1)\) trainable
parameters for vocabulary size \(V\) and \(C\) classes; the signature
recurrence itself has no trainable parameters. State width grows
exponentially with \(M\) when \(d>1\), which limits practical depth. No
parallel scan or fused kernel is implemented, so the PyTorch reference loops
over tokens sequentially.

## Cost and limitations

The synthetic order experiment checks whether a small classifier can learn
an order-dependent rule from the feature stream. It does not establish
competitive performance, generalization to natural language, or a new
signature algorithm. CPU execution is verified on an Intel Core Ultra 7
270K Plus system with 24 logical processors and 50,873,466,880 bytes of
physical memory. CUDA, XPU, MPS, mixed precision, and compiled execution are
not tested.

## Reproduction

Run the focused tests with:

~~~shell
python -m pytest -q tests/test_signature_core.py tests/test_signature_model.py
~~~

Run the synthetic learning check with:

~~~shell
python -m experiments.synthetic.sequence_order --seed 20261206
~~~

The experiment writes its seed, software versions, platform, model
configuration, metrics, worktree status, and SHA-256 hashes of the model and
experiment source files to results/signature_order.json. Its Git reference
identifies the base revision; the recorded worktree is dirty, so that
revision alone does not reproduce the run.

The depth-two log-signature variant is documented separately in
research/candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md. Its compact state is
information-equivalent to the depth-two signature, but its explicit feature
inner product defines a different kernel and linear readout class.

## Prior art

- Király, Franz J., and Harald Oberhauser. 2019. “Kernels for Sequentially
  Ordered Data.” *Journal of Machine Learning Research* 20(31): 1–45.
  [Paper](https://jmlr.org/papers/v20/16-314.html).
- Tóth, Csaba, Masaki Adachi, Michael A. Osborne, and Harald Oberhauser.
  2025. “Learning to Forget: Bayesian Time Series Forecasting using
  Recurrent Sparse Spectrum Signature Gaussian Processes.” AISTATS 2025.
  [Paper](https://proceedings.mlr.press/v258/toth25b.html).
- Bloch, Alexandre, Benjamin Walker, Joël Mouterde, Sam Morley, Samuel N.
  Cohen, and Terry Lyons. 2026. “Extending SSMs with the Exponentially
  Weighted Signature.” arXiv:2603.19198v3.
  [Paper](https://arxiv.org/abs/2603.19198).
