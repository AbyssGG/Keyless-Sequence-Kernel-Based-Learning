# K4: continuation-sensitive predictive distance

## Status and provenance

- Research date: 2026-12-05.
- Status: Rejected as a KSKBL core mechanism before implementation.
- Similarity assessment: Established behavioral pseudometric and finite-trace
  equivalence direction; no distinct learning rule or kernel was derived.
- Human review: Pending.
- Implementation: None. The candidate was stopped at the mathematical and
  prior-art gate, as required by the research policy.
- Git commit: Pending; this record is in the working tree.

This is a failed research candidate, not an algorithm originality claim.

## Problem and hypothesis

K1 showed that matching a fixed finite-horizon prediction does not ensure
that a state can preserve the correct prediction after a shared continuation.
K2 showed that a state-count packing bound does not construct a recursively
valid encoder. K4 asks whether an explicit distance that checks all bounded
continuations can supply a better state-merging criterion.

The hypothesis is that continuation-sensitive distances can certify that
two internal states remain close in their output behavior after every
admissible input string of bounded length. This is a semantic comparison
criterion. It does not yet define a learned encoder, a KSKBL update, or a
positive-definite kernel.

## Mathematical setup

Let \(\mathcal{M}=(S,\Sigma,U,p)\) be a deterministic-input transducer:

- \(S\) is a state set.
- \(\Sigma\) is a finite input alphabet.
- \(U:S\times\Sigma\to S\) is a deterministic transition map.
- \(p:S\to\mathcal{P}(\mathcal{Y})\) maps each state to a probability law
  over a common output space \(\mathcal{Y}\).

For a word \(w\in\Sigma^*\), let \(U^*(s,w)\) be the state reached from
\(s\) after consuming \(w\), with \(U^*(s,\epsilon)=s\). Use total
variation distance between output laws. Define the finite-horizon behavior
distance

    d_r(s, s') = max_{w in Sigma*, |w| <= r}
        TV(p(U*(s, w)), p(U*(s', w))).

The recurrence follows by separating the empty continuation from
continuations whose first symbol is \(a\):

    d_0(s, s') = TV(p(s), p(s'))
    d_(r+1)(s, s') = max(
        d_0(s, s'),
        max_{a in Sigma} d_r(U(s, a), U(s', a))).

All inputs are explicit and shared between the two runs. This avoids
conditioning on zero-probability observed prefixes. It also restricts the
setup to a known deterministic transition system; it is not a general
stochastic sequence learner.

## Properties and proof

For each fixed word \(w\),

    d_w(s, s') = TV(p(U*(s, w)), p(U*(s', w)))

is a pseudometric: it is the pullback of total variation under the map
\(s\mapsto p(U^*(s,w))\). A finite maximum of pseudometrics is a
pseudometric, so \(d_r\) is a pseudometric. By definition,

    d_r(s, s') <= epsilon

if and only if every output law after every shared continuation of length at
most \(r\) is within \(\epsilon\) in total variation. In particular,
\(d_{r+1}(s,s')\le\epsilon\) implies that the successor states after any
common first input have distance at most \(\epsilon\) under \(d_r\).

At the exact infinite-horizon limit, distance zero means that all finite
input continuations induce identical output laws. This is a behavioral
equivalence relation on transducer states. It is the same general
continuation-preservation objective already present in predictive-state and
causal-state definitions, specialized here to a deterministic input/output
transducer.

These are valid properties of the definition, not a new theorem about
sequence learning. The proof is the standard pullback-metric argument and
the recurrence is an enumeration of the continuations in the definition.

## Adversarial prior-art comparison

Van Breugel and Worrell develop behavioral pseudometrics for probabilistic
transition systems. Bian and Abate relate approximate probabilistic
bisimulation to finite-horizon trace equivalence and total-variation bounds.
K4's exact recursion is not asserted to be algebraically identical to either
paper's complete metric: K4 uses a deterministic shared input word and a
maximum of output-law distances. However, its central idea—measuring state
similarity through bounded continuation behavior—is established behavioral
metric and trace-equivalence territory. Its zero-distance limit also
repeats the continuation equivalence already recorded for K1-C.

K4 has no defined positive-definite kernel. Total variation is a metric, not
automatically a positive-definite kernel, and no conditionally negative
definite property or valid kernel transform has been proved here. K4 also has
no parameter-estimation rule, training objective, or finite-state compressor.
Calling \(d_r\) a sequence kernel or a learning mechanism would be
mathematically unsupported.

## Cost and limitations

For alphabet size \(|\Sigma|\), direct word enumeration visits up to
\(\sum_{j=0}^{r}|\Sigma|^j\) continuations per state pair. On a known finite
transducer, dynamic programming over all state pairs evaluates the displayed
recurrence in \(O(r|\Sigma||S|^2)\) state-pair transitions, plus the cost of
the output-law total-variation comparisons; it requires \(O(|S|^2)\) distance
storage per horizon. This is polynomial in the supplied finite model size,
but it is not linear in the observed sequence length and does not learn a
compact neural state.

For a continuous input space, computing the inner supremum is generally not a
finite computation without additional compactness, regularity, and
optimization assumptions. K4 assumes those away by choosing a finite
alphabet; it does not solve them.

## Decision and constraint inherited by future work

Reject K4 as a KSKBL algorithm. Its distance is a useful specification for
continuation stability, but it is not a computation rule for a learned
model, has no justified RKHS kernel role, and substantially overlaps
behavioral pseudometrics, approximate bisimulation, and trace equivalence.

Future candidates must provide more than a semantic equivalence or a
continuation metric. They must derive an implementable causal update and
learning objective, define a valid positive-definite kernel if claiming
Kernel-Based, and prove a property beyond the reviewed behavioral metrics.

## Sources reviewed

1. Franck van Breugel and James Worrell. 2006. [A behavioural pseudometric
   for probabilistic transition systems](https://doi.org/10.1016/j.tcs.2006.05.021).
   *Theoretical Computer Science*, 360(1–3), 373–385. The abstract and
   Sections 1–2 were inspected.
2. Gaoang Bian and Alessandro Abate. 2017. [On the Relationship between
   Bisimulation and Trace Equivalence in an Approximate Probabilistic
   Context](https://arxiv.org/abs/1701.04547). FoSSaCS 2017. The primary
   preprint's abstract and introduction were inspected; it gives a tight
   finite-horizon total-variation bound from approximate probabilistic
   bisimulation.
3. K1-C background: Littman, Sutton, and Singh (2001), and Shalizi and
   Crutchfield (2001), cited in `research/PRIOR_ART.md`. Their work concerns
   predictive-state and causal-state equivalence; K4 is not claimed to be
   their complete model or learning procedure.

This was a targeted search, not an exhaustive literature or patent search.
