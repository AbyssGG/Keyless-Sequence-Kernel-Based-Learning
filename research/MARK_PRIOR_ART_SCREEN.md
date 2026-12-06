# MaRK prior-art screen

## Review status

This is a scoped equation-level screen of MaRK, not a complete originality
review of the source and not a KSKBL candidate. The official arXiv v3 full
HTML and metadata were inspected on 2026-12-06. No source code, data,
figures, model weights, or reported results were copied or reproduced.

## Source

Syed Ibrahim Omer, Ginny Y. Wong, and Xiangyu Zhao, “MaRK: Markov-adapted
Recurrent Kernels for Dynamic Operator Conditioning in State Space Models,”
arXiv:2610.09092v3, revised 2026-10-18. The arXiv record lists NeurIPS 2026
as the journal reference.

## Research question

Does MaRK define an operative positive-definite kernel over ordered
sequences, or does “kernel” refer to a different object? Which parts of its
computation are relevant to a causal, Keyless sequence core?

## Mechanism inspected

MaRK conditions a frozen Hydra BERT state-space model on the diffusion
timestep. Its context map modulates the recurrence, read-in, read-out, skip,
and discretization parameters. In the paper's LPV description,
\[
\dot{x}(\tau)=A(c_t)x(\tau)+B(c_t)u(\tau),\qquad
y(\tau)=C(c_t)x(\tau)+D(c_t)u(\tau).
\]
The induced input-output Markov parameters are
\[
h_k(c_t)=C'(c_t)\bar A'(c_t)^k\bar B'(c_t).
\]
The work uses Hypernet, Chebyshev, and DCT context-to-parameter
parameterizations. It reports a bounded parameterization and an
Affine-Quadratic Stability certificate for its diagonal recurrence, plus
synthetic LPV recovery and diffusion-model experiments. These are
source-reported claims; this review does not independently re-prove or
reproduce them.

## Meaning of “kernel”

The reviewed paper uses “kernel” for at least three related but distinct
objects:

1. The context-to-operator Hypernet, Chebyshev, and DCT adapter
   parameterizations. These generate bounded SSM parameter modulations.
   The inspected equations do not define a symmetric positive-definite
   function on pairs of sequence prefixes.
2. The Markov parameter sequence, also described as the input-output memory
   kernel of the SSM. This is a lag-indexed system response
   \(C'\bar A'^k\bar B'\), not a Gram function on sequence examples.
3. The CART training objective uses a symmetric geometric weighting over
   token positions and visible-token anchors. This weighting changes
   training loss and is not the inference-time recurrent state update or
   prediction readout. The paper says this component follows Dream.

The same word therefore covers context parameterizations, a control-theory
impulse-response sequence, and a training-loss weighting. None satisfies
KSKBL's kernel condition without an additional, explicit PSD kernel on
ordered prefixes that materially participates in inference-time state
formation or prediction.

## Adversarial comparison with KSKBL

MaRK is relevant prior art for context-conditioned changes to SSM dynamics,
bounded operator modulation, and structured low-dimensional maps from a
continuous scheduling variable to recurrent parameters. These mechanisms
must not be renamed or imported as an independent KSKBL contribution.

The evaluated Hydra BERT backbone is bidirectional and is used for masked
diffusion. The inspected work does not specify a causal per-token streaming
learner with a complete-prefix Mercer kernel. Its scalar diffusion-time
condition is also not the current sequence token acting as a query over
historical writes. The screen finds no equation-level equivalence to K0–K18
and does not imply that the model is “Keyless” under the project's full
causal definition. The reported parameter counts, validation losses,
stability certificate, and systems measurements were not reproduced.

## Disposition

Classification: adjacent prior art for context-conditioned SSM operator
modulation and a terminology boundary for “kernel”; not a KSKBL core under
the repository's operational Kernel-Based and causal Sequence requirements.
This is not an assessment of the paper's overall originality or a global
novelty conclusion. No KSKBL candidate is admitted. Human review is pending.
See P215, FOUNDATIONS.md, and the cross-indexed records.
