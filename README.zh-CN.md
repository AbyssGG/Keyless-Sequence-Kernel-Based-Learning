# 无键序列核学习

[English](README.md) · 简体中文

- **项目英文名称：** Keyless Sequence Kernel-Based Learning（KSKBL）
- **研发组织：** Isvik-Team

KSKBL 是一个序列建模科研项目，研究如何使用紧凑的历史表示进行因果序列学习。

> **当前状态：** 尚无候选机制通过审查并成为 KSKBL 核心算法。仓库中的
> 可运行分类器采用有明确来源的既有路径签名特征及相关变体。当前实验
> 不能证明普遍学习能力或性能优势。

## 仓库内容

- 基于 PyTorch 的序列分类原型和小规模合成实验。
- 数学推导、已有研究审查和被否决候选的记录。
- CPU、一台 NVIDIA CUDA 设备以及有限 Intel XPU 路径的测试结果。

KSKBL 不是预训练模型，也不是通用序列生成系统。仓库不包含大型模型权重。
项目尚无获准的核心算法，也尚未选择软件许可证。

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

截至 2026-12-06，记录的完整测试套件结果如下：

| 环境 | 结果 | 范围 |
| --- | --- | --- |
| CPU，PyTorch 2.15.0+cpu | 148 项通过，31 项跳过 | 跳过项为加速设备专用测试。 |
| CUDA，PyTorch 2.15.0+cu132 | 181 项通过，1 项跳过 | 在一块 NVIDIA GeForce RTX 5080 上执行。 |
| Intel XPU，PyTorch 2.15.0+xpu | 149 项通过，30 项跳过 | 仅验证截断路径签名核心。 |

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

项目尚未选择软件许可证。不要假设本仓库已获准再分发。复用前请阅读
[发布准备状态](research/RELEASE_READINESS.md)和
[贡献指南](CONTRIBUTING.md)。

草案引用元数据见 [CITATION.cff](CITATION.cff)。项目尚未获得科研 DOI。

由 Isvik-Team 开发。
