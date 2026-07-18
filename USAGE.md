# 使用指南

## 目录

- [快速开始](#快速开始)
- [完整流程](#完整流程)
- [脚本详解](#脚本详解)
- [使用场景](#使用场景)
- [高级用法](#高级用法)
- [故障排除](#故障排除)

## 快速开始

### 1. 准备材料

创建一个 Markdown 文件作为输入材料：

```bash
cat > my_material.md << 'EOF'
# 智能推荐系统

## 项目概述
本项目是一个基于深度学习的智能推荐系统。

## 核心算法
使用 Transformer 模型进行用户行为建模。

## 技术优势
1. 推荐准确率提升 20%
2. 支持实时推荐
3. 可解释性强
EOF
```

### 2. 选择模板

使用默认模板或创建自定义模板：

```bash
# 查看默认模板
cat assets/templates/default.md

# 或使用完整交底书模板
cat assets/templates/technical_disclosure.md
```

### 3. 提取内容

```bash
python3 scripts/extract_material.py -i my_material.md -o material.json
```

### 4. 填充模板

```bash
python3 scripts/fill_template.py -t assets/templates/default.md -d material.json -o output.md
```

### 5. 生成 Word

```bash
python3 scripts/render_docx.py -i output.md -o output.docx
```

## 完整流程

### 流程图

```
┌─────────────────────────────────────────────────────────────┐
│                     完整工作流程                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. 准备材料                                                │
│     ├── Markdown 文档                                       │
│     ├── Word 文档                                           │
│     ├── PDF 文档                                            │
│     └── 代码目录                                            │
│                          │                                  │
│                          ▼                                  │
│  2. 提取内容 (extract_material.py)                          │
│     ├── 解析文档结构                                        │
│     ├── 提取关键信息                                        │
│     └── 生成结构化 JSON                                     │
│                          │                                  │
│                          ▼                                  │
│  3. 准备填充数据                                            │
│     ├── 编辑 JSON 文件                                      │
│     └── 补充缺失字段                                        │
│                          │                                  │
│                          ▼                                  │
│  4. 填充模板 (fill_template.py)                             │
│     ├── 解析模板占位符                                      │
│     ├── 匹配数据字段                                        │
│     └── 生成 Markdown                                      │
│                          │                                  │
│                          ▼                                  │
│  5. 生成 Word (render_docx.py)                              │
│     ├── 转换 Markdown                                      │
│     ├── 保留格式                                            │
│     └── 输出 .docx 文件                                     │
│                          │                                  │
│                          ▼                                  │
│  6. 查新对比 (cnipa_search.py) [可选]                       │
│     ├── 生成检索关键词                                      │
│     └── 对比现有技术                                        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## 脚本详解

### extract_material.py - 材料提取

**功能**：从多种格式的材料中提取结构化内容

**用法**：
```bash
python3 scripts/extract_material.py -i <输入路径> -o <输出路径> [选项]
```

**参数**：
| 参数 | 说明 | 必需 |
|------|------|------|
| `-i, --input` | 输入材料路径（文件或目录） | 是 |
| `-o, --output` | 输出 JSON 文件路径 | 否 |
| `-f, --format` | 输出格式：json 或 text | 否 |

**示例**：
```bash
# 提取 Markdown 文件
python3 scripts/extract_material.py -i doc.md -o material.json

# 提取 Word 文件
python3 scripts/extract_material.py -i design.docx -o material.json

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
  "full_text": "完整文本"
}
```

### fill_template.py - 模板填充

**功能**：解析模板占位符并填充内容

**用法**：
```bash
python3 scripts/fill_template.py -t <模板路径> -d <数据路径> -o <输出路径> [选项]
```

**参数**：
| 参数 | 说明 | 必需 |
|------|------|------|
| `-t, --template` | 模板文件路径 | 是 |
| `-d, --data` | 数据 JSON 文件或 JSON 字符串 | 否 |
| `-o, --output` | 输出文件路径 | 是 |
| `--list-placeholders` | 仅列出占位符 | 否 |

**示例**：
```bash
# 列出模板占位符
python3 scripts/fill_template.py -t template.md --list-placeholders

# 使用 JSON 文件填充
python3 scripts/fill_template.py -t template.md -d data.json -o output.md

# 使用 JSON 字符串填充
python3 scripts/fill_template.py -t template.md -d '{"发明名称": "测试"}' -o output.md
```

### render_docx.py - Word 生成

**功能**：将 Markdown 转换为 Word 文档

**用法**：
```bash
python3 scripts/render_docx.py -i <Markdown路径> -o <Word路径>
```

**示例**：
```bash
python3 scripts/render_docx.py -i output.md -o output.docx
```

**支持的 Markdown 语法**：
- 标题（# ## ###）
- 段落
- 列表（有序/无序）
- 表格
- 代码块
- 加粗、斜体

### cnipa_search.py - 国知局检索

**功能**：生成专利检索关键词和建议

**用法**：
```bash
python3 scripts/cnipa_search.py -q <技术方案描述> [选项]
```

**参数**：
| 参数 | 说明 | 必需 |
|------|------|------|
| `-q, --query` | 技术方案描述 | 是 |
| `-o, --output` | 输出文件路径 | 否 |
| `-f, --format` | 输出格式：json/markdown/compare | 否 |
| `-n, --num-results` | 返回结果数量 | 否 |

**示例**：
```bash
# 生成检索建议
python3 scripts/cnipa_search.py -q "基于深度学习的图像识别方法"

# 生成对比模板
python3 scripts/cnipa_search.py -q "智能推荐算法" -f compare -o compare.md
```

## 使用场景

### 场景 1：从设计文档生成交底书

```bash
# 1. 提取设计文档
python3 scripts/extract_material.py -i 设计文档.docx -o material.json

# 2. 编辑提取结果（可选）
vim material.json

# 3. 填充模板
python3 scripts/fill_template.py -t assets/templates/technical_disclosure.md -d material.json -o 交底书.md

# 4. 生成 Word
python3 scripts/render_docx.py -i 交底书.md -o 交底书.docx
```

### 场景 2：从代码项目生成交底书

```bash
# 1. 扫描代码目录
python3 scripts/extract_material.py -i ./src -o material.json

# 2. 生成交底书
python3 scripts/fill_template.py -t assets/templates/default.md -d material.json -o 交底书.md

# 3. 生成 Word
python3 scripts/render_docx.py -i 交底书.md -o 交底书.docx
```

### 场景 3：批量生成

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

### 场景 4：使用自定义模板

```bash
# 1. 创建自定义模板
cat > my_template.md << 'EOF'
# {{发明名称}}

## 技术领域
{{技术领域}}

## 核心创新
{{创新点}}

## 实施方式
{{实施方式}}
EOF

# 2. 使用自定义模板
python3 scripts/fill_template.py -t my_template.md -d data.json -o output.md
```

## 高级用法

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

### 5. 与 Git 集成

```bash
# 在 git hook 中自动生成
#!/bin/bash
# .git/hooks/post-commit

if git diff --name-only HEAD~1 | grep -q "\.md$"; then
    python3 scripts/extract_material.py -i ./docs -o /tmp/material.json
    python3 scripts/fill_template.py -t template.md -d /tmp/material.json -o output.md
fi
```

## 故障排除

### 问题 1：找不到模板文件

**错误信息**：`FileNotFoundError: [Errno 2] No such file or directory: 'template.md'`

**解决方案**：
```bash
# 使用绝对路径
python3 scripts/fill_template.py -t /full/path/to/template.md -d data.json -o output.md

# 或者使用相对路径
python3 scripts/fill_template.py -t ./assets/templates/default.md -d data.json -o output.md
```

### 问题 2：JSON 格式错误

**错误信息**：`json.decoder.JSONDecodeError`

**解决方案**：
```bash
# 验证 JSON 格式
python3 -m json.tool data.json

# 使用在线工具检查
# https://jsonlint.com/
```

### 问题 3：Word 生成失败

**错误信息**：`ModuleNotFoundError: No module named 'docx'`

**解决方案**：
```bash
pip install python-docx
```

### 问题 4：PDF 提取失败

**错误信息**：`ModuleNotFoundError: No module named 'pdfplumber'`

**解决方案**：
```bash
pip install pdfplumber
```

### 问题 5：中文乱码

**解决方案**：确保文件使用 UTF-8 编码保存。

```bash
# 检查文件编码
file -i my_file.md

# 转换编码
iconv -f GBK -t UTF-8 my_file.md > my_file_utf8.md
```

## 获取帮助

- 查看 [TEMPLATE_GUIDE.md](TEMPLATE_GUIDE.md) 了解模板编写
- 提交 [Issue](https://github.com/TQM2019/patent-fill-skill/issues)
