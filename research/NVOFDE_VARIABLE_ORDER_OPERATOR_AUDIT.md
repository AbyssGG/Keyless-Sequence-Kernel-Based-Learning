# NvoFDE variable-order operator audit

## Status

- Screen: Phase 1 equation-level source audit, P193.
- Candidate status: No KSKBL candidate was opened or admitted.
- Claim scope: The variable-order Caputo derivative in Eq. (6) and the
  variable-order fractional integral equation in Eq. (7) are not generic
  inverse formulations under the displayed definitions.
- Source: Cui et al., “Neural Variable-Order Fractional Differential
  Equation Networks,” AAAI-25 (2025), official proceedings PDF, Section 3.1,
  Eqs. (4), (6), and (7).

This is an operator-equivalence check, not a review of the paper's full
experiments or a claim that its integral equation is invalid as a standalone
model. The paper itself notes that the differential and integral scenarios
differ for general time-dependent order.

## Definitions under review

For \(0<\alpha(t)<1\), the paper defines the variable-order Caputo operator

\[
({}^{C}D_0^{\alpha(t)}x)(t)
=\frac{1}{\Gamma(1-\alpha(t))}
  \int_0^t (t-s)^{-\alpha(t)}x'(s)\,ds.
\]

Its variable-order integral operator uses the order at the evaluation time
throughout that integral:

\[
(I_0^{\alpha(t)}g)(t)
=\frac{1}{\Gamma(\alpha(t))}
  \int_0^t(t-s)^{\alpha(t)-1}g(s)\,ds.
\]

For constant \(\alpha\), the standard identity
\(I_0^\alpha {}^{C}D_0^\alpha x=x-x(0)\) holds under its usual
regularity assumptions. When the order varies, the outer integral uses
\(\alpha(t)\), whereas each historical derivative value \(g(s)\) was
formed using \(\alpha(s)\). The constant-order composition identity cannot
be carried over without a separate theorem.

## Counterexample

Choose \(a\in(0,1)\), let
\(\alpha_\varepsilon(t)=a+\varepsilon t\) for sufficiently small
\(|\varepsilon|\), and set \(x(t)=t\) on \([0,1]\). Then

\[
g_\varepsilon(t)
=({}^{C}D_0^{\alpha_\varepsilon(t)}x)(t)
=\frac{t^{1-a-\varepsilon t}}
       {\Gamma(2-a-\varepsilon t)}.
\]

By construction, \(x\) solves the differential equation with forcing
\(g_\varepsilon\). If the variable-order integral were its generic inverse,
then \((I_0^{\alpha_\varepsilon(1)}g_\varepsilon)(1)\) would equal
\(x(1)-x(0)=1\). Instead, it is

\[
G(\varepsilon)=\frac{1}{\Gamma(a+\varepsilon)}
  \int_0^1(1-s)^{a+\varepsilon-1}
  \frac{s^{1-a-\varepsilon s}}
       {\Gamma(2-a-\varepsilon s)}\,ds.
\]

At \(\varepsilon=0\), the beta integral gives \(G(0)=1\). Differentiate
at zero. Let \(S\sim\operatorname{Beta}(2-a,a)\) and write
\(C=\mathbb{E}[S]=(2-a)/2\). The beta log-moment identities give

\[
\begin{aligned}
G'(0)
&=\mathbb{E}\left[-\psi(a)+\log(1-S)
  -S\log S+S\psi(2-a)\right] \\
&=-\psi(2)-C\left[\psi(3-a)-\psi(3)\right]
  +C\psi(2-a) \\
&=-\frac{a}{2}\left(\psi(2)+\frac{1}{2}\right)
=-\frac{a}{2}\left(\frac{3}{2}-\gamma\right)\ne0,
\end{aligned}
\]

where \(\psi\) is the digamma function and \(\gamma\) is Euler's
constant. Thus \(G(\varepsilon)\ne1\) for sufficiently small nonzero
\(\varepsilon\). For \(a=1/2\), the derivative is exactly
\(-\tfrac14(\tfrac32-\gamma)\), approximately \(-0.23069608\).

This disproves a general inverse identity for the displayed variable-order
operators. It does not disprove the constant-order identity or the
well-definedness of Eq. (7) as a separately specified fractional-integral
model.

## Interpretation for prior-art comparison

The paper introduces Eq. (7) as an alternative motivated by the
constant-order relation, then explicitly states that the general
time-dependent-order cases differ and that moving between the operators is
non-trivial. The counterexample is consistent with that caveat. Therefore:

- Compare the L1 discretization of the variable-order differential equation
  with that differential operator, not with Eq. (7) by assumed identity.
- Compare ABM updates for Eq. (7) as a distinct integral-equation model.
- Do not transfer an approximation, stability, or equivalence result from
  one branch to the other without a theorem for the stated order function.
- Treat the two branches as component-level related models, not as the same
  recurrence merely written in different forms.

This distinction refines the NvoFDE comparison in P192 and K9. It neither
establishes nor refutes complete-model equivalence with LOFT-RNN or KSKBL.
It supplies no sequence Mercer kernel and no positive KSKBL candidate.

## Source access and reproducibility

The official AAAI-25 paper was inspected for the variable-order Caputo
definition, the hidden-feature-conditioned differential equation, the
integral equation, and the authors' statement about general-order
non-equivalence. The derivative calculation above follows directly from
those displayed definitions and the beta and digamma identities. A
high-precision quadrature and centered-difference calculation is available
in `diagnostics/nvofde_variable_order_inverse_witness.py`; the analytic
derivative is the proof. Run it with the optional research dependency:

```shell
python -m pip install -e ".[research]"
python research/diagnostics/nvofde_variable_order_inverse_witness.py
```

The run used Python 3.14.7 and mpmath 1.3.0 at 40 decimal digits. For
\(a=1/2\), central-difference estimates at steps \(10^{-2}\), \(10^{-3}\),
and \(10^{-4}\) were approximately -0.2306776002, -0.2306958989, and
-0.2306960819. They converge to the analytic value -0.2306960838. This is
an equation-level diagnostic, not a KSKBL test or learning experiment. No
reported results, third-party code, data, or figures were reproduced or used.

## Reference

- Wenjun Cui, Qiyu Kang, Xuhao Li, Kai Zhao, Wee Peng Tay, Weihua Deng, and
  Yidong Li. “Neural Variable-Order Fractional Differential Equation
  Networks.” *Proceedings of the Thirty-Ninth AAAI Conference on Artificial
  Intelligence* (AAAI-25), 2025, Section 3.1, Eqs. (4), (6), and (7).
  [Official proceedings PDF](https://ojs.aaai.org/index.php/AAAI/article/download/33769/35924).
