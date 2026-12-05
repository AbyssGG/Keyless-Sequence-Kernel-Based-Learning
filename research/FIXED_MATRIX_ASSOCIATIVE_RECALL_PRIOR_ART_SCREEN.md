# Fixed-matrix associative recall prior-art screen

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K16 remain rejected as KSKBL cores; no K17 was opened.
- **Finding:** A fixed-size recurrent matrix can learn a narrow key-value recall task under a specific training setup.
- **Classification:** Adjacent empirical prior art for bounded recurrent associative memory. The mechanism uses query-key retrieval and does not define a Mercer sequence kernel, so it does not satisfy KSKBL's Keyless or Kernel-Based core criteria.
- **Human review:** Pending.

## Primary source

Samuel Larson, “Constant-Memory Recall: Learned Associations in a Fixed Matrix State,” arXiv:2610.00232v1 (2026), submitted 2026-09-23.

- [Official arXiv record](https://arxiv.org/abs/2610.00232)
- [Official full text](https://arxiv.org/html/2610.00232)

The official v1 full text was inspected for the task, recurrent write/read equations, fixed-state accounting, controls, and limitations. The experiment was not reproduced, and its ancillary source artifacts were not audited.

## Mechanism and reported result

The paper tests a DeltaNet variant on episodes containing \(K=32\) random entity-successor bindings. After the binding sequence and filler, a query names one key and asks for its successor. The recurrent matrix state updates as

\[
  S_t=S_{t-1}(I-\beta_t k_tk_t^\top)+\beta_t v_tk_t^\top,
  \qquad o_t=S_tq_t.
\]

The key vector mixes a learned projection with a fixed token-specific bias. Two \(64\times64\) FP32 matrix states occupy 32,768 bytes, independent of context length. The paper explicitly excludes the fixed bias tables (reported as 24.54 MiB), model weights, convolution history, and temporary activations from that recurrent-state figure.

The paper reports 99.95% mean episode-restricted accuracy for choosing among the 32 episode values across three training seeds. It also reports near-perfect retention after adding filler until the pre-query context reaches 1,798 tokens. This is retention of the same 32 bindings; the paper does not add bindings as filler grows. An exploratory 48-binding run remains near chance after one quarter of the main training budget and does not locate a capacity limit.

## Comparison with the KSKBL contract

| Property | Fixed-matrix recall source | KSKBL implication |
| --- | --- | --- |
| Task | Retrieve one successor from 32 episode-specific associations, with a restricted candidate set. | A narrow associative-recall benchmark, not general causal sequence prediction. |
| Read | The current query vector multiplies the recurrent matrix state, \(o_t=S_tq_t\). | Query-conditioned retrieval from stored association directions fails the project's strict Keyless criterion. |
| Write | A DeltaNet fast-weight update uses key and value vectors and a rank-one erase/write operation. | Fast-weight associative writes are established prior art and outside the required no-addressing KSKBL core. |
| Kernel | The source calls the recurrent state a matrix memory; it defines no positive-definite kernel on prefixes or an RKHS sequence operator. | Fixed matrix memory alone does not satisfy the Kernel-Based requirement. |
| Memory claim | Counts two recurrent matrices but excludes large fixed token-specific bias tables and other inference memory. | Do not describe 32 KiB as total system memory or compare it with another model without complete accounting. |
| Evidence | Three seeds on one primary task/query setup; the 48-binding run is undertrained. The Transformer and vector controls fail to learn the primary task. | The report is not a matched-budget efficiency comparison or a general capacity law. |

## Relevance to finite-state capacity claims

The reported result is a useful reminder that a bounded numeric state can learn a finite set of associations for a restricted distribution. It does not contradict K2's worst-case predictive-law packing proposition: K2 quantifies the number of separated conditional future laws that can be represented under a uniform guarantee, while this paper reports average empirical accuracy for one trained task, a finite association load, and restricted candidate choices. The source's key-addressed write/read also differs from a Keyless kernel state.

The result should not be used to claim that fixed-state models are generally incapable of associative recall. Conversely, it does not establish that a fixed-state, non-addressed Mercer-kernel learner can solve the same task or improve on existing mechanisms.

## Adversarial assessment

**Developer case.** The experiment shows that state size alone does not determine recall on every finite task; training, write/read structure, and the episode distribution matter. It can serve as an adjacent control when discussing finite-state memory behavior.

**Reviewer case.** The readout explicitly retrieves through a query vector and token-conditioned key representations. It is a DeltaNet fast-weight mechanism, not a keyless sequence kernel. The experiment does not establish total memory efficiency because it excludes the fixed token-bias tables, and its failed baselines prevent an architectural-efficiency claim.

**Decision.** Record this as adjacent prior art and a scope check for capacity claims. Do not classify it as a KSKBL candidate or as evidence for a Keyless kernel mechanism. No candidate disposition changes.

## Limitations

- The source is an arXiv preprint; peer-review status was not verified.
- The reported experiments, code, and ancillary run records were not independently audited or reproduced.
- The primary result uses three seeds and one fixed query set; the higher-load test uses a shorter training budget.
- The Transformer baseline fails even with its full cache, and the vector baseline differs in memory and write rule; neither supports a memory-efficiency comparison.
- This is a targeted screen, not a global originality or capacity audit.

## Established mechanism context

The fast-weight and DeltaNet operations in this preprint have prior sources.
Schlag, Irie, and Schmidhuber (2021), [Linear Transformers Are Secretly Fast
Weight Programmers](https://arxiv.org/abs/2102.11174), relate linearized
attention to fast-weight programming with key/value outer-product updates and
study delta-rule-like correction. Yang et al. (2024), [Parallelizing Linear
Transformers with the Delta Rule over Sequence Length](https://arxiv.org/abs/2406.06484), develop sequence-parallel training for the DeltaNet update.
The 2026 preprint is therefore screened as an empirical task-level result
built on an established mechanism family, not as evidence that the underlying
fast-weight or delta-rule update originated in this work.
