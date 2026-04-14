const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

// 技能列表
const skills = [
  // Top 10 必备
  'self-improving-agent',
  'find-skills',
  'summarize',
  'agent-browser',
  'skill-vetter',
  'gog',
  'github',
  'ontology',
  'proactive-agent',
  'weather',
  // 内容处理
  'nano-pdf',
  'markdown-converter',
  'youtube-watcher',
  'video-frames',
  'openai-whisper',
  'word-docx',
  // Email
  'himalaya',
  'imap-smtp-email'
];

const skillsDir = 'C:\\Users\\Think\\.openclaw\\workspace\\skills';
const logFile = path.join(skillsDir, 'install-log.txt');

// 确保目录存在
if (!fs.existsSync(skillsDir)) {
  fs.mkdirSync(skillsDir, { recursive: true });
}

function log(message) {
  const timestamp = new Date().toISOString();
  const logMessage = `[${timestamp}] ${message}\n`;
  fs.appendFileSync(logFile, logMessage);
  console.log(message);
}

function installSkill(skill, retryCount = 0) {
  const maxRetries = 3;
  const retryDelay = 5000; // 5秒
  
  try {
    log(`📦 正在安装: ${skill} ...`);
    
    const result = execSync(
      `npx clawhub@latest install ${skill} --force`,
      { 
        cwd: skillsDir,
        encoding: 'utf-8',
        timeout: 120000
      }
    );
    
    log(`✅ 安装成功: ${skill}`);
    return true;
    
  } catch (error) {
    const errorMsg = error.message || error.toString();
    
    if (errorMsg.includes('Rate limit') && retryCount < maxRetries) {
      log(`⏳ ${skill} 遇到速率限制，${retryDelay/1000}秒后重试 (${retryCount + 1}/${maxRetries})...`);
      
      // 等待后重试
      const start = Date.now();
      while (Date.now() - start < retryDelay) {
        // 阻塞等待
      }
      
      return installSkill(skill, retryCount + 1);
    }
    
    log(`❌ 安装失败: ${skill}`);
    log(`   错误: ${errorMsg.substring(0, 200)}`);
    return false;
  }
}

// 主程序
console.log('========================================');
console.log('🚀 OpenClaw 技能批量安装器');
console.log(`📋 共 ${skills.length} 个技能待安装`);
console.log('========================================\n');

const results = {
  success: [],
  failed: []
};

// 逐个安装
for (let i = 0; i < skills.length; i++) {
  const skill = skills[i];
  console.log(`\n[${i + 1}/${skills.length}]`);
  
  const success = installSkill(skill);
  
  if (success) {
    results.success.push(skill);
  } else {
    results.failed.push(skill);
  }
  
  // 每个技能之间延迟 3 秒
  if (i < skills.length - 1) {
    console.log('⏳ 等待 3 秒...');
    const start = Date.now();
    while (Date.now() - start < 3000) {
      // 阻塞等待
    }
  }
}

// 总结
console.log('\n========================================');
console.log('📊 安装结果总结');
console.log('========================================');
console.log(`✅ 成功: ${results.success.length} 个`);
results.success.forEach(s => console.log(`   ✓ ${s}`));

if (results.failed.length > 0) {
  console.log(`\n❌ 失败: ${results.failed.length} 个`);
  results.failed.forEach(s => console.log(`   ✗ ${s}`));
  console.log('\n💡 你可以稍后重新运行此脚本安装失败的技能');
}

console.log(`\n📝 详细日志: ${logFile}`);
console.log('========================================');

// 保存失败的技能列表供下次使用
if (results.failed.length > 0) {
  const failedFile = path.join(skillsDir, 'failed-skills.json');
  fs.writeFileSync(failedFile, JSON.stringify(results.failed, null, 2));
  console.log(`💾 失败的技能列表已保存到: ${failedFile}`);
}
