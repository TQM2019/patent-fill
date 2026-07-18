#!/usr/bin/env python3
"""
Markdown 转 Word 工具
支持中文、标题、表格、代码块
"""

import argparse
import re
import sys
from pathlib import Path


def md_to_docx(md_path: str, docx_path: str):
    """将 Markdown 转换为 Word 文档"""
    try:
        from docx import Document
        from docx.shared import Pt, Inches, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.enum.style import WD_STYLE_TYPE
    except ImportError:
        print("错误: 需要安装 python-docx: pip install python-docx", file=sys.stderr)
        sys.exit(1)
    
    # 读取 Markdown
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    doc = Document()
    
    # 设置默认字体
    style = doc.styles['Normal']
    font = style.font
    font.name = '微软雅黑'
    font.size = Pt(11)
    
    lines = content.split('\n')
    i = 0
    in_code_block = False
    code_lines = []
    in_table = False
    table_rows = []
    
    while i < len(lines):
        line = lines[i]
        
        # 代码块处理
        if line.startswith('```'):
            if in_code_block:
                # 结束代码块
                code_text = '\n'.join(code_lines)
                if code_text.strip():
                    p = doc.add_paragraph()
                    run = p.add_run(code_text)
                    run.font.name = 'Courier New'
                    run.font.size = Pt(9)
                    p.paragraph_format.left_indent = Inches(0.5)
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
            i += 1
            continue
        
        if in_code_block:
            code_lines.append(line)
            i += 1
            continue
        
        # 表格处理
        if '|' in line and line.strip().startswith('|'):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            
            # 跳过分隔行
            if all(re.match(r'^[-:]+$', c) for c in cells):
                i += 1
                continue
            
            if not in_table:
                in_table = True
                table_rows = []
            
            table_rows.append(cells)
            
            # 检查下一行是否还是表格
            if i + 1 < len(lines):
                next_line = lines[i + 1]
                if not ('|' in next_line and next_line.strip().startswith('|')):
                    # 表格结束，生成表格
                    if table_rows:
                        table = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]))
                        table.style = 'Table Grid'
                        for r, row in enumerate(table_rows):
                            for c, cell in enumerate(row):
                                if c < len(table.rows[r].cells):
                                    table.rows[r].cells[c].text = cell
                    in_table = False
                    table_rows = []
            else:
                # 文件结束，生成表格
                if table_rows:
                    table = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]))
                    table.style = 'Table Grid'
                    for r, row in enumerate(table_rows):
                        for c, cell in enumerate(row):
                            if c < len(table.rows[r].cells):
                                table.rows[r].cells[c].text = cell
                in_table = False
                table_rows = []
            
            i += 1
            continue
        
        # 标题处理
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            text = line.lstrip('#').strip()
            
            if level == 1:
                doc.add_heading(text, level=1)
            elif level == 2:
                doc.add_heading(text, level=2)
            elif level == 3:
                doc.add_heading(text, level=3)
            else:
                p = doc.add_heading(text, level=min(level, 4))
        
        # 空行
        elif line.strip() == '':
            pass
        
        # 列表项
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            text = line.strip()[2:]
            p = doc.add_paragraph(text, style='List Bullet')
        
        elif re.match(r'^\d+\.\s', line.strip()):
            text = re.sub(r'^\d+\.\s', '', line.strip())
            p = doc.add_paragraph(text, style='List Number')
        
        # 普通段落
        else:
            text = line.strip()
            if text:
                # 处理加粗和斜体
                p = doc.add_paragraph()
                
                # 简单处理：移除 Markdown 格式标记
                text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
                text = re.sub(r'\*(.+?)\*', r'\1', text)
                text = re.sub(r'`(.+?)`', r'\1', text)
                
                run = p.add_run(text)
        
        i += 1
    
    # 保存文档
    output = Path(docx_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    
    doc.save(docx_path)
    print(f"已生成 Word: {docx_path}")


def main():
    parser = argparse.ArgumentParser(description='Markdown 转 Word 工具')
    parser.add_argument('--input', '-i', required=True, help='输入 Markdown 文件')
    parser.add_argument('--output', '-o', required=True, help='输出 Word 文件路径')
    
    args = parser.parse_args()
    
    if not Path(args.input).exists():
        print(f"错误: 文件不存在: {args.input}", file=sys.stderr)
        sys.exit(1)
    
    md_to_docx(args.input, args.output)


if __name__ == '__main__':
    main()
