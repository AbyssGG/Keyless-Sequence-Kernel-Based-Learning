# K2: finite-state predictive-law capacity bound

## Status

- Research date: 2026-12-04.
- Status: Rejected as a new theorem or algorithmic contribution.
- Human review: Pending.
- Core implementation: None.
- Diagnostic: `finite_state_capacity_witness.py`.
- Test: `tests/test_k2_state_capacity.py`.
- Archive commit: [198c863](https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning/commit/198c863374f3126f5909e1807f8fc7aa96e602b3), the initial repository snapshot. K2's research predates Git history; this is not a contemporaneous development commit.

This record derives a necessary capacity condition for a finite-state
predictor. The argument is an elementary metric-packing bound. It is retained
as a design constraint and rejected as a KSKBL novelty claim. It does not
define a sequence-learning mechanism.

## Problem and assumptions

Fix an update count t and a prediction horizon m. Let H_t be the observed
history and let P_h^(m) be the conditional law of the next m-token block
after history h. Each history must have a defined conditional law (for
ordinary observational conditioning, it must have positive probability).
Compare histories at the same t; a free clock, if available, is held fixed.
A deterministic history encoder maps each history to one of at most M states,
e(h) in {1, ..., M}. A decoder q_z^(m) assigns a probability distribution
over m-token blocks to each state. The error is worst-case total variation
distance:

    sup_h TV(P_h^(m), q_(e(h))^(m)) <= epsilon.

Here TV(P, Q) = 0.5 * sum_x |P(x) - Q(x)| for a finite block alphabet. The
statement below also applies to any probability-law metric satisfying the
triangle inequality, provided the corresponding packing is defined.

This is a deterministic finite-state, worst-case, fixed-horizon specification.
It is not an expected-risk, log-loss, autoregressive-generation, or
hardware-latency guarantee.

Assume finite epsilon >= 0, a nonempty history class, and a fixed prediction
horizon and update count. The separated-family size J and state count M are
positive integers. The decoder and model parameters are shared across
histories; any history-dependent side information is part of the encoded
state for purposes of the bound.

## Proposition: predictive-law packing requires states

Suppose there are J histories h_1, ..., h_J whose length-m predictive laws
satisfy

    TV(P_(h_i)^(m), P_(h_j)^(m)) > 2 epsilon  for every i != j.

Then every encoder and decoder meeting the uniform error condition uses at
least J states. If the state has a fixed b-bit representation, then

    M >= J,                 b >= log2(J).

Here b is a nonnegative integer length of a fixed-size bit string. Equivalently,
the integer bit requirement is b >= ceil(log2(J)). Variable-length codes or
history-dependent metadata are outside this statement unless their full set of
possible encodings is counted as states.

Equivalently, let N_pack(2 epsilon; P_m) be the supremum of cardinalities of
finite subsets of P_m whose pairwise TV distances are greater than 2 epsilon.
Then

    b >= log2 N_pack(2 epsilon; P_m).

If this packing number is infinite, no finite number of state bits satisfies
the stated worst-case guarantee.

### Proof

Assume M < J. By the pigeonhole principle, two histories h_i and h_j map to
the same state z. The decoder therefore returns the same distribution
q_z^(m) for both. The triangle inequality gives

    TV(P_(h_i)^(m), P_(h_j)^(m))
      <= TV(P_(h_i)^(m), q_z^(m)) + TV(q_z^(m), P_(h_j)^(m))
      <= 2 epsilon,

contradicting the assumed strict separation. Hence M >= J. A fixed b-bit
state has at most 2^b bit patterns, so 2^b >= J.

The proof uses no kernel and no learning rule. It is a metric-entropy
obstruction to lossy encoding, not a new state update.

## Exact finite witness

Take J distinct deterministic future blocks, so each conditional law is a
different point mass. Pairwise total variation distance is one. With at most
M < J states, some state merges at least s = ceil(J / M) point masses. Any
decoder distribution q for that state has

    max_(i in S) TV(delta_i, q) = 1 - min_(i in S) q(i) >= 1 - 1/s,

