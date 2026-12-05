# Temporal-kernel recurrent neural network screen

## Status and scope

- **Date:** 2026-12-05.
- **Phase:** 1, prior-art investigation.
- **Candidate:** None.
- **Disposition:** Direct prior art for causal exponential temporal filtering
  in a fixed recurrent network. The temporal weighting sequence is not, by
  itself, a Mercer kernel on histories.
- **Human review:** Pending.

This screen checks the overlap between the Temporal-Kernel Recurrent Neural
Network (TKRNN) and KSKBL's sequence-state goals. It also distinguishes the
paper's use of “kernel” for a time-lag weighting rule from KSKBL's requirement
for a mathematically defined positive-definite sequence kernel.

## Primary source inspected

Ilya Sutskever and Geoffrey Hinton, “Temporal-Kernel Recurrent Neural
Networks,” *Neural Networks* 23(2), 239–243 (2010), DOI
[10.1016/j.neunet.2009.10.009](https://doi.org/10.1016/j.neunet.2009.10.009).
The author-hosted [full manuscript](https://www.cs.toronto.edu/~ilya/pubs/2008/tkrnn.pdf)
was inspected for its model equations, recurrence, learning objective, and
stated results. The reported serial-recall experiment was not reproduced.

## Mathematical mechanism

For one hidden unit `j`, the paper weights previous hidden activities by a
causal exponential sequence. In equivalent notation, define

\[
  r_t^{(j)} = \sum_{k=1}^{t} \lambda_j^{k-1} y_{t-k}^{(j)},
  \qquad 0 < \lambda_j < 1.
\]

Then

\[
  r_t^{(j)} = y_{t-1}^{(j)} + \lambda_j r_{t-1}^{(j)}.
\]

The input trace has the corresponding update

\[
  q_t^{(m)} = x_{t-1}^{(m)} + \lambda_m q_{t-1}^{(m)}.
\]

The current hidden activation is computed from learned dense weights applied
to these traces, followed by a nonlinearity. The paper rewrites its
all-past temporal connections as these leaky-integrator states so that
forward and backward passes can be computed recursively. The state width is
fixed by the number of hidden and input units, not by the sequence length.
The paper reports a serial-recall result in which a TKRNN stored 35 bits for
at least 50 timesteps; this result was not independently reproduced here.

## Kernel terminology check

The lag weights are `w_lambda(k) = lambda^(k - 1)` for positive causal lags
`k`. If they are represented as a two-argument time function
\[
  K_\lambda(t,s)=\mathbf{1}\{t>s\}\lambda^{t-s-1},
\]
then `K_lambda(t, s) != K_lambda(s, t)` whenever `t > s`. Therefore this
causal lag function is not symmetric and cannot itself be a real Mercer
kernel on time points. TKRNN uses “kernel” for the exponential temporal
weighting profile; its displayed architecture does not define a
positive-definite similarity between complete token histories or a
kernel mean embedding.

This check is deliberately scoped. It does not rule out constructing a
different symmetric positive-definite kernel from traces or impulse
responses. Such a kernel would be a separate mathematical object and is not
the TKRNN weighting rule.

## Relation to KSKBL

- **Shared mechanism components:** causal processing, fixed recurrent state,
  exponential weighting of past inputs and hidden activities, and online
  sequence prediction.
- **Substantive distinction:** TKRNN derives a recurrent network whose units
  have all-past exponential temporal connections. It does not define the
  Mercer sequence kernel required by the current KSKBL core specification.
  This is component-level prior art for leaky temporal aggregation, not
  complete-model equivalence to an unspecified KSKBL mechanism.
- **Research constraint:** a KSKBL proposal cannot claim a new sequence
  mechanism from exponential history weighting, recursive leaky traces, or
  fixed-state realization alone. It must independently define the domain and
  positive-definiteness conditions of its sequence kernel and show how that
  kernel changes the inference-time read or write operator.
- **Performance scope:** the paper's reported accuracy and memory results are
  source claims only. No comparison with current baselines was reproduced.

## Adversarial conclusion

TKRNN is relevant prior art for fixed-state exponential temporal filtering.
Its “temporal kernel” is not the Mercer kernel required by KSKBL's
Kernel-Based definition. This rules out conflating the two meanings while
preserving the genuine recurrence overlap. The screen does not classify
TKRNN as a KSKBL core, and it does not establish novelty or non-equivalence
for every possible future KSKBL design.
