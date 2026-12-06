# Test and data index

This page separates executed checks and stored records from planned
validation. A skipped, unavailable, blocked, deferred, or timed-out path
is not a passing result.

## Recorded hardware test results

The full-suite results below were recorded on 2026-12-06 in separate
Windows environments. They cover diagnostic and attributed prototype
code; no originality-approved KSKBL core exists.

| Environment | Full suite | Scope boundary |
| --- | --- | --- |
| CPU, PyTorch 2.15.0+cpu | 148 passed, 31 skipped | Accelerator-only cases skipped. |
| CUDA, PyTorch 2.15.0+cu132, RTX 5080 | 181 passed, 1 skipped | The skipped case requires Intel XPU. |
| Intel XPU, PyTorch 2.15.0+xpu, Intel Graphics | 149 passed, 30 skipped | CUDA-only cases skipped. |

The installed-wheel XPU forward path timed out and remains unverified.
Details: [`CUDA_VALIDATION.md`](../research/CUDA_VALIDATION.md),
[`XPU_VALIDATION.md`](../research/XPU_VALIDATION.md),
[`TEST_COVERAGE.md`](../research/TEST_COVERAGE.md), and
[`RELEASE_READINESS.md`](../research/RELEASE_READINESS.md).

## Test modules

The current tests use small generated tensors and synthetic tasks. No
external benchmark dataset is required by the test suite.

| Module | Coverage indicated by the file name |
| --- | --- |
| [test_area_endpoint_allocation.py](../tests/test_area_endpoint_allocation.py) | area endpoint allocation |
| [test_associative_recall.py](../tests/test_associative_recall.py) | associative recall |
| [test_associative_recall_one_hot.py](../tests/test_associative_recall_one_hot.py) | associative recall one hot |
| [test_constant_decay.py](../tests/test_constant_decay.py) | constant decay |
| [test_cuda_execution.py](../tests/test_cuda_execution.py) | cuda execution |
| [test_e4_fixed_onehot_compositional_recall.py](../tests/test_e4_fixed_onehot_compositional_recall.py) | e4 fixed onehot compositional recall |
| [test_e4_paired_embedding_trainability.py](../tests/test_e4_paired_embedding_trainability.py) | e4 paired embedding trainability |
| [test_e4_trainable_associative_recall.py](../tests/test_e4_trainable_associative_recall.py) | e4 trainable associative recall |
| [test_k1_finite_horizon_counterexample.py](../tests/test_k1_finite_horizon_counterexample.py) | k1 finite horizon counterexample |
| [test_k2_state_capacity.py](../tests/test_k2_state_capacity.py) | k2 state capacity |
| [test_k3_ordered_pair_witness.py](../tests/test_k3_ordered_pair_witness.py) | k3 ordered pair witness |
| [test_logsignature_core.py](../tests/test_logsignature_core.py) | logsignature core |
| [test_logsignature_model.py](../tests/test_logsignature_model.py) | logsignature model |
| [test_model_serialization.py](../tests/test_model_serialization.py) | model serialization |
| [test_phase8_comparative_evaluation.py](../tests/test_phase8_comparative_evaluation.py) | phase8 comparative evaluation |
| [test_prior_art_equivalence.py](../tests/test_prior_art_equivalence.py) | prior art equivalence |
| [test_recursive_signature3_tensorsketch.py](../tests/test_recursive_signature3_tensorsketch.py) | recursive signature3 tensorsketch |
| [test_selective_tensorsketch.py](../tests/test_selective_tensorsketch.py) | selective tensorsketch |
| [test_selective_tensorsketch_model.py](../tests/test_selective_tensorsketch_model.py) | selective tensorsketch model |
| [test_signature_core.py](../tests/test_signature_core.py) | signature core |
| [test_signature_level3_countsketch.py](../tests/test_signature_level3_countsketch.py) | signature level3 countsketch |
| [test_signature_model.py](../tests/test_signature_model.py) | signature model |
| [test_variable_length_order.py](../tests/test_variable_length_order.py) | variable length order |
| [test_xpu_execution.py](../tests/test_xpu_execution.py) | xpu execution |

## Open validation register

[`TEST_GAP_REGISTER.csv`](../research/TEST_GAP_REGISTER.csv) contains 54 groups.
The counts below preserve the register's current status labels.

| Status | Groups |
| --- | ---: |
| Blocked | 2 |
| Deferred | 3 |
| Not applicable | 5 |
| Not started | 34 |
| Unavailable on current host | 6 |
| Unverified (timeout) | 4 |

