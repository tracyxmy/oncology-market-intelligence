#!/usr/bin/env python3
"""
乳腺癌数据库更新脚本
用于从 data.json 更新 index.html 中的关键数据
"""

import json
import re
from datetime import datetime
from pathlib import Path

def load_data(filepath="data.json"):
    """加载JSON数据文件"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def update_html_timestamp(html_content):
    """更新HTML中的时间戳"""
    now = datetime.now().strftime("%B %d, %Y")
    # 更新 lastUpdated
    pattern = r'(<span id="lastUpdated">).*?(</span>)'
    replacement = r'\g<1>' + now + r'\g<2>'
    return re.sub(pattern, replacement, html_content)

def update_metadata_in_html(html_content, data):
    """更新元数据"""
    meta = data.get('metadata', {})
    version = meta.get('version', 'Unknown')
    
    # 更新版本号
    pattern = r'(<span class="card-badge">).*?(</span>)'
    replacement = r'\g<1>' + f"Q1 {version[:4]}" + r'\g<2>'
    html_content = re.sub(pattern, replacement, html_content, count=1)
    
    return html_content

def generate_changelog_entry(data):
    """生成变更日志条目"""
    meta = data.get('metadata', {})
    version = meta.get('version', 'Unknown')
    date = meta.get('lastUpdated', datetime.now().strftime('%Y-%m-%d'))
    
    entry = f"""
    <!-- Update {version} - {date} -->
    <!-- 
    Changes:
    - Data version updated to {version}
    - Last updated: {date}
    - Sources: {', '.join(meta.get('dataSources', []))}
    -->
    """
    return entry

def validate_data(data):
    """验证数据完整性"""
    errors = []
    
    # 检查必需字段
    required_sections = ['metadata', 'epidemiology', 'subtypes', 'treatment']
    for section in required_sections:
        if section not in data:
            errors.append(f"Missing required section: {section}")
    
    # 检查元数据
    meta = data.get('metadata', {})
    if 'version' not in meta:
        errors.append("Missing version in metadata")
    if 'lastUpdated' not in meta:
        errors.append("Missing lastUpdated in metadata")
    
    # 检查流行病学数据
    epi = data.get('epidemiology', {})
    required_regions = ['united_states', 'china', 'global']
    for region in required_regions:
        if region not in epi:
            errors.append(f"Missing epidemiology data for: {region}")
    
    if errors:
        print("❌ Data validation errors:")
        for error in errors:
            print(f"  - {error}")
        return False
    
    print("✅ Data validation passed!")
    return True

def print_summary(data):
    """打印数据摘要"""
    meta = data.get('metadata', {})
    epi = data.get('epidemiology', {})
    
    print("\n" + "="*50)
    print(f"📊 乳腺癌数据库 - 数据摘要")
    print("="*50)
    print(f"版本: {meta.get('version', 'N/A')}")
    print(f"最后更新: {meta.get('lastUpdated', 'N/A')}")
    print(f"下次计划更新: {meta.get('nextScheduledUpdate', 'N/A')}")
    print(f"数据源: {', '.join(meta.get('dataSources', []))}")
    print("-"*50)
    
    # 流行病学摘要
    us = epi.get('united_states', {})
    cn = epi.get('china', {})
    global_data = epi.get('global', {})
    
    print(f"\n🇺🇸 美国新发病例: {us.get('newCases', {}).get('value', 'N/A'):,}")
    print(f"🇨🇳 中国新发病例: {cn.get('newCases', {}).get('value', 'N/A'):,}")
    print(f"🌍 全球新发病例: {global_data.get('newCases', {}).get('value', 'N/A'):,}")
    
    # 分子分型
    subtypes = data.get('subtypes', {})
    print(f"\n🧬 分子分型占比:")
    for key, subtype in subtypes.items():
        print(f"  - {subtype.get('name', key)}: US {subtype.get('usPrevalence', 'N/A')}%, CN {subtype.get('chinaPrevalence', 'N/A')}%")
    
    # Pipeline
    pipeline = data.get('pipeline', [])
    print(f"\n💊 Pipeline药物数量: {len(pipeline)}")
    approved = [p for p in pipeline if 'Approved' in p.get('status', '')]
    print(f"   已批准: {len(approved)}")
    
    print("="*50 + "\n")

def create_backup(filepath):
    """创建备份文件"""
    backup_path = filepath + ".bak"
    Path(filepath).rename(backup_path)
    print(f"✅ Backup created: {backup_path}")
    return backup_path

def main():
    """主函数"""
    print("🚀 乳腺癌数据库更新工具")
    print("-" * 40)
    
    # 加载数据
    try:
        data = load_data("data.json")
        print("✅ Data loaded successfully")
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return
    
    # 验证数据
    if not validate_data(data):
        print("\n⚠️  Please fix data issues before proceeding.")
        return
    
    # 显示摘要
    print_summary(data)
    
    # 询问是否更新HTML
    response = input("是否更新 index.html? (y/n): ").strip().lower()
    if response == 'y':
        try:
            # 读取HTML
            with open("index.html", 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # 创建备份
            create_backup("index.html")
            
            # 更新HTML
            html_content = update_html_timestamp(html_content)
            html_content = update_metadata_in_html(html_content, data)
            
            # 保存
            with open("index.html", 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            print("✅ index.html updated successfully!")
            
        except Exception as e:
            print(f"❌ Error updating HTML: {e}")
            return
    
    print("\n✨ Done!")

if __name__ == "__main__":
    main()
