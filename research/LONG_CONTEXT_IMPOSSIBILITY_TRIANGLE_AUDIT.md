# Long-context impossibility-triangle audit

## Status

This is a prior-art and proof audit, not a KSKBL candidate. The source is a
withdrawn arXiv preprint. Its main theorem must not be cited as an established
result. A corrected finite-state information bound is derived below from
standard conditional Fano and data-processing inequalities. That derivation is
not claimed as original research.

## Source and version status

Yan Zhou, [*The Impossibility Triangle of Long-Context Modeling*](https://arxiv.org/abs/2605.05066v1), arXiv:2605.05066v1, submitted
2026-05-06. The [official v2 record](https://arxiv.org/abs/2605.05066v2),
submitted 2026-08-06, marks the paper as withdrawn.
The withdrawal comment identifies two substantive errors in the v1 proof:
Equation 11 drops the query key when applying data processing, and the
positivity condition used in Equations 6 and 14 is insufficient. No replacement
version or full v2 proof is available in the inspected record.

The v1 paper defines a causal online state processor, finite-state compactness,
per-token efficiency, and recall on a synthetic associative-recall task. Its
central resource observation is relevant to any fixed-state sequence learner,
including KSKBL. Its recurrence taxonomy includes feature-map linear attention,
but the paper does not propose a KSKBL-style kernel-dependent causal operator.

## Claim scope and KSKBL relation

The paper's intended theorem concerns recalling a number of independent,
uniform key-value pairs proportional to sequence length while also keeping
state size and per-token cost bounded. This is a worst-case memory-capacity
question. It does not show that fixed-state learners cannot predict structured
sequences, exploit source redundancy, or attain useful finite-horizon risk.

For KSKBL, the result is a design constraint: if a future evaluation requires
above-chance recall of an unbounded number of independent uniform values from
a fixed finite-precision state, a Mercer kernel cannot remove the information
capacity limit. The architecture would need to narrow the source/task class,
relax the state or compute budget, or accept a quantified prediction error.
This conclusion does not establish algorithmic equivalence or originality.

## Audit of the finite-state recall argument

Let `V=(V_1,...,V_n)` be independent uniform values in an alphabet of
size `A >= 2`. Let `U` collect all random task information independent of
the values, including keys, filler tokens, markers, and the sampled query
index. Let `S=f(U,V)` be the processor state after the input, and let
\(\widehat V_i\) be a possibly randomized decoder output computed from
\((S,U)\). This conditioning is essential because the decoder receives a
query key that depends on `U`.

If each value has error probability at most \(\varepsilon\), conditional
Fano gives

\[
I(V_i;\widehat V_i\mid U)\geq
c_A(\varepsilon)
=\log_2 A-h_2(\varepsilon)
-\varepsilon\log_2(A-1),
\]

where \(h_2\) is binary entropy. Since \(V_i\) is uniform and independent
of \(U\), and \(\widehat V_i\) is obtained from \((S,U)\), conditional data
processing gives
\(I(V_i;S\mid U)\geq I(V_i;\widehat V_i\mid U)\). Conditional entropy
subadditivity then gives

\[
I(V;S\mid U)
\geq \sum_{i=1}^n I(V_i;S\mid U)
\geq n c_A(\varepsilon).
\]

For a state described by at most \(q\) bits,
\(I(V;S\mid U)\leq H(S\mid U)\leq q\). Therefore

\[
n\leq \frac{q}{c_A(\varepsilon)}
\quad\text{whenever}\quad
0\leq\varepsilon<1-1/A.
\]

The denominator is positive exactly above chance accuracy because the
Fano-error expression is positive for \(\varepsilon<1-1/A\). This standard
argument needs no per-token efficiency assumption: finite-state information
capacity alone bounds this task. It supports a scoped task limitation, not a
general impossibility for sequence learning.

### Identified proof issues in the withdrawn v1

1. **The query key is omitted in Equation 11.** The output
   \(\widehat V_i=\rho(S,K_i)\) depends on both state and query key. In
   general, \(I(V_i;S)\geq I(V_i;\widehat V_i)\) does not follow from data
   processing when \(K_i\) is external side information. Condition on a
   complete value-independent task variable \(U\) containing the query key,
   then use conditional mutual information as above. This matches the
   withdrawal comment in the official arXiv record.
2. **The displayed coarse denominator is not positive under the stated
   accuracy range.** The v1 uses
   \((1-\varepsilon)\log_2 A-1\), but \(\varepsilon<1-1/A\) does not imply
   this quantity is positive. For example, with \(A=2\), it is negative for
   every \(\varepsilon>0\). The exact conditional-Fano constant
   \(c_A(\varepsilon)\) above is positive throughout the stated above-chance
   range and yields a valid bound. The coarse constant remains a valid but
   potentially nonpositive lower bound on information; it cannot be divided
   through when nonpositive. This matches the second error stated in the
   withdrawal comment.
3. **The continuous-state extension needs a clearer numerical model.** The
   v1 Theorem 14 assumes `b`-bit precision per state component, then argues
   that a Lipschitz factor `L^T` creates effective precision
   `b + T log2(L)`. Under a literal finite-precision state representation,
   the state alphabet has at most `2^(db)` elements, so its entropy is at
   most `db` bits at every time; a deterministic transition cannot increase
   that bound. If instead the argument concerns exact-real states with
   finite initial perturbations or a quantized noisy channel, the state
   domain, rounding/noise model, and relation between separation and
   decodability need to be stated and proved. This is an additional audit
   concern, not one of the two reasons named in the arXiv withdrawal notice.

## Adversarial classification

- **Relation:** relevant information-theoretic prior art for bounded-state
  recall and sequence-memory trade-offs.
- **Not equivalent to KSKBL:** the source is a task-capacity analysis, not a
  sequence kernel, learned kernel, state update architecture, or training
  rule.
- **Research status:** the v1 main theorem is withdrawn and contains
  author-acknowledged proof errors. The conditional finite-state bound above
  is independently checked algebra from standard inequalities, not evidence
  that the withdrawn theorem or its architecture taxonomy is valid.
- **Evidence not reproduced:** the reported model experiments and the
  classification of 52 architectures were not reproduced. The literature
  search is not exhaustive, and human review remains pending.

## References

1. Yan Zhou. 2026. [*The Impossibility Triangle of Long-Context Modeling*](https://arxiv.org/abs/2605.05066v1), arXiv:2605.05066v1. The
   [v2 record](https://arxiv.org/abs/2605.05066v2) marks the paper as
   withdrawn and states the two proof errors.
2. Thomas M. Cover and Joy A. Thomas. 2006. *Elements of Information Theory*,
   2nd ed. Wiley. Fano's inequality and data processing are standard tools;
   this audit does not claim them as KSKBL contributions.
