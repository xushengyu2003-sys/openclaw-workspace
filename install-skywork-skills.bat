# Skywork 办公技能套件安装脚本
# 生成时间: 2026-03-22

echo "=========================================="
echo "正在安装 Skywork Office Skills..."
echo "=========================================="

cd C:\Users\Think\.openclaw\workspace\skills

# 安装 Skywork 技能套件
echo "📊 安装 skywork-ppt..."
npx clawhub@latest install skywork-ppt --force

echo "🎨 安装 skywork-design..."
npx clawhub@latest install skywork-design --force

echo "📈 安装 skywork-excel..."
npx clawhub@latest install skywork-excel --force

echo "📝 安装 skywork-document..."
npx clawhub@latest install skywork-document --force

echo "🔍 安装 skywork-search..."
npx clawhub@latest install skywork-search --force

echo "=========================================="
echo "✅ Skywork 技能套件安装完成！"
echo "=========================================="
echo ""
echo "使用方法："
echo "1. 重启 OpenClaw Gateway"
echo "2. 使用 Prompt 模板生成专业PPT"
echo ""
echo "Prompt模板示例："
echo '"帮我做一份关于[主题]的PPT，[N]页。风格参考[McKinsey咨询报告]，配色使用[深蓝+白+浅灰]。请先用Deep Research搜索最新的[行业]数据，引用具体数字和来源。每页不超过[5]个要点，标题[28]号，正文[16]号，每页必须有一张配图或图表，留白不少于30%。"'
