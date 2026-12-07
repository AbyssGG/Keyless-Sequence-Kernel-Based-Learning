# Algorithm and model system

## Admission contract

The project-level audit definition is in [`FOUNDATIONS.md`](FOUNDATIONS.md).
It requires an ordered-history domain, causal inference, a positive-definite
sequence-history kernel (or explicit feature map), an operative role for that
kernel in state formation/update/readout, and no query-addressed retrieval of
historical token values. These are project selection criteria, not a claim of
mathematical novelty. A candidate may use established theory if its provenance
and scope are stated.

Admission is evidence-gated. A candidate record must provide definitions and
assumptions, an equation-to-code map, a prior-art and license review, a
falsifiable learning claim, numerical/resource limits, and tests that target
its required properties. Originality review is recorded separately. Passing
implementation tests does not establish learning ability or novelty; a
mathematically admissible proposal does not become an implemented model until
its code and validation are reviewed.

## Current implementation map

| Mechanism | Current code | Mathematical / provenance scope | State and compute boundary | Status |
| --- | --- | --- | --- | --- |
| Truncated path signature | [`kskbl/core.py`](../kskbl/core.py) | Chen product for piecewise-linear increments, truncated at depth `m`; established signature feature map. Its feature inner product is PSD for a fixed path lift. | State width `sum(d**j, j=0..m)`. The per-step recurrence is `O(sum((j+1)d**j, j=0..m))` arithmetic per batch item in the explicit dense implementation. Full `forward` materializes all prefix features; `step`/`forward_chunk` permit caller-managed streaming state. | Attributed reference implementation; not an originality-approved KSKBL core. |
| Step-two log-signature | [`kskbl/logsignature.py`](../kskbl/logsignature.py) | BCH step-two log-signature coordinates; the Euclidean feature inner product is PSD on the explicit coordinates but is not the ordinary truncated-signature kernel. | State width `d + d(d-1)/2`; wedge update is quadratic in path dimension. The classifier currently restricts this feature model to depth two. | Attributed prototype; XPU forward/backward probes remain blocked. |
| Selective TensorSketch (E2) | [`kskbl/logsignature.py`](../kskbl/logsignature.py) | Exact first/area coordinates with a fixed TensorSketch projection of the symmetric second-level term. A fixed explicit feature map induces a PSD dot-product kernel; approximation error is task-, dimension-, and sketch-dependent. | State depends on path dimension and configured sketch width. Fixed sketch buffers are part of the model state dict. | Attributed experimental variant; CUDA/CPU tested, XPU probes timed out. |
| Recursive level-three TensorSketch (E4) | [`experiments/synthetic/recursive_signature3_tensorsketch.py`](../experiments/synthetic/recursive_signature3_tensorsketch.py) | Retains levels zero through two and recursively sketches level three; implementation is attributed to established recursive TensorSketch signature work. | State width `1 + d + d^2 + R`; step and chunk continuation are exposed. The exact dense level-three reference is diagnostic and has cubic path-dimension storage. | Experimental attributed variant; focused CPU/CUDA/XPU E4 checks pass, while broad XPU classifiers and numerical stress are unresolved. |

The general explicit feature-map statement is conditional: for any fixed map
`phi`, `K(u,v)=<phi(u),phi(v)>` is PSD. This fact does not show that the map
is characteristic, preserves all sequence information, is a useful learner,
or meets the project's operative sequence-kernel admission rule. In
particular, the log-signature feature kernel must not be described as equal to
the ordinary signature kernel without an applicable theorem.

K0–K18 remain rejected or diagnostic candidates under their existing review
records; K13 is an attributed prior-art baseline. E1–E4 are attributed or
experimental variants. These states are not changed by their tests passing.
See [`ORIGINALITY.md`](ORIGINALITY.md), [`PRIOR_ART.md`](PRIOR_ART.md), and
[`SIMILARITY_AUDIT.md`](SIMILARITY_AUDIT.md) for candidate-specific evidence.

## Public API and lifecycle

`KSKBLConfig` defines vocabulary size, embedding width, signature depth,
class count, optional padding token, and optional clock channel.
`KSKBLSequenceClassifier`, `LogSignatureSequenceClassifier`, and
`SelectiveTensorSketchSequenceClassifier` accept integer token IDs shaped
`[batch, length]` and optional valid lengths; they return `[batch, classes]`
logits. Variable lengths describe right-padded, nonempty sequences. The core
APIs accept floating-point path increments shaped `[batch, length, path_dim]`,
an optional state, and an optional Boolean validity mask. False mask entries
are neutral zero increments. Core `step` and `forward_chunk` let callers
retain and pass state explicitly; the sequence-classifier wrapper currently
has no generation/decode API and does not own a persistent stream session.

