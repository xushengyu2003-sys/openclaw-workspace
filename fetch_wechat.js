const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  
  try {
    await page.goto('https://mp.weixin.qq.com/s/OZNc1MjdJEe2NtVarwp0AQ', { 
      waitUntil: 'networkidle',
      timeout: 30000 
    });
    
    // 等待文章正文加载
    await page.waitForSelector('#js_content, .rich_media_content', { timeout: 10000 });
    
    // 获取文章标题
    const title = await page.$eval('#activity_name, .rich_media_title', el => el.innerText).catch(() => '无标题');
    
    // 获取文章内容
    const content = await page.$eval('#js_content, .rich_media_content', el => el.innerText);
    
    // 获取发布者
    const author = await page.$eval('#js_name, .profile_nickname', el => el.innerText).catch(() => '未知');
    
    console.log('=== TITLE ===');
    console.log(title);
    console.log('\n=== AUTHOR ===');
    console.log(author);
    console.log('\n=== CONTENT ===');
    console.log(content);
    
  } catch (e) {
    console.error('Error:', e.message);
    // 尝试获取页面 HTML
    const html = await page.content();
    console.log('\n=== PAGE HTML (first 5000 chars) ===');
    console.log(html.substring(0, 5000));
  }
  
  await browser.close();
})();
