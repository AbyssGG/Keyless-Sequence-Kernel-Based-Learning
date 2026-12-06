# E3: third-order CountSketch readout

## Status

Experimental attributed adaptation; Potential Overlap. This variant is an
isolated readout experiment and is not part of the formal KSKBL core. Human
review is pending. It makes no originality or runtime claim.

## Research question

The fixed one-hot associative-recall experiment found strong held-out
performance with depth-three signature features, but the explicit feature
width is 1,111 at path dimension 10. This experiment asks whether a fixed
CountSketch of the third signature level preserves the observed task behavior
while reducing the learned linear-readout width.

The projection compresses the classifier input. The prototype still computes
and materializes the dense third-level signature, so it does not reduce core
state size, signature arithmetic, or measured inference latency.

## Mathematical definition

Let \(S^{(k)}(x)\in\mathbb{R}^{d^k}\) be the level-\(k\) tensor signature of a
token-derived path \(x\), for \(k=0,1,2,3\). For output width \(R\), draw
independent hash values \(h(j)\sim\mathrm{Uniform}\{0,\ldots,R-1\}\) and
signs \(s(j)\sim\mathrm{Uniform}\{-1,+1\}\), for
\(j\in\{0,\ldots,d^3-1\}\). Define \(P_\omega\in\mathbb{R}^{R\times d^3}\)
by

\[
P_{\omega,rj}=s(j)\,\mathbf{1}[h(j)=r].
\]

The fixed projected feature is

\[
\tilde\phi_{3,\omega}(x)=
\left(S^{(0)}(x),S^{(1)}(x),S^{(2)}(x),P_\omega S^{(3)}(x)\right).
\]

For every fixed draw \(\omega\), the induced kernel
\(\tilde K_\omega(x,y)=\langle\tilde\phi_{3,\omega}(x),
\tilde\phi_{3,\omega}(y)\rangle\) is positive semidefinite because it is an
explicit feature inner product. Independent signs and hashes give
\(\mathbb{E}_\omega[P_\omega^\top P_\omega]=I\), so the expected kernel
equals the exact depth-three signature feature kernel. This expectation is
not a per-draw error guarantee.

The feature width changes from \(1+d+d^2+d^3\) to \(1+d+d^2+R\). With
\(d=10\), four output classes, and \(R=64,128,256,512\), the readout widths
are 175, 239, 367, and 623 rather than 1,111. The corresponding linear
readout parameter counts are 704, 960, 1,472, and 2,496 rather than 4,448.

## Prior art and contribution scope

Path signatures, random projections of signature features, CountSketch, and
randomized signature sequence models are established. KSig and randomized
signature work provide direct family-level prior art. E3 is a straightforward
application of a known CountSketch to one dense signature level. Its
project-specific question is limited to whether that readout compression
retains performance on the mapping-held-out associative-recall task. No
independent sketching principle or new signature mechanism is claimed.

See SIGNATURE_LEVEL3_COUNTSKETCH_PRIOR_ART_SCREEN.md.

## Experimental protocol

- Reuse the four-key/four-value task and the three fixed mapping splits from
  the one-hot capacity diagnostic.
- Keep signature levels zero through two exact and apply an independent
  CountSketch to level three.
- Evaluate widths \(R\in\{64,128,256,512\}\), plus the exact dense
  depth-three readout as reference.
- Use one-hot frozen token embeddings and train only the linear classifier
  with 301 full-batch Adam epochs at learning rate 0.01.
- Pair data splits and initialization seeds. Derive each sketch seed from the
  recorded run seed and a fixed offset.
- Record the train-fitted count-only baseline and test-label count-only
  oracle for each split.
- Report accuracy, cross-entropy, feature width, readout parameter count,
  environment metadata, Git revision, and source hashes.
- Do not tune widths or optimization after test evaluation. Preserve every
  tested width and seed.

## Limitations

The feature projection is evaluated after the dense signature has already
been computed. The prototype therefore supports a readout-parameter
comparison, not a memory, FLOP, latency, or energy claim. There are three
mapping splits and 24 possible assignments; the result is task-specific.
Unbiasedness of the random kernel estimate does not guarantee that a fixed
projection preserves linear separability or classifier accuracy.

## Results

The CPU run used the same three mapping splits as the fixed-feature
associative-recall diagnostic. Each run used an independently seeded
CountSketch map for each width and the same classifier initialization seed
across widths.

| Condition | Feature width | Readout parameters | Test accuracy by seed | Mean ± population SD | Parameter reduction |
| --- | ---: | ---: | --- | ---: | ---: |
| Exact depth-three signature | 1,111 | 4,448 | 0.927, 0.880, 0.807 | 0.872 ± 0.049 | 0% |
| CountSketch \(R=64\) | 175 | 704 | 0.372, 0.396, 0.361 | 0.376 ± 0.015 | 84.2% |
| CountSketch \(R=128\) | 239 | 960 | 0.545, 0.451, 0.512 | 0.503 ± 0.039 | 78.4% |
| CountSketch \(R=256\) | 367 | 1,472 | 0.774, 0.651, 0.655 | 0.693 ± 0.057 | 66.9% |
| CountSketch \(R=512\) | 623 | 2,496 | 0.878, 0.849, 0.679 | 0.802 ± 0.088 | 43.9% |

The train-fitted count-only baseline scored 0.083, 0.083, and 0.000. The
test-label count-only oracle scored 0.417, 0.417, and 0.500. R=256 and R=512
exceeded that oracle on all three splits. R=128 exceeded it narrowly on all
three splits; R=64 did not.

On this task, R=512 reduced learned readout parameters by 43.9% while lowering
mean accuracy by 6.9 percentage points relative to the exact feature map.
R=256 reduced readout parameters by 66.9%, with a larger accuracy decrease.
These results show a task-specific readout-width/accuracy tradeoff for the
tested projections. They do not establish equal-budget model quality,
generalization beyond this synthetic setup, or improved execution efficiency.

The implementation computes the full depth-three signature before applying
CountSketch. It therefore does not reduce signature state, core arithmetic,
or total activation memory. The exact per-run metrics, software versions,
hardware, Git revision, and source hashes are in
results/signature_level3_countsketch.json. Tests include an exhaustive
enumeration of tiny CountSketch maps, confirming that their mean inner
product estimate matches the dense inner product.
