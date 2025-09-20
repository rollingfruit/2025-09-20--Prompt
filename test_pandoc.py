#!/usr/bin/env python3
"""
测试Pandoc Word转换功能
验证JSON -> Markdown -> Word的转换流程
"""

import json
import os
import subprocess
import sys
from pathlib import Path

def check_pandoc():
    """检查Pandoc是否已安装"""
    try:
        result = subprocess.run(['pandoc', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            version = result.stdout.split('\n')[0]
            print(f"✅ Pandoc已安装: {version}")
            return True
        else:
            print("❌ Pandoc未正确安装")
            return False
    except FileNotFoundError:
        print("❌ 未找到Pandoc")
        print("请安装Pandoc: https://pandoc.org/installing.html")
        print("macOS: brew install pandoc")
        print("Ubuntu: sudo apt-get install pandoc")
        print("Windows: 下载安装包从官网")
        return False

def create_sample_data():
    """创建示例数据"""
    sample_data = {
        "completed_tasks": [
            {
                "task": "完成用户认证模块开发",
                "impact": "提升系统安全性，支持多种登录方式",
                "details": "实现了JWT token认证、OAuth2集成、密码加密存储"
            },
            {
                "task": "优化数据库查询性能",
                "impact": "查询响应时间降低60%",
                "details": "添加索引、重构复杂查询、实现查询缓存"
            }
        ],
        "next_week_plan": [
            {
                "task": "开发支付模块API",
                "priority": "High",
                "deadline": "2024-01-15"
            },
            {
                "task": "编写API文档",
                "priority": "Medium",
                "deadline": "2024-01-18"
            }
        ],
        "challenges": [
            {
                "issue": "数据库连接超时问题",
                "resolution": "优化连接池配置，增加连接超时重试机制"
            }
        ],
        "achievements": [
            "成功完成用户认证系统重构",
            "团队代码review效率提升30%"
        ],
        "learning": [
            "学习了Redis高级特性",
            "掌握了Docker容器化部署"
        ],
        "metrics": {
            "tasks_completed": 5,
            "hours_worked": 40,
            "meetings_attended": 8
        }
    }
    return sample_data

def json_to_markdown(data):
    """将JSON数据转换为Markdown"""
    lines = []
    
    # 标题
    lines.append("# 工作周报")
    lines.append("")
    lines.append("**生成时间:** 2024年1月15日")
    lines.append("")
    
    # 完成任务
    if data.get("completed_tasks"):
        lines.append("## 📋 本周完成任务")
        lines.append("")
        for i, task in enumerate(data["completed_tasks"], 1):
            lines.append(f"### {i}. {task['task']}")
            lines.append(f"**业务影响:** {task['impact']}")
            if task.get('details'):
                lines.append(f"**技术细节:** {task['details']}")
            lines.append("")
    
    # 下周计划
    if data.get("next_week_plan"):
        lines.append("## 📅 下周工作计划")
        lines.append("")
        for task in data["next_week_plan"]:
            priority_emoji = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
            emoji = priority_emoji.get(task.get("priority", ""), "")
            deadline = f" (截止: {task['deadline']})" if task.get('deadline') else ""
            lines.append(f"- {emoji} {task['task']}{deadline}")
        lines.append("")
    
    # 挑战
    if data.get("challenges"):
        lines.append("## 🚧 遇到的挑战")
        lines.append("")
        for i, challenge in enumerate(data["challenges"], 1):
            lines.append(f"### {i}. {challenge['issue']}")
            if challenge.get('resolution'):
                lines.append(f"**解决方案:** {challenge['resolution']}")
            lines.append("")
    
    # 成就
    if data.get("achievements"):
        lines.append("## 🏆 主要成就")
        lines.append("")
        for achievement in data["achievements"]:
            lines.append(f"- {achievement}")
        lines.append("")
    
    # 学习
    if data.get("learning"):
        lines.append("## 📚 学习和成长")
        lines.append("")
        for learning_item in data["learning"]:
            lines.append(f"- {learning_item}")
        lines.append("")
    
    # 指标
    if data.get("metrics"):
        lines.append("## 📊 关键指标")
        lines.append("")
        lines.append("| 指标 | 数值 |")
        lines.append("|------|------|")
        
        metrics = data["metrics"]
        if metrics.get("tasks_completed"):
            lines.append(f"| 完成任务数 | {metrics['tasks_completed']} |")
        if metrics.get("hours_worked"):
            lines.append(f"| 工作时长 | {metrics['hours_worked']} 小时 |")
        if metrics.get("meetings_attended"):
            lines.append(f"| 参加会议 | {metrics['meetings_attended']} 次 |")
        lines.append("")
    
    # 页脚
    lines.append("---")
    lines.append("*此周报由AI助手生成*")
    
    return "\n".join(lines)

def markdown_to_word(markdown_content, output_path, template_path=None):
    """使用Pandoc将Markdown转换为Word"""
    try:
        # 创建临时Markdown文件
        temp_md = "temp_report.md"
        with open(temp_md, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        # 构建Pandoc命令
        cmd = [
            'pandoc',
            temp_md,
            '-o', output_path,
            '--from', 'markdown',
            '--to', 'docx'
        ]
        
        # 如果有模板文件，添加模板参数
        if template_path and os.path.exists(template_path):
            cmd.extend(['--reference-doc', template_path])
            print(f"📄 使用模板: {template_path}")
        
        print(f"🔄 转换命令: {' '.join(cmd)}")
        
        # 执行转换
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # 清理临时文件
        if os.path.exists(temp_md):
            os.remove(temp_md)
        
        if result.returncode == 0:
            print(f"✅ 转换成功: {output_path}")
            if os.path.exists(output_path):
                file_size = os.path.getsize(output_path)
                print(f"📏 文件大小: {file_size} 字节")
            return True
        else:
            print(f"❌ 转换失败: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ 转换异常: {e}")
        return False

def create_template_docx():
    """创建一个基础的Word模板文件"""
    template_content = """# 企业周报模板

这是一个示例模板文档。

## 标题样式

### 子标题样式

正文内容样式。

- 列表项目1
- 列表项目2

| 表格列1 | 表格列2 |
|---------|---------|
| 内容1   | 内容2   |

---

页脚内容
"""
    
    template_md = "template.md"
    template_docx = "template.docx"
    
    try:
        # 创建模板Markdown
        with open(template_md, 'w', encoding='utf-8') as f:
            f.write(template_content)
        
        # 转换为Word模板
        cmd = ['pandoc', template_md, '-o', template_docx]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # 清理临时文件
        if os.path.exists(template_md):
            os.remove(template_md)
        
        if result.returncode == 0:
            print(f"✅ 创建模板成功: {template_docx}")
            return template_docx
        else:
            print(f"❌ 创建模板失败: {result.stderr}")
            return None
            
    except Exception as e:
        print(f"❌ 创建模板异常: {e}")
        return None

def main():
    """主函数"""
    print("=== Pandoc Word转换测试 ===\n")
    
    # 检查Pandoc
    if not check_pandoc():
        sys.exit(1)
    
    print("\n" + "="*50)
    
    # 创建示例数据
    print("📊 创建示例数据...")
    sample_data = create_sample_data()
    
    # 保存示例JSON
    json_file = "sample_report.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(sample_data, f, ensure_ascii=False, indent=2)
    print(f"✅ 示例数据保存到: {json_file}")
    
    # 转换为Markdown
    print("\n🔄 转换为Markdown...")
    markdown_content = json_to_markdown(sample_data)
    
    # 保存Markdown
    md_file = "sample_report.md"
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    print(f"✅ Markdown保存到: {md_file}")
    
    # 创建模板
    print("\n📄 创建Word模板...")
    template_path = create_template_docx()
    
    # 转换为Word (无模板)
    print("\n🔄 转换为Word (无模板)...")
    word_file1 = "sample_report_basic.docx"
    success1 = markdown_to_word(markdown_content, word_file1)
    
    # 转换为Word (有模板)
    if template_path:
        print("\n🔄 转换为Word (使用模板)...")
        word_file2 = "sample_report_styled.docx"
        success2 = markdown_to_word(markdown_content, word_file2, template_path)
    else:
        success2 = False
    
    # 总结
    print("\n" + "="*50)
    print("📋 测试总结:")
    print(f"✅ JSON数据生成: 成功")
    print(f"✅ Markdown转换: 成功")
    print(f"{'✅' if success1 else '❌'} Word转换(基础): {'成功' if success1 else '失败'}")
    print(f"{'✅' if success2 else '❌'} Word转换(模板): {'成功' if success2 else '失败'}")
    
    if success1 or success2:
        print("\n🎉 Pandoc Word转换验证通过！")
        print("💡 可以继续实现Word导出API")
    else:
        print("\n❌ Pandoc Word转换验证失败")
        print("🔧 请检查Pandoc安装和配置")

if __name__ == "__main__":
    main()