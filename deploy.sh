#!/bin/bash
# GitHub Pages 部署脚本
# 使用方式: ./deploy.sh

set -e

echo "🚀 开始部署到 GitHub Pages..."

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查 git
if ! command -v git &> /dev/null; then
    echo -e "${RED}❌ Git 未安装，请先安装 Git${NC}"
    exit 1
fi

# 读取 GitHub 用户名
echo -e "${YELLOW}请输入你的 GitHub 用户名:${NC}"
read -r GITHUB_USER

if [ -z "$GITHUB_USER" ]; then
    echo -e "${RED}❌ GitHub 用户名不能为空${NC}"
    exit 1
fi

REPO_NAME="breast-cancer-database"
GITHUB_REPO="https://github.com/$GITHUB_USER/$REPO_NAME.git"

echo -e "${GREEN}✓ 将部署到: $GITHUB_REPO${NC}"

# 初始化 git（如果不存在）
if [ ! -d ".git" ]; then
    echo "📦 初始化 Git 仓库..."
    git init
    git branch -M main
fi

# 配置 git
echo "⚙️  配置 Git..."
if [ -z "$(git config user.name)" ]; then
    git config user.name "Biotech Database Bot"
fi
if [ -z "$(git config user.email)" ]; then
    git config user.email "bot@biotech-database.com"
fi

# 添加远程仓库
echo "🔗 添加远程仓库..."
git remote remove origin 2>/dev/null || true
git remote add origin "$GITHUB_REPO"

# 创建 CNAME 文件（可选）
# echo "yourdomain.com" > CNAME

# 添加所有文件
echo "📁 添加文件到 Git..."
git add -A

# 提交
echo "💾 提交更改..."
git commit -m "Deploy Breast Cancer Database - $(date '+%Y-%m-%d %H:%M:%S')" || echo -e "${YELLOW}⚠️  没有需要提交的更改${NC}"

# 推送到 GitHub
echo -e "${YELLOW}📤 推送到 GitHub...${NC}"
echo "请确保已在 GitHub 上创建仓库: $REPO_NAME"
echo "访问: https://github.com/new"
echo ""
read -p "按回车继续推送到 GitHub..."

if git push -u origin main --force; then
    echo -e "${GREEN}✅ 推送成功！${NC}"
else
    echo -e "${RED}❌ 推送失败${NC}"
    echo "请检查："
    echo "  1. GitHub 仓库是否已创建: https://github.com/new?name=$REPO_NAME"
    echo "  2. 是否有权限推送"
    echo "  3. 是否已配置 SSH Key 或输入了正确的密码"
    exit 1
fi

# 输出结果
echo ""
echo -e "${GREEN}🎉 部署完成！${NC}"
echo ""
echo "📊 网页将可在以下地址访问："
echo -e "${GREEN}   https://$GITHUB_USER.github.io/$REPO_NAME/${NC}"
echo ""
echo "⚠️  注意："
echo "   1. 首次部署后需要等待 1-2 分钟"
echo "   2. 访问 Settings → Pages 确认部署状态"
echo "   3. 确保仓库设置为 Public"
echo ""
echo "📖 后续更新："
echo "   修改文件后再次运行 ./deploy.sh"