The CSV is the authoritative source for scope, acceptance criteria,
dependencies, priority, and planned paths. The
[`test execution workflow`](../research/TEST_EXECUTION_WORKFLOW.md)
describes how to run and record them.

None of the 52 distinct planned output files currently exists under `results/test_gaps/`. These are unrun outputs, not failed tests, and no empty placeholders were created.

| ID | Category | Test item | Priority | Status | Planned output |
| --- | --- | --- | --- | --- | --- |
| TG-C01 | Correctness | Batch-size sweep | P0 | Not started | results/test_gaps/shape_sweep.json |
| TG-C02 | Correctness | Hidden-width sweep | P0 | Not started | results/test_gaps/shape_sweep.json |
| TG-C03 | Correctness | Long-sequence sweep | P0 | Not started | results/test_gaps/shape_sweep.json |
| TG-C04 | Correctness | Magnitude and numerical-stress suite | P0 | Not started | results/test_gaps/numerical_stress.json |
| TG-C05 | Correctness | Mixed-precision quality and gradient parity | P1 | Not started | results/test_gaps/mixed_precision.json |
| TG-C06 | Correctness | Full-versus-chunk gradient equivalence | P0 | Not started | results/test_gaps/chunk_gradient_equivalence.json |
| TG-C07 | Correctness | Accelerator invalid-input and mask behavior | P1 | Not started | results/test_gaps/accelerator_input_validation.json |
| TG-P01 | Performance | Compiled execution and compile-time measurement | P1 | Blocked | results/test_gaps/compiled_performance.json |
| TG-P02 | Performance | FLOPs estimate or profiler record | P1 | Not started | results/test_gaps/flops.json |
| TG-P03 | Performance | Energy measurement | P2 | Blocked | results/test_gaps/energy.json |
| TG-P04 | Performance | Optimized PyTorch SDPA Transformer baseline | P1 | Not started | results/test_gaps/baselines/sdpa_transformer.json |
| TG-P05 | Performance | Mamba baseline | P1 | Not started | results/test_gaps/baselines/mamba.json |
| TG-P06 | Performance | Mamba-2 baseline | P1 | Not started | results/test_gaps/baselines/mamba2.json |
| TG-P07 | Performance | RWKV baseline | P1 | Not started | results/test_gaps/baselines/rwkv.json |
| TG-P08 | Performance | RetNet baseline | P1 | Not started | results/test_gaps/baselines/retnet.json |
| TG-P09 | Performance | Average Attention Network baseline | P1 | Not started | results/test_gaps/baselines/average_attention.json |
| TG-P10 | Performance | Equal-parameter comparison | P1 | Not started | results/test_gaps/equal_parameters.json |
| TG-P11 | Performance | Equal-compute comparison | P1 | Not started | results/test_gaps/equal_compute.json |
| TG-P12 | Performance | Equal-quality comparison | P1 | Not started | results/test_gaps/equal_quality.json |
| TG-P13 | Performance | Training-throughput shape sweep | P1 | Not started | results/test_gaps/training_throughput.json |
| TG-P14 | Performance | Inference-throughput shape sweep | P1 | Not started | results/test_gaps/inference_throughput.json |
| TG-P15 | Performance | Training and activation-memory sweep | P1 | Not started | results/test_gaps/memory_sweep.json |
| TG-L01 | Learning | Sequence Copy | P1 | Not started | results/test_gaps/sequence_copy.json |
| TG-L02 | Learning | Selective Copy | P1 | Not started | results/test_gaps/selective_copy.json |
| TG-L03 | Learning | Delayed Recall | P1 | Not started | results/test_gaps/delayed_recall.json |
| TG-L04 | Learning | Long-range dependency | P1 | Not started | results/test_gaps/long_range_dependency.json |
| TG-L05 | Learning | State tracking | P1 | Not started | results/test_gaps/state_tracking.json |
| TG-L06 | Learning | Information retrieval | P1 | Not started | results/test_gaps/information_retrieval.json |
| TG-L07 | Learning | Synthetic language modeling | P2 | Not applicable | results/test_gaps/synthetic_language_modeling.json |
| TG-A01 | Ablation | Mechanism-removal ablations | P1 | Not started | results/test_gaps/ablations/mechanism_removal.json |
| TG-A02 | Ablation | State-dimension ablation | P1 | Not started | results/test_gaps/ablations/state_dimension.json |
| TG-A03 | Ablation | Parameter-count ablation | P1 | Not started | results/test_gaps/ablations/parameter_count.json |
| TG-A04 | Ablation | Initialization ablation | P2 | Not started | results/test_gaps/ablations/initialization.json |
| TG-A05 | Ablation | Sequence-length ablation | P1 | Not started | results/test_gaps/ablations/sequence_length.json |
| TG-H01 | Hardware | Intel XPU log-signature core | P1 | Unverified (timeout) | results/test_gaps/xpu/log_signature.json |
| TG-H02 | Hardware | Intel XPU E2 selective TensorSketch | P1 | Unverified (timeout) | results/test_gaps/xpu/e2.json |
| TG-H03 | Hardware | Intel XPU E4 recursive TensorSketch | P1 | Unverified (timeout) | results/test_gaps/xpu/e4.json |
| TG-H04 | Hardware | Intel XPU classifiers | P1 | Unverified (timeout) | results/test_gaps/xpu/classifiers.json |
| TG-H05 | Hardware | Intel XPU mixed precision | P1 | Not started | results/test_gaps/xpu/mixed_precision.json |
| TG-H06 | Hardware | Intel XPU long-sequence performance and memory | P2 | Not started | results/test_gaps/xpu/performance.json |
| TG-H07 | Hardware | ROCm backend | P2 | Unavailable on current host | results/test_gaps/platforms/rocm.json |
| TG-H08 | Hardware | Apple MPS backend | P2 | Unavailable on current host | results/test_gaps/platforms/mps.json |
| TG-H09 | Hardware | Linux platform | P2 | Unavailable on current host | results/test_gaps/platforms/linux.json |
| TG-H10 | Hardware | macOS platform | P2 | Unavailable on current host | results/test_gaps/platforms/macos.json |
| TG-H11 | Hardware | Intel discrete GPU | P2 | Unavailable on current host | results/test_gaps/platforms/intel_discrete_gpu.json |
| TG-H12 | Hardware | Second NVIDIA GPU | P2 | Unavailable on current host | results/test_gaps/platforms/second_nvidia.json |
| TG-G01 | Generation | Prefill latency | P3 | Not applicable | results/test_gaps/generation/prefill.json |
| TG-G02 | Generation | Token decode latency | P3 | Not applicable | results/test_gaps/generation/decode.json |
| TG-G03 | Generation | Inference-state/cache memory | P3 | Not applicable | results/test_gaps/generation/state_memory.json |
| TG-G04 | Generation | Time to first token | P3 | Not applicable | results/test_gaps/generation/ttft.json |
| TG-D01 | Deployment | OpenVINO export and inference | P3 | Deferred | results/test_gaps/deployment/openvino.json |
| TG-D02 | Deployment | ONNX export and inference | P3 | Deferred | results/test_gaps/deployment/onnx.json |
| TG-D03 | Deployment | Intel NPU validation | P3 | Deferred | results/test_gaps/deployment/intel_npu.json |
| TG-R01 | Reproducibility | Clean-commit benchmark replay | P1 | Not started | results/test_gaps/reproducibility/clean_replay.json |

