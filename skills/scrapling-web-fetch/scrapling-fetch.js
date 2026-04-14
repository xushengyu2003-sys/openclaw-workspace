#!/usr/bin/env node

/**
 * Scrapling Web Fetch Skill (Node.js版本)
 * 基于石臻说AI的《OpenClaw 永久免费的提取任何网页的终极方案》
 * 实现永久免费的网页提取方案
 */

const https = require('https');
const http = require('http');
const { JSDOM } = require('jsdom');
const { HTMLParser } = require('linkedom');
const axios = require('axios');

// 配置
const CONFIG = {
    maxChars: 30000,
    timeout: 30000,
    userAgents: [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    ]
};

// 随机User-Agent
function getRandomUserAgent() {
    return CONFIG.userAgents[Math.floor(Math.random() * CONFIG.userAgents.length)];
}

/**
 * 使用axios + cheerio（Node.js版本的html2text替代方案）
 * 直接提取主要内容
 */
async function scraplingFetchNode(url, maxChars = 30000) {
    console.log(`🔍 正在提取: ${url}`);
    console.log(`⏱️  等待 ${CONFIG.timeout / 1000} 秒...`);

    try {
        const response = await axios.get(url, {
            timeout: CONFIG.timeout,
            headers: {
                'User-Agent': getRandomUserAgent(),
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7',
                'Referer': 'https://www.google.com/',
                'DNT': '1',
                'Connection': 'keep-alive'
            },
            maxRedirects: 5
        });

        console.log('✅ 获取HTML完成');

        const html = response.data;

        // 提取标题
        const titleMatch = html.match(/<title>(.*?)<\/title>/i);
        const title = titleMatch ? titleMatch[1].trim() : url;

        // 使用cheerio提取主要内容（类似html2text的效果）
        const cheerio = require('cheerio');
        const $ = cheerio.load(html);

        // 移除不需要的元素
        $('nav, header, footer, aside, script, style, .advertisement, .ad, #comments, .sidebar, .related-posts').remove();

        // 尝试获取正文内容
        let content = '';

        // 优先级1: article标签
        if ($('#article').length) {
            content = $('#article').text();
        }
        // 优先级2: main标签
        else if ($('#main').length) {
            content = $('#main').text();
        }
        // 优先级3: .post-content
        else if ($('.post-content').length) {
            content = $('.post-content').text();
        }
        // 优先级4: [class*="content"]
        else {
            content = $('body').text();
        }

        // 清理内容
        content = content.replace(/\s+/g, ' ').trim();
        content = content.replace(/\n\s*\n/g, '\n\n');

        // 截断
        if (content.length > maxChars) {
            content = content.substring(0, maxChars) + '\n\n... [内容已截断]';
        }

        console.log(`✅ 提取完成 (长度: ${content.length} 字符)`);

        return {
            success: true,
            title: title,
            content: content,
            url: url,
            length: content.length
        };

    } catch (error) {
        if (error.code === 'ECONNABORTED') {
            return {
                success: false,
                error: `请求超时 (${CONFIG.timeout}秒)`
            };
        }
        return {
            success: false,
            error: `提取失败: ${error.message}`
        };
    }
}

/**
 * 方法1: 使用Jina Reader（每日200次限额）
 */
async function jinaReader(url, maxChars = 30000) {
    try {
        const jinaUrl = `https://r.jina.ai/${url}`;
        const response = await axios.get(jinaUrl, {
            timeout: CONFIG.timeout,
            headers: {
                'User-Agent': getRandomUserAgent()
            }
        });

        const content = response.data;

        // 提取标题
        const titleMatch = content.match(/^# (.*?)(?:\n|$)/m);
        const title = titleMatch ? titleMatch[1].trim() : url;

        return {
            success: true,
            title: title,
            content: content,
            url: url,
            method: 'jina-reader',
            length: content.length
        };

    } catch (error) {
        return {
            success: false,
            error: `Jina Reader失败: ${error.message}`,
            method: 'jina-reader'
        };
    }
}

/**
 * 方法2: 使用web_fetch（OpenClaw自带）
 */
async function webFetch(url, maxChars = 30000) {
    try {
        // 注意：这里的web_fetch调用需要OpenClaw的web_fetch API
        // 如果在Node.js环境中，使用axios模拟
        const response = await axios.get(url, {
            timeout: CONFIG.timeout,
            headers: {
                'User-Agent': getRandomUserAgent()
            },
            maxRedirects: 5
        });

        return {
            success: true,
            content: response.data,
            url: url,
            method: 'web-fetch',
            length: response.data.length
        };

    } catch (error) {
        return {
            success: false,
            error: `web_fetch失败: ${error.message}`,
            method: 'web-fetch'
        };
    }
}

/**
 * 智能选择最佳方案
 */
async function smartFetch(url, maxChars = 30000) {
    console.log('\n🤖 智能选择最佳提取方案...\n');

    // 优先级1: 微信公众号直接用Scrapling
    if (url.includes('mp.weixin.qq.com')) {
        console.log('📱 检测到微信公众号，直接使用Scrapling方案');
        return await scraplingFetchNode(url, maxChars);
    }

    // 优先级2: 尝试Jina Reader
    console.log('尝试方案1: Jina Reader (优先)');
    const jinaResult = await jinaReader(url, maxChars);
    if (jinaResult.success) {
        console.log('✅ Jina Reader成功');
        return jinaResult;
    } else {
        console.log(`⚠️  Jina Reader失败: ${jinaResult.error}`);
    }

    // 优先级3: 使用Scrapling
    console.log('\n降级方案: 使用Scrapling方案');
    return await scraplingFetchNode(url, maxChars);
}

// 命令行使用
if (require.main === module) {
    const args = process.argv.slice(2);

    if (args.length === 0) {
        console.log('🦞 Scrapling Web Fetch (Node.js版本)');
        console.log('=' .repeat(50));
        console.log('用法: node scrapling-fetch.js <URL> [maxChars]');
        console.log('示例: node scrapling-fetch.js https://example.com 30000');
        console.log('\n💡 提示:');
        console.log('  - 支持微信公众号、英文博客、技术文档等');
        console.log('  - 自动选择最佳方案（Jina + Scrapling混合）');
        console.log('  - 无次数限制，永久免费');
        console.log('  - maxChars默认30000字符\n');
        console.log('模块化使用:');
        console.log('  const { smartFetch } = require("./scrapling-fetch.js");');
        console.log('  const result = await smartFetch("https://example.com");');
        console.log('='.repeat(50));
        process.exit(0);
    }

    const url = args[0];
    const maxChars = args[1] ? parseInt(args[1]) : CONFIG.maxChars;

    smartFetch(url, maxChars)
        .then(result => {
            if (result.success) {
                console.log('\n' + '='.repeat(50));
                console.log('✅ 提取成功!');
                console.log('='.repeat(50));
                if (result.title) {
                    console.log(`\n📌 标题: ${result.title}`);
                }
                console.log(`📏 内容长度: ${result.length} 字符`);
                console.log(`\n📄 内容:\n${result.content}\n`);
                console.log('='.repeat(50));
            } else {
                console.error('\n❌ 提取失败:', result.error);
                process.exit(1);
            }
        })
        .catch(error => {
            console.error('❌ 错误:', error);
            process.exit(1);
        });
}

// 导出函数
module.exports = {
    scraplingFetchNode,
    jinaReader,
    webFetch,
    smartFetch
};
