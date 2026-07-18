---
name: patent-fill-skill
description: "专利材料自动填充模板生成交底书：读取 Word/PDF/Markdown/代码材料，解析自定义模板占位符，提取技术方案自动填充，保留国知局查新与规避创新提示，输出 Markdown + Word 到桌面或指定路径。| Patent template auto-fill from materials with prior-art search."
version: "1.0.0"
user-invocable: true
argument-hint: "[材料路径] [模板路径] [输出路径，默认桌面]"
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, Bash
---

# 专利材料自动填充

从已有材料中提取技术方案，自动填充到专利模板中，生成可交付的技术交底书。

## 触发条件

- 用户提及：专利填充、专利模板、交底书生成、专利材料整理
- 斜杠指令：`/patent-fill-skill`、`/专利填充`
- 提供材料路径和模板路径时

## 流程概览

```
Step 1: 收集输入 → 材料路径 + 模板路径 + 输出路径
Step 2: 解析模板 → 识别占位符 {{字段名}}
Step 3: 读取材料 → 提取技术方案、创新点、实施例
Step 4: 内容匹配 → 将材料内容映射到模板字段
Step 5: 查新对比 → 国知局检索 + 现有技术分析
Step 6: 填充生成 → 生成 Markdown + Word
Step 7: 规避提示 → 创新点分析 + 规避建议
```

## 工具与资源

| 资源 | 用途 |
|------|------|
| `scripts/extract_material.py` | 从材料中提取结构化内容 |
| `scripts/fill_template.py` | 解析模板占位符并填充 |
| `scripts/render_docx.py` | Markdown → Word 转换 |
| `scripts/cnipa_search.py` | 国知局专利检索 |
| `references/template_guide.md` | 模板编写指南 |
| `assets/templates/default.md` | 默认 Markdown 模板 |
| `assets/templates/default.docx` | 默认 Word 模板 |

## 步骤详解

### Step 1: 收集输入

询问用户（若未提供）：
1. **材料路径**：支持文件或目录（.docx / .md / .pdf / 代码目录）
2. **模板路径**：.md 或 .docx 模板文件（可选，提供默认模板）
3. **输出路径**：默认 `~/Desktop/`

### Step 2: 解析模板

读取模板文件，识别占位符格式：
- Markdown 模板：`{{字段名}}` 或 `{{字段名:默认值}}`
- Word 模板：在 Word 中使用 `{{字段名}}` 标记

常见字段：
```
{{发明名称}}      - 发明创造的名称
{{技术领域}}      - 所属技术领域
{{背景技术}}      - 现有技术描述
{{发明内容}}      - 要解决的技术问题 + 技术方案
{{有益效果}}      - 相对于现有技术的优点
{{具体实施方式}}  - 详细实施例
{{附图说明}}      - 图例说明
{{权利要求书}}    - 权利要求
{{摘要}}          - 技术摘要
```

### Step 3: 读取材料

按优先级读取材料：
1. 项目 README / 设计文档
2. 核心代码文件（算法、架构）
3. 技术文档（.md / .docx / .pdf）
4. 测试用例（体现功能点）

对 .docx / .pdf 文件，使用 `scripts/extract_material.py` 提取文本。

### Step 4: 内容匹配

将材料内容映射到模板字段：

| 模板字段 | 材料来源 |
|----------|----------|
| 发明名称 | 项目名称 / 核心功能描述 |
| 技术领域 | 代码目录结构 / README 分类 |
| 背景技术 | 问题描述 / 现有方案对比 |
| 发明内容 | 架构设计 / 核心算法 / 实现方案 |
| 有益效果 | 性能数据 / 测试结果 / 用户反馈 |
| 具体实施方式 | 代码实现 / 配置说明 |

### Step 5: 查新对比

使用 `scripts/cnipa_search.py` 检索国知局：
1. 从技术方案中提取 2-4 个关键词
2. 组合检索相关专利
3. 分析最接近的 3-5 篇现有技术
4. 生成对比表格和差异化论述

### Step 6: 填充生成

1. 使用 `scripts/fill_template.py` 填充模板
2. 生成带时间戳的文件名：`{发明名称}_{YYYYMMDDHHmmss}.md`
3. 使用 `scripts/render_docx.py` 转换为 Word
4. 输出到指定路径

### Step 7: 规避提示

基于查新结果，生成创新规避建议：
- 与现有技术的区别点
- 可能的规避设计方案
- 权利要求布局建议

## 模板编写指南

详见 `references/template_guide.md`。

## 常用命令

```bash
# 提取材料内容
python3 ${CLAUDE_SKILL_DIR}/scripts/extract_material.py --input {材料路径} --output {输出路径}

# 填充模板
python3 ${CLAUDE_SKILL_DIR}/scripts/fill_template.py --template {模板路径} --data {数据JSON} --output {输出路径}

# 生成 Word
python3 ${CLAUDE_SKILL_DIR}/scripts/render_docx.py --input {Markdown路径} --output {输出路径}

# 国知局检索
python3 ${CLAUDE_SKILL_DIR}/scripts/cnipa_search.py --query {关键词} --output {输出路径}
```
