# 无键序列核学习

[![概念 DOI：10.5281/zenodo.24899865](https://img.shields.io/badge/Concept_DOI-10.5281%2Fzenodo.24899865-blue)](https://doi.org/10.5281/zenodo.24899865) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/) [![PyTorch 2.2+](https://img.shields.io/badge/PyTorch-2.2%2B-EE4C2C)](https://pytorch.org/)
[![ONNX deferred](https://img.shields.io/badge/ONNX-deferred-9CA3AF)](docs/TEST_DATA_INDEX.md) [![CUDA tested on one GPU](https://img.shields.io/badge/CUDA-tested%20on%201%20GPU-76B900)](docs/TEST_DATA_INDEX.md) [![Intel XPU limited verification](https://img.shields.io/badge/Intel_XPU-limited%20verification-0071C5)](docs/TEST_DATA_INDEX.md)
[![文档许可：CC BY 4.0](https://img.shields.io/badge/Docs-CC_BY_4.0-efbf00)](docs/LICENSE.md) [![科研数据：CC0 1.0](https://img.shields.io/badge/Data-CC0_1.0-lightgrey)](DATA_LICENSE.md)
[![软件许可：Apache-2.0 OR MIT](https://img.shields.io/badge/Software_license-Apache--2.0_OR_MIT-3b82f6)](pyproject.toml)

[English](README.md) · 简体中文

- **项目英文名称：** Keyless Sequence Kernel-Based Learning（KSKBL）
- **研发组织：** Isvik-Team

KSKBL 是一个序列建模科研项目，研究如何使用紧凑的历史表示进行因果序列学习。

> **当前状态：** 尚无候选机制通过审查并成为 KSKBL 核心算法。仓库中的
> 可运行分类器采用有明确来源的既有路径签名特征及相关变体。当前实验
> 不能证明普遍学习能力或性能优势。

> **项目贡献：** Isvik-Team 将 KSKBL 视为项目层面的研究框架创新：它围绕
> 因果序列学习，明确研究核化历史组织与“不通过查询寻址读取历史内容”的
> 约束组合，并持续记录数学筛查、来源归属、可复现验证和失败结果。这是对
> 本项目研究问题组织方式与审查流程的贡献；它不等于证明该研究问题在全球
> 首次出现，也不代表已有独立 KSKBL 核心算法通过原创性审查。

> **发布：** [v0.0.1 GitHub 预发布源码快照](https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning/releases/tag/v0.0.1)
> 已归档至 [Zenodo DOI 10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866)。
> Zenodo 记录包含源码，不含 wheel 安装包或模型权重。

## 仓库内容

- 基于 PyTorch 的序列分类原型和小规模合成实验。
- 数学推导、已有研究审查和被否决候选的记录。
- CPU、一台 NVIDIA CUDA 设备以及有限 Intel XPU 路径的测试结果。

KSKBL 不是预训练模型，也不是通用序列生成系统。仓库不包含大型模型权重。
目前没有独立核心算法通过项目的原创性审查。

内部研发规范保存在单独的私有仓库中，不属于本公开源码仓库或公开发行包。

## 快速开始

以下命令可在 Windows 上建立 CPU 环境：

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements-cpu.lock
.venv\Scripts\python -m pip install -e . --no-deps
```

在 Linux 或 macOS 上，将 `.venv\Scripts\python` 替换为
`.venv/bin/python`。依赖锁定文件包含固定版本的 CPU 与开发依赖。

```python
import torch

from kskbl import KSKBLConfig, KSKBLSequenceClassifier

config = KSKBLConfig(
    vocab_size=16,
    embedding_dim=8,
    signature_depth=2,
    num_classes=3,
    padding_idx=0,
)
model = KSKBLSequenceClassifier(config)

token_ids = torch.tensor([[1, 2, 3, 0], [4, 5, 0, 0]])
lengths = torch.tensor([3, 2])
logits = model(token_ids, lengths)
```

`logits` 的形状为 `[batch, num_classes]`。输入包含右侧填充时，请提供
每条序列的有效长度。测试和实验命令见
[复现指南](docs/REPRODUCIBILITY.md)。

## 验证概况

截至 2026-12-08，记录的完整测试套件结果如下：

| 环境 | 结果 | 范围 |
| --- | --- | --- |
| CPU，PyTorch 2.15.0+cpu | 148 项通过，31 项跳过 | 跳过项为加速设备专用测试。 |
| CUDA，PyTorch 2.15.0+cu132 | 181 项通过，1 项跳过 | 在一块 NVIDIA GeForce RTX 5080 上执行。 |
| 当前本机 CUDA + HIP API，Python 3.13.14 / PyTorch 2.15.0+cu132 | 184 项通过，1 项跳过 | RTX 5070 Laptop；包含 Radeon 610M 的 HIP 设备内存 smoke，Intel XPU 测试跳过。[原始输出](results/test_gaps/platforms/hip-runtime-full-suite.txt) |
| Intel XPU，PyTorch 2.15.0+xpu | 149 项通过，30 项跳过 | 仅验证截断路径签名核心。 |

HIP 设备枚举、显存分配、拷贝和 memset 测试通过；这不代表 ROCm PyTorch
可用。AMD ROCm 7.2.1 / PyTorch 在 Radeon 610M（gfx1036）上检测到 0 个设备。
详见[HIP 运行时测试记录](results/test_gaps/platforms/hip-runtime.json)。

这些测试不能证明模型质量或速度优势。已测学习与性能实验规模较小，并使用
合成数据。跳过项和硬件限制见[测试覆盖记录](research/TEST_COVERAGE.md)。

## 科研记录

- [技术白皮书](docs/WHITEPAPER.md)：数学范围、已评估原型、结果和限制。
- [文档索引](docs/INDEX.md)：工程文档、测试、实验和科研记录目录。
- [原创性审查](research/ORIGINALITY.md)与
  [已有研究登记](research/PRIOR_ART.md)：来源归属和候选结论。
- [相似性审查](research/SIMILARITY_AUDIT.md)：数学机制重叠分析。
- [踩坑索引](research/PITFALLS_INDEX.md)：已保留的问题和纠正记录。
- [发布准备状态](research/RELEASE_READINESS.md)：软件包检查和未解决的发布限制。
- [第三方说明](THIRD_PARTY_NOTICES.md)：依赖、许可记录和研究归属。

## 许可证与引用

除非文件另有说明，当前公开源码树中的 Isvik-Team 自有软件源码采用
Apache-2.0 OR MIT。许可证正文见 [`LICENSE-APACHE`](LICENSE-APACHE) 和
[`LICENSE-MIT`](LICENSE-MIT)。第一方文档继续采用 Apache-2.0 OR MIT，并额外提供
CC BY 4.0；第一方科研数据依据 CC0 1.0 奉献至公有领域。两者的适用范围分别见
[`docs/LICENSE.md`](docs/LICENSE.md)
和 [`DATA_LICENSE.md`](DATA_LICENSE.md)。第三方材料仍适用各自条款，详见
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。这些条款适用于当前公开源码树，
不适用于私有资料或此前的发行快照。

引用 v0.0.1 软件快照时，请使用版本 DOI：
[10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866)。
[概念 DOI](https://doi.org/10.5281/zenodo.24899865) 指向 Zenodo 上的最新版本。
引用元数据见 [CITATION.cff](CITATION.cff)。

GitHub 自动归档因无法读取引用元数据而失败。Zenodo 记录由 v0.0.1 GitHub
标签源码包手动创建，归档记录记载了 v0.0.1 时有效的许可（MIT）。本次后续添加的文档与数据条款不改变
已归档的 `v0.0.1` 快照。

由 Isvik-Team 开发。
