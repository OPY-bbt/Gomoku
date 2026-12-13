# Gomoku Transformer 实战课程规划

## 1. 学习目标与路线

通过五子棋项目掌握 Transformer、监督学习与强化学习。先使用 PyTorch 内置 Transformer 跑通训练与对弈，再深入原理并手写实现。传统规则引擎以满足训练数据生产为目标，暂不追求复杂搜索与极致性能。

## 2. 整体课程安排

| 阶段 | 学习内容 | 当前状态 |
|---|---|---|
| P1.1 | 基础游戏引擎 | 已讲解 |
| P1.2 | 玩家抽象与自动对弈 | 已讲解 |
| P1.3 | 棋型识别系统 | 已讲解 |
| P1.4 | 规则教师（精简版） | 下一节 |
| P1.5 | 教师自我对弈 | 待开始 |
| P1.6 | 训练数据生成与持久化 | 待开始 |
| P1.7 | 数据划分与质量验证 | 待开始 |
| P1.8 | Dataset 与 DataLoader | 待开始 |
| P2 | 基于 PyTorch 构建 Transformer | 待开始 |
| P3 | 监督学习训练 | 待开始 |
| P4 | 模型评估与实际对弈 | 待开始 |
| P5 | Transformer 原理与手写实现 | 待开始 |
| P6 | 基础强化学习 | 待开始 |
| P7 | 进阶强化学习 | 待开始 |

## 3. P1：数据准备与规则教师

| 章节 | 内容 |
|---|---|
| P1.1 | Board、Rules、GameEngine |
| P1.2 | 人工对弈、玩家接口、随机玩家、自动对弈 |
| P1.3.1 | 棋型定义与分类 |
| P1.3.2 | 局部棋盘特征提取 |
| P1.3.3 | 一维棋型编码 |
| P1.3.4 | 棋型匹配算法 |
| P1.3.5 | 棋型识别器实现 |
| P1.3.6 | 棋型识别综合测试与 Benchmark |
| P1.4 | 一节完成棋型评分、攻防评估、战术优先级、落子决策及基础测试 |
| P1.5 | 教师自我对弈 |
| P1.6 | 生成并持久化棋盘与落子标签 |
| P1.7 | 按对局划分数据集、质量检查 |
| P1.8 | PyTorch Dataset、DataLoader 与批次加载 |

暂缓候选剪枝、增量计算及规则教师深度优化，待实际性能瓶颈出现后处理。

## 4. P2：PyTorch Transformer 初版

| 章节 | 内容 |
|---|---|
| P2.1 | 模型架构与 PyTorch nn.Module |
| P2.2 | 棋盘 Token 化与 Embedding |
| P2.3 | 二维位置编码 |
| P2.4 | TransformerEncoder 的使用 |
| P2.5 | Policy Head 与合法落子掩码 |
| P2.6 | 完整模型实现与前向传播测试 |

### 4.1 PyTorch 模块

| 模块 | 用途 |
|---|---|
| `nn.Module` | 定义模型 |
| `nn.Linear` | 特征投影与策略输出 |
| `nn.Embedding` | 可学习的位置编码 |
| `nn.TransformerEncoderLayer` | 单层 Transformer |
| `nn.TransformerEncoder` | 多层 Transformer |
| `nn.CrossEntropyLoss` | P3 监督学习损失函数 |

### 4.2 模型架构

```text
棋盘输入 [B, 2, 9, 9]
    ↓ Reshape + Transpose
[B, 81, 2]
    ↓ nn.Linear(2, 64)
[B, 81, 64]
    ↓ 二维位置编码
[B, 81, 64]
    ↓ nn.TransformerEncoder（4 层）
[B, 81, 64]
    ↓ nn.Linear(64, 1)
[B, 81, 1]
    ↓ Squeeze
[B, 81]
    ↓ 合法落子掩码
落子 Logits
    ↓ Softmax（推理时）
81 个位置的落子概率
```

输入采用己方棋子、对方棋子双通道，不额外输入对手最后一步。每个棋盘位置对应一个 Token，标签为 `row * 9 + col`。

### 4.3 初始超参数

| 参数 | 初始值 |
|---|---:|
| 棋盘大小 | 9×9 |
| 输入通道 | 2 |
| Token 数量 | 81 |
| d_model | 64 |
| nhead | 4 |
| head_dim | 16 |
| Transformer 层数 | 4 |
| FFN 隐藏层维度 | 256 |
| Dropout | 0.1 |
| Batch Size | 64 |
| Learning Rate | 0.001 |
| 预计参数量 | 约 20 万 |

初始硬件基线：Ryzen 9 9950X，CPU 训练。超参数为暂定值，尚未经过训练验证。

## 5. P3–P4：监督学习与模型评估

P3 完成监督学习训练流程；P4 完成模型评估、推理及实际对弈。目标是让模型能够合法落子，并显著优于随机玩家。

## 6. P5：Transformer 原理与手写实现

| 章节 | 内容 |
|---|---|
| P5.1 | 线性变换与矩阵乘法 |
| P5.2 | Query、Key、Value |
| P5.3 | Self-Attention |
| P5.4 | Scaled Dot-Product Attention |
| P5.5 | Multi-Head Attention |
| P5.6 | Feed-Forward Network |
| P5.7 | Residual Connection |
| P5.8 | Layer Normalization |
| P5.9 | 手写 Transformer Block |
| P5.10 | 替换 PyTorch 内置 Transformer |
| P5.11 | 两种实现的数值一致性与性能对比 |

```text
models/
├── __init__.py
├── gomoku_transformer.py    # PyTorch 内置版
├── custom_transformer.py    # 自定义实现版
├── embedding.py
├── positional_encoding.py
├── attention.py
├── feed_forward.py
└── transformer_block.py
```

两套实现采用相同输入输出协议、训练数据与评估体系。

## 7. P6–P7：强化学习

- P6：基础强化学习，以 REINFORCE 为初步学习方向。
- P7：进阶强化学习，探索价值网络、MCTS 与自我对弈。

具体子课程待进入对应阶段时确定。

## 8. 学习里程碑

| 里程碑 | 验收成果 |
|---|---|
| M1 | 规则教师能够自主下棋 |
| M2 | 生成可用于训练的棋谱数据 |
| M3 | PyTorch Transformer 完成前向传播 |
| M4 | 完成第一次监督学习训练 |
| M5 | Transformer 能够与人类实际对弈 |
| M6 | Transformer 显著优于随机玩家 |
| M7 | 手写 Transformer 并替换内置模块 |
| M8 | 通过强化学习进一步提升棋力 |

## 9. 下一节

**P1.4 规则教师实现（精简版）。**

说明：已讲解不代表本地代码及测试全部验收通过。本规划以最新确认的课程路线为准，后续根据实操结果调整。
