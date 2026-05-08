# AI Customer Support Copilot

中文名：**AI 客服工单助手**

## 项目简介

智能客服工单处理系统，通过 NLP 管线自动完成意图分类、情绪风险判断、知识库检索及回复建议生成，辅助客服人员高效处理用户问题。

### 业务链路

```text
用户问题 → 意图识别 → 情绪判断 → 知识库检索 → 回复建议 → 优先级评分 → SQLite 入库 → Dashboard 展示
```

### 技术栈

| 模块 | 技术 |
|------|------|
| 意图分类 | 基于 TF 特征的朴素贝叶斯分类器 |
| 情绪分析 | 关键词规则 + 风险等级策略 |
| 知识库检索 | TF-IDF + 余弦相似度 |
| 中文分词 | jieba |
| 数据存储 | SQLite |
| Web UI | Gradio |

## Quick Start

```bash
pip install -r requirements.txt
```

命令行 Demo：

```bash
python run_demo.py
```

Web UI：

```bash
python app.py
```

运行测试：

```bash
python -m unittest discover
```

## 项目结构

```
├── app.py                  # Gradio Web UI
├── run_demo.py             # 命令行演示
├── requirements.txt
├── data/
│   └── knowledge_base.json # 知识库
├── support_copilot/
│   ├── classifier.py       # 意图分类器
│   ├── sentiment.py        # 情绪分析器
│   ├── retriever.py        # 知识库检索
│   ├── store.py            # SQLite 工单存储
│   ├── pipeline.py         # 主管线（编排各模块）
│   └── utils.py            # 分词工具
└── tests/
    └── test_pipeline.py    # 单元测试
```

## 设计亮点

1. **管线式架构**：各模块职责单一、可独立替换，便于升级为大模型方案。
2. **优先级策略**：结合意图类型与情绪风险自动评估工单紧急程度。
3. **可审计**：所有处理结果带政策依据，存入数据库可追溯。
4. **零外部 API 依赖**：分类、检索均在本地运行，保护数据隐私。
