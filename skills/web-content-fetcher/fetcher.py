#!/usr/bin/env python3
"""
Web Content Fetcher - 智能网页内容提取工具 (简化版)
使用原生 Python 实现，无需额外依赖
"""

import sys
import urllib.request
import json
import re
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
    """HTML 文本提取器"""
    def __init__(self):
        super().__init__()
        self.text = []
        self.in_skip = False
        self.skip_tags = ['script', 'style', 'nav', 'footer', 'header', 'aside', 'advertisement']
        
    def handle_starttag(self, tag, attrs):
        if tag in self.skip_tags:
            self.in_skip = True
            
    def handle_endtag(self, tag):
        if tag in self.skip_tags:
            self.in_skip = False
            
    def handle_data(self, data):
        if not self.in_skip:
            text = data.strip()
            if text:
                self.text.append(text)

def jina_fetch(url):
    """使用 Jina AI 提取内容"""
    try:
        jina_url = f"https://r.jina.ai/{url}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        req = urllib.request.Request(jina_url, headers=headers, timeout=15)
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')
            if content and len(content) > 100 and not content.startswith('{'):
                return {'success': True, 'content': content, 'source': 'jina'}
    except Exception as e:
        return {'success': False, 'error': str(e), 'source': 'jina'}
    return {'success': False, 'error': 'Empty content', 'source': 'jina'}

def basic_fetch(url, max_chars=30000):
    """基础抓取"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Referer': 'https://www.google.com/'
        }
        req = urllib.request.Request(url, headers=headers, timeout=20)
        
        # 创建 opener 以处理重定向
        opener = urllib.request.build_opener(
            urllib.request.HTTPRedirectHandler()
        )
        
        with opener.open(req) as response:
            # 检测编码
            content_type = response.headers.get('Content-Type', '')
            charset = 'utf-8'
            if 'charset=' in content_type:
                charset = content_type.split('charset=')[-1].split(';')[0].strip()
            
            content = response.read().decode(charset, errors='ignore')
            
            # 提取文本
            extractor = TextExtractor()
            extractor.feed(content)
            text = '\n'.join([t for t in extractor.text if len(t) > 10])
            
            # 清理多余空白
            text = re.sub(r'\n{3,}', '\n\n', text)
            
            if text and len(text) > 50:
                if len(text) > max_chars:
                    text = text[:max_chars] + "\n\n[内容已截断...]"
                return {'success': True, 'content': text, 'source': 'basic'}
                
    except Exception as e:
        return {'success': False, 'error': str(e), 'source': 'basic'}
    return {'success': False, 'error': 'Empty content', 'source': 'basic'}

def smart_fetch(url, max_chars=30000):
    """
    智能抓取：按优先级尝试多种方式
    """
    # 检查特殊网站
    is_wechat = 'mp.weixin.qq.com' in url
    is_xiaohongshu = 'xiaohongshu.com' in url or 'xhslink.com' in url
    
    # 1. 尝试 Jina（除微信外）
    if not is_wechat:
        result = jina_fetch(url)
        if result['success']:
            return result
    
    # 2. 保底方案
    result = basic_fetch(url, max_chars)
    if result['success']:
        return result
    
    # 全部失败
    return {
        'success': False,
        'error': 'All fetch methods failed',
        'url': url
    }

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(json.dumps({'error': 'No URL provided'}, ensure_ascii=False))
        sys.exit(1)
    
    url = sys.argv[1]
    max_chars = int(sys.argv[2]) if len(sys.argv) > 2 else 30000
    result = smart_fetch(url, max_chars)
    print(json.dumps(result, ensure_ascii=False, indent=2))