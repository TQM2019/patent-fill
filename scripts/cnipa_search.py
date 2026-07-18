#!/usr/bin/env python3
"""
国知局专利检索工具
从中国专利公布公告网站检索相关专利
"""

import argparse
import json
import re
import sys
from urllib.parse import quote


def search_websearch_fallback(query: str, num_results: int = 5) -> list:
    """
    降级方案：使用 WebSearch 检索
    实际使用时由 Agent 调用 WebSearch 工具
    """
    return [{
        'title': f'检索建议: {query}',
        'url': f'https://www.google.com/search?q={quote(query)}+site:patents.google.com',
        'snippet': f'请使用 WebSearch 搜索: {query} 专利'
    }]


def generate_search_queries(tech_solution: str) -> list:
    """从技术方案中生成检索关键词"""
    # 提取关键术语
    keywords = []
    
    # 常见技术领域关键词模式
    patterns = [
        r'(\w+算法)',
        r'(\w+方法)',
        r'(\w+系统)',
        r'(\w+装置)',
        r'(\w+设备)',
        r'(\w+技术)',
        r'(\w+模型)',
        r'(\w+协议)',
        r'(\w+架构)',
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, tech_solution)
        keywords.extend(matches)
    
    # 提取英文技术术语
    eng_pattern = r'[A-Z][a-z]+(?:[A-Z][a-z]+)*'
    eng_matches = re.findall(eng_pattern, tech_solution)
    keywords.extend([m for m in eng_matches if len(m) > 3])
    
    # 去重并限制数量
    keywords = list(set(keywords))[:10]
    
    # 生成查询组合
    queries = []
    if keywords:
        # 单个关键词
        for kw in keywords[:3]:
            queries.append(f'{kw} 专利')
        
        # 组合关键词
        if len(keywords) >= 2:
            queries.append(f'{keywords[0]} {keywords[1]} 专利')
    
    return queries if queries else [f'{tech_solution[:50]} 专利']


def format_prior_art_results(results: list) -> str:
    """格式化检索结果为 Markdown"""
    if not results:
        return "未找到相关现有技术"
    
    output = ["## 现有技术检索结果\n"]
    output.append("| 序号 | 标题 | 链接 | 摘要 |")
    output.append("|------|------|------|------|")
    
    for i, r in enumerate(results, 1):
        title = r.get('title', '未知')
        url = r.get('url', '#')
        snippet = r.get('snippet', '')[:100]
        output.append(f"| {i} | {title} | [链接]({url}) | {snippet} |")
    
    output.append("")
    return '\n'.join(output)


def generate_comparison_template(results: list) -> str:
    """生成现有技术对比模板"""
    if not results:
        return "暂无现有技术对比"
    
    output = ["## 与现有技术对比\n"]
    output.append("### 本发明的技术方案")
    output.append("[在此描述本发明的技术方案]")
    output.append("")
    
    for i, r in enumerate(results[:3], 1):
        title = r.get('title', f'现有技术{i}')
        output.append(f"### 现有技术{i}: {title}")
        output.append(f"- **公开号**: [待填写]")
        output.append(f"- **技术方案**: [待填写]")
        output.append(f"- **与本发明的区别**: [待填写]")
        output.append("")
    
    return '\n'.join(output)


def main():
    parser = argparse.ArgumentParser(description='国知局专利检索工具')
    parser.add_argument('--query', '-q', required=True, help='检索关键词或技术方案')
    parser.add_argument('--output', '-o', help='输出文件路径')
    parser.add_argument('--format', '-f', choices=['json', 'markdown', 'compare'], 
                       default='markdown', help='输出格式')
    parser.add_argument('--num-results', '-n', type=int, default=5, help='返回结果数量')
    
    args = parser.parse_args()
    
    # 生成检索查询
    queries = generate_search_queries(args.query)
    
    print(f"生成的检索关键词: {queries}", file=sys.stderr)
    
    # 由于需要网络访问，这里生成检索建议
    results = []
    for q in queries[:3]:
        results.extend(search_websearch_fallback(q, args.num_results))
    
    # 格式化输出
    if args.format == 'json':
        output = json.dumps({
            'queries': queries,
            'results': results,
            'instruction': '请使用 WebSearch 工具执行以上检索'
        }, ensure_ascii=False, indent=2)
    elif args.format == 'compare':
        output = generate_comparison_template(results)
    else:
        output = format_prior_art_results(results)
        output += "\n\n### 检索说明\n"
        output += "以上为检索建议，请使用 WebSearch 工具执行实际检索。\n"
        output += f"建议检索词: {', '.join(queries)}"
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"已保存到: {args.output}")
    else:
        print(output)


if __name__ == '__main__':
    main()
