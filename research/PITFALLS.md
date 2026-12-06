# Research pitfalls and recurrence controls

Use [`PITFALLS_INDEX.md`](PITFALLS_INDEX.md) to search all numbered records.

## P236: publishing an unverified bibliography identifier

**Trap.** Copying an arXiv identifier into a citation without checking that
the resolved record has the cited title and authors.

**Evidence.** The earlier TensorSketch reference linked
[arXiv:1303.1956](https://arxiv.org/abs/1303.1956), which resolves to an
unrelated astrophysics paper. The correct paper by Pham and Pagh is the KDD
2013 publication with
[DOI 10.1145/2487575.2487591](https://doi.org/10.1145/2487575.2487591).
The public whitepaper now links to that DOI.

**Control.** Resolve each DOI or arXiv identifier against its primary
publisher or repository record. Compare the title, author list, year, and
venue before publication. Do not treat a syntactically valid URL as a
verified citation.

## P235: inferring unavailable hardware from one Python environment

**Trap.** Reporting CUDA as unavailable because
`torch.cuda.is_available()` is false in the repository's current virtual
environment, without checking the machine's other Python environments or
the installed device and driver.

**Evidence.** The repository `.venv` contains `torch 2.15.0+cpu`, which has
no CUDA runtime. The host has an NVIDIA GeForce RTX 5080. A separate isolated
CUDA environment contains `torch 2.15.0+cu132` with a working CUDA device.
Its full suite passed 181 tests with one XPU-only skip, and all three
classifiers from the isolated release wheel passed CUDA forward/backward
checks. A separate isolated XPU environment also detected Intel
Graphics and passed 149 tests with 30 CUDA-only skips. The installed-wheel
truncated-signature XPU smoke did not return within 60 seconds and remains
unverified.

**Control.** Inventory the host device and driver, then inspect each
designated CPU, CUDA, and XPU environment before reporting hardware status.
Record the interpreter, PyTorch build tag, `torch.version.cuda`, and device
availability for the environment that ran each test. Do not equate an
unavailable backend in one environment with absent hardware. Record bounded
timeouts as unverified, not as passes or algorithm failures.

## P232: running project modules as file paths

**Trap.** Launching a repository script such as
`python benchmarks/sequence_core.py` when it imports packages from the
repository root.

**Evidence.** Direct file execution set the import root to `benchmarks/` and
raised `ModuleNotFoundError: No module named 'experiments'`. Running the
module from the repository root with
`python -m benchmarks.sequence_core` completed the benchmark.

**Control.** Document and use `python -m package.module` from the repository
root for project scripts that use root-level imports. Keep the module command
in the reproduction instructions.

## P233: putting unresponsive accelerator probes in the default suite

**Trap.** Treating a probe that stalls on one backend as a correctness
failure, or retaining it in the default suite where it can block all tests.

**Evidence.** The Intel XPU truncated-signature test completed and passed.
Earlier log-signature and classifier probes did not return within bounded
waits. A focused E2/E4 sketch-core probe also did not return within 90 seconds
and was interrupted. These runs establish neither correctness nor
incorrectness for the unresponsive paths.

**Control.** Keep only completed XPU paths in the normal test suite. Record
unresponsive probes as unverified, isolate follow-up probes, and use a bounded
wait before deciding whether to continue. Do not infer that a backend lacks
support solely from a timeout. See `XPU_VALIDATION.md`.

## P234: interpreting `torch.compile` failure as a model failure

**Trap.** Treating a missing compiler backend as a KSKBL execution error, or
reporting `torch.compile` performance from a non-compiling fallback.

**Evidence.** A CUDA compile smoke test on the Windows environment reached
PyTorch Inductor and raised `TritonMissing` because no working Triton
installation was available. The eager PyTorch CUDA path completed and was
measured separately.

**Control.** Record compilation as unavailable on the current stack. Do not
replace it with `backend="eager"` and label that result compiled performance.
Revisit compilation only with a supported compiler toolchain and report
compile time separately from steady-state execution.

## P198: treating a kernel mean embedding as an automatically closed state

**Trap.** Mapping a history to a characteristic embedding of one finite
future marginal and assuming that this vector alone can be recursively
updated after the next observation.

**Evidence.** K1's two-history witness has equal one-step laws but different
continuations after the same observed symbol. Kernel Bayes filters instead
maintain a latent belief embedding and use conditional observation and
transition operators to update it. HSE-PSRs provide a related predictive
state update. These mechanisms are established and rely on their
conditional/joint structure and process assumptions; a characteristic
marginal embedding alone does not provide that structure. See P198,
`KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`, and K1.

**Control.** Prove closure under every valid appended observation, including
the conditioning and transition operations. State the latent-Markov or
predictive-test assumptions. Audit the training support count and all Gram
operators separately from per-stream state width. Do not present kernel
Bayesian filtering or HSE-PSR updates as a new KSKBL mechanism.

## P196: clearing online kernel reads because they return basis coefficients

**Trap.** Treating a query-to-dictionary kernel read as automatically
Keyless because its output is not a raw historical token value, or treating
an online support dictionary as independent training memory when it is
populated from the active stream.

**Evidence.** Tang's online KKL-KPCA observer stores transformed states
sampled from the active trajectory, evaluates the current observer state
against those supports, and combines KPCA coefficients to produce a
coordinate. This is not the same readout as retrieving token values through
keys, but it is a query-to-history-support operation. The current project
definition requires explicit audit of such support sets; exact Keyless
compliance remains Potential Overlap. See
`KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`.

The source's finite dictionary claim is conditional on a bounded observer
trajectory and a positive novelty threshold. The packing bound depends on
the domain diameter, observer dimension, kernel bandwidth, and threshold.
It does not provide a universal constant-memory or resource-independent
guarantee. The dictionary and inverse Gram matrix also incur costs beyond
the KKL recurrence.

**Control.** Draw the read/write graph with each support's provenance and
the exact object returned by the kernel sum. Count dictionary, Gram-inverse,
and coefficient storage. State compactness and threshold assumptions before
calling the total state bounded, and compare against online KPCA prior art
and the earlier kernel state-space sequence models in
`KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md` before proposing an adaptive kernel
basis.

## P195: treating a causal observer-state kernel readout as unexplored

**Trap.** Claiming as a new broad mechanism the combination of a fixed-size
causal recurrent history state, an inference-time positive-semidefinite
(PSD) kernel readout, and no current-stream token-addressed value retrieval.

**Evidence.** Tang's KKL observer uses a fixed-dimensional causal linear
observer state and learns its physical-state readout with kernel ridge
regression over training support states. Pulling the Mercer kernel back
through the causal observer-state map gives a PSD kernel on observed
prefixes. The paper does not formulate generic sequence prediction, and its
support set is dataset-level memory rather than a per-token cache. This is
broad mechanism-family overlap; this screen does not decide equation-level
equivalence for any individual K0–K18 candidate.

At observer order one, its scalar recurrence reduces to K0 under the invertible
scale change \(s=z/(1-\beta)\). This is an exact state-update subcase, not
equivalence of the full KKL/KRR observer to K0. See
`candidates/K0/DERIVATION.md`.

**Control.** Compare any kernel-sequence proposal against both the causal
state map and the actual KRR inference read. Count support memory separately
from per-stream state. Do not claim the broad observer-state/kernel-readout
combination as new; require a narrower contribution and a fresh prior-art
search. See `KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md`.

## P194: confusing same-input contraction with observable-state retention

**Trap.** Treating contraction under a shared input path as proof that a
recurrent observer cannot encode an observable physical state, or treating
an injective observer state map as proof of arbitrary long-delay recall.

**Evidence.** Andrieu et al. (2026, arXiv:2611.09217v1) prove that a
contracting observation-driven latent flow can induce an injective map of a
physical state under differential observability and filter-rank assumptions.
Their contraction comparison is for latent trajectories driven by the same
observation path. Different physical states generally produce different
observation paths. By contrast, the KSKBL contraction–recall bound compares
states after a shared future input suffix. For a bounded state set, uniform
same-input contraction \(q<1\), and \(L\)-Lipschitz readout, an old-state
distinction is at most \(LRq^k\) after \(k\) common inputs. The observer
result does not contradict that bound or establish arbitrary payload recall.
The observer paper does not define an operative PSD sequence kernel.

**Control.** State whether the future input path is shared or generated by a
state-observable physical process. Separate observer convergence, injective
state representation, and arbitrary sequence recall. Preserve the task,
observability, sampling, precision, and readout assumptions. Do not infer
KSKBL originality from contraction or an injective embedding. See
`CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md` and P125.

## P193: applying a constant-order inverse identity to variable order

**Trap.** Treating a variable-order Caputo differential equation and a
variable-order fractional integral equation as the same model by reusing the
constant-order composition identity.

**Evidence.** In NvoFDE's definitions, the outer integral at time \(t\) uses
\(\alpha(t)\), while historical Caputo derivative values at time \(s\) use
\(\alpha(s)\). For \(x(t)=t\) and \(\alpha_\varepsilon(t)=a+\varepsilon t\),
the derivative of the proposed inverse composition at zero order variation
is \(-\frac{a}{2}(\psi(2)+\frac12)\ne0\). The paper itself notes that the
general variable-order differential and integral scenarios differ. See
`NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md`.

**Control.** Compare the operator definitions before comparing recurrences.
Prove the composition identity for the actual order function, or treat the
differential and integral equations as separate mechanisms. Keep each
numerical scheme and theorem attached to the operator it analyzes.

## P192: mistaking adaptive fractional memory for a KSKBL kernel

**Trap.** Treating a state/input-conditioned fractional order as a new
sequence mechanism, calling its lag weights an RKHS kernel without a
sequence-domain positive-definiteness proof, or inferring public availability
from a DOI deposit timestamp or issue date.

**Evidence.** NvoFDE (AAAI-25, 2025) makes the order depend on time and hidden
features and integrates past hidden features. Huang et al. (2020) study
variable-order fractional discrete-time recurrent networks. LOFT-RNN's
publisher record assigns it to January 2027, its Crossref DOI deposit is
dated August 2026, and a secondary abstract page is dated August 22, 2026;
the publisher online-first date remains unresolved. Its accessible abstract
reports \(O(N^2d)\) untruncated history computation. The available sources do
not establish a PSD sequence-level Gram kernel for these operators.

**Control.** Audit the earliest public source separately from DOI creation,
online-first publication, and issue date. Compare state/input conditioning,
fractional discretization, addressing, state size, and full complexity with
the closest earlier methods. Require a symmetric PSD sequence kernel and an
operative inference-time role before admitting a Kernel-Based mechanism.
Limit conclusions to the source material actually inspected. See
`LOFT_RNN_PRIOR_ART_AUDIT.md`.

## P191: using a full-sequence normalization in causal training

**Trap.** Treating exclusive-prefix statistics as sufficient to guarantee
causality when a separate scale is computed from all sequence positions.

**Evidence.** Echo's SKA uses a sequence-wide maximum key norm and a fixed
positive ridge term. Under its equations, the ridge readout depends on that
maximum as \(C_0(G_0+\varepsilon m^2I)^{-1}q\). A scalar \(K=2\) witness
also changes when a future key changes the maximum while the query's prefix
statistics remain fixed. The paper's suggested squared rescaling for all
accumulators also does not match the different homogeneity degrees of its
second-order matrices and value-key covariance.

**Control.** Audit every sequence-level normalization separately from the
causal mask and prefix scan. Derive how its scale enters regularization,
readout, and every statistic. Test future-perturbation causality at the
operator output after training-dependent projections can be nonzero. See
`ECHO_PRIOR_ART_CAUSALITY_AUDIT.md` and
`diagnostics/echo_sequence_max_causality_witness.py`.

## P190: treating decay-weighted quantization risk as an error theorem

**Trap.** Using a scalar decay product to claim a bound on quantization error
for a recurrent matrix state, or presenting mixed-precision state storage as
a new sequence-learning core.

**Evidence.** DAMP (2026) selects high-precision GDN/KDA key channels using
sampled local quantization error and a finite-horizon decay score. Its exact
error recursion is \(\Delta_t=A_t\Delta_{t-1}+R_t\), where
\(A_t=(I-\beta_tk_tk_t^{\mathsf T})\Lambda_t\). The rank-one key-dependent
factor can couple channels, so the scalar decay score is an empirical
allocation heuristic, not a general bound on the matrix-product error. The
underlying state is read by a query and stores key–value associations, so the
method is not Keyless under the project definition. See
`RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md`.

**Control.** Derive the complete transition product for the exact proposed
state, include quantization residuals and the output map, and state all
contraction assumptions. Audit calibration horizon, scale metadata, and
measured task loss separately. Distinguish a resource optimization from the
sequence-learning mechanism whose state it stores.

## P189: conflating a dual sequence kernel with the model's state realization

**Trap.** Reviewing only the sample-pair kernel recurrence and concluding
that a reservoir-kernel paper has no support-independent predictor or fixed
causal state.

**Evidence.** Wang's (2026) paper presents an `O(L)` scalar recurrence for
paired histories and dual kernel-ridge experiments, but its supplement also
gives the exact finite quantum-reservoir update
\(M_t=V[J_{u_t}+\Psi_{u_t}(M_{t-1})]V^{\dagger}\), a state with at most
\(D^2-1\) real coordinates, and linear primal readout solvers. The finite
reservoir therefore makes support-independent predictions after fitting.
Its separate recursive Haar feature map has width \(p_t=r_b+r_ap_{t-1}\);
for the reported generic ranks \((r_b,r_a)=(2,3)\), this is
\(p_t=3^t-1\), so it is not bounded in sequence length. The dual kernel
solver's support dependence must not be generalized to the primal reservoir
or every fixed-length feature representation. The coordinate count is not a
fixed-bit memory theorem; a precision or quantization model is required for
that conclusion. Under the project's current necessary-property table, the
finite reservoir also satisfies the broad Keyless, Sequence, Kernel-Based,
and Learning descriptors. This establishes category-level prior art, but
does not prove complete-model equivalence to an unspecified KSKBL core. See
STABLE_KERNEL_SEQUENCE_SCREEN.md and P127.

**Control.** Separate the exact physical state model, finite-feature primal
solver, and dual sample-kernel solver. For each, state the recurrence,
feature/state width as a function of length, readout, training costs, and
inference costs. Do not infer fixed-width memory from a finite maximum length,
or absence of a state from use of a dual kernel implementation. Treat the
finite reservoir as direct prior art for the broad project descriptor and as
strong mechanism-level overlap. Do not assert complete equivalence to every
classical KSKBL candidate without its equations.

## P188: treating a sensitivity Gram kernel as a content representation

**Trap.** Taking the Jacobian of a recurrent terminal state with respect to
its initial state, forming a Frobenius Gram kernel, and assuming that positive
definiteness implies a useful sequence representation or a new learner.

**Evidence.** For an additive linear time-invariant recurrence
\(s_t=As_{t-1}+Bx_t+c\), the initial-state Jacobian after \(N\) steps is
\(A^N\), independent of token values. The resulting kernel is constant on
all pairs of equal-length sequences. Its input Jacobian is also independent
of token values. Nonlinear transitions can depend on content, but this alone
does not prove predictive sufficiency or distinguishability. Recurrent
state-induced temporal kernels and parameter-gradient RNTKs are established
adjacent families; Graves's sequential Jacobian is an established RNN
sensitivity diagnostic and explicitly does not equate sensitivity with
contextual importance. None is asserted to be exactly the same feature map.

**Control.** Prove what variables the feature depends on before calling it a
sequence representation. Test content blindness on additive LTI systems;
state the scope of any counterexample; distinguish derivatives with respect
to state, inputs, and model parameters; and specify an operative causal
learning rule before candidate registration. A PSD identity alone does not
pass the KSKBL kernel-operationality gate. See
`INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md`, `FOUNDATIONS.md`, P147, and
P179.

## P187: mistaking online RKHS optimization for a sequence operator

**Trap.** Replacing each online example with the current causal prefix and
calling the resulting generic kernel-gradient learner a new recurrent
sequence mechanism.

**Evidence.** For a sequence kernel \(K\) and online loss \(\ell_t\), RKHS
gradient descent gives
\(f_{t+1}=(1-\eta_t\lambda)f_t-\eta_t\ell'_tK(u_t,\cdot)\). Its exact
representer expansion grows over observed examples. Kivinen, Smola, and
Williamson (2001) bound truncation error under stated assumptions; Cheng et
al. (2006) give an implicit update and bounded-memory SILK; He and Kwok
(2014) study support-budget policies. In an explicit finite feature map,
the update is ordinary online linear optimization. This refines P106's
bounded-support screen and does not assert full-model equivalence to KSKBL.

**Control.** Separate the history feature/state operator from the optimizer.
Count both states and all support storage. Audit support-example reads
against token-indexed history retrieval, and compare the feature map with
recurrent kernel and sequence-kernel prior art. Do not register the generic
reduction alone as a candidate. See
ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md, P106, and P187.

## P186: treating a rolling fingerprint as a new sequence learner

**Trap.** Treating an order-sensitive fixed-width polynomial hash and its
collision probability as a new learner because the update is causal and the
similarity is positive semidefinite (PSD).

**Evidence.** The Horner recurrence is in the Karp–Rabin polynomial
fingerprint family. The collision function is PSD by the elementary
one-hot-feature argument. Hash Kernels (Shi et al., 2009), general
sequentialized kernels (Király and Oberhauser, 2019), and random string
features used with linear classifiers (Wu et al., 2019) occupy adjacent
components. The targeted screen found no exact full-model equivalence to a
single source, but no distinct learner or capability was specified.

**Control.** Specify the learner and objective; show how the kernel affects
an operative prediction or update; count support storage, bucket parameters,
and query work; audit indexed reads against the no query-to-history
retrieval rule. A PSD proof alone does not pass the KSKBL originality gate.
See ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md and P186.

## Purpose

This file records specific reasoning errors and overlap traps found during
KSKBL development. Review it before proposing, naming, implementing, or
promoting a candidate. A recorded control reduces recurrence risk; it cannot
prove global originality or guarantee that every future mistake is prevented.

## Known pitfalls

| ID | Pitfall | Evidence and consequence | Required control |
| --- | --- | --- | --- |
| P01 | Treating a simple recurrence as new because it is minimal. | K0, s_t = λ ⊙ s_(t-1) + x_t, is a restricted n = 1 case of the String Kernel NN recurrence, a diagonal linear state-space system, and a rescaled exponential smoother. | Derive the impulse response and compare exact special cases before accepting any linear recurrence. See PRIOR_ART.md and SIMILARITY_AUDIT.md. |
| P02 | Treating a parameter restriction, variable rename, scaling, or coordinate change as a new mechanism. | K0's channelwise form is a diagonal parameterization; its scalar-decay form maps to a recurrent kernel machine subcase. State-space coordinate changes preserve the input-output system. | Check invertible state transformations, parameter tying, special cases, and transfer kernels. |
| P03 | Assuming that adding an input-dependent gate to an LTI recurrence creates a new architecture. | Input-dependent updates are central to selective SSMs and gated recurrent models; SelectLTI specifically places lightweight modulators around an LTI core. | Compare the full gate placement, state update, parameter generation, and readout against Mamba, RKM-LSTM, and SelectLTI. A different scalar gate is insufficient. |
| P04 | Calling an associative scan a new sequence mechanism. | Affine-map composition is associative and provides a parallel evaluation of an existing recurrence. | Separate model equations from their execution algorithm. Novelty claims must concern a distinct represented function or learning principle. |
| P05 | Treating “keyless” or removing the key projection as an unoccupied contribution. | Keyless Attention (Gao and Xu, 2026) removes the separate key projection but retains query-conditioned pairwise softmax attention and value-space routing. | Compare the exact Q/K/V computation. Do not claim novelty from key-projection removal or the word “keyless” alone. |
| P06 | Assuming kernel features plus fixed recurrent memory are unexplored. | Interdomain Attention (Kiyohara et al., 2026) combines kernel query/key features with SSM-compressed key/value state; Kernel Ridge Attention (Chen et al., 2026) derives recurrent kernel ridge regression, covariance-guided writes, a product content-time kernel, and associative block maps. KRA has no explicit token-key table in its primal state, but its exact dual function retains query-to-key reads. | Compare feature maps, state contents, write/read equations, objectives, and implied kernel before using this combination. Distinguish physical address storage from function-level query-addressed retrieval. See `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`. |
| P07 | Rebranding online compression or orthogonal writes as a new memory rule. | Lattice (Karami et al., 2025) derives orthogonal, state-dependent memory-slot updates and chunkwise computation. | Search for online optimization, residual projection, orthogonal update, and cache-compression equivalents. |
| P08 | Treating polynomial projection memory as a new kernel recurrence. | HiPPO-based OHSVGP interprets projections as interdomain inducing variables and updates GP kernel matrices recurrently. | Compare basis functions, projected statistics, covariance updates, and probabilistic objective. |
| P09 | Treating global pooling followed by token priority as a new causal kernel. | Contextual Priority Attention forms a global context, scores tokens relative to it, and sparsifies aggregation. It is not K0-equivalent, but occupies the global-summary/priority design direction. | Check whether the proposed readout is a global-context summary plus token scoring, and compare its causality and normalization. |
| P10 | Treating compact or learned memory keys as keyless sequence modeling. | MemSizer (Zhang and Cai, 2022) uses compact source projections and input-independent parametric memory keys for recurrent-style generation. | Distinguish absence of per-token key projections from absence of query-conditioned key-value retrieval; compare the memory equations. |
| P11 | Relying on names or text similarity instead of mathematical comparison. | Different names can encode the same function; similar words can describe different algorithms. | Compare equations, invariants, state-space transforms, kernels, computational graphs, and parameter maps. Record exact equivalence separately from broad proximity. |
| P12 | Treating mathematical overlap as proof of source-code plagiarism, or code independence as proof of algorithm novelty. | K0 was written locally, but its recurrence is mathematically equivalent to established mechanisms. These are separate audit questions. | Maintain separate code provenance and mathematical originality findings. |
| P13 | Treating passing tests, lower FLOPs, or a benchmark win as evidence of originality. | Tests establish only the property they exercise; efficiency and novelty are independent claims. | State what each test measures. Require a separate prior-art audit and fair experiment for each claim. |
| P14 | Treating a finite search as proof of global uniqueness. | The search omits unpublished work, patents, inaccessible papers, alternate terminology, and future publications. | Record search scope, sources, cutoff, and access limits. Use Pending Review or Potential Overlap where evidence is incomplete; never promise absolute originality. |
| P15 | Losing provenance because work is not tied to a commit or complete citation. | K0–K2 development predated Git initialization, so individual contemporaneous commit IDs are unavailable. The initial archive is a later snapshot. Some sources were accessible only as abstracts or records. | Record the relevant Git commit, full bibliographic data, version, URL/DOI, inspected sections, and access status. Do not backdate or reconstruct earlier commits. |
| P16 | Treating a future-law or future-feature embedding as a new state principle. | Predictive State Representations use future-test predictions; HSE-PSRs use conditional RKHS operators; PSRNNs use conditional future-feature expectations and recurrent updates. K1-A is a restricted instance of this established representation direction. | Compare the represented conditional law, feature map, state update, and conditioning operation against PSRs, HSE-PSRs, and PSRNNs. A finite feature vector is not a novelty distinction by itself. |
| P17 | Treating predictive memory compression as a new learning objective. | Predictive rate-distortion and past-future information bottleneck already trade past-memory rate against future prediction quality; recursive predictive bottleneck work also exists. | Derive the objective from the claimed loss and compare it algebraically with PRD, past-future IB, and recursive variants before claiming a new objective. |
| P18 | Equating fixed tensor width with bounded information or bounded hardware memory. | An unrestricted real coordinate can encode arbitrarily many discrete values; an RKHS sample expansion may scale with dataset size. Information rate, finite-precision bytes, FLOPs, and latency are different resource measures. | State precision/coding assumptions, stability and regularity constraints, state byte count, process class, and compute model. Do not infer a memory theorem from hidden dimension alone. |
| P19 | Presenting a generic state-count or packing lower bound as a new KSKBL theorem. | Finite-state universal prediction, finite-bit recurrent prediction, and target-specific predictive-memory bounds already study state capacity and forecast error; K2's TV result is the elementary pigeonhole/metric-packing argument. | Compare the source class, horizon, loss, encoder, decoder, update semantics, and average-versus-worst-case criterion against prior finite-state prediction work. Treat a generic packing bound as a design constraint unless a genuinely new task-specific theorem is derived. |
| P20 | Assuming a state that answers current prediction queries necessarily supports future updates or sequential generation. | Histories with the same current readout can retain evidence needed by a later update. Recent work analyzes this distinction for cumulative learning, kernel attention, hidden Markov filtering, and generation. | Define whether the target is a present readout, all future-event queries, a one-step continuation, or recursively generated output. Prove update closure and account for accumulated loss separately. |
| P21 | Running repository quality tools from the global PATH instead of the project environment. | In this checkout, pytest, Pyink, Pylint, and Mypy were installed under .venv but were not resolvable from PowerShell's PATH. | Invoke Python with .venv/Scripts/python.exe and tools with .venv/Scripts/<tool>.exe on Windows; record the actual command and environment. |
| P22 | Passing the same namespace-package source to Mypy directly and again through a test import. | Mypy reported the diagnostic module under both a top-level name and research.candidates.K2; an earlier K1 check encountered the same failure mode. | Check the test module with --namespace-packages --explicit-package-bases, or use one unambiguous package-discovery path. Do not list a source twice. For Pylint on research namespace packages, set --source-roots=. when required. |
| P23 | Treating an exact-arithmetic point-mass diagnostic or exhaustive encoder assignment as proof of the general TV minimax theorem. | The K2 diagnostic computes a closed form. Exhaustive small assignments check only the minimum largest-cluster size; the decoder lower bound still depends on the analytic probability argument, and the general packing proposition depends on the triangle inequality. | State which proof step each diagnostic covers. Keep the analytic derivation explicit and do not describe these tests as validating a sequence model or the general theorem. |
| P24 | Applying a conditional-future statement after a zero-probability prefix. | Ordinary conditional laws are undefined for zero-probability histories or continuations unless a separate conditional semantics is specified. | Restrict observational claims to valid positive-probability histories and prefixes. For controlled or counterfactual inputs, define the law semantics separately. |
| P25 | Treating a higher-order path signature, order-sensitive projection, or antisymmetric state as a new sequence kernel. | K3's state is a fixed projection of the first two path-signature levels; K13's arbitrary fixed truncation is the standard truncated signature feature map with Chen concatenation. Király and Oberhauser (2019) cover positive-definite sequentialized kernels with ordered tensor-moment features, and Tóth et al. (2025) give a recurrent decayed signature-feature learner. | Compare the complete feature map and state recurrence with signature kernels and recurrent signature features. Raising the truncation order, applying a fixed projection, random-feature approximation, or adding a familiar readout does not alone establish a distinct core. See `candidates/K3/DERIVATION.md` and `candidates/K13/DERIVATION.md`. |
| P26 | Assuming any distinct token swap changes K3, or that feature update closure implies predictive sufficiency. | Linearly dependent token pairs have zero antisymmetric interaction; distinct histories can share both K3 states yet have disjoint future laws. | Give explicit collision examples and state the process and decoder assumptions. Verify code autograd and batching boundary cases separately. |
| P27 | Calling K3's chunk composition a new parallel sequence mechanism. | Its formula is Chen's concatenation identity at levels one and two followed by a fixed projection; associativity alone does not establish a novel algorithm or efficient scan. | Derive the composition law, compare it to Chen's identity, and distinguish a mathematical scan from an implemented and benchmarked one. |
| P28 | Promoting a project-specific derivation, toy counterexample, or independently written diagnostic as a scientific originality claim. | K3's examples and PyTorch reference clarify local behavior, but its central ordered features and antisymmetric area have known mathematical counterparts. | Label these as local audit artifacts. Require a distinct mechanism or nontrivial theorem and an adversarial comparison before any contribution claim. |
| P29 | Treating conceptual batch complexity or theoretical differentiability as verified code behavior. | K3's reference accepts one sequence, and empty input produces zero tensors detached from the input graph. Its activation memory and parallel performance are unmeasured. | Compare every stated shape, gradient boundary, precision and memory bound with the actual interface; record unimplemented or unmeasured cases explicitly. |
| P30 | Treating a continuation-sensitive state distance as a new predictive mechanism. | K4's finite-horizon maximum of output-law distances is a behavioral pseudometric over shared continuations; exact zero distance is trace/behavior equivalence. Approximate bisimulation and trace metrics already study bounded behavioral preservation. | Separate a state-comparison criterion from a learned update, objective, and kernel. Compare against behavioral pseudometrics, approximate bisimulation, predictive-state equivalence, and finite-trace metrics before proposing a compression algorithm. |
| P31 | Treating a Hankel factorization or its induced linear state as a new sequence-learning mechanism. | For finite-rank sequence series, Hankel rank characterizes minimal weighted-automaton dimension; spectral learning recovers the transition matrices from shifted Hankel blocks. Linear PSRs provide the predictive-state interpretation. | Compare the full state/read/update equations with weighted automata, finite-rank Hankel realization, spectral PSRs, and kernel PSRs. A new basis-selection heuristic or an added kernel feature map alone does not establish a new core. |
| P32 | Treating a Schoenberg transform of a discounted behavior metric as a new sequence architecture. | K6's distance has established discounted-trace metric predecessors; the implication from conditional negative definiteness to an exponential positive-definite kernel is a general theorem. | Separate a valid kernelization from an original learning mechanism. Check discounted trace metrics, probabilistic process metrics, and generic distance-to-kernel theorems; require a distinct learnable state update or falsifiable capability before admitting a core. |
| P33 | Combining a Bayesian HMM filter, finite-state filter quantization, and a standard belief-space kernel under a new name. | Feng and Meng (2026) give recursive finite-state quantized filtering and generation bounds; Belief Net (Chen et al., 2026) learns HMM filters with next-observation loss; Pagès and Pham (2005) study quantized nonlinear filters. A positive two-state HMM in K7's audit locally expands Hellinger distance by about 2.76, so a Hellinger feature map does not imply filter contraction. | Compare filter equations and quantizer transitions first. Treat a change of belief metric as a component variation; prove a metric-specific stability/error theorem and a task-specific capability before considering a new core. Do not assume global Bayesian-filter contraction. |
| P34 | Treating kernel-state recurrence, online adaptation, fixed support budgets, or stability constraints as a new sequence-learning mechanism by combining them. | SRKOL already recycles a kernel hidden state and jointly adapts kernel and recurrent weights; LRKOL-MCC uses single-delay output feedback with sample-indexed Gram support and growing coefficient vectors; fixed-budget KRLS maintains a prescribed support budget; kernel-based nonlinear state-space learning already imposes explicit stability constraints. | Compare each mechanism separately and in combination. Distinguish an online adaptive filter's growing sample dictionary from a fixed-width state. Require a sequence-specific operator and objective plus a falsifiable capability not obtained by stacking established components. Record source-access limits; do not infer exact equivalence from broad thematic overlap. See `PRIOR_ART.md`. |
| P38 | Treating a change from previous-output feedback to kernel-hidden-state feedback, or joint tuning of recurrent and kernel weights, as a new mechanism without a separate capability. | Fan and Song (2014) describe recurrent-gradient reuse and error-dependent sparse online updates; Fan et al. (2015) explicitly describe kernel-state feedback and joint online adaptation, contrasting them with their earlier LRKOL method. | Compare feedback object, state transition, objective, parameter update, and convergence result. Do not claim equation-level equivalence without the full equations; do not claim novelty from these generic distinctions alone. |
| P39 | Treating multiple delayed outputs, random Fourier kernel features, and normalized online weight updates as a new sequence-learning core. | Zhao et al. (2024) formulate an online scalar time-series filter using `d_{r,i} = [d_{i-1}, ..., d_{i-r}]^T`, separate Gaussian random Fourier feature maps for current input and delayed outputs, a concatenated feature vector, and a normalized LMS weight update. | Compare the exact feature map, feedback signal at training and inference, objective, update, and state/resource semantics. A different downstream architecture is not automatically equivalent, but the combination alone is not a novelty claim. The indexed source does not replace full-paper review. |
| P40 | Treating multi-state recurrent kernel feedback or a robust kernel loss as a new core by themselves or by combining them. | Zhao, Chen, and Li describe an online multi-state recurrent kernel learner with feedback from multiple previous hidden states, a generalized maximum correntropy objective, joint kernel/recurrent weight adaptation, and Lyapunov convergence analysis. | Compare the feedback state and update, kernel estimator, objective, adaptation equations, and process/model class. The indexed source does not establish equation-level identity with a general KSKBL architecture; obtain and review full equations before claiming equivalence or distinction. Do not claim the generic component combination as novel. |
| P41 | Treating a data-adaptive RKHS principal subspace or online kernel eigenspace update as an unoccupied fixed-memory sequence mechanism. | Li and Príncipe (2026) describe KAPS, with dominant kernel-operator eigenfunction features, incremental rank-one eigenspace updates (iSPEED), novelty-selected dictionary updates (siSPEED), and LMS/RLS filtering. The authors' 2025 arXiv v1 precursor was reviewed equation by equation. | Compare the kernel operator, sample dictionary, eigenbasis update, coefficient transport, learning objective, and sequence/state semantics. This is direct prior art for adaptive kernel subspaces in online filtering, but not equation-level equivalence to a general neural sequence layer. The full 2026 journal equations remain unavailable; see P78 and KAPS_TRANSFER_AUDIT.md. |
| P42 | Treating orthogonal basis transport around a recursive kernel mean as a new ordered-sequence state update. | K8's update is the standard empirical kernel mean recursion expressed in a moving basis; its moment-derived state maps `(a, b)` and `(b, a)` to the same value. Recursive kernel mean embeddings and adaptive RKHS subspaces are established. | Derive the ambient-space statistic before interpreting the coordinate recurrence. Check permutation behavior, projection residuals, basis invariance, and recursive KME prior art. Do not treat coordinate transport or a PSD inner product as a new learning mechanism. |
| P43 | Treating a difficulty created by a chosen representation, such as changing basis coordinates, as an unmet foundational research problem without evidence. | K8 identified coordinate inconsistency after changing an RKHS basis, but gave no task-level failure of existing methods; KAPS already describes online eigenspace and coefficient updates. | State a concrete capability gap and a falsifiable failure under a defined comparison budget. If only coordinate bookkeeping remains, use the standard transformation and do not promote it as a new sequence-learning problem. |
| P44 | Applying a one-step error identity for an oracle-projected input state to a recursively compressed rollout. | In K8, the local discarded-residual formula assumes `z_t = U_t* mu_t`; after recursive compression, the actual coordinate error depends on accumulated ambient state error. | Define the recursive reconstruction error explicitly, derive its transition, and unroll the residual terms. Label oracle-reset comparisons separately from deployed rollout behavior. |

## Candidate review checklist

Before promoting any candidate, record a response for every relevant item:

- [ ] P01–P04: recurrence, state-space, smoothing, gate, and scan equivalence.
- [ ] P05–P10: keyless attention, kernel-memory, compression, projection, and
  global-priority overlap.
- [ ] P16–P20: predictive-state, kernel-embedding, predictive-rate-distortion,
  finite-state capacity, finite-precision resources, and update-closure overlap.
- [ ] P21–P22: project-environment and static-analysis module-discovery checks.
- [ ] P23–P24: distinguish diagnostics from proofs and define conditional
  laws only for valid histories and positive-probability observed prefixes.
- [ ] P25–P27: expand ordered features, check the antisymmetric factor and
  Chen's identity, and provide collisions and a predictive-sufficiency test.
- [ ] P28–P29: distinguish local artifacts from research novelty, and check
  implemented shapes, empty-input gradients, and unmeasured resource claims.
- [ ] P30–P44: distinguish behavioral metrics and kernelizations from learned
  mechanisms; compare finite-state filters, recurrent kernel states, budgeted
  dictionaries, recursive high-order kernels, finite-rank limits, temporal
  reservoir kernels, and recurrent GP kernels.
- [ ] P45–P120: inspect newer source-specific controls, including predictive
  sufficiency, random-feature signatures, finite predictive-state witnesses,
  online kernel states, and experiment/provenance traps.
- [ ] P11–P12: mathematical equivalence and source-code provenance are audited
  separately.
- [ ] P13–P15: evidence, scope, limitations, and provenance are explicit.
- [ ] The candidate has a dated independent derivation, an explicit problem,
  and at least one falsifiable capability that the closest prior art lacks.
- [ ] A human reviewer has examined the comparison before any originality
  claim or publication.

An unchecked item keeps the candidate Pending Review. Passing every item
supports only a scoped, provisional Distinct Candidate assessment.

## Sources added in the 2026-12-04 screening pass

- Xin Gao and Xingming Xu. 2026. [Keyless Attention: Value-Space Routing and
  Value-Only Caching for Efficient Transformers](https://arxiv.org/abs/2606.21848).
- Naoki Kiyohara et al. 2026. [Interdomain Attention: Beyond Token-Level
  Key-Value Memory](https://arxiv.org/abs/2605.24330).
- Karim Ben Khaled and Davy Monticolo. 2025/2026. [Contextual Priority
  Attention Enables Linear Time Sequence Modeling in
  Transformers](https://doi.org/10.1038/s41598-025-32639-x).
- Yizhe Zhang and Deng Cai. 2022. [Linearizing Transformer with Key-Value
  Memory](https://aclanthology.org/2022.emnlp-main.24/).
- Mahdi Karami, Razvan Pascanu, and Vahab Mirrokni. 2025. [Lattice: Learning
  to Efficiently Compress the Memory](https://arxiv.org/abs/2504.05646).
- Wenlong Chen et al. 2025. [Recurrent Memory for Online Interdomain Gaussian
  Processes](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html).
- Minseon Gwak, N. Benjamin Erichson, and PooGyeon Park. 2026. [Recovering
  Selectivity with LTI State Space Operators for Portable Long-Context
  Inference](https://openreview.net/pdf?id=sUzfGWAzOy).
- Syed Ibrahim Omer, Ginny Y. Wong, and Xiangyu Zhao. 2026. [MaRK:
  Markov-adapted Recurrent Kernels for Dynamic Operator Conditioning in State
  Space Models](https://arxiv.org/abs/2610.09092).
- Michael L. Littman, Richard S. Sutton, and Satinder Singh. 2001.
  [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html).
- Le Song, Jonathan Huang, Alex Smola, and Kenji Fukumizu. 2009.
  [Hilbert Space Embeddings of Conditional Distributions with Applications
  to Dynamical Systems](https://icml.cc/2009/papers/538.pdf).
- Cosma Rohilla Shalizi and James P. Crutchfield. 2001.
  [Computational Mechanics: Pattern and Prediction, Structure and
  Simplicity](https://doi.org/10.1023/A:1010388907793).
- Byron Boots, Geoffrey Gordon, and Arthur Gretton. 2013.
  [Hilbert Space Embeddings of Predictive State
  Representations](https://proceedings.mlr.press/r11/boots13a.html).
- Carlton Downey et al. 2017. [Predictive State Recurrent Neural
  Networks](https://proceedings.neurips.cc/paper_files/paper/2017/hash/2bb0502c80b7432eee4c5847a5fd077b-Abstract.html).
- Susanne Still. 2014. [Information Bottleneck Approach to Predictive
  Inference](https://doi.org/10.3390/e16020968).
- Michael Hahn and Richard Futrell. 2019. [Estimating Predictive
  Rate-Distortion Curves via Neural Variational
  Inference](https://doi.org/10.3390/e21070640).
- Shlomo Marzen and James P. Crutchfield. 2016. [Predictive Rate-Distortion
  for Infinite-Order Markov
  Processes](https://doi.org/10.1007/s10955-016-1520-1).
- Ambrus Tamás and Balázs Csanád Csáji. 2024. [Recursive Estimation of
  Conditional Kernel Mean
  Embeddings](https://www.jmlr.org/papers/v25/23-0168.html).

### P35: treating recursive high-order sequence kernels as an open mechanism

**Trap.** Inferring novelty from a positive-definite kernel over sequence
histories, ordered high-order interactions, or a recursive Gram computation.

**Evidence.** The Volterra reservoir kernel has an infinite-dimensional
tensor-algebra feature map, an explicit recursive Gram update, and a
universality result for bounded-input fading-memory filters. Infinite-
dimensional next-generation reservoir computing connects polynomial lag
features to kernel ridge regression and extends the construction to
Volterra kernels.

**Control.** Compare the candidate's state object and training/inference
complexities against sequence-kernel estimators and recurrent-kernel state
models. A finite truncation, trainable parameterization, or neural wrapper
is not by itself a distinct mechanism. Require a problem-derived learning
rule and a falsifiable capability before implementation.

### P36: claiming finite-rank kernel universality on an infinite history space

**Trap.** Claiming a fixed finite feature map exactly preserves the
universality of a kernel over all bounded semi-infinite histories.

**Evidence.** A feature map into finite-dimensional R^H yields an RKHS of
dimension at most H. On an infinite compact history space, C(K) is
infinite-dimensional, and a finite-dimensional subspace is closed, so that
RKHS cannot be dense in C(K).

**Control.** Scope universality claims to the actual function class and
readout. Distinguish exact universality from task-specific approximation or
a sequence of increasing finite dimensions. This argument concerns
finite-rank kernels with linear RKHS readouts; it does not rule out every
finite-state neural architecture.

**Scope check.** Grigoryeva and Ortega (2018) prove universality for
families of reservoir systems with varying state dimension, including
families with nonlinear readouts. Do not generalize the finite-rank kernel
argument to all finite-state neural architectures.


### P37: treating a recurrent-state inner product as a new sequence kernel

**Trap.** Calling the inner product of causal recurrent states, or a base
kernel applied to learned recurrent sequence embeddings, a new mechanism
without comparing the induced sequence kernel and its learning objective.

**Evidence.** Tino (2020) analyzes temporal kernels induced by linear
reservoir states. Al-Shedivat et al. (2017) learn recurrently structured
Gaussian-process kernels using an LSTM sequence embedding and marginal
likelihood. Sequence kernels over ordered data are also established in
Kiraly and Oberhauser (2019).

**Control.** Derive the induced kernel over complete histories, then compare
its feature map, update, objective, support/sample storage, and complexity
against temporal reservoir kernels, recurrent Gaussian processes, and
sequentialized kernels. Do not infer exact equivalence to a whole model from
shared feature-map construction.

### P45: requiring universal characteristic encoding through a fixed continuous state

**Trap.** Requiring one fixed-dimensional continuous state to induce a
characteristic kernel over all probability laws on arbitrary finite
real-valued histories, then treating failure of that requirement as a general
impossibility for fixed-state sequence learning.

**Evidence.** If the induced history kernel is characteristic, its mean
embedding separates Dirac measures, so the state encoder must be injective.
For a history domain containing an open subset of \(\mathbb{R}^{nd}\), a
continuous injection into \(\mathbb{R}^H\) is impossible when \(nd>H\), by
Brouwer's invariance-of-domain theorem. Alvarez (2026, Lemma 11) already uses
the same topological dimension obstruction for open families distinguished by
allowed continuations and readouts. A characteristic-kernel instance is a
narrow application of that established argument, not a new KSKBL theorem.

**Control.** State whether the objective requires injectivity of every history
law or only predictive sufficiency for a specified task and process family.
Distinguish this topological claim from finite-rank RKHS universality (P36),
finite-bit prediction-risk bounds (P19), and general fixed-state learning.
Inspect the exact assumptions and task-specific results in Alvarez's paper
before making a memory-capacity claim.
Do not use the obstruction to rule out task-specific models. See
`research/FIXED_STATE_CHARACTERISTICNESS.md` for the assumptions and proof.

### P46: treating adaptive forgetting as a new sequence mechanism

**Trap.** Claiming input-adaptive or loss-adaptive forgetting, expert selection
among transformed predictors, or adaptive kernel dictionaries as a standalone
KSKBL novelty claim.

**Evidence.** NonSTOP (Xie et al., 2018) uses weighted-majority selection over
transformed online predictors. Kazi et al. (2026) adapt a forgetting factor for
online spectral estimation using a Whittle-likelihood objective. Guo et al.
(2022) study sparse online RKHS prediction with adaptive kernel structure and
kernel dictionaries. These works address distinct tasks and are not asserted
to be equivalent to a full KSKBL architecture.

**Control.** State the target sequence task and its unmet limitation before
defining an update. Compare the state, objective, and capability to these
task-specific methods. A neural reparameterization or mechanical combination
does not establish originality.

### P47: forgetting a square in a weighted-state normalization

**Trap.** Updating a sum of squared history weights with the unsquared decay
factor.

**Evidence.** If every old weight is multiplied by `λ` and the new weight is
one, then `C_new = Σ(old weights × λ)² + 1 = λ² C_old + 1`. The published
adaptive forgetting-factor spectral estimator by Kazi et al. (2026) defines
its normalizer as a sum of squared taper weights but prints an unsquared factor
in Eq. (9). The discrepancy is directly visible in the paper's own definitions;
it is recorded as a source-level inconsistency, not as an originality claim.

**Control.** Derive every normalization update from its defining sum after each
weight transformation. Check fixed and adaptive decay separately, then verify
that the recurrence agrees with a direct finite-sequence computation before
using it in an implementation. See `SIMILARITY_AUDIT.md` for the derivation
and scope.

### P48: treating a finite exponential approximation of long memory as new

**Trap.** Motivating a new recurrence by a power-law lag response, then
approximating it with a finite bank of exponential modes and claiming that
the bank itself is a novel sequence mechanism.

**Evidence.** The gamma-integral/Laplace representation of power laws is
standard, and FRAC (Kobyzev et al., 2026) derives fractional long memory and
uses a finite sum-of-exponentials state bank. RetNet (Sun et al., 2023) uses
fixed exponential decays across heads for multiple retention time scales.
FRACTAL (Li et al., ICML 2026) also integrates fractional measure theory into
recurrent state-space memory.
These are component-level boundaries; they do not imply that every complete
architecture using multiple decay modes is equivalent to those works.

**Control.** Specify the target task, finite-horizon approximation error,
mode-selection rule, and a capability not supplied by the closest fractional
memory methods. Compare state equations and readout, not just the lag-response
plot. Do not call a quadrature identity a new learning algorithm.

### P49: claiming event-selective identity updates as a new memory rule

**Trap.** Using a binary gate to either retain a recurrent state exactly or
replace it with a new nonlinear state, then treating the hold/update switch
alone as a new mechanism.

**Evidence.** suRNN (Yin et al., 2026) uses neuron-wise binary selective
updates and exact state preservation during skipped updates. Its task and
complete architecture need not match a future KSKBL model; the generic
identity-preserving update rule is already prior art.

**Control.** State a different mathematical objective and demonstrate a
distinct capability under matched state, parameter, and compute budgets.
Do not rely on renaming the gate, changing its scheduler, or adding a standard
kernel readout.

### P50: treating scanability or chunk composition as an algorithm contribution

**Trap.** Claiming novelty from rewriting a recurrent computation as an
associative scan, composing affine chunk transitions, or supporting both
parallel training and sequential inference.

**Evidence.** Prefix-scan state updates and the broader Prefix-Scannable
Models class are characterized by Yau et al. (ICLR 2026), which unifies
multiple state-space and linear-transformer models. A scan is a computation
schedule unless a distinct state algebra or learning capability is proved.

**Control.** Compare the state-composition operator and sequential semantics
against the established scan model classes. Attribute scan complexity
correctly and isolate any independent contribution from the schedule.

### P51: treating project-specific terminology as a literature gap

**Trap.** Defining “Keyless” operationally for KSKBL and assuming that papers
using the same term either share the same mechanism or do not count as prior
art.

**Evidence.** Long et al. (2018) use itemwise scoring and sequence pooling over
bidirectional annotations; Liu et al. (2024) use itemwise MLP scores and
hierarchical pooling; Gao and Xu (2026) remove the key projection but retain
query-to-cached-value retrieval. These are distinct mechanisms, and none is
asserted equivalent to a complete KSKBL architecture.

**Control.** Audit the equations and task pipeline separately. Record shared
terminology, component overlap, conditional equivalence, and full-model
equivalence as different findings.

### P52: treating causal weighted pooling as a new kernel sequence operator

**Trap.** Rewriting itemwise softmax pooling as a running state, adding a
running maximum for numerical stability, or deriving an associative chunk
merge and calling that update a new sequence-learning mechanism.

**Evidence.** The stable normalizer update is Milakov and Gimelshein's online
softmax recurrence. FlashAttention combines those statistics with weighted
values. The resulting terminal pool is permutation invariant if the score and
value maps act independently on each item. A later feature inner product is
positive definite by the ordinary feature-map argument, but the pool does not
thereby become a kernel-dependent learning rule. See the rejected K10 record.

**Control.** Prove the pool's order behavior, identify any contextual encoder
that carries order information, derive the minimum sufficient statistics,
compare the chunk operator to online softmax, and state the kernel's actual
role in the learning objective. Do not promote the pool to KSKBL on the basis
of its streaming implementation.

### P53: treating RKHS innovation correction as a new keyless sequence core

**Trap.** Removing explicit Transformer Key matrices, then defining a fixed
RKHS state prediction and observation-feature residual correction as a new
Keyless Sequence Kernel mechanism.

**Evidence.** The Kernel Kalman Rule already predicts an embedded state and
updates its mean with a kernelized observation innovation and gain; it also
propagates covariance and has finite-subspace variants. Conditional mean
embedding filters and the learned Embedded Latent Transfer Operator family
provide additional prior art for kernel-space sequential state evolution.
These are component-level overlaps, not claims that those full estimators are
identical to a differentiable token-prediction neural architecture.

**Control.** Define Keyless by the absence of token-indexed historical
address/value retrieval, and define the kernel's role in the causal history
operator or learning objective. Then specify a task gap not addressed by KKR,
conditional-embedding filters, recurrent kernel models, or sequence-kernel
estimators. A bounded state, learned gain, kernel residual, or lack of explicit
Key projection alone does not establish originality. See K11 and
`FOUNDATIONS.md`.

### P54: treating a normalized kernel readout as continuation-sufficient state

**Trap.** Storing only the current normalized kernel output, or assuming that
an exact kernel-attention read can be represented by a fixed-dimensional
continuous state for arbitrary keys and queries.

**Evidence.** Alvarez (2026, arXiv:2610.13881v1), Proposition 7, shows that
two alternative next-token values at the same key reveal the prior unnormalized
numerator and denominator functions. Theorem 8, stated for a strictly
positive query-key score function (not necessarily a Mercer
positive-definite kernel), gives exact continuous state dimension
`r_kappa(p + 1)` for positively weighted histories when the score-section
span has finite dimension, and no finite state for infinite span under its
assumptions. For exponential attention over an open query domain with
distinct real keys, the exact fixed-length state dimension grows as
`N(d + p)`; this special score is positive definite on the common real
domain. This is a theorem about query-to-key/value attention, not about
every KSKBL model. Its finite-bit ridge law is also task-specific and does
not imply a language-model lower bound.

**Control.** State the allowed continuation set, what the stored state must
reconstruct, whether the query domain is restricted, and the loss and
precision model. Audit whether kernel evaluation retrieves token-indexed
historical contents; such a mechanism fails KSKBL's Keyless condition even
if it is a valid kernel method. Do not transfer exact or finite-bit bounds to
other model classes without a reduction. See the continuation-state screen
in `SIMILARITY_AUDIT.md`.

### P55: treating decayed signature features as an unoccupied kernel mechanism

**Trap.** Proposing a sequence-signature feature state with trainable or
data-dependent forgetting and claiming novelty because it is recurrent,
finite-dimensional, or has no query-to-token-key retrieval.

**Evidence.** Tóth, Adachi, Osborne, and Oberhauser (AISTATS 2025) describe
Random Fourier Decayed Signature Features (RFDSF), a data-driven forgetting
mechanism for random Fourier signature features, used in a recurrent
variational Gaussian-process forecaster. This is mechanism-family prior art,
not proof of equivalence to a complete, separately specified KSKBL model.
Their feature definition weights each signature increment by its age and a
channel-wise exponential decay, and their level-wise recurrence computes
those features without token-address lookup. The published equations and
objective were inspected. The authors' public implementation registers the
decay as a trainable parameter constrained to \([0,1]\); it was only inspected
read-only and was not copied or executed.

**Control.** Treat signature kernels, recurrent signature features, and
adaptive forgetting as established components. Define a task and resource
regime first, then show that a kernel-dependent keyless update has a
falsifiable capability beyond RFDSF, recurrent kernel models, predictive
kernel states, and RKHS filters. Do not vary only the feature approximation,
decay, or output head. See the 2026-12-05 entry in `SIMILARITY_AUDIT.md`.

### P56: confusing scan depth with sublinear total work

**Trap.** Describing a parallelizable recurrence or associative scan as
sublinear computational work without counting all updates and feature
operations.

**Evidence.** Tóth et al. (AISTATS 2025) state RFDSF work complexity
\(O((M+W)MLD+MLDd)\), where \(L\) is sequence length and the other symbols
are fixed design dimensions. This is linear in \(L\) under that assumption.
A scan can reduce parallel depth while still performing work proportional
to the number of sequence positions.

**Control.** Report work, span/depth, memory, and hardware runtime separately.
State which dimensions are held fixed, and do not infer practical speedup
from scanability alone. See the equation-level RFDSF audit in
`SIMILARITY_AUDIT.md`.

### P57: assuming decay parameters are variational random variables

**Trap.** Assuming every learned hyperparameter in a variational Gaussian
process belongs to its variational posterior, or claiming a decay constraint
from the paper's notation alone.

**Evidence.** The RS\(^3\)GP main-text variational factorization lists the
readout weights, random Fourier frequencies, and phases, while the authors'
released implementation registers `raw_decay` as a trainable parameter and
constrains its transformed value to \([0,1]\). The decay is deterministic in
that implementation, even though other model variables use variational
inference.

**Control.** Check the mathematical paper and official implementation
separately. Record which parameters are point-estimated, variational, or
fixed; record transformed parameter domains and constraints. Do not infer
posterior membership or stability from naming alone. See
`SIMILARITY_AUDIT.md`.

### P58: equating a kernel predictive state with a new KSKBL mechanism

**Trap.** Defining a history state as an RKHS embedding of its conditional
future law, then treating the use of a kernel or the absence of a Transformer
Key projection as evidence of a new sequence mechanism.

**Evidence.** Brodu and Crutchfield (2022) define predictive-equivalence
causal states in an RKHS, give causal-state evolution, and use it for
prediction. Jurgens and Brodu (2025) give an empirical estimator that weights
stored past windows and embeds the paired future windows. Their kernel
similarity and prediction-state construction are direct prior art. The
empirical estimator's sample-support lookup is distinct from token-indexed
KV retrieval, but its read path must still be disclosed and assessed.

**Control.** Specify whether the kernel state represents histories,
conditional futures, recurrent states, or training examples. State exactly
what is stored and what is queried at each step. Do not claim novelty from a
new parameterization, finite-dimensional projection, neural readout, or
implementation alone. Require a task-specific update, objective, and
falsifiable distinction from kernel ε-machines, predictive-state models, and
recurrent kernel filters. See KERNEL_CAUSAL_STATE_SCREEN.md.

### P59: treating fixed-dimensional kernel predictive filtering as unoccupied

**Trap.** Claiming novelty because a sequence state has fixed dimension,
uses kernel features, updates recursively without token-addressed retrieval,
or is differentiable and trained with a prediction loss.

**Evidence.** Predictive State Representation with Random Fourier Features
(RFF-PSR; Hefny, Downey, and Gordon, AAAI 2018) represents controlled-process
predictive states with random Fourier features, kernel embeddings, moment
matching, and a learned recursive filter. Recurrent Predictive State Policy
(RPSP; Hefny et al., ICML 2018) uses linear state extension, kernel Bayes
conditioning, finite RFF/principal component analysis (PCA) features, and
backpropagation through time in a recurrent predictive-state policy. These
are close prior art for fixed-dimensional,
kernel-based, keyless recurrent prediction in controlled settings.

**Control.** Compare the exact state meaning, action/observation inputs,
prediction horizon, update, loss, feature budget, and storage. Do not claim
full-model identity with generic next-token models; do not treat the
controlled-task difference as evidence of novelty by itself. Require a
falsifiable capability beyond RFF-PSR/RPSP and neighboring predictive-state
and kernel-filter methods. See KERNEL_CAUSAL_STATE_SCREEN.md.

### P60: overlooking recurrent kernel machines as keyless sequence models

**Trap.** Treating the combination of a causal fixed state, a recursively
evaluated sequence kernel, a learned readout, or dynamic memory gates as an
unoccupied KSKBL mechanism, or treating kernel-based recurrence as novel
because it avoids token-addressed retrieval.

**Evidence.** Liang, Wang, Li, Henao, and Carin (NeurIPS 2019) derive a
recurrent kernel machine with memory update
`c_t = X̃ x_t + q_θ(c_{t−1})` and output `h′_t = q_θ(c_t)`. They impose
Mercer conditions on the kernel construction, derive feedback and gated
RKM-LSTM/RKM-CIFG variants, and report next-word language modeling on Penn
Treebank and WikiText-2. This is direct prior art under the project's
operational Keyless definition. It does not establish equivalence to every
possible KSKBL model.

**Control.** Compare the full kernel definition, memory update, feedback,
readout, task, and resource budget against the primary paper. Do not treat a
new pointwise map, gate, projection, or code path as a substantive distinction
without a proved or measured task-level property. See
KERNEL_CAUSAL_STATE_SCREEN.md and the official NeurIPS paper in PRIOR_ART.md.

### P61: equating a non-associative scan with the original recurrence

**Trap.** Replacing a left-to-right recurrence with a parallel tree reduction
and assuming that the outputs, chunked computation, and streaming state are
unchanged even when the binary operator is non-associative.

**Evidence.** Prefix-Scannable Models (Yau et al., ICLR 2026) define
non-associative aggregation by a fixed Blelloch tree and use an online
binary-counter algorithm to reproduce that same tree. The paper distinguishes
these tree prefixes from a left-fold recurrence. The general PSM inference
state stores logarithmically many chunk roots, not a constant-size state.
For example, `a ⊕ b = a + b + a²b²` has identity zero but
`(1 ⊕ 1) ⊕ 2 = 41` while `1 ⊕ (1 ⊕ 2) = 57`.

**Control.** State the parenthesization as part of the model definition.
Prove equality between parallel, chunked, and online paths under that exact
semantics; report state growth in `N` and chunk size. Do not claim a new
parallel algorithm from generic prefix scans or binary-counter streaming.
For KSKBL admission, separately prove kernel positive definiteness and
audit the actual Keyless read path. See `PREFIX_SCAN_SCREEN.md` and the PSM
primary paper in `PRIOR_ART.md`.

### P62: counting binary-counter merges but omitting prefix reads

**Trap.** Claiming amortized `O(1)` aggregation work per streamed prefix by
counting only binary-counter carry merges while omitting the work to emit the
prefix summary.

**Evidence.** The PSM paper's Algorithm 2 folds every occupied root from
most-significant to least-significant bit to emit `p`. For a prefix of `m`
chunks, that loop makes `popcount(m)` aggregation calls as written. The carry
merges sum to `O(R)`, but the emitted-prefix loops over `R` chunks sum to
`Σ_{m=1}^R popcount(m) = Θ(R log R)`. A cached fold for occupied roots reduces
the output update to at most one additional aggregation while preserving the
tree order and `O(log R)` memory, but this cache is not shown in the inspected
pseudocode. The cache's nearest-higher-root array scan has `O(R)` total slot
inspections: for `R = 2^L`, a gap of `d` between the lowest two set bits
occurs `2^(L-d)-1` times, and
`Σ_{d=1}^{L-1} d(2^(L-d)-1) < 2R`; arbitrary `R` is bounded by the next
power of two. This is an operation-accounting gap, not proof that the paper's
PSM complexity claim is false.

**Control.** Count state updates and prefix-output computation separately.
If using a cached fold, define the cache at level `k` as the fold ending at
that occupied root, excluding lower roots. Prove the carry update against
that invariant and separately account for locating the next occupied level.
The reproducible finite check is
`research/diagnostics/psm_prefix_cache_audit.py`; it compares cached prefixes
against the direct fold and static Blelloch scan through 512 chunks, but it is
not a runtime benchmark.

### P63: misreading a prefix-cache invariant during review

**Trap.** Declaring a cached prefix invalid because a binary carry changes
lower roots, without first specifying which roots each cache includes.

**Evidence.** In the PSM binary-counter state, define `P_k` only for an
occupied root at level `k`, as the left fold from the most-significant
occupied root through `k`. A carry at level `k` clears lower roots and
replaces the root at `k`; caches for occupied levels above `k` remain
unchanged because they exclude all lower levels. If `j` is the nearest
occupied level above `k`, the new cache is `P_k = Agg(P_j, carry)`; if no such
level exists, it is the carry. The standalone diagnostic
`research/diagnostics/psm_prefix_cache_audit.py` confirmed exact
parenthesized equality with both the direct fold and static Blelloch scan
through 512 chunks. An earlier review objection that all higher caches became
stale was incorrect.

**Control.** Write the cache invariant with its index boundary before
assessing invalidation. Check the transition for (a) no carry, (b) a carry
with a higher occupied root, and (c) a carry with no higher root. Keep the
finite check separate from the algebraic proof and from a full runtime
complexity claim. See `PREFIX_SCAN_SCREEN.md` and P62.

### P64: treating noncommutative accumulation plus a kernel as a new sequence mechanism

**Trap.** Claiming a new keyless sequence learner from an associative,
order-sensitive state update on a non-Abelian group followed by a positive
definite kernel readout.

**Evidence.** The update \(g_t=g_{t-1}x_t\) computes the finite-group
cumulative-product task. Marchetti et al. (ICML 2026) analyze that task and
give recurrent sequential composition and adjacent-pair parallel composition.
For any PSD state kernel \(k_G\),
\(K(w,v)=k_G(\Pi(w),\Pi(v))\) is the standard pullback through the product
map. It cannot distinguish histories in the same fiber of \(\Pi\), even if
their next-token targets differ. Group kernels based on positive-definite
functions are established by Fukumizu et al. (NeurIPS 2008). See
`candidates/K12/DERIVATION.md` and `PRIOR_ART.md`.

**Control.** Specify the target before choosing the state quotient. Test
whether histories with the same proposed state can have different target
continuations. Separate a known state recurrence from the novelty of its
kernel and learning objective. Count representation-specific arithmetic and
kernel-readout storage; an abstract finite-state bit count is not an
autodifferentiable PyTorch cost.

### P77: conflating computed group products, hidden-state identity, and training convergence

**Trap.** After finding a recurrent group-composition construction, describing
it as the exact same internal state representation as an abstract
group-element recurrence, or claiming that gradient descent learns the
constructed solution.

**Evidence.** Marchetti et al. (ICML 2026), Eqs. 19–21, construct a quadratic
Elman RNN whose decoded output at each step equals the encoding of the prefix
group product. This establishes computed-task and decoded-prefix overlap with
K12, while the RNN's internal hidden state is a real vector and is not
identical by definition to K12's group element. The paper describes the
recurrent construction as constructive and does not analyze convergence of
gradient descent to it; it reports partial empirical evidence separately.
The authors' arXiv v2 full HTML was inspected and cross-checked against the
official PMLR record. See candidates/K12/DERIVATION.md and PRIOR_ART.md.

**Control.** State whether a comparison concerns the target function, decoded
outputs, latent-state representation, or training dynamics. Use the paper's
construction only for claims it proves, and distinguish its experiments from
an optimization guarantee.

### P65: confusing online learner state with fixed recurrent history state

**Trap.** Treating a regret-bounded online predictor as evidence for a
fixed-size recurrent sequence representation because it processes examples
one at a time or uses a finite lag window at each chosen horizon.

**Evidence.** Aggarwal's infinite-memory logistic-prediction result uses the
horizon-dependent set
\(S_T=\{j\leq T:(T-j+1)r_j^2\geq1\}\). Its online Newton learner
maintains an \(|S_T|\times|S_T|\) curvature matrix and stores the most recent
\(\max S_T\) exogenous inputs, for total storage
\(O(|S_T|^2+\max S_T)\) in its real-arithmetic accounting. For every fixed
positive lag radius, that lag eventually enters \(S_T\) as \(T\) grows.
Thus an infinite-support envelope yields a horizon-growing state; the
paper's minimax regret guarantee does not imply a time-independent
fixed-size recurrent state. A fixed finite-support envelope gives bounded
lag count but assumes a finite-memory source class. The matrix belongs to the
online learner's parameter/covariance state, while the lag buffer stores
recent inputs; these have different meanings from a neural layer's learned
history representation.

**Control.** For any online or streaming reference, report separately (a)
the predictor's parameter and optimizer state, (b) the raw-input/history
buffer, and (c) the model's recurrent representation. State whether each
dimension depends on the horizon, envelope support, precision, or task class.
Do not infer a Mercer-kernel mechanism or a KSKBL core from an online regret
bound. See PRIOR_ART.md and SIMILARITY_AUDIT.md.

### P66: confusing online sample order with a causal sequence-history mechanism

**Trap.** Treating an online predictor that consumes an ordered data stream as
a sequence model whose output depends on the order of the input history.

**Evidence.** Ohn's Section 4 model has i.i.d. categorical contexts and a
fixed coordinate parameter for each category. Its posterior state consists
of per-category counts and response sums, which are unchanged when the same
observed pairs are permuted. Its truncated posterior changes memory and
regret but does not define an order-sensitive transition over token
histories. Section 5's sparse GP update likewise accumulates feature Gram
and response statistics through commutative sums. It is a kernel-based
online regression method, not an autoregressive sequence-state operator.

**Control.** For every sequential-learning reference, write the conditional
data model and the state actually retained. Test whether permuting a fixed
set of observed pairs changes the terminal state and the next prediction
after all pairs have been processed; intermediate online predictions can
still differ when prefixes differ. Distinguish an online sample index from
a temporal lag or causal continuation. Classify memory and regret results
only for their stated problem; require an order-sensitive task-level
property before using them as a KSKBL sequence mechanism. See PRIOR_ART.md
and SIMILARITY_AUDIT.md.

### P67: treating a one-step loss as proof of predictive-state closure

**Trap.** Claiming that a state preserves all futures or is recursively
closed after reporting only a next-token loss or a one-step identity at one
fixed prefix.

**Evidence.** For a fixed future block `Y` and state `S=f(H)`, log-loss excess
Bayes risk is exactly `E[KL(P(Y|H) || P(Y|S))]`. Zero excess certifies equality
of conditional laws only for that target block, almost surely. Two histories
can have the same deterministic next token and different second tokens, so a
one-step partition at the current time need not preserve a two-step target.
However, exact one-step sufficiency at every reachable prefix plus an exact
state update `S_(t+1)=Phi(S_t,X_(t+1))` implies all finite-horizon
sufficiency by the chain rule. The all-continuation predictive quotient is
established PSR and causal-state prior art; a kernel embedding alone does not
establish update closure.

**Control.** Name the stochastic process, prediction horizon, loss, state
budget, and whether sufficiency is exact or approximate. For an all-future
claim, prove one-step conditional sufficiency at every reachable prefix and
prove exact state-update closure, or prove the finite-horizon laws directly.
Do not infer closure from empirical next-token fit or originality from
kernelizing a known predictive quotient. See
`PREDICTIVE_SUFFICIENCY_BOUNDARY.md`, `PRIOR_ART.md`, and
`SIMILARITY_AUDIT.md`.

### P68: overlooking the all-horizon consequence of closed one-step state

**Trap.** Asserting that one-step predictive sufficiency can never imply
longer-horizon sufficiency, even when the same state is updated exactly and
the one-step conditional law is correct at every reachable prefix.

**Evidence.** Under `S_(t+1)=Phi(S_t,X_(t+1))` and
`P(X_(t+1)|H_t)=q(.|S_t)` almost surely at every time, repeated conditioning
shows that every finite continuation probability is a product of the
one-step probabilities along the state trajectory. The separator example
only refutes a one-step partition at a single prefix when closure or
successor-prefix sufficiency is absent. An earlier draft of P67 blurred
these conditions; the corrected derivation is in
`PREDICTIVE_SUFFICIENCY_BOUNDARY.md`.

**Control.** Check both directions carefully: one-step loss alone does not
prove recursive closure, while exact one-step sufficiency plus closed update
does imply finite-horizon sufficiency. State the quantifiers over reachable
prefixes and record whether the claim is exact, approximate, or empirical.

### P69: treating a kernel score on future paths as a new sequence architecture

**Trap.** Claiming a new KSKBL core from using an RKHS/MMD score, signature
kernel score, or prequential sum of proper scores to train a sequence
forecaster.

**Evidence.** Proper kernel scores for distributions are established. Bonnier
and Oberhauser develop scoring rules on path spaces using signature features.
Pacchiardi et al. train generative neural forecasters with prequential
scoring rules, including kernel scores. Dodson and Dutta define a
signature-kernel score over complete future paths and use it with sliding-
window prequential training of a multi-step U-Net forecaster. These works
occupy objective-level and path-kernel components; their reviewed models do
not establish a fixed-size recurrent KSKBL state update. This is component
overlap, not full-model equivalence.

**Control.** Separate the outcome kernel and scoring objective from the
history-state transition. Audit the entire state update for causal closure,
fixed storage, and token-address retrieval, then compare the objective to
path-signature and prequential scoring prior art. Do not claim the loss or
signature kernel alone as the KSKBL contribution. A kernel used only by a
training loss does not make the inference-time sequence operator
kernel-based. The kernel must determine or materially alter causal
state formation, transition, or prediction readout. See
`PREQUENTIAL_KERNEL_SCORE_SCREEN.md` and `PRIOR_ART.md`.

### P70: treating strict propriety as a finite-sample learning guarantee

**Trap.** Inferring that a strictly proper score guarantees a finite model
will recover the true sequence law or a useful recurrent state after
optimization on finite data.

**Evidence.** Strict propriety gives a unique population minimizer at the
true distribution when the score's assumptions hold and the candidate model
can represent that distribution. Pacchiardi et al. explicitly distinguish
the well-specified case from the case where no model parameter induces the
true law; propriety alone then does not characterize the number or quality
of constrained minima. Finite samples and optimization introduce further
gaps. See `PREQUENTIAL_KERNEL_SCORE_SCREEN.md` and the official JMLR source
in `PRIOR_ART.md`.

**Control.** State the realizability assumption and function class. Separate
the score's population propriety theorem from estimator consistency,
finite-sample generalization, optimization behavior, and recurrent-state
closure. Support each claim with its own assumptions and evidence.

### P71: counting kernel-score complexity as the whole sequence model

**Trap.** Treating a favorable per-kernel asymptotic cost as the cost of
training or evaluating the full probabilistic sequence model.

**Evidence.** The signature-kernel path score in Dodson and Dutta's paper
contains pairwise forecast-ensemble terms: direct computation uses
`M(M-1)` forecast-pair terms and `M` forecast-to-observation terms per patch.
The cited signature-kernel solver's `O(d*l)` regime depends on enough
parallel threads to cover its discretization grid. It excludes path
generation, automatic differentiation, optimizer work, patch count, and
hardware constants. The paper also reports numerical instability in some
kernel/high-dimensional settings. No KSKBL timing follows from these source
complexities; its weather experiments were not reproduced.

**Control.** Report the number of kernel evaluations, outcome-path length,
path feature dimension, ensemble size, patch/window count, solver regime,
backward cost, and memory separately. Measure the full forecaster on the
target hardware before making latency or efficiency claims. See
`PREQUENTIAL_KERNEL_SCORE_SCREEN.md` and `PRIOR_ART.md`.

### P72: treating kernel predictive states or predictive compression as a new core

**Trap.** Claiming a new KSKBL mechanism from embedding a conditional future
law in an RKHS, recursively conditioning that embedding on each observation,
or optimizing a finite-memory past-to-future information bottleneck.

**Evidence.** HSE-PSR defines a future-test conditional embedding operator as
its state and updates it by action conditioning followed by kernel Bayes'
rule. Its Gram-matrix implementation recursively updates coefficients over
training histories. NPRD optimizes `I(Z; future) - λ I(past; Z)` and uses
recurrent encoder and decoder networks. These are direct state-mechanism
and objective-level prior art, respectively. Neither source is asserted
equivalent as a complete model to every KSKBL architecture.

**Control.** Separate predictive-state semantics from the concrete update,
and separate the compression objective from the sequence kernel. Name the
process, horizon, state budget, support policy, and kernel role. Compare the
full update against HSE-PSR, RFF-PSR/RPSP, recurrent kernel machines, kernel
causal-state models, and predictive rate-distortion under matched settings.
Do not infer novelty from omitting Transformer key projection or from using
a finite-dimensional approximation. See
`PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`.

### P73: confusing restricted state equivalence with full-model equivalence

**Trap.** Calling two complete algorithms equivalent because one state
representation is a restricted instance of the other's state object, or
calling a restricted representation relation merely thematic similarity.

**Evidence.** In the singleton-action case with action feature \(1\), matching
future-test horizon and feature map, and population conditional operators,
the HSE-PSR conditional operator evaluated at \(1\) equals K1-A's conditional
kernel mean embedding. HSE-PSR additionally defines test-extension operators
and a Kernel Bayes' Rule state update, which K1-A does not. The K1-A marginal
state also fails recursive closure for unrestricted processes. Separately,
K1-B's mutual-information objective is algebraically identical to NPRD's
predictive-information-bottleneck objective up to a constant under the same
finite-block and Markov assumptions; this does not equate their full models.

**Control.** State the exact object being compared (representation, update,
readout, objective, or full algorithm), list the parameter and process
restrictions, and prove the mapping in the direction claimed. Prove a reverse
mapping only when claiming mutual equivalence. See
`PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md` and the K1 derivation.

### P74: treating a kernelized predictive distortion as a kernel sequence core

**Trap.** Replacing the predictive loss in a past-future compression objective
with a characteristic-kernel discrepancy and calling the resulting model a
new kernel-based sequence mechanism. A kernelized objective changes the
training geometry, but by itself it does not specify a kernel-dependent
inference-time state formation, transition, or readout.

**Evidence.** Predictive information bottleneck and recursive predictive
compression are established prior art (Still, 2014; Hahn and Futrell, 2019).
Recursive RKHS filtering is also established: Li and Principe's Functional
Bayesian Filter describes kernel-dependent recursive state estimation and
RKHS IIR/recurrent forms (arXiv:1911.10606). These are not asserted to be
complete KSKBL equivalents; they show that the broad objective and broad
kernel-recursion directions are already occupied. A characteristic scoring
rule has the same exact zero-risk conditional-law minimizer as any strictly
proper score, while its divergence can change approximate finite-capacity
tradeoffs. That observation does not provide a state update or establish a
new architecture.

**Control.** Treat a kernelized distortion as an objective-level variation
unless a separate derivation defines how the kernel changes the causal
inference operator. Compare any proposed recursive operator against RKHS
filters, predictive-state filters, and kernel conditional-embedding methods
at matched process assumptions and state resources. Do not infer originality
from a search that fails to find the same formula. No new K candidate is
admitted by this screen.

### P75: treating an SSM impulse-response matrix as an RKHS kernel

**Trap.** Assuming a matrix called an “SSM kernel” is automatically a
positive-definite kernel in the Mercer/RKHS sense. A causal SSM unrolls to a
lower-triangular operator `M_{t,s}` from input-time indices to output-time
indices. It need not be symmetric.

**Evidence.** The anonymous 2026 manuscript *On Structured State-Space
Duality* (marked under review at ICLR 2026 in its primary PDF) uses “SSM
kernel” for these input-output coefficients. With two scalar steps,
`A^2 = 1`, `b_1 = 1`, `c_1 = 0`, `b_2 = 0`, and `c_2 = 1`, its
coefficient matrix is `M = [[0, 0], [1, 0]]`. This matrix is
asymmetric, so it is not a real positive-definite Gram matrix. The object is
a causal impulse-response operator under the source's terminology. Liu et
al.'s K-prop (2026) use “temporal kernel” for a causal exponential filter
`g_tau(t) = Theta(t) exp(-t/tau) / tau`. If interpreted as `k(t, s) =
g_tau(t - s)`, then `k(0, 1) = 0` while `k(1, 0) > 0`; it also fails the
symmetry test. The paper studies online gradient propagation through this
filter, not an RKHS sequence kernel.

**Control.** Identify the function's domain and argument pair, prove
symmetry, and show that every finite Gram matrix is positive semidefinite
before describing it as an RKHS kernel. If it is an operator kernel,
Green's function, or impulse response, name that role precisely. See
`FOUNDATIONS.md`, `TEMPORAL_FILTER_KERNEL_SCREEN.md`, and the equation-level
audit in `SIMILARITY_AUDIT.md`.

### P76: deciding kernel-sequence equivalence from an abstract

**Trap.** Treating a paper's title or abstract as enough to decide that a
temporal-kernel forecasting method is either KSKBL-equivalent or clearly
unrelated. An abstract can establish the broad components while omitting
whether inference uses query-addressed retrieval, a causal finite state, or a
positive-definite kernel on a specified domain.

**Evidence.** Bai and Xue (2025) describe an attention-derived temporal
kernel, spectral and arc-cos kernel mappings, and Bayesian learning for time
series forecasting. The publisher preview accessible during this screen did
not expose the full equations or implementation. Those facts establish
adjacent prior art, but do not decide KSKBL's operational keylessness,
streaming-state, Mercer-kernel, or exact-equivalence questions.

**Control.** Record the accessible source portions and leave exact mechanism
classification unresolved until the equations can be inspected. Do not
convert an access limitation into evidence of novelty or equivalence. See
`PRIOR_ART.md` and the scoped review in `SIMILARITY_AUDIT.md`.

### P78: treating a right-inverse weight transport as exact function preservation

**Trap.** Assuming that mapping a filter vector through the right inverse of
one data-dependent kernel eigenmap and then into a newly updated eigenmap
preserves the predictor.

**Evidence.** In the authors' related 2025 arXiv v1 paper on spectral
eigenfunction kernel filtering, Algorithm 4 zero-pads the new dictionary
coordinate or estimates it from a nearest neighbor. With the linear kernel
$k(x,z)=xz$, changing the dictionary from $D_1=(1)$ to $D_2=(1,2)$ leaves the
one-dimensional eigenmap $\widetilde{\phi}(x)=x$, but zero-padding transfers
an old weight $w=1$ to $w'=1/5$, changing predictions from $x$ to $x/5$. The
nearest-neighbor option yields $3x/5$. This is a symbolic counterexample to
exact function preservation for the inspected 2025 version. The full
equations of the 2026 KAPS journal article were unavailable, so this finding
is not attributed to that version. See KAPS_TRANSFER_AUDIT.md.

**Control.** State which function a coefficient vector represents. Derive
the old and new feature maps and verify
$w'^\top\widetilde{\phi}_{\mathrm{new}}(x)
=w^\top\widetilde{\phi}_{\mathrm{old}}(x)$
on the declared domain before calling a transport exact. Label zero-padding
and nearest-neighbor completion as approximations unless an error guarantee
is proved.

### P79: preserving mathematical notation in generated research files

**Trap.** Writing LaTeX commands through a string layer that interprets
backslash escapes. Sequences such as \t, \b, or \f can become tab, backspace,
or form-feed characters, silently damaging equations while leaving ordinary
text readable.

**Evidence.** A review of KAPS_TRANSFER_AUDIT.md caught corrupted matrix,
transpose, and fraction commands in an earlier draft. The corrected note was
rewritten and its rendered source was inspected. Whitespace checks alone
cannot detect every such control character.

**Control.** Use a raw literal or correctly escaped string when generating
mathematical Markdown. After writing, inspect the full source and scan for
unexpected control characters; run a diff check and verify the displayed
equations before recording the derivation as reviewed.

### P80: treating random projection of signature features as an unoccupied mechanism

**Trap.** Proposing fixed-width random projections of ordered signature
features, their positive-semidefinite inner-product kernel, or a streaming
update as a new core contribution.

**Evidence.** Tóth, Oberhauser, and Szabó's RFSF-DP and RFSF-TRP
constructions (2025, arXiv:2311.12214v2, Eqs. 31 and 38) use independently
lifted Fourier increments and finite sequence features. DP keeps tensor state
whose dimension is exponential in truncation order; TRP projects each level
to fixed width. Both have linear-in-sequence-length construction cost for
fixed feature parameters and admit exact causal recurrences by partitioning
increasing-index sums at the newest increment. The independent NumPy
identities are recorded in RFSF_STREAMING_AUDIT.md. The paper evaluates an
SVM over fixed sequence features; it is not established as complete-model
equivalence to an autoregressive neural learner.

**Control.** Search signature-kernel approximation and random-feature
literature before proposing a sketch or recurrence. Compare feature equations,
state updates, and kernel properties. State whether the overlap is at the
feature, kernel, or complete-model level. Do not use the difference in
downstream learner alone to claim a distinct core; require a separately
specified task-level capability and a falsifiable comparison.

### P81: comparing feature vectors with inconsistent block order

**Trap.** Treating a coordinate-order mismatch between explicit feature
enumeration and a streaming recurrence as a mathematical failure, or allowing
a Gram-only check to hide an unintended permutation.

**Evidence.** The RFSF-DP diagnostic initially concatenated explicit features
sample-major but recurrence features degree-major, unlike the paper's
degree-major direct-sum definition. Coordinatewise comparison failed at the
first prefix even though the two layouts differed only by a block
permutation. Aligning the layouts gave a maximum recurrence difference of
\(8.882\times10^{-16}\) over 8 prefixes.

**Control.** Specify the direct-sum block order in the feature definition and
use the same order in the explicit oracle and recurrence. Check coordinatewise
identity as well as Gram properties; PSD or Gram equality alone can conceal a
permutation that breaks the declared API layout.

### P82: skipping style checks after extending a research diagnostic

**Trap.** Assuming a small mathematical diagnostic still follows project
style after adding a second feature path or generic comparison helper.

**Evidence.** Pylint caught an unused loop variable, excessive local-variable
counts in duplicated prefix checks, and assigned lambdas in the RFSF
diagnostic. The issues were fixed by removing the unused binding, sharing the
prefix-comparison helper, and using named nested functions. No lint rules
were disabled.

**Control.** Run the configured formatter and linter on research diagnostics
after structural edits, as for core code. Refactor shared validation logic
when complexity grows; do not suppress style findings to preserve a quick
prototype.

### P83: treating random Fourier witnesses as explicit kernel evaluation

**Trap.** Reporting the predictive-state estimator as if it evaluates a
Mercer kernel during its recurrent inference update merely because it uses
random Fourier features.

**Evidence.** Wieck-Sosa and Shalizi (2026, arXiv:2609.38524v4) use at least
\(2p+1\) random Fourier test functions to identify a predictive-state space
with intrinsic Hausdorff dimension \(p\) under stated geometric and analytic
assumptions. They explicitly distinguish these witness functions from the
usual use of random features to approximate a kernel. Their estimator uses
an RNN to predict the conditional witness expectations and an MDN for the
observation law; it does not evaluate the induced kernel at each recurrent
step. The \(2p+1\) witness-count result applies Amir et al.'s 2023 general
finite-witness theorem, so do not attribute that mathematical tool solely
to the sequence-model paper.

**Control.** State whether random features serve as kernel approximations,
state-identification probes, or model inputs. Separately derive any induced
positive-definite kernel and distinguish its mathematical interpretation
from explicit kernel evaluation in the implemented update.

### P84: overlooking an induced kernel and conjugate state closure

**Trap.** Dismissing a witness-feature predictor as having no kernel structure
because its authors do not present it as a kernel approximation, or missing
the exact state transition implied by an injective predictive embedding.

**Evidence.** For a finite feature map \(\varphi\),
\(k_\varphi(u,v)=\langle\varphi(u),\varphi(v)\rangle\) is positive
definite. The conditional mean \(Z(h)=\mathbb{E}[\varphi(U)\mid h]\)
induces the positive-definite history kernel
\(K(h,h')=\langle Z(h),Z(h')\rangle\). If \(\Phi:s\mapsto Z\) is
injective and \(s' = \tau(s,x)\), then
\(\widetilde{\tau}(z,x)=\Phi(\tau(\Phi^{-1}(z),x))\) is a well-defined
transition on the embedded image. In the cited estimator, this is an
algebraic consequence, not an implemented kernel update; the finite-rank
kernel is not generally characteristic outside the assumed state family.

**Control.** Audit both the source's stated algorithm and any equivalent
feature-map/kernel interpretation. Mark derived consequences as independent
inferences, scope injectivity to its assumptions, and distinguish an abstract
conjugate transition from a computable algorithm.

### P85: treating a global sequence-kernel generator as a causal state model

**Trap.** Equating linear-time sequence-level kernel generation or a
tensor-network contraction with a causal, fixed-state next-token operator.

**Evidence.** Spectral Mean Flows embeds the joint law of a fixed-length
sequence in a tensor-product RKHS and applies an MMD vector field to all
sequence coordinates. Its flow time is distinct from sequence position.
The HMM spectral tensor-network factorization makes the global embedding
tractable, but does not provide an observation-conditioned prefix update or
a fixed-size recurrent history state. The modeled joint law may imply
conditional distributions by disintegration under suitable assumptions; this
does not establish an online fixed-size state implementation or show that
such an implementation is impossible.

**Control.** Specify whether the kernel acts on a complete sequence or a
causal prefix, whether the output is unconditional generation or conditional
next-step prediction, and what state is retained between observed tokens.
Do not infer streaming from linear complexity in sequence length.

### P86: conflating a bounded kernel support buffer with a recurrent state

**Trap.** Treating memory-bounded online kernel selection as a new keyless
sequence-kernel state update, or treating its buffer budget as a byte-level
bound on sequence inference.

**Evidence.** Li and Liao (2025) represent each RKHS expert as a finite
expansion over buffered supervised examples. Their algorithm uses optimistic
mirror descent, expert aggregation, adaptive sampling, and buffer removal;
the regret results concern this online supervised setting. A sequence
context substitution would compare a current history against stored support
histories, and its storage and retrieval semantics need a separate audit.

**Control.** Separate training-example support memory from active-sequence
state, specify exactly what each support example retains, and count kernel
evaluation and storage in bytes for the target context length. Do not transfer
the paper's regret bounds to sequence-state learning without proving the
required reduction and preserving its loss, adversary, and budget assumptions.

### P87: treating a state-induced CDE kernel as a new sequence mechanism

**Trap.** Calling a keyless recurrent feature map a new KSKBL kernel merely
because its state inner product is positive definite, or treating the
signature expansion of a selective state-space model as an unoccupied
higher-order sequence interaction.

**Evidence.** Cirone et al. (NeurIPS 2024) represent input-controlled linear
recurrences as Linear CDEs, derive their gated-path signature expansion, and
prove target-wise random-reservoir approximation results with a trainable
linear readout. For any fixed state feature \(Z_t^X\), its inner product
induces a finite-rank PSD kernel on path-time inputs. Dense and diagonal CDE
closures and chained diagonal recovery are also characterized under stated
compactness and gate assumptions.

**Control.** Distinguish the paper's stated CDE/reservoir algorithm from the
induced-kernel interpretation. Check the compact path domain, gate channels,
hidden-width limit, and target-wise probability quantifiers before quoting
its expressivity theorem. Compare the exact update and signature terms with
RKM, signature-kernel, and recurrent-reservoir prior art; a PSD pullback alone
does not establish a distinct kernel-learning mechanism.

### P88: mistaking a state-induced Gram matrix for a kernel computation

**Trap.** For an arbitrary recurrent state map \(h(p)\), define
\(k(p,p')=\langle h(p),h(p')\rangle\), observe that its Gram matrix is
positive semidefinite, and infer that the recurrence is therefore a
kernel-based sequence mechanism.

**Evidence.** For any finite set of prefixes, the Gram matrix factors as
\(K=\Phi^\top\Phi\), so \(c^\top Kc=\|\Phi c\|_2^2\geq0\) and its rank is
at most the state dimension. This identity applies to every finite-state
feature map and adds no kernel computation to the recurrence. It is a valid
kernel interpretation, but it is not evidence that the kernel drives the
state update, readout, or learning rule. The Linear CDE screen gives a
relevant sequence-model example.

**Control.** Specify the sequence kernel and its domain before presenting a
state Gram as the core mechanism. Derive at least one operative state update
or prediction readout from that kernel or from a constrained feature map
defined as part of the model, and specify a consistent learning rule. Label
post-hoc state inner products as induced kernels and do not use them alone to
satisfy the project's kernel-core gate.

### P89: treating a kernel mean of recurrent states as an ordered sequence kernel

**Trap.** Applying a characteristic kernel to the empirical distribution of
recurrent hidden states and assuming the resulting mean embedding preserves
the order of the trajectory or defines a new causal sequence operator.

**Evidence.** Inui et al. (JSAI 2026) propose Kernel Occupation Readout for
oscillatory RNN sequence classification. Its feature is
\(T^{-1}\sum_t\phi(h_t)\), the kernel mean embedding of the empirical
occupation measure. Any permutation of the same hidden-state list gives the
same embedding, and the paper uses a linear classification readout rather
than a causal next-token update. The upstream RNN can still encode input
order; the collision concerns the readout of its hidden-state multiset.

**Control.** Distinguish the trajectory generator from the readout and the
full classifier from the KME operator. State whether the kernel acts on
individual hidden states, complete paths, or prefixes. Prove order behavior
for the exact representation and compare any streaming mean with recurrent
kernel and signature-feature prior art. Do not treat characteristicness on
state distributions as preservation of path order.

### P90: treating learned polynomial-kernel atoms as a new sequence mechanism

**Trap.** Taking the order-separated learned-center Volterra form
\(\sum_{r,i}\gamma_{r,i}(x^\top w_{r,i})^r\), substituting a hidden state
for \(x\), and claiming the resulting local operator is a new kernel
mechanism or sequence architecture.

**Evidence.** Yun, Krim, and Bao's kVNN (2026) uses the homogeneous
polynomial kernel \(K_r(x,x')=(x^\top x')^r\), learned centers, and
parallel order-specific branches to parameterize truncated Volterra
filters. Their finite-atomic theorem represents each finite-dimensional
truncated Volterra polynomial with finitely many such atoms. The paper's
image/video convolutional layers are not a causal next-token state update,
so this is direct component prior art, not complete-model equivalence.

**Control.** Compare the exact order-specific atom, center parameterization,
and output combination before using them. A new candidate must define a
causal prefix domain, a kernel-dependent state update or readout, and a
falsifiable sequence property beyond applying the same Volterra atoms to a
recurrent state. A learned center is not automatically a token key, but
Keyless compatibility does not establish originality. See
`KVNN_PRIOR_ART_SCREEN.md`.

### P91: treating EWS components as an unoccupied keyless kernel mechanism

**Trap.** Claiming novelty from combining a causal clock, a learned
matrix-exponential memory generator, ordered higher signature levels, a
finite tensor state, and associative chunk scans, or by describing the
resulting feature inner product as a new sequence kernel.

**Evidence.** Bloch et al.'s EWS (arXiv:2603.19198v3, 2026) defines a
learnable, causal, weighted signature state, proves its tensor-state CDE and
modified Chen identity, includes ordinary signature and EFM special cases,
and converts SSMs, Mamba channels, and Mamba-2 heads to depth-one EWS. At
finite truncation, its feature-map inner product is a PSD path kernel by the
standard Gram identity. The paper presents a feature layer and readout rather
than pairwise dual kernel regression, so this is mechanism-family overlap,
not complete-model equivalence to an unspecified KSKBL learner.

**Control.** Compare the exact generator, lift, clock, path update, truncation,
scan, and learning rule. Account for state width
\(\sum_{n=0}^{q}m^n\). A different parameterization or the post-hoc kernel
interpretation alone does not establish a distinct core. See
`EWS_PRIOR_ART_SCREEN.md`.

### P92: confusing a temporal Volterra response with a Mercer kernel

**Trap.** Calling any causal response (K(t,s)) a positive-definite
sequence kernel, or claiming that finite kernel modes make the full
Volterra-signature feature state finite dimensional.

**Evidence.** Hager et al.'s Volterra signature weights ordered path
increments by a temporal response and separately defines a positive-
semidefinite path kernel by taking inner products of the resulting features.
The response kernel need not be symmetric positive definite on time points.
Its exponential-kernel realization has a finite number of response modes,
but each mode carries tensor-algebra levels; only a fixed truncation gives a
finite-dimensional state, with exponential growth in truncation depth.

**Control.** State the domain and PSD condition for every kernel. Separate
the temporal response from the induced path kernel. Report both the number
of response modes and tensor truncation, and do not claim a bounded-width
full feature state from finite-mode dynamics. See
`VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.

### P93: conflating EWS and Volterra signatures beyond depth one

**Trap.** Treating global exponential weighting of each increment and local
next-vertex Volterra weighting as the same higher-order path feature.

**Evidence.** Bloch et al. show that the two constructions coincide at depth
one for a time clock and matching exponential kernel. At depth greater than
one, EWS weights an increment according to its distance from the terminal
time, while Volterra signature weights it according to the gap to the next
vertex. EWS is group-like; the Volterra signature generally is not.

**Control.** Compare the exact level-wise integrands and algebraic identities
before making an equivalence or novelty claim. Do not transfer the Chen,
shuffle, or group-like properties from one construction to the other. See
`EWS_PRIOR_ART_SCREEN.md` and
`VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.

### P94: treating kernel state-space modeling as an unoccupied category

**Trap.** Claiming novelty from the generic combination of a fixed causal
latent state, an RKHS observation map, online state-space estimation, or a
kernel comparing complete trajectories; or incorrectly treating every
kernel evaluation against a training sample as token-address retrieval.

**Evidence.** Siyahjani et al. (2014) and Motiian et al. (2017) define KSS
models with \(x_{t+1}=Ax_t+v_t\) and \(\phi(y_t)=Cx_t+w_t\), use kernel PCA
for the observation subspace, extend parity-space residual detection to the
RKHS setting, and compare KSS trajectories with a Binet–Cauchy construction.
Their recognition kernel is distinct from the per-observation Mercer kernel.
Their complete application system is not thereby equivalent to an
unspecified KSKBL learner.

**Control.** Compare state, feature map, fitting/update rule, kernel domain,
readout, and learning objective separately. Distinguish sequence-history
addresses from fixed support examples used to represent an RKHS subspace.
Do not claim “first keyless kernel sequence model”; state a narrower,
falsifiable distinction if one is supported. See
`KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`.

### P95: treating exact history realization as a new kernel learner

**Trap.** Claiming novelty for a finite linear history projection, its exact
closure recurrence, a minimum state augmentation, or a PSD inner product
formed from the resulting state; or describing an \(O(N)\) state update as
constant work independent of state width and numerically stable.

**Evidence.** Zhou, Gao, and Li (2026) give factorization and kernel-inclusion
conditions for exact closure of prescribed linear history analyses, a
finite-horizon minimum-augmentation result, and a stationary Meixner update
that uses \(O(N)\) arithmetic per input. The paper defines no Mercer kernel
or learning objective. Its one-state Meixner case is exponential smoothing,
equivalent to K0 under invertible scaling. Its scaled-coordinate condition
number is \(\sigma^{-(N-1)/2}\), and it proves no uniform floating-point
error bound.

**Control.** Apply the exact-closure condition before claiming a new linear
history recurrence. Separate state width from sequence length, report
conditioning, and check a kernel's role before calling the model
Kernel-Based. Do not claim a nonlinear realization result from this linear

theory. See `DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`.

### P96: equating sequence-kernel automata with causal state learners

**Trap.** Treating a weighted-automaton sequence kernel or an efficient
pairwise kernel evaluator as a new fixed-state, keyless next-observation
architecture.

**Evidence.** Bellaouar et al. (2017, 2021) report representing string
subsequence features with weighted automata and evaluating pairwise sequence
kernels through intersection automata. The publisher abstracts do not
establish a fixed-width causal state, streaming update, or next-observation
objective. The complete equations and positive-definiteness assumptions
were not available in this review.

**Control.** Compare the kernel domain, PSD proof, state growth, streaming
semantics, readout, and learning objective separately. Do not infer
constant-memory recurrence from an automaton representation. See
`WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`.

### P97: treating finite-feature append closure as a new sequence learner

**Trap.** Claiming originality or task sufficiency from a PSD finite-rank
prefix feature that admits an exact affine update when a symbol is appended.

**Evidence.** Dependency preservation among lifted features
`(phi(prefix), 1)` is exactly the well-definedness condition for a linear
append operator on their span. On a finite alphabet, the lifted transitions
are a weighted-automaton linear representation, a standard realization
family. A rank-two count feature is PSD and exactly append-updatable yet
cannot distinguish `AB` from `BA`, so it cannot solve a task requiring
different next symbols after those histories.

**Control.** Use the criterion only as a scoped affine-closure test. State
whether the kernel has finite rank, compare the transition realization with
weighted automata and Hankel methods, and separately prove order sensitivity,
task value, learning semantics, and a substantive distinction. Do not extend
the criterion to arbitrary RKHS kernels or nonlinear state maps. See
`KERNEL_FEATURE_CLOSURE_CONSTRAINT.md`.

### P98: overlooking kernel dynamical models as keyless sequence prior art

**Trap.** Claiming that a Mercer kernel used in a causal recurrent state is
new because the model has no Transformer Key projection or token-addressed
KV cache.

**Evidence.** Ralaivola and d'Alché-Buc (NIPS 2003) embed observations in an
RKHS, fit affine feature-space dynamics, and predict nonlinear time series
through a learned preimage regressor. The kernel materially defines the
causal state and prediction mechanism. Their finite-sample feature basis and
fixed-delay/vector domain are narrower than a general KSKBL architecture, so
the finding is family-level overlap rather than full-model equivalence.

**Control.** Compare the kernel domain, exact transition, state width versus
training-set size, preimage/readout, and learning objective. Do not make
“first keyless kernel-based sequence predictor” claims. See
`KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.

### P99: overlooking the 2003 kernel Kalman filter

**Trap.** Treating Mercer-feature state prediction followed by a
feature-space observation residual and gain correction as a new keyless
kernel sequence mechanism, or citing the 2019 Kernel Kalman Rule as the first
screened example of this pattern.

**Evidence.** Ralaivola and d'Alché-Buc (GRETSI 2003) lift hidden states and
observations into a Mercer feature space and apply Kalman prediction,
covariance propagation, and innovation correction there. They also give a
finite feature-span construction with kernel evaluations and Woodbury
reductions. Their task is latent-state filtering, smoothing, and parameter
identification; the paper does not define a general neural token predictor.

**Control.** Distinguish mechanism-component overlap from full-model
equivalence. Compare the objective, latent-state assumptions, feature basis,
state scaling, update, readout, and learning procedure. Do not treat a
changed kernel or a trainable implementation as a contribution by itself.
See `KERNEL_KALMAN_FILTER_2003_SCREEN.md` and the K11 record.

### P100: calling delay-window kernel forecasting a new sequence kernel

**Trap.** Claiming novelty for predicting a future observation from a finite
history vector with a positive-definite kernel, without separating a
fixed-window kernel regressor from a recursively learned sequence state.

**Evidence.** Gilani, Giannakis, and Harlim (Physica D, 2021) estimate
conditional future-observable maps from delay-embedded covariates using
Nyström projection or kernel smoothing. They analyze non-Markovian partially
observed dynamics and connect the estimator to delay-embedding and projected
Mori–Zwanzig theory. Their sample/eigenfunction representation and fixed
delay window differ from a learned recurrent prefix state, but the broad
kernel-forecasting idea is established.

**Control.** State the kernel domain, delay length, sample-basis storage,
inference cost, target objective, and whether the core carries an explicit
updated state. Do not call finite-window kernel regression a new recurrent
kernel architecture. See
`KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`.

### P101: overlooking streaming kernel analog forecasting

**Trap.** Claiming that finite-feature streaming kernel forecasting without
inference-time training-sample lookup is new.

**Evidence.** Giannakis et al. (2023) approximate a translation-invariant
kernel with random Fourier features, accumulate finite feature and
covariate-response covariance statistics, and form a low-rank predictor
\(\hat g(y)=W\varphi(y)\). With fixed random-feature and truncation
dimensions, forecast-time cost and model storage are independent of the
number of training samples. The prediction is made from a current
covariate/state and does not query stored training examples. The model is a
dynamical-system forecaster, not a learned recurrent token-prefix layer.

**Control.** Compare the kernel domain, sufficient statistics, approximation
rank, data-pass assumptions, lag buffer, forecast readout, and target task.
Do not claim novelty for random features, finite streaming covariance
updates, or sample-count-independent kernel forecasting by themselves. See
`STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`.

### P102: treating projected recurrent state as a new kernel mechanism

**Trap.** Claiming a new keyless sequence-kernel algorithm because a recurrent
matrix state is stored and updated in a fixed low-rank subspace.

**Evidence.** Wan, Zheng, and Chen's SPARE (arXiv:2611.07552v3, 2026)
calibrates low-rank subspaces from recurrent-state statistics, allocates rank
budgets, and executes compact recurrent reads and writes. Its Mamba-2
instantiation has no token-addressed key retrieval. Its Gated DeltaNet branch
uses query/key retrieval. The method is post-training state compression and
does not define a Mercer kernel on sequence histories or a kernel-based
learning objective.

**Control.** State what mathematical object the kernel evaluates, how it
changes the inference-time sequence operator, and how the learning rule
differs from post-training state PCA. Compare the state update, retained
subspace, resource budget, and task capability. Do not claim compact
fixed-subspace recurrent state compression by itself. See
`SPARE_PRIOR_ART_SCREEN.md`.

### P103: treating state-rank reduction as a new sequence kernel

**Trap.** Recasting recurrent-state pruning, subspace rotation, or rank
allocation as a kernel-based learning contribution without defining a kernel
on sequences and its role in the learned causal operator.

**Evidence.** Nazari and Rusch (ICML 2026) analyze state rank and prune
key/query channels; Sun et al. (2026) analyze rank dynamics and pruning;
GHOST uses empirical state activity and readout sensitivity for coordinate
pruning; BASS/SPAR use empirical write/read Gramians for balanced-subspace
reduction and layer-wise budgets; SinkState uses adaptive low-rank storage
for recurrent-state serving; Ezoe and Sato apply balanced truncation to
S4/DSS, and Schwerdtner et al. train SSMs with a Hankel singular-value
regularizer for compressibility; Gwak et al.'s LAST uses subsystem
\(\mathcal{H}_\infty\) gains for layer-adaptive state pruning. Sakamoto and
Sato (IEEE Control Systems Letters, 2025) also apply finite-time H2 model
reduction to diagonal SSM blocks in deep models. These works overlap with
state capacity, spectral shaping, and compression even though they are not
sequence-kernel learners.

**Control.** Define the kernel's domain, positive-definiteness conditions,
causal computation rule, and learning objective before naming any projected
state a kernel representation. Compare the update/readout and compression
budget with rank pruning, balanced truncation, Hankel-spectrum regularization,
SPARE, and online SVD. Do not claim novelty for low-rank state alone. See
RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.

### P104: conflating output-error bounds with minimax prediction guarantees

**Trap.** Calling a finite-horizon model-compression output-error upper bound a minimax prediction-risk theorem, or applying it to arbitrary sequence learners without checking its assumptions.

**Evidence.** Sakamoto and Sato's [arXiv:2510.14542v3](https://arxiv.org/abs/2510.14542) derives a bound for cascades of stable complex LQO blocks with residual connections and LayerNorm, using layerwise time-limited h^2 model-reduction errors and input, impulse-response, and Lipschitz factors. The authors state that the bound can be conservative. I checked the displayed recurrence unrolling for coefficient consistency, but did not fully audit the proof.

**Control.** State the model class, finite horizon, signal norms, and LayerNorm assumptions. Keep deterministic output-error bounds separate from minimax statistical risk and kernel properties. Do not claim a KSKBL result or reproduce the paper's reported compression performance without a separate derivation and experiment.

### P105: kernelizing predictive embeddings does not create a new update rule

**Trap.** Defining a characteristic feature map of conditional future laws,
then applying a Gaussian kernel to those features, and treating the result
as a new keyless sequence learner without deriving a distinct state update
or learning objective.

**Evidence.** RKHS kernel epsilon-machines represent predictive-equivalence
classes and model causal evolution over them. HSE-PSRs represent conditional
embeddings of future tests and provide prediction/update operations. Hamzi
and Hutter (2026, Eq. 16) also define the same weighted shared-prefix
indicator kernel used by K14, up to the empty-prefix term and extension to
infinite paths. The squared norm between two such embeddings is MMD squared
under their base sequence kernel, by the standard RKHS mean-embedding
identity. A Gaussian kernel on this embedding distance is a standard
positive-definite transform; it does not by itself change those state
semantics. For the cylinder embedding in K14, exact conditioning shifts every
length-n coordinate from the length-(n+1) coordinate, so the exact
representation is infinite. The even/odd parity construction shows that
truncation at any finite horizon is not closed under this update for
unrestricted processes.

**Control.** Separate (1) the predictive equivalence relation, (2) the
future-law feature map, (3) the causal update, (4) any radial kernel applied
to the feature, and (5) the fitted prediction rule. Compare each component
with prefix-tree kernels, kernel causal states, and HSE-PSRs. For a finite
approximation, state
the process class, memory and precision budget, and prove a closure or error
guarantee. Do not treat a PSD wrapper or a finite tensor shape as evidence of
a novel learner. See `candidates/K14/DERIVATION.md` and
`KERNEL_CAUSAL_STATE_SCREEN.md`.

### P106: treating a bounded support set as a recurrent sequence state

**Trap.** Substituting sequence prefixes for examples in a budgeted online
kernel classifier, then describing its support set as a fixed-size,
keyless recurrent memory.

**Evidence.** Projectron updates a kernel-expansion hypothesis by projecting
new RKHS sections onto the span of retained support examples. Ahpatron uses a
budgeted example set and projects removed-example contributions onto the
remaining support span. Their state is the online classifier function, and
predictions evaluate the current instance against stored support examples.
Replacing the instance with a causal prefix leaves a support-history retrieval
operator; it does not make that operator a recurrent state update. A support
count is also not a byte budget when each support item can contain a growing
history.

**Control.** Audit what is stored and what each prediction compares. Separate
support-vector compression from causal prefix-state compression. Require a
kernel on an explicit sequence domain that materially changes the recurrent
read or write operator without retrieving token-addressed or support-indexed
past contents. Compare against Projectron and Ahpatron when discussing
memory-bounded online kernel learning. See
`BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md`.

### P107: treating a temporal weighting profile as a Mercer kernel

**Trap.** Using the word “kernel” for an exponential lag weight as evidence
that a method already defines, or that a new candidate has defined, a
positive-definite kernel on sequence histories.

**Evidence.** Sutskever and Hinton's TKRNN uses exponential weights on all
past inputs and hidden activities and computes them with recursive leaky
traces. Its causal lag function is asymmetric when written as
\(K(t,s)=\mathbf{1}\{t>s\}\lambda^{t-s-1}\), so it is not itself a real
Mercer kernel. The TKRNN is prior art for the recurrent temporal filter and
fixed-state mechanism, while its “kernel” terminology refers to that filter.

**Control.** State the kernel's domain and prove symmetry and positive
semidefiniteness separately from any causal impulse response. Record TKRNN as
prior art for exponential temporal aggregation without equating it to a
Mercer sequence-kernel learner. See `TKRNN_PRIOR_ART_SCREEN.md` and
`TEMPORAL_FILTER_KERNEL_SCREEN.md`.

### P108: treating fixed-rank kernelized function memory as an unoccupied core

**Trap.** Claiming novelty from projecting a history into a finite function
space, smoothing its basis with a positive-semidefinite kernel, or reading
the resulting coefficients through a Gram-corrected map.

**Evidence.** HiPPO Functional Memory (Guo and Feng, arXiv:2611.28465,
2026) combines kernel-smoothed HiPPO-Legendre features, a regularized Gram
solve, fixed-rank retained coefficients, and coordinate reads. Its
functional-memory component is itself compatible with the operational
Keyless definition and is direct prior art for this kernel-dependent
history operator. The complete encoder also applies query-key self-attention
before the write. The paper does not specify an exact token-by-token
recurrence for its support-dependent coordinate normalization.

**Control.** Compare the actual kernel domain, feature and Gram equations,
history-state semantics, coordinate normalization, and read operator.
Distinguish the existing encode-then-query operator from any proposed
incremental state evolution. A state inner product is a valid
positive-semidefinite history kernel, but it is a standard feature-map
construction and is not automatically a novelty contribution. Removing the
published operator's attention block does not make that operator original.
See
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

### P109: claiming recursive kernelized HiPPO projections as a new mechanism

**Trap.** Treating recurrent updates for polynomial history projections,
kernel cross-covariances, or their Gram geometry as unoccupied because a
particular finite-rank functional-memory layer is specified in batch form.

**Evidence.** OHSVGP (Chen et al., NeurIPS 2025) treats time-varying HiPPO
projections as interdomain GP inducing variables. It derives an ODE and
discrete recurrence for kernel cross-covariances, plus a matrix evolution
for inducing covariance. Its practical covariance update uses recurrent
random Fourier features. The source reports empirical instability in a
vanilla direct covariance ODE implementation, explicitly finding it less
stable than the RFF approach; the authors attribute this to the Lyapunov
operator and resulting stiffness. This source-reported finding was not
reproduced in this repository.
The source's cross-covariance equation also uses indexed-row notation with
left matrix multiplication, which is dimensionally ambiguous under the
standard row-vector convention.

**Control.** Compare the basis evolution, kernel domain, cross-covariance
and Gram updates, state semantics, probabilistic objective, and numerical
conditions. Distinguish a GP inducing-variable posterior from deterministic
neural values and a token-prediction loss. Do not claim novelty from a
generic online version of HiPPO kernel functionals. See
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

### P110: copying a recurrence without checking tensor orientation

**Trap.** Transcribing an equation into project notes or code without
checking whether the stated row or column shape agrees with the matrix
multiplications.

**Evidence.** OHSVGP's Eq. 4 and its discretization index the cross-covariance
as row \([K_{fu}]_{n,:}\), while displaying left multiplication by the
HiPPO matrix and an additive HiPPO input vector. Under conventional
dimensions, this is naturally read as evolution of the transposed
cross-covariance column. The source's notation is ambiguous unless its
vector orientation is specified.

**Control.** Write every state shape before implementing a recurrence. For
this comparison, define \(q_n=([K_{fu}]_{n,:})^\top\in\mathbb R^M\) and
state the column-vector evolution explicitly. Preserve the source formula
and the project's interpretation as separate records; do not silently
repair or propagate an ambiguous equation. See
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

### P111: dismissing broad prior art because it uses a different model class

**Trap.** Treating an online probabilistic Gaussian process as irrelevant to
keyless sequence-kernel learning solely because KSKBL targets a neural
architecture.

**Evidence.** OHSVGP's time-series setting uses causal HiPPO-induced kernel
statistics, online variational learning, and does not retrieve token-indexed
historical contents through query-address matching. Under the repository's
operational tests, it occupies the broad keyless sequence-kernel-learning
category even though it is not the target deterministic neural architecture.

**Control.** Separate broad category overlap from complete-model equivalence
and from the project's neural model-class objective. A model-class
distinction can limit scope, but it does not erase shared core computation
or justify a broad first-of-category claim. See the equation-level OHSVGP
classification in `HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

### P112: trusting a variational transport formula without deriving it

**Trap.** Treating a pseudocode equation for transporting a Gaussian
posterior between inducing-variable bases as correct without checking its
conditional mean and covariance.

**Evidence.** OHSVGP defines the transported posterior through
\(\widetilde q(u_1)=\int p(u_1\mid u_2)q(u_2)\,du_2\). For joint Gaussian
blocks \(K_{ij}\) with nonsingular \(K_{22}\), Gaussian conditioning
requires \(\widetilde m=K_{12}K_{22}^{-1}m_2\) and
\(\widetilde S=K_{11}-K_{12}K_{22}^{-1}K_{21}
+K_{12}K_{22}^{-1}S_2K_{22}^{-1}K_{21}\). The inspected arXiv v4
Appendix E, Algorithm 2, omits inverse factors in the printed transport
formulas.

**Control.** Record the main-text distribution definition, state shapes,
assumptions, independent derivation, and printed pseudocode separately.
Treat this as an apparent equation-level inconsistency, not proof that the
entire method or released implementation is invalid. Do not copy the
printed transport into a candidate unless the discrepancy is resolved. See
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

### P113: treating a feature coordinate count as a minimal state dimension

**Trap.** Calling the raw number of coordinates in a finite-horizon
predictive-law feature a lower bound on state dimension, or applying a
universal law-simplex bound to a restricted process family.

**Evidence.** For all probability laws over q-symbol words of length m, the
law space is the simplex \(\Delta_{q^m-1}\). A continuous exact encoder must
be injective, so invariance of domain requires at least \(q^m-1\) real
coordinates. In K14, the shorter cylinder-probability blocks are marginals
of the length-m law and are linearly dependent; the raw count
\(\sum_{n=1}^m q^n\) is not the minimal affine dimension. This lower bound
does not cover approximate prediction, a restricted reachable law family,
or recursive update closure. It uses the same standard dimension argument
already documented for fixed-state characteristicness and in Alvarez
(2026, Lemma 11).

**Control.** State the represented law class, horizon, encoder continuity,
exactness requirement, and state-coordinate convention. Distinguish the
dimension of a chosen feature array from a lower bound on all continuous
representations. Do not present this theorem application as an algorithmic
contribution. See `candidates/K14/DERIVATION.md`.

### P114: treating kernel truncation error as prediction error

**Trap.** Inferring that a close approximation to a predictive-state kernel
also gives a close next-token predictor or a recursively closed finite state.

**Evidence.** K14's discounted cylinder-feature tail yields the uniform
pairwise bound \(0\leq K_{\gamma,m}-K_\gamma\leq\gamma2^{1-m}\). This controls
the scalar kernel value only. It does not bound conditional log loss,
estimation error, or state-update error; the parity witness still shows that
finite-horizon cylinder probabilities are not closed under conditioning for
unrestricted processes.

**Control.** Name the approximated quantity and prove any transfer to the
prediction objective separately. Check closure after each observation and
state the allowed process family. See `candidates/K14/DERIVATION.md`.

### P115: calling fixed-state kernel ridge memory Keyless because it has no KV cache

**Trap.** Treating a recurrent coefficient/covariance state as Keyless merely
because the implementation does not retain a separate key-value entry for
each past token.

**Evidence.** KRA (Chen et al., 2026) maintains a fixed coefficient matrix and
covariance and reads through the primal equation \(o_t=\Theta_t^\top b_t\).
It does not store a token-indexed key table in that recurrent state. Its exact
dual prediction is nevertheless a query-to-key kernel-ridge read: the current
query cross-covariance over historical keys weights the past values through
the key Gram solve. Under the repository's full function-level rule, this
remains query-addressed retrieval even though the implementation need not
materialize the Gram matrix.

**Control.** Inspect both the recurrent primal update and the dual read
equation. Distinguish absence of explicit token-indexed storage from absence
of a query-addressed function. Determine whether a current query is compared
with features attached to past observations, including through an exact
implicit kernel expansion. Do not equate fixed persistent memory with the
project's Keyless property. See `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

### P116: calling a generic associative filter scan a new sequence mechanism

**Trap.** Treating a Riccati block map, an affine map composition, or a
parallel prefix scan as an unoccupied sequence-learning mechanism.

**Evidence.** Särkkä and García-Fernández (2019 preprint; 2021 journal paper)
derive associative operators for Bayesian filtering and smoothing and show
how prefix scans compute them. KRA cites this framework for its Riccati-map
composition. A model-specific derivation may still merit separate analysis,
but associativity or scan execution alone is not a novelty distinction.

**Control.** Separate the represented sequence function from the scan used to
evaluate it. Compare any specialized block statistics, state equations,
adjoints, and objective against the established filtering operator. See
`KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

### P117: omitting the assumptions behind a fixed-design Gaussian identity

**Trap.** Applying Gaussian conditioning with unspecified observation noise,
or attributing a fixed-design auxiliary model's conditional law to the actual
data distribution of a network whose features and values share inputs.

**Evidence.** The KRA dual-read check requires Gaussian unit-variance noise
independent of its OU latent process, fixed design features and clocks, and
the initial regression state \(\Theta_0=0\), \(P_0=\lambda^{-1}I\).
It proves the algebraic identity for that stated construction; it does not
establish a Gaussian conditional model for the neural network's input data,
or the same dual expression for arbitrary incoming states.

**Control.** State the joint distribution, independence, design conditioning,
initialization and scope whenever using a probabilistic derivation to check a
deterministic recurrence. Separate the core state from any convolution or
other auxiliary state. See `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

### P118: treating weighted Fourier moments as a new kernel filter

**Trap.** Adding positive kernel weights to a truncated moment filter and
claiming that the kernel changes the causal operator, or assuming finite
moment truncation remains closed under Bayesian conditioning.

**Evidence.** K15's positive weights are removable by invertible coordinate
scaling. Its likelihood couples moment \(k\) to \(k\pm2\); two permitted
priors with the same retained moments yield different updated moments.
Fourier-based circular filtering with a positivity-preserving density
representation has established prior art in Pfaff et al. (2015). The kernel
mean vector is a diagonal invertible rescaling of the retained raw moments;
this proves coordinate conjugacy only when an update exists on those moments.

**Control.** Compare state and update after undoing coordinate changes,
construct explicit equal-state histories or priors, and distinguish a general
prior-class counterexample from reachable states of one fixed process. The
NumPy witness checks the displayed prior-class example but does not establish
reachable-history nonclosure for one fixed initial law. See
`candidates/K15/DERIVATION.md` and
`research/diagnostics/circular_moment_witness.py`.

### P119: extending an arbitrary-prior counterexample to a fixed process

**Trap.** Inferring from two distinct allowed priors that two reachable
histories of one fixed data-generating process necessarily produce the same
finite state and different futures.

**Evidence.** K15's Fourier-moment collision quantifies over the unrestricted
prior class. In the restricted \(\omega=0\), uniform-initial-phase model,
reachable posteriors instead depend on the observed symbol counts. The
counterexample does not establish a collision within that family.

**Control.** State the quantifiers and process class. For a fixed-process
claim, construct actual histories from the same initial law. Record the
uniform-prior count filter as a restricted exact control, including its
growing bit cost; do not present it as a kernel mechanism. The isolated
quadrature script checks 511 short histories but does not replace the proof.
See `candidates/K15/DERIVATION.md`.

### P120: extending a linear-moment closure obstruction to every finite filter

**Trap.** Treating failure of finite-dimensional linear unnormalized-moment
closure for an unrestricted prior class as proof that no exact
finite-dimensional Bayesian filter or sequence model can exist.

**Evidence.** The likelihood-power argument requires a nonempty compact
metrizable latent domain, a continuous likelihood with infinite image, all
prior measures, and a finite linear test-function span containing the
constant. Connectedness and nonconstancy are sufficient for infinite image,
but are not necessary. A finite-image likelihood has an exact partition-mass
update, so it is a genuine boundary case rather than a counterexample to the
stated infinite-image result. For
unnormalized moments it excludes fixed linear updates; for normalized
moments a separate proof excludes even arbitrary deterministic update
functions on that same finite moment vector. Neither result covers a general
nonlinear state encoder or restricted reachable families. K15's fixed
uniform-prior process has an exact count statistic, and classical filtering
literature includes an early discrete-time exponential-family
characterization (Sawitzki, 1981) and constructive results for selected
filter-conjugate families (Runggaldier and Spizzichino, 2001). The Sawitzki
full text was unavailable, and the 2001 full text was inspected only through
a non-publisher mirror; do not infer equation-level equivalence from these
sources without checking the full primary texts.

**Control.** List the state map, prior class, update class, normalization,
likelihood, latent transition, and reachable family before stating a closure
result. Prove an impossibility only for those quantifiers; distinguish a
standard operator-invariance argument from a new theorem or algorithm. Check
finite-dimensional-filter prior art, including Sawitzki (1981), Ferrante
and Runggaldier (1990), and Runggaldier and Spizzichino (2001), and disclose
access limits. See
`FINITE_FEATURE_BAYES_CLOSURE.md` and `candidates/K15/DERIVATION.md`.

### P121: treating finite-sample sufficiency as Bayesian moment closure

**Trap.** Treating the Fisher–Darmois–Koopman–Pitman results for fixed-size
IID samples as the same theorem as exact Bayesian closure of finite prior
moments, or claiming that the latter is new without checking the former.

**Evidence.** Barndorff-Nielsen and Pedersen (1968) study a continuous
low-dimensional sufficient statistic of an IID sample and derive
exponential-family restrictions under regularity conditions. The closure
constraint in `FINITE_FEATURE_BAYES_CLOSURE.md` instead quantifies over all
prior measures and asks whether likelihood multiplication admits a
deterministic update of a finite vector of prior expectations. These results
share a broad finite-dimensional-reduction theme but have different state
objects, assumptions, and quantifiers. The publisher PDF is scanned; the
theorem scope was checked from an OCR-indexed reproduction, so the access
route is not a primary machine-readable text.
The Bernoulli latent-parameter example in `FINITE_FEATURE_BAYES_CLOSURE.md`
shows the distinction concretely: a finite sample sufficient statistic does
not make an arbitrary prior's finite moment vector closed under Bayes' rule.

**Control.** Compare the statistic, probability family, sample model,
regularity assumptions, and quantifiers before marking two finite-state
results equivalent. Record OCR access limitations and avoid treating either
adjacency or difference as a novelty proof. See `PRIOR_ART.md` and
`FINITE_FEATURE_BAYES_CLOSURE.md`.

### P122: treating degenerate or quotient states as full filters

**Trap.** Applying the normalized-moment obstruction to the constant-only
state, or treating finite likelihood-profile masses as a representation of
the full latent posterior.

**Evidence.** The state `span{1}` always updates to itself and stores no
prior information. For a finite observation alphabet with finitely many
joint likelihood profiles, profile-cell masses update exactly, but they
recover an expected latent target only when that target is constant within
each cell. The multi-likelihood result in
`FINITE_FEATURE_BAYES_CLOSURE.md` therefore excludes the trivial state and
states precisely which quotient statistics are retained.

**Control.** Separate exact state-update closure from predictive sufficiency
for a stated target. Exclude vacuous constant states from informativeness
claims, and verify that every requested readout is constant on likelihood
profile cells before using profile masses. The result is a scoped corollary
and is not an algorithm or novelty claim.

### P123: relabeling a moment or polynomial-chaos filter as a kernel sequence learner

**Trap.** Treating orthogonalization, quadrature, or a polynomial-kernel Gram
matrix as a new causal sequence mechanism when the state remains a truncated
moment/PCE representation.

**Evidence.** Zhao and Sarmavuori recursively represent filtering laws by
moments, construct quadrature from moment matrices, propagate through a
transition, and reweight nodes by the observation likelihood. Bordenkircher
and Niu recursively propagate PCE coefficients using Galerkin projection and
project an innovation update onto the same basis. Rosić et al. give an
algebraic Bayesian update for PCE representations. A finite-degree
polynomial-kernel mean spans polynomial moments, so an invertible basis
change alone does not add a new state or update. A complete KSKBL model was
not specified; full-model equivalence is therefore not claimed.

**Control.** Define the kernel domain and feature map, show where the kernel
changes the inference-time causal update, derive its state and resource
semantics, and compare the full equations against moment filtering, PCE
filtering, and related kernel filters before registering a candidate. Record
full-text access limits. See `MOMENT_FILTER_PRIOR_ART_SCREEN.md`.

### P124: treating canonicalization or a state pullback kernel as a new core

**Trap.** Proposing the quotient of histories by future-output
indistinguishability, or the pullback kernel of an existing recurrent state,
as a new KSKBL mechanism without auditing canonical realization theory.

**Evidence.** Grigoryeva and Ortega (2021) construct canonical causal states
from continuation-equivalence classes under input forgetting, reduce existing
systems by reachable-state restriction and indistinguishability quotients,
and define `K(u, v) = <H^F(u), H^F(v)>` for a supplied state functional. The
kernel's RKHS recovers the reachable-state span and supports representer-form
readout estimation. The general quotient may be infinite dimensional; the
readout expansion is indexed by training examples. No complete KSKBL model
was compared, so this records mechanism-family overlap rather than full-model
equivalence.

**Control.** State the exact continuation equivalence, input-forgetting
assumptions, quotient transition, readout, and dimension. Separate a
state-induced readout kernel from a kernel that determines the inference-time
causal update. Compare against canonicalization and report training-support
storage and streaming cost before registering a candidate. See
`CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

### P125: treating contraction regularization as a new memory mechanism

**Trap.** Combining kernel regression, a recurrent finite-lag state, and
stability or contraction constraints, then treating the combination as a
distinct KSKBL core without checking kernel-based stable system
identification and causal operator learning.

**Evidence.** Scandella, Bin, and Parisini learn finite-lag nonlinear kernel
predictors and constrain kernel viability and RKHS norm to establish BIBS,
ISS, and incremental stability properties. Van Waarde and Sepulchre use
operator-valued RKHSs to identify causal, nonexpansive operators satisfying
incremental dissipativity constraints. Separately, for a bounded state set
of diameter \(R\), uniform same-input contraction factor \(q<1\), and
state-Lipschitz readout constant \(L\), a one-token distinction has output
influence at most \(LRq^k\) after \(k\) common tokens. Thus strict uniform
contraction conflicts with a fixed positive recall margin over unbounded
delays under these assumptions. This elementary bound is not a new theorem
and does not equate BIBS stability with contraction.

**Control.** Compare the full predictor, state, kernel, and stability
equations against stable kernel identification and operator-learning work.
Specify boundedness, contraction, readout regularity, task horizon, and
required recall margin. Do not claim long-delay retention from stability
alone or call a generic stability constraint a new sequence mechanism. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

### P126: treating a kernel on past histories as a new sequence mechanism

**Trap.** Defining a positive-definite kernel over entire past sequences and
learning a kernel readout from history to current output, then treating
“kernel-based keyless sequence learning” as an original core.

**Evidence.** Huo, Chaffey, and Sepulchre already learn a causal memory
functional on a fading-memory-weighted Hilbert space of past inputs. Their
kernel is defined on history pairs; regularized least squares yields a
representer expansion over training histories; Lipschitz regularization can
enforce incremental small gain. This is direct prior art for kernel-based
sequence-history learning without token-addressed key/value retrieval.
Boyd and Chua already show finite-window nonlinear moving-average
approximations for discrete-time fading-memory operators. The reviewed
kernel-history model does not provide a fixed-size recurrent state or
support-independent streaming cost, but that resource difference alone is
not an originality proof.

**Control.** Compare history domain, fading norm, kernel, readout, training
support, and per-token inference against the Huo et al. functional model.
Then distinguish any proposed recurrent update with an equation-level
result under explicit state and compute budgets. Screen it against reservoir
kernels, Volterra and signature methods, recurrent kernel models, and
finite-window approximation results before registering a candidate. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

### P127: relabeling an input-conditioned sequence-kernel recurrence

**Trap.** Defining a paired-history scalar kernel update with a current-
input source term and a current-input retention coefficient, then calling
that recurrence a new causal kernel mechanism.

**Evidence.** Wang (2026) derives
\(\kappa_t=b(u_t,v_t)+a(u_t,v_t)\kappa_{t-1}\) for a specified quantum
reservoir in a large-dimension, fixed-history-length limit. The coefficient
functions are positive-semidefinite kernels, and the resulting sequence
kernel is evaluated recursively in \(O(L)\) operations per history pair.
The reported finite-dimensional RMS approximation is \(O(D^{-1})\) at fixed
length, with length-dependent constants. The supplementary material also
gives a finite-dimensional physical state update and linear readout, so the
paper does have a support-independent finite-reservoir predictor after
fitting. Its generic explicit Haar feature map grows as \(3^L-1\), which is
not a bounded-width state for unbounded sequence lengths. The finite
quantum-reservoir model is not thereby equivalent to an unspecified
trainable classical KSKBL core.

**Control.** Derive the candidate's paired-history Gram function and
compare its recurrence, coefficient kernels, initial condition, and special
cases against Wang (2026), recurrent kernel machines, and reservoir kernels.
Also compare finite-state and primal-feature realizations, counting state
width in sequence length. State which quantum-model assumptions are removed
and prove the resulting kernel remains positive semidefinite. Do not treat a
change of notation or a parameter substitution as a new mechanism. See
STABLE_KERNEL_SEQUENCE_SCREEN.md and P189.

### P128: overlooking kernel gamma filters and cross-scale kernels

**Trap.** Calling a fixed multiscale causal state with a nonlinear kernel
readout or learned cross-scale kernel interactions a new KSKBL mechanism.

**Evidence.** Camps-Valls et al. (2009) combine a recursive `P`-tap
gamma-filter with an SVM kernel readout over filtered histories. Their
composite kernels include sums, tensor products, and cross-information terms
between filter scales. Tuia et al. (2011) define a gamma-filter in an RKHS
and give recursive per-tap Gram kernels. Van Vaerenbergh et al. (2017)
correct a missing summation in the earlier Gram formula and adaptively
combine the resulting kernels in batch and online learning. The exact
equations added in Tuia et al.'s 2014 journal follow-up remain unreviewed.
These sources establish mechanism-family prior art, not complete-model
equivalence to KSKBL or an automatically Keyless readout.

**Control.** Compare the exact state recursion, filter order, kernel,
cross-scale terms, support-vector/readout cost, and learning objective.
Separate RKHS filtering state from support-dependent kernel readout; audit
the latter against the project's operational Keyless criterion. Obtain the
full 2014 journal equations before classifying journal-specific additions.
See `KERNEL_GAMMA_FILTER_SCREEN.md`.

### P129: conflating recursive RKHS kernels with temporal kernel updates

**Trap.** Inferring that every work titled “recursive kernels” defines an
online sequence kernel, or treating recursive interpolation-kernel
construction as an established recurrent state update.

**Evidence.** Mouattamid and Schaback (2009) recursively construct
reproducing kernels for nested native-space subspaces used in interpolation.
The recursion is over point sets and orthogonal residual subspaces, not over
time-indexed sequence histories. By contrast, the screened sequence-kernel
and RKHS-filter papers define time-dependent input or state recursions.

**Control.** Identify the recursion's domain and index before comparing
equations: time step, sequence pair, training example, or interpolation
subspace. Do not use a title match as evidence of algorithmic equivalence.
See `KERNEL_GAMMA_FILTER_SCREEN.md`.

### P130: trusting an uncorrected recursive Gram equation

**Trap.** Treating a published recursive kernel equation as correct without
checking it against the underlying state recurrence and its boundary
conditions.

**Evidence.** Tuia et al. (2011) define an RKHS gamma-filter and derive
per-tap Gram kernels. Van Vaerenbergh et al. (2017, Eq. 6 and footnote)
state that Tuia et al.'s 2014 journal Eq. (13) omitted the sum over
`j = 2, ..., n - 1`. The 2017 paper's bibliography reference [13] is that
2014 journal article. An independent expansion of the state recurrence
produces the corrected two-sided boundary sums.

**Control.** Unroll the state, derive the Gram expression with explicit
initial conditions and empty-sum conventions, and verify the paper's formula
against that derivation before implementing or comparing it. Preserve
published errata and corrections in the provenance record. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

### P131: mistaking finite filter depth for a fixed numeric state budget

**Trap.** Inferring that a finite number of recursive taps implies a
fixed-size numeric memory or a support-independent sequence predictor.

**Evidence.** In Tuia et al.'s 2011 representer formulation, each tap can be
an infinite-dimensional feature vector and the readout uses kernels against
training samples. Van Vaerenbergh et al.'s 2017 online KLMS variants use a
kernel dictionary unless a separate budget or sparsification rule is
imposed. These prediction functions compare current states with stored
examples; a non-addressing state update does not establish a Keyless
readout. The 2014 journal abstract claims dot-product recursion without a
training dataset, but the model's complete memory and readout are unresolved.

**Control.** Report tap count, feature-space dimension, stored representers or
dictionary size, and per-token kernel evaluation cost separately. Compare
this with any fixed-dimensional recurrent state under matched memory and
compute budgets, and audit the readout's query-conditioned access to stored
examples against the repository's operational Keyless criterion. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

### P132: assuming arbitrary learned kernel weights preserve positive definiteness

**Trap.** Treating any learned linear combination of valid kernels as one
valid positive-definite kernel.

**Evidence.** The per-tap RKHS Gram matrices are positive semidefinite by
construction. A weighted sum preserves this property when its weights are
nonnegative. The 2017 batch stacking procedure learns prediction-combination
weights by least squares and discusses a simplex constraint as an optional
restriction; unconstrained predictor weights alone do not prove that the
combined predictor is represented by a Mercer kernel.

**Control.** Distinguish a weighted ensemble of kernel predictors from a
composite kernel. For a composite kernel, prove positive semidefiniteness
under the actual coefficient constraints or inspect the resulting Gram
matrix on the relevant domain. See `KERNEL_GAMMA_FILTER_SCREEN.md`.

### P133: assigning a cited equation correction to the wrong paper

**Trap.** Reading a numbered citation in a footnote as though it identifies
the immediately preceding conference precursor, without resolving that
number in the citing paper's bibliography.

**Evidence.** Van Vaerenbergh et al. (2017) state that the equation missing a
summation is Eq. (13) in reference [13]. The 2017 bibliography maps [13] to
Tuia et al.'s 2014 *IEEE Transactions on Neural Networks and Learning
Systems* paper. Tuia et al.'s 2011 ICASSP paper is a separate conference
precursor. A prior draft of this audit incorrectly attributed the correction
to the 2011 paper. The 2011 Eq. (9) instead writes both cross-boundary terms
under a common `m - 1` upper limit. By Gram symmetry, take `m >= n`; zero
prehistory then makes the second term vanish for `j >= n`, so its effective
limit is `n - 1`. This matches the two explicit limits in the 2017 formula.
The compact notation is not the correction cited by the 2017 footnote.

**Control.** Resolve each numbered citation against the source bibliography
before recording an erratum. Preserve the exact title, year, venue, and
equation number; distinguish a conference precursor from a journal follow-up.
See `KERNEL_GAMMA_FILTER_SCREEN.md`.

### P134: treating finite-rank prefix closure as a new sequence mechanism

**Trap.** Claiming novelty from an exact finite-dimensional affine update of
prefix features over a finite alphabet, or from the fact that the resulting
state induces a positive-semidefinite Gram function.

**Evidence.** After augmenting an affine state by a constant coordinate, any
linear scalar readout factors its Hankel matrix through that state. The
Carlyle–Paz/Fliess theorem characterizes finite-rank scalar string functions
as weighted-automaton realizations and identifies Hankel rank with minimal
state dimension. A state-induced Gram kernel is not necessarily used by the
computation or learning objective.

**Control.** State the token set, output function, transition class, and
readout. Compare its exact Hankel rank and update with linear realizations.
For an arbitrary token set, the residual-function argument is algebraic and
does not guarantee regularity or efficient parameterization of the
token-indexed transitions. Separately prove that a specified
positive-definite kernel materially participates in the causal computation
and learning rule. Do not extend the result to nonlinear updates or readouts.
See FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

### P135: treating continuous tokens as an escape from linear realization theory

**Trap.** Claiming novelty for a fixed-width affine state only because its
token-conditioned transition matrices are indexed by continuous-valued
inputs rather than a finite alphabet.

**Evidence.** For any token set, finite-dimensional prefix residuals are
closed under prepending each token and therefore induce a linear transition
operator per token. An affine state with a linear scalar readout has Hankel
rank at most its width plus one. Petreczky, Tóth, and Mercère (2017) provide
direct realization theory for LPV systems with affine static dependence on
continuous scheduling variables, under stated system assumptions.

**Control.** Compare token-conditioned linear updates with the arbitrary-set
residual realization, and compare affine scheduling models with LPV prior art.
State separately whether token-to-matrix maps are continuous, measurable,
learned, and efficiently parameterized. The algebraic result does not cover
nonlinear state transitions or nonlinear readouts. See
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

### P136: conflating training-time kernel identification with an inference kernel

**Trap.** Treating a kernel Gram matrix used to identify a recurrent or
state-space model as proof that the deployed sequence operator is
Kernel-Based under the project's definition.

**Evidence.** Verdult and Verhaegen (2005) use an \(N\times N\) Gram matrix
and regularized least squares to recover state trajectories and affine-
scheduled LPV/bilinear model matrices from data. Once identified, the
inference equations are the LPV state-space recurrence; the screened paper
does not specify a history kernel that participates in its inference update
or readout.

**Control.** Trace the kernel through the full training and inference
computation graphs. State its domain, positive-definiteness conditions,
retained memory, and inference-time role separately from any kernel used only
to estimate parameters. See KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

### P137: treating a “state kernel” as a Mercer kernel

**Trap.** Counting a sequence model as Kernel-Based because a paper calls its
state transition a “kernel,” without checking whether that object is a
positive-definite function on pairs of inputs, histories, or states.

**Evidence.** Yau et al. (ICLR 2026, Definition 2.1) define a *state kernel*
as a map `U: M × A → M` with an identity element. It updates a state from
the previous state and current token. The definition does not impose
symmetry or positive semidefiniteness on finite Gram matrices. The paper's
PSM aggregation operator is also a state-composition function, not a Mercer
kernel merely by its name.

**Control.** Ask whether the proposed kernel is a symmetric pairwise
function and verify its finite-Gram positive semidefiniteness, or give its
actual non-Mercer mathematical role. Then show how that kernel participates
in the inference-time sequence operator or learning rule. Preserve the
paper's own “state kernel” terminology when describing its contribution;
do not conflate it with RKHS kernel methods. See `PREFIX_SCAN_SCREEN.md`.

### P138: claiming kernelized latent transitions without state-space comparison

**Trap.** Claiming novelty for an online causal transition because it
evaluates a Mercer kernel on the current state, or claiming fixed-size
memory because the support dictionary is sparsified.

**Evidence.** Tobar et al. (2015) parameterize the latent transition with a
Gaussian-kernel expansion over state support points and recursively update
the mixing-weight posterior. Their online algorithm adds a new support point
when the estimated state is outside the current dictionary, increasing the
dictionary dimension. The method uses particle filtering and
pseudo-marginal MCMC.

**Control.** Compare the complete transition and learning equations against
Tobar et al.'s kernel state-space model. Distinguish basis centers from
token-indexed history, and prove any claimed uniform memory bound rather
than inferring one from sparsification. State a concrete task or property
beyond kernelized transition regression. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md`.

### P139: applying a worst-case TV packing bound directly to log loss

**Trap.** Treating a log-loss guarantee as a total-variation guarantee without
converting units, identifying the shared decoder law, or distinguishing a
worst-case guarantee over histories from an average over histories.

**Evidence.** For a finite fixed-horizon block law `P` and decoder law `Q`,
expected log-loss excess over the entropy baseline is `D_KL(P || Q)`. Pinsker's
inequality gives `TV(P, Q) <= sqrt(D_KL(P || Q) / 2)`. When two histories share
one decoder state and each has excess at most epsilon nats, the triangle
inequality yields pairwise TV distance at most `sqrt(2 epsilon)`. This does
not apply to a history-averaged loss without further assumptions and does not
cover recursive generation.

**Control.** State the finite-block alphabet, logarithm base, per-history or
average risk, and shared decoder. Apply Pinsker before using a packing bound;
state that the result is a standard corollary, not a new algorithm or
novelty claim. See `candidates/K2/RESOURCE_BOUND.md`.

### P140: treating a fixed-width hidden vector as fixed total kernel memory

**Trap.** Claiming constant-memory streaming because the visible recurrent
vector has fixed width while the kernel support dictionary, expansion
coefficients, or propagated sensitivities grow with the number of samples.

**Evidence.** In Zhu's KRS/KRTRL, the numeric hidden state has width n_s, but
W_H = Ψ_i C_i uses i past state-input supports and C_i ∈ R^(i × n_s). The
sensitivity matrices also have a support-indexed dimension. The dissertation
reports per-step complexity O(n_s n_y i + n_s^2 i), assuming a diagonal
intermediate matrix. Fixed hidden width therefore does not bound total learner
memory or support-dependent work.

KRTRL maintains n_s sensitivity matrices, each with n_s rows and i columns,
for n_s^2 i sensitivity scalars at sample i.

**Control.** Report numeric state, kernel supports, coefficients, gradient
sensitivities, and frozen-model support storage separately. Derive streaming
cost in terms of both time and support count. Do not infer a constant-space
algorithm from one fixed-width tensor. See
research/KERNEL_RTRL_PRIOR_ART_SCREEN.md.

### P141: treating an eligibility filter named kernel as a Mercer sequence kernel

**Trap.** Classifying a model as Kernel-Based because its training rule calls a
lag-weight sequence a temporal kernel, without checking whether it is a
positive-definite pairwise function or affects inference.

**Evidence.** KeRNL uses K(τ, γ) = exp(−γτ) to filter a recurrent eligibility
trace and approximate the RTRL influence tensor. The displayed K takes a lag and
a scale parameter; it is not defined as a symmetric pairwise function on
sequence histories and has no Gram PSD condition. Its role is in training, while
the forward RNN remains unchanged. A natural one-sided causal two-time matrix is
nonsymmetric.

**Control.** Identify the kernel's domain and distinguish a lag filter from a
pairwise Mercer kernel. Check symmetry and finite-Gram positive
semidefiniteness, then trace the object through the inference graph. If it only
filters a learning signal, record it as a training mechanism rather than a
kernel-based sequence core. See KERNL_PRIOR_ART_SCREEN.md.

### P142: equating per-slot orthogonality with globally nonredundant memory

**Trap.** Treating a projected update for each memory slot as proof that the
new information is orthogonal to every existing slot or that cross-slot
interference is eliminated.

**Evidence.** In Lattice's Orthogonal State Recurrence, the per-slot projector
is $P_i=I-s_i s_i^\top/\|s_i\|^2$, so $s_i^\top P_i h=0$. For a different
slot $s_j$, however,
$s_j^\top P_i h=s_j^\top h-(s_j^\top s_i)(s_i^\top h)/\|s_i\|^2$,
which need not be zero. The equation guarantees a tangent update relative to
one column, not projection away from the full memory span. Lattice also uses
key codes and query/retrieval reads, and does not provide a Mercer sequence
kernel inference operator under the KSKBL definition.

**Control.** State the subspace relative to which orthogonality is proved.
Check cross-slot inner products and whether retraction preserves the desired
property. Compare the full write and read equations against Lattice before
proposing orthogonalized memory updates as a contribution. See
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md`.

### P143: equating a bounded attention cache with Keyless recurrent memory

**Trap.** Treating a provable finite cache window or bounded attention evidence
as proof that a model no longer retrieves token-indexed history or has a
query-free fixed recurrent state.

**Evidence.** Dynamical Kernel Attention (Racioppo, arXiv:2610.24026v2) derives
query/key attention from a stationary SDE and proves that, for a stable
isotropic head, bounded values, and at most one key per integer lag, evicting
keys beyond lag T changes the update by at most
`B * theta * (3 + theta) * exp(-mu * T)`. Its algorithm still projects Q/K/V
and reads past values with query-to-key scores. The theorem bounds approximation
error for a truncated attention read; it does not remove that read or create a
recursive state summary. The score is not proved to be a PSD Mercer kernel on
sequence histories.

**Control.** Audit the read and write graph after eviction. Report the retained
window, error assumptions, and whether token-address retrieval remains. Keep
cache-window guarantees separate from recurrent-state complexity and the
project's Keyless criterion. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md`.

### P144: treating a recurrent matrix named “kernel” as a Mercer kernel

**Trap.** Counting a source's use of “recurrent kernel” as evidence that it
uses a positive-definite kernel function on sequences or histories.

**Evidence.** Yotov's 2026 Algebraically Periodic RNN Cell calls its recurrent
matrix W a kernel and constrains W^k = I; AP-Q parameterizes a conjugacy
family Q P Q^T. These are operator identities. The paper does not define a
symmetric function on a declared sequence domain with positive-semidefinite
finite Gram matrices. Its fixed-state recurrence is operationally Keyless,
but that does not meet KSKBL's independent Kernel-Based requirement.

**Control.** Record the mathematical type and domain of every object called a
kernel. Check symmetry and finite-Gram PSD, then trace whether that object
changes inference-time state formation, transition, or readout. Compare
finite-order operators and orthogonal conjugacies with AP-D/AP-Q. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md`.

### P145: conflating a PSD kernel with nonnegative attention weights

**Trap.** Assuming that positive-semidefinite kernel scores are pointwise
nonnegative, or that applying softplus before a normalization preserves
positive feature coordinates afterward.

**Evidence.** In the 2026 constant-memory linear-attention paper, the stated
map is LayerNorm(softplus(Wx)). Under standard centered LayerNorm, take
two-dimensional pre-softplus inputs (0, 1) and (1, 0), with W = I.
Softplus produces unequal positive coordinates; LayerNorm produces opposite
vectors (-a, a) and (a, -a), for some a > 0. Their inner product is
`-2a^2 < 0`, although the kernel induced by the feature map remains PSD. The
paper clamps the normalization sum against epsilon, which avoids division by
a nonpositive scalar but does not recover a normalized positive-weight
average for such cases. The same paper's recurrent state read unrolls to
query-to-key retrieval, so constant state size alone does not pass the
project's Keyless criterion.

**Control.** Check the final feature map after every centering, affine
normalization, and projection. Prove pointwise nonnegativity separately from
Gram PSD and from denominator positivity. Expand recurrent state reads before
classifying them as Keyless. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md`.

### P146: confusing an iterated dynamical map with sequence memory

**Trap.** Treating repeated application of a one-step forecast map as proof
that the model learns a compressed state for arbitrary input histories.

**Evidence.** Mandal and Gottwald (2025) fit a map from a complete physical
state \(u_n\) to \(u_{n+1}\) with a fixed tanh feature map and a ridge
readout. Autonomous forecasting repeatedly feeds the predicted physical
state into that map. Under their Markov-state setup, the current physical
state is the modeled process input; the equations do not update a separate
history state from arbitrary tokens. Their stated extensions for partial
observations use delay embeddings or data assimilation.

**Control.** Define whether the model input is a complete Markov state or a
general observation stream. Write the state transition explicitly and test
whether distinct histories with the same current observation require distinct
predictive states. Do not call an iterated one-step map a learned memory
architecture without that distinction. This does not disqualify it as a
forecaster when the complete physical state is Markov sufficient. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md`.

### P147: confusing an NTK training limit with a kernel-based sequence operator

**Trap.** Treating a neural tangent kernel that governs parameter-training
limits as evidence that the model's inference-time sequence state is
kernel-based, or treating the word “kernel” as proof of a Mercer kernel on
token histories.

**Evidence.** Lam, Sirignano, and Spiliopoulos (arXiv:2308.14555v4) derive an
NTK bilinear form in an infinite-width training-limit ODE for a recurrent
network trained on ergodic data. Their forward hidden state still uses a
learned recurrent transition. The NTK enters the limiting evolution of an
output functional during training; it does not replace that inference-time
transition. Their \(\mathcal{K}_{\lambda}\) is a positive-semidefinite
bilinear form on the declared test-function domain under the paper's
nonnegative second-moment assumption, so it must not be dismissed as a
non-kernel. Its domain and role are distinct from a sequence-history kernel
that determines a KSKBL inference operator.

**Control.** For every kernel claim, state the domain, symmetry/PSD
conditions, and whether the object affects training, inference-time state
formation, transition, or readout. Do not infer KSKBL equivalence from shared
kernel terminology or shared NTK components. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md`.

### P148: treating tensor-power recurrence as a sequence kernel or bounded-domain instability result

**Trap.** Treating a tensor-valued recurrent transition as a Mercer kernel,
or reading a global non-Lipschitz theorem as proof that every bounded-input
trajectory diverges.

**Evidence.** Qiu et al. (AISTATS 2021) define
\(h_t=G\cdot(x_t,h_{t-1})^{\otimes p}\). The tensor \(G\) parameterizes a
polynomial transition. For \(p=2\), K3's pair-state update and K13's
order-two-signature update are restricted quadratic recurrences after
constant augmentation. The paper does not define \(G\) as a positive-definite
kernel on histories. Its Theorem 3 assumes \(p>1\) and a nonzero state-only
tensor block, then proves an unbounded Jacobian over the full state/input
domain. That result rules out a global contraction constant; by itself it
does not show divergence on bounded domains or trajectories.

**Control.** Separate the state-transition map from any kernel function.
When comparing high-order recurrences, state the coefficient constraints,
state dimension, and parameter count. Keep global Lipschitz claims separate
from bounded-domain stability and trajectory behavior. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md`.

### P149: applying data processing without conditioning on a query key

**Trap.** Claiming that a bounded recurrent state must contain all information
needed by a query-dependent decoder using the unconditional inequality
`I(value; state) >= I(value; decoded answer)`. If the decoder also receives a
key or other task variable, that inequality does not follow unless the key is
included in the Markov chain or conditioned on.

**Evidence.** Zhou's withdrawn v1, *The Impossibility Triangle of Long-Context
Modeling* (arXiv:2605.05066v1), uses this step in Equation 11. Its official v2
withdrawal notice cites the omitted query key and an insufficient positivity
condition in the bound. Conditioning on the complete value-independent task
randomness `U` gives the valid route
`I(V_i; decoded_i | U) <= I(V_i; state | U)`, followed by conditional Fano
and the finite-state entropy bound. The resulting exact constant is
`log2(A) - h2(epsilon) - epsilon*log2(A - 1)` for alphabet size `A`.

**Control.** Write the decoder's full input before applying data processing.
Condition on query keys and other value-independent side information, verify
the conditional independence assumptions, and use a Fano constant that is
positive over the stated error range. Do not cite the withdrawn theorem as
valid. See `LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md`.

### P150: confusing a mode approximation theorem with a K9 learning guarantee

**Trap.** Saying that no state-versus-error theorem exists for K9's power-law
filter, or conversely transferring a target-specific forecast-risk theorem to
K9's learned token model without matching the index convention, prediction
loss, input process, and state class.

**Evidence.** Song (2026, arXiv:2610.08816v2, Theorem 1) proves matching
root-exponential excess forecast-risk bounds for a power-law predictive
memory under a stable regular-spectrum stationary scalar forecasting model.
For K9's zero-based lag `w_l = (1 + l)^(-alpha)`, the one-step forecast
coefficient is `a_j = w_(j - 1) = j^(-alpha)`. The theorem covers this aligned
target for `alpha > 1` within its finite-context linear-state class, whose
diagonal subclass consists of exponential modes. It does not give a uniform
coefficient-error guarantee, an arbitrary-sequence bound, or a result for
K9's learned feature map and cross-entropy objective. K9 also has no selected
bank or theorem instantiation.

**Control.** Align zero-based lags to the source's prediction index before
comparing formulas. Name the loss, process spectrum, finite-context/state
class, and exponent range. Separate an existence or minimax theorem for a
target family from an implemented bank, a learned model, and a new research
contribution. Inspect the primary source and state what was not reproduced.
See `candidates/K9/DERIVATION.md`, `PRIOR_ART.md`, and `SIMILARITY_AUDIT.md`.

### P151: accepting an exponential-sum theorem without checking its integral

**Trap.** Treating a stated SOE approximation theorem as a validated
guarantee without checking the exact target indexing, change-of-variable
Jacobian, truncation quantifiers, and coefficient normalization. The presence
of a plausible asymptotic mode bank does not repair a false finite-horizon
error claim.

**Evidence.** In Mlaiki's VORT v1 (arXiv:2605.08966v1), the displayed GL
Laplace density includes an extra `exp(-lambda)`, so its integral represents
`w_(j + 1)` rather than the defined `w_j`. For the paper's stated
`lambda_min = epsilon / (2 T)`, `alpha = 1/2`, `T = 2`, and
`epsilon = 0.01`, a direct lower bound on the omitted `j = 0` mass is
approximately `0.0317`, larger than both `epsilon / 4 = 0.0025` and
`epsilon = 0.01`. After the log substitution, transformed Gauss–Legendre
weights also require a Jacobian factor `xi_s`; the printed coefficient does
not show it. Proposition 4.2 defines a weighted sum `R` and later multiplies
it by `C_f^2`, although the weights are already included in `R`.

**Control.** Re-derive the integral from the exact coefficient sequence,
track index origins and Jacobians through every substitution, and test
endpoint cases such as lag zero before accepting a uniform error claim.
Separate a mechanism's prior-art status from the validity of a particular
paper's proof. Record any issue as version-scoped and avoid claiming that a
corrected theorem is impossible. See `VORT_PRIOR_ART_AUDIT.md`.

### P152: trusting singular Galerkin operators and unchecked discretizations

**Trap.** Accepting a finite Galerkin matrix, triangularity, or quadrature
result when the displayed operator has a non-integrable endpoint singularity
and the proof silently treats it as degree-preserving.

**Evidence.** In FRACTAL arXiv v1, main-text Eq. (8) omits the fractional
rational term that Appendix F Eq. (47) includes. If Eq. (47) is used with the
stated weight \(w(\eta)=(1-\eta)^{-\alpha}\), its added term has integrand
proportional near \(\eta=1\) to
\((1-\eta)^{-1-\alpha}P_n(1)P_k(1)\), whose positive integral diverges for
every \(\alpha>0\). Eq. (48) does not define a finite-part pairing or
subtraction rule. The rational factor also does not map degree-\(n\)
polynomials to degree-\(n\) polynomials, so the stated lower-triangularity
argument does not follow. These findings are scoped to the inspected v1
equations and do not establish that a corrected regularized operator is
impossible.

The same version also defines Eq. (11) as \(\dot{x}=-Ax+Bu\), but the main-
text discretization paragraph prints \(\bar B=A^{-1}(e^{-\Delta A}-I)B\).
Direct integration of the stated ODE gives \(A^{-1}(I-e^{-\Delta A})B\).
Appendix H Eq. (59) uses the latter sign, so the two source sections disagree.
The implementation was not inspected, and no claim is made about which form
was used in reported experiments. The standard-library diagnostic
`research/diagnostics/verify_fractal_v1_equations.py` evaluates the exact
truncated n = k = 0 singular term; for alpha = 0.5 it grows from 17.27 at
cutoff 1e-2 to 1997.17 at cutoff 1e-6. It also gives opposite-sign ZOH
coefficients for the main-text and integrated forms. This confirms the
finite-cutoff arithmetic, not the authors' intended regularization or code.

**Control.** Derive the weak formulation including moving-boundary terms
before forming matrix entries. For every basis pair, check endpoint
integrability and specify any principal value, finite part, or cancellation
within the definition of the bilinear form. Derive each discretization input
coefficient from the continuous-time integral and cross-check the appendix
and implementation. Do not infer coefficient signs from pointwise positivity
or degree structure from a rational operator. Keep prior-art relevance
separate from a source's proof validity. See
`FRACTAL_PRIOR_ART_AUDIT.md`.

### P153: treating a kernel-smoothed renewal hazard as a new sequence core

**Trap.** A scalar elapsed-time state and Mercer kernel can make a simple
event predictor look like a new Keyless Sequence Kernel mechanism.

**Evidence.** For a binary renewal process, the elapsed age and conditional
interarrival hazard are standard; the Bernoulli next-event likelihood
factorizes into the ordinary renewal-duration likelihood. Kernel-smoothed
renewal hazard estimation and kernel-weighted event/at-risk hazard estimators
are prior art. The kernel is operative in the prediction readout, but it does
not create a distinct age transition or estimator. A direct kernel predictor
also stores and scans training supports.

**Control.** Identify the process class and derive its minimal sufficient
state before adding a kernel. Compare the resulting objective and estimator
to kernel survival and renewal estimation. Distinguish a kernel used in a
prediction readout from a post-hoc state kernel, then check whether that
readout is itself new. Count model support storage as well as recurrent-state
size, and count age-counter bits if maximum gaps are unbounded. See
`candidates/K16/DERIVATION.md`.

### P154: treating one-pass hazard estimation as fixed-state sequence learning

**Trap.** Conflating a survival-analysis sample stream with the token history
of an autoregressive sequence model, or assuming that an estimator that reads
each sample once has memory independent of sample count.

**Evidence.** Recursive kernel hazard estimators predate K16. More recent
conditional-hazard work uses one-pass averages and may retain a growing
number of scalar summaries; the kernel estimate on a continuum cannot in
general be stored as a finite list of fixed-grid averages. These results
establish statistical online estimation, not a fixed-size neural state over
arbitrary token histories. They also block novelty claims based only on
making K16's hazard estimate recursive.

**Control.** State what the index represents: independent survival samples
or causally dependent sequence tokens. Give total deployed memory as a
function of both sample count and sequence length. Separate readout
estimation from the recurrent history state, and compare the estimator
equations before asserting overlap or novelty. See
`K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`.

### P155: overgeneralizing an infinite kernel feature rank result

**Trap.** Inferring that an infinite-rank kernel rules out every finite
nonlinear recurrent state, or treating the rank theorem as an originality
result for a sequence learner.

**Evidence.** Strict positive definiteness of the Gaussian kernel on every
finite set of distinct integer ages implies that its feature-space rank over
the unbounded age domain is infinite. This rules out only an exact
finite-dimensional dot-product feature map for that specified kernel and
domain. It does not rule out nonlinear finite-state predictors, approximate
features, restricted age sets, or other kernels. On a capped age domain, the
exact kernel-smoothed ratio is computable from per-age event/exposure counts.
Those counts are ordinary sufficient statistics, not a new sequence
mechanism.

**Control.** State the representation class and domain in every capacity or
impossibility claim. Separate kernel feature dimension from recurrent state
dimension and predictive equivalence. On finite domains, check for direct
histogram or sufficient-statistic realizations before arguing that a feature
factorization is computationally necessary. See
`K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`.

### P156: treating a fixed number of counters as constant-bit memory

**Trap.** Reporting a bounded-age histogram as constant memory merely
because it uses a fixed number of counter slots.

**Evidence.** With `A_max` age bins and `n` observations, each exact
event or exposure count can grow to `n`. The table therefore has
`2(A_max+1)` scalar counters but requires
`O(A_max log(n+1))` bits. Calling it `O(A_max)` memory is valid only
in a word-RAM model where each counter fits in one machine word; this is not
constant-bit storage as the sample count grows.

**Control.** State whether complexity counts scalar slots, machine words,
bytes, or bits. Give the word-width assumption and maximum count. Include
numeric precision in exact-arithmetic cost claims. See
`K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md` and the K16 derivation.

### P157: treating associative function composition as compact scan closure

**Trap.** Assuming that because chunk transition functions compose
associatively, they can be represented by fixed-size summaries and evaluated
by an exact prefix scan.

**Evidence.** Function composition is associative, but exact scan summaries
also need a compact representation closed under composition and an action
that reproduces each chunk map. In the scalar recurrent-kernel transition
`T_x(c) = x + c^2`, the composed map after `n` tokens is a polynomial of
degree `2^n`. This excludes a polynomial summary with a fixed maximum degree
for that family; it does not exclude non-polynomial encodings, other fixed
dimensional summaries, restricted inputs, or approximate scans. EWS and
Volterra signatures have established associative composition identities and
must be screened before any scan/kernel combination claim. See
`ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md`.

**Control.** State the exact transition semantics and summary representation.
Prove closure and the summary action, count summary precision and bit cost,
and compare with established composition laws including EWS and Volterra
signatures. Keep representation-specific lower bounds separate from general
parallelization impossibility claims. Compare iterative parallel solvers
such as DEER and ParaRNN separately; they parallelize a whole-sequence solve
and do not require a compact summary of the original nonlinear transition.
See `NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md`.

### P158: inferring sequential training from failure of an associative scan

**Trap.** Concluding that a nonlinear recurrent model must be trained
sequentially because its token transitions do not have a compact associative
summary.

**Evidence.** DEER and ParaRNN cast a nonlinear recurrence as a whole-sequence
system and parallelize Newton corrections through structured linear solves.
Their costs depend on iteration count, Jacobian structure, state width,
memory, and numerical stability. PR-LSTM instead defines a balanced-tree
nonlinear composition, which changes the computation's parenthesization.
These methods establish parallelization routes, not a Mercer sequence kernel
or a KSKBL core. The PR-LSTM screen in this record inspected only its abstract.

**Control.** Distinguish exact associative summaries, iterative
parallel-in-time solvers, and tree-defined model semantics. Compare the
training operator, convergence or approximation guarantee, compute and
memory, and inference-time update separately. Do not use scan closure as a
general lower bound. See
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md`.

### P159: treating an induced RKHS view as a new kernel algorithm

**Trap.** Claiming a new kernel-based sequence mechanism solely because a
recurrent predictor can be represented as a linear functional in a sequence
RKHS.

**Evidence.** Fermanian et al. show that, under stated smoothness and
summability assumptions, a broad class of RNN outputs is approximated by a
linear functional of a time-augmented path signature, with an
`O(1/T)` discretization term. The induced signature kernel is an established
positive-definite path kernel. The result characterizes the function class;
it does not define a bounded-memory online kernel-state update. See
`RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md`.

**Control.** State whether the kernel is operational in the causal state
update, retention law, or inference read, or whether it only supplies an
RKHS representation. Compare operative signature-state computations with
signature kernels, recurrent kernel machines, and recurrent signature
features. Do not infer algorithmic novelty from a post hoc kernel view.

### P160: using a tautological PSD kernel to satisfy the Kernel-Based gate

**Trap.** Defining \(k(u,v)=f(u)f(v)\) after a recurrent predictor \(f\) is
already specified, then treating PSD as evidence that the predictor is a new
kernel algorithm.

**Evidence.** For any finite prefixes \(u_i\) and coefficients \(a_i\),
\(\sum_{i,j}a_i a_j f(u_i)f(u_j)=(\sum_i a_i f(u_i))^2\ge0\). Thus every
scalar predictor induces a rank-at-most-one PSD kernel. Every finite
recurrent state also induces a PSD inner-product kernel. Neither fact implies
that the model computes with that kernel. See
`KERNEL_OPERATIONALITY_GATE.md`.

**Control.** Follow the authoritative admission contract in `FOUNDATIONS.md`.
Define a non-circular sequence kernel or feature operator as part of the
candidate and show where it enters the causal update or inference-time read.
Prove its kernel properties on the stated domain, test its effect on
reachable states, and audit for hidden query-to-past-item retrieval. Treat
this as an admission gate, not an originality result.

### P161: reopening affine prefix-feature closure as a new kernel mechanism

**Trap.** Proposing a finite-dimensional prefix feature map with an affine
per-token append rule and a linear readout as a new KSKBL mechanism, then
using its induced Gram kernel or fixed-size recurrence as the novelty claim.

**Evidence.** After adding a constant coordinate, the affine append rule is a
finite linear realization over the token alphabet. For a scalar prefix
function, the Hankel rank characterizes the minimum realization dimension
under the stated realization assumptions. The repository already derives
the finite-feature closure condition and records this weighted-automaton
reduction in `KERNEL_FEATURE_CLOSURE_CONSTRAINT.md` and
`FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md`. The induced state Gram kernel is
not, by itself, a distinct kernel-learning mechanism.

**Control.** Do not register this direction under a new candidate number.
Compare any proposed finite-feature append law against weighted automata and
Hankel-rank realization before further work. Treat nonlinear updates,
nonlinear readouts, approximate realization, and infinite-rank features as
separate problems with their own assumptions and prior-art screens; this
boundary does not rule them out or establish their novelty.

### P162: mistaking an invertible kernel feature change for a new recurrence

**Trap.** Wrapping a known recurrent state in an injective kernel feature map,
rewriting its transition and readout in those coordinates, and claiming a
new sequence function because the feature Gram matrix is PSD or affects the
computed coordinates.

**Evidence.** On the reachable state set, an injective map \(\phi\) gives
the transformed transition \(F_\phi(z,x)=\phi(F(\phi^{-1}(z),x))\) and
readout \(G_\phi(z)=G(\phi^{-1}(z))\). Induction gives exactly the same
output for every finite input sequence. For a non-injective map, exact
quotienting requires equal readouts and equal successor feature states for
all states in each fiber. This is a standard conjugacy argument, not a new
KSKBL theorem. See `STATE_FEATURE_CONJUGACY_BOUNDARY.md`.

**Control.** Derive the full feature-coordinate transition and readout, test
injectivity or the quotient conditions on reachable states, and compare the
resulting function, learning rule, and computational costs with the source
system. A distinct efficiency or learning contribution requires separate
evidence; PSD and operational dependence alone are insufficient.

### P163: treating sparse online kernel-operator learning as fixed-size sequence memory

**Trap.** Equating a sparse online RKHS operator estimate on streaming
trajectory data with a fixed-size recurrent state for arbitrary token
sequences.

**Evidence.** Hou et al. learn a Koopman/conditional-mean-embedding operator
from consecutive pairs of a Markov physical state. Their iterate is a double
support expansion over retained input/next-state features. Sparsification
projects the new estimate onto the old dictionary and adds a new pair when
the projection error exceeds a threshold. The dictionary has no fixed
maximum size, and its inputs are assumed to be Markov states rather than
unrestricted token histories. Kernel evaluation is query-to-support in this
state domain. This is direct prior art for sparse online kernel-operator
learning, not a complete KSKBL architecture. See
`KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md`.

**Control.** Compare the modeled state semantics, exact operator expansion,
support-addressing behavior, objective, sparsification rule, and memory
guarantee. Separate an adaptive support dictionary from a fixed recurrent
state bound. Do not claim exact equivalence to a general neural sequence
architecture from this source alone; do not claim novelty for online
kernelized operator learning or thresholded support pruning alone.

### P164: claiming finite-window shift-append as a new sequence mechanism

**Trap.** Defining the state as an explicit history window, shifting already
observed slices, and learning only the newly exposed slice, then claiming
that this update pattern is a new KSKBL mechanism.

**Evidence.** HS-FNO defines a delay-PDE history state and the update
`S(h_0, ..., h_M) = (h_1, ..., h_M, Phi(h))`; its predictor learns the new
slice while exact shift-append transports the known history. This is direct
prior art for the finite-window transport pattern. HS-FNO does not specify a
Mercer kernel on sequence prefixes or a fixed-size state for arbitrary
token histories. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md`.

**Control.** Treat explicit history storage and deterministic shift-append
as established components. If a proposal claims a different KSKBL core,
specify and prove its operative PSD sequence kernel, fixed-state resource
bound, learning objective, and falsifiable capability. Do not infer a
full-model latency improvement from the reduced number of predicted
coordinates alone, and do not claim novelty by replacing the HS-FNO
predictor with a kernel regressor.

### P165: transferring state-migration bounds to fixed-model sequence learning

**Trap.** Applying a lower bound for storing information before an unknown
recurrent-model replacement to the state size or predictive ability of a
fixed KSKBL model, or treating real-valued coordinate counts as bits or
runtime.

**Evidence.** Qureshi studies order-k local recovery of what a later affine
transition replacement would compute on the already processed history. The
minimum continuous auxiliary dimension depends on the reachable coefficient
lift beyond the anchor state. The sharp scalar-input result assumes a
controllable d-state model and real-valued input; the paper explicitly says
its topological argument does not automatically apply to finite-alphabet
tokens. Its separate bit bound assumes a normalized finite query set, exact
old state, and fixed-horizon tolerance. This is adjacent theory, not a
KSKBL sequence-learning result. See
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md`.

**Control.** Before using any memory theorem, align the task, query timing,
input domain, continuity assumptions, precision model, and state supplied to
the decoder. Do not claim this source proves a lower bound for ordinary
fixed-model causal prediction, Mercer sequence kernels, or KSKBL resource
usage.

### P166: treating query-addressed fixed-matrix recall as keyless kernel evidence

**Trap.** Using a successful fixed-size associative-recall experiment to
claim that a Keyless sequence kernel has been demonstrated, or using a
worst-case finite-state packing bound to claim that every fixed-size model
must fail on empirical recall tasks.

**Evidence.** Larson's DeltaNet variant updates a matrix using key and value
vectors and reads it with the current query vector. Its restricted 32-binding
task reports high episode accuracy, but the read is query-addressed and the
paper defines no Mercer sequence kernel. Its 32 KiB figure counts two
recurrent matrices while excluding fixed token-specific bias tables, model
weights, convolution history, and temporary activations. The reported result
is an average empirical result for one task and distribution; it does not
refute a worst-case packing proposition with different quantifiers. See
FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md.

**Control.** Audit how information is written and read, whether a PSD sequence
kernel is operative, the full inference-memory accounting, the task and loss,
and the theorem's quantifiers before comparing results. Do not infer keyless
kernel capability from key-addressed recall, and do not generalize a
worst-case impossibility result to every restricted empirical task.

### P167: treating search-indexed excerpts as a verified full-text audit

**Trap.** Treating search-engine excerpts or a corrupted public preview as if
the complete primary source, equations, and proofs had been inspected.

**Evidence.** A targeted search located Bellaouar's 2018 doctoral thesis on
weighted-automata sequence kernels and exposed excerpts about its GASWA
construction. The thesis is deposited under HAL identifier tel-01832502,
but the document endpoint returned an access denial in the available reader.
The public Academia copy's extracted text contains extensive placeholder
passages. These excerpts identify relevant source material but do not verify
the full equations or proofs. See
WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md.

**Control.** Record the exact accessible source and inspection scope.
Separate indexed excerpts from directly inspected full text. Do not upgrade
a mechanism-family screen to an equation-level equivalence finding until the
definitions and proofs are accessible and checked.

### P168: conflating sequence-path composition with endpoint-only process composition

**Trap.** Calling a recurrent sequence model non-functorial by comparing
multiple updates along an observed input path with a single update that sees
only the final observation, without first defining those computations as
representations of the same process morphism.

**Evidence.** Hu's Proc-to-Spec paper defines graph-state updates
z_(t+1) = F(Phi(G_(t+1)), z_t) and makes this comparison in its
non-functoriality argument. For any deterministic observation transition
T_x, the free observation-word category has the representation
T_(x_1...x_n) = T_(x_n) composed with ... composed with T_(x_1);
the empty word maps to identity and concatenation maps to composition.
This is a standard monoid-action construction. The paper explicitly chooses
a state-pair category in which the direct endpoint arrow stands for the
composite path; its theorem diagnoses failure to factor through that
category. See FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md.

**Control.** Specify the objects, morphisms, identity process, and
composition before asserting a path-consistency property. Distinguish an
empty no-op from re-observing an unchanged state. If the model must factor
through an endpoint-only process category, state path independence as an
explicit task constraint. Do not use functorial composition alone as
evidence of a fixed-size scan summary, an operative kernel, or KSKBL
originality.

### P169: deciding Keyless status from Q/K variable names

**Trap.** Calling a recurrence Keyless only because it does not materialize
Transformer-named query, key, and value tensors, or calling it an attention
equivalent only because its parallel formula can be factored into two
time-indexed terms.

**Evidence.** Mamba-3's paper describes an SSM recurrence and, in its SSD
parallel form, maps the C and B factors to Q and K. Its exact SSD expression
expands to terms proportional to \((C_t^\top B_s)x_s\), so the mixer fails
the repository's strict function-level Keyless gate even though recurrent
inference does not materialize a token-indexed K cache. Its variable names
alone would not settle that classification. See `FOUNDATIONS.md` and
`MAMBA3_PRIOR_ART_SCREEN.md`.

**Control.** Define Keyless in terms of the full history read function as
well as the stored state. Check whether the current input is mathematically
compared with past-token factors to weight historical values, even when
recurrence compresses those contributions and no per-token cache is stored.
Analyze parallel Q/K-like factorizations without equating them automatically
to standard softmax attention. Do not use variable names as proof of
novelty, keylessness, or complete model equivalence.

### P170: treating an indexed source as an uncovered prior-art gap

**Trap.** Starting a broad external literature search before checking the
repository's prior-art and pitfall indexes, then treating a returned title
or abstract as a newly discovered source that needs a duplicate record.

**Evidence.** This turn's search for recurrent kernel online learning
retrieved Fan and Song's 2014 LRKOL paper and Fan et al.'s 2015 SRKOL paper.
Both were already recorded in `PRIOR_ART.md`, `RESEARCH_LOG.md`, and the
recurrent-kernel controls P34/P38. The publisher-indexed material returned
no complete LRKOL equations, so it did not change the existing access limit
or mathematical classification.

**Control.** Search the repository's source index, candidate records, and
pitfalls before launching a family-level web search. Use external search to
fill an identified citation, access, or equation gap. Update the audit only
when primary-source evidence changes the mathematical comparison, access
status, or provenance; otherwise record that the check confirmed existing
coverage without opening another candidate.
### P171: conflating kernelized latent-state filtering with sequence-kernel learning

**Trap.** Treating every online filter whose state update uses a positive-
definite kernel as a token-sequence learner, or treating such filtering work
as equivalent to a kernel over causal token histories.

**Evidence.** Wang and Nüsken's 2024 KME-dynamics and the related
Maurais–Marzouk 2024 KFR flow already use RKHS velocity fields for particle
transport along Bayesian target paths. Wang, Nüsken, and Oates' 2026
KMED-PrO adapts that family to a PrO filtering path. These methods use a
differentiable positive-definite kernel on latent state values, but their
task is latent-state filtering under supplied transition and observation
models. They do not define a token-history Mercer kernel or a neural
next-token learning rule. See PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md.

**Control.** Compare the input/output problem, kernel domain, persistent
state semantics, objective, and update equations before classifying overlap.
Record this as adjacent mechanism-family prior art where appropriate. Do not
infer either complete-model equivalence or a KSKBL novelty gap from the
shared use of a kernel in online state evolution.

### P172: treating a finite-state class-inclusion bound as a kernel result

**Trap.** Presenting the fact that a kernel predictor with an S-bit
persistent state is simulable by an unrestricted finite-state transducer as
a new KSKBL theorem, or as evidence that kernels cannot improve sequence
learning.

**Evidence.** Under a state-cardinality-only budget, every deterministic
predictor whose complete persistent state has at most 2^S encodings induces
a transition and readout table with at most 2^S states. Therefore its
predictor class is contained in the unrestricted finite-state class. The
minimax inequality follows from class inclusion and charges neither table
description length nor compute. It says nothing about exact-real state,
limited model description, operation budgets, restricted source families,
or sample efficiency. The 2026 Cifuentes et al. preprint gives adjacent
finite-state prediction results under binary 0–1 miss rate; it does not
establish a log-loss theorem for exact-real neural recurrences. See
FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md.

**Control.** State the complete persistent-memory encoding and every resource
budget before comparing predictors. Keep state-cardinality inclusion
separate from compute-, description-length-, and sample-constrained claims.
Do not open a candidate or claim kernel benefit from the inclusion result.

### P173: claiming universal individual-sequence prediction

**Trap.** Claiming that one computable KSKBL predictor is universally
optimal over every computable predictor or every binary sequence, or
transferring a zero-one prediction theorem to log loss.

**Evidence.** Leshem (2026) proves that no computable probabilistic master
competes on every individual sequence with all total computable deterministic
predictors. The paper separately constructs a computable, non-primitive-
recursive mixture that competes with every fixed primitive-recursive
forecaster under cumulative conditional zero-one loss, and proves a
finite-state separation. The master evaluates an increasing expert family
and has no fixed-state or bounded-compute guarantee. Its stationary-ergodic
result uses computable binary sources and Martin-Löf random realizations; it
is not a log-loss result. See
PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md.

**Control.** State the source class, loss, computability and precision
assumptions, and resource limits in any universality claim. Distinguish
individual-sequence zero-one error from probabilistic log loss. Treat the
superpredictor as theoretical prior art, not as a fixed-resource KSKBL
baseline or implementation template.

### P174: treating an RKHS lift of Householder recurrence as a new core

**Trap.** Deriving (f_t=(I-\beta_tP_{x_t})f_{t-1}) from the RKHS
projection axiom, then attributing standard contraction, reflection, or
order-sensitivity properties to a new KSKBL mechanism.

**Evidence.** For a finite feature map, the update is exactly
(h_t=(I-\beta_tu_tu_t^\top)h_{t-1}), a generalized Householder transition.
DeltaProduct includes the one-factor transition, and Streaming Recurrent
Memory uses the same vector equation in a separate tracking channel. These
are component/transition matches, not full-model equivalence. The exact
infinite-RKHS form can require sequence-length support; finite explicit
features remain in the known transition family. See the K17 derivation.

**Control.** Derive the finite-feature transition, exact dual expansion,
state cost, and readout before claiming a new operator. Distinguish a
token-domain kernel from a history kernel. Do not claim novelty from a
Hilbert-space lift, a changed contraction coefficient, or standard
noncommutativity. Require a task-level distinction from generalized
Householder RNNs, DeltaNet/DeltaProduct, SRM tracking, and recurrent-kernel
methods.

### P175: equating fixed active state with fixed total history memory

**Trap.** Calling a recurrent model constant-memory because its active latent
state is fixed-width while it retains raw history for later selective
re-scanning.

**Evidence.** Dynamic Compression in Recurrent Networks uses a fixed active
state but retains the raw prefix so selected past tokens can be processed
again after a later task identifies useful content. Total persistent history
memory therefore grows with sequence length; the re-scan also adds recurrent
computation. This is a compute–memory tradeoff, not fixed total history
memory. See
`DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md`.

**Control.** Report active state, raw input retention, replay indices,
temporary buffers, and support dictionaries separately. Count them in total
persistent-memory claims. Audit whether revisiting past positions crosses
the project's token-addressed-history boundary.

### P176: equating event surprisal with future predictive relevance

**Trap.** Using −log P(x_t | x_<t) as if it measured how much the observed
token changes the conditional law of future observations, or presenting a
kernel discrepancy between future laws as a new sequence-memory mechanism.

**Evidence.** A rare token can be independent of the future and therefore
have arbitrarily high surprisal while leaving the future conditional law
unchanged. Conversely, a common token can shift that law. In Section 5,
Schmidhuber, Mozer, and Prelinger (1993) define irrelevant noise through
equality of the future laws conditioned on past alone versus past plus the
current event, then propose reverse chunking and two future-state predictors
to control an upper-level memory update. Broadbent et al. (NeurIPS 2025)
define AMCMD and conditional distribution-compression methods, establishing
conditional-kernel-discrepancy prior art; Fukumizu et al. (NIPS 2007) also
establish kernel measures of conditional dependence. See
`PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md`.

**Control.** Keep surprisal, conditional mutual information, conditional
kernel discrepancy, and task-specific predictive utility distinct. Treat
future-law relevance and future-oriented memory gating as established prior
art. Define the future horizon and suffix kernel, and explain how any
relevance signal is available causally at inference time. Compare against
the reverse-chunker proposal, K4, K14, predictive-state methods, and
conditional-kernel discrepancies before opening a candidate. Require an
explicit bounded-state update, learning rule, and resource-matched
task-level distinction; a diagnostic metric alone is not a candidate.

### P177: trusting an internally inconsistent historical equation transcription

**Trap.** Copying an equation from an HTML transcription without checking it
against the surrounding prose and an independent primary version. The
author-hosted 1993 Habilitation HTML says the RAAM update strength \(\tau\)
increases with event information \(-\log P_j\), but its displayed example
is \(\tau=P_j\), which decreases as event surprisal increases. The 1993
*Continuous History Compression* paper instead gives \(\tau=1-P_j\), which
is consistent with the stated monotonicity. The Habilitation example remains
flagged as a source inconsistency; do not silently repair it or attribute a
specific equation to that source without checking the original page image.

**Control.** Verify equations in primary-source context, inspect a rendered
page if extracted text is suspect, and record discrepancies rather than
choosing whichever version best fits the narrative.

### P178: treating historical reported experiments as reproduced evidence

**Trap.** Describing a prior paper's experiment as if this project reran it,
or using a historical benchmark result as evidence for KSKBL. The 1993
Habilitation reports a RAAM result at delay \(m=20\) and failure beyond
1,000-step delays after \(10^6\) training sequences. These remain claims
reported by that source; neither the underlying Prelinger thesis nor an
independent replication was obtained for this screen.

**Control.** Attribute historical results to their source, preserve the
reported setup and limits, and label them as unverified unless the original
data or a faithful replication is available. Never transfer a baseline's
result to KSKBL.

### P179: treating a token kernel as a sequence kernel

**Trap.** Naming a positive-definite kernel over individual tokens as the
KSKBL sequence kernel without defining how it lifts to ordered prefixes or a
causal history representation. Token similarity, a post-hoc Gram matrix of
ordinary recurrent states, and an operative sequence kernel are different
objects. Even a valid lifted sequence kernel does not pass the project gate
if it is used to retrieve token-indexed past values by query-address.

**Control.** Define the ordered sequence domain and a positive-definite
sequence-level kernel or feature map. If a token kernel is a component,
derive the lift and verify its PSD and order behavior. Show that the lifted
kernel materially changes causal state formation, update, or readout, then
audit the complete computation graph for token-addressed retrieval. Compare
the resulting mechanism with recurrent sequence-kernel prior art before
making any novelty claim.

### P180: excluding kernel-functional history memory

**Trap.** Treating an explicit pairwise kernel over observed complete
histories as the only form of kernel-based sequence-learning prior art.
This can miss methods in which a kernel on process inputs defines causal
history functionals whose covariance drives online state and prediction.

**Evidence.** OHSVGP defines its GP kernel on process inputs, then treats
time-varying HiPPO projections as interdomain inducing variables. Its
kernel cross-covariances and inducing covariances evolve recurrently and
participate in online variational prediction. The paper does not define a
pairwise Mercer kernel over observed complete histories, but that narrower
fact does not negate its broad kernel-dependent sequence-memory overlap.

**Control.** Record the kernel domain, the history representation, and the
kernel's computational role separately. Include explicit causal
kernel-functional memory in adjacent prior-art screens. Do not infer either
complete-history-kernel formalization or full-model equivalence unless the
source establishes it. See `KERNEL_OPERATIONALITY_GATE.md` and
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

### P181: treating adaptive kernel dictionary centers as a new sequence state

**Trap.** Treating trainable support centers in an online kernel filter as
an original recurrent sequence-state mechanism.

**Evidence.** Saide et al. (2015) adapt kernel dictionary centers by a
gradient of instantaneous squared prediction error while enforcing a
pairwise coherence constraint. They integrate the update with KRLS, KAPA,
and KNLMS. This is prior art for adaptive kernel centers, but it does not by
itself define a causal prefix kernel or a recurrent history-state operator.

**Control.** Separate support-center adaptation from history-state
formation. Compare the full prediction, center-update, and coefficient
equations; account for support storage and query-to-support kernel work; and
audit any sequence adaptation against the project's Keyless gate. See
`KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md` and
`KAPS_TRANSFER_AUDIT.md`.

### P182: excluding finite-lag kernel filters from sequence-kernel prior art

**Trap.** Assuming that a kernel sequence method must be a Transformer-like
attention layer, an online recurrent neural state, or a pairwise Mercer
function over every complete prefix. That misses finite-lag nonlinear
filters whose data-dependent RKHS operator directly determines causal
predictions.

**Evidence.** The Functional Wiener Filter builds a positive-semidefinite
second-moment matrix over nonlinear lag-feature and time coordinates, then
fits its minimum-mean-square-error readout by a pseudoinverse. It avoids
query-addressed token retrieval. With fixed tap sizes it uses bounded raw
history, but does not learn a compressed recurrent state. The method is
strong prior art for the broad keyless kernel-filtering category, without
being equation-level equivalent to K0–K17 or every possible KSKBL model.

**Control.** Search non-neural adaptive filtering and finite-impulse-response
methods. Record the kernel domain, finite-history representation, causal
target alignment, stationarity assumptions, fitted coefficient rule, and
raw-history/state costs. Do not treat the absence of complete-prefix kernel
notation as a lack of sequence-level overlap, and do not infer complete-model
equivalence from a shared broad category. See
`FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md`.

### P183: mistaking discounted kernel regression for a new sequence learner

**Trap.** Adding a forgetting factor to a finite-history kernel predictor and
calling the resulting update a new sequence mechanism.

**Evidence.** For explicit history features \(q_t=\Psi(h_t)\), discounted
squared loss yields exponentially weighted least squares. If the ridge prior
is discounted, the inverse recursion is standard EW-RLS. If the ridge
coefficient is fixed, the Gram-statistic recurrence has an added
\((1-\lambda)\alpha I\) term; this changes the algebraic update but leaves
the estimator as the ordinary discounted least-squares minimizer. KRLS-T
and nonstationary RKHS methods also establish forgetting and adaptive kernel
learning as prior-art directions. These facts do not imply full-model
equivalence to K18.

**Control.** Derive the objective before simplifying the recursion. Keep
fixed-ridge and discounted-ridge assumptions separate, and verify the
initial condition. Compare the estimator, state, readout, and resource bounds
against RLS and kernel adaptive-filter literature. Reject a candidate if its
only contribution is expressing an established estimator in sequence-kernel
coordinates. See `candidates/K18/DERIVATION.md` and
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`.

### P184: relabeling a finite LTI lag bank as a new kernel mechanism

**Trap.** Treating a fixed lag response, finite exponential mode bank, or
linear recurrent filter as a new sequence algorithm after expressing its
state as kernel features.

**Evidence.** For a finite-dimensional LTI realization, its Markov-parameter
Hankel matrix factors into observability and controllability matrices. Its
rank is bounded by the state dimension; under standard realization
assumptions, the minimal state dimension equals that rank and the transfer
function is rational. These are classical realization results. A
post-hoc state inner product adds a PSD interpretation, not a new operator.
This statement is restricted to LTI filters and does not classify nonlinear
or input-dependent recurrences.

**Control.** Write the exact input-output transfer or impulse response,
form its Hankel operator, and compare its minimal realization before naming
the mechanism. Separate an operative kernel feature map from a post-hoc
Gram kernel. Keep claims about nonlinear or input-dependent systems outside
the LTI theorem unless separately proved. See
`RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md`,
`DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`, and P184.

### P185: applying ordinary Hankel rank to nonlinear state machines

**Trap.** Treating ordinary word-Hankel rank as the minimum numeric state
dimension for every recurrent sequence function. That rank criterion is tied
to a particular linear realization class.

**Evidence.** Over the fixed binary alphabet, the scalar recurrence
\(s_t=2s_{t-1}+x_t\), \(f(w)=\exp(s_T^2)\), has one state coordinate.
Choose prefixes whose binary values are \(i\) and equal-length suffixes
whose values are \(j\). Appending a suffix of length \(r\) gives
\(s(p_iq_j)=2^r i+j\); after row and column scaling, the ordinary
word-Hankel submatrix is \(M_{ij}=\exp(2^{r+1}ij)\), a Vandermonde matrix
of full rank for every finite size. Thus the ordinary word-Hankel matrix
has infinite rank. Generalized Hankel and nonlinear realization theories
use class-specific constructions; the example does not contradict them.
The exact integer state can require \(T\) bits after \(T\) binary inputs.

**Control.** State the transition/readout class before using Hankel rank or
minimal-realization arguments. Keep ordinary word-Hankel rank, generalized
nonlinear realization invariants, numeric state dimension, and finite-bit
memory distinct. Do not treat this counterexample as a KSKBL candidate or
novelty claim. See `NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md` and P185.

### P199: treating causal embedding of histories as a new KSKBL mechanism

**Trap.** Claiming novelty for a recurrent state that represents an infinite
causal past, a universal observable, or a pair of consecutive states that
supports deterministic forecasting, without checking dynamical-systems
embedding results.

**Evidence.** Manjunath, de Clercq, and Steynberg prove that a driven system
with USP, its universal history functional, and state-input invertibility
yields a state-pair embedding of inverse-limit histories when the input
dynamics is a homeomorphism. Their RNN realization learns a forecasting map
on state pairs.
The paper does not define an operative Mercer sequence kernel or a generic
stochastic sequence learner, so this is representation-level prior art, not
complete-model equivalence to K0–K18.

**Control.** Compare the exact transition, history domain, assumptions,
state-pair readout, and learning objective. Do not call a post-hoc Gram
matrix an operative kernel. Audit the actual read graph before equating
state-pair inversion with token-addressed retrieval. See
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md` and P199.

### P200: equating topological state dimension with finite-bit memory

**Trap.** Using a continuous injective encoding theorem to dismiss a memory
lower bound that assumes a finite number of representable states or bits.

**Evidence.** The causal embedding theorem concerns compact metric spaces and
topological injectivity under its stated assumptions. It supplies no
quantization, noise robustness, finite-precision, or bit-budget guarantee.
K2's lower bound has an explicit fixed-bit and task-class premise. These
statements concern different state models and are not contradictory.

**Control.** State whether a result concerns exact real-valued coordinates,
topological embedding, finite numeric dimension, or a finite-bit machine.
For finite-resource claims, include precision, noise, horizon, and decoder
assumptions. See `CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md`, P199, and K2's
`RESOURCE_BOUND.md`.

### P201: expanding a theorem acronym from context instead of its definition

**Trap.** Guessing a paper's acronym expansion from nearby stability
terminology and carrying that guess into the mathematical audit.

**Evidence.** The causal embedding paper defines USP as the unique solution
property and separately names the uniform attraction property UAP. An initial
draft incorrectly expanded USP as uniform pointwise stability. The source
text corrected the expansion before the audit was finalized.

**Control.** Verify acronym definitions at their first use in the primary
source. Keep USP, UAP, and any separately stated stability condition distinct
in derivations and indexes. See
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md` and P199.

### P202: treating one innovation as the exact covariance state

**Trap.** Claiming that a single prediction residual determines the exact
Kalman gain across changing prior uncertainty or observation-noise regimes.

**Evidence.** In the scalar linear-Gaussian model with observation variance
1, prior variances 1 and 4 give exact gains 1/2 and 4/5. Both innovation
distributions have positive density on all real values, so they are mutually
absolutely continuous. A deterministic function of one innovation alone
cannot recover both exact gains with probability one. This does not prevent
gain prediction within a restricted distribution.

**Control.** Carry covariance/noise context or another proved state when
claiming exact optimality. Otherwise describe the gain as a learned
approximation and evaluate it across held-out regimes. Do not infer exact
gain identification from the relation \(\nu=e^-+v\). See
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md` and P202.

### P203: treating higher-order address memory as Keyless

**Trap.** Assuming that replacing a matrix state with a higher-order tensor
removes query-addressed retrieval, or that additional tensor modes alone
establish a new keyless sequence mechanism.

**Evidence.** RunningTensor stores value–key–address outer products and
contracts the state with two query vectors. Its expanded read weights each
past value by a product of query-to-key and query-to-address scores. It is
direct prior art for higher-order recurrent state and multi-axis retrieval,
but fails the project's strict Keyless criterion. A tensor-product inner
product interpretation requires tied feature maps and is not a Mercer
kernel over complete prefixes. See
`RUNNINGTENSOR_PRIOR_ART_SCREEN.md`.

**Control.** Expand the recurrence into its per-history-item read equation.
Classify semantics from the read/write graph, not tensor order or the absence
of a raw KV cache. Count (d_vd_kd_r) state scalars and update work; do not
describe linearity in sequence length as constant cost in width.

### P204: trusting inconsistent author metadata across arXiv views

**Trap.** Copying an author list from one rendered arXiv page without
checking the primary manuscript.

**Evidence.** For arXiv:2609.12814, the abstract metadata lists Luca
Herranz-Celotti and Vincent Guigue, while the official PDF title page and
full HTML list Luca Herranz-Celotti, Ermal Rrapaj, and Vincent Guigue.

**Control.** When primary-source metadata conflicts, check the PDF title
page and full-text front matter, record the discrepancy, and use the
manuscript's byline with a note until the repository metadata is corrected.
See `RUNNINGTENSOR_PRIOR_ART_SCREEN.md`.

### P205: stopping a prior-art search after the first matching formulation

**Trap.** Finding one recent paper with a mechanism and treating it as a
complete coverage of the design space, especially when a second paper uses
a different name, tensor indexing convention, or application framing.

**Evidence.** Triadic Linear Attention (2026) and RunningTensor (2026)
write the same additive order-three state/read operator after a permutation
of tensor modes. Their scalar-decay delta updates also intersect under
matched features and gates, despite differences between their complete
architectures. A search that ended after RunningTensor missed this direct
equation-level relationship, TLA's cited recurrent third-order tensor
predecessor, and the separate TLA source.

**Control.** After locating a direct match, search the defining equations,
alternate names, cited related work, and recent preprints for equivalent
state/read operators. Compare full recurrences by explicit index or tensor
permutation maps. Record exact core equivalence separately from differences
in complete architectures and experiments. See P203, P205, and
`TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.

### P206: mistaking a lifted or tensorized form for a distinct operator

**Trap.** Treating a Hadamard product of query–key scores, its Kronecker
feature lift, and a rank-one higher-order memory tensor as independent
mechanisms because their symbols, tensor layouts, or paper names differ.

**Evidence.** For two factors,
$(q^{(1)\top}k^{(1)})(q^{(2)\top}k^{(2)})
= (q^{(1)}\otimes q^{(2)})^\top(k^{(1)}\otimes k^{(2)})$. Accumulating
the lifted key–value outer product gives the exact causal numerator, and
reshaping it gives the TLA/RunningTensor three-way rank-one state when maps
and dimensions align. HOLA v2 writes the general factor-untied version.

**Control.** Expand every score into index notation, apply the row-wise
Kronecker identity, and construct an explicit reshape/permutation between
states and reads before assigning distinctness. Count the lifted state and
per-token work in all factor widths; do not infer minimal computation from
linear sequence-length complexity. See P206 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

### P207: treating a polynomial component as the complete attention rule

**Trap.** Calling a whole second-order Taylor attention operator equivalent
to an isolated squared-score term, or attributing the lower-order terms to
the quadratic tensor product.

**Evidence.** The full second-order Taylor score used by Based and TaylorShift
is $1+x+x^2/2$, where $x=q^\top k$. The tied tensor identity factors
only $x^2=(q\otimes q)^\top(k\otimes k)$; at $x=0$, the full score is
one while this isolated term is zero. The constant, linear, quadratic,
normalization, and causal-mask components must be compared separately.

**Control.** Write the complete scalar score and normalized output, split all
polynomial degrees, and compare the target mechanism against each component
and their sum. Label a match as component overlap unless the full operator
matches under stated conditions. See P207 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

### P208: using a revised preprint as evidence of earlier public priority

**Trap.** Applying the claims, title, or equations of a recent paper revision
to its initial version, or using the current revision date to imply that a
mechanism was publicly available before another paper.

**Evidence.** The arXiv record for 2602.12128 reports v1 on 2026-02-12 and
v2 on 2026-11-25. The inspected v1 HLA HTML already defines a shared-query
F-factor Hadamard score and an additive lifted context state. This covers the
tied-query two-factor score/read subfamily later expressed in TLA v1
(2026-09-29), subject to aligned features and normalization. The v2 HOLA HTML
adds the factor-untied query formulation and still postdates TLA; the abstract
metadata continues to show the v1 title.

**Control.** Check the version history, dated manuscript, and versioned
equations. Attribute a claim only to the version actually inspected. If an
older full text is unavailable, keep its contents unknown; when it is
available, compare equations before making chronology claims. Preserve the
version chronology and infer no author relationship from equation-level
overlap. See P208 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

### P209: trusting search-index snippets without checking the linked source

**Trap.** Treating a search engine's title and abstract snippet as belonging
to the linked arXiv identifier without opening the official record.

**Evidence.** A third-party result associated a description of streaming
recurrent memory with arXiv:2605.00662. The official arXiv record identifies
that ID as Joy Bose's “Spiking Sequence Machines and Transformers,” submitted
2026-05-01, with an abstract about functional similarities between spiking
sparse distributed memory and Transformers. The streaming-memory description
matches Elsayed, Pham, and Mahmood's “Streaming Recurrent Memory,”
arXiv:2610.34833v1, submitted 2026-10-26. Its official full text confirms
one-step BPTT and a fixed content-time write with a learned associative read.

**Control.** Resolve every candidate by its primary-source identifier; check
the title, author list, date, and abstract before reading equations or adding
a source to the prior-art map. If a snippet and identifier disagree, search
the distinctive wording to identify its actual source, then inspect that
source's primary text before making a mechanism inference. See P209,
[arXiv:2605.00662](https://arxiv.org/abs/2605.00662), and
[arXiv:2610.34833](https://arxiv.org/abs/2610.34833).

### P210: treating query feedback in a write as a Keyless read

**Trap.** Calling a recurrent update Keyless because query information enters
the state transition, while the state still stores key–value associations
and the output still retrieves values with a query.

**Evidence.** Q-Delta forms a mixed residual direction
\(x_t=k_t+\lambda_tq_t\), writes the correction along \(k_t\), and reads
\(S_tq_t\). Its own unrolled prior-state read weights historical values by
inner products between the current query and time-evolved keys. Query feedback
changes the write but does not remove function-level query-to-key retrieval.
The method also does not define a Mercer kernel on complete prefixes.

**Control.** Expand the state read over the history and identify what
selects each past value. Test the read and write separately against the
project's strict Keyless definition, then check for an operative sequence
kernel. Do not infer Keyless status from where the query appears in the
equation. See P210 and `Q_DELTA_PRIOR_ART_SCREEN.md`.

### P211: treating a fixed-write associative memory as Keyless

**Trap.** Calling a fixed-size recurrent matrix Keyless because it stores no
explicit token table, even though a current query still retrieves values by
matching stored keys. Treating a separate order-tracking state as though it
removed that associative read is the same error.

**Evidence.** Streaming Recurrent Memory uses \(H_t=\Lambda(x_t)H_{t-1}
+k_tv_t^\top\) and reads \(q_t^\top H_t\). Its unrolled read weights past
values by query similarities to decayed historical keys. It adds an
independent Householder tracking state, but that state does not change the
content-memory read. See P211 and
`STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`.

**Control.** Expand the proposed readout over past writes. Name the quantity
that chooses each historical contribution. Apply the strict Keyless test to
the complete read path, and separately test whether a positive-definite
kernel on complete ordered prefixes materially participates in the state or
learning rule.

### P212: treating a relation “kernel” or PSD update operator as a sequence kernel

**Trap.** Inferring KSKBL's kernel-based property from a paper's use of the
word “kernel,” or from positive semidefiniteness of a matrix that acts on
residual coordinates.

**Evidence.** Generalized Residual Closure (arXiv:2612.04596v1) calls its
persistent callable relation store a kernel and derives a PSD stable–plastic
operator on response coordinates. The inspected operator specializes to the
neural tangent kernel; it is not defined as a scalar positive-definite
function on complete ordered prefixes. The paper connects its finite
Hankel–Schur rank test to predictive-state, system-identification, and
weighted-automata methods. The rank identity uses the stated invertible-block
assumption and does not by itself identify a sequence-learning advantage.
This is a scoped component boundary, not full-paper equivalence or a
judgment about the paper's overall originality.

**Control.** Name the kernel's domain and codomain. If claiming a Mercer
sequence kernel, verify symmetry and finite-Gram positive semidefiniteness
on prefix pairs, then show that the feature or kernel materially affects the
causal state update or prediction readout. Distinguish a response-space PSD
operator, a callable relation store, and a prefix kernel. Compare a Schur
rank test under matching Hankel/probe assumptions with predictive-state and
realization literature before claiming it as a new representation-growth
mechanism. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

### P213: extending an attention lower bound to every keyless sequence model

**Trap.** Treating a feature-rank lower bound for normalized nonnegative
kernel attention as a lower bound for any fixed-state sequence learner, or
assuming that changing attention feature geometry removes query-addressed
memory.

**Evidence.** Opazo's bound assumes a specific normalized nonnegative
query–key head, task, worst-case error, and feature factorization. It also
separates finite-alphabet communication from unrestricted exact-real
decoding. KATA uses symmetric-cone token features but still reads a
key-feature/value state with the current query. Neither result classifies
all causal recurrent sequence operators, and neither yields KSKBL's
complete-prefix kernel. See P213 and
`KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md`.

**Control.** State the exact architecture class, read/write graph, task,
error threshold, feature rank, precision model, and length regime of every
capacity claim. Expand the attention read over historical writes before
classifying Keyless behavior. Do not transfer an attention lower bound to a
different recurrence without a reduction.

### P214: treating an address-free recurrence as a kernel-based sequence core

**Trap.** Inferring KSKBL's full definition from fixed state, causal
processing, scan parallelism, or long-range sensitivity alone.

**Evidence.** MinMax RNC uses a published max/min algebra recurrence and
reports expressivity, bounded-state, gradient, and scan properties. The
inspected mechanism does not define a positive-definite kernel on ordered
prefixes or use one to determine the state update or prediction readout. It
is relevant address-free sequence-model prior art, but it does not satisfy
the project's Kernel-Based condition. No equivalence to K0–K18 is asserted.
See P214 and `MINMAX_RNC_PRIOR_ART_SCREEN.md`.

**Control.** Check Keyless, Sequence, Kernel-Based, and Learning separately.
For the kernel condition, specify the sequence domain, prove positive
definiteness or give an equivalent feature map, and show an inference-time
dependency. Keep address-free recurrent models in the related-work and
eventual benchmark boundary even when they fail that kernel condition.

### P215: treating an SSM response or adapter map as a Mercer sequence kernel

**Trap.** Equating a control-theory Markov response sequence, a context-to-
operator adapter called a “kernel,” or a training-loss distance weighting
with a positive-definite kernel on ordered prefixes.

**Evidence.** MaRK's Markov parameters \(C'\bar A'^k\bar B'\) describe an
SSM input-output response. Its Hypernet, Chebyshev, and DCT adapters map a
diffusion-time context to bounded SSM parameter changes. Its CART objective
uses geometric token-distance weights during training. The inspected paper
does not define a Mercer prefix kernel, and its evaluated Hydra BERT
backbone is bidirectional. These are distinct mathematical objects. See
P215 and MARK_PRIOR_ART_SCREEN.md.

**Control.** For every claimed kernel, state the paired domain and Gram
function, prove symmetry and finite-Gram positive semidefiniteness, and show
where it enters the causal inference-time state update or readout. Record
control-system impulse responses and training-only weights under their
actual roles. If a KSKBL method extends an existing SSM adapter, identify the
inherited operator map and test the new contribution separately.

### P216: treating a baseline's passing task as an originality result

**Trap.** Inferring a novel algorithm or broad sequence-learning ability
from exact implementation tests or perfect accuracy on one tiny synthetic
split.

**Evidence.** The truncated-signature baseline reproduces an established
signature feature recurrence. Its focused tests verify implementation
properties, and one seed reached perfect accuracy on four held-out sequences
from a 20-example order task. Neither result tests an original mechanism,
comparative performance, robustness, or generalization beyond that task.
K13 remains rejected as a distinct core. See K13's derivation and
docs/SIGNATURE_BASELINE.md.

**Control.** Label attributed baselines as baselines. Separate mathematical
correctness tests, task capability checks, performance comparisons, and
novelty review. For an extension, specify the inherited method, the exact
change, a baseline-matched experiment, and the claim each result supports.

### P217: equating log-signature state equivalence with kernel equivalence

**Trap.** Assuming that a bijective change of state coordinates preserves an
explicit feature inner-product kernel, linear readout capacity, or runtime.

**Evidence.** At depth two, the geometric signature can be reconstructed
from the log-signature, but K13 and E1 place different Euclidean metrics on
those coordinates. For a one-dimensional path with total increment a, the
signature feature (1, a, a^2/2) induces
1 + a c + (a c)^2/4 between prefixes with increments a and c. The
log-signature feature (1, a) induces 1 + a c. The path-state information is
recoverable, while these kernels and their linear readout classes differ.
E1 also reduces the tested feature width, but no latency or memory benchmark
was run. See the E1 derivation and results/logsignature_ablation.json.

**Control.** Distinguish state information, feature coordinates, feature
metric, induced kernel, and readout class. Give a small algebraic witness
when claiming two kernels differ. Measure runtime and memory directly before
claiming that fewer coordinates improve execution. Treat repeated splits of
a tiny finite task as a capability check, not independent population-level
evidence.

### P218: carrying fixed-input sketch guarantees through model training

**Trap.** Treating an unbiased random-feature kernel estimate for fixed
inputs as an unbiased statement about representations learned using the same
sampled sketch.

**Evidence.** TensorSketch's expectation identity averages over hash and
sign maps while the vectors are fixed independently of those maps. If a
trainable embedding adapts to one sampled map, its output is statistically
dependent on that map, so the fixed-input argument no longer establishes
unbiasedness after training. Each realized explicit feature map still
induces a PSD kernel. In the E2 experiment, kernel approximation used fixed
paths and the one-token learning probe froze the feature maps. A separate
event-order classifier trained embeddings end to end against each fixed
sketch, but finite-task accuracy does not validate the fixed-input kernel
expectation after training. See the E2 derivation and
SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md.

**Control.** State whether inputs are fixed independently of the sketch.
Separate fixed-input kernel approximation from training with a sampled
feature map. For an end-to-end claim, evaluate held-out inputs across
independent map seeds and training seeds, and report the exact training
objective and whether the map changes during optimization. Do not infer
runtime or model quality from unbiasedness alone.

### P219: transferring an exact CountSketch variance formula to TensorSketch

**Trap.** Applying the exact generic CountSketch inner-product variance
formula to a TensorSketch map by treating its tensor-product coordinates as
if they had independent CountSketch hashes and signs.

**Evidence.** Pham and Pagh give both an exact CountSketch variance identity
and a variance upper bound for TensorSketch. TensorSketch uses structured,
decomposable hashes and signs, so the exact identity does not transfer
unchanged. Exhaustive enumeration with dimension 2 and sketch width 2 gives
raw TensorSketch variance 804 for \(x=(1,-2)\) and \(y=(-0.5,3)\); naive
flattened CountSketch substitution gives 648. The E2 feature scales each
TensorSketch vector by one half, so the inherited variance bound scales by
one sixteenth. Tests preserve the counterexample and check exhaustive
TensorSketch maps against the published upper bound. See the E2 candidate,
its prior-art screen, and Pham and Pagh (2013),
https://doi.org/10.1145/2487575.2487591.

**Control.** Distinguish exact variance identities from upper bounds. Check
the joint distribution of structured hash and sign maps before transferring
a sketching result. Use small exhaustive enumeration to seek counterexamples,
and attribute any specialized guarantee to its source.

### P220: treating a known signature decomposition as an independent hybrid mechanism

**Trap.** Presenting the exact split between the symmetric endpoint term and
the antisymmetric path-area term in a depth-two signature as an independent
mechanism, or assuming that preserving area exactly improves learning under a
feature budget.

**Evidence.** The depth-two shuffle identity already decomposes the second
signature level into a symmetric product of first-level increments and
antisymmetric Lévy area. Ghanem and Finkbeiner (2026) use this decomposition
in their signature/log-signature comparison for program induction and
report little accuracy difference from retaining the symmetric coordinates
on their tested domains. This does not prove their task result transfers to
other sequence tasks, nor does the paper use E2's TensorSketch hybrid; it
does establish that the component split and its compact Lie representation
are prior mathematical structure. See the E2 prior-art screen and
https://arxiv.org/abs/2611.13005.

**Control.** Attribute the decomposition to signature and log-signature
theory. Describe selective sketching as an adaptation. Test its incremental
value against an equal-budget whole-level sketch and exact log-signature on
tasks where path area has a justified role. Separate a task-specific result
from any general claim about feature allocation.

### P221: using a mechanism-aligned synthetic teacher as general evidence

**Trap.** Treating a synthetic task whose teacher is constructed from the
candidate's retained and approximated feature components as evidence of
general sequence-learning superiority or originality.

**Evidence.** The E2 endpoint/area probe labels paths by the sign of a sum
containing both a rank-one endpoint quadratic and a path-area projection.
Across 30 paired seeds per dimension, equal-width E2 features exceeded a
whole-level CountSketch on this task at every tested budget, but exact full
signature features had the highest mean accuracy. At dimension 2, nominal
paired intervals included zero at two of four budgets. The teacher was
deliberately aligned with E2's feature partition, and the intervals were not
adjusted for 12 comparisons. These data support only a narrow allocation
hypothesis. See `research/E2_AREA_ENDPOINT_ALLOCATION.md` and
`results/area_endpoint_allocation.json`.

**Control.** Record the teacher equation before running the experiment. Use
exact full-feature and component-ablation controls, matched feature widths,
paired independent seeds, and held-out inputs. Report the alignment, all
tested budgets, seed-level results, uncertainty method, and multiplicity
handling. Follow with tasks not designed around the candidate's feature
partition before making broader learning claims.

### P222: obscuring a signature projection behind a component split

**Trap.** Describing selective compression of signature coordinates as a new
sequence representation without expressing it as an operator on the common
signature feature space.

**Evidence.** In orthogonal depth-two coordinates, E2 is
\[
\phi_{E2,\omega}(X)=
\operatorname{diag}(1,I_d,I_q,\mathrm{TS}_\omega)
\left(1,a,\sqrt2 b,\tfrac12\operatorname{vec}(aa^\top)\right),
\quad q=d(d-1)/2.
\]
It is the identity on the constant, endpoint, and area blocks and applies
TensorSketch only to the symmetric endpoint block. Randomized-signature
research, including the ICLR 2022 Randomized Signature Layers submission,
already establishes lower-dimensional random signature representations.
The inspected sources do not specify E2's exact block map, so this is family
overlap, not proof of full equivalence. See the E2 prior-art screen and the
primary sources therein.

**Control.** Rewrite proposed feature maps in a shared mathematical basis.
State the projection operator, its inherited blocks, its random-map law, and
the exact incremental property. Search prior art for the operator family,
not only for the implementation's algorithm name. Treat a particular block
allocation as an attributed specialization until an independent contribution
is demonstrated.

### P223: executing a package experiment by file path

**Trap.** Starting `experiments/synthetic/variable_length_order.py` directly
from the repository root even though it imports the `experiments` package.

**Evidence.** The command
`.venv\Scripts\python.exe experiments/synthetic/variable_length_order.py`
failed before the experiment began with `ModuleNotFoundError: No module named
'experiments'`. It produced no result file. Running the package module with
`.venv\Scripts\python.exe -m experiments.synthetic.variable_length_order`
from the repository root completed and wrote the metadata and metrics.

**Control.** Run package-based experiments with `python -m` from the
repository root, or explicitly configure the project import path. Confirm the
result file timestamp and run metadata before treating a command as an
experiment.

### P224: treating a signature subsequence coordinate as an adjacency test

**Trap.** Inferring that a level-three signature coordinate
\(S^{(3)}_{k,c,k}\) isolates a key-value binding because the key appears once
in the binding list and again as the final query.

**Evidence.** On the fixed one-hot associative-recall task, the proposed sum
\(\sum_k S^{(3)}_{k,c,k}\) returned the same four-class score vector for two
sequences that bind different values to the queried key. In each input, the
coordinate \((1,c,1)\) receives a contribution from the ordered positions of
the first key, value \(c\), and final query key, even when other tokens
separate them. Tensor-signature coordinates aggregate time-ordered increment
interactions; they do not assert adjacency. A focused test preserves this
counterexample. The analytic witness was removed before the main training
run; planned feature conditions and data split were retained.

**Control.** Test proposed feature identities on label-changing counterexample
pairs before using them as capacity proofs. Distinguish ordered-subsequence
information from adjacency or binding information, and revise the derivation
and protocol before measuring the planned outcomes.

### P225: training a readout from inference-mode feature tensors

**Trap.** Computing fixed features under PyTorch inference mode and then
using those tensors as inputs to a trainable linear readout.

**Evidence.** The first fixed-feature experiment invocation stopped before
training with PyTorch's “Inference tensors cannot be saved for backward”
error. The failure occurred because autograd needed to retain the feature
input while computing the readout weight gradient. No result file was
produced. Feature extraction now uses no-gradient mode, and a regression
test checks that the resulting features can participate in readout
backpropagation.

**Control.** Use no-gradient mode when freezing a feature extractor whose
outputs feed trainable downstream layers. Reserve inference mode for
evaluation tensors that will not enter an autograd-tracked computation.

### P226: calling a population reference a finite-split count-only ceiling

**Trap.** Describing 25% as a strict count-only test ceiling when the token
bag reveals the query key and the held-out split contains only a few mappings.

**Evidence.** In this task, all keys and values occur once per mapping, while
the queried key occurs twice. A count-only rule can therefore condition on
the query key. Across the full set of 24 bijections, the uniform-mapping
reference is 25%; the three six-mapping test splits have oracle count-only
accuracies of 41.7%, 41.7%, and 50.0%. A query-key majority rule fitted on
the training mappings obtains 8.3%, 8.3%, and 0% on those splits. The original
metadata called 25% a ceiling, which was inaccurate for each finite split.

**Control.** Separate a population chance reference from empirical
split-specific baselines. Report a train-fitted count-only classifier and,
when useful, an explicitly labeled test-label oracle upper bound. Do not
interpret a small-split difference from the population reference as a model
capability result.

### P227: equating readout projection with core-state compression

**Trap.** Claiming sequence-state, activation-memory, FLOP, or latency
reductions from a smaller classifier input when the model still computes the
full feature state before projection.

**Evidence.** The E3 CountSketch prototype projects the dense third-level
signature only after the exact depth-three core has emitted its full feature
vector. It reduces learned readout parameters from 4,448 to as few as 704,
but retains the dense signature recurrence and intermediate. No runtime or
whole-model memory measurement was made.

**Control.** Name the compressed object precisely. Report feature or
readout-width savings separately from recurrent-state size, total activation
memory, arithmetic, and runtime. Measure the full execution path before
claiming system-level efficiency.

### P228: treating recursive TensorSketch of signatures as a new recurrence

**Trap.** Deriving a recurrent TensorSketch state from Chen's identity and
claiming the recursive projection mechanism as new without searching for
signature-kernel feature recurrences.

**Evidence.** KSig's *A User's Guide to KSig* (arXiv:2501.07145, Section
3.5, equations 31–36) defines TensorSketch through circular convolution and
gives a recursive TensorSketch signature-feature construction. E4's
level-three update is the standard truncated-signature recurrence followed
by the same rank-one projection identity. The targeted screen did not find
the exact level-allocation choice—levels zero through two exact and level
three sketched—in that section, but this limited absence is not evidence of
global novelty.

**Control.** Search the recurrence and projection family before naming a
candidate. Attribute the inherited update explicitly, state the allocation
delta separately, and keep it Potential Overlap until wider review. Verify
the proposed implementation against the dense projected state and do not
confuse fixed-map PSD with exact preservation of the dense kernel.

### P229: equating differentiability with learned task capability

**Trap.** Treating a differentiable recurrent feature path or finite
backpropagated gradients as evidence that the trained model learned the
target behavior.

**Evidence.** The E4 trainable-embedding classifier passed gradient-flow
checks, but after 301 epochs its mean training accuracy ranged from 0.290
to 0.357 and mean test accuracy from 0.275 to 0.336 across the compared
conditions. Exact depth-three signature scored higher than E4 on all three
fresh splits. Every mean was only modestly above the task's 25% count-only
reference. The fixed-one-hot E4 diagnostic used a different task construction
and cannot be used to claim end-to-end learning on this task.

**Control.** Report optimizer outcomes, train and test metrics, and a valid
task-specific baseline. Treat gradient correctness as an implementation
check, not a learning result. Preserve weak fits and do not transfer
capability claims between differently constructed datasets.

### P230: comparing frozen and learned lifts on unpaired task seeds

**Trap.** Attributing a difference between a frozen one-hot representation
and trainable token embeddings solely to embedding optimization when the
experiments use different sampled train/test groups.

**Evidence.** The E4 trainable-embedding follow-up used seeds
20261220–20261222 and reached mean test accuracies 0.336 for exact depth
three and 0.275–0.318 for E4. The fixed-one-hot follow-up used different
seeds, 20261223–20261225, and reached 0.473 for exact depth three and
0.289–0.423 for E4. Both used the same generator and training recipe, but
the test groups were not paired across these experiments.

**Control.** Report the results as separate replications. To estimate a
causal embedding effect, preregister paired fixed and trainable conditions
on the same fresh seeds and keep the remaining data and training protocol
identical.

**Follow-up.** The paired study in `E4_PAIRED_EMBEDDING_TRAINABILITY.md`
used the same fresh data seeds and copied each trainable model's complete
initialization to its frozen counterpart. The frozen embedding stayed
unchanged. Mean trainable-minus-frozen test accuracy was -0.23 percentage
points for exact depth three and +0.88 points for E4 R=32, with mixed signs
across the three seeds. This resolves the sampled-data confound for the
random-initialization trainability intervention. It does not compare random
and orthogonal one-hot lifts under a paired protocol, and it does not support
a broad embedding-learning claim. See the raw JSON result.

### P231: using a tiny underfit baseline to generalize about an architecture

**Trap.** Treating a low-capacity baseline's failure on one task as evidence
that its model family is inferior, or using it to support a competing
architecture's general advantage.

**Evidence.** In the Phase 8 order-task comparison, a 44-parameter, one-layer
causal Transformer reached 0.505 training and 0.507 test accuracy, while a
52-parameter GRU and 31–47 parameter signature feature models reached
near-perfect accuracy. This only shows that the tested tiny Transformer
configuration failed under the fixed protocol.

**Control.** Report exact sizes and task budget. Treat the result as one
capacity point. Use a separate validation split and a predeclared size sweep
before drawing model-family conclusions. Do not tune against the test set.
See `PHASE8_FAIR_COMPARISON.md` and its raw JSON result.

### P237: stale build metadata can reinclude excluded private files

**Trap.** Assuming that removing a private file from `MANIFEST.in` is enough
to exclude it from a source distribution while reusing an old generated
setuptools source list.

**Evidence.** The first local source-distribution build after removing the
manifest entry still copied the local internal instructions because the
ignored `kskbl_research.egg-info/SOURCES.txt` retained a stale entry. After
regenerating that file, rebuilding, and inspecting the archive, the new source
distribution excluded the instructions and included `README.zh-CN.md`. The
archive remained a local validation artifact and was not distributed.

**Control.** Regenerate build metadata after changing the manifest. Before
publishing a source archive, build from a clean tracked tree and inspect its
contents for files that must remain private.

### P238: treating enabled Zenodo integration as a completed deposit

**Trap.** Assuming that enabling GitHub-to-Zenodo archiving or seeing a release
event in Zenodo means a DOI record was successfully created.

**Evidence.** The `v0.0.1` release appeared in Zenodo's version list with a
failed status and the error `Citation metadata load failed`. No automatic DOI
record was created. A public record was created only after uploading the
GitHub tag's source ZIP manually and verifying the resulting record and DOI.
The error message does not identify the underlying metadata field or parser
cause, so the failure cause remains unknown.

**Control.** Verify the version record, uploaded files, access state, license,
and DOI on Zenodo after every release. If automatic archiving fails, preserve
the failure evidence and create a manual record from the exact tag archive.
Record whether the archive is automatic or manual; do not infer success from
the integration setting.

### P239: leaving publication metadata at the pre-release state

**Trap.** Treating release notes, citation metadata, or documentation as
automatically synchronized when a tag, release, or DOI is created.

**Evidence.** After publishing `v0.0.1`, the README, changelog, whitepaper,
documentation index, citation metadata, and release-readiness report still
contained pre-release statements such as “unreleased” and “no DOI.” The
historical tag and Zenodo archive remain immutable snapshots, so corrections
must be made in the current branch and identified as post-release updates.

**Control.** Use a publication checklist covering the README in each language,
`CITATION.cff`, changelog, whitepaper metadata, documentation index,
reproducibility guide, release-readiness report, provenance, and research log.
Update these records after publication while retaining dated historical
statements and leaving the existing tag and DOI archive unchanged.
