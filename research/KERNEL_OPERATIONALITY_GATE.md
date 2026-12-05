# Kernel operationality gate

## Purpose

This note supplements the authoritative project definitions and admission
contract in `FOUNDATIONS.md`. It derives an output-induced-kernel edge case
and sets a focused admission test for the “Kernel-Based” predicate. It is a
design constraint, not an algorithm candidate or an originality claim. It
prevents a generic recurrent predictor from being called kernel-based solely
because a positive-semidefinite (PSD) kernel can be constructed after the
predictor has already been defined.

## Representation-only kernels are vacuous

Let \(\mathcal U=\bigcup_{n\ge 0}\mathcal X^n\) be a set of finite input
prefixes. Let any deterministic recurrent model define a predictor
\(f:\mathcal U\to\mathbb R\). Define

\[
k_f(u,v)=f(u)f(v),\qquad u,v\in\mathcal U.
\]

For any finite set of prefixes \(u_1,\ldots,u_m\) and coefficients
\(a_1,\ldots,a_m\in\mathbb R\),

\[
\sum_{i,j=1}^{m}a_i a_j k_f(u_i,u_j)
=\left(\sum_{i=1}^{m}a_i f(u_i)\right)^2\ge 0.
\]

Therefore \(k_f\) is a PSD kernel of rank at most one. For a vector-valued
predictor \(F:\mathcal U\to\mathbb R^q\), the same argument gives the PSD
kernel \(k_F(u,v)=F(u)^\top F(v)\), whose rank is at most \(q\). A recurrent
state map \(s:\mathcal U\to\mathbb R^H\) likewise induces the PSD kernel
\(k_s(u,v)=s(u)^\top s(v)\), whose rank is at most \(H\).

This proves that the bare existence of a sequence kernel or a state-induced
kernel does not distinguish a model from an arbitrary recurrent predictor.
The construction is post hoc and may encode the already-computed output. It
establishes PSD, not Mercer continuity, universality, an online kernel
algorithm, or an efficient state update. Mercer continuity requires
additional domain and regularity conditions.

## Candidate admission requirements

A KSKBL candidate must satisfy all of the following before it can pass the
Kernel-Based gate:

1. **Define a sequence-level domain and lift.** Specify the ordered-prefix
   domain or explicit causal history representation, with boundary, length,
   and topology assumptions. A token kernel may be a building block, but it
   is not a sequence kernel by itself. If used, give the sequence-level
   positive-definite kernel or feature-map lift and its order semantics.
2. **Define the kernel independently of the resulting prediction.** Give
   \(k_\theta(u,v)\) or a feature map \(\phi_\theta(u)\) as part of the
   model's mathematics. The kernel may be learned jointly, but it cannot be
   introduced only as \(f_\theta(u)f_\theta(v)\) or another embedding of the
   completed output.
3. **Prove the required kernel property.** Establish symmetry and
   positive-semidefiniteness on the stated domain, or describe the weaker
   property accurately if it is not a PSD kernel. Do not use “Mercer kernel”
   without its needed topological and regularity assumptions.
4. **Show an operational dependency.** Include the sequence kernel or its
   induced feature operator explicitly in the causal state update or
   inference-time read. Give a reachable-state example where changing that
   sequence-kernel component changes the update or read while non-kernel
   parameters remain fixed. A token kernel with no sequence-level lift, or a
   kernel used only to reinterpret the final state or regularize training,
   does not establish a kernel-driven sequence mechanism.
5. **Audit the computation graph for hidden addressing.** Inspect the full
   equations and implementation, not parameter names. If the model computes
   current-prefix-to-past-item scores and uses them to retrieve token-indexed
   values, that is query-conditioned retrieval even when the score is called
   a kernel and no matrix is named “Key.” Such a mechanism does not pass the
   project's operational Keyless gate without a separately justified
   definition.
6. **Compare the operator, not the label.** Check exact equations, state
   transformations, kernel feature maps, recurrence expansions, and
   complexity against recurrent kernel machines, signature kernels and
   recurrent signature features, kernel predictive-state methods, and other
   screened prior art. A passing definition is not a novelty result.
7. **Audit feature-coordinate conjugacy.** For an injective feature map of a
   reachable recurrent state, derive the conjugated transition and readout.
   If the kernel adds only a state-coordinate change, compare the resulting
   function and learning rule with the original system before claiming a
   distinct mechanism. For a non-injective map, verify that readout and
   transition are well-defined on every feature-map fiber.

The operational dependency test supplements the corresponding requirement in
`FOUNDATIONS.md`; it does not redefine Keyless or Kernel-Based. It is
necessary, not sufficient: a kernel can genuinely affect inference and still
reproduce an existing mechanism. A signature-feature read can satisfy the
kernel dependency test when it is actually used for prediction, while still
being established signature-kernel prior art. Any claimed non-equivalence
must be scoped to the compared models and state transformations. Do not claim
universal non-representability.

## Relation to screened prior art

### Functional Wiener Filter boundary

Colburn et al.'s Functional Wiener Filter constructs a positive-semidefinite
second-moment operator over nonlinear feature-time coordinates and uses its
cross-moment projection to determine a finite-lag causal predictor. This is
an operative kernel-based learning rule, and its read is not
query-addressed retrieval of historical token contents. Its domain is a
feature-time covariance over an explicit finite history, rather than one
stand-alone Mercer function over arbitrary complete prefixes; its streaming
history is a finite raw tap buffer, not a learned compressed state. This
source occupies the broad keyless kernel-filtering direction without
establishing equivalence to a particular KSKBL recurrent model. Candidates
must compare the domain, feature lift, target alignment, stationarity
assumptions, coefficient solution, state semantics, and resources. See
`FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md`.

