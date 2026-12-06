# Phase 8 variable-length order comparison

## Research question

How do the attributed depth-two signature, log-signature, and selective
TensorSketch feature models compare with small GRU and causal Transformer
classifiers on the same variable-length order task under a similar parameter
budget and identical training data and update count?

This is a scoped comparative evaluation. It does not test algorithm
originality or establish general sequence-model performance.

## Prior-art attribution

The KSKBL-side signature, log-signature, and TensorSketch mechanisms are
established methods and remain attributed adaptations. The GRU control follows
the gated recurrent unit family introduced in Cho et al. (2014,
[arXiv:1406.1078](https://arxiv.org/abs/1406.1078)). The Transformer control
uses a compact causal `torch.nn.TransformerEncoderLayer` based on the
architecture in Vaswani et al. (2017,
[arXiv:1706.03762](https://arxiv.org/abs/1706.03762)). The code uses the
native PyTorch implementation documented for
[PyTorch 2.15](https://docs.pytorch.org/docs/2.15/generated/torch.nn.TransformerEncoderLayer.html).
No third-party model code was copied.

## Task and splits

Use the existing balanced task: each sequence has one `A`, one `B`, and
random distractors; the label is 1 when `A` precedes `B`. Lengths range from
8 through 24. Each sampled sequence is paired with its reversal. Train and
test reversal pairs are disjoint, and both splits are balanced.

Run fresh seeds 20261232, 20261233, and 20261234. Each seed has 1,024
training pairs and 512 held-out pairs. Every condition uses the identical
split for that seed.

## Model and budget controls

Compare six conditions:

| Condition | Configuration | Trainable parameters |
| --- | --- | ---: |
| Exact signature | Depth two, path dimension three | 43 |
| Log-signature | Depth two, path dimension three | 31 |
| E2 | Selective TensorSketch, R=4 | 39 |
| E2 | Selective TensorSketch, R=8 | 47 |
| GRU | Embedding dimension two, hidden dimension two | 52 |
| Causal Transformer | One layer, model dimension two, one head, feed-forward dimension two, fixed sinusoidal positions | 44 |

The Transformer uses no learned attention or feed-forward biases. Its
positional table is a fixed buffer. Parameter counts are close but not equal;
FLOPs are not matched. Each baseline has one sequence-processing layer.

Use full-batch Adam with learning rate 0.03 for 201 epochs for every model.
No condition is selected by test performance. Record loss, accuracy,
parameter count, persistent buffer bytes, training time, and derived training
throughput. Persistent buffer bytes do not measure peak activations or total
runtime memory.

## Latency protocol

Measure the complete padded-sequence classifier forward in eager PyTorch on
CPU with one thread. Use batch sizes one and 128, padded length 24, five
warm-up calls, and 31 measured calls. Report median and nearest-rank 95th
percentile latency, sequences per second, and valid tokens per second.
Compilation time is not applicable. This protocol does not measure peak
activation memory, energy, or accelerator performance.

## Scope and limitations

The order rule is simple and may saturate at perfect accuracy. Three seeds
provide limited evidence. The GRU and Transformer are compact controls rather
than tuned state-of-the-art baselines. Parameter counts are similar but
compute budgets differ. Mamba is not included because `mamba_ssm`, CUDA, and
Intel XPU are unavailable in the execution environment. No result supports a
general quality or speed ranking.

## Observed results

The fixed-seed comparison completed on CPU with Python 3.14.7, PyTorch
2.15.0+cpu, Windows 11, and an Intel Core Ultra 7 270K Plus. Each model used
one PyTorch CPU thread. The table reports trainable parameters, persistent
parameter-plus-buffer bytes, mean test accuracy across three seeds, mean
training seconds, and the mean of each seed's inference-latency medians.

| Condition | Parameters | Parameters + buffers | Mean test accuracy (population SD) | Mean training time (s) | Batch 1 median (ms) | Batch 128 median (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Exact signature | 43 | 172 B | 0.9893 (0.0152) | 8.938 | 2.885 | 3.555 |
| Log-signature | 31 | 172 B | 1.0000 (0) | 2.532 | 1.438 | 1.635 |
| E2, R=4 | 39 | 276 B | 1.0000 (0) | 4.717 | 2.806 | 3.162 |
| E2, R=8 | 47 | 308 B | 0.9997 (0.0005) | 5.088 | 2.824 | 3.199 |
| GRU | 52 | 208 B | 1.0000 (0) | 3.419 | 0.385 | 0.766 |
| Causal Transformer | 44 | 368 B | 0.5065 (0.0092) | 5.749 | 0.206 | 0.947 |

Mean train accuracy was 0.9894, 1.0000, 1.0000, 1.0000, 1.0000, and 0.5046
in the same row order. The 50% count-only baseline is appropriate because
the splits are balanced. The Transformer control did not fit the rule; its
test accuracy stayed near chance. The other models reached near-perfect
accuracy. Thus, this task gives no evidence of a KSKBL quality advantage.

On this CPU, the signature, log-signature, and E2 classifiers had higher
median latency than the GRU at both tested batch sizes. The tiny Transformer
was fastest at batch one but failed to learn the task. The numbers are
averages of per-seed medians; the raw JSON includes the corresponding p95
records. Persistent parameter and buffer bytes omit activations and
temporary tensors. No peak-memory measurement was made.

The comparison is a fair, narrow equal-data and equal-update-count study with
similar parameter counts, not an equal-FLOP or optimized-baseline result.
The Transformer and GRU are intentionally small controls, and the Transformer
is under-capacity or otherwise unsuccessful under this fixed protocol. A
larger-model comparison needs a separately specified validation protocol.
Mamba was unavailable because `mamba_ssm`, CUDA, and Intel XPU were not
installed or available. The run supports no general ranking across tasks or
hardware.

All seven recorded source hashes match the files used by the completed run.
The raw per-seed metrics, environment, parameter/buffer sizes, and latency
records are stored in `results/phase8_comparative_evaluation.json`.
