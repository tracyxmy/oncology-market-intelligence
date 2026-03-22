# Breast Cancer Database

## 🔗 访问地址

### 临时链接（当前可用）
https://chat-topic-contributions-divorce.trycloudflare.com

### 永久链接（部署后）
https://[your-username].github.io/breast-cancer-database/

---

## 🚀 快速部署到 GitHub Pages

### 步骤 1: 创建 GitHub 仓库
1. 访问 https://github.com/new
2. 仓库名: `breast-cancer-database`
3. 选择 **Public**
4. 点击 **Create repository**

### 步骤 2: 运行部署脚本
```bash
cd /root/.openclaw/workspace/biotech_database/web
./deploy.sh
```

或手动执行：
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/你的用户名/breast-cancer-database.git
git push -u origin main
```

### 步骤 3: 启用 GitHub Pages
1. 进入仓库 → Settings → Pages
2. Source 选择 **Deploy from a branch**
3. Branch 选择 **main** → **/(root)**
4. 点击 **Save**

### 步骤 4: 等待部署
- 等待 1-2 分钟
- 访问 `https://你的用户名.github.io/breast-cancer-database/`

---

## 📊 网页内容

### 已有 Tab
1. **Overview** - 核心指标概览
2. **Epidemiology** - 美国/中国/全球流行病学数据
3. **Treatment Paradigm** - 分子分型和治疗框架
4. **Standard of Care** - 各线治疗方案
5. **Pipeline** - 最新管线动态

### 新增 Tab
6. **Competitive** - 竞争格局对比（已获批 + Phase 3 Pipeline）
   - HR+/HER2-: CDK4/6抑制剂、AKT抑制剂、oral SERD
   - HER2+: T-DXd、T-DM1、Tucatinib等
   - TNBC: SG、Pembro、PARP抑制剂
   - Phase 3 Pipeline: Inavolisib (EMA approved May 2025)、Camizestrant、Dato-DXd等
7. **Sales** - 2023-2024销售数据
8. **Drugs** - 药物详情（点击展开）

---

## 🔄 如何更新数据

### 从医药魔方更新
1. 登录 https://www.pharmcube.com/product/media/index
2. 查找最新数据
3. 编辑 `drugs_data.json` 文件
4. 重新部署

### 自动更新脚本
```bash
python3 update.py
```

---

## 📁 文件说明

| 文件 | 说明 |
|------|------|
| `index.html` | 主网页文件 |
| `data.json` | 流行病学数据 |
| `drugs_data.json` | 药物详细数据 |
| `update.py` | 数据更新脚本 |
| `deploy.sh` | GitHub部署脚本 |
| `UPDATE_GUIDE.md` | 详细更新指南 |

---

## 📅 更新历史

### v1.1 (2026-03-22)
- 更新 Competitive Landscape
- 添加 Phase 3 Pipeline 数据（按biomarker分类）
- 添加 Inavolisib (EMA approved May 2025)、Camizestrant、Dato-DXd等
- 包含完整疗效和安全性数据

### v1.0 (2026-03-22)
- 初始版本
- 5个基础Tab + 3个新增Tab
- 包含完整的流行病学、治疗、竞争格局、销售数据

---

## 💡 后续扩展计划

### 可以添加的癌种
- [ ] 非小细胞肺癌 (NSCLC)
- [ ] 结直肠癌 (CRC)
- [ ] 胃癌 (Gastric)
- [ ] 肝癌 (HCC)

### 可以添加的功能
- [ ] 数据自动同步医药魔方API
- [ ] 图表可视化
- [ ] 搜索功能
- [ ] 导出PDF

---

**数据更新提醒**: 建议每季度更新一次数据
