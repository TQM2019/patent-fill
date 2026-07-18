#!/usr/bin/env python3
"""
模板填充工具
解析 Markdown/Word 模板中的占位符并填充内容
"""

import argparse
import json
import re
import sys
from pathlib import Path


def parse_template(template_path: str) -> dict:
    """解析模板文件，提取占位符"""
    path = Path(template_path)
    
    if path.suffix.lower() == '.md':
        return parse_markdown_template(template_path)
    elif path.suffix.lower() == '.docx':
        return parse_docx_template(template_path)
    else:
        with open(template_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return {'content': content, 'placeholders': extract_placeholders(content)}


def parse_markdown_template(template_path: str) -> dict:
    """解析 Markdown 模板"""
    with open(template_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    placeholders = extract_placeholders(content)
    
    return {
        'content': content,
        'placeholders': placeholders,
        'sections': extract_sections(content)
    }


def parse_docx_template(template_path: str) -> dict:
    """解析 Word 模板"""
    try:
        from docx import Document
        doc = Document(template_path)
        
        full_text = []
        placeholders = []
        
        for para in doc.paragraphs:
            text = para.text
            full_text.append(text)
            placeholders.extend(extract_placeholders(text))
        
        return {
            'content': '\n'.join(full_text),
            'placeholders': list(set(placeholders)),
            'docx_path': template_path
        }
    except ImportError:
        print("错误: 需要安装 python-docx: pip install python-docx", file=sys.stderr)
        sys.exit(1)


def extract_placeholders(text: str) -> list:
    """提取文本中的占位符"""
    # 匹配 {{字段名}} 或 {{字段名:默认值}}
    pattern = r'\{\{([^}:]+?)(?::([^}]*))?\}\}'
    matches = re.findall(pattern, text)
    
    return [{'name': m[0].strip(), 'default': m[1].strip() if m[1] else ''} for m in matches]


def extract_sections(content: str) -> list:
    """提取 Markdown 章节结构"""
    sections = []
    current = None
    
    for line in content.split('\n'):
        if line.startswith('#'):
            if current:
                sections.append(current)
            current = {'title': line.lstrip('#').strip(), 'level': len(line) - len(line.lstrip('#')), 'content': ''}
        elif current:
            current['content'] += line + '\n'
    
    if current:
        sections.append(current)
    
    return sections


def fill_template(template: dict, data: dict, output_path: str):
    """填充模板并输出"""
    content = template['content']
    
    # 替换所有占位符
    for placeholder in template['placeholders']:
        name = placeholder['name']
        default = placeholder['default']
        
        # 从数据中获取值，优先使用默认值
        value = data.get(name, default)
        if not value:
            value = f"[待填写: {name}]"
        
        # 替换占位符
        pattern = r'\{\{' + re.escape(name) + r'(?::[^}]*)?\}\}'
        content = re.sub(pattern, value, content)
    
    # 写入输出文件
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"已生成: {output_path}")
    return content


def fill_docx_template(template_path: str, data: dict, output_path: str):
    """填充 Word 模板"""
    try:
        from docx import Document
        doc = Document(template_path)
        
        for para in doc.paragraphs:
            for placeholder in extract_placeholders(para.text):
                name = placeholder['name']
                default = placeholder['default']
                value = data.get(name, default) or f"[待填写: {name}]"
                
                # 替换段落中的占位符
                if f'{{{{{name}}}}}' in para.text:
                    # 需要替换整个 run
                    for run in para.runs:
                        if f'{{{{{name}}}}}' in run.text:
                            run.text = run.text.replace(f'{{{{{name}}}}}', value)
        
        # 处理表格
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for placeholder in extract_placeholders(cell.text):
                        name = placeholder['name']
                        default = placeholder['default']
                        value = data.get(name, default) or f"[待填写: {name}]"
                        
                        if f'{{{{{name}}}}}' in cell.text:
                            cell.text = cell.text.replace(f'{{{{{name}}}}}', value)
        
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        
        doc.save(output_path)
        print(f"已生成 Word: {output_path}")
        
    except ImportError:
        print("错误: 需要安装 python-docx: pip install python-docx", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description='模板填充工具')
    parser.add_argument('--template', '-t', required=True, help='模板文件路径')
    parser.add_argument('--data', '-d', help='数据 JSON 文件路径或 JSON 字符串')
    parser.add_argument('--output', '-o', required=True, help='输出文件路径')
    parser.add_argument('--list-placeholders', action='store_true', help='仅列出占位符')
    
    args = parser.parse_args()
    
    # 解析模板
    template = parse_template(args.template)
    
    if args.list_placeholders:
        print("模板占位符:")
        for p in template['placeholders']:
            print(f"  - {p['name']}" + (f" (默认: {p['default']})" if p['default'] else ""))
        return
    
    # 加载数据
    data = {}
    if args.data:
        try:
            if args.data.startswith('{'):
                data = json.loads(args.data)
            else:
                with open(args.data, 'r', encoding='utf-8') as f:
                    data = json.load(f)
        except json.JSONDecodeError as e:
            print(f"错误: JSON 解析失败: {e}", file=sys.stderr)
            sys.exit(1)
    
    # 填充模板
    output_path = args.output
    if output_path.endswith('.docx') and template.get('docx_path'):
        fill_docx_template(template['docx_path'], data, output_path)
    else:
        # 确保输出为 .md
        if not output_path.endswith('.md'):
            output_path = output_path.rsplit('.', 1)[0] + '.md'
        fill_template(template, data, output_path)


if __name__ == '__main__':
    main()
