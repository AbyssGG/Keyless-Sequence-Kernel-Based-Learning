# kVNN polynomial-kernel Volterra screen

## Source and access

Haoyu Yun, Hamid Krim, and Yufang Bao, “KVNN: Learnable Multi-Kernel
Volterra Neural Networks,” [arXiv:2604.15141](https://arxiv.org/abs/2604.15141)
(2026). The complete [arXiv HTML](https://arxiv.org/html/2604.15141) was
inspected. The [official NeurIPS 2026 downloads page](https://nips.cc/Downloads/2026)
lists the same authors' conference work as “kVNN: Learnable Volterra
Network Kernels.” This screen uses the arXiv equations for mathematical detail.
No code, data, figures, or reported results were reproduced.

## Mathematical mechanism

For an integer order `r >= 1`, the paper uses the homogeneous polynomial
kernel
\[
K_r(x,x')=(x^\top x')^r.
\]
Its feature representation follows from the multinomial expansion, or
equivalently from the symmetric tensor feature \(x^{\otimes r}\), so
\(K_r\) is positive semidefinite. A nonnegative weighted sum of these
order-specific kernels is also positive semidefinite. The paper's PSD
multi-kernel theorem uses squared nonnegative order weights; its learned
atom coefficients are separate expansion coefficients.

The kVNN mapping is
\[
F(x)=\sum_{r=1}^{p}\sum_{i=1}^{M_r}
  \gamma_{r,i}(x^\top w_{r,i})^r
 =\sum_{r=1}^{p}\sum_{i=1}^{M_r}
  \gamma_{r,i}K_r(x,w_{r,i}),
\]
with learned centers \(w_{r,i}\) and scalar coefficients
\(\gamma_{r,i}\). This is a finite expansion in polynomial-kernel sections
at learned centers. The paper's finite-atomic theorem states that, with a
sufficient finite set of centers, every truncated finite-dimensional
Volterra polynomial can be represented exactly. Its practical layer uses
parallel branches for different polynomial orders and instantiates second-
and third-order configurations in the reported tasks.

For fixed \(M_r\), the displayed atoms require \(O(M_r d)\) center
parameters and \(O(M_r d)\) dot-product work per input-output filter, plus
the order-dependent scalar powers and reductions; this is equation-derived,
not a measured runtime claim. The construction replaces a dense order-r
Volterra tensor by a sum of rank-one symmetric tensor terms. It does not
remove the polynomial interaction; it parameterizes that interaction with
learned atoms.

## Relation to KSKBL

- **Direct component overlap:** A KSKBL candidate whose core computes
  separate learned-center atoms \(\gamma_{r,i}(h_t^\top w_{r,i})^r\), or
  the corresponding order-wise polynomial-kernel expansion, would reuse
  kVNN's central operator. Changing the input variable from a local patch
  \(x\) to a recurrent state \(h_t\) is a domain substitution, not by
  itself a distinct kernel mechanism.
- **Keyless boundary:** The learned centers are parameter vectors, not
  token-indexed historical addresses. Thus this construction can be
  operationally keyless while still being prior art. The Keyless condition
  does not establish novelty.
- **Sequence boundary:** The paper presents polynomial Volterra filters as
  replaceable convolutional layers in image and video models. It does not
  specify a causal next-token state, a fixed-size recurrent history update,
  or a sequence-level kernel over prefixes. This is component-level overlap,
  not complete-model equivalence to KSKBL.
- **What remains unestablished:** The source's experiments and efficiency
  claims were not reproduced. This screen does not assess the global
  originality of kVNN itself or the equivalence of its complete vision/video
  models to a causal sequence learner.

## Adversarial conclusion

Treat learned-center, order-separated polynomial Volterra atoms as occupied
prior art. Do not claim novelty from the formula, the use of polynomial RKHS
sections, a finite learned center set, or parallel branches by themselves.
A future candidate must specify a causal sequence domain and state operator,
then show a falsifiable property not obtained by applying these local
Volterra atoms to an established recurrent state or by using an already
screened sequence kernel. No KSKBL candidate or originality claim follows
from this screen.
