# Kernel transition state-space prior-art screen

**Review date:** 2026-12-05

**Candidate status:** No KSKBL candidate was opened.

**Conclusion:** Direct prior art for RKHS-parameterized causal state transitions and online kernel-dictionary adaptation. This is mechanism-family overlap, not complete-model equivalence to an unspecified KSKBL neural learner.

## Research question

Does an existing method already place a positive-definite kernel directly in
a causal latent-state transition, learn that transition from sequential
observations, and update it online? This question tests whether a future KSKBL
proposal could claim novelty for the broad mechanism “kernel basis evaluated
on the current state, with recursively learned transition weights.”

## Source inspected

Felipe Tobar, Petar M. Djurić, and Danilo P. Mandic, “Unsupervised
State-Space Modelling Using Reproducing Kernels,” *IEEE Transactions on
Signal Processing*, 63(19), 5210–5221 (2015),
[DOI 10.1109/TSP.2015.2448527](https://doi.org/10.1109/TSP.2015.2448527).
The [author-accepted manuscript is available from the University of
Cambridge repository](https://api.repository.cam.ac.uk/server/api/core/bitstreams/afddb867-fc94-454f-9b3e-8f4c8fd6132a/content).
The publisher DOI is included for bibliographic verification. The paper
reports a latent state-space identification and filtering method; its
reported experiments were not reproduced.

## Mathematical mechanism

The paper starts from a latent state-space model

\[
X_{t+1}=f(X_t)+W_t,\qquad Y_t=h(X_t)+V_t,
\]

where the state-transition function is unknown and the observation function
is assumed known. It represents the scalar transition function in the
reproducing kernel Hilbert space (RKHS) of a Gaussian radial basis function
(RBF) kernel by a finite dictionary of support points:

\[
f_{\mathbf a_t}(x)=\sum_{i=1}^{N_t} a_{i,t}K(s^i,x),
\qquad
X_{t+1}=f_{\mathbf a_t}(X_t)+W_t,
\qquad
Y_t=h(X_t)+V_t.
\]

The source uses the Gaussian kernel

\[
K_\sigma(u,v)=\exp\left(-\frac{\lVert u-v\rVert^2}{\sigma^2}\right),
\qquad \sigma>0,
\]

which is positive definite on the latent-state domain. The kernel
evaluations therefore participate directly
in the inference-time transition, rather than appearing only in parameter
identification or a final sequence score.

For a fixed dictionary, this expansion is algebraically a fixed-center RBF
network with a linear output layer. This identity describes the paper's
parameterization; it is not a new KSKBL result. A later proposal that only
recasts these kernel sections as neural basis units would not create a
distinct transition mechanism.

For online adaptation, the paper recursively estimates the posterior over
the time-varying mixing weights using pseudo-marginal Markov chain Monte
Carlo (MCMC) coupled to particle filtering. It tests each new maximum-
likelihood state estimate against the current dictionary using kernel
adaptive filtering sparsification criteria. If the estimate is outside the
covered region, it adds that state estimate as a new support point and
increases the coefficient dimension. Thus the dictionary is adaptive, but
the described mechanism does not impose a fixed upper bound on its size.

## KSKBL boundary analysis

| Predicate or objective | Finding |
| --- | --- |
| Causal sequence dependence | Yes. The latent transition advances from the previous latent state; observations drive filtering and model estimation. |
| Proper kernel | Yes. The paper uses a Gaussian RKHS kernel over latent states. |
| Kernel participation | Yes. The transition evaluates kernel sections at the current latent state. |
| Learning | Yes. The method estimates transition weights and latent states probabilistically from observations. |
| Project-defined Keyless condition | It passes the narrow token-address test: the dictionary contains latent-state basis locations and function coefficients, not token-indexed key/value contents retrieved by a token query. The transition does perform query-to-basis kernel evaluations, so this distinction must not be shortened to “no query-addressing of any kind.” |
| Fixed-size state objective | Not established. The online algorithm explicitly grows the support dictionary when it adds a new state estimate. Sparsification is not a proof of a uniform memory bound. |
| KSKBL neural-layer equivalence | Not established. The paper is a probabilistic latent state-space identification and filtering method, not a general trainable neural sequence block with a specified token embedding interface and neural learning objective. |
| Parallel full-sequence training and bounded-cost decoding | Not established by the screened mechanism. Its online inference is built around particle filtering and posterior sampling. |

## Direct-evaluation resource count

For the scalar transition above, direct evaluation at one state computes
\(N_t\) kernel values. Let \(d_s\) be the state dimension and \(N_p\) the
particle count. If each Gaussian
kernel distance is evaluated explicitly, this costs \(O(N_t d_s)\) arithmetic
and stores \(O(N_t d_s+N_t)\) support and coefficient values. Evaluating one
transition for \(N_p\) particles costs \(O(N_pN_t d_s)\) under the same
implementation assumption. These are direct-operation counts, not a complete
complexity theorem for the nested particle-filter and MCMC procedure; no
specialized kernel-sum approximation is assumed. Because \(N_t\) may grow,
these counts do not give a fixed per-token bound.

## Similarity disposition

This work is direct prior art for the combination of (1) a causal state
transition, (2) an RKHS expansion over support vectors, and (3) online
adaptation of the transition function and its dictionary. A future proposal
that uses this same state-domain kernel expansion and online support-vector
growth cannot claim that broad mechanism as a new KSKBL contribution.

The paper is not mathematically equivalent to an unspecified KSKBL core.
Its latent-state filtering objective, observation model, posterior inference,
particle representation, and adaptive dictionary differ from the project's
intended neural-layer setting. This is not evidence that every KSKBL design
is precluded; it raises the prior-art burden for the exact state-transition
mechanism and disallows an unqualified “first online kernel state model”
claim.

The paper's kernel is on latent states, not directly a Mercer kernel on
variable-length token histories. Its support points are model-basis centers,
not a token cache. These facts distinguish the representation but do not
erase the overlap in kernel-dependent causal state evolution.

## Research constraints

Any future candidate using an inference-time kernel must state whether its
kernel domain is the current latent state, the current token, a history, or a
pair of sequences. It must separate model-basis storage from token-history
storage and quantify whether its basis has a fixed bound. A claimed advance
over this work must identify a distinct problem or mathematical property,
such as a proved fixed-resource realization with a specified learning
objective, and compare the complete update and read equations. Merely
replacing particle inference with gradient descent, changing the kernel, or
renaming support points would not establish a distinct core mechanism.

## Limitations of this screen

This review verifies the state-transition, online posterior, and dictionary
update equations in the author-accepted manuscript. It does not reproduce
the authors' experiments, establish global priority, exhaust later work on
kernel state-space learning, or certify any KSKBL originality claim. The
existing `KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md` concerns a different
kernel-state-space model family and remains a separate source record.
