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
approached as the probabilities of the stored bits tend to one. The following
section gives the exact value for every integer \(M\). No claim is made for
other loss functions or source families.

### Exact value for arbitrary state counts

Let \(N=2^d\), \(m=\min(M,N)\), and write \(N=am+r\) with integers
\(a\geq1\) and \(0\leq r<m\). The exact optimum in this protocol is
\[
 L^*=\frac{(m-r)a\ln a+r(a+1)\ln(a+1)}{N}.
\]
For the lower bound, condition on the complete random tape \(R\). The
encoder then partitions the \(N\) equally likely words into at most \(m\)
nonempty classes of sizes \(n_j\). The conditional entropy equals
\(N^{-1}\sum_j n_j\ln n_j\). Splitting a class cannot increase this sum;
a minimum uses \(m\) classes. If two sizes differ by at least two, moving
one element from the larger to the smaller decreases the sum, since
\(x\ln x\) is convex. The minimizing sizes are \(a\) and \(a+1\), with
\(r\) of the latter. This holds for each fixed tape, so randomization cannot
improve the bound.

The bound is attainable while retaining only \(m\) states. Interpret the
word as an integer \(w\in\{0,\ldots,N-1\}\) in most-significant-bit-first
order. During input, update \(z\leftarrow(2z+x)\bmod m\) from \(z=0\), so
the final state is \(w\bmod m\). For \(\ell\) copy bits remaining, define
\(c_\ell(z)=\#\{u:0\leq u<2^\ell,\ u\equiv z\pmod m\}\).
For bit \(x\in\{0,1\}\), use
\[
 Q(x\mid z,\ell)=
 \frac{c_{\ell-1}((z-x2^{\ell-1})\bmod m)}{c_\ell(z)},\qquad
 z\leftarrow(z-x2^{\ell-1})\bmod m.
\]
The numerator counts suffixes with leading bit \(x\), so the two
probabilities sum to one whenever \(c_\ell(z)>0\). Define outputs
arbitrarily for unreachable zero-count states. Under teacher forcing the
state update uses the observed bit, and the product of probabilities
telescopes to \(1/c_d(w\bmod m)\). Residue classes have exactly the sizes
above, achieving the entropy bound. If \(M>N\), use only \(m=N\) states.

The state count excludes the public clock, read-only code, fixed task
parameters and temporary arithmetic. Exact computation of counts involves
integers up to \(2^d\); its bit precision and execution cost are not
constant in \(d\). This is an elementary task-specific coding construction,
not a kernel mechanism, an originality claim, or a hardware efficiency
result.

## Finite diagnostic

Run `.venv\Scripts\python.exe research\diagnostics\finite_bit_copy_witness.py`
on Windows from the repository root. On 2026-12-05, the script enumerated
\(d=1,\ldots,8\), every \(1\leq m\leq2^d\), and every word: 87,380
word/state-count cases. It checked exact rational normalization and the
telescoping word probability, then compared mean log loss with the formula.
The maximum floating-point discrepancy was \(4.44\times10^{-16}\). This is
a finite arithmetic check, not a proof for arbitrary \(d\) or a KSKBL model
or learning experiment.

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
Bhatt, Nazer, Ordentlich, and Polyanskiy, [*Information-Distilling
Quantizers*](https://doi.org/10.1109/TIT.2021.3059338), *IEEE Transactions
on Information Theory* 67(4), 2472–2487 (2021), relate finite quantizers,
conditional entropy, and log-loss optimal prediction. Their author manuscript
Section V was inspected; the modulo streaming construction above is a
task-specific application, not a claimed new general quantization theorem.
These sources do not certify the novelty of this elementary result.
