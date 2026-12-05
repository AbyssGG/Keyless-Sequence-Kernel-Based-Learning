# Predictive relevance versus event surprisal

## Status

This is a Phase 1 problem and prior-art screen, not a KSKBL candidate. No
K18 was opened. The screen proposes no update rule, learned architecture, or
originality claim. K0–K17 retain their rejected status. Human review remains
pending. No code, tests, or experiments were added or run.

## Research question

Can a causal sequence learner decide which observed events deserve memory by
measuring how much they change the distribution of the future, rather than
by measuring how surprising the events are under a one-step predictor?

The distinction matters because an event can be rare and irrelevant to what
follows, or common and highly predictive of what follows. This motivates a
problem screen, but does not by itself define a computable online mechanism.

## Mathematical distinction

Let (H=X_{<t}) be the history before time (t), (X=X_t) the current
observation, and (F=X_{>t}) a future suffix. Assume regular conditional
laws exist. For a fixed history (h), write

\[
P_h = \mathcal{L}(F\mid H=h), \qquad
P_{h,x} = \mathcal{L}(F\mid H=h,X=x).
\]

Regular conditional laws are defined only up to null sets. Statements at a
fixed \(h\) below apply for \(P_H\)-almost every history under the chosen
versions of those laws.

For a positive-definite kernel \(\kappa\) on a specified future-suffix
space, let \(\mu_\kappa(P)\) denote its kernel mean embedding when the
required measurability and integrability conditions hold. A possible
*diagnostic quantity*, not a proposed algorithm, is

\[
r_\kappa(h,x)
= \|\mu_\kappa(P_{h,x})-\mu_\kappa(P_h)\|^2
= \operatorname{MMD}_\kappa^2(P_{h,x},P_h).
\]

If \(\kappa\) is characteristic on the chosen suffix domain, then
\(r_\kappa(h,x)=0\) exactly when the two conditional laws agree, subject to
the usual existence conditions. Since
\(P_h=\mathbb{E}_{X\mid h}[P_{h,X}]\), its expectation over \(X\mid h\)
is the conditional variance of the embedded future law around its
history-conditioned mean. This quantity is not Shannon conditional mutual
information in general. A non-characteristic kernel can fail to distinguish
different future laws.

One direct counterexample to equating surprisal and future relevance is
\(H\) constant, \(X\sim\operatorname{Bernoulli}(\varepsilon)\), and
\(F\) independent of \(X\). The event \(X=1\) has surprisal
\(\log(1/\varepsilon)\), which diverges as \(\varepsilon\to0\), while
\(P_{h,x}=P_h\) and \(r_\kappa(h,x)=0\). Conversely, if a common token
changes the future law, a characteristic kernel can assign it positive
discrepancy even when its surprisal is small.

This counterexample separates two statistical quantities. It does not prove
that a memory mechanism driven by \(r_\kappa\) is useful, learnable, causal,
or computationally efficient.

Define the history-conditional average score

\[
J_\kappa(h)
= \mathbb{E}_{X\mid H=h}[r_\kappa(h,X)]
= \mathbb{E}_{X\mid h}
  [\|\mu_\kappa(P_{h,X})-\mu_\kappa(P_h)\|^2].
\]

Under the same integrability assumptions, this is nonnegative. If
\(\kappa\) is characteristic on the family of future laws in question,
then

\[
J_\kappa(h)=0
\quad\Longleftrightarrow\quad
P_{h,x}=P_h \text{ for }P_{X\mid h}\text{-almost every }x
\quad\Longleftrightarrow\quad
X\perp F\mid H=h.
\]

The forward implication follows because an expectation of a nonnegative
square can vanish only when the square vanishes almost surely, and a
characteristic embedding is injective. The reverse implication follows
from conditional independence. This is an elementary property of the
diagnostic, not a new conditional-independence theorem.

When the relevant conditional laws are absolutely continuous and the
divergence is integrable, conditional mutual information instead satisfies

\[
I(X;F\mid H=h)
=\mathbb{E}_{X\mid h}
  [D_{\mathrm{KL}}(P_{h,X}\Vert P_h)].
\]

