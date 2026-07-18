#!/usr/bin/env python3
"""
专利材料提取工具
从 Word/PDF/Markdown/代码目录中提取结构化内容
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from datetime import datetime


def extract_from_markdown(file_path: str) -> dict:
    """从 Markdown 文件提取内容"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    result = {
        'file': file_path,
        'type': 'markdown',
        'title': '',
        'sections': [],
        'full_text': content
    }
    
    # 提取标题
    title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if title_match:
        result['title'] = title_match.group(1).strip()
    
    # 提取章节
    sections = re.split(r'^#{1,3}\s+(.+)$', content, flags=re.MULTILINE)
    if len(sections) > 1:
        for i in range(1, len(sections), 2):
            if i + 1 < len(sections):
                result['sections'].append({
                    'title': sections[i].strip(),
                    'content': sections[i + 1].strip()
                })
    
    return result


def extract_from_docx(file_path: str) -> dict:
    """从 Word 文件提取内容"""
    try:
        from docx import Document
        doc = Document(file_path)
        
        result = {
            'file': file_path,
            'type': 'docx',
            'title': '',
            'sections': [],
            'full_text': ''
        }
        
        full_text = []
        current_section = None
        
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue
            
            full_text.append(text)
            
            # 检测标题样式
            if para.style.name.startswith('Heading'):
                if current_section:
                    result['sections'].append(current_section)
                current_section = {'title': text, 'content': ''}
            elif current_section:
                current_section['content'] += text + '\n'
            elif not result['title'] and len(text) < 100:
                result['title'] = text
        
        if current_section:
            result['sections'].append(current_section)
        
        result['full_text'] = '\n'.join(full_text)
        return result
        
    except ImportError:
        print("警告: 需要安装 python-docx: pip install python-docx", file=sys.stderr)
        return extract_from_text(file_path)


def extract_from_pdf(file_path: str) -> dict:
    """从 PDF 文件提取内容"""
    try:
        import pdfplumber
        
        result = {
            'file': file_path,
            'type': 'pdf',
            'title': '',
            'sections': [],
            'full_text': ''
        }
        
        full_text = []
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    full_text.append(text)
        
        result['full_text'] = '\n'.join(full_text)
        
        # 尝试提取标题（第一页第一行）
        if full_text:
            first_line = full_text[0].split('\n')[0].strip()
            if len(first_line) < 100:
                result['title'] = first_line
        
        return result
        
    except ImportError:
        print("警告: 需要安装 pdfplumber: pip install pdfplumber", file=sys.stderr)
        return extract_from_text(file_path)


def extract_from_text(file_path: str) -> dict:
    """从纯文本文件提取内容"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return {
        'file': file_path,
        'type': 'text',
        'title': Path(file_path).stem,
        'sections': [],
        'full_text': content
    }


def extract_from_code_dir(dir_path: str) -> dict:
    """从代码目录提取结构信息"""
    result = {
        'file': dir_path,
        'type': 'code_directory',
        'title': Path(dir_path).name,
        'structure': {},
        'key_files': [],
        'full_text': ''
    }
    
    code_extensions = {'.py', '.js', '.ts', '.java', '.go', '.rs', '.cpp', '.c', '.h'}
    doc_files = {'README.md', 'README.txt', 'README', 'DESIGN.md', 'ARCHITECTURE.md'}
    
    all_text = []
    
    for root, dirs, files in os.walk(dir_path):
        # 跳过隐藏目录和 node_modules
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'node_modules']
        
        rel_path = os.path.relpath(root, dir_path)
        if rel_path == '.':
            rel_path = ''
        
        for file in files:
            file_path = os.path.join(root, file)
            rel_file = os.path.join(rel_path, file) if rel_path else file
            
            # 收集文档文件
            if file in doc_files:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    result['key_files'].append({
                        'path': rel_file,
                        'content': content
                    })
                    all_text.append(f"=== {rel_file} ===\n{content}")
                except:
                    pass
            
            # 收集代码文件结构
            elif Path(file).suffix in code_extensions:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    result['key_files'].append({
                        'path': rel_file,
                        'content': content[:5000]  # 限制大小
                    })
                    all_text.append(f"=== {rel_file} ===\n{content[:2000]}")
                except:
                    pass
    
    result['full_text'] = '\n'.join(all_text)
    return result


def extract_material(input_path: str) -> dict:
    """根据路径类型提取材料"""
    path = Path(input_path)
    
    if path.is_file():
        suffix = path.suffix.lower()
        if suffix == '.md':
            return extract_from_markdown(input_path)
        elif suffix == '.docx':
            return extract_from_docx(input_path)
        elif suffix == '.pdf':
            return extract_from_pdf(input_path)
        else:
            return extract_from_text(input_path)
    elif path.is_dir():
        return extract_from_code_dir(input_path)
    else:
        raise FileNotFoundError(f"路径不存在: {input_path}")


def main():
    parser = argparse.ArgumentParser(description='专利材料提取工具')
    parser.add_argument('--input', '-i', required=True, help='输入材料路径（文件或目录）')
    parser.add_argument('--output', '-o', help='输出 JSON 文件路径')
    parser.add_argument('--format', '-f', choices=['json', 'text'], default='json', help='输出格式')
    
    args = parser.parse_args()
    
    try:
        result = extract_material(args.input)
        
        if args.format == 'json':
            output = json.dumps(result, ensure_ascii=False, indent=2)
        else:
            output = result.get('full_text', '')
        
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(output)
            print(f"已提取到: {args.output}")
        else:
            print(output)
            
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
