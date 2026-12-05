# State-feature conjugacy boundary

## Status and scope

- **Record type:** Phase 2 mathematical screening constraint.
- **Candidate:** None; no K17 or later candidate is opened.
- **Disposition:** An injective feature change can preserve an existing
  recurrent input-output map exactly. The lemma is standard coordinate
  conjugacy, not an original KSKBL theorem.
- **Human review:** Pending.

This note strengthens the kernel-operationality gate. A kernel may enter a
recurrent computation and still contribute only a change of state
coordinates. Such an implementation can satisfy an operational dependency
test while failing to establish a distinct computation or learning method.

## Setup

Let a deterministic causal state machine be

\[
  s_{t+1}=F(s_t,x_{t+1}),\qquad y_t=G(s_t),\qquad s_0\in\mathcal S.
\]

Let \(\mathcal S_R\subseteq\mathcal S\) be its reachable state set. Suppose
\(\phi:\mathcal S_R\to\mathcal Z_R\) is a bijection onto its image. Define
the feature-coordinate transition and readout by

\[
  F_\phi(z,x)=\phi\!\left(F(\phi^{-1}(z),x)\right),\qquad
  G_\phi(z)=G(\phi^{-1}(z)),\qquad z\in\mathcal Z_R.
\]

The feature map induces the positive-semidefinite kernel

\[
  k_\phi(s,s')=\langle\phi(s),\phi(s')\rangle.
\]

## Conjugacy proposition

For every finite input sequence and each reachable time \(t\), the transformed
machine initialized at \(z_0=\phi(s_0)\) satisfies

\[
  z_t=\phi(s_t),\qquad G_\phi(z_t)=G(s_t).
\]

**Proof.** The statement holds at \(t=0\) by construction. If
\(z_t=\phi(s_t)\), then

\[
  z_{t+1}=F_\phi(z_t,x_{t+1})
  =\phi(F(\phi^{-1}(\phi(s_t)),x_{t+1}))
  =\phi(F(s_t,x_{t+1})).
\]

Thus \(z_{t+1}=\phi(s_{t+1})\). Induction proves the state identity, and
the readout definition proves equality of outputs. \(\square\)

Therefore, when the transformed transition and readout are unrestricted,
using \(k_\phi\) to represent the state does not change the sequence
function. An efficiency or learning contribution would need additional
constraints or evidence, such as a cheaper computable update, a restricted
parameterization with a proved benefit, a distinct estimation objective, or
a task-level approximation guarantee. The PSD identity alone supplies none
of these.

## Non-injective feature maps

When \(\phi\) is not injective, an exact quotient machine exists only if its
fibers respect both readout and transition. For every reachable \(s,s'\) and
token \(x\), require

\[
  \phi(s)=\phi(s')\ \Longrightarrow\ G(s)=G(s')
  \quad\text{and}\quad
  \phi(F(s,x))=\phi(F(s',x)).
\]

The first condition makes the readout well-defined on feature classes; the
second makes the next feature state independent of the chosen representative.
If either condition fails, the map merges states with different observable
behavior or different future feature states, so the quotient is not an
exact realization. An approximate quotient needs a separately specified
error metric and bound.

## Candidate-review procedure

For any candidate that applies an RKHS map or other feature map to a
recurrent state:

1. Define the reachable state domain and the feature map.
2. Check injectivity on that domain. If it fails, test the two quotient
   conditions above.
3. Derive the transformed update and readout, including their computational
   costs and any required inverse.
4. Compare the complete input-output map and learning rule with the source
   recurrence. If they are conjugate, identify a further constrained
   property before claiming a contribution.
5. Keep this analysis separate from the PSD proof and the hidden-address
   audit. These answer different questions.

The result does not imply that all kernel recurrences are coordinate changes.
Kernel expansions that add support-dependent degrees of freedom, restricted
RKHS readouts, kernel Bayes updates, or approximate feature maps need their
own comparisons. Nor does function-class equivalence alone settle whether a
different parameterization offers a measurable optimization or resource
advantage.

## Relation to screened work

Wieck-Sosa and Shalizi's predictive-state embedding gives an example where an
injective feature-state map implies an abstract conjugate transition, while
their estimator uses an RNN and does not compute that transition directly.
The relevant assumptions and distinction are recorded in
`PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`. Canonical recurrent realization
and state-space coordinate transformations are also relevant comparison
boundaries; see `CANONICAL_RECURRENT_REALIZATION_SCREEN.md` and
`PRIOR_ART.md`.

This proposition is a direct induction and no source algorithm, data,
implementation, or experimental result was copied or reproduced. It creates
no candidate and changes no originality disposition. K0–K16 remain
Rejected; Phases 2–3 remain open and Phases 4–6 remain incomplete.
