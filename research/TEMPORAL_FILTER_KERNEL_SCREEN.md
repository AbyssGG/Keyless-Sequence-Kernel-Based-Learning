# K-prop temporal filter and RKHS kernel screen

## Source and access

Bingkun Liu, Paul Haider, Federico Benitez, Mihai A. Petrovici, and Walter
Senn, “K-prop: Deep Online Learning by Backpropagating Temporal Kernels,”
arXiv:2611.12530 (2026), accepted at NeurIPS 2026. The complete arXiv
HTML/PDF and the NeurIPS 2026 downloads listing were inspected. No code,
data, figures, or reported results were reproduced.

This screen checks a terminology boundary relevant to KSKBL's requirement
that its core use a mathematically specified sequence kernel. It does not
open or assess a KSKBL candidate.

## Mechanism in the source

K-prop studies online gradient propagation for feed-forward leaky neural
networks. Its temporal object is the causal exponential low-pass impulse
response
\[
g_\tau(t)=\Theta(t)\frac{1}{\tau}e^{-t/\tau},\qquad \tau>0,
\]
used in convolution, \((g_\tau*x)(t)\). The paper derives nested filters
along gradient paths and, for distinct time constants, rewrites their
composition as a linear combination of individual filters:
\[
g_{\tau_0}*\cdots*g_{\tau_m}*x
=\sum_{i=0}^{m}c_i(g_{\tau_i}*x),\qquad
c_i=\prod_{j\ne i}\frac{\tau_i}{\tau_i-\tau_j}.
\]
The learning rule propagates coefficients associated with these temporal
filter components. Its approximation moves a nonlinear activation
derivative outside a temporal filter under a slow-variation assumption.
This is a gradient-credit-assignment method for a specified leaky-network
family, not a kernel-based causal sequence-state operator.

## Mathematical kernel check

The displayed \(g_\tau\) is a causal impulse response. If one turns it into
the two-argument lag function \(k(t,s)=g_\tau(t-s)\), then for \(t=0\),
\(s=1\),
\[
k(0,1)=0,\qquad k(1,0)=\tau^{-1}e^{-1/\tau}>0.
\]
Thus this lag function is not symmetric, a necessary condition for a real
positive-definite (Mercer) kernel. The source uses “kernel” for a temporal
filter; its displayed filter is not, as written, an RKHS kernel on time
points. This does not rule out constructing a different symmetric positive-
definite function from a filter, such as an autocorrelation kernel. K-prop
does not define that different object as its method's kernel.

## Relation to KSKBL

- The work is prior art for exponential temporal-filter decomposition and
  online gradient propagation in leaky networks.
- It is not prior art for the specific notion of a Mercer/RKHS kernel
  required by the current KSKBL core definition, because the displayed
  causal lag function fails symmetry.
- It does not define an inference-time kernel-based sequence operator, a
  Keyless state update, or a next-token readout. The overlap is component
  level if a future proposal uses leaky exponential filters or gradient
  gain propagation; it is not complete-model equivalence.
- KSKBL must not claim kernel-based status from a causal filter's name.
  Any proposed filter-derived kernel must be defined separately on a stated
  domain and pass symmetry and finite-Gram positive-semidefiniteness checks.

## Adversarial conclusion

Classify K-prop as adjacent prior art for online gradient propagation through
temporal filters, not as a Mercer-kernel sequence learner. The two-point
asymmetry check is a direct falsification of the naive claim that its causal
impulse response is itself a standard RKHS kernel. It does not establish that
K-prop has no relation to every possible kernel construction. No KSKBL
candidate or originality claim follows from this screen.

For a recurrent network that uses exponential temporal weights but does not
define a Mercer kernel, see `TKRNN_PRIOR_ART_SCREEN.md`. The term “kernel” in
both papers refers to a temporal weighting or filter object; KSKBL must
separately define any positive-definite kernel used by its sequence operator.
