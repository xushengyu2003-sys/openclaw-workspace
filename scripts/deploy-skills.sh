#!/bin/bash

# OpenClaw Skills Automated Deployment Script
# 用于自动化部署Top 20 OpenClaw技能
# 作者: OpenClaw Assistant
# 日期: 2026-03-09

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印函数
print_header() {
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}========================================${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ️  $1${NC}"
}

# 检查命令是否存在
check_command() {
    if ! command -v $1 &> /dev/null; then
        print_error "$1 未安装，请先安装"
        return 1
    fi
    return 0
}

# 安装Node.js (如果未安装)
install_nodejs() {
    print_header "检查 Node.js"

    if check_command node; then
        local version=$(node --version)
        print_success "Node.js 已安装: $version"
        return 0
    fi

    print_info "尝试安装 Node.js..."

    # 检测操作系统
    if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
        print_error "Windows系统请手动安装Node.js: https://nodejs.org/"
        return 1
    else
        curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
        sudo apt-get install -y nodejs
        print_success "Node.js 安装完成: $(node --version)"
    fi
}

# 安装Git
install_git() {
    print_header "检查 Git"

    if check_command git; then
        local version=$(git --version)
        print_success "Git 已安装: $version"
        return 0
    fi

    print_info "尝试安装 Git..."

    if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
        print_error "Windows系统请手动安装Git: https://git-scm.com/"
        return 1
    else
        sudo apt-get install -y git
        print_success "Git 安装完成: $(git --version)"
    fi
}

# 部署MemOS
deploy_memos() {
    print_header "部署 MemOS (AI Memory OS)"
    print_info "Stars: 6,283 | 语言: Python"

    if [ ! -d "../MemTensor/MemOS" ]; then
        cd ../MemTensor 2>/dev/null || mkdir -p ../MemTensor && cd ../MemTensor
        git clone https://github.com/MemTensor/MemOS.git
        cd MemOS

        print_info "安装 MemOS 依赖..."
        npm install || print_error "MemOS依赖安装失败"

        print_info "启动 MemOS..."
        npm run deploy || print_error "MemOS部署失败"
        print_success "MemOS 部署完成"
    else
        print_info "MemOS 已存在，跳过"
    fi
}

# 部署OpenViking
deploy_openviking() {
    print_header "部署 OpenViking (上下文数据库)"
    print_info "Stars: 5,077 | 语言: Python"

    if [ ! -d "../volcengine/OpenViking" ]; then
        cd ../volcengine 2>/dev/null || mkdir -p ../volcengine && cd ../volcengine
        git clone https://github.com/volcengine/OpenViking.git
        cd OpenViking

        print_info "按提示配置 OpenViking..."
        read -p "按 Enter 继续配置..."
        npm install || print_error "OpenViking依赖安装失败"

        print_success "OpenViking 准备就绪"
    else
        print_info "OpenViking 已存在，跳过"
    fi
}

# 部署lobster
deploy_lobster() {
    print_header "部署 Lobster (工作流Shell)"
    print_info "Stars: 766 | 语言: TypeScript"

    if [ ! -d "../openclaw/lobster" ]; then
        cd ../openclaw 2>/dev/null || mkdir -p ../openclaw && cd ../openclaw
        git clone https://github.com/openclaw/lobster.git
        cd lobster

        print_info "安装 Lobster 依赖..."
        npm install || print_error "Lobster依赖安装失败"

        print_success "Lobster 安装完成"
    else
        print_info "Lobster 已存在，跳过"
    fi
}

# 部署clawsec
deploy_clawsec() {
    print_header "部署 ClawSec (安全套件)"
    print_info "Stars: 655 | 语言: JavaScript"

    if [ ! -d "../prompt-security/clawsec" ]; then
        cd ../prompt-security 2>/dev/null || mkdir -p ../prompt-security && cd ../prompt-security
        git clone https://github.com/prompt-security/clawsec.git
        cd clawsec

        print_info "安装 ClawSec..."
        npm install || print_error "ClawSec安装失败"

        print_info "运行安全审计..."
        npm run audit || print_error "安全审计失败"

        print_success "ClawSec 部署完成"
    else
        print_info "ClawSec 已存在，跳过"
    fi
}

