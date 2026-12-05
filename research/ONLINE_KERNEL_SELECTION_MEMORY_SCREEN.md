# Memory-bounded online kernel selection screen

## Source and scope

Jun-Fan Li and Shi-Zhong Liao, “Learnability in Online Kernel Selection with
Memory Constraint via Data-dependent Regret Analysis,” *Journal of Computer
Science and Technology* 40 (2025), 73–84,
[DOI 10.1007/s11390-024-2896-z](https://doi.org/10.1007/s11390-024-2896-z),
[arXiv:2407.00916](https://arxiv.org/abs/2407.00916). The arXiv full text was
inspected for the problem setup, buffer framework, algorithms, theorem
statements, and experimental methodology. The experiments and code were not
reproduced.

This review tests a possible direction in which KSKBL would adapt among
sequence kernels under a bounded support-memory budget. It is a prior-art
screen, not a candidate proposal.

## Mathematical mechanism

The paper studies an online stream of supervised examples
\((x_t,y_t)\), a finite family of positive-semidefinite kernels
\(\{\kappa_i\}_{i=1}^K\), and a memory budget represented through bounds on
buffers of observed examples. Each kernel expert maintains an RKHS
hypothesis with a finite expansion over buffered examples, of the form
\[
f_{t,i}(x)=\sum_{j\in S_{t,i}}a_{t,i,j}\,\kappa_i(x_{t,i,j},x).
\]
It updates the expert hypotheses with optimistic mirror descent and combines
their predictions using prediction with expert advice. Its buffer framework
uses adaptive sampling and removes a portion of a buffer when it reaches its
budget. The paper proves data-dependent regret bounds for hinge and smooth
losses. Under the stated assumptions, the smooth-loss result permits a
\(\Theta(\log T)\) buffer budget when the comparator's cumulative loss is
sublinear. These are online supervised-learning guarantees, not sequence
state-capacity or neural-learning results.

The budget is defined in abstract memory quanta and related to buffer size by
an assumption. It is not a measurement of bytes, activation memory, device
traffic, or recurrent-state storage. The paper's algorithm retains selected
examples and uses kernel evaluations against them; this is a support-buffer
learner, not a recurrence that summarizes an arbitrary input prefix into a
fixed-dimensional feature state.

## Relation to KSKBL

- **Shared objective area:** online prediction, positive-semidefinite
  kernels, finite memory, and data-dependent prediction guarantees.
- **Different operator:** the source updates RKHS predictors represented by
  buffered supervised examples. It does not define a kernel over causal
  sequence prefixes or a kernel-induced recurrent state transition.
- **Sequence adaptation:** setting \(x_t=H_t\) and choosing a sequence
  kernel would produce a standard support-vector predictor over stored
  histories. This substitution is not an independent KSKBL mechanism; it
  also makes the support-history storage and similarity-based read explicit.
- **Keyless classification:** the paper's buffer stores training examples,
  not a token-indexed key/value cache for one active sequence. Whether a
  particular sequence-context adaptation satisfies the project's operational
  Keyless rule depends on what the support points retain and how prediction
  retrieves from them. The existing foundation requires that storage and
  retrieval to be audited separately; this source alone does not settle it.
- **Resource comparison:** a buffer count cannot be equated with a byte,
  token, or model-state budget without accounting for example shape, labels,
  coefficients, kernel-evaluation cost, and any context length.

## Adversarial conclusion

The paper is direct prior art for memory-bounded online selection among
kernel hypothesis spaces and data-dependent regret analysis. Reusing its
buffer, expert aggregation, adaptive sampling, or pruning organization as a
KSKBL core would adopt a published algorithmic framework and is excluded from
an originality claim. A future sequence-kernel proposal would need an
independently derived inference-time operator and a theorem or falsifiable
capability beyond both this support-buffer learner and the existing
recurrent-kernel and predictive-state prior art. No candidate was opened.

This is not complete-model equivalence to a causal neural sequence learner,
and it is not a global originality determination. The reported benchmark
results were not independently reproduced.