## Synthetic experiment scripts

Scripts are listed separately from raw results. A script name alone does
not prove that every associated configuration completed successfully.
Read the script and result metadata for the exact protocol.

| Script |
| --- |
| [area_endpoint_allocation.py](../experiments/synthetic/area_endpoint_allocation.py) |
| [associative_recall.py](../experiments/synthetic/associative_recall.py) |
| [associative_recall_one_hot.py](../experiments/synthetic/associative_recall_one_hot.py) |
| [compositional_recall_utils.py](../experiments/synthetic/compositional_recall_utils.py) |
| [e4_fixed_onehot_compositional_recall.py](../experiments/synthetic/e4_fixed_onehot_compositional_recall.py) |
| [e4_paired_embedding_trainability.py](../experiments/synthetic/e4_paired_embedding_trainability.py) |
| [e4_trainable_associative_recall.py](../experiments/synthetic/e4_trainable_associative_recall.py) |
| [lag_one.py](../experiments/synthetic/lag_one.py) |
| [logsignature_ablation.py](../experiments/synthetic/logsignature_ablation.py) |
| [phase8_accelerator_evaluation.py](../experiments/synthetic/phase8_accelerator_evaluation.py) |
| [phase8_comparative_evaluation.py](../experiments/synthetic/phase8_comparative_evaluation.py) |
| [recursive_signature3_tensorsketch.py](../experiments/synthetic/recursive_signature3_tensorsketch.py) |
| [recursive_signature3_tensorsketch_benchmark.py](../experiments/synthetic/recursive_signature3_tensorsketch_benchmark.py) |
| [run_artifacts.py](../experiments/synthetic/run_artifacts.py) |
| [selective_tensorsketch.py](../experiments/synthetic/selective_tensorsketch.py) |
| [selective_tensorsketch_sequence_order.py](../experiments/synthetic/selective_tensorsketch_sequence_order.py) |
| [sequence_order.py](../experiments/synthetic/sequence_order.py) |
| [signature_level3_countsketch.py](../experiments/synthetic/signature_level3_countsketch.py) |
| [variable_length_order.py](../experiments/synthetic/variable_length_order.py) |

