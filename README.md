# Patent Fill Skill - 专利材料自动填充工具

> 从已有材料中提取技术方案，自动填充到专利模板中，生成可交付的技术交底书。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)

---

## 目录

- [功能特性](#功能特性)
- [安装步骤](#安装步骤)
- [快速开始](#快速开始)
- [完整使用流程](#完整使用流程)
- [脚本详解](#脚本详解)
- [模板编写指南](#模板编写指南)
- [使用场景](#使用场景)
- [高级功能](#高级功能)
- [示例文件](#示例文件)
- [项目结构](#项目结构)
- [常见问题](#常见问题)
- [贡献指南](#贡献指南)
- [License](#license)

---

## 功能特性

| 功能 | 说明 | 支持格式 |
|------|------|----------|
| **多格式输入** | 支持多种文档格式作为输入材料 | .md / .docx / .pdf / 代码目录 |
| **自定义模板** | 使用 `{{字段名}}` 占位符，支持默认值 | .md / .docx |
| **智能提取** | 从材料中自动识别技术方案、创新点、实施例 | - |
| **自动填充** | 将提取内容映射到模板对应字段 | - |
| **国知局查新** | 生成检索关键词，对比现有技术 | - |
| **双格式输出** | 同时生成便于编辑和提交的文档 | .md / .docx |
| **创新规避** | 分析创新点，提供规避建议 | - |

### 支持的输入材料类型

| 类型 | 说明 | 示例 |
|------|------|------|
| Markdown | 技术文档、设计文档 | `design.md` |
| Word | 需求文档、技术方案 | `spec.docx` |
| PDF | 论文、专利文献 | `paper.pdf` |
| 代码目录 | 整个项目或指定目录 | `./src/` |

---

## 安装步骤

### 前置要求

- **Python**: 3.9 或更高版本
- **pip**: Python 包管理器
- **git**: 版本控制工具

检查版本：
```bash
python3 --version  # 应显示 3.9+
pip3 --version     # 应显示 pip 20+
git --version      # 任意版本
```

### 方式一：从 GitHub 克隆（推荐）

```bash
# 1. 克隆仓库
git clone https://github.com/TQM2019/patent-fill-skill.git

# 2. 进入项目目录
cd patent-fill-skill

# 3. 安装依赖
pip3 install -r requirements.txt
```

### 方式二：作为 MiMoCode Skill 安装

```bash
# 1. 创建 skills 目录（如果不存在）
mkdir -p ~/.mimocode/skills

# 2. 克隆到 skills 目录
git clone https://github.com/TQM2019/patent-fill-skill.git ~/.mimocode/skills/patent-fill-skill

# 3. 安装依赖
pip3 install -r ~/.mimocode/skills/patent-fill-skill/requirements.txt
```

### 方式三：下载 ZIP

1. 访问 https://github.com/TQM2019/patent-fill-skill
2. 点击绿色 "Code" 按钮
3. 选择 "Download ZIP"
4. 解压到任意目录
5. 安装依赖：
   ```bash
   cd patent-fill-skill
   pip3 install -r requirements.txt
   ```

### 验证安装

```bash
# 检查脚本是否可运行
python3 scripts/fill_template.py --help

# 测试模板解析
python3 scripts/fill_template.py -t assets/templates/default.md --list-placeholders
```

如果看到帮助信息或占位符列表，说明安装成功。

### 依赖说明

| 包名 | 版本要求 | 用途 | 必需 |
|------|----------|------|------|
| python-docx | >=0.8.11 | Word 文档读写 | 是 |
| pdfplumber | >=0.9.0 | PDF 文本提取 | 是 |

安装命令：
```bash
pip3 install python-docx pdfplumber
```

---

## 快速开始

### 3 分钟快速体验

```bash
# 1. 使用示例材料
python3 scripts/extract_material.py -i examples/sample_material.md -o /tmp/material.json

# 2. 填充模板
python3 scripts/fill_template.py -t examples/sample_template.md -d /tmp/material.json -o /tmp/output.md

# 3. 查看结果
cat /tmp/output.md
```

### 完整示例

#### 步骤 1：准备材料文件

创建一个 Markdown 文件 `my_invention.md`：

```markdown
# 智能代码审查系统

## 项目概述
本项目是一个基于大语言模型的智能代码审查系统。

## 核心技术
1. 使用 AST 解析代码结构
2. 结合 CodeBERT 进行语义向量化
3. 基于 Transformer 检测代码缺陷

## 技术优势
- 检测准确率 94.2%
- 审查速度提升 10 倍
- 支持增量式审查
```

#### 步骤 2：准备填充数据

创建 `data.json`：

```json
{
  "发明名称": "一种基于大语言模型的智能代码审查方法",
  "技术领域": "本发明涉及软件工程和人工智能技术领域",
  "背景技术": "现有代码审查依赖人工，效率低且质量不一致",
  "发明内容": "本发明提供了一种基于 AST 和 LLM 的代码审查方法，包括代码解析、语义向量化、缺陷检测和建议生成四个步骤",
  "有益效果": "检测准确率达 94.2%，审查速度提升 10 倍，支持增量式审查",
  "摘要": "本发明公开了一种基于大语言模型的智能代码审查方法，属于软件工程领域。该方法结合 AST 解析和 CodeBERT 语义向量化，实现高准确率的代码缺陷检测。"
}
```

#### 步骤 3：填充模板

```bash
python3 scripts/fill_template.py -t assets/templates/default.md -d data.json -o my_disclosure.md
```

#### 步骤 4：生成 Word

```bash
python3 scripts/render_docx.py -i my_disclosure.md -o my_disclosure.docx
```

---

## 完整使用流程

```
┌─────────────────────────────────────────────────────────────────┐
│                        完整工作流程                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────┐                                                │
│  │  1. 准备材料 │  收集技术文档、代码、设计文档等                   │
│  └──────┬──────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  ┌─────────────┐                                                │
│  │  2. 提取内容 │  使用 extract_material.py 解析材料              │
│  └──────┬──────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  ┌─────────────┐                                                │
│  │  3. 准备数据 │  编辑 JSON 文件，补充提取遗漏的内容              │
│  └──────┬──────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  ┌─────────────┐                                                │
│  │  4. 选择模板 │  使用内置模板或创建自定义模板                    │
│  └──────┬──────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  ┌─────────────┐                                                │
│  │  5. 填充模板 │  使用 fill_template.py 自动填充                 │
│  └──────┬──────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  ┌─────────────┐                                                │
│  │  6. 审核内容 │  检查生成的文档，修正错误                        │
│  └──────┬──────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  ┌─────────────┐                                                │
│  │  7. 生成文档 │  使用 render_docx.py 生成 Word                 │
│  └──────┬──────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  ┌─────────────┐                                                │
│  │  8. 查新对比 │  (可选) 使用 cnipa_search.py 检索现有技术        │
│  └─────────────┘                                                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 脚本详解

### extract_material.py - 材料提取

从多种格式的材料中提取结构化内容。

**用法**：
```bash
python3 scripts/extract_material.py -i <输入路径> [选项]
```

**参数**：
| 参数 | 说明 | 必需 | 默认值 |
|------|------|------|--------|
| `-i, --input` | 输入材料路径（文件或目录） | 是 | - |
| `-o, --output` | 输出 JSON 文件路径 | 否 | stdout |
| `-f, --format` | 输出格式 | 否 | json |

**示例**：
```bash
# 提取 Markdown 文件
python3 scripts/extract_material.py -i design.md -o material.json

# 提取 Word 文件
python3 scripts/extract_material.py -i spec.docx -o material.json

# 提取代码目录
python3 scripts/extract_material.py -i ./src -o material.json

# 输出为纯文本
python3 scripts/extract_material.py -i doc.md -f text
```

**输出格式**：
```json
{
  "file": "输入文件路径",
  "type": "markdown",
  "title": "文档标题",
  "sections": [
    {
      "title": "章节标题",
      "content": "章节内容"
    }
  ],
  "full_text": "完整文本内容"
}
```

---

### fill_template.py - 模板填充

解析模板占位符并填充内容。

**用法**：
```bash
python3 scripts/fill_template.py -t <模板路径> [选项]
```

**参数**：
| 参数 | 说明 | 必需 | 默认值 |
|------|------|------|--------|
| `-t, --template` | 模板文件路径 | 是 | - |
| `-d, --data` | 数据 JSON 文件或字符串 | 否 | - |
| `-o, --output` | 输出文件路径 | 否 | stdout |
| `--list-placeholders` | 仅列出占位符 | 否 | - |

**示例**：
```bash
# 列出模板占位符
python3 scripts/fill_template.py -t template.md --list-placeholders

# 使用 JSON 文件填充
python3 scripts/fill_template.py -t template.md -d data.json -o output.md

# 使用 JSON 字符串填充
python3 scripts/fill_template.py -t template.md -d '{"发明名称": "测试"}' -o output.md
```

---

### render_docx.py - Word 生成

将 Markdown 转换为 Word 文档。

**用法**：
```bash
python3 scripts/render_docx.py -i <Markdown路径> -o <Word路径>
```

**示例**：
```bash
python3 scripts/render_docx.py -i output.md -o output.docx
```

**支持的 Markdown 语法**：
- 标题（# ## ### ####）
- 段落和换行
- 有序列表和无序列表
- 表格
- 代码块
- 加粗和斜体

---

### cnipa_search.py - 国知局检索

生成专利检索关键词和建议。

**用法**：
```bash
python3 scripts/cnipa_search.py -q <技术描述> [选项]
```

**参数**：
| 参数 | 说明 | 必需 | 默认值 |
|------|------|------|--------|
| `-q, --query` | 技术方案描述 | 是 | - |
| `-o, --output` | 输出文件路径 | 否 | stdout |
| `-f, --format` | 输出格式 | 否 | markdown |
| `-n, --num-results` | 返回结果数量 | 否 | 5 |

**输出格式**：
- `json`: JSON 格式
- `markdown`: Markdown 表格
- `compare`: 现有技术对比模板

**示例**：
```bash
# 生成检索建议
python3 scripts/cnipa_search.py -q "基于深度学习的图像识别方法"

# 生成对比模板
python3 scripts/cnipa_search.py -q "智能推荐算法" -f compare -o compare.md
```

---

## 模板编写指南

### 基本语法

#### 简单占位符

```markdown
{{字段名}}
```

当填充数据中存在对应字段时，替换为该字段的值。

#### 带默认值的占位符

```markdown
{{字段名:默认值}}
```

当填充数据中不存在对应字段时，使用默认值。

### 常用字段

| 字段名 | 说明 | 建议来源 |
|--------|------|----------|
| `发明名称` | 发明创造的名称 | 项目名称 |
| `技术领域` | 所属技术领域 | README/文档 |
| `背景技术` | 现有技术描述 | 问题描述 |
| `技术问题` | 要解决的技术问题 | 需求分析 |
| `发明内容` | 技术方案详细描述 | 架构/代码 |
| `有益效果` | 技术优点 | 测试数据 |
| `具体实施方式` | 详细实施例 | 代码/配置 |
| `附图说明` | 图例说明 | 架构图 |
| `权利要求书` | 权利要求 | 核心创新点 |
| `摘要` | 技术摘要 | 概要描述 |

### 完整模板示例

```markdown
# {{发明名称:发明名称}}

## 一、技术领域

{{技术领域:本发明涉及[技术领域]，尤其涉及[具体技术领域]。}}

## 二、背景技术

{{背景技术:现有技术中存在以下问题：
1. [问题1]
2. [问题2]
3. [问题3]}}

## 三、发明内容

### 3.1 要解决的技术问题

本发明要解决的技术问题是：{{技术问题:如何解决上述问题}}。

### 3.2 技术方案

{{发明内容:为解决上述技术问题，本发明采用如下技术方案：
[详细技术方案]}}

### 3.3 有益效果

{{有益效果:本发明具有以下有益效果：
1. [效果1]
2. [效果2]
3. [效果3]}}

## 四、附图说明

{{附图说明:图1为本发明[图名]；
图2为本发明[图名]。}}

## 五、具体实施方式

{{具体实施方式:下面结合附图对本发明作进一步详细描述：
[详细描述]}}

## 六、摘要

{{摘要:本发明公开了一种[发明名称]，属于[技术领域]。[简要描述]。}}
```

更多模板编写技巧，请参考 [TEMPLATE_GUIDE.md](TEMPLATE_GUIDE.md)。

---

## 使用场景

### 场景 1：从代码项目生成交底书

适用于：有完整的代码实现，需要生成专利文档。

```bash
# 1. 扫描代码目录
python3 scripts/extract_material.py -i ./src -o material.json

# 2. 编辑提取结果（可选，补充遗漏信息）
vim material.json

# 3. 生成交底书
python3 scripts/fill_template.py -t assets/templates/default.md -d material.json -o disclosure.md

# 4. 生成 Word
python3 scripts/render_docx.py -i disclosure.md -o disclosure.docx
```

### 场景 2：从设计文档生成交底书

适用于：有详细的设计文档或需求文档。

```bash
# 1. 提取 Word 文档
python3 scripts/extract_material.py -i 设计文档.docx -o material.json

# 2. 生成交底书
python3 scripts/fill_template.py -t assets/templates/technical_disclosure.md -d material.json -o 交底书.md

# 3. 生成 Word
python3 scripts/render_docx.py -i 交底书.md -o 交底书.docx
```

### 场景 3：从 PDF 论文生成交底书

适用于：参考学术论文或专利文献。

```bash
# 1. 提取 PDF
python3 scripts/extract_material.py -i paper.pdf -o material.json

# 2. 编辑提取结果
vim material.json

# 3. 生成交底书
python3 scripts/fill_template.py -t template.md -d material.json -o disclosure.md
```

### 场景 4：批量生成

适用于：需要为多个项目生成交底书。

```bash
#!/bin/bash
# batch_generate.sh

TEMPLATE="assets/templates/default.md"
OUTPUT_DIR="output"
INPUT_DIR="materials"

mkdir -p "$OUTPUT_DIR"

for file in "$INPUT_DIR"/*.md; do
    filename=$(basename "$file" .md)
    echo "处理: $filename"
    
    # 提取
    python3 scripts/extract_material.py -i "$file" -o "/tmp/material.json"
    
    # 填充
    python3 scripts/fill_template.py -t "$TEMPLATE" -d "/tmp/material.json" -o "$OUTPUT_DIR/$filename.md"
    
    # 生成 Word
    python3 scripts/render_docx.py -i "$OUTPUT_DIR/$filename.md" -o "$OUTPUT_DIR/$filename.docx"
done

echo "完成！输出目录: $OUTPUT_DIR"
```

### 场景 5：使用自定义模板

适用于：需要特定格式的交底书。

```bash
# 1. 创建自定义模板
cat > my_template.md << 'EOF'
# {{发明名称}}

## 核心创新
{{创新点}}

## 技术方案
{{技术方案}}

## 实施方式
{{实施方式}}

## 有益效果
{{有益效果}}
EOF

# 2. 查看占位符
python3 scripts/fill_template.py -t my_template.md --list-placeholders

# 3. 填充模板
python3 scripts/fill_template.py -t my_template.md -d data.json -o output.md
```

---

## 高级功能

### 1. 条件填充

在 JSON 数据中使用空字符串跳过字段：

```json
{
  "发明名称": "智能系统",
  "附图说明": "",
  "具体实施方式": "详细描述..."
}
```

### 2. 多行内容

在 JSON 中使用 `\n` 表示换行：

```json
{
  "发明内容": "本发明包括以下步骤：\n步骤一：...\n步骤二：..."
}
```

### 3. 表格内容

```json
{
  "对比分析": "| 项目 | 本发明 | 现有技术 |\n|------|--------|----------|\n| 准确率 | 95% | 80% |"
}
```

### 4. 代码块

```json
{
  "算法实现": "```python\ndef algorithm():\n    pass\n```"
}
```

### 5. 作为 MiMoCode Skill 使用

安装后，可以在 MiMoCode 中直接使用：

```
/patent-fill-skill [材料路径] [模板路径] [输出路径]
```

或用自然语言：

```
帮我把这个项目的代码填充到专利模板中，输出到桌面
读取这个 Word 文档，按照模板生成交底书
```

### 6. 与 CI/CD 集成

```yaml
# .github/workflows/patent.yml
name: Generate Patent Disclosure

on:
  push:
    branches: [main]
    paths:
      - 'docs/**'

jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: python3 scripts/extract_material.py -i ./docs -o material.json
      - run: python3 scripts/fill_template.py -t template.md -d material.json -o disclosure.md
      - run: python3 scripts/render_docx.py -i disclosure.md -o disclosure.docx
      - uses: actions/upload-artifact@v3
        with:
          name: patent-disclosure
          path: disclosure.*
```

---

## 示例文件

项目提供了完整的示例文件，位于 `examples/` 目录：

| 文件 | 说明 |
|------|------|
| `sample_material.md` | 示例输入材料（智能代码审查系统） |
| `sample_template.md` | 示例模板 |
| `sample_output/material.json` | 提取的结构化数据 |
| `sample_output/output.md` | 生成的交底书 |

运行示例：
```bash
# 运行完整示例流程
python3 scripts/extract_material.py -i examples/sample_material.md -o examples/sample_output/material.json
python3 scripts/fill_template.py -t examples/sample_template.md -d examples/sample_output/material.json -o examples/sample_output/output.md
```

---

## 项目结构

```
patent-fill-skill/
├── SKILL.md                      # MiMoCode skill 入口文件
├── README.md                     # 本文件（项目说明）
├── INSTALL.md                    # 详细安装指南
├── USAGE.md                      # 详细使用指南
├── TEMPLATE_GUIDE.md             # 模板编写指南
├── LICENSE                       # MIT License
├── requirements.txt              # Python 依赖
│
├── scripts/                      # 工具脚本
│   ├── extract_material.py       # 材料提取工具
│   ├── fill_template.py          # 模板填充工具
│   ├── render_docx.py            # Markdown → Word 转换
│   └── cnipa_search.py           # 国知局检索工具
│
├── assets/                       # 资源文件
│   └── templates/                # 预置模板
│       ├── default.md            # 默认模板
│       └── technical_disclosure.md  # 完整交底书模板
│
├── references/                   # 参考文档
│   └── template_guide.md         # 模板编写指南
│
└── examples/                     # 示例文件
    ├── README.md                 # 示例说明
    ├── sample_material.md        # 示例材料
    ├── sample_template.md        # 示例模板
    └── sample_output/            # 示例输出
        ├── material.json
        └── output.md
```

---

## 常见问题

### Q: 安装时报错 "pip: command not found"

**A**: 使用 `pip3` 代替 `pip`：
```bash
pip3 install -r requirements.txt
```

### Q: 运行时报错 "No module named 'docx'"

**A**: 安装 python-docx：
```bash
pip3 install python-docx
```

### Q: 支持哪些材料格式？

**A**: 支持以下格式：
- Markdown (.md)
- Word (.docx)
- PDF (.pdf)
- 代码目录（自动扫描 .py/.js/.ts/.java/.go/.rs/.cpp 等）

### Q: 如何自定义模板？

**A**: 在模板中使用 `{{字段名}}` 或 `{{字段名:默认值}}` 标记需要填充的位置。详见 [TEMPLATE_GUIDE.md](TEMPLATE_GUIDE.md)。

### Q: 生成的 Word 文档格式有问题？

**A**: 检查以下几点：
1. 确保安装了 `python-docx`：`pip3 install python-docx`
2. Markdown 中的表格格式要正确
3. 标题层级要清晰

### Q: 如何添加新的字段？

**A**: 只需两步：
1. 在模板中添加新的 `{{字段名}}` 占位符
2. 在填充数据 JSON 中提供对应的内容

### Q: 如何处理大型代码仓库？

**A**: 建议：
1. 先提取关键文件（README、核心算法文件）
2. 或指定特定目录：`python3 scripts/extract_material.py -i ./src/core`

### Q: 可以批量处理多个文件吗？

**A**: 可以，使用 shell 循环：
```bash
for f in *.md; do
  python3 scripts/extract_material.py -i "$f" -o "${f%.md}.json"
done
```

### Q: 如何跳过某些章节？

**A**: 在 JSON 数据中将对应字段设为空字符串：
```json
{
  "发明名称": "测试",
  "附图说明": ""
}
```

---

## 贡献指南

欢迎贡献代码、提交 Issue 或改进建议！

### 如何贡献

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feature/amazing-feature`
3. 提交更改：`git commit -m 'Add amazing feature'`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 Pull Request

### 报告问题

如果遇到问题，请在 [Issues](https://github.com/TQM2019/patent-fill-skill/issues) 中提交，并包含：
- 问题描述
- 复现步骤
- 错误信息
- Python 版本和操作系统

---

## License

MIT License - 详见 [LICENSE](LICENSE)

---

## 致谢

感谢所有贡献者和用户的支持！
