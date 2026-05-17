# DocuMind

多 Agent 智能文档生成与维护流水线，基于 Claude Code 开发、Mimo API 驱动。

## 核心架构

5 个 Agent 角色分工明确，形成完整文档生命周期闭环：

| Agent | 职责 | 输入 | 输出 |
|-------|------|------|------|
| Scanner | 代码库扫描分析 | 源代码目录 | API 签名、类层次、配置项 |
| Writer | 文档生成 | 扫描报告 | README、API 文档、架构指南、变更日志 |
| Diagram | 架构图生成 | 扫描报告 | Mermaid/PlantUML 架构图、数据流图、时序图 |
| Translator | 多语言翻译 | 生成的文档 | 中英文双语文档、术语表 |
| Auditor | 文档质量审计 | 文档 + 扫描报告 | 准确性评分、完整性检查、差距报告 |

## 解决的核心痛点

**文档漂移（Documentation Drift）**：技术文档往往与代码实现脱节，人工维护效率低、遗漏率高，导致新成员上手困难、API 误用频发。DocuMind 通过 5-Agent 流水线自动化文档的生成、维护和质量保障，从源头解决文档漂移问题。

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 配置 API Key
copy .env.example .env
# 编辑 .env 填入 Mimo API Key

# 运行文档生成
python -m src.main generate ./demo/ --language zh -o documind_report.json
```

## 命令行选项

```
python -m src.main generate <codebase_path> [OPTIONS]

Options:
  -c, --context TEXT     项目上下文描述
  -l, --language TEXT    目标语言 (zh/en)，默认 zh
  -o, --output TEXT      输出文件路径，默认 documind_report.json
```

## 技术栈

- Python 3.10+
- Click (CLI)
- Rich (终端可视化)
- httpx (异步 HTTP)
- Mimo API (AI 推理)

## 项目结构

```
documind/
├── src/
│   ├── __init__.py
│   ├── config.py          # 配置管理
│   ├── main.py            # CLI 入口 & 流水线编排
│   └── agents/
│       ├── __init__.py
│       ├── base.py        # 基础 Agent 类
│       ├── scanner.py     # Agent 1: 代码库扫描
│       ├── writer.py      # Agent 2: 文档生成
│       ├── diagram.py     # Agent 3: 架构图生成
│       ├── translator.py  # Agent 4: 多语言翻译
│       └── auditor.py     # Agent 5: 质量审计
├── tests/
├── demo/
├── requirements.txt
├── .env.example
├── README.md
└── APPLICATION.md
```

## 单次运行消耗

约 300-500 万 Token
