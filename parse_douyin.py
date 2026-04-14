import re

with open('video_page.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 搜索标题
title_match = re.search(r'<title>(.*?)</title>', content)
if title_match:
    print('Title:', title_match.group(1))

# 搜索描述
desc_match = re.search(r'<meta[^>]*description[^>]*content=["\'](.*?)["\']', content)
if desc_match:
    print('Desc:', desc_match.group(1))

# 搜索 SSR 数据
ssr_match = re.search(r'window\._SSR_HYDRATED_DATA\s*=\s*({.*?});', content, re.DOTALL)
if ssr_match:
    print('Found SSR data')

print('Total length:', len(content))

# 搜索视频相关信息
video_match = re.search(r'"desc":"([^"]+)"', content)
if video_match:
    print('Video desc:', video_match.group(1))

# 搜索作者信息
author_match = re.search(r'"nickname":"([^"]+)"', content)
if author_match:
    print('Author:', author_match.group(1))
