# Prefix-scan and recurrent-kernel boundary

## Status

This is a targeted prior-art screen, not a KSKBL candidate. It does not alter
the rejected status of K0–K11 or establish global originality. The source
review was performed on 2026-12-05. No paper source code was copied or
executed, and no model or benchmark experiment was reproduced. A separately
authored symbolic audit is stored in `research/diagnostics/` and described
below.

## Research question

Can a kernel-defined, keyless sequence operator retain a compact recurrent
state and support parallel training while preserving its specified online
semantics?

The question matters because Liang et al.'s recurrent kernel machine (RKM)
provides direct prior art for kernel-based recurrent sequence prediction, but
its nonlinear memory update is sequential as written. Parallel computation
and sequential inference must be compared at the level of the exact state
operator and semantics, not inferred from the use of a kernel.

## RKM's sequential update

Liang et al. define a memory-cell recurrence

\[
c_t = \widetilde{X}x_t + q_\theta(c_{t-1}),\qquad
h'_t = q_\theta(c_t),\qquad y_t = A h'_t.
\]

The paper describes the hidden output computation as sequential and notes
that this undermines parallel computation during training. The input-filter
convolutions can be computed over sequence positions, but this fact alone
does not remove the dependency through `q_θ(c_{t−1})`. This observation
concerns the paper's stated recurrence; it is not a lower bound against all
possible reformulations of an RKM.

## Prefix-Scannable Models

Yau et al. (ICLR 2026) define a Prefix-Scannable Model (PSM) through a chunk
encoder `Enc`, a binary aggregation operator `Agg_θ`, an inference module
`Inf_φ`, and an identity element. Training applies a static Blelloch scan to
the chunk encodings. Their online binary-counter algorithm reproduces the
same prefix tree using one root per set bit in the number of chunks, at most
`floor(log2 r) + 1` roots for `r >= 1`. The paper states linear work and
logarithmic parallel depth for training, claims constant amortized
aggregation work online, and states logarithmic inference memory, with chunk
and module costs detailed separately. Let `R` denote the number of encoded
chunks in a stream.

### “State kernel” is not a positive-definite kernel

Yau et al. use the term *state kernel* in Definition 2.1 for the transition
map `U: M × A → M`, together with an identity state. In this usage,
“kernel” means the state-update operation. The definition does not specify
a symmetric function on pairs of histories or states, nor does it impose
positive semidefiniteness on finite Gram matrices. Their `Agg_θ` is likewise
a binary state-composition map, not a Mercer kernel by virtue of its name.

This is terminology from the paper's model formalism, not evidence that a
PSM is Kernel-Based under the KSKBL definition in `FOUNDATIONS.md`. A PSM
can be causal, keyless, and scan-compatible while still having no
positive-definite kernel in its core computation. A KSKBL candidate must
define and verify its own kernel and show where it changes inference or
learning. See P137 in `PITFALLS.md`.

### Operation-count audit of emitted prefixes

Algorithm 2 also reconstructs the emitted prefix `p` by folding all occupied
roots from most-significant to least-significant bit. After `m` chunks this
loop makes `popcount(m)` calls to `Agg_θ` as printed (or one fewer if the
identity operation is elided). This is separate from the carry merges, whose
total count is linear. Across a complete stream, the printed prefix-fold
loops therefore make

\[
\sum_{m=1}^{R}\operatorname{popcount}(m)=\Theta(R\log R)
\]

aggregation calls, not `O(R)`. Appendix E's amortized constant claim counts
the carry merges but does not account for the displayed per-prefix fold.

An `O(log R)`-space cache removes this repeated fold: store, alongside
each occupied root, its left fold with all more-significant occupied roots.
When a carry replaces lower roots at level `k`, the higher roots remain
unchanged; combine their cached prefix once with the new carry to set the
prefix cache at `k`. The emitted prefix is then the cache at the least
significant occupied root. This preserves the paper's MSB-to-LSB
parenthesization and adds at most one aggregation per insertion, while the
carry merges remain amortized constant. This is a mathematical repair to the
operation accounting, not a KSKBL mechanism, and it is not described in the
paper's pseudocode inspected here. No KSKBL core implementation or hardware
benchmark was run; a finite symbolic consistency check is reported below.

More explicitly, let `r_k` denote an occupied root at level `k`, and cache
`P_k`, the left fold of all occupied roots from the most-significant level
through `k`. A carry at level `k` clears all lower roots and creates a new
root `u` at `k`; roots above `k` are unchanged. If `j` is the nearest
occupied level above `k`, set `P_k = Agg_θ(P_j, u)`. If no such `j` exists,
set `P_k = u`. The cache at the least-significant occupied level is the
emitted prefix. This invariant follows directly from the MSB-to-LSB fold
order and requires one new aggregation per insertion.

The discrepancy is recorded as a pseudocode/accounting gap, not as proof that
the paper's PSM complexity claim is false. The cached-prefix augmentation
uses `O(R)` `Agg_θ` calls and `O(log R)` root and prefix values. Its simple
array lookup also makes `O(R)` total slot inspections over a stream. To see
this, after inserting `m` chunks let `d` be the gap between the positions of
the lowest and second-lowest set bits of `m`; a power of two has zero probes.
For `R = 2^L`, exactly `2^(L-d) - 1` prefixes have gap `d`, for
`1 ≤ d < L`. Thus total probes are

\[
\sum_{d=1}^{L-1} d(2^{L-d}-1) < 2R.
\]

