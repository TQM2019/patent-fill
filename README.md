# Patent Fill - 专利材料自动填充工具

> 从已有材料中提取技术方案，自动填充到专利模板中，生成可交付的技术交底书。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)

## 功能特性

| 功能 | 说明 |
|------|------|
| **多格式输入** | 支持 Word (.docx)、PDF、Markdown、代码目录 |
| **自定义模板** | 使用 `{{字段名}}` 占位符，支持默认值 |
| **智能提取** | 从材料中自动识别技术方案、创新点、实施例 |
| **自动填充** | 将提取内容映射到模板对应字段 |
| **国知局查新** | 生成检索关键词，对比现有技术 |
| **双格式输出** | 同时生成 Markdown + Word |
| **创新规避** | 分析创新点，提供规避建议 |

## 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/TQM2019/patent-fill.git
cd patent-fill

# 安装依赖
pip install -r requirements.txt
```

### 基本使用

```bash
# 1. 列出模板占位符
python3 scripts/fill_template.py -t assets/templates/default.md --list-placeholders

# 2. 准备填充数据 (JSON 格式)
cat > data.json << 'EOF'
{
  "发明名称": "一种智能推荐方法",
  "技术领域": "本发明涉及推荐系统领域",
  "背景技术": "现有推荐系统存在冷启动问题...",
  "发明内容": "本发明提出了一种基于协同过滤的推荐方法...",
  "有益效果": "提高了推荐准确率，解决了冷启动问题"
}
EOF

# 3. 填充模板
python3 scripts/fill_template.py -t assets/templates/default.md -d data.json -o output.md

# 4. 生成 Word 文档
python3 scripts/render_docx.py -i output.md -o output.docx
```

## 项目结构

```
patent-fill/
├── SKILL.md                    # MiMoCode skill 入口
├── README.md                   # 本文件
├── INSTALL.md                  # 详细安装指南
├── USAGE.md                    # 详细使用指南
├── TEMPLATE_GUIDE.md           # 模板编写指南
├── examples/                   # 示例文件
│   ├── sample_material.md      # 示例材料
│   ├── sample_template.md      # 示例模板
│   └── sample_output/          # 示例输出
├── scripts/                    # 工具脚本
│   ├── extract_material.py     # 材料提取
│   ├── fill_template.py        # 模板填充
│   ├── render_docx.py          # Markdown → Word
│   └── cnipa_search.py         # 国知局检索
├── references/                 # 参考文档
│   └── template_guide.md       # 模板编写指南
├── assets/                     # 资源文件
│   └── templates/              # 预置模板
│       ├── default.md          # 默认模板
│       └── technical_disclosure.md  # 完整交底书模板
├── requirements.txt            # Python 依赖
└── LICENSE                     # MIT License
```

## 工作流程

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  输入材料    │────▶│  提取内容    │────▶│  匹配字段    │
│  (MD/Word/  │     │  (结构化)    │     │  (JSON)     │
│   PDF/代码)  │     └─────────────┘     └─────────────┘
└─────────────┘                                 │
                                                ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  输出文件    │◀────│  填充模板    │◀────│  加载模板    │
│  (.md/.docx)│     │  (自动)      │     │  (占位符)    │
└─────────────┘     └─────────────┘     └─────────────┘
```

## 模板语法

### 基本占位符

```markdown
{{字段名}}
```

### 带默认值

```markdown
{{字段名:默认值}}
```

### 完整模板示例

```markdown
# {{发明名称:发明名称}}

## 技术领域

{{技术领域:本发明涉及[技术领域]}}

## 背景技术

{{背景技术:现有技术存在以下问题...}}

## 发明内容

{{发明内容:本发明提供了一种...}}

## 有益效果

{{有益效果:1. 提高了效率 2. 降低了成本}}

## 摘要

{{摘要:本发明公开了一种...}}
```

## 使用场景

### 场景 1：从代码项目生成交底书

```bash
# 从代码目录提取技术方案
python3 scripts/extract_material.py -i /path/to/project -o material.json

# 使用模板生成交底书
python3 scripts/fill_template.py -t template.md -d material.json -o disclosure.md
```

### 场景 2：从 Word 文档生成交底书

```bash
# 提取 Word 文档内容
python3 scripts/extract_material.py -i design_doc.docx -o material.json

# 生成交底书
python3 scripts/fill_template.py -t template.md -d material.json -o disclosure.md
```

### 场景 3：批量生成

```bash
# 批量处理多个材料
for f in materials/*.md; do
  python3 scripts/extract_material.py -i "$f" -o "temp/$(basename $f .md).json"
done

# 批量填充
for f in temp/*.json; do
  python3 scripts/fill_template.py -t template.md -d "$f" -o "output/$(basename $f .json).md"
done
```

## 高级功能

### 国知局查新

```bash
# 生成检索关键词
python3 scripts/cnipa_search.py -q "基于深度学习的图像识别方法" -o search_queries.md
```

### 自定义模板

参考 [TEMPLATE_GUIDE.md](TEMPLATE_GUIDE.md) 编写自己的模板。

### 作为 MiMoCode Skill 使用

本项目可作为 MiMoCode skill 使用：

```
/patent-fill [材料路径] [模板路径] [输出路径]
```

## 常见问题

### Q: 支持哪些材料格式？

A: 支持以下格式：
- Markdown (.md)
- Word (.docx)
- PDF (.pdf)
- 代码目录（自动扫描 .py/.js/.ts/.java 等）

### Q: 如何自定义模板？

A: 在模板中使用 `{{字段名}}` 或 `{{字段名:默认值}}` 标记需要填充的位置。详见 [TEMPLATE_GUIDE.md](TEMPLATE_GUIDE.md)。

### Q: 生成的 Word 文档格式有问题？

A: 确保安装了 `python-docx`：
```bash
pip install python-docx
```

### Q: 如何添加新的字段？

A: 只需在模板中添加新的 `{{字段名}}` 占位符，然后在填充数据 JSON 中提供对应的内容。

## 贡献

欢迎提交 Issue 和 Pull Request！

## License

MIT License - 详见 [LICENSE](LICENSE)

## 相关项目

- [handsomestWei/patent-disclosure-skill](https://github.com/handsomestWei/patent-disclosure-skill) - 完整的专利交底书生成 skill
