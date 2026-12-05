# Finite-bit copy task: a resource baseline

## Status and research question

Can a fixed retained state support exact copying when the copied word is
longer than its bit budget? This note defines a controlled task and a
loss baseline for future candidate evaluations. It proposes no KSKBL
operator, kernel, learning algorithm, or originality claim.

## Protocol

Draw \(W=(W_1,\ldots,W_d)\) uniformly from \(\{0,1\}^d\). The model
reads the word once, then retains a state \(S\) with at most \(M\) possible
values. During a subsequent copy phase, a public clock identifies the output
position and the model assigns probabilities to each next bit. The true
earlier copy bits are fed back after each prediction. The model may update
its state using them, but receives no other information about \(W\). Let
\(R\) include the trained parameters and the entire private random tape;
their joint distribution is independent of the particular test word before
it is read. All word-dependent persistent memory,
including caches and dynamically modified parameters, counts toward \(S\).

Let the loss be the expected sum of negative natural log probabilities on
the \(d\) copy positions. The protocol supplies the public clock for free;
it is not a claim about implementations whose clock counts against memory.

## Bound and attainable case

For fixed \(S=s\) and random tape \(R=r\), the sequential conditional
probabilities define a normalized joint distribution \(Q_{s,r}\) over all
\(2^d\) words. Feeding back the actual previous bits selects the corresponding
conditional probabilities in this joint distribution. Therefore Gibbs'
inequality and the entropy chain rule give
\[
  L=\mathbb{E}[-\log Q_{S,R}(W)]
  \geq H(W\mid S,R)
  =d\ln 2-I(W;S\mid R)
  \geq d\ln 2-\ln M.
\]
The last inequality uses \(I(W;S\mid R)\leq H(S\mid R)\leq\ln M\);
it remains true for a randomized encoder because its randomness is included
in \(R\). This bound counts total log loss, not accuracy, runtime, or a
kernel approximation error.

When \(M=2^b\) and \(0\leq b\leq d\) are integers, retain the first
\(b\) bits of the input word. In the copy phase assign probability one to
each stored bit and probability one-half to every remaining bit. With the
free clock, this uses at most \(2^b\) retained states and attains
\(L=(d-b)\ln 2\). Thus the lower bound is tight for this uniform source and
this protocol. If probability one is prohibited, this value is an infimum
approached as the probabilities of the stored bits tend to one. No matching
claim is made here for other values of \(M\), loss functions, or source
families.

## Interpretation and limits

Teacher forcing supplies previously observed copy bits as side information;
the proof includes them through the normalized joint \(Q_{s,r}\). One must
not separately charge \(\ln M\) at every position or treat those bits as
unobserved. If the initial word leaks through a cache, a model parameter, or
another channel outside \(S\), the bound need not apply. Restricting
parameters to be independent of the test word rules out encoding the answer
in advance; training on other independent words is allowed.

This is a direct application of entropy and finite-state counting, not a new
theorem or an algorithm. A realistic experiment would need independent
train/test words, identical memory and precision accounting, measured
compute budgets, and multiple seeds. No experiment was run. A successful
copy result alone would not demonstrate a kernel-based mechanism or
originality. This simple source has independent bits, so it does not justify
a new kernel learner; it can only expose unfair state accounting or loss
claims in a proposed candidate.

## Prior-art boundary

Feng and Meng, [*Recursive memory for prediction and generation*](https://arxiv.org/html/2611.13760),
arXiv:2611.13760v1 (2026), analyze finite-state recursive prediction,
generation and accumulated KL loss, including explicit memory assumptions.
Their process classes and theorems differ from this finite uniform-word
calculation. Braverman et al., [*Calibration, Entropy Rates, and Memory in
Language Models*](https://proceedings.mlr.press/v119/braverman20a.html), ICML
2020, relate predictive memory to language-model behavior; the proceedings
abstract was reviewed, not all paper proofs. Han, Jiang, and Wu,
[*Prediction from compression for models with infinite memory*](https://proceedings.mlr.press/v247/han24a.html),
COLT 2024, analyze statistical prediction risk via compression for HMM and
renewal classes. Its training-sample and source assumptions differ from the
fixed-word state budget above; the proceedings abstract was reviewed.
These sources do not certify the novelty of this elementary bound.
