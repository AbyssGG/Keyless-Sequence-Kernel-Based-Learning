# Volterra signature prior-art screen

## Source and access

Paul P. Hager, Fabian N. Harang, Luca Pelizzari, and Samy Tindel, “The
Volterra Signature,” [arXiv:2603.04525v2](https://arxiv.org/abs/2603.04525),
revised May 21, 2026. The complete [arXiv HTML](https://arxiv.org/html/2603.04525)
was inspected, including the feature definition, exponential-kernel
state-space representation, path-kernel equation, and universality
statements. No code, data, figures, or reported results were copied or
reproduced.

## Mathematical mechanism

For a smooth path (x) and a sufficiently integrable causal temporal
response (K(t,s)), the paper defines the level-(n) Volterra signature as
the ordered iterated integral

\[
\mathrm{VSig}(x;K)^{i_1\cdots i_n,\tau}_{s,t}=
\int_{\Delta^n_{s,t}}\prod_{\ell=1}^{n}
K^{i_\ell}(r_{\ell+1},r_\ell)\,dx_{r_\ell},
\qquad r_{n+1}=\tau.
\]

The weight on an increment depends on the gap to the next vertex in the
iterated integral. The full feature is a tensor-algebra object and satisfies
a Volterra–Chen concatenation identity. In general it is not group-like and
does not have the classical signature shuffle identity.

For a finite-state temporal kernel of the form

\[
K_{A,b}^{\Lambda}(t,s)=\sum_{r=1}^{q}
(\mathbf{1}^{\top}e^{-\Lambda(t-s)}b_r)A_r,
\]

the paper represents the Volterra signature by tensor-algebra dynamics

\[
d\mathbf{Z}=-\Lambda\cdot\mathbf{Z}\,dt+
\left(1+\sum_{i=1}^{R}\mathbf{Z}^{i}\right)\otimes d(Bx_t).
\]

Here (R) is the number of temporal-kernel modes. This is a finite-mode
representation of the temporal kernel, not a finite-dimensional state over
all signature orders. Truncation at level (p) makes the tensor state finite
with dimension proportional to \(R\sum_{n=0}^{p}m^n\), which grows
exponentially in (p) for (m>1).

The paper also defines the path-feature kernel

\[
\kappa^K_{s,t}(x,y)=
\langle\mathrm{VSig}(x;K)_{0,s}^{s},
\mathrm{VSig}(y;K)_{0,t}^{t}\rangle_{\mathcal{T}^{2}},
\]

and proves that it solves a two-parameter integral equation. The response
kernel (K(t,s)) need not itself be symmetric positive definite on time
points. The induced path kernel is positive definite because it is an inner
product of explicit path features. The source establishes injectivity under
augmentation and universality under its stated conditions; linear
universality is proved for specified exponential-kernel cases, while the
general case is left open.

## Relation to KSKBL and EWS

- **Keyless and causal:** The features are constructed from ordered causal
  path history without token-addressed query-to-key retrieval. Prefix
  features and their kernel evaluation provide strong prior art for
  keyless sequence-kernel learning.
- **Direct core overlap:** A KSKBL proposal based on kernel-weighted ordered
  iterated history interactions, their Volterra–Chen update, exponential
  kernel modes in tensor state, or the induced path kernel/PDE would reuse
  this established mechanism family. Replacing the signal path with hidden
  states or discretizing the same equations does not by itself distinguish
  the core.
- **Not the same as EWS:** Bloch et al. show that EWS and the Volterra
  signature coincide at depth one for a time clock and exponential kernel
  (K(t,s)=e^{-(t-s)A}). At higher levels, EWS weights every increment by
  its distance to the terminal time, while Volterra signature weights each
  increment by its gap to the next integration vertex. EWS is group-like;
  the Volterra signature generally is not. These mechanisms must not be
  conflated or combined under an unsupported equivalence claim.
- **Scope difference:** The Volterra signature supplies a general path
  feature and path-kernel construction, not a complete finite-width neural
  next-token model with a training protocol. The paper's sequence-kernel
  machinery is still direct prior art for the intended KSKBL core; absence
  of a complete autoregressive architecture does not create novelty by
  itself.

## Adversarial conclusion

Treat kernel-weighted Volterra path features, their ordered high-order
interactions, finite-mode tensor ODE representation, induced PSD path kernel,
and kernel integral equation as occupied prior art. This is a strong
mechanism-family overlap, not complete-model equivalence to an unspecified
KSKBL architecture. No new candidate is admitted. Any future design must
define a distinct path or prefix kernel, an operative causal read/write rule,
and a task-specific property beyond Volterra signatures, EWS, signature
kernels, and the already screened recurrent kernel learners.

## References

- Hager, Paul P., Fabian N. Harang, Luca Pelizzari, and Samy Tindel. 2026.
  “The Volterra Signature.” arXiv:2603.04525v2.
  https://arxiv.org/abs/2603.04525
- Bloch, Alexandre, Benjamin Walker, Joël Mouterde, Sam Morley, Samuel N.
  Cohen, and Terry Lyons. 2026. “Extending SSMs with the Exponentially
  Weighted Signature.” arXiv:2603.19198v3.
  https://arxiv.org/abs/2603.19198
- Abi Jaber, Eduardo, and Thomas Sotnikov. 2025. “Exponentially Fading
  Memory Signatures.” arXiv:2507.03700.
  https://arxiv.org/abs/2507.03700
