# E2 area and endpoint allocation probe

## Status

Protocol and CPU experiment completed on 2026-12-06. This evaluates a narrow
engineering hypothesis for an attributed depth-two signature adaptation. It
does not test algorithm originality.

## Question

At a matched explicit-feature width, does retaining all depth-two antisymmetric
path-area coordinates exactly while TensorSketching the symmetric endpoint
term improve held-out prediction when the target depends on both components?

The question is motivated by E2's observed, dimension-dependent kernel-error
crossover. Ghanem and Finkbeiner's 2026 signature/log-signature comparison
shows that keeping the symmetric terms is not useful on every task. The probe
therefore constructs a task whose teacher score includes the symmetric
endpoint interaction and the antisymmetric area. Its result applies only to
that task family and resource protocol.

## Data-generating rule

For each dimension \(d\in\{2,4,8\}\), generate independent paths with length
\(n=6\) and increments \(\Delta_t\sim\mathcal{N}(0,I_d)\). Let
\(a=\sum_t\Delta_t\), and let \(b\in\mathbb{R}^{d(d-1)/2}\) be the standard
depth-two log-signature area vector. Sample fixed unit vectors \(u\in\mathbb{R}^d\)
and \(v\in\mathbb{R}^{d(d-1)/2}\) per paired seed. Define

\[
z_{\mathrm{sym}} =
\frac{(u^\top a)^2 - n}{\sqrt{2}n},\qquad
z_{\mathrm{area}} =
\frac{\sqrt{2}\,v^\top b}{\sqrt{n(n-1)/2}},\qquad
y=\operatorname{sign}(z_{\mathrm{sym}}+z_{\mathrm{area}}).
\]

For standard Gaussian increments, the denominators normalize the respective
term variances to one. The symmetric term is a rank-one quadratic form in the
endpoint and belongs to the depth-two symmetric signature component. The area
term changes with path order and belongs to the antisymmetric component. Thus
the teacher score includes contributions from both components rather than
testing either in isolation. The experiment will not claim that either
component is individually necessary for classifying the binary label.

For a unit vector \(u\), \(u^\top a\sim\mathcal{N}(0,n)\), so
\(\operatorname{Var}((u^\top a)^2-n)=2n^2\). For one area coordinate,
\[
b_{ij}=\frac12\sum_{s<t}
(\Delta_{s,i}\Delta_{t,j}-\Delta_{s,j}\Delta_{t,i}).
\]
Each pair summand has variance \(2\), distinct pairs have zero covariance,
and therefore \(\operatorname{Var}(b_{ij})=n(n-1)/4\). The second term is
multiplied by \(\sqrt2\), so both score components have unit variance.

## Comparisons

- Exact depth-two signature features (K13), as the full-feature reference.
- Exact symmetric endpoint-only features, to measure the endpoint component
  without path area.
- Exact step-two log-signature features (E1), which omit the symmetric
  endpoint term.
- E2 selective TensorSketch features, with all area coordinates exact.
- A whole-second-level CountSketch with the same total output width as E2.

For each dimension and sketch width \(R\in\{4,8,16,32\}\), both compressed
conditions have width \(1+d+d(d-1)/2+R\). The whole-level sketch width is
\(d(d-1)/2+R\), matching E2's total number of second-level output features.
All methods receive the same fixed paths. No trainable embedding adapts to a
sampled sketch.

## Evaluation protocol

Use paired seeds, independently generated training and test paths, and a
fixed teacher per seed. Fit a standardized linear ridge classifier using
training paths only; report per-seed training and test accuracy, test mean
squared error, and the majority-class test accuracy. Use the same
preprocessing and regularization for every feature map. Store exact source
hashes, environment metadata, all seed-level metrics, and feature dimensions
in JSON. Record the observed metric without selecting a favorable seed or
budget.

## Interpretation limits

This is a controlled feature-map probe, not a broad sequence benchmark. The
teacher is deliberately aligned with the two depth-two components under
study. It does not demonstrate open-domain learning, runtime or memory
advantage, or originality. TensorSketch, CountSketch, signatures,
log-signatures, and the decomposition into endpoint and area components are
established mathematical constructions. E2 remains an attributed adaptation
with Potential Overlap.

## Results

The experiment used 30 paired seeds for each of three path dimensions, with
512 training and 2,048 test paths per seed. The exact full-signature model
had the highest mean test accuracy at every dimension. The endpoint-only
and exact log-signature ablations scored lower than the full signature,
consistent with both terms contributing to this teacher task.

E2 minus whole-level CountSketch mean paired accuracy differences were:

| Path dimension | \(R=4\) | \(R=8\) | \(R=16\) | \(R=32\) |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 0.0576 [0.0284, 0.0867] | 0.0347 [0.0111, 0.0583] | 0.0160 [-0.0037, 0.0356] | 0.0007 [-0.0133, 0.0146] |
| 4 | 0.0908 [0.0683, 0.1134] | 0.0546 [0.0328, 0.0763] | 0.0764 [0.0490, 0.1038] | 0.0201 [0.0020, 0.0382] |
| 8 | 0.0745 [0.0635, 0.0856] | 0.0712 [0.0616, 0.0807] | 0.0758 [0.0649, 0.0868] | 0.0928 [0.0788, 0.1069] |

Bracketed intervals are nominal 95% paired t intervals over 30 seeds. The
12 intervals are unadjusted for multiple comparisons. E2 had higher mean
accuracy than the equal-width whole-level sketch at every tested setting;
at dimension 2 and widths \(R=16,32\), the interval includes zero. This is
task-aligned evidence for the allocation, not a general performance
guarantee. See the source-hashed per-seed record at
`results/area_endpoint_allocation.json` and the analysis in
`research/candidates/E2_SELECTIVE_TENSORSKETCH.md`.