Both average scores vanish exactly under conditional independence under
their respective assumptions, but the squared MMD score is not generally
conditional mutual information and does not inherit its units or chain
rules. The pointwise surprisal \(-\log P(X=x\mid H=h)\), when defined for a
discrete mass or relative to a chosen reference measure, is different from
both: it scores the event against the distribution of the current token,
not the change in the future law.

## Critical prior-art finding

Section 5 of Schmidhuber, Mozer, and Prelinger's 1993 paper directly asks
whether an event is noise with respect to the remaining sequence. It defines
noise by equality of the future-sequence laws conditioned on the past, with
and without the current event. It then proposes a reverse-time chunker and
two predictors for the future chunker's state: one conditioned on the
forward chunker state and one also conditioned on the current input. Their
comparison is proposed as a way to estimate the event's information about
the rest of the sequence and to set an upper-level “super-chunker” update
strength. The paper says small examples were implemented, but states that
the approach's limitations were not yet clear. The reported examples were
not independently inspected or reproduced in this screen.

This is substantial overlap in the research question, future-relevance
criterion, and proposed memory-control direction. The paper does not define
the particular RKHS/MMD diagnostic above, and this screen does not establish
equivalence between the complete 1993 system and any KSKBL architecture.
However, future-law relevance itself, and using a future-oriented comparison
to suppress irrelevant events, cannot be presented as a new KSKBL
contribution. The MMD diagnostic is an established conditional-law
discrepancy family, not an independent algorithmic advance.

## Prior-art comparison

