const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

async function convertMarkdownToPDF(inputFile, outputFile) {
  const markdownContent = fs.readFileSync(inputFile, 'utf-8');
  
  // 简单的 Markdown 转 HTML（基本转换）
  let html = markdownContent
    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/```[\s\S]*?```/g, match => `<pre><code>${match.slice(3, -3)}</code></pre>`)
    .replace(/^\- (.*$)/gim, '<li>$1</li>')
    .replace(/(<li>.*<\/li>\n)+/g, match => `<ul>${match}</ul>`)
    .replace(/\n/g, '<br>');

  const fullHtml = `
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="UTF-8">
      <style>
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; max-width: 800px; margin: 40px auto; padding: 20px; color: #333; }
        h1 { color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }
        h2 { color: #34495e; margin-top: 30px; }
        h3 { color: #7f8c8d; }
        code { background: #f4f4f4; padding: 2px 6px; border-radius: 3px; font-family: Consolas, monospace; }
        pre { background: #f4f4f4; padding: 15px; border-radius: 5px; overflow-x: auto; }
        pre code { background: none; padding: 0; }
        ul { padding-left: 20px; }
        li { margin: 5px 0; }
      </style>
    </head>
    <body>${html}</body>
    </html>
  `;

  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent(fullHtml);
  await page.pdf({ 
    path: outputFile, 
    format: 'A4',
    margin: { top: '20mm', right: '20mm', bottom: '20mm', left: '20mm' },
    printBackground: true
  });
  await browser.close();
  console.log(`✅ Converted: ${inputFile} -> ${outputFile}`);
}

// 转换所有文章
const articlesDir = 'C:\\Users\\Think\\.openclaw\\workspace\\articles';
const articles = [
  ['goose-article-main.md', 'goose-article-main.pdf'],
  ['goose-article-wechat.md', 'goose-article-wechat.pdf'],
  ['goose-article-xiaohongshu.md', 'goose-article-xiaohongshu.pdf'],
  ['goose-article-video-script.md', 'goose-article-video-script.pdf']
];

(async () => {
  for (const [input, output] of articles) {
    const inputPath = path.join(articlesDir, input);
    const outputPath = path.join(articlesDir, output);
    if (fs.existsSync(inputPath)) {
      await convertMarkdownToPDF(inputPath, outputPath);
    } else {
      console.log(`⚠️ File not found: ${inputPath}`);
    }
  }
  console.log('\n🎉 All conversions completed!');
})();
