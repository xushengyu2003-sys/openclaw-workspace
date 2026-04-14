#!/usr/bin/env python3
"""
Scrapling网页提取脚本
作者: 石臻说AI
GitHub: https://github.com/D4Vinci/Scrapling
基于: 石臻说AI《OpenClaw 永久免费的提取任何网页的终极方案》
"""

import sys
import scrapling
from scrapling.core.fetchers import StealthyFetcher
import html2text
from bs4 import BeautifulSoup
import requests
import json
import time

def scrapling_fetch(url, maxChars=30000, timeout=30):
    """
    使用Scrapling + html2text提取网页内容

    Args:
        url: 目标网页URL
        maxChars: 最大字符数（默认30000）
        timeout: 超时时间（秒，默认30）

    Returns:
        dict: {
            'success': bool,
            'title': str,  # 可选
            'content': str,  # Markdown格式
            'url': str,
            'original_url': str
        }
    """
    print(f"🔍 正在提取: {url}")
    print(f"⏱️  等待 {timeout} 秒...")

    try:
        start_time = time.time()

        # 1. 用StealthyFetcher获取HTML
        fetcher = StealthyFetcher()
        response = fetcher.get(url, timeout=timeout)

        elapsed = time.time() - start_time
        print(f"✅ 获取HTML完成 (耗时 {elapsed:.2f}秒)")

        if not response.ok:
            return {
                'success': False,
                'error': f'HTTP Error: {response.status_code}'
            }

        html_content = response.text

        # 2. 使用html2text转换HTML为Markdown
        print("🔄 转换HTML为Markdown...")
        h = html2text.HTML2Text()
        h.ignore_links = False  # 保留链接
        h.ignore_images = False  # 保留图片URL
        h.body_width = 0  # 不自动折行
        md_content = h.handle(html_content)

        # 3. 提取标题（简单提取）
        soup = BeautifulSoup(html_content, 'html.parser')
        title = soup.find('title')
        title_text = title.text.strip() if title else url

        # 4. 截断到指定字符数
        if len(md_content) > maxChars:
            original_length = len(md_content)
            md_content = md_content[:maxChars] + f'\n\n... [内容已截断，原始长度: {original_length}, 截断后: {maxChars}]'
            print(f"⚠️  内容已截断至 {maxChars} 字符")

        print(f"✅ 提取完成 (总耗时 {elapsed:.2f}秒)")
        print(f"📊 内容长度: {len(md_content)} 字符")

        return {
            'success': True,
            'title': title_text,
            'content': md_content.strip(),
            'url': url,
            'original_url': url,
            'length': len(md_content)
        }

    except requests.exceptions.Timeout:
        return {
            'success': False,
            'error': f'请求超时 ({timeout}秒)'
        }
    except Exception as e:
        import traceback
        return {
            'success': False,
            'error': f'提取失败: {str(e)}\n{traceback.format_exc()}'
        }

def main():
    # 命令行使用
    if len(sys.argv) > 1:
        url = sys.argv[1]
        maxChars = int(sys.argv[2]) if len(sys.argv) > 2 else 30000
        result = scrapling_fetch(url, maxChars)

        # 输出JSON格式
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        # 交互式使用
        print("🦞 Scrapling Web Fetch - OpenClaw网页提取Skill")
        print("=" * 50)
        print("用法: scrapling_fetch.py <URL> [maxChars]")
        print("示例: scrapling_fetch.py https://example.com 30000")
        print("=" * 50)
        print("\n💡 提示:")
        print("  - 微信公众号文章直接使用本脚本")
        print("  - 英文博客建议优先使用Jina Reader")
        print("  - maxChars默认30000，既保证完整正文又不会塞爆context\n")

if __name__ == '__main__':
    main()
