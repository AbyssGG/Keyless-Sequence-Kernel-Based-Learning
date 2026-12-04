# K6: discounted continuation kernel

## Status and provenance

- Research date: 2026-12-05.
- Status: Rejected as a novel KSKBL core before implementation.
- Similarity assessment: The behavioral distance is a discounted sum of
  finite-horizon total-variation distances, an established construction for
  comparing probabilistic sequence generators. Exponentiating a conditionally
  negative definite distance is a standard Schoenberg kernel transform.
- Human review: Pending.
- Implementation and tests: None. The candidate stopped at the mathematical
  and prior-art gate.
- Git commit: Pending; this record is in the working tree.

K6 is a rejected research record. It does not establish originality.

## Problem and hypothesis

K4 compared states by their worst finite continuation discrepancy but did not
define a positive-definite kernel. K6 asks whether averaging continuation
discrepancies over input words and applying a mathematically valid distance
kernel could produce a useful similarity over predictive states.

The hypothesis is limited: on a known finite-state input/output machine, a
discounted behavioral distance may induce a positive-definite kernel that is
zero exactly for states with the same output law after every finite input
word. This is a state-comparison kernel, not yet a sequence learner.

## Mathematical setup

Let \(S\) be a state set, \(\Sigma\) a finite nonempty input alphabet, and
\(Y\) a finite output alphabet. Let \(U:S\times\Sigma\to S\) be a
deterministic state transition, and let \(q:S\to\Delta(Y)\) assign an
output distribution to each state. Extend \(U\) to words by
\(U^*(s,\epsilon)=s\) and \(U^*(s,wa)=U(U^*(s,w),a)\).

For \(0<\rho<1\), define

\[
d_\rho(s,t)=\sum_{n=0}^{\infty}\frac{\rho^n}{|\Sigma|^n}
  \sum_{w\in\Sigma^n}
  \operatorname{TV}\!\left(q(U^*(s,w)),q(U^*(t,w))\right).
\]

Because every total-variation term lies in \([0,1]\), the series converges
and \(0\le d_\rho(s,t)\le 1/(1-\rho)\). Splitting the empty word from
nonempty words gives

\[
d_\rho(s,t)=\operatorname{TV}(q(s),q(t))+
  \frac{\rho}{|\Sigma|}\sum_{a\in\Sigma}
  d_\rho(U(s,a),U(t,a)).
\]

The map on the right is a contraction with factor \(\rho\) in the sup norm
on bounded functions over \(S\times S\), so it has a unique bounded fixed
point. This recurrence is a value equation for a specified transducer; it
does not learn \(U\), \(q\), or a state representation.

## Mathematical properties

For each fixed word \(w\), the map \(s\mapsto q(U^*(s,w))\) takes values in
the probability simplex. On a finite output alphabet,
\(\operatorname{TV}(p,r)=\tfrac12\|p-r\|_1\). The \(\ell_1\) distance is
conditionally negative definite, and pulling it back through any map
preserves that property. Positive weighted sums preserve conditional
negative definiteness, so \(d_\rho\) is conditionally negative definite.
Schoenberg's theorem then implies that for each \(\tau>0\),

\[
k_{\rho,\tau}(s,t)=\exp(-\tau d_\rho(s,t))
\]

is a positive-definite kernel. Since all word weights are strictly positive,
\(d_\rho(s,t)=0\) exactly when the output distributions agree after every
finite input word. Thus the kernel identifies states modulo this finite-trace
behavioral equivalence. It is not necessarily strictly positive definite on
distinct state labels.

These are mathematical consequences of known negative-type metric and
Schoenberg results. They do not establish a new sequence-learning mechanism.

## Cost and limitations

For a finite machine with \(|S|=M\), computing a full state-pair distance
table by fixed-point iteration costs \(O(M^2(|\Sigma|+|Y|))\) per iteration
and stores \(O(M^2)\) values. The \(|Y|\) term accounts for each total-
variation reduction. Truncating at horizon \(h\) has a tail bound
\(\rho^{h+1}/(1-\rho)\). Computing the full kernel matrix therefore scales
quadratically in the supplied state count, before any downstream learner.

The formula assumes a known transition system and known output laws. For
continuous or learned states, the finite pair-table computation no longer
applies directly. Estimating the output laws and preserving positive
definiteness under approximation require separate analysis. The construction
does not provide an online fixed-size learned state, a training objective, or
a PyTorch sequence architecture.

## Adversarial prior-art comparison

Banse, Abate, and Jungers (2025) express the Cantor-Kantorovich distance
between labeled Markov chains as a discounted sum of finite-horizon total
variation distances between trace distributions. This is not equation-level
identity with K6's deterministic-input, endpoint-output-law setup, but it
directly covers the central discounted behavioral-distance idea and the
sequence-generator comparison objective. Earlier work also develops
discounted trace metrics for probabilistic processes.

The exponential transform is justified by the classical Schoenberg theorem:
conditionally negative definite distances yield positive-definite
exponential kernels. Applying that general theorem to a discounted trace
distance is a valid derivation, but no distinctive learning objective,
state-update rule, or computational capability has been identified. K6 is
therefore rejected as a novel KSKBL core. It may be retained only as a
well-specified kernelization of an established behavioral metric if a future
application independently justifies that use and cites the sources.

## Sources reviewed

1. Adrien Banse, Alessandro Abate, and Raphaël M. Jungers. 2025.
   [Comparing Labeled Markov Chains: A Cantor-Kantorovich
   Approach](https://arxiv.org/abs/2511.18103). The primary preprint explicitly
   connects its metric to discounted sums of finite-horizon total-variation
   distances and to earlier discounted linear distances. The definition,
   theorem, and approximation discussion were inspected.
2. Lin Song, Yuxin Deng, and Xiaojuan Cai. 2007. [Towards Automatic
   Measurement of Probabilistic Processes](https://www.cs.cmu.edu/~yuxin/publications/measure.pdf).
   In *Proceedings of the 7th International Conference on Quality Software*,
   pages 50–59. IEEE Computer Society. The paper defines a probabilistic-
   process metric whose zero set is trace equivalence and gives a
   prescribed-discount computation. The full text and the authors' publication
   list were inspected.
3. I. J. Schoenberg. 1938. [Metric spaces and positive definite
   functions](https://doi.org/10.2307/1968644). Annals of Mathematics 39(4),
   811–841. Cited for the general implication from negative-type distances
   to exponential positive-definite kernels.

This was a targeted literature screen, not an exhaustive literature or
patent search.