### Nonstationary kernel adaptation boundary

Forgetting and finite budgets in online kernel filters are established
mechanisms. The KRLS Tracker combines Bayesian kernel RLS, forgetting, and a
fixed support budget; its standard read evaluates the input against stored
support points and therefore requires a separate query-address audit. In
explicit finite history features, discounted least squares is ordinary
exponentially weighted RLS. DynaPOLK and recursive RKHS gradient methods also
occupy nonstationary kernel fitting, with different memory and addressing
semantics. These sources constrain novelty claims but do not establish that
every bounded, keyless sequence-kernel learner is known. See
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md` and P183.

### Finite LTI lag-filter boundary

A fixed finite-dimensional linear time-invariant lag response has a
classical state-space realization characterized by its Markov-parameter
Hankel rank; finite exponential mode banks are standard examples. A state
Gram kernel does not change that operator. An operative sequence-kernel
feature map can satisfy the kernel predicate while the resulting linear
filter remains within the established realization family. This is scoped to
LTI filters; nonlinear or input-dependent recurrences need separate
analysis. See `RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md` and P184.

### OHSVGP classification boundary

OHSVGP ([Chen et al., NeurIPS 2025](https://arxiv.org/html/2502.08736v4))
defines its Gaussian-process covariance on process inputs `x` and `x'`.
In its scalar time-series setting, these inputs are timestamps. The paper
does not define a scalar Mercer kernel `K(H, H')` on pairs of observed
complete histories. It nevertheless gives explicit time-varying HiPPO
interdomain functionals over the latent process history, defined by
`u_m^(t) = integral f(x) phi_m^(t)(x) dx`. Kernel cross-covariances and
inducing covariances participate in its recurrent posterior updates and
prediction. This is not merely a post-hoc Gram matrix of an already-computed
predictor.

Accordingly, the temporal online setting is direct adjacent prior art for
kernel-dependent causal history memory and meets the repository's broad
operational Keyless, Sequence, Kernel-Based, and Learning predicates by
equation-level inference. The lack of an explicit `K(H, H')` does not
exclude it from that broad prior-art category. The distinction still
matters: the paper does not define an arbitrary observed-prefix feature lift
or a scalar kernel over arbitrary observed complete sequences. Record the
kernel domain, latent-history representation, operational role, and model
class separately. This broad prior-art classification is an
equation-level inference, not a claim that the authors define KSKBL or that
OHSVGP is complete-model equivalent to a deterministic neural KSKBL learner.
See `HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

Fermanian et al. represent recurrent outputs as signature-RKHS functionals
under specific assumptions, with a discretization bound. Tino analyzes
temporal kernels induced by recurrent state-space features. Recurrent kernel
machines and recurrent signature-feature methods use kernels or kernel
features in sequence computations. These works make a state-induced kernel,
an RKHS interpretation, a recurrent update, or the word “Keyless” alone
insufficient evidence of a new core mechanism. See
`RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md`,
`ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md`, and `PRIOR_ART.md`.

An injective feature map on reachable recurrent states also admits a
conjugated update and readout with exactly the same input-output behavior.
Thus a kernel can be operational in the transformed coordinates without
adding a distinct sequence function. The finite-state proof, non-injective
quotient condition, and limits of this inference are in
`STATE_FEATURE_CONJUGACY_BOUNDARY.md`. This is a representation check, not a
claim that all kernel recurrences are coordinate changes.

Kernel mean embedding dynamics (Wang and Nüsken, 2024) and the related kernel
Fisher-Rao flow (Maurais and Marzouk, 2024) already use RKHS velocity fields
to transport particle distributions along Bayesian target paths. The 2026
PrO filtering paper adapts that family to a predictively oriented homotopy.
These methods provide adjacent prior art for a genuinely operative kernel
in online state evolution, but their domain is a latent-state posterior and
their state is a particle ensemble; they do not establish a token-history
kernel or a fixed-width neural sequence operator. Thus operational kernel
dependence is necessary for KSKBL eligibility, but far from sufficient for
a distinct sequence-learning mechanism. See
`PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md`.

## Research status

The PSD constructions above are elementary feature-map consequences and are
not claimed as original mathematics. They establish a project-specific
screening rule, not a KSKBL algorithm. At the time this note was first
written, K0–K16 remained rejected and no candidate had passed review. K17
was subsequently derived and rejected after its finite-feature transition
was matched to generalized Householder prior art. No accepted core code has
been added. K0–K17 remain Rejected; K0 remains a diagnostic baseline only.
Phases 2 and 3 remain open, and Phases 4–6 remain incomplete. See the K17
record below.

K17 tests a distinct boundary case: a token-domain Mercer feature changes an
input-conditioned state transition, so the kernel is operational, but the
finite-feature operator is a generalized Householder recurrence with direct
transition prior art. Its induced kernel on completed sequences is not an
independent learning mechanism. An exact infinite-RKHS lift does not itself
provide fixed-size state. Operationality remains necessary and is not
sufficient for novelty; see `candidates/K17/DERIVATION.md` and
`DELTAPRODUCT_PRIOR_ART_SCREEN.md`.
