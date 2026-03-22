# 乳腺癌数据库 - 更新指南

## 📁 文件结构

```
biotech_database/
├── web/
│   ├── index.html          # 主网页文件
│   ├── data.json           # 数据文件 (可更新)
│   └── UPDATE_GUIDE.md     # 本文件
└── breast_cancer_overview.md  # Markdown版本
```

---

## 🔄 数据更新流程

### 方式一：从医药魔方手动获取数据

#### 步骤 1: 登录医药魔方
- 访问 https://www.pharmcube.com/product/media/index
- 使用已授权的账号登录

#### 步骤 2: 查找所需数据
在医药魔方中搜索：
- 乳腺癌流行病学数据
- 各分子分型流行病学
- 最新临床试验数据
- 治疗指南更新

#### 步骤 3: 复制数据到 data.json

**更新 epidemiology 部分：**
```json
{
  "epidemiology": {
    "united_states": {
      "newCases": {
        "value": 新的数值,
        "year": "2026 (est.)"
      },
      // ... 其他字段
    },
    "china": {
      // ...
    }
  }
}
```

**更新 treatment 部分：**
```json
{
  "treatment": {
    "earlyStage": {
      "hr_positive_her2_negative": [
        {
          "line": "1L Adjuvant",
          "biomarker": "新的biomarker",
          "regimen": "新的治疗方案",
          "notes": "备注信息",
          "keyTrial": "关键临床试验"
        }
      ]
    }
  }
}
```

**更新 pipeline 部分：**
```json
{
  "pipeline": [
    {
      "drug": "新药名称",
      "company": "公司",
      "mechanism": "机制",
      "indication": "适应症",
      "phase": "Phase 3",
      "status": "Approved/Active/Discontinued",
      "trial": "临床试验名"
    }
  ]
}
```

#### 步骤 4: 更新元数据
```json
{
  "metadata": {
    "version": "2026.01",  // 更新版本号
    "lastUpdated": "2026-XX-XX",  // 更新日期
    "nextScheduledUpdate": "2026-04-01",
    "dataSources": ["医药魔方", "SEER 2025", "NCCN v2.2026"]
  }
}
```

---

### 方式二：从其他数据源更新

#### 推荐数据源

| 数据源 | 网址 | 更新频率 | 数据类型 |
|--------|------|----------|----------|
| SEER | https://seer.cancer.gov/ | 年度 | 美国流行病学 |
| GLOBOCAN | https://gco.iarc.fr/ | 2-3年 | 全球流行病学 |
| NCCN | https://www.nccn.org/ | 季度 | 治疗指南 |
| FDA | https://www.fda.gov/ | 实时 | 药物批准 |
| 中国疾控中心 | https://weekly.chinacdc.cn/ | 月度 | 中国数据 |

#### 更新清单

每次更新时检查以下数据：

- [ ] **流行病学数据** - 发病率、死亡率、生存率
- [ ] **分子分型占比** - HR+/HER2-、HER2+、TNBC比例
- [ ] **治疗指南** - NCCN/ESMO/CSCO最新版本
- [ ] **Pipeline** - 新获批药物、新临床试验结果
- [ ] **医保/市场准入** - 中国NMPA、美国FDA、欧盟EMA

---

## 🚀 部署网页

### 本地查看
直接用浏览器打开 `index.html` 文件即可。

### 部署到服务器

#### 方案 1: GitHub Pages (免费)
1. 创建 GitHub 仓库
2. 上传 `index.html` 和 `data.json`
3. 在 Settings → Pages 中启用 GitHub Pages
4. 访问 `https://你的用户名.github.io/仓库名/`

#### 方案 2: Netlify (免费)
1. 访问 https://www.netlify.com/
2. 拖拽文件夹上传
3. 获得在线链接

#### 方案 3: 自有服务器
```bash
# 复制到 web 服务器目录
cp -r web/ /var/www/html/biotech-database/

# 或者使用 Python 临时服务器
cd web/
python3 -m http.server 8000
# 访问 http://localhost:8000
```

---

## 📝 数据版本管理

### 版本号规则
- 格式: `YYYY.MM` 或 `YYYY.MM.DD`
- 示例: `2025.03` (2025年3月版)
- 大更新: `2026.01` (新增大量数据)
- 小修正: `2025.03.15` (修正错误)

### 变更日志 (Changelog)
在 `data.json` 中添加变更记录：

```json
{
  "changelog": [
    {
      "version": "2026.01",
      "date": "2026-01-15",
      "changes": [
        "新增 2025年SEER数据",
        "更新NCCN指南至v2.2026",
        "添加Sacituzumab Govitecan一线数据"
      ]
    }
  ]
}
```

---

## 🎯 更新优先级

### P0 - 必须更新 (立即)
- 错误数据修正
- 已批准药物的状态变更
- 关键安全性信息

### P1 - 建议更新 (1个月内)
- 新批准的疗法
- 指南重大更新
- 年度流行病学数据

### P2 - 可选更新 (3个月内)
- Pipeline进展
- 新临床试验结果
- 细微数据调整

---

## 💡 提示

1. **备份旧数据**：更新前复制一份 `data.json.bak`
2. **验证JSON格式**：使用 https://jsonlint.com/ 检查格式
3. **测试网页**：更新后在浏览器中打开确认显示正常
4. **记录来源**：每个数据点尽量记录来源，便于追溯
5. **定期更新**：建议每季度至少更新一次

---

## 📞 技术支持

如有问题，可以：
- 查看 `index.html` 源代码了解数据结构
- 参考 `data.json` 中的示例格式
- 使用 JSON 验证工具检查语法

---

*最后更新: 2026-03-22*