because the s probabilities assigned to those outcomes sum to at most one.
The uniform distribution over the merged outcomes attains this radius. A
balanced partition of the J laws into M states therefore has exact
optimal worst-case error

epsilon_star(J, M) = 1 - 1 / ceil(J / M), when 1 <= M < J.

For J = 3 laws and M = 2 states, the exact minimum error is 1/2.

### Minimax derivation

Fix one encoder cluster S containing s distinct outcomes and let q be its
decoder distribution. Under the stated TV convention,

    TV(delta_i, q) = 1 - q(i),
    max_(i in S) TV(delta_i, q) = 1 - min_(i in S) q(i).

Since sum_(i in S) q(i) <= 1, the minimum probability in S is at most 1/s.
Thus every q has worst-case error at least 1 - 1/s. The distribution uniform
on S attains equality, even when the decoder may place mass outside S (that
mass cannot improve the lower bound). For a fixed partition, its best
worst-case error is consequently 1 - 1/s_max, where s_max is its largest
cluster. With J laws and at most M clusters, the pigeonhole principle gives
s_max >= ceil(J/M); a balanced partition attains this minimum. This proves
the formula above. If M >= J, assigning one state to each point mass gives
zero error.

The executable witness computes this closed form with integer ceiling and
exact rational arithmetic. Its tests check representative values, invalid
counts, and the cluster-size term against exhaustive assignments for up to
six laws. These checks validate the closed-form arithmetic and finite
partition-counting step. They do not numerically optimize decoder
distributions, establish the analytic TV minimax bound, verify the general
triangle-inequality proposition, or test a sequence-learning model.

The existing targeted regression was rerun on 2026-12-05 with Python 3.14.7:
`tests/test_k2_state_capacity.py` reported 15 passed in 0.04 seconds. This
checks the finite closed-form arithmetic, input validation, and exhaustive
small-partition cluster term described above. It does not test the analytic
minimax argument or any general state-capacity claim.

## Corollary under worst-case block log loss

Fix a finite block alphabet, update count, and prediction horizon. Let
`q_z^(m)` be the distribution decoded from state `z`. Suppose every history
has expected block log-loss excess at most epsilon nats relative to its own
conditional law:

    sup_h [E_(Y ~ P_h^(m))[-log q_(e(h))^(m)(Y)] - H(P_h^(m))] <= epsilon.

