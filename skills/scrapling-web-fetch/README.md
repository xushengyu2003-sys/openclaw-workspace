# Scrapling Web Fetch

> 永久免费的网页提取方案 - 基于Node.js实现

## 快速开始

```bash
# 1. 安装依赖
npm install axios cheerio --save

# 2. 运行示例
node scrapling-fetch.js https://example.com 30000

# 3. 在OpenClaw中调用
const { smartFetch } = require('./scrapling-fetch.js');
const result = await smartFetch('https://example.com');
```

## 特性

- ✅ 无次数限制（永久免费）
- ✅ 支持微信公众号
- ✅ 自动选择最佳方案（Jina + Scrapling）
- ✅ 保留链接和图片
- ✅ 格式化输出

## 文件结构

```
scrapling-web-fetch/
├── SKILL.md          # 完整使用文档
├── README.md         # 快速开始
├── scrapling-fetch.js # 主脚本
└── scrapling-fetch.py # Python版本（可选）
```

## 支持的网站

- 微信公众号 ✅
- 英文博客 ✅
- Substack ✅
- Medium ✅
- GitHub ✅
- 技术文档 ✅

## 输出示例

```json
{
    "success": true,
    "title": "文章标题",
    "content": "# 标题\n\n正文内容...",
    "url": "https://example.com",
    "length": 15234,
    "method": "jina-reader"
}
```

## 许可

MIT License
