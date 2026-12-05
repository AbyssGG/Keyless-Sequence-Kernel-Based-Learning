# Finite-dimensional lag-filter realization screen

## Scope

This screen asks whether a finite-mode, time-invariant lag response becomes a distinct KSKBL mechanism when expressed with a sequence kernel. It covers linear time-invariant (LTI) input-output filters and their finite-dimensional state-space realizations. It does not classify nonlinear recurrences, input-dependent transitions, or every kernel sequence model.

No K19 candidate was opened. This is a Phase 1–2 design constraint, not a candidate, new theorem, global novelty finding, or human originality certification. See P184 and the related K9, weighted-automata, and discrete history-operator records.

## Problem and assumptions

Let \(u_t\in\mathbb{R}^{p}\) be an input and \(y_t\in\mathbb{R}^{q}\) an output. Consider a causal, zero-initialized, finite-dimensional LTI realization with state \(s_t\in\mathbb{R}^{m}\):

\[
s_{t+1}=As_t+Bu_t,\qquad y_t=Cs_t+Du_t.
\]

Here, \(A,B,C,D\) are constant matrices of compatible dimensions. The question is whether the long-lag response in this class requires unbounded state, and whether finite-dimensional lag modes define a new mechanism.

## Realization calculation

The impulse-response (Markov-parameter) matrices are

\[
\Gamma_0=D,\qquad \Gamma_\ell=CA^{\ell-1}B\quad(\ell\geq 1).
\]

Define the infinite block Hankel matrix from the strictly proper response:

\[
\mathcal{H}_{i,j}=\Gamma_{i+j+1},\qquad i,j\geq 0.
\]

For the stated realization,

\[
\mathcal{H}=
\begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \end{bmatrix}
\begin{bmatrix} B & AB & A^2B & \cdots \end{bmatrix}.
\]

Therefore \(\operatorname{rank}(\mathcal{H})\leq m\). Classical LTI realization theory establishes that, when the response has a finite realization, the rank of the infinite Hankel matrix equals the dimension of a minimal realization. Equivalently, the transfer matrix

\[
G(z)=D+zC(I-zA)^{-1}B
\]

is rational. The rank argument above is direct; the converse and minimality statement are established realization theory, not a KSKBL result.

A finite sum of exponential lag modes has a finite-dimensional diagonal realization. For example, if \(g_\ell=\sum_{j=1}^{r}a_j\rho_j^{\ell-1}\) for \(\ell\geq 1\), the scalar response has Hankel rank at most \(r\) and can be represented by \(r\) one-pole state coordinates. A fixed-order finite impulse response filter also has a shift-register realization. These are standard LTI state realizations.

## Adversarial KSKBL comparison

- A finite mode bank can be causal, fixed-state, and free of token-addressed retrieval. These properties satisfy useful engineering constraints, but they do not establish a new state transition.
- An inner product between the resulting states defines a positive semidefinite Gram kernel. If that kernel is only a post-hoc interpretation, it does not satisfy the repository's kernel-operationality gate.
- An explicit kernel feature map may enter the input, update, or read operationally. That can satisfy the semantic kernel predicate, but a resulting fixed-coefficient linear time-invariant filter remains subject to the LTI realization comparison above.
- A different optimizer or parameterization does not by itself change the realized input-output operator. A learning contribution needs its own objective, property, and prior-art comparison.
- The result does not imply that every KSKBL model is an LTI filter. It says nothing about input-dependent gates, nonlinear transitions, nonlinear reads, or their trainability.
- Approximation of a nonrational lag response by finitely many modes is an approximation problem. An error bound, stability condition, or hardware benefit must be derived and measured for the actual candidate; finite dimensionality alone proves none of these.

This screen narrows K9-like proposals that rely only on exponential modes, fixed lag coefficients, or a linear recurrent read. It does not establish complete-model equivalence between any KSKBL candidate and a general state-space model or recurrent kernel network.

## Prior art reviewed

Ho and Kalman introduced a Markov-parameter construction for minimal linear state-variable realizations. NASA's NTRS record confirms the 1966 paper and bibliographic metadata; the full original article was not available through that record. De Schutter's 2000 survey gives the finite-dimensional discrete-time realization setting and reviews Hankel-based minimal realization methods; an author-hosted institutional copy and the journal DOI record were checked.

Liang et al. (NeurIPS 2019) derive recurrent kernel models and show how memory cells, gated recurrent units, and n-gram filters connect to familiar neural sequence operations. Their equations are broader than the LTI class screened here. The project has separately screened recurrent kernel machines, learned exponential filters, and finite exponential mode banks.

## Disposition

Do not open a candidate whose only distinction is expressing a fixed LTI lag filter or finite exponential mode bank using a kernel name, a post-hoc state Gram matrix, or a new coordinate system. A future proposal may still use an LTI component, but its claimed contribution must reside in a separately defined, kernel-operative learning mechanism or a proved property not already supplied by finite-dimensional realization theory. No such mechanism was derived in this screen.

No implementation, tests, experiments, or performance measurements were made. The literature screen is targeted and non-exhaustive; human review remains pending.

## References

- B. L. Ho and R. E. Kalman. 1966. “Effective Construction of Linear State-Variable Models from Input/Output Functions.” *Regelungstechnik*, 14, 545–548. [NASA NTRS bibliographic record](https://ntrs.nasa.gov/citations/19670049337).
- Bart De Schutter. 2000. “Minimal State-Space Realization in Linear System Theory: An Overview.” *Journal of Computational and Applied Mathematics*, 121(1–2), 331–354. [DOI](https://doi.org/10.1016/S0377-0427(00)00341-1); [author-hosted institutional copy](https://www.dcsc.tudelft.nl/~bdeschutter/pub/rep/99_07.pdf).
- Kevin J. Liang, Guoyin Wang, Yitong Li, Ricardo Henao, and Lawrence Carin. 2019. “Kernel-Based Approaches for Sequence Modeling: Connections to Neural Methods.” *Advances in Neural Information Processing Systems 32*. [Official proceedings](https://proceedings.neurips.cc/paper/2019/hash/7e9e346dc5fd268b49bf418523af8679-Abstract.html); [paper PDF](https://proceedings.neurips.cc/paper_files/paper/2019/file/7e9e346dc5fd268b49bf418523af8679-Paper.pdf).
