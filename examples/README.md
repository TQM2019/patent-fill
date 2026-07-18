# 示例文件

## 文件说明

| 文件 | 说明 |
|------|------|
| `sample_material.md` | 示例输入材料 |
| `sample_template.md` | 示例模板 |
| `sample_output/` | 示例输出目录 |

## 使用示例

```bash
# 1. 提取材料内容
python3 scripts/extract_material.py -i examples/sample_material.md -o examples/sample_output/material.json

# 2. 查看提取结果
cat examples/sample_output/material.json

# 3. 列出模板占位符
python3 scripts/fill_template.py -t examples/sample_template.md --list-placeholders

# 4. 填充模板
python3 scripts/fill_template.py -t examples/sample_template.md -d examples/sample_output/material.json -o examples/sample_output/output.md

# 5. 生成 Word（可选）
python3 scripts/render_docx.py -i examples/sample_output/output.md -o examples/sample_output/output.docx
```

## 查看结果

```bash
# 查看生成的 Markdown
cat examples/sample_output/output.md

# 查看提取的 JSON
cat examples/sample_output/material.json
```