| Source | Established mechanism | Relevance and boundary |
| --- | --- | --- |
| Jürgen Schmidhuber, [“Learning Unambiguous Reduced Sequence Descriptions”](https://papers.neurips.cc/paper_files/paper/1991/hash/2bb232c0b13c774965ef8558f0fbd615-Abstract.html), NIPS 1991 | Predict the next input from prior inputs; discard predictable inputs and pass unexpected inputs, with timing information, to a higher-level sequence learner. | Prior art for prediction-driven event filtering and hierarchical history compression. It is not an MMD comparison of full future conditional laws. |
| Jürgen Schmidhuber, Michael C. Mozer, and Daniel Prelinger, [“Continuous History Compression”](https://home.cs.colorado.edu/~mozer/Research/Selected%20Publications/reprints/SchmidhuberMozerPrelinger1993.pdf), 1993 | Uses one-step Shannon information for graded updates and, in Section 5, defines irrelevant noise by equality of future-sequence laws with versus without the current event. It proposes a reverse-time chunker and two future-state predictors whose comparison controls an upper-level memory update. | Substantial overlap in problem, future-relevance criterion, and memory-control direction. The paper does not define this RKHS/MMD diagnostic; full KSKBL model equivalence is not established. It directly prevents claiming the future-relevance idea itself as new. |
| Jürgen Schmidhuber, [“Netzwerkarchitekturen, Zielfunktionen und Kettenregel”](https://sferics.idsia.ch/pub/juergen/habilitation.pdf) (Habilitation thesis, Technische Universität München, 1993; author-hosted [Chapter 7 HTML](https://people.idsia.ch/~juergen/habilitation/node107.html)) | Chapter 7 presents history compression by retaining prediction failures and their times; Section 7.6 describes continuous history compression with a recursive auto-associative memory, a next-input predictor, and an event-information-dependent update. It reports a RAAM experiment solving its stated delay task at \(m=20\) with fewer than 600 training sequences and failure beyond 1,000-step delays within \(10^6\) sequences. | Additional primary-source evidence that surprise-weighted history updates and recursive compressed sequence state are established. This is a non-kernel system; it does not establish full-model equivalence to KSKBL. The experiment is a historical source claim, not independently reproduced here. The HTML example for \(\tau\) conflicts with its monotonicity statement; the 1993 paper gives the consistent example \(1-P_j\), so this screen does not rely on the inconsistent Habilitation example. |
| Dominic Broadbent, Nick Whiteley, Robert Allison, and Tom Lovett, [“Conditional Distribution Compression via the Kernel Conditional Mean Embedding”](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7283957fa5aa3bd79870ac8753f2f742-Abstract-Conference.html), NeurIPS 2025, [DOI 10.52202/085713-2665](https://doi.org/10.52202/085713-2665) | Defines AMCMD for comparing conditional-distribution families and develops conditional kernel herding and inducing-point compression. | Direct metric-family prior art for average conditional mean discrepancies. The paper targets labelled-data distribution compression, not the 1993 sequence-memory proposal or an online KSKBL state update. No complete-model equivalence is claimed. |
| Kenji Fukumizu, Arthur Gretton, Xiaohai Sun, and Bernhard Schölkopf, [“Kernel Measures of Conditional Dependence”](https://papers.nips.cc/paper_files/paper/2007/hash/3a0772443a0739141292a5429b952fe6-Abstract.html) ([full text](https://www.ism.ac.jp/~fukumizu/papers/fukumizu_etal_nips2007_extended.pdf)), NIPS 2007 | Develops conditional dependence measures using normalized cross-covariance operators in reproducing kernel Hilbert spaces. | Prior art for kernel-based conditional-dependence measurement. Its operator statistic is not identified as algebraically equal to \(J_\kappa(h)\); it establishes that kernel dependence measurement is an established research area. |
| KSKBL internal screens K4 and K14 | K4 examined continuation-sensitive predictive distance; K14 examined a predictive-law quotient kernel. Both were rejected for missing a distinct, bounded, operational learning mechanism. | The present question sits close to those rejected directions. A new name or a kernel metric alone would not resolve their identified gaps. See `candidates/K4/DERIVATION.md`, `candidates/K14/DERIVATION.md`, and `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`. |

The literature review is targeted, not exhaustive. Primary-source records and
the inspected portions are listed in `PRIOR_ART.md`. The 1991 conference
paper was inspected through its official record and paper link; the 1993
history-compression paper, the relevant Habilitation chapter, the 2007
conditional-dependence paper, and the 2025 NeurIPS paper were inspected in
full text. The Prelinger 1992 diploma thesis cited by the 1993 paper was not
located in accessible full text; the Habilitation's account of its reported
experiment is treated as a source claim, not an independently verified
replication.

## Mathematical and engineering gaps

1. **Causal availability:** \(P_{h,x}\) is a law over future observations.
   At inference time, the realized suffix is unavailable. Estimating the
   discrepancy therefore requires a separately defined predictive model,
   training objective, or other causal surrogate.
2. **Target horizon:** A finite suffix horizon, an unbounded suffix, and a
   task-specific future statistic define different targets. A finite-horizon
   choice does not establish sufficiency for arbitrary future prediction.
3. **Kernel specification:** The suffix space, positive-definite kernel,
   characteristicness conditions, and finite-computation estimator are not
   specified by the diagnostic definition.
4. **State closure:** No fixed-size state update or exact full-sequence,
   chunked, and token-wise equivalence follows from the discrepancy.
5. **Cost and learning:** No bound is established for estimating future laws,
   storing their embeddings, computing the score, differentiating through it,
   or learning a useful representation under a fixed compute and memory
   budget.
6. **Novelty:** Conditional-law MMD, kernel conditional-dependence measures,
   prediction-driven history compression, and surprisal-weighted recurrent
   updates are established research areas. A future candidate would need a new, justified computational
   mechanism and a scoped distinction from these families and K4/K14.

## Decision

Do not open a numbered candidate or implement a write gate from this screen.
The 1993 work already establishes the future-relevance problem and proposes
future-oriented comparison to control memory updates. Its Habilitation
chapter also documents surprise-weighted history updates through a recursive
auto-associative state. The counterexample only demonstrates why surprisal
and future relevance differ; it does not create a new research problem or
algorithm. Any later work must identify a separate, restricted task and a
computational mechanism with a defensible distinction from the reverse-
chunker proposal, surprise-weighted history compression,
conditional-kernel discrepancies, and K4/K14. Until then, retain this
finding as prior-art evidence and a design constraint, not a KSKBL
contribution.
