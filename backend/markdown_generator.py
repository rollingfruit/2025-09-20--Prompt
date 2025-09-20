"""
Markdown生成器
将WeeklyReport对象转换为格式化的Markdown文档
"""

from datetime import datetime
from typing import List
from .models import WeeklyReport, CompletedTask, NextWeekTask, Challenge

class MarkdownGenerator:
    """Markdown生成器类"""
    
    @staticmethod
    def generate_markdown(report: WeeklyReport) -> str:
        """
        生成高级Markdown格式的周报
        
        Args:
            report: WeeklyReport对象
            
        Returns:
            str: 高级Markdown格式的周报内容
        """
        lines = []
        
        # 标题和日期 - 使用更精美的格式
        current_date = datetime.now().strftime("%Y年%m月%d日")
        lines.append(f"# 📊 工作周报")
        lines.append(f"")
        lines.append(f"<div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>")
        lines.append(f"<h2 style='margin: 0; text-align: center;'>📅 {current_date}</h2>")
        lines.append(f"<p style='margin: 10px 0 0 0; text-align: center; opacity: 0.9;'>Weekly Performance Report</p>")
        lines.append(f"</div>")
        lines.append("")
        
        # 已完成任务 - 使用卡片式布局
        if report.completed_tasks:
            lines.append("## 📋 本周完成任务")
            lines.append("")
            lines.append('<div style="display: grid; gap: 16px; margin: 20px 0;">')
            
            for i, task in enumerate(report.completed_tasks, 1):
                # 根据任务类型设置不同的渐变色
                gradient_colors = [
                    ("135deg, #667eea 0%, #764ba2 100%", "#ffffff"),  # 蓝紫渐变
                    ("135deg, #f093fb 0%, #f5576c 100%", "#ffffff"),  # 粉红渐变  
                    ("135deg, #4facfe 0%, #00f2fe 100%", "#ffffff"),  # 蓝青渐变
                    ("135deg, #43e97b 0%, #38f9d7 100%", "#ffffff"),  # 绿青渐变
                    ("135deg, #fa709a 0%, #fee140 100%", "#ffffff"),  # 粉黄渐变
                ]
                gradient, text_color = gradient_colors[(i-1) % len(gradient_colors)]
                
                lines.append(f'<div style="background: linear-gradient({gradient}); border-radius: 12px; padding: 20px; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);">')
                lines.append(f'<h3 style="color: {text_color}; margin: 0 0 12px 0; font-size: 1.2em; font-weight: 600;">✨ {i}. {task.task}</h3>')
                lines.append(f'<div style="background: rgba(255, 255, 255, 0.9); border-radius: 8px; padding: 12px; margin: 8px 0;">')
                lines.append(f'<p style="margin: 0; color: #374151;"><strong>🎯 业务影响:</strong> {task.impact}</p>')
                if task.details:
                    lines.append(f'<p style="margin: 8px 0 0 0; color: #6b7280;"><strong>🔧 技术细节:</strong> {task.details}</p>')
                lines.append('</div>')
                lines.append('</div>')
            
            lines.append('</div>')
            lines.append("")
        
        # 下周计划
        if report.next_week_plan:
            lines.append("## 📅 下周工作计划")
            lines.append("")
            
            # 按优先级分组
            high_priority = [t for t in report.next_week_plan if t.priority.value == "High"]
            medium_priority = [t for t in report.next_week_plan if t.priority.value == "Medium"]
            low_priority = [t for t in report.next_week_plan if t.priority.value == "Low"]
            
            if high_priority:
                lines.append("### 🔴 高优先级")
                for task in high_priority:
                    deadline_text = f" (截止时间: {task.deadline})" if task.deadline else ""
                    lines.append(f"- {task.task}{deadline_text}")
                lines.append("")
            
            if medium_priority:
                lines.append("### 🟡 中优先级")
                for task in medium_priority:
                    deadline_text = f" (截止时间: {task.deadline})" if task.deadline else ""
                    lines.append(f"- {task.task}{deadline_text}")
                lines.append("")
            
            if low_priority:
                lines.append("### 🟢 低优先级")
                for task in low_priority:
                    deadline_text = f" (截止时间: {task.deadline})" if task.deadline else ""
                    lines.append(f"- {task.task}{deadline_text}")
                lines.append("")
        
        # 遇到的挑战
        if report.challenges:
            lines.append("## 🚧 遇到的挑战")
            lines.append("")
            for i, challenge in enumerate(report.challenges, 1):
                lines.append(f"### {i}. {challenge.issue}")
                if challenge.resolution:
                    lines.append(f"**解决方案:** {challenge.resolution}")
                lines.append("")
        
        # 主要成就
        if report.achievements:
            lines.append("## 🏆 主要成就")
            lines.append("")
            for achievement in report.achievements:
                lines.append(f"- {achievement}")
            lines.append("")
        
        # 学习和成长
        if report.learning:
            lines.append("## 📚 学习和成长")
            lines.append("")
            for learning_item in report.learning:
                lines.append(f"- {learning_item}")
            lines.append("")
        
        # 关键指标 - 使用高级表格样式
        if report.metrics:
            lines.append("## 📊 关键指标")
            lines.append("")
            lines.append('<div style="margin: 20px 0;">')
            lines.append('<table style="width: 100%; border-collapse: collapse; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); border-radius: 8px; overflow: hidden;">')
            lines.append('<thead>')
            lines.append('<tr style="background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%); color: white;">')
            lines.append('<th style="padding: 12px 15px; text-align: left; font-weight: 600;">📊 指标项目</th>')
            lines.append('<th style="padding: 12px 15px; text-align: center; font-weight: 600;">📈 数值</th>')
            lines.append('<th style="padding: 12px 15px; text-align: center; font-weight: 600;">🎯 状态</th>')
            lines.append('</tr>')
            lines.append('</thead>')
            lines.append('<tbody>')
            
            if report.metrics.tasks_completed is not None:
                status_color = "#10b981" if report.metrics.tasks_completed >= 5 else "#f59e0b" if report.metrics.tasks_completed >= 3 else "#ef4444"
                status_text = "优秀" if report.metrics.tasks_completed >= 5 else "良好" if report.metrics.tasks_completed >= 3 else "待提升"
                lines.append(f'<tr style="border-bottom: 1px solid #e5e7eb;">')
                lines.append(f'<td style="padding: 12px 15px; background: linear-gradient(90deg, #f8fafc 0%, #f1f5f9 100%);">✅ 完成任务数</td>')
                lines.append(f'<td style="padding: 12px 15px; text-align: center; font-weight: bold; color: {status_color};">{report.metrics.tasks_completed}</td>')
                lines.append(f'<td style="padding: 12px 15px; text-align: center;"><span style="background: {status_color}; color: white; padding: 4px 8px; border-radius: 12px; font-size: 0.8em;">{status_text}</span></td>')
                lines.append('</tr>')
            
            if report.metrics.hours_worked is not None:
                status_color = "#10b981" if report.metrics.hours_worked >= 40 else "#f59e0b" if report.metrics.hours_worked >= 30 else "#ef4444"
                status_text = "充实" if report.metrics.hours_worked >= 40 else "正常" if report.metrics.hours_worked >= 30 else "偏少"
                lines.append(f'<tr style="border-bottom: 1px solid #e5e7eb;">')
                lines.append(f'<td style="padding: 12px 15px; background: linear-gradient(90deg, #fef7ff 0%, #faf5ff 100%);">⏰ 工作时长</td>')
                lines.append(f'<td style="padding: 12px 15px; text-align: center; font-weight: bold; color: {status_color};">{report.metrics.hours_worked} 小时</td>')
                lines.append(f'<td style="padding: 12px 15px; text-align: center;"><span style="background: {status_color}; color: white; padding: 4px 8px; border-radius: 12px; font-size: 0.8em;">{status_text}</span></td>')
                lines.append('</tr>')
            
            if report.metrics.meetings_attended is not None:
                status_color = "#10b981" if report.metrics.meetings_attended <= 5 else "#f59e0b" if report.metrics.meetings_attended <= 8 else "#ef4444"
                status_text = "合理" if report.metrics.meetings_attended <= 5 else "偏多" if report.metrics.meetings_attended <= 8 else "过多"
                lines.append(f'<tr style="border-bottom: 1px solid #e5e7eb;">')
                lines.append(f'<td style="padding: 12px 15px; background: linear-gradient(90deg, #f0fdf4 0%, #ecfdf5 100%);">🎯 参加会议</td>')
                lines.append(f'<td style="padding: 12px 15px; text-align: center; font-weight: bold; color: {status_color};">{report.metrics.meetings_attended} 次</td>')
                lines.append(f'<td style="padding: 12px 15px; text-align: center;"><span style="background: {status_color}; color: white; padding: 4px 8px; border-radius: 12px; font-size: 0.8em;">{status_text}</span></td>')
                lines.append('</tr>')
            
            lines.append('</tbody>')
            lines.append('</table>')
            lines.append('</div>')
            lines.append("")
        
        # 页脚
        lines.append("---")
        lines.append("*此周报由AI助手生成*")
        
        return "\n".join(lines)
    
    @staticmethod
    def generate_simple_markdown(report: WeeklyReport) -> str:
        """
        生成简化版Markdown格式的周报
        
        Args:
            report: WeeklyReport对象
            
        Returns:
            str: 简化的Markdown格式周报内容
        """
        lines = []
        
        # 标题
        lines.append("# 工作周报")
        lines.append("")
        
        # 完成任务
        if report.completed_tasks:
            lines.append("## 已完成任务")
            for task in report.completed_tasks:
                lines.append(f"- {task.task}: {task.impact}")
            lines.append("")
        
        # 下周计划
        if report.next_week_plan:
            lines.append("## 下周计划")
            for task in report.next_week_plan:
                priority_emoji = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
                emoji = priority_emoji.get(task.priority.value, "")
                lines.append(f"- {emoji} {task.task}")
            lines.append("")
        
        # 挑战
        if report.challenges:
            lines.append("## 挑战")
            for challenge in report.challenges:
                lines.append(f"- {challenge.issue}")
            lines.append("")
        
        return "\n".join(lines)