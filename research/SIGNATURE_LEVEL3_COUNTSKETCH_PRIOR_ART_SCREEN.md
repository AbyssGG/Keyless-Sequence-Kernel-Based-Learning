# Third-order signature CountSketch prior-art screen

## Scope

This targeted screen checks the inherited mechanisms in E3, a fixed
CountSketch projection of the depth-three tensor-signature feature used only
at the linear readout. It is not an exhaustive review of all compressed
signature methods.

## Directly inherited methods

### CountSketch

CountSketch is a standard sparse randomized linear map with one signed
nonzero per input coordinate. E3 uses this established map directly on the
flattened third-level signature tensor. CountSketch is not an E3 contribution.

Source: Charikar, Chen, and Farach-Colton, “Finding Frequent Items in Data
Streams,” ICALP 2002. The project’s prior-art record cites the DOI
10.1007/3-540-45465-9_59 and distinguishes CountSketch from TensorSketch.

### Compressed signature features

Random Fourier Signature Features and KSig develop compressed or sketched
signature-kernel features. Randomized Signature Layers and related randomized
signature reservoirs provide low-dimensional signature-derived
representations with recurrent realizations. These sources establish that
projecting signature features is a known research direction. E3 does not
introduce signature projection or a randomized recurrent realization.

Sources are recorded in
SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md:

- Tóth, Oberhauser, and Szabó, “Random Fourier Signature Features,” SIAM
  Journal on Mathematics of Data Science, DOI 10.1137/23M1620478.
- Tóth, Dela Cruz, and Oberhauser, “A User's Guide to KSig,” arXiv:2501.07145.
- Cuchiero et al., “Discrete-time signatures and randomness in reservoir
  computing,” IEEE Transactions on Neural Networks and Learning Systems,
  DOI 10.1109/TNNLS.2021.3076777.
- Compagnoni et al., “On the Effectiveness of Randomized Signatures as
  Reservoir for Learning Rough Dynamics,” arXiv:2201.00384.
- Anonymous authors, “Randomized Signature Layers for Signal Extraction in
  Time Series Data,” ICLR 2022 submission, official OpenReview PDF.

## Comparison and conclusion

E3 applies a standard CountSketch to the complete level-three tensor block
while leaving levels zero through two exact. E2 sketches only a symmetric
rank-one component of the depth-two signature and is a different feature
partition. Both inherit the general idea of compressing explicit signature
features. The inspected sources establish family-level overlap; no claim is
made that E3's block allocation or task study is globally unprecedented.

Classification: **Potential Overlap**. The project may test E3 as an
attributed engineering adaptation. Results do not change this prior-art
classification. No third-party code, data, figures, or results are used.
