<!--
┌──────────────────────────────────────────────────────┐
│                 😺 Paper Deep Reader                 │
│        AI Skill for Claude Code / Codex / Cursor     │
│  Deep Structured Analysis of Academic Papers → HTML  │
└──────────────────────────────────────────────────────┘
-->

<h1 align="center">📄 Paper Deep Reader (文献总结)</h1>
<p align="center">
  <b>AI Skill — Deep Structured Paper Analysis → Beautiful HTML Report</b><br>
  <sub>Works with Claude Code · Codex · Cursor · Hermes · WorkBuddy · Kimi Work</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="license">
  <img src="https://img.shields.io/badge/python-≥3.8-blue" alt="python">
  <img src="https://img.shields.io/badge/output-HTML-2e86c1" alt="output">
</p>

---

**English** | [中文](#中文)

## English

### What is Paper Deep Reader?

A Claude Code / Cursor / Codex compatible AI skill that performs **deep structured analysis** of academic papers (PDF) and generates a self-contained, beautifully styled **HTML report** with embedded figures, bilingual abstract, and full research design breakdown.

### ✨ Features

- 📖 **Section-by-Section Deep Parse** — not a shallow summary; goes through every section like a scholar
- 🎨 **Beautiful CSS Styling** — gradient headers, striped tables, figure cards, blockquotes
- 🖼️ **Embedded Figures & Tables** — key figures are converted to base64 and inlined for offline viewing
- 🌐 **Bilingual Abstract** — original English abstract + complete Chinese translation
- 📊 **8-Chapter Structure** — background → methods → experiments → comparisons → figures → discussion → takeaways → summary
- 🔍 **Multi-Paper Comparison** — optional cross-paper comparative analysis with highlight tables
- 📎 **Zotero-Ready** — HTML reports can be imported as Zotero attachments
- 🔧 **PyMuPDF-Powered** — reliable text extraction + page rendering at configurable resolution

### 📋 Report Structure (8 Chapters)

| # | Chapter | Content |
|---|---------|---------|
| 0 | Quick Facts | Title, authors, journal, year, IF, abstract (EN+CN), type |
| 1 | Background & Motivation | Knowledge gap, research question, core hypothesis |
| 2 | Core Framework / Methods | Architecture overview, model design, evaluation metrics, innovations |
| 3 | Implementation & Technical Details | Data pipeline, hyperparameters, validation strategy |
| 4 | Comparison with Prior Work | Literature evolution, unique extensions, comparison table |
| 5 | Key Figures & Tables | Inline figures + detailed interpretation for each |
| 6 | Discussion | Core arguments, limitations, future directions |
| 7 | Takeaways | Implications for the field, potential follow-up research |
| 8 | Summary | Concise wrap-up of core contributions |

### 🚀 Quick Start

#### Prerequisites

- **Python ≥ 3.8**
- **PyMuPDF** (`fitz`)

```bash
pip install PyMuPDF
```

#### Install the Skill

**Claude Code:**
```bash
npx skills add Tencent/paper-deep-reader -g -y
```

**Manual Install:**
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/paper-deep-reader.git
# Copy SKILL.md to your agent's skills directory
cp paper-deep-reader/SKILL.md ~/.claude/skills/paper-deep-reader/
cp -r paper-deep-reader/scripts ~/.claude/skills/paper-deep-reader/
```

#### Usage

Just tell your AI agent:

> "详细总结这篇论文" (Summarize this paper in detail)
>
> "帮我深度解析这篇 PDF" (Deep-analyze this PDF for me)
>
> "按照文章结构详细分析这篇文献" (Analyze this paper following its original structure)

The agent will:
1. Run `scripts/extract_pdf.py` to extract text + page images
2. Read page by page, capturing every detail
3. Search for journal IF via WebSearch
4. Embed key figures as base64
5. Generate a styled HTML report

### 📁 Project Structure

```
paper-deep-reader/
├── README.md                 ← You are here
├── SKILL.md                  ← AI Skill definition (triggers, workflow, output spec)
├── LICENSE                   ← MIT License
├── CHANGELOG.md              ← Version history
├── .gitignore
└── scripts/
    └── extract_pdf.py        ← PDF preprocessor (text + page images)
```

### 🛠️ extract_pdf.py

Standalone PDF preprocessor that can be used independently of the skill:

```bash
python scripts/extract_pdf.py paper.pdf --output-dir ./output --zoom 2
```

| Option | Default | Description |
|--------|---------|-------------|
| `pdf` | (required) | Path to the PDF file |
| `--output-dir`, `-o` | `./output` | Output directory |
| `--zoom`, `-z` | `2.0` | Page image render scale |
| `--prefix`, `-p` | (PDF filename) | Output filename prefix |

### 🔤 Trigger Keywords

The skill activates on phrases like:
- "详细总结" / "深度解析" / "精细化解读"
- "按照文章结构分析"
- "Deep analysis" / "Structured summary"
- Any request for detailed paper breakdown with figures

### 🤝 Contributing

PRs welcome! Areas for contribution:
- Additional output formats (Markdown, DOCX)
- Multi-language report support
- More CSS themes
- Integration with reference managers (EndNote, Mendeley)

### 📄 License

MIT © 2025 Community

---

<a id="中文"></a>
## 中文

### 什么是 Paper Deep Reader？

一个兼容 Claude Code / Cursor / Codex 的 AI Skill，对学术论文 PDF 执行**深度结构化解析**，生成独立的、带精美 CSS 排版的 **HTML 报告**，内嵌图表、双语摘要，并完整呈现研究设计细节。

### ✨ 功能特性

- 📖 **逐节深度解析** — 非流于表面的总结；像学者一样遍历每个章节
- 🎨 **精美 CSS 排版** — 渐变标题、条纹表格、图表卡片、引用块
- 🖼️ **内嵌图表** — 核心图表转为 base64 内嵌，离线可查看
- 🌐 **中英双语摘要** — 英文摘要原文 + 完整中文翻译
- 📊 **8 章结构** — 背景→方法→实验→对比→图表解读→讨论→启示→总结
- 🔍 **多篇对比** — 可选跨文献对比分析，带高亮对比表
- 📎 **Zotero 兼容** — HTML 报告可作为附件导入 Zotero
- 🔧 **PyMuPDF 驱动** — 可靠的文本提取 + 可配置分辨率的页面渲染

### 📋 报告结构（8 章）

| # | 章节 | 内容 |
|---|------|------|
| 0 | 基本信息速览 | 标题、作者、期刊、年份、IF、摘要（中英）、文献类型 |
| 1 | 研究背景与目的 | 知识缺口、研究问题、核心假设 |
| 2 | 核心框架/研究方法 | 架构概述、模型设计、评价指标、创新点 |
| 3 | 实施与技术细节 | 数据流程、超参数、验证策略 |
| 4 | 与现有工作的对比 | 文献演进、独特扩展、对比表 |
| 5 | 关键图表解读 | 内嵌图片 + 逐图详细解读 |
| 6 | 讨论与核心观点 | 核心论点、局限性、未来方向 |
| 7 | 启示与可研究方向 | 领域影响、可能的后续研究 |
| 8 | 总结 | 全文核心贡献简洁回顾 |

### 🚀 快速开始

#### 环境依赖

- **Python ≥ 3.8**
- **PyMuPDF** (`fitz`)

```bash
pip install PyMuPDF
```

#### 安装 Skill

**Claude Code 一键安装：**
```bash
npx skills add Tencent/paper-deep-reader -g -y
```

**手动安装：**
```bash
git clone https://github.com/YOUR_USERNAME/paper-deep-reader.git
cp paper-deep-reader/SKILL.md ~/.claude/skills/paper-deep-reader/
cp -r paper-deep-reader/scripts ~/.claude/skills/paper-deep-reader/
```

#### 使用方式

直接跟 AI Agent 说：

> "详细总结这篇论文"
>
> "帮我深度解析这篇 PDF"
>
> "按照文章结构详细分析这篇文献"

Agent 将自动：
1. 运行 `scripts/extract_pdf.py` 提取文本 + 页面图片
2. 逐页阅读，捕获每个细节
3. 通过 WebSearch 查询期刊影响因子
4. 将核心图表转为 base64 内嵌
5. 生成带 CSS 美化的 HTML 报告

### 🔤 触发关键词

- "详细总结" / "深度解析" / "精细化解读"
- "按照文章结构分析"
- "Deep analysis" / "Structured summary"
- 任何要求附带图表、详细解读论文的请求

### 🤝 贡献

欢迎 PR！可贡献方向：
- 额外输出格式（Markdown、DOCX）
- 多语言报告支持
- 更多 CSS 主题
- 集成更多文献管理工具（EndNote、Mendeley）

### 📄 许可证

MIT © 2025 Community
