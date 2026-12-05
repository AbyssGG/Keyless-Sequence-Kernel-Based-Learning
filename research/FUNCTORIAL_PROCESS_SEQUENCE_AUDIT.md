# Functorial process models and recurrent sequence updates

## Review scope

This is a focused mathematical audit of the recurrent-model comparison in
Shanfeng Hu's *Proc-to-Spec: A Functorial Map of Network Processes*,
published in Transactions on Machine Learning Research in February 2026.
The official OpenReview PDF was inspected, including the source-category
definition, the recurrent state-update definition, Theorems 1 and 2, and
Appendix A.2–A.3. This is not a review of the full Proc-to-Spec framework,
its experiments, or its released code.

## Mechanism and claim in the source

The paper defines a graph state G and a dissipative process p: G -> G'.
Its temporal model class has an encoder Phi and a recurrent update F:

\[
z_{t+1} = F(\Phi(G_{t+1}), z_t).
\]

The paper argues that this class is generally non-functorial. For identity,
it substitutes the unchanged graph G into the recurrent update and requires
F(Phi(G), z) = z for every latent state z. For composition, it compares a
two-update path,

\[
F(\Phi(G_3), F(\Phi(G_2), z_1)),
\]

with a one-update endpoint calculation,

\[
F(\Phi(G_3), z_1).
\]

The expressions need not agree for a general recurrence. Appendix A.3
explicitly calls the direct arrow from G_1 to G_3 a morphism in its
state-pair category. The issue is therefore the scope of that endpoint
semantics, not the algebra of composing recurrent updates.

## Sequence-path composition

Let X be an observation space, Z a recurrent state space, and let each
observation x in X induce a deterministic transition T_x: Z -> Z. Let X*
be the set of finite observation words, including the empty word epsilon.
For w = x_1 ... x_n, define

\[
T_w = T_{x_n} \circ \cdots \circ T_{x_1},
\qquad T_\epsilon = \operatorname{Id}_Z.
\]

For concatenated words u and v,

\[
T_{uv} = T_v \circ T_u.
\]

This follows by splitting the ordered composition at the boundary between
u and v. Thus any deterministic recurrent update defines an action of the
free observation-word monoid on Z, or equivalently a functor from its
one-object category to the category of state maps. This statement does not
require linearity, a particular neural architecture, or a kernel. It is a
standard consequence of defining the representation of a word as the
composition of its per-observation transitions.

For example, let Z = R and T_x(z) = z + x. Starting from z = 0, processing
the two-observation word (1, 2) gives 3. Processing the one-observation word
(2) gives 2. These outputs differ, but the words are distinct processes.
The recurrent model composes the two input transitions exactly:
T_(1,2) = T_2 composed with T_1.

## What an endpoint-only process category adds

The paper explicitly uses an endpoint-only state-pair category in its
composition proof: it treats p_2 composed with p_1 as a single direct
morphism from G_1 to G_3 and represents that direct morphism with one update.
Under this choice, a state-update model factors through the category only
when its composed state maps agree for every path that the category
identifies. That is a path-independence requirement. It can be appropriate
for a physical-process model whose semantics discard sampling paths, but it
is not a general requirement of causal sequence prediction, where
intermediate observations are part of the input.

The paper's comparison assigns a single recurrent update to the direct
endpoint process and repeated updates to the observed path. Under its
state-pair category, those paths are identified as the same process. The
calculation can show that a generic RNN need not factor through that
endpoint-only category. It does not show that recurrent updates fail to
compose along their actual input paths, or that path dependence is
inappropriate for sequence prediction.

The identity argument has the same semantic distinction. The identity
morphism is a no-op, represented by the empty path and the identity state
map. Re-observing an unchanged graph is a nonempty observation event. A
sequence model may update on that event. Therefore the equation
F(Phi(G), z) = z does not follow from the ordinary definition of a recurrent
sequence model.

The phrase “for any non-trivial recurrent function” also needs a quantifier
qualification. Non-triviality does not imply inequality at every reachable
state. For T_x(z) = (1 + x)z, the transition is non-trivial for x = 1, but
z = 0 is a fixed point. Starting from z = 0, the displayed two-step and
one-step expressions agree for x_1 = 1 and any final input x_2, despite the
non-trivial transition.

## KSKBL boundary

This paper is adjacent theory about process semantics and temporal graph
models. It does not define a sequence kernel, a kernel-based learning rule,
or a keyless kernel computation. It is not a KSKBL candidate and provides no
originality claim for KSKBL.

For KSKBL, path composition alone is not an efficiency result. The composed
maps T_w may have no fixed-size representation that supports constant-cost
updates. Any parallel-scan claim still needs an explicit bounded summary
algebra and an exact action on recurrent states; see
ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md.

The defensible reading is scoped: the paper's comparison identifies a
potential mismatch between endpoint-only process semantics and
path-dependent recurrent representations. It does not establish generic
non-functoriality of recurrent sequence models. This distinction is a
screening constraint, not a new theorem or KSKBL contribution.

## Source

- Shanfeng Hu. “Proc-to-Spec: A Functorial Map of Network Processes.”
  Transactions on Machine Learning Research, February 2026.
  [Official full text](https://openreview.net/pdf?id=pT84Ii6igG).

The paper's model claims were not independently reproduced. No code, data,
or experimental results were copied or reproduced.