# 部署XiaohongshuSkills
deploy_xiaohongshu() {
    print_header "部署 XiaohongshuSkills (小红书自动化)"
    print_info "Stars: 1,681 | 语言: Python"

    if [ ! -d "../white0dew/XiaohongshuSkills" ]; then
        cd ../white0dew 2>/dev/null || mkdir -p ../white0dew && cd ../white0dew
        git clone https://github.com/white0dew/XiaohongshuSkills.git
        cd XiaohongshuSkills

        print_success "XiaohongshuSkills 下载完成"
        print_info "请手动配置: 查看 README.md"
    else
        print_info "XiaohongshuSkills 已存在，跳过"
    fi
}

# 部署skillshare
deploy_skillshare() {
    print_header "部署 SkillShare (跨工具同步)"
    print_info "Stars: 786 | 语言: Go"

    if ! command -v skillshare &> /dev/null; then
        print_info "安装 SkillShare..."
        go install github.com/runkids/skillshare@latest || print_error "SkillShare安装失败"
        print_success "SkillShare 安装完成"
    else
        print_info "SkillShare 已安装"
    fi
}

# 部署openclaw-backup
deploy_backup() {
    print_header "部署 openclaw-backup (备份工具)"
    print_info "Stars: 730 | 语言: Shell"

    if [ ! -d "../LeoYeAI/openclaw-backup" ]; then
        cd ../LeoYeAI 2>/dev/null || mkdir -p ../LeoYeAI && cd ../LeoYeAI
        git clone https://github.com/LeoYeAI/openclaw-backup.git
        cd openclaw-backup

        print_success "openclaw-backup 下载完成"
    else
        print_info "openclaw-backup 已存在，跳过"
    fi
}

# 安装技能目录clawhub
deploy_clawhub() {
    print_header "安装官方技能目录 clawhub"
    print_info "Stars: 4,768 | 语言: TypeScript"

    if [ ! -d "../openclaw/clawhub" ]; then
        cd ../openclaw 2>/dev/null || mkdir -p ../openclaw && cd ../openclaw
        git clone https://github.com/openclaw/clawhub.git
        cd clawhub

        print_success "clawhub 下载完成"
        print_info "访问 https://clawhub.ai 安装技能"
    else
        print_info "clawhub 已存在，跳过"
    fi
}

# 显示部署总结
show_summary() {
    print_header "✨ 部署完成总结"

    echo -e "${GREEN}已部署的核心组件:${NC}"
    echo "1. MemOS - AI Memory OS (记忆系统)"
    echo "2. OpenViking - 上下文数据库"
    echo "3. Lobster - 工作流Shell"
    echo "4. ClawSec - 安全套件"

    echo -e "\n${GREEN}可选工具:${NC}"
    echo "5. SkillShare - 跨工具同步"
    echo "6. openclaw-backup - 备份工具"

    echo -e "\n${GREEN}国内特色:${NC}"
    echo "7. XiaohongshuSkills - 小红书自动化"

    echo -e "\n${GREEN}学习资源:${NC}"
    echo "8. clawhub - 官方技能目录"

    echo -e "\n${YELLOW}后续步骤:${NC}"
    echo "1. 阅读 docs/top-20-openclaw-skills.md 了解详情"
    echo "2. 配置环境变量 (如需要)"
    echo "3. 在OpenClaw中启用新技能"
    echo "4. 访问 https://clawhub.ai 浏览更多技能"

    print_header "📚 推荐阅读"
    echo "📖 docs/top-20-openclaw-skills.md - 详细报告"
    echo "🌐 https://docs.openclaw.ai - 官方文档"
    echo "💬 https://discord.com/invite/clawd - 社区支持"
}

# 主函数
main() {
    clear
    print_header "🚀 OpenClaw Skills 自动化部署"
    echo "开始时间: $(date '+%Y-%m-%d %H:%M:%S')"
    echo ""

    # 检查是否在workspace目录
    if [[ ! -f "../MEMORY.md" ]]; then
        print_error "请在此脚本所在目录的父目录运行"
        exit 1
    fi

    # 1. 安装基础工具
    install_nodejs
    echo ""
    install_git
    echo ""

    # 2. 部署核心技能
    deploy_memos
    echo ""
    deploy_openviking
    echo ""
    deploy_lobster
    echo ""
    deploy_clawsec
    echo ""

    # 3. 部署可选工具
    deploy_skillshare
    echo ""
    deploy_backup
    echo ""
    deploy_xiaohongshu
    echo ""
    deploy_clawhub

    echo ""
    show_summary

    echo ""
    print_success "部署流程完成！"
    echo "完成时间: $(date '+%Y-%m-%d %H:%M:%S')"
}

# 运行主函数
main
