"""
Word文档导出服务
使用Pandoc将Markdown转换为Word文档
"""

import os
import tempfile
import subprocess
import logging
from typing import Optional
from datetime import datetime
from .models import WeeklyReport
from .markdown_generator import MarkdownGenerator

logger = logging.getLogger(__name__)

class WordExportService:
    """Word导出服务类"""
    
    def __init__(self):
        """初始化服务"""
        self.template_path = self._get_template_path()
        self._check_pandoc()
    
    def _check_pandoc(self) -> bool:
        """检查Pandoc是否可用"""
        try:
            result = subprocess.run(['pandoc', '--version'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                version = result.stdout.split('\n')[0]
                logger.info(f"Pandoc可用: {version}")
                return True
            else:
                logger.error("Pandoc检查失败")
                return False
        except (FileNotFoundError, subprocess.TimeoutExpired) as e:
            logger.error(f"Pandoc不可用: {e}")
            return False
    
    def _get_template_path(self) -> Optional[str]:
        """获取Word模板路径"""
        # 查找模板文件
        template_locations = [
            os.path.join(os.path.dirname(__file__), "..", "templates", "word_template.docx"),
            os.path.join(os.path.dirname(__file__), "..", "template.docx"),
            "template.docx"
        ]
        
        for location in template_locations:
            if os.path.exists(location):
                logger.info(f"找到Word模板: {location}")
                return os.path.abspath(location)
        
        logger.warning("未找到Word模板文件，将使用默认样式")
        return None
    
    def export_to_word(self, report: WeeklyReport, filename: Optional[str] = None) -> str:
        """
        导出周报为Word文档
        
        Args:
            report: WeeklyReport对象
            filename: 输出文件名，如果不指定则自动生成
            
        Returns:
            str: 生成的Word文件路径
            
        Raises:
            Exception: 导出失败时抛出异常
        """
        try:
            # 生成高级Markdown内容 - 为Word导出优化
            markdown_content = self._generate_word_optimized_markdown(report)
            
            # 生成输出文件名
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"weekly_report_{timestamp}.docx"
            
            # 确保文件名以.docx结尾
            if not filename.endswith('.docx'):
                filename += '.docx'
            
            # 创建输出文件路径
            output_dir = tempfile.gettempdir()
            output_path = os.path.join(output_dir, filename)
            
            # 转换为Word
            self._convert_to_word(markdown_content, output_path)
            
            logger.info(f"Word文档导出成功: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Word导出失败: {str(e)}")
            raise Exception(f"Word导出失败: {str(e)}")
    
    def _generate_word_optimized_markdown(self, report: WeeklyReport) -> str:
        """
        生成专门为Word导出优化的Markdown格式
        Word不支持HTML和CSS，所以需要使用纯Markdown格式
        """
        lines = []
        
        # 标题和日期
        current_date = datetime.now().strftime("%Y年%m月%d日")
        lines.append("# 📊 工作周报")
        lines.append("")
        lines.append(f"**日期：** {current_date}")
        lines.append("")
        lines.append("---")
        lines.append("")
        
        # 已完成任务 - Word友好格式
        if report.completed_tasks:
            lines.append("## 📋 本周完成任务")
            lines.append("")
            
            for i, task in enumerate(report.completed_tasks, 1):
                lines.append(f"### ✨ {i}. {task.task}")
                lines.append("")
                lines.append(f"**🎯 业务影响：** {task.impact}")
                lines.append("")
                if task.details:
                    lines.append(f"**🔧 技术细节：** {task.details}")
                    lines.append("")
                lines.append("---")
                lines.append("")
        
        # 下周计划 - 表格格式
        if report.next_week_plan:
            lines.append("## 📅 下周工作计划")
            lines.append("")
            
            # Word支持的表格格式
            lines.append("| 优先级 | 任务 | 截止时间 |")
            lines.append("|--------|------|----------|")
            
            for task in report.next_week_plan:
                priority_emoji = {"High": "🔴 高", "Medium": "🟡 中", "Low": "🟢 低"}
                priority_text = priority_emoji.get(task.priority.value, task.priority.value)
                deadline_text = task.deadline if task.deadline else "待定"
                lines.append(f"| {priority_text} | {task.task} | {deadline_text} |")
            
            lines.append("")
        
        # 遇到的挑战
        if report.challenges:
            lines.append("## 🚧 遇到的挑战")
            lines.append("")
            for i, challenge in enumerate(report.challenges, 1):
                lines.append(f"### ⚠️ {i}. {challenge.issue}")
                lines.append("")
                if challenge.resolution:
                    lines.append(f"**💡 解决方案：** {challenge.resolution}")
                    lines.append("")
        
        # 主要成就
        if report.achievements:
            lines.append("## 🏆 主要成就")
            lines.append("")
            for achievement in report.achievements:
                lines.append(f"- ⭐ {achievement}")
            lines.append("")
        
        # 学习和成长
        if report.learning:
            lines.append("## 📚 学习和成长")
            lines.append("")
            for learning_item in report.learning:
                lines.append(f"- 📖 {learning_item}")
            lines.append("")
        
        # 关键指标 - Word友好的表格
        if report.metrics:
            lines.append("## 📊 关键指标")
            lines.append("")
            lines.append("| 📊 指标项目 | 📈 数值 | 🎯 评价 |")
            lines.append("|-------------|--------|---------|")
            
            if report.metrics.tasks_completed is not None:
                status_text = "优秀" if report.metrics.tasks_completed >= 5 else "良好" if report.metrics.tasks_completed >= 3 else "待提升"
                lines.append(f"| ✅ 完成任务数 | {report.metrics.tasks_completed} | {status_text} |")
            
            if report.metrics.hours_worked is not None:
                status_text = "充实" if report.metrics.hours_worked >= 40 else "正常" if report.metrics.hours_worked >= 30 else "偏少"
                lines.append(f"| ⏰ 工作时长 | {report.metrics.hours_worked} 小时 | {status_text} |")
            
            if report.metrics.meetings_attended is not None:
                status_text = "合理" if report.metrics.meetings_attended <= 5 else "偏多" if report.metrics.meetings_attended <= 8 else "过多"
                lines.append(f"| 🎯 参加会议 | {report.metrics.meetings_attended} 次 | {status_text} |")
            
            lines.append("")
        
        # 页脚
        lines.append("---")
        lines.append("")
        lines.append("**生成信息：**")
        lines.append("")
        lines.append(f"- 📅 生成时间：{datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}")
        lines.append("- 🤖 生成工具：AI周报生成器")
        lines.append("- 📋 文档版本：1.0")
        
        return "\n".join(lines)
    
    def _convert_to_word(self, markdown_content: str, output_path: str):
        """
        使用Pandoc将Markdown转换为Word
        
        Args:
            markdown_content: Markdown内容
            output_path: 输出文件路径
        """
        # 创建临时Markdown文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', 
                                       encoding='utf-8', delete=False) as temp_md:
            temp_md.write(markdown_content)
            temp_md_path = temp_md.name
        
        try:
            # 构建Pandoc命令
            cmd = [
                'pandoc',
                temp_md_path,
                '-o', output_path,
                '--from', 'markdown',
                '--to', 'docx'
            ]
            
            # 如果有模板，添加模板参数
            if self.template_path:
                cmd.extend(['--reference-doc', self.template_path])
                logger.info(f"使用Word模板: {self.template_path}")
            
            # 执行转换
            logger.info(f"执行Pandoc转换: {' '.join(cmd)}")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode != 0:
                raise Exception(f"Pandoc转换失败: {result.stderr}")
            
            # 检查输出文件
            if not os.path.exists(output_path):
                raise Exception("输出文件未生成")
            
            file_size = os.path.getsize(output_path)
            logger.info(f"Word文档生成成功，大小: {file_size} 字节")
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_md_path):
                os.unlink(temp_md_path)
    
    def create_default_template(self) -> str:
        """
        创建默认Word模板
        
        Returns:
            str: 模板文件路径
        """
        template_markdown = """# 企业周报模板

## 标题样式示例

### 子标题样式示例

这是正文样式示例。支持**粗体**和*斜体*文本。

#### 列表样式

- 无序列表项目1
- 无序列表项目2
  - 嵌套列表项目
  - 另一个嵌套项目

1. 有序列表项目1
2. 有序列表项目2

#### 表格样式

| 列标题1 | 列标题2 | 列标题3 |
|---------|---------|---------|
| 数据1   | 数据2   | 数据3   |
| 数据4   | 数据5   | 数据6   |

#### 引用样式

> 这是一个引用块的示例。
> 可以用来突出显示重要信息。

#### 代码样式

```
这是代码块样式示例
支持等宽字体显示
```

---

**页脚信息：** 模板创建时间 - {datetime.now().strftime('%Y年%m月%d日')}
"""
        
        try:
            # 创建模板目录
            template_dir = os.path.join(os.path.dirname(__file__), "..", "templates")
            os.makedirs(template_dir, exist_ok=True)
            
            # 生成模板文件路径
            template_docx_path = os.path.join(template_dir, "word_template.docx")
            
            # 创建临时Markdown文件
            with tempfile.NamedTemporaryFile(mode='w', suffix='.md', 
                                           encoding='utf-8', delete=False) as temp_md:
                temp_md.write(template_markdown)
                temp_md_path = temp_md.name
            
            try:
                # 使用Pandoc生成模板
                cmd = ['pandoc', temp_md_path, '-o', template_docx_path]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                
                if result.returncode == 0:
                    logger.info(f"默认Word模板创建成功: {template_docx_path}")
                    self.template_path = template_docx_path
                    return template_docx_path
                else:
                    raise Exception(f"模板创建失败: {result.stderr}")
                    
            finally:
                # 清理临时文件
                if os.path.exists(temp_md_path):
                    os.unlink(temp_md_path)
                    
        except Exception as e:
            logger.error(f"创建默认模板失败: {str(e)}")
            raise Exception(f"创建默认模板失败: {str(e)}")

# 全局Word导出服务实例
word_export_service = WordExportService()