When a sequence classifier's parameters are stored in FP16 or BF16, the token
embedding output is promoted to FP32 before feature-state recurrence and the
linear readout is evaluated in FP32. The classifier therefore returns FP32
logits while parameter gradients retain the stored parameter dtype. This is a
specific accumulation policy, not a claim that all operations or devices have
mixed-precision parity. The registered CUDA RTX 5080 task passed FP16 and BF16
logit/gradient tolerances for all three seeds, and a CPU regression test covers
forward/backward with both parameter dtypes. Matching XPU quality/gradient
checks timed out at 90 seconds and remain unverified.

All inputs, masks, and explicit states must have compatible shapes, devices,
and dtypes. Modules can be moved with PyTorch's `.to(...)`; a caller-provided
state must be moved or recreated to match. Floating-point dtypes are accepted
at the API boundary, but C04 numerical stress has 13/20 failures against its
frozen FP64 parity tolerance. C05 initially found CUDA BF16 output-tolerance
misses in 2/3 seeds; the FP32 accumulation policy fixed the registered CUDA
FP16/BF16 task, but XPU parity remains blocked by timeouts. Do not infer
general mixed-precision support beyond the exact tested CPU and CUDA paths.

Use `state_dict` for learned weights and persistent sketch buffers. Runtime
stream states are explicit values, not registered model state; callers must
store the model configuration, input preprocessing, state type/shape, dtype,
device policy, and code revision alongside any application checkpoint. The
project does not promise cross-version serialized runtime-state compatibility.

Training is ordinary PyTorch autograd through feature cores and the readout;
the package does not provide an optimizer/trainer abstraction. The current
public models are sequence classifiers. Autoregressive language modeling,
token decoding, deployment export, and generation-cache management are not
implemented.

## Complexity and numerical interpretation

Let `B` be batch size, `L` sequence length, `d` lifted path dimension, `m`
signature depth, and `R` a sketch width. Exact signature state uses
`O(B * sum(d^j, j=0..m))` memory and each explicit Chen update uses
`O(B * sum((j+1)d^j, j=0..m))` arithmetic. Returning every prefix adds
`O(BL * sum(d^j, j=0..m))` output storage. Step-wise streaming avoids retaining
all prefixes if the caller consumes each result. Depth-three E4 state storage
is `O(B*(1+d+d^2+R))`; the current implementation uses FFT/scatter and Python
per-token loops, so operator-profiler FLOPs omit some costs and are not a
latency model. The measured shape grid is recorded in the test/experiment
index; it does not justify extrapolation to longer sequences or different
hardware.

No parallel prefix scan, fused accelerator kernel, quantized-state format,
or stable serialization format for live stream state is provided. Signature
feature width grows exponentially in depth for `d>1`; linear work in `L`
does not imply bounded memory or a long-context advantage. Numerical stress
and mixed-precision failures are recorded in `TEST_COVERAGE.md`; any future
accumulator or precision change requires a new frozen reference comparison
and regression record.

The frozen CPU TG-C04 run at `path_dim=3`, `L=256` found 13 of 20 float32
outputs/states/gradients outside elementwise `atol=1e-5`, `rtol=5e-4`
acceptance (gradient `rtol=2e-3`); all measured tensors remained finite. Most
misses were output comparisons, including scale-1 random and cancellation
paths, so the evidence does not support a general float32 parity guarantee at
that horizon. The 80-case follow-up is exploratory and does not replace the
frozen failure. Use float64 only where the selected backend and workload have
been separately validated; this repository does not currently claim a
scale/horizon-independent numerical-accuracy envelope.

## Maintenance labels

- **Reference / attributed:** exact truncated signature and step-two
  log-signature implementations used as mathematical baselines.
- **Experimental / attributed:** E2 and E4 feature compression variants.
- **Diagnostic:** code used to falsify a candidate or inspect a numerical
  property; not part of the public classifier promise.
- **Rejected / unadmitted:** candidate records that failed a proof, scope, or
  prior-art gate; historical derivations and negative results remain intact.

No implementation is labelled a stable, originality-approved KSKBL core.
The public runtime API remains small and mechanism-specific; differences in
state semantics are documented rather than erased behind a generic adapter.