## Stored experiment results

These are the current JSON files under `results/`. Each file is linked
without editing its values. Most records explicitly report a dirty
working tree; inspect the recorded commit, source hashes, seeds, and
hardware before reusing a result.

| Result file | Recorded experiment | Commit | Dirty at run |
| --- | --- | --- | --- |
| [area_endpoint_allocation.json](../results/area_endpoint_allocation.json) | area_endpoint_allocation | 0c43ab0065ec | Yes |
| [area_endpoint_allocation_pilot_10_seed.json](../results/area_endpoint_allocation_pilot_10_seed.json) | area_endpoint_allocation | 0c43ab0065ec | Yes |
| [associative_recall.json](../results/associative_recall.json) | compositional_associative_recall | 0c43ab0065ec | Yes |
| [associative_recall_one_hot.json](../results/associative_recall_one_hot.json) | one_hot_associative_recall_capacity | 0c43ab0065ec | Yes |
| [e4_fixed_onehot_compositional_recall.json](../results/e4_fixed_onehot_compositional_recall.json) | e4_fixed_onehot_compositional_recall | 0c43ab0065ec | Yes |
| [e4_paired_embedding_trainability.json](../results/e4_paired_embedding_trainability.json) | e4_paired_embedding_trainability | 0c43ab0065ec | Yes |
| [e4_trainable_associative_recall.json](../results/e4_trainable_associative_recall.json) | e4_trainable_associative_recall | 0c43ab0065ec | Yes |
| [lag_one_cpu.json](../results/lag_one_cpu.json) | K0 constant-decay diagnostic | Not recorded | Not recorded |
| [logsignature_ablation.json](../results/logsignature_ablation.json) | depth_two_signature_vs_log_signature | 0c43ab0065ec | Yes |
| [phase8_comparative_evaluation.json](../results/phase8_comparative_evaluation.json) | phase8_variable_length_order_comparison | 0c43ab0065ec | Yes |
| [phase8_cuda_evaluation.json](../results/phase8_cuda_evaluation.json) | phase8_variable_length_order_cuda_comparison | e0676155dad0 | Yes |
| [recursive_signature3_tensorsketch.json](../results/recursive_signature3_tensorsketch.json) | recursive_signature3_tensorsketch | 0c43ab0065ec | Yes |
| [selective_tensorsketch.json](../results/selective_tensorsketch.json) | selective_tensorsketch_depth_two_signature | 0c43ab0065ec | Yes |
| [selective_tensorsketch_seed_2027.json](../results/selective_tensorsketch_seed_2027.json) | selective_tensorsketch_depth_two_signature | 0c43ab0065ec | Yes |
| [selective_tensorsketch_seed_31415.json](../results/selective_tensorsketch_seed_31415.json) | selective_tensorsketch_depth_two_signature | 0c43ab0065ec | Yes |
| [selective_tensorsketch_sequence_order.json](../results/selective_tensorsketch_sequence_order.json) | selective_tensorsketch_sequence_order | 0c43ab0065ec | Yes |
| [sequence_core_device_performance.json](../results/sequence_core_device_performance.json) | sequence_core_device_performance | e0676155dad0 | Yes |
| [signature_level3_countsketch.json](../results/signature_level3_countsketch.json) | signature_level3_countsketch_recall | 0c43ab0065ec | Yes |
| [signature_order.json](../results/signature_order.json) | signature_feature_sequence_order | 0c43ab0065ec | Yes |
| [variable_length_order.json](../results/variable_length_order.json) | variable_length_order_learning | 0c43ab0065ec | Yes |

## Other machine-readable research records

| Record |
| --- |
| [research/TEST_GAP_REGISTER.csv](../research/TEST_GAP_REGISTER.csv) |
| [research/third_party_inventory.json](../research/third_party_inventory.json) |

## Reproduction commands

Run from the repository root in the documented Python environment:

```shell
python -m pytest -q
```

See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) for environment setup.
