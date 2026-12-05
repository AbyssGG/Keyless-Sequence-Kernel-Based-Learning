# Spectral mean flow prior-art screen

## Source and scope

Jinwoo Kim, Max Beier, Petar Bevanda, Nayun Kim, and Seunghoon Hong,
“Sequence Modeling with Spectral Mean Flows,” NeurIPS 38 (2025), DOI
[10.52202/085713-4422](https://doi.org/10.52202/085713-4422),
[official proceedings paper](https://proceedings.neurips.cc/paper_files/paper/2025/file/c03b51b0d53f9d664572ddd37a876610-Paper-Conference.pdf).
The official 37-page paper was inspected for its RKHS formulation, sequence
embedding, HMM operator decomposition, neural parameterization, learning
objective, experiments, and stated limitations. The arXiv v1 HTML was also
checked for the appendix discussion of partial-observation conditioning.
Reported experiments and the released code were not reproduced.

## Mathematical mechanism

For a fixed sequence length \(N\), the paper embeds a sequence distribution
\(\rho\) in a tensor-product RKHS:
\[
\mu_\rho=
\mathbb{E}_{X^{1:N}\sim\rho}
\left[\phi(X^1)\otimes\cdots\otimes\phi(X^N)\right]
\in\mathcal{H}^{\otimes N}.
\]
This feature map induces the product kernel
\[
k_N(x^{1:N},y^{1:N})=\prod_{n=1}^{N}k(x^n,y^n).
\]
The paper uses the tensor-product characteristic-kernel result under its
stated assumptions. This is a kernel on complete, fixed-length sequences,
not a kernel state over causal prefixes.

The authors model \(\rho\) with an HMM. Its latent transition and observation
conditional mean embedding operators are
\[
U f(z)=\mathbb{E}[f(Z^{n+1})\mid Z^n=z],\qquad
O f(z)=\mathbb{E}[\phi(X^n)\mid Z^n=z].
\]
They approximate the transition operator by a rank-\(r\) spectral expansion
\[
U=\sum_{i=1}^{r}\lambda_i h_i\otimes g_i,
\]
and use a pointwise-multiplication closure assumption for the latent RKHS to
derive a tensor-network factorization of the complete sequence mean
embedding. Their equation (3.17) contracts the sequence feature against
that factorization without materializing the \(\mathcal{H}^{\otimes N}\)
tensor. The paper states linear complexity in \(N\) and polynomial
complexity in \(r\), and reports an implementation space bound
\(O(Nr+r^2)\) for its chosen parameterization.

The generative vector field acts on an entire sequence:
\[
v_t(x^{1:N})=-\nabla_{x^{1:N}}
\left\langle\bigotimes_{n=1}^{N}\phi_t(x^n),
\mu_{p_t,t}-\mu_{\rho,t}\right\rangle.
\]
The neural model learns this field with a conditional flow-matching
objective. Sampling numerically integrates an ODE over the full
\(N\)-coordinate sequence. Here \(n\) indexes sequence positions, while
\(t\in[0,1]\) indexes generative flow time; the latter is not a token
recurrence.

## Relation to KSKBL

- **Kernel-based:** Yes, at the complete-sequence distribution level. The
  product RKHS, sequence mean embedding, and MMD vector field determine the
  model's generative objective and computation.
- **Keyless under the project definition:** The stated equations do not
  retrieve stored token contents by matching a current query to token-indexed
  addresses. This classification is an equation-level application of the
  project's operational definition, not the paper's terminology.
- **Causal next-step operator:** No. The model generates a joint sequence of
  fixed length and does not define \(y_t=A_\theta(X_{1:t})\), an
  observation-conditioned prefix update, or a streaming state/reset API.
- **Fixed recurrent state:** No. The sequence-level tensor contraction has
  controlled rank, but the generative state is a full sequence-valued ODE
  variable. A rank parameter in a tensor-network factorization is not a
  constant-size causal history state.
- **Learning target:** Unconditional time-series distribution generation
  using flow matching. This is different from causal next-observation
  prediction and cannot validate KSKBL's first-stage learning objective.

The authors identify principled conditioning on partial observations as a
limitation and suggest kernel Bayesian inference or related conditional
embedding operators as possible future directions. Those components are
established prior art; extending them does not create an originality claim by
itself.

This scope statement concerns the paper's specified parameterization and
inference procedure. A modeled joint law can, when regular conditional
distributions exist, be disintegrated into next-step conditionals. The paper
does not thereby provide an online fixed-size state realization, nor does
this audit prove that such a realization is impossible.

## Joint-law factorization does not establish bounded state

For a finite observation alphabet, any positive-probability joint sequence
law factors into causal conditionals by the chain rule. A fixed-state model
requires the additional property that the conditional law of every relevant
future block factors through a recursively updated state:
\[
P(X_{t+1:t+m}\in\cdot\mid H_t=h)
=G_{t,m}(F_t(h)),\qquad
F_{t+1}(h x)=U_t(F_t(h),x).
\]
The existence of conditional distributions does not prove this state
factorization, its finite capacity, or a low-cost update.

A simple capacity witness is the length-\(2L\) copy process: draw
\(X_{1:L}\) uniformly from \(\{0,1\}^L\), then set
\(X_{L+i}=X_i\) for \(1\le i\le L\). At time \(L\), each history
\(h\in\{0,1\}^L\) has a distinct future law \(\delta_h\); distinct
point masses have total-variation distance one. If a deterministic finite
state and decoder approximate every such future law within \(\varepsilon<
1/2\), two histories cannot share a state: the triangle inequality would
give \(1\le 2\varepsilon\). Thus at least \(2^L\) states, or \(L\) bits,
are required at that boundary. This lower bound concerns finite state count
or bit storage; it does not lower-bound the dimension of an unrestricted
real-valued state. This is an elementary instance of the generic packing
argument recorded in [K2's resource analysis](candidates/K2/RESOURCE_BOUND.md),
not a new KSKBL theorem or mechanism.

## Audit conclusion

This is strong adjacent prior art for sequence-product kernels, HMM
conditional-embedding operators, spectral factorization of sequence mean
embeddings, tensor-network contraction, and MMD/flow-matching generation.
It is not an equation-level equivalent of a causal KSKBL state operator.
Do not claim novelty from combining these components or from relabeling the
sequence-position contraction as a streaming causal update. A future
candidate must define a distinct causal task, kernel domain, prefix update,
resource budget, and falsifiable property beyond this method and established
kernel Bayesian filters. No candidate is opened by this screen.