For finite distributions, each bracket is exactly
`D_KL(P_h^(m) || q_(e(h))^(m))`; it is infinite if the decoder assigns zero
probability to an outcome with positive conditional probability. If two
histories share a state, they share the same decoded distribution `q`. Pinsker's
inequality and the triangle inequality therefore give

    TV(P_h^(m), P_h'^(m))
      <= TV(P_h^(m), q) + TV(q, P_h'^(m))
      <= sqrt(epsilon / 2) + sqrt(epsilon / 2)
      = sqrt(2 epsilon).

Consequently, a family of histories whose predictive laws are pairwise more
than `sqrt(2 epsilon)` apart in total variation must map to distinct states.
If `N_pack(r; P_m)` is the supremum size of a finite subset of realized
predictive laws with pairwise TV distance greater than `r`, then

    M >= N_pack(sqrt(2 epsilon); P_m),
    b >= log2 N_pack(sqrt(2 epsilon); P_m)

for a fixed `b`-bit state representation. If excess loss is measured in bits,
replace `epsilon` in the threshold by `epsilon * ln(2)`. The result uses the
standard Pinsker inequality (Duchi, *Introductory Lectures on Stochastic
Optimization*, Appendix A.3, Proposition A.3.2) and the same packing argument
as the preceding proposition. It is not a new theorem or algorithm.

The guarantee is per history and for one fixed finite block horizon. An
average over histories does not imply this pairwise bound without additional
assumptions. The corollary does not establish recursive update closure,
autoregressive-generation error, a finite-precision state bound beyond the
explicit fixed bit encoding, or a useful constant for a particular source.

## Causal update implications and limits

Assume the history encoder is recursively implemented by a deterministic
update, e(h concatenated with x) = U(e(h), x), for every valid next input x.
Define U*(z, empty) = z and
U*(z, w concatenated with x) = U(U*(z, w), x). If e(h) = e(h'), induction
on the length of a shared input string w gives

    e(h concatenated with w) = U*(e(h), w)
                         = U*(e(h'), w)
                         = e(h' concatenated with w).

The base case w = empty is the assumed state collision. For the induction
step, apply the same deterministic U to the equal states and the same next
input x. A decoder that depends only on the resulting state and shared
context therefore returns the same law after that prefix. This proves
closure of the already-assumed recursive representation; it does not prove
that a given history encoder has such an update.

To interpret that output as a conditional future law after an observed
prefix, the extended histories must be valid and the prefix must have
positive conditional probability under each history. Otherwise that
conditional law is undefined; a controlled-input or counterfactual model
would need to define the semantics separately. If the update depends on the
time index or other context, that context must be held equal or included in
the state. If a uniform epsilon guarantee also applies to both extended
histories for the same remaining horizon, the triangle inequality then
requires

    TV(P_(h concatenated with w)^(m), P_(h' concatenated with w)^(m))
      <= 2 epsilon.

Thus a recursively closed predictor cannot merge histories whose valid,
common-prefix continuations violate this condition. The continuation bound
is an immediate corollary of the closure assumption and uniform error
guarantee; it is not a construction of a closed update. K1's two-context
counterexample remains a separate witness that equal one-step laws need not
determine longer continuations for an unrestricted process class.

The bound changes with the problem specification:

- An expected-loss guarantee needs the distribution of histories and their
  probabilities. Worst-case packing alone gives no average-risk conclusion.
- A log-loss or Kullback–Leibler guarantee is not numerically interchangeable
  with total variation without an explicit inequality and its assumptions.
- A fixed-horizon block decoder differs from a generator that feeds each
  sampled output into the next state; errors can accumulate during generation.
- A float tensor's width alone is not a state-bit argument. For a fixed
  shape of H scalars with b0-bit encodings, there are at most 2^(b0 * H)
  payload patterns. Count shape metadata, caches, and every other
  history-dependent side channel as well. Fixed model parameters do not add
  per-history states; parameters updated from the history do.
- An unconstrained infinite-precision real vector can take infinitely many
  values, so its shape alone gives no finite state-count or bit bound. A
  finite reachable set or an explicit quantization/stability condition would
  change the model and must be stated.
- A large worst-case packing may consist of histories with negligible
  probability under a task distribution. It does not by itself imply a
  practical learning limitation.

## Adversarial prior-art comparison

The underlying finite-state capacity question is established. Meron and
Feder (2004) bound asymptotic regret for deterministic and randomized
finite-state universal predictors as a function of their state count. Dar
and Feder (2014) study state-count versus regret for finite-memory prediction
of individual continuous sequences, including exponential-decay machines.
Neither work is mathematically identical to the fixed-horizon TV packing
proposition above; both predate it in the broader finite-state prediction
resource problem.

Two recent preprints are more directly relevant to recursive memory:

- Alvarez (2026, arXiv:2610.13881v1) analyzes evidence needed to preserve
  future updates in cumulative learning and kernel attention. It gives a
  finite-bit average-error law for a specified one-update ridge-regression
  task and exact continuation-state results for kernel attention. It gives
  quantitative results for those specified settings beyond the generic
  counting inequality here, but it is not a theorem for every sequence model.
- Feng and Meng (2026, arXiv:2611.13760v1) distinguish finite-state queries
  about future events from sequential generation on positive hidden Markov
  sources. Their predictor-quantization converse lower-bounds total expected
  block KL by one-step quantization distortion accumulated over time, and
  they derive source-specific finite-state orders. This is close to the
  prediction-versus-continuation distinction; it is not identical to the
  generic fixed-horizon TV packing statement.
- Song (2026, arXiv:2610.08816v2) derives state-dimension versus forecast-risk
  bounds for a specified scalar algebraic-memory target and linear-state
  approximation class. It is not a general finite-bit encoding theorem, but
  it directly occupies target-specific predictive-memory resource bounds.

The source identities, versions, inspected sections, and access limits are
listed in `research/PRIOR_ART.md`. This project did not independently
reproduce these preprints' results; their external peer-review or publication
status was not verified. Their presence is evidence to compare against, not
independent confirmation that every stated theorem is correct.

## Decision and next research constraint

K2 is rejected as a new result: its proof is the standard packing/pigeonhole
argument, and finite-state prediction and recursive-memory resource bounds
already have substantial prior art. No KSKBL core, kernel, training objective,
or update rule follows from it. The useful outcome is a mandatory design
constraint: specify the process class, horizon, prediction loss, history
distribution, precision, and update semantics before claiming a fixed-state
capacity or memory advantage.

Further work should not turn this bound into a compression algorithm by
renaming a quantizer or predictive rate-distortion objective. A future
mechanism needs an independently motivated task and a closed, stable state
update whose predictive value is not already accounted for by the reviewed
PSR, predictive-rate-distortion, finite-state prediction, recurrent-memory,
or kernel-attention literature.

## Supplemental source check: 2026-12-04

The primary arXiv text of Feng and Meng's *Recursive Memory for Prediction
and Generation* was reopened. It explicitly describes a finite-state
generator as having at most one next-symbol distribution per state at each
time and applies the Kullback-Leibler chain rule to accumulate one-step
quantization errors. This is close prior art for recursive predictive memory
and state-limited prediction. It is not the same theorem as K2: K2 is a
single-horizon, worst-case total-variation packing argument for a deterministic
encoder and arbitrary fixed-horizon laws; Feng and Meng analyze sequential
generation and accumulated KL under their stated source and generator
assumptions. The preprint is not independently reproduced here.

A targeted web search for the exact fixed-horizon total-variation packing
statement did not locate an identical sequence-prediction theorem. This
non-match is not evidence of novelty. K2 follows immediately from finite
state counting and the triangle inequality, so its status remains a standard
generic capacity lemma, not a KSKBL contribution.

## K2 novelty recheck: 2026-12-05

The proposition can be restated as a covering-number fact. The decoder's M
output laws form an epsilon-cover of the realized family of conditional
future laws in total variation. A set with pairwise distances greater than
2 epsilon contains at most one point assigned to each cover center, so its
cardinality cannot exceed M. Taking binary logarithms gives the bit bound.
This is the standard packing-versus-covering argument in a metric space,
specialized to predictive laws; it introduces no sequence-specific
mathematical operation.

The additional search rechecked Meron and Feder's 2004 finite-memory
universal-prediction paper through the authors' university record and the
primary publication metadata, and Dar and Feder's 2011 arXiv full text. These
papers establish state-count versus prediction/regret analyses for finite-
state predictors, with different processes, losses, and bounds. They are
prior art for the resource question, not exact statements of K2's TV packing
inequality. The search still did not locate an identical sequence-specific
statement. That absence does not establish novelty because K2 is an immediate
specialization of the generic metric argument.

**Updated assessment:** no substantial innovation is established. At most,
the candidate is a useful way to apply a familiar packing lower bound to a
specified fixed-horizon predictive-law problem. It is not a learning
algorithm, a KSKBL core mechanism, or a nontrivial capacity theorem under a
process-specific model. To support a research contribution, a future result
would need a sharper process-dependent bound, a matching construction, or a
nontrivial theorem that accounts for causal update closure and a precisely
specified state-precision model.

Sources rechecked:

- Meron and Feder, [Finite-Memory Universal Prediction of Individual
  Sequences](https://doi.org/10.1109/TIT.2004.830749); author-affiliated
  metadata and abstract were inspected.
- Dar and Feder, [Finite-Memory Prediction as Well as the Empirical
  Mean](https://arxiv.org/abs/1102.2836); the arXiv full text was inspected.
## K2 adjacent-field audit: 2026-12-05

The audit now separates four neighboring results from the exact K2 statement.

1. **Metric entropy and lossy coding:** Polyanskiy and Wu's *Information
   Theory: From Coding to Learning*, Section 27.7, relates rate-distortion to
   packing and covering numbers. K2 uses the deterministic, worst-case
   covering form, while that section's main theorem is stated for expected
   distortion. This is a shared general mathematical framework, not an exact
   match to K2's sequence-specific wording.
2. **Approximate predictive information states:** Subramanian and Mahajan
   define compressed history states with approximate next-observation
   prediction in total variation, and derive approximate dynamic-programming
   guarantees. Their work includes state evolution and reward sufficiency;
   K2 only gives a necessary state-count bound. It is close prior art for the
   one-step version of K2's modeling problem, not the same proposition.
3. **HMM compression by sequence TV:** Wu and Noé optimize a reduced HMM using
   total-variation distance between finite observation-sequence laws and a
   fuzzy state partition. This directly studies finite-state stochastic
   sequence compression under TV. It is a model-reduction method and does not
   state K2's generic packing lower bound.
4. **Approximate automata and trace equivalence:** Kiefer and Wachter study
   bounded-error lossy minimization of weighted automata; Bian and Abate
   relate probabilistic bisimulation to finite-horizon trace distance in TV.
   These are structural approximation results with automaton or transition
   constraints, not K2's unconstrained decoder-codebook counting argument.

These sources make the application area and motivation less novel than the
earlier K2 record suggested. None was found to state the exact same short
packing inequality for arbitrary conditional future laws. The inequality
remains an immediate metric covering corollary; K2 offers no new algorithm,
process-dependent rate, matching construction, or recursive-state theorem.
The originality decision therefore remains **Rejected as a substantial
KSKBL contribution**, with the exact-sequence-specific formulation left
unclaimed rather than asserted globally absent.

Sources inspected:

- Polyanskiy and Wu, [Information Theory: From Coding to Learning, Section
  27.7](https://people.lids.mit.edu/yp/homepage/data/itbook-2022.pdf#page=491).
- Subramanian and Mahajan, [Approximate information state for partially
  observed systems](https://doi.org/10.1109/CDC40024.2019.9029898).
- Wu and Noé, [Probability Distance Based Compression of Hidden Markov
  Models](https://doi.org/10.1137/090774161).
- Kiefer and Wachter, [Stability and Complexity of Minimising Probabilistic
  Automata](https://arxiv.org/abs/1404.6673).
- Bian and Abate, [On the Relationship between Bisimulation and Trace
  Equivalence in an Approximate Probabilistic Context](https://arxiv.org/abs/1701.04547).

## K2 predictive-state and predictive rate-distortion audit: 2026-12-05

This pass checked whether predictive-law compression itself, rather than only
the packing proof, is already a studied problem.

1. **Predictive rate-distortion (closest formulation-level overlap):**
   Marzen and Crutchfield define a representation R of the past and a
   predictive distortion by comparing the true conditional future law
   P(future | past) with the decoder law P(future | R). Their objective
   minimizes the information rate I(R; past) subject to an expected
   predictive-distortion constraint. The full text defines a general
   distortion between these conditional laws and later treats f-divergences.
   It does not explicitly name L1 or total variation in the inspected text.
   On a finite alphabet, TV is an f-divergence with f(u) = 0.5 * abs(u - 1),
   so TV is a mathematical instantiation of that general class; this mapping
   is ours, not a reported TV example from the paper. The predictive target
   therefore closely overlaps K2.
   There is a decoder detail: the rate-distortion paper's reconstruction law
   P(future | R) is induced by the source distribution and representation,
   whereas K2 permits an arbitrary decoder law q_z for each state. K2 also
   fixes a finite horizon, imposes a deterministic at-most-M-state code, and
   requires a worst-case TV guarantee. The reviewed paper does not state
   K2's exact proposition, so this is strong formulation-level overlap, not
   literal equivalence of the feasible problems or an equation-level match.
2. **Predictive state representations (PSRs):** Littman, Sutton, and Singh
   represent state using probabilities of future tests. Wolfe, James, and
   Singh study compact approximate PSRs with controlled prediction error
   and state updates. These works make prediction-defined compressed states
   established prior art. Their controlled test representation and
   approximation/update results are not K2's arbitrary-family TV packing
   argument.
3. **Approximate information states:** Subramanian et al. define compressed
   histories whose reward and successor-state prediction properties hold
   approximately in an integral probability metric, which includes total
   variation, and derive approximate planning guarantees. This is a
   recursively structured control problem. K2 has no reward model, action,
   state transition construction, or planning guarantee.

The resulting classification is stronger than “a generic bound applied to
sequence laws”: K2 shares the predictive-law reproduction target and
distortion family studied by predictive rate-distortion. The decoder
constraint, horizon, risk criterion, and objective are not identical. Its
specific worst-case cardinality inequality remains an immediate metric
packing consequence. No new KSKBL mechanism or substantial standalone result
is established. K2 remains rejected as an originality claim and retained as
a design constraint only.

Additional primary sources inspected:

- Sarah E. Marzen and James P. Crutchfield, [Predictive Rate-Distortion for
  Infinite-Order Markov Processes](https://doi.org/10.1007/s10955-016-1520-1),
  *Journal of Statistical Physics*, 2016. The objective and predictive
  distortion definition were inspected in the full text.
- Michael L. Littman, Richard S. Sutton, and Satinder Singh, [Predictive
  Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html),
  NeurIPS 2001. The conference record and abstract were inspected.
- Britton Wolfe, Michael R. James, and Satinder Singh, [Approximate
  Predictive State Representations](https://doi.org/10.1145/1402383.1402437),
  AAMAS 2008. The full conference paper was inspected.
- Jayakumar Subramanian, Amit Sinha, Raihan Seraj, and Aditya Mahajan,
  [Approximate Information State for Approximate Planning and Reinforcement
  Learning in Partially Observed Systems](https://jmlr.org/papers/v23/20-1165.html),
  JMLR 2022. The full paper's definitions and metric conditions were
  inspected.

## K2 predictive-state complexity and automata audit: 2026-12-05

This pass checked structural state-count results separately from the predictive
rate-distortion formulation.

1. **Finite-state generator identifiability:** Wieczyński's 2026 preprint
   gives a finite block-law horizon under which two exact finite-state
   generator epsilon-machines are isomorphic, in terms of their target
   synchronization and predictive separation radii. This is an exact-model
   identifiability theorem: it uses equality of block laws and structural
   properties of two generators. K2 instead starts with an arbitrary family
   of histories, uses approximate TV separation, and lower-bounds the number
   of code states. The result is close in its finite-horizon predictive
   objects but not the same statement or a K2 packing theorem.
2. **Approximate weighted-automaton minimization:** Lacroce et al. solve a
   state-budgeted approximation problem for real weighted automata over a
   one-letter alphabet, minimizing spectral-norm error of a Hankel operator
   (and deriving an l2 function-error bound). This is prior art for
   state-count versus sequence-behavior approximation. Its structured WFA
   realization, one-letter assumption, and operator norm differ from K2's
   conditional probability laws and worst-case finite-horizon TV metric.

Neither source states K2's arbitrary-family metric packing inequality. Both
reinforce that state-count versus predictive or sequence-law fidelity is an
established theoretical area. K2 remains a generic necessary bound without a
process-specific state-complexity theorem.

Additional sources inspected:

- Paweł Wieczyński, [Identifiability of finite-state epsilon-machines from
  finite summaries](https://arxiv.org/abs/2609.06735), arXiv preprint posted
  2026-09-06. The abstract, structural horizon theorem, and binary context
  example were inspected; peer-review status was not verified.
- Clara Lacroce, Borja Balle, Prakash Panangaden, and Guillaume Rabusseau,
  [Optimal approximate minimization of one-letter weighted finite
  automata](https://doi.org/10.1017/S0960129524000276), *Mathematical
  Structures in Computer Science*, 2024. The publisher full text was
  inspected.

## K2 innovation assessment: 2026-12-05

The proposition can be written without sequence-specific notation. Let
S = {P_h^(m)} be the realized set of predictive laws and let
C = {q_1, ..., q_M} be the decoder outputs. The uniform guarantee says that
C is an epsilon-cover of S in TV. If two points assigned to one center had
distance greater than 2 epsilon, the triangle inequality would be violated.
Therefore every strict 2 epsilon-packing requires distinct centers and
N_pack(2 epsilon; S) <= M. This is the standard metric packing/covering
relation, applied to a set of conditional future distributions.

The novelty assessment separates the layers:

- **Exact wording:** the targeted search did not locate a paper stating this
  exact arbitrary-family, fixed-horizon, worst-case-TV proposition. That is
  an open search result, not evidence that the statement is globally new.
- **Mathematical core:** no new inequality is derived; it is the generic
  packing/covering consequence above. Metric entropy already treats
  deterministic worst-case covering and packing numbers ([Polyanskiy and
  Wu, Chapter 27](https://www.cambridge.org/highereducation/books/information-theory/CFF2F02ED54398148B7D8AA26E55B2BC/metric-entropy/C4BB7BCC904D20FCCB7803FEA14CF2E7)).
- **Problem formulation:** compressing histories to preserve predictive
  distributions is established in predictive rate-distortion and predictive
  state work ([Marzen and Crutchfield, 2016](https://doi.org/10.1007/s10955-016-1520-1)). That formulation differs from K2: they use
  expected distortion and a source-induced reconstruction law; K2 fixes a
  horizon, uses uniform worst-case error, and permits an arbitrary decoder.
  The relationship is close, not exact equivalence.
- **Other K2 lemmas:** the point-mass minimax formula follows from a simplex
  probability bound and balanced partitioning; the bit claim is finite-set
  counting; the recursive collision statement follows by induction from an
  assumed deterministic update. These are valid supporting facts, but do not
  add a learning mechanism.
- **Algorithmic contribution:** K2 specifies no kernel, learned parameter,
  encoder construction, state update, training rule, or sequence-model
  implementation. It is a capacity diagnostic, not a KSKBL architecture.

**Judgment: no substantial mathematical or algorithmic innovation is
established.** The most defensible description is a predictive-law-specific
restatement of a generic metric-entropy lower bound, with a useful finite
witness. Keep K2 rejected as a KSKBL contribution. A future result would
need a nontrivial process-class-specific bound, a matching construction, or
an update-sufficient learning mechanism whose value is not just this generic
packing argument. Human review remains pending; the literature search is
targeted, not exhaustive.

## Continuation-sufficient memory comparison: 2026-12-05

Alvarez (2026, arXiv:2610.13881v1) provides additional task-specific results
that sharpen the resource boundary without duplicating K2's proposition:

- K2 assumes a deterministic encoder with at most `M` states and uniform
  total-variation error for one fixed-horizon conditional-law family. Its
  lower bound follows from a `2 epsilon`-packing and the triangle inequality.
- Alvarez's ridge theorem lower-bounds continuous real state dimension for
  exact cumulative updates, including evidence invisible in the current
  predictor. Its finite-bit theorem instead studies average squared error
  for one specific ridge update under a stated random probe distribution.
- Alvarez's kernel-attention theorem characterizes the exact continuous
  continuation state for a specified normalized kernel-attention operator.
  The exponential attention result assumes an open query domain and distinct
  real keys. This is query-addressed attention and does not satisfy the
  project's Keyless definition.

The theorem classes, state models, losses, and error quantifiers differ, so
these results are not an equation-level replacement for K2's generic
TV-packing lemma. They do establish stronger, process-specific resource
results in nearby areas and reinforce that K2 contributes no sequence
mechanism or nontrivial capacity theorem. Relevant equations and assumptions
are recorded in `../../SIMILARITY_AUDIT.md`; source and access details are in
`../../PRIOR_ART.md`. Alvarez's preprint results were not independently
reproduced, and peer-review status was not verified.

## Withdrawn long-context recall bound: 2026-12-05

Zhou's arXiv:2605.05066v1 proposed a closely related finite-state
associative-recall bound, but the official v2 record withdraws the paper and
identifies a missing query-key condition in its data-processing step and a
nonpositive-denominator issue. Do not cite the v1 result as established.
Conditioning on all value-independent task randomness yields a standard
finite-state bound for that specific task, with the exact conditional-Fano
constant. This differs from K2's arbitrary family of finite-horizon
predictive laws and TV packing formulation; neither result defines a learning
mechanism. Details are in
`../../LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md` and P149.
