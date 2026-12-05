# LOFT-RNN prior-art audit

## Status

- Screen: Phase 1 source and mechanism audit, P192.
- Candidate status: No KSKBL candidate was opened or admitted.
- Originality status: No KSKBL originality claim is made.
- Scope: Abstract-level audit of LOFT-RNN, compared with the earlier NvoFDE
  and variable-order fractional recurrent-network literature.
- Access: The publisher's article page was indexed and its abstract was
  available, but direct full-text access failed. No implementation or
  reported experiment was reproduced.

## Research question

Does LOFT-RNN establish prior art relevant to KSKBL's search over adaptive
history mechanisms, and what can be concluded without its full text?

The audit is intentionally narrower than a review of fractional calculus.
It checks the exposed mechanism, its relation to earlier variable-order
models, its resource properties, and whether the word “kernel” in a history
operator would satisfy the repository's sequence-kernel admission rule.

## Source and date record

| Source | Verifiable record | Limit |
| --- | --- | --- |
| Rajchakit et al., “Learnable-order fractional recurrent networks: Structured identification of memory in non-stationary sequences,” *Neural Networks*, volume 205, article 109537, DOI [10.1016/j.neunet.2026.109537](https://doi.org/10.1016/j.neunet.2026.109537) | The publisher record assigns the article to January 2027. Crossref records the DOI deposit as created on 2026-08-20. The KFUPM publication record gives the same title, authors, DOI, abstract, and January 2027 publication state. | The Crossref creation timestamp is not an online-publication date; `published-online` is absent. ScienceDirect full text was inaccessible in this review. |
| Ebiotrade article dated 2026-08-22 | A secondary page reproduces the title and abstract and labels the source as *Neural Networks*. | It establishes that an abstract-level description was available on that page by the displayed date. It does not establish the publisher's online-first date or access to the full paper. |
| Cui et al., “Neural Variable-Order Fractional Differential Equation Networks,” AAAI-25, [official proceedings PDF](https://ojs.aaai.org/index.php/AAAI/article/download/33769/35924), [arXiv:2503.16207](https://arxiv.org/abs/2503.16207) | The AAAI paper and arXiv record are dated 2025. The inspected equations define a variable-order fractional differential equation whose order depends on time and hidden features, and a variable-order fractional integral update over past features. | The paper applies the mechanism to differential-equation and graph-learning settings; it is not a complete KSKBL sequence architecture. Its results were not reproduced. |
| Huang, Park, Wu, and Mo, “Variable-order fractional discrete-time recurrent neural networks,” *Journal of Computational and Applied Mathematics* 370 (2020), 112633, [DOI 10.1016/j.cam.2019.112633](https://doi.org/10.1016/j.cam.2019.112633) | The publisher record describes variable-order fractional discrete-time recurrent networks and memory extending from the initial time to the current time. | This screen uses the publisher record and indexed article text for family-level context; it does not audit the full proof or implementation. |

The present audit date is 2026-12-05. LOFT-RNN's issue date is later than this
cutoff, while its DOI deposit and a secondary abstract page are dated earlier.
The available records do not resolve the exact publisher online-first date.
Accordingly, this audit records LOFT-RNN as a surfaced, temporally ambiguous
source and does not rely on its detailed claims to establish pre-cutoff
priority. The 2025 and 2020 sources independently establish the earlier
variable-order fractional mechanism family.

## Exposed mathematical mechanism

The LOFT-RNN abstract describes a type-I Caputo evolution

\[
{}^{C}_{0}D_t^{\alpha(t)}h(t)=f_\theta(h(t),x(t)),
\qquad
\alpha(t)=\alpha_{\min}+(\alpha_{\max}-\alpha_{\min})
\sigma(g_\varphi(h(t),x(t))).
\]

The order is bounded and depends on the current hidden state and input. The
abstract identifies an exact-weight L1 discretization, a separate order-grid
interpolation term, stability results under dissipativity, and an auxiliary
reset online-gradient-descent tracker. The tracker is explicitly not a
guarantee for end-to-end training of the neural gate. The source also states
that its untruncated history convolution costs \(O(N^2d)\) over a length-
\(N\) trajectory.

This exposed mechanism is adjacent to NvoFDE's earlier order
\(\alpha(t,x(t))\), learned from time and hidden features, and its
variable-order fractional integral equation. NvoFDE's stated update
incorporates a continuum of past hidden features. Huang et al. already study
variable-order fractional discrete-time recurrent neural networks with
long-history dependence. These relationships establish family-level overlap
for adaptive fractional memory. They do not establish exact equivalence
between the complete LOFT-RNN and NvoFDE systems, and neither is equivalent
to an unspecified KSKBL core.

NvoFDE's variable-order differential branch (Eq. 6) and integral branch
(Eq. 7) must themselves remain distinct. The authors state that the general
time-dependent-order cases differ; an independent operator counterexample
confirms that the constant-order inverse identity does not extend
automatically. Therefore, this audit treats LOFT-RNN's Caputo/L1 mechanism
as component-family overlap, not equivalence to NvoFDE's Eq. 7. See P193 and
`NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md`.

## KSKBL relevance and non-equivalence limits

The sources constrain any candidate whose only claimed distinction is to
make a fractional memory order depend on the current state or input. That
operation is not a new direction by itself. A new candidate would need a
separate, independently derived contribution that satisfies KSKBL's
sequence-level positive-definite kernel and operational-kernel criteria.

A fractional derivative's lag-weight function is not, by itself, a symmetric
positive-definite Gram kernel on ordered sequence histories. Such a claim
would require a stated sequence domain and a proof of symmetry and positive
semidefiniteness, plus an inference-time role in the causal state or readout.
The accessible LOFT-RNN and NvoFDE records do not establish that construction.
This is an access-scoped finding, not a proof that no version of either
system could be combined with a sequence kernel.

The LOFT-RNN abstract has no explicit query-to-key retrieval step, but the
full model and implementation were not inspected, so this screen does not
certify its complete Keyless status. Its stated direct full-history cost is
quadratic in sequence length and does not meet KSKBL's fixed-state,
linear-sequence-interaction target as described. A truncated or compressed
implementation would be a different realization and would need its own
equation and equivalence audit.

The appropriate classification is **adjacent component prior art with
partial mechanism overlap; complete-model equivalence is not established**.
The study does not pass KSKBL's kernel-based admission test on the available
evidence, but that statement is limited to the inspected record. No KSKBL
candidate status changed, and no novelty conclusion follows from this screen.

## Adversarial review

| Claim considered | Evidence against a broad novelty claim | Remaining distinction or limit |
| --- | --- | --- |
| “An input- or state-adaptive fractional order is new.” | NvoFDE (2025) makes the order depend on time and hidden features; Huang et al. (2020) study variable-order fractional recurrent networks. | Their complete problem settings and mechanisms differ; exact equivalence to LOFT-RNN is not asserted. |
| “A fractional history weighting is a sequence kernel.” | A causal lag operator does not automatically define a symmetric PSD Gram function over complete ordered histories. | No source-level sequence Mercer kernel was identified in the accessible LOFT-RNN/NvoFDE materials. Full-text limits apply to LOFT-RNN. |
| “LOFT-RNN is a KSKBL core.” | The available abstract reports direct untruncated history cost \(O(N^2d)\), gives no stated bounded recurrent state, and does not expose a sequence-kernel learner. | Full-text access failed; no complete architectural classification is made. |
| “The 2027 volume date proves the work appeared after this audit.” | DOI metadata dates its deposit to August 2026, and a secondary abstract page is dated 2026-08-22. | These facts do not establish the publisher's online-first date. The exact availability timeline remains unresolved. |

## Disposition and unresolved work

- Record LOFT-RNN as a lead with ambiguous formal publication timing.
- Treat NvoFDE and the 2020 variable-order recurrent network as earlier
  component prior art for adaptive fractional history mechanisms.
- Do not adopt LOFT-RNN, NvoFDE, or a relabeled variable-order update as a
  KSKBL core.
- Do not claim complete equivalence, a KSKBL kernel construction, or global
  novelty from abstract-level evidence.
- Revisit the LOFT-RNN source if its full paper or code becomes directly
  accessible; verify online-first metadata before making a chronological
  priority statement.
- Human review remains pending.

## Search and access record

Searches covered the exact title and DOI, the Crossref work record, the
publisher article page, the KFUPM publication record, and pre-2026
variable-order fractional neural networks. The official AAAI-25 NvoFDE paper
was inspected at equation level for its variable-order operator, hidden-
feature dependence, and history integral. The official publisher's 2020
record and accessible article excerpts were checked. ScienceDirect blocked
direct access to LOFT-RNN's full text. No third-party source code, data,
figures, or experimental results were copied. No reported results were
reproduced.

## References

- Grienggrai Rajchakit, M. Mubeen Tajudeen, K. Asmiya Banu, Chee Peng Lim,
  Nasser-Eddine Tatar, and Tingwen Huang. “Learnable-order fractional
  recurrent networks: Structured identification of memory in non-stationary
  sequences.” *Neural Networks* 205 (January 2027), article 109537.
  [Publisher record](https://www.sciencedirect.com/science/article/abs/pii/S0893608026009950),
  [KFUPM record](https://pure.kfupm.edu.sa/en/publications/learnable-order-fractional-recurrent-networks-structured-identifi/),
  [DOI](https://doi.org/10.1016/j.neunet.2026.109537).
- Wenjun Cui, Qiyu Kang, Xuhao Li, Kai Zhao, Wee Peng Tay, Weihua Deng, and
  Yidong Li. “Neural Variable-Order Fractional Differential Equation
  Networks.” *Proceedings of the Thirty-Ninth AAAI Conference on Artificial
  Intelligence* (AAAI-25), 2025. [Official paper](https://ojs.aaai.org/index.php/AAAI/article/download/33769/35924),
  [arXiv:2503.16207](https://arxiv.org/abs/2503.16207).
- Lan-Lan Huang, Ju H. Park, Guo-Cheng Wu, and Zhi-Wen Mo. “Variable-order
  fractional discrete-time recurrent neural networks.” *Journal of
  Computational and Applied Mathematics* 370 (2020), article 112633.
  [Publisher record](https://www.sciencedirect.com/science/article/pii/S0377042719306387),
  [DOI](https://doi.org/10.1016/j.cam.2019.112633).
- Ebiotrade. “Learnable-order fractional recurrent networks: Structured
  identification of memory in non-stationary sequences.” 2026-08-22.
  [Secondary abstract page](https://www.ebiotrade.com/newsf/2026-8/20260822001658101.htm).
