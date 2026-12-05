# Bounded-memory online kernel learning screen

## Status and scope

- **Date:** 2026-12-05.
- **Phase:** 1, prior-art investigation.
- **Candidate:** None.
- **Disposition:** Adjacent prior art for memory-bounded kernel hypothesis
  learning. It is not a recurrent sequence-state mechanism.
- **Human review:** Pending.

This screen checks whether bounded-memory online kernel classifiers occupy
the same mechanism as a fixed-size kernel state that summarizes a causal token
prefix. Bounded storage alone does not make a model a keyless sequence learner.

## Primary sources inspected

1. Francesco Orabona, Joseph Keshet, and Barbara Caputo, “The Projectron: a
   Bounded Kernel-Based Perceptron,” *Proceedings of the 25th International
   Conference on Machine Learning* (ICML 2008), pp. 720–727,
   [official ICML proceedings page](https://icml.cc/Conferences/2008/abstracts.shtml.html),
   [author-hosted full paper](https://publications.idiap.ch/attachments/papers/2008/orabona-ICML08-2008.pdf),
   DOI [10.1145/1390156.1390247](https://doi.org/10.1145/1390156.1390247).
   The 2009 expanded treatment is Orabona, Keshet, and Caputo,
   [“Bounded Kernel-Based Online Learning,” *JMLR* 10, 2643–2666](https://jmlr.org/papers/v10/orabona09a.html).
2. Yun Liao, Junfan Li, Shizhong Liao, Qinghua Hu, and Jianwu Dang,
   “Ahpatron: A New Budgeted Online Kernel Learning Machine with Tighter
   Mistake Bound,” *Proceedings of the Thirty-Eighth AAAI Conference on
   Artificial Intelligence* (AAAI 2024), pp. 13782–13789,
   [official AAAI paper](https://doi.org/10.1609/AAAI.V38I12.29284).

The full Projectron paper and the AAAI Ahpatron paper were inspected for their
online protocol, hypothesis representation, update, memory policy, and stated
guarantees. Their reported experiments were not reproduced. No third-party
code was copied or executed.

## Mathematical mechanisms

Projectron represents its current hypothesis as a finite kernel expansion

\[
  f_t=\sum_{i\in S_t}\alpha_i k(x_i,\cdot),
\]

over a support set of observed supervised examples. On an update, it tests
whether the new RKHS section can be approximated by projection onto the span
of the current support sections. It retains the projected hypothesis when
the projection error is below a threshold; otherwise, it adds the example to
the support set. Projectron++ also updates on selected low-margin examples.
This bounds the support representation under the paper's rule, but the
resulting size is not a fixed recurrent state dimension chosen independently
of the stream.

Ahpatron first defines an active Perceptron variant, then maintains a support
budget by removing half of the examples and projecting their hypothesis
contribution onto the span of the retained examples. Its proof gives mistake
bounds for online binary classification under the stated RKHS, margin, and
budget assumptions. The state being compressed is the learned classifier
function, represented by support examples; it is not a latent state updated
once per token to summarize a causal prefix.

## Relation to KSKBL

- **Shared components:** positive-definite kernels, online updates, memory
  constraints, and prediction guarantees.
- **Different object:** these methods learn a function over supervised
  examples. Their bounded memory stores examples or support sections used to
  represent that function. KSKBL's proposed core instead requires a kernel
  whose domain and role are explicit in causal sequence-state formation,
  transition, or readout.
- **Sequence-context substitution:** setting \(x_t=H_t\), where \(H_t\) is
  the observed prefix, gives a kernel classifier over stored histories. Its
  prediction evaluates the current history against support histories. That is
  an example-retrieval computation, not a fixed-size keyless recurrent state
  under the repository's operational definition.
- **Scope:** Projectron and Ahpatron do not establish complete-model
  equivalence to a KSKBL neural sequence learner. They do establish that
  bounded-memory online kernel classification, projection-based support
  compression, and mistake-bound analysis are not by themselves new KSKBL
  mechanisms.
- **Resource accounting:** a support budget counts examples, not bytes or
  recurrent-state scalars. A sequence-history support item may itself grow
  with time, and evaluating the kernel against a budget of \(B\) supports
  costs \(B\) kernel evaluations per prediction before accounting for
  sequence-kernel cost.

If each retained example is a full prefix \(H_i=(x_1,\ldots,x_i)\), with
token width \(D\), then storing \(B\) such histories requires
\(D\sum_{i\in S_t} i\) scalar values. The loose worst-case bound at maximum
prefix length \(N\) is \(O(BND)\), not \(O(1)\) in sequence length. This
count excludes labels, coefficients, allocator overhead, and any retained
source buffer. It is a resource-accounting consequence of the support
representation, not a new lower bound for all sequence learners.

## Research consequence

Do not derive a KSKBL core by replacing each online example with a token
prefix in Projectron, Ahpatron, or another support-vector budget method. Such
a substitution retains support-history retrieval and does not supply a
kernel-induced recurrent state update. A distinct candidate would still need
an independently derived causal sequence operator, a learning objective, a
resource model, and a falsifiable capability beyond both bounded-support
kernel learners and the recurrent kernel and predictive-state methods already
screened in this repository.

This is an adjacent prior-art classification, not a novelty finding about KSKBL as a whole. The literature search is targeted and human review remains required.