For arbitrary `R`, comparison with the next power of two gives a bound below
`4R`. This is an amortized bound on root-array inspections under unit-cost
slot access; it is not a hardware latency result. The paper's displayed loop
does not include the cached-prefix augmentation.

The standalone diagnostic
`research/diagnostics/psm_prefix_cache_audit.py` compares exact symbolic
parenthesizations from the printed root fold, cached update, and an
independently constructed static Blelloch scan. Every prefix through
`R = 512` matched. Non-power-of-two lengths 3, 7, 17, 37, and 255 also
matched after right-padding with identity leaves to the next power of two.
At `R = 512`, it reports 2,816 `Agg_θ` calls for the printed procedure,
1,013 for the cached update, and 968 root-level inspections. This finite check
validates the transition implementation and operation counts, not the general
proof or device runtime.

For associative `Agg_θ`, the tree prefixes equal the ordinary left-to-right
recurrence. For a non-associative operator, the tree parenthesization defines
the result and can differ from a sequential left fold. The PSM paper states
this distinction explicitly and proves that its online binary-counter
procedure reproduces the static tree, not an arbitrary left-fold recurrence.

An elementary witness makes the semantic difference explicit. Define

\[
a\oplus b = a+b+a^2b^2.
\]

Zero is a two-sided identity, but the operation is not associative:

\[
(1\oplus1)\oplus2 = 41,\qquad
1\oplus(1\oplus2) = 57.
\]

This witness is not a kernel, learner, or candidate mechanism. It only
illustrates why a non-associative parallel tree must be treated as part of a
model's mathematical semantics. Chunk size, tree shape, and token-to-chunk
boundary may affect the operator and require explicit definition.

## Relation to KSKBL requirements

The PSM framework is prior art for general prefix-tree computation and
sequential/parallel consistency under its stated tree semantics. It rules out
claiming the generic use of a prefix scan, binary-counter streaming, or
non-associative tree aggregation as a new KSKBL contribution.

PSM membership alone does not make a model Keyless or Kernel-Based. The
framework does not require a positive-definite kernel, and its
Transformer-PSM instantiation uses a Transformer aggregation module. A
concrete KSKBL candidate would still need to define and verify its kernel,
state meaning, read/write behavior, and absence of query-addressed retrieval.

The non-associative PSM inference state uses `O(log r)` aggregate roots, not
a fixed-size state as `r` grows. Associative affine recurrences can use a
fixed-dimensional state, but their scan construction and broad model family
are established prior art. No mathematical equivalence between PSMs and the
full RKM family is claimed. In particular, applying a PSM tree to the RKM
recurrence does not preserve ordinary RKM step outputs unless one proves an
appropriate associative closure or an exact representation of recurrence
composition.

## Disposition

No K12 candidate is opened. This screen narrows the design constraints:

1. Specify whether parallel evaluation must match a left-to-right recurrence
   or instead defines a fixed tree-parenthesized model.
2. Count the state stored at inference and distinguish fixed state from
   logarithmically growing aggregate stacks.
3. Prove chunk-boundary and tree semantics before claiming full-sequence,
   chunked, and tokenwise equivalence.
4. Audit the actual aggregation module for both positive-definite kernel use
   and keyless reads; the PSM abstraction guarantees neither.
5. Compare any scan, tree, or associative-composition claim against PSMs and
   established affine-recurrence scans.

No task-specific capability or candidate update operator follows from this
screen. Phase 1 and Phase 2 remain in progress. Phase 3 remains open, and
Phases 4–6 remain incomplete.

## Primary sources

- Kevin J. Liang, Guoyin Wang, Yitong Li, Ricardo Henao, and Lawrence Carin.
  2019. [Kernel-Based Approaches for Sequence Modeling: Connections to Neural
  Methods](https://papers.nips.cc/paper_files/paper/2019/file/7e9e346dc5fd268b49bf418523af8679-Paper.pdf).
  The primary full text was inspected for the memory-cell recurrence and its
  sequential-computation limitation.
- Morris Yau, Sharut Gupta, Valerie Engelmayer, Kazuki Irie, Stefanie
  Jegelka, and Jacob Andreas. 2026. [Sequential Parallel Duality in Prefix
  Scannable Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4fef2f009c960581664363987fbe34d5-Abstract-Conference.html).
  The official ICLR proceedings record and [full paper
  PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/4fef2f009c960581664363987fbe34d5-Paper-Conference.pdf)
  were inspected for the PSM definition, including Definition 2.1's use of
  “state kernel” to mean a transition map, the associative affine scan,
  non-associative tree semantics, binary-counter inference, theorem, and
  stated complexities. This screen distinguishes that term from a
  positive-definite/Mercer kernel.

The paper experiments were not reproduced. This is a targeted mechanism
screen, not a complete literature or patent search. Human review remains
pending.

## Follow-up: kernel-state summary closure

`ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md` adds a representation-specific
counterexample: for the RKM-compatible scalar transition
`T_x(c) = x + c^2`, composed-map polynomial degree doubles with each token.
This excludes bounded-degree polynomial summaries for that transition family,
not all fixed-size encodings or parallel algorithms. DEER and ParaRNN show
that iterative whole-sequence solvers can parallelize nonlinear recurrence
training without a compact summary of the original transition; PR-LSTM uses
tree-defined semantics. These routes are screened in
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md`. The kernel/state/scan prior
art from EWS, Volterra signatures, and RFSF remains documented in the
composition note. No KSKBL candidate or novelty gap was established; P157 and
P158 record the scope pitfalls.
