# Echo prior-art and causality audit

## Audit status

- Record: P191, Phase 1 prior-art and equation-consistency screen.
- Candidate: None. K19 is not opened.
- Originality conclusion: No KSKBL originality claim follows from this audit.
- Source: Sridhar and Johansen, “Echo: KV-Cache-Free Associative Recall with Spectral Koopman Operators,” CAIS 2026, pp. 964–989, DOI [10.1145/3786335.3813146](https://doi.org/10.1145/3786335.3813146); primary [arXiv HTML](https://arxiv.org/html/2605.06997v1), arXiv:2605.06997v1.
- Source access: The primary arXiv v1 HTML was inspected, including Sections 3.2 and 3.5, Appendices E, F, and I, and the stated causal chunk protocol. The published conference metadata was checked. No official implementation or experiment was reproduced.

## Research relevance and overlap

Echo estimates a linear map from learned key features to values by ridge regression. It accumulates key Gram, adjacent-key cross-temporal covariance, and value-key covariance statistics, then estimates a whitened Koopman operator and applies a power filter. The paper describes fixed-size inference state and causal chunk training.

The mechanism is relevant prior art for constant-state kernel-ridge retrieval and learned temporal operators. Its ridge regression uses the ordinary finite-dimensional linear kernel on explicit projected keys. The paper does not define a positive-definite scalar kernel over complete observed histories as its core primitive. More decisively for KSKBL's operational gate, it learns separate key and query projections and retrieves by applying the current query to a history-derived key-space operator. It therefore fails the project's strict Keyless criterion. This is component and objective-family overlap, not a proof of complete-model equivalence to any rejected KSKBL candidate.

The spectral power filter, cross-temporal covariance, fixed sufficient statistics, and query-to-key read remain established source mechanisms. KSKBL must not adopt or repackage them as its independent core. The audit does not classify every possible use of Koopman operators or ridge regression.

## Causality check for sequence-max normalization

The paper defines a shared normalization factor as the maximum key norm over positions in the sequence. Its causal training section forms operator statistics from preceding chunks. These two statements do not, by themselves, guarantee causal outputs: the shared maximum can depend on a token after the query.

Let the unnormalized statistics of the history available to a query be

\[
G_0=\sum_i z_i z_i^\top,\qquad
M_0=\sum_{i>1}z_i z_{i-1}^\top,\qquad
C_0=\sum_i v_i z_i^\top,
\]

and let \(q\) be its unnormalized query. Under the paper's shared scale \(m\) and fixed ridge coefficient \(\varepsilon>0\),

\[
G_m=G_0/m^2+\varepsilon I,\quad
M_m=M_0/m^2,\quad
C_m=C_0/m,\quad
q_m=q/m.
\]

For the stated \(K=0\) ridge readout, direct substitution gives

\[
\hat y_m=\eta C_mG_m^{-1}q_m
=\eta C_0(G_0+\varepsilon m^2I)^{-1}q.
\]

Thus the normalization scale remains in the predictor through the ridge term. If \(m\) is a maximum over the full training sequence, a future key can change an earlier query output even though that future key is absent from the earlier query's exclusive-prefix statistics.

The default \(K=2\) rule also has a scalar witness. Set raw history keys to \(z_1=z_2=1\), values to \(v_1=0,v_2=1\), and the current query to \(q=1\). Then \(G_0=2\), \(M_0=1\), and \(C_0=1\). Choose the allowed scale parameter \(\gamma=1\), \(\eta=1\), and \(\varepsilon=10^{-3}\). The whitened scalar transition is \(1/(2+\varepsilon m^2)<1\), so the stated spectral normalization does not change it. The head output is

\[
\hat y_m=(2+\varepsilon m^2)^{-3}.
\]

Appending a future key of norm 2 after the query changes the full-sequence maximum from \(m=1\) to \(m=2\), while leaving the query's preceding raw statistics unchanged. The head outputs are approximately 0.124813 and 0.124253, respectively. This is an equation-level counterexample to exact causal invariance for the scalar head under the stated global normalization and positive ridge. A zero-initialized output projection can hide the difference at initialization; the architecture does not constrain that projection to remain zero after learning. The witness is recorded in `diagnostics/echo_sequence_max_causality_witness.py`.

This finding is scoped to the equations as written. It is not a reproduction of the authors' implementation, a claim about their reported benchmark results, or a claim that every trained full model exhibits a measurable quality impact. A prefix-local normalization or a scale-aware regularizer could change the conclusion, but would define a different training computation and require its own validation.

## Rescaling note

The paper's normalization footnote suggests that accumulated statistics could be rescaled by the squared ratio of old and new maximum norms. The raw normalized statistics have different scaling degrees:

- The data part of \(G\) and the cross-temporal matrix \(M\) scale with \(m^{-2}\).
- The value-key covariance \(C_v\) scales with \(m^{-1}\), because values are not divided by \(m\).
- The query scales with \(m^{-1}\).
- The ridge term \(\varepsilon I\) is invariant when the statistics are stored in normalized coordinates.

Consequently, changing the scale from \(m_{old}\) to \(m_{new}\) requires the second-order data sums to use \((m_{old}/m_{new})^2\), the value-key covariance to use \(m_{old}/m_{new}\), and the regularizer to be restored as \(\varepsilon I\). Applying one squared factor to every statistic is not algebraically valid unless that statement is intended to cover only the second-order data sums. This is an equation-level observation, not a claim about undocumented implementation details.

## KSKBL decision

Record Echo as substantial adjacent prior art for constant-state, kernel-ridge key-value retrieval and cross-temporal operator estimation. Do not classify it as Keyless under the repository definition; its explicit query and key projections are central to retrieval. Do not claim full-model equivalence to K0–K18. Keep all existing candidate dispositions unchanged. No K19, core code, training run, KSKBL test, benchmark, or learning experiment was created. Human originality review remains pending.

## Reproducibility record

The scalar witness is derived from the paper's published equations and uses exact rational arithmetic with \(\varepsilon=1/1000\). Running

```text
python research/diagnostics/echo_sequence_max_causality_witness.py
```

evaluates the stated \(K=0\) and \(K=2\) cases. It is a narrow algebraic witness, not a PyTorch implementation or a full-model replication.
