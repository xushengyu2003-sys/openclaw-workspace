# OpenClaw 技能批量安装脚本
# 生成时间: 2026-03-21
# 共 18 个技能

# Top 10 必备技能
echo "=========================================="
echo "正在安装 Top 10 必备技能..."
echo "=========================================="

npx clawhub@latest install self-improving-agent
npx clawhub@latest install find-skills
npx clawhub@latest install summarize
npx clawhub@latest install agent-browser
npx clawhub@latest install skill-vetter
npx clawhub@latest install gog
npx clawhub@latest install github
npx clawhub@latest install ontology
npx clawhub@latest install proactive-agent
npx clawhub@latest install weather

# 内容处理技能
echo "=========================================="
echo "正在安装内容处理技能..."
echo "=========================================="

npx clawhub@latest install nano-pdf
npx clawhub@latest install markdown-converter
npx clawhub@latest install youtube-watcher
npx clawhub@latest install video-frames
npx clawhub@latest install openai-whisper
npx clawhub@latest install word-docx

# Email 技能
echo "=========================================="
echo "正在安装 Email 技能..."
echo "=========================================="

npx clawhub@latest install himalaya
npx clawhub@latest install imap-smtp-email

echo "=========================================="
echo "所有技能安装完成！"
echo "=========================================="
