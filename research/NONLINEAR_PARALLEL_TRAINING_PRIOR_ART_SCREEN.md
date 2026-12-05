# Nonlinear parallel-training prior-art screen

## Status

This is a targeted prior-art screen, not a KSKBL candidate. It separates
associative summaries of the original recurrence from methods that parallelize
an iterative solve or define a tree-composed model. The review was performed
on 2026-12-05. Primary papers were inspected as cited below; no code, data, or
reported experiment was copied or reproduced. Human review remains pending.

## Research question

Does the failure of an exact fixed-size associative summary for a nonlinear
state transition imply that the recurrence cannot be trained in parallel?

No. It rules out only the specified summary-scan representation. Prior work
parallelizes nonlinear recurrent computation by solving a whole-sequence
system with Newton-style iterations, or defines a different hierarchical
tree model. Neither route, by itself, supplies a positive-definite sequence
kernel or a KSKBL core.

## Mechanism distinctions

### DEER and stabilized variants

Lim et al. introduced DEER, which evaluates a nonlinear sequential model in
parallel by casting its hidden-state path as a fixed-point problem and
applying a parallel Newton method. Gonzalez et al. later analyzed DEER's
scaling and numerical stability, then introduced quasi-Newton and
Levenberg–Marquardt/Kalman-smoothing variants. For their discrete-time
setting, their theorem states that undamped Newton converges in at most the
sequence length in the mathematical model. This theorem does not eliminate
the finite-precision instability discussed in the same paper. The follow-up
reports a dense-Jacobian cost of \(O(TD^3)\) work and \(O(TD^2)\) memory per
iteration. Those costs and stability properties depend on the Jacobian
representation and implementation.

This is not a fixed-size summary of each chunk's original nonlinear
transition. It parallelizes each correction in an iterative whole-sequence
solve. The iteration count, Jacobian representation, finite-precision
behavior, and state-path memory remain part of the algorithmic cost.

### ParaRNN

Danieli et al. present a framework that applies Newton iterations and
parallel reductions to the nonlinear equations induced by an RNN recurrence.
The ICLR 2026 paper gives explicit Jacobians for adapted GRU and LSTM cells
and describes PyTorch reference and CUDA-accelerated implementations. The
reported efficient variants impose structured Jacobians; the paper notes
that diagonal Jacobians remove hidden-state mixing, while other structures
can be supported when their reductions remain efficient.

This is prior art for training nonlinear recurrent cells in parallel. It
does not define a Mercer kernel that determines the state update. Reported
runtime and language-model results were not reproduced here.

### GTF-DEER for dynamical-system reconstruction

Hess, Götz, and Durstewitz study linear training-time recurrences and
nonlinear recurrences trained with DEER for dynamical-system reconstruction.
Their Generalized Teacher Forcing variant supplies data-dependent forcing
for the nonlinear solve and targets long-time-scale system reconstruction.
This is a task-specific training method, not a sequence-history kernel or a
new KSKBL state operator. The paper's results were not reproduced.

### Parallel Recursive LSTM

Gaudreault and Mao describe a balanced-tree model that maps tokens to latent
states and recursively merges them with a learned gated composition block.
The tree is an execution schedule; the paper does not require the merge to
be associative. This changes the computation from a specified left-to-right
recurrence and is not evidence that the original recurrence has a compact
associative summary. Only the arXiv abstract was inspected, so details of its
full model, causal-prefix behavior, and formal guarantees remain unchecked.

## Comparison with the composition boundary

For token transitions \(T_x\), an exact fixed-size scan of the original
left-fold recurrence needs a summary homomorphism and an action that
reproduces every chunk map. Function-composition associativity alone is not
enough. DEER and ParaRNN use a different construction: each Newton correction
has a structured linear system whose solve can be scanned, then the whole
sequence is refined over iterations. PR-LSTM uses a tree-defined computation
whose parenthesization is part of the model semantics.

These distinctions prevent two unsupported conclusions:

1. Failure of a compact summary scan does not prove that nonlinear recurrence
   training must be sequential.
2. Parallel training of a nonlinear recurrence does not, by itself, establish
   a new sequence architecture or satisfy the project's Kernel-Based
   requirement.

The current composition note therefore gives a representation-specific
degree-growth result only. It is neither a lower bound on all parallel
algorithms nor a novelty result. Any later candidate must compare its exact
training semantics, iterations, memory, work, numerical stability, and kernel
role with these prior methods.

## KSKBL relation

The reviewed DEER, ParaRNN, and GTF-DEER formulations specify recurrent
state computations and parallel training methods, not a positive-definite
kernel on histories whose evaluation changes inference. PR-LSTM's inspected
abstract likewise does not specify such a kernel. These are adjacent
parallelization prior art, not complete-model equivalents to a hypothetical
KSKBL learner. They do, however, occupy parallelization as a generic
capability for nonlinear recurrent models. The separate kernel/state overlap
from RKM, EWS, Volterra signatures, and RFSF remains documented in
`ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md`.

No KSKBL candidate was opened, no originality status changed, and no model
code was added. Phase 1 remains non-exhaustive; Phase 2 and Phase 3 remain in
progress; Phases 4–6 remain incomplete.

## Primary sources

- Yi Heng Lim, Qi Zhu, Joshua Selfridge, and Muhammad Firmansyah. 2024.
  “Parallelizing non-linear sequential models over the sequence length.”
  ICLR 2024. The official proceedings paper was inspected; detailed DEER
  convergence and scaling analysis below is from Gonzalez et al.'s follow-up.
  <https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3bfbd65743e60c685a3845bd61ce15f-Abstract-Conference.html>.
- Xavier Gonzalez, Andrew Warrington, Jimmy T. H. Smith, and Scott W.
  Linderman. 2024. “Towards Scalable and Stable Parallelization of Nonlinear
  RNNs.” NeurIPS 2024.
  <https://proceedings.neurips.cc/paper_files/paper/2024/file/0b2b199fdd52089b31d3a0120e400b2a-Paper-Conference.pdf>.
- Federico Danieli, Pau Rodríguez, Miguel Sarabia, Xavier Suau, and Luca
  Zappella. 2026. “ParaRNN: Unlocking Parallel Training of Nonlinear RNNs for
  Large Language Models.” ICLR 2026.
  <https://openreview.net/pdf/b1bbe46f56edc2078caf7c9ebf274793c27ab855c.pdf>.
- Florian Hess, Florian Götz, and Daniel Durstewitz. 2026. “Parallel-in-Time
  Training of Recurrent Neural Networks for Dynamical Systems
  Reconstruction.” arXiv:2605.12683v2.
  <https://arxiv.org/abs/2605.12683>.
- Tristan Gaudreault and Yongyi Mao. 2026. “Parallel Recursive LSTM.”
  arXiv:2605.17108.
  <https://arxiv.org/abs/2605.17108>. Abstract only inspected.
