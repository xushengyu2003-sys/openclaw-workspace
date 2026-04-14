# Web Content Fetcher Tools

## web_content_fetch

Extract content from any webpage using smart fallback strategy.

### Input

```json
{
  "url": "string - URL to fetch",
  "max_chars": "number - Max characters to return (default: 30000)"
}
```

### Output

```json
{
  "success": true/false,
  "content": "extracted text content",
  "source": "jina|scrapling|basic"
}
```

### Strategy

1. **Jina AI** - Clean Markdown extraction, 200 requests/day limit
2. **Scrapling** - Bypass anti-crawling, unlimited, handles WeChat/Xiaohongshu
3. **Basic Fetch** - Fallback using raw HTTP request

### Supported Sites

- ✅ WeChat Articles (微信公众号)
- ✅ Xiaohongshu (小红书)
- ✅ Feishu Docs (飞书文档)
- ✅ X/Twitter
- ✅ Zhihu (知乎)
- ✅ CSDN
- ✅ General websites