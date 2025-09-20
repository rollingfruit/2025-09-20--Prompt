"""
LLM服务模块
处理与智谱AI的集成
"""

import json
import os
import logging
from typing import Dict, Any, Optional
from zai import ZhipuAiClient
from dotenv import load_dotenv
from .models import WeeklyReport, GenerateRequest
from .demo_data import get_demo_weekly_report, should_use_demo_mode

# 加载环境变量
load_dotenv()

logger = logging.getLogger(__name__)

class LLMService:
    """LLM服务类"""
    
    def __init__(self):
        """初始化LLM服务"""
        self.api_key = os.getenv("ZHIPU_API_KEY")
        if not self.api_key:
            logger.warning("未设置ZHIPU_API_KEY环境变量")
            self.client = None
        else:
            self.client = ZhipuAiClient(api_key=self.api_key)
        
        # 加载系统提示词
        self.system_prompt = self._load_system_prompt()
    
    def _load_system_prompt(self) -> str:
        """加载系统提示词"""
        try:
            prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", "system_prompt.txt")
            with open(prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            logger.error("系统提示词文件未找到")
            return self._get_default_prompt()
    
    def _get_default_prompt(self) -> str:
        """获取默认系统提示词"""
        return """你是一个专业的周报生成助手。你的任务是将用户提供的无序工作文本转换为结构化的周报JSON格式。

请严格按照以下JSON Schema格式返回内容：

{
  "completed_tasks": [
    {
      "task": "任务描述",
      "impact": "业务影响或成果",
      "details": "技术细节或备注（可选）"
    }
  ],
  "next_week_plan": [
    {
      "task": "计划任务",
      "priority": "High/Medium/Low",
      "deadline": "预计完成时间（可选）"
    }
  ],
  "challenges": [
    {
      "issue": "遇到的挑战描述",
      "resolution": "解决方案或计划（可选）"
    }
  ],
  "achievements": [
    "主要成就描述"
  ],
  "learning": [
    "学习收获描述"
  ],
  "metrics": {
    "tasks_completed": 数字,
    "hours_worked": 数字,
    "meetings_attended": 数字
  }
}

要求：
1. 必须返回有效的JSON格式
2. 从用户文本中提取相关信息，如果某些字段没有对应信息，可以留空或设置为合理的默认值
3. 保持专业的语言风格
4. completed_tasks 和 next_week_plan 是必需字段
5. 如果用户文本中没有明确的数据，请根据描述内容合理推断metrics中的数值
6. 优先级请根据任务的重要性和紧急程度合理分配

请仅返回JSON格式的响应，不要包含其他解释性文字。"""
    
    def generate_prompt(self, content: str, template_schema: Optional[Dict[str, Any]] = None) -> str:
        """
        生成动态提示词
        
        Args:
            content: 用户输入的原始文本
            template_schema: 可选的模板结构
            
        Returns:
            str: 构建好的提示词
        """
        if template_schema:
            logger.info(f"使用自定义模板: {template_schema.get('template_name', '未命名')}")
            return self._build_dynamic_prompt(template_schema)
        
        return self.system_prompt
    
    def _build_dynamic_prompt(self, template_schema: Dict[str, Any]) -> str:
        """
        根据模板Schema构建动态提示词
        
        Args:
            template_schema: 模板结构定义
            
        Returns:
            str: 动态构建的提示词
        """
        template_name = template_schema.get('template_name', '自定义模板')
        sections = template_schema.get('sections', [])
        output_format = template_schema.get('output_format', {})
        
        prompt_parts = [
            f"你是一个专业的{template_name}生成助手。",
            "你的任务是将用户提供的无序工作文本转换为结构化的JSON格式。",
            "",
            "请严格按照以下JSON Schema格式返回内容：",
            "",
            "{"
        ]
        
        # 构建JSON结构
        json_structure = []
        for section in sections:
            section_id = section.get('id', 'section')
            section_title = section.get('title', '章节')
            section_type = section.get('type', 'custom')
            section_format = section.get('format', 'list')
            is_required = section.get('required', False)
            properties = section.get('properties', {})
            
            # 根据格式生成字段结构
            if section_format == 'list':
                item_props = properties.get('item_properties', [])
                if item_props:
                    # 构建对象数组
                    obj_example = {}
                    for prop in item_props:
                        field_name = prop.get('field', 'field')
                        field_title = prop.get('title', '字段')
                        field_type = prop.get('type', 'text')
                        prop_required = prop.get('required', False)
                        
                        if field_type == 'priority':
                            obj_example[field_name] = "High/Medium/Low"
                        elif field_type == 'date':
                            obj_example[field_name] = "YYYY-MM-DD格式日期"
                        elif field_type == 'number':
                            obj_example[field_name] = "数字"
                        else:
                            obj_example[field_name] = f"{field_title}内容"
                        
                        if prop_required:
                            obj_example[field_name] += "（必需）"
                        else:
                            obj_example[field_name] += "（可选）"
                    
                    json_structure.append(f'  "{section_id}": [')
                    json_structure.append('    {')
                    for i, (key, value) in enumerate(obj_example.items()):
                        comma = "," if i < len(obj_example) - 1 else ""
                        json_structure.append(f'      "{key}": "{value}"{comma}')
                    json_structure.append('    }')
                    json_structure.append('  ],')
                else:
                    json_structure.append(f'  "{section_id}": [')
                    json_structure.append(f'    "{section_title}项目描述"')
                    json_structure.append('  ],')
            
            elif section_format == 'table':
                columns = properties.get('columns', [])
                if columns:
                    obj_example = {}
                    for col in columns:
                        field_name = col.get('field', 'field')
                        field_title = col.get('title', '字段')
                        field_type = col.get('type', 'text')
                        
                        if field_type == 'priority':
                            obj_example[field_name] = "High/Medium/Low"
                        elif field_type == 'date':
                            obj_example[field_name] = "YYYY-MM-DD"
                        elif field_type == 'number':
                            obj_example[field_name] = "数字"
                        else:
                            obj_example[field_name] = f"{field_title}内容"
                    
                    json_structure.append(f'  "{section_id}": [')
                    json_structure.append('    {')
                    for i, (key, value) in enumerate(obj_example.items()):
                        comma = "," if i < len(obj_example) - 1 else ""
                        json_structure.append(f'      "{key}": "{value}"{comma}')
                    json_structure.append('    }')
                    json_structure.append('  ],')
                else:
                    json_structure.append(f'  "{section_id}": [],')
            
            else:  # paragraph, key_value
                json_structure.append(f'  "{section_id}": [')
                json_structure.append(f'    "{section_title}相关内容"')
                json_structure.append('  ],')
        
        # 移除最后的逗号
        if json_structure and json_structure[-1].endswith(','):
            json_structure[-1] = json_structure[-1][:-1]
        
        json_structure.append('}')
        
        prompt_parts.extend(json_structure)
        prompt_parts.extend([
            "",
            "要求：",
            "1. 必须返回有效的JSON格式",
            "2. 从用户文本中提取相关信息，如果某些字段没有对应信息，可以留空或设置为合理的默认值",
            "3. 保持专业的语言风格"
        ])
        
        # 添加必需字段说明
        required_sections = [s.get('id') for s in sections if s.get('required', False)]
        if required_sections:
            prompt_parts.append(f"4. {', '.join(required_sections)} 是必需字段")
        
        # 添加优先级说明
        priority_sections = [s.get('id') for s in sections 
                           if s.get('properties', {}).get('enable_priority', False)]
        if priority_sections:
            prompt_parts.append("5. 优先级请根据任务的重要性和紧急程度合理分配")
        
        prompt_parts.extend([
            "",
            "请仅返回JSON格式的响应，不要包含其他解释性文字。"
        ])
        
        return "\n".join(prompt_parts)
    
    def _convert_chinese_fields(self, data: dict) -> dict:
        """
        将中文字段名转换为英文字段名
        """
        # 字段映射表
        field_mapping = {
            "本周完成任务": "completed_tasks",
            "下周工作计划": "next_week_plan", 
            "遇到的挑战": "challenges",
            "主要成就": "achievements",
            "学习和成长": "learning",
            "关键指标": "metrics"
        }
        
        converted = {}
        
        for chinese_key, value in data.items():
            # 获取对应的英文键名
            english_key = field_mapping.get(chinese_key, chinese_key)
            
            # 转换具体的数据结构
            if english_key == "completed_tasks":
                converted[english_key] = self._convert_tasks(value)
            elif english_key == "next_week_plan":
                converted[english_key] = self._convert_plans(value)
            elif english_key == "challenges":
                converted[english_key] = self._convert_challenges(value)
            elif english_key in ["achievements", "learning"]:
                # 确保是字符串数组
                if isinstance(value, list):
                    converted[english_key] = [str(item) for item in value]
                else:
                    converted[english_key] = []
            elif english_key == "metrics":
                converted[english_key] = self._convert_metrics(value)
            else:
                converted[english_key] = value
        
        return converted
    
    def _convert_tasks(self, tasks_data):
        """转换任务数据"""
        if not isinstance(tasks_data, list):
            return []
        
        converted_tasks = []
        for task in tasks_data:
            if isinstance(task, dict):
                if "item" in task and "value" in task:
                    # 处理 item/value 格式
                    converted_tasks.append({
                        "task": task["item"],
                        "impact": task["value"]
                    })
                elif "task" in task:
                    # 已经是正确格式
                    converted_tasks.append(task)
                else:
                    # 尝试从其他字段构建
                    converted_tasks.append({
                        "task": str(list(task.values())[0]) if task.values() else "未知任务",
                        "impact": str(list(task.values())[1]) if len(task.values()) > 1 else "提升效率"
                    })
            else:
                # 如果是字符串，转换为任务格式
                converted_tasks.append({
                    "task": str(task),
                    "impact": "完成既定目标"
                })
        
        return converted_tasks
    
    def _convert_plans(self, plans_data):
        """转换计划数据"""
        if not isinstance(plans_data, list):
            return []
        
        converted_plans = []
        for plan in plans_data:
            if isinstance(plan, dict):
                if "task" in plan:
                    # 已经是正确格式
                    converted_plans.append(plan)
                else:
                    # 从字典构建
                    plan_text = str(list(plan.values())[0]) if plan.values() else "未知计划"
                    converted_plans.append({
                        "task": plan_text,
                        "priority": "Medium"
                    })
            else:
                # 如果是字符串，解析优先级和截止时间
                plan_text = str(plan)
                priority = "Medium"
                deadline = None
                
                # 简单的优先级检测
                if "紧急" in plan_text or "重要" in plan_text:
                    priority = "High"
                elif "可选" in plan_text or "有时间" in plan_text:
                    priority = "Low"
                
                # 简单的截止时间提取
                import re
                deadline_match = re.search(r'\(截止[：:]\s*([^)]+)\)', plan_text)
                if deadline_match:
                    deadline = deadline_match.group(1)
                    plan_text = re.sub(r'\s*\(截止[：:].*?\)', '', plan_text)
                
                converted_plans.append({
                    "task": plan_text.strip(),
                    "priority": priority,
                    "deadline": deadline
                })
        
        return converted_plans
    
    def _convert_challenges(self, challenges_data):
        """转换挑战数据"""
        if not isinstance(challenges_data, list):
            return []
        
        converted_challenges = []
        for challenge in challenges_data:
            if isinstance(challenge, dict):
                if "issue" in challenge:
                    converted_challenges.append(challenge)
                else:
                    # 从字典构建
                    issue_text = str(list(challenge.values())[0]) if challenge.values() else "未知挑战"
                    resolution_text = str(list(challenge.values())[1]) if len(challenge.values()) > 1 else None
                    converted_challenges.append({
                        "issue": issue_text,
                        "resolution": resolution_text
                    })
            else:
                # 如果是字符串
                converted_challenges.append({
                    "issue": str(challenge),
                    "resolution": None
                })
        
        return converted_challenges
    
    def _convert_metrics(self, metrics_data):
        """转换指标数据"""
        if not isinstance(metrics_data, dict):
            return None
        
        # 转换中文键名为英文
        metrics_mapping = {
            "完成任务数": "tasks_completed",
            "工作时长": "hours_worked", 
            "参加会议": "meetings_attended"
        }
        
        converted_metrics = {}
        for chinese_key, value in metrics_data.items():
            english_key = metrics_mapping.get(chinese_key, chinese_key)
            
            # 确保数值类型正确
            if english_key in ["tasks_completed", "meetings_attended"]:
                try:
                    converted_metrics[english_key] = int(value)
                except (ValueError, TypeError):
                    converted_metrics[english_key] = 0
            elif english_key == "hours_worked":
                try:
                    converted_metrics[english_key] = float(value)
                except (ValueError, TypeError):
                    converted_metrics[english_key] = 0.0
            else:
                converted_metrics[english_key] = value
        
        return converted_metrics
    
    async def generate_weekly_report(self, request: GenerateRequest) -> WeeklyReport:
        """
        生成周报
        
        Args:
            request: 生成请求
            
        Returns:
            WeeklyReport: 生成的周报对象
            
        Raises:
            Exception: 当生成失败时抛出异常
        """
        # 检查是否使用演示模式
        if should_use_demo_mode(self.api_key):
            logger.info("使用演示模式生成周报")
            return get_demo_weekly_report()
        
        if not self.client:
            logger.warning("LLM客户端未初始化，使用演示模式")
            return get_demo_weekly_report()
        try:
            # 生成系统提示词
            system_prompt = self.generate_prompt(request.content, request.template_schema)
            print("request.content", request.content)
            print("request.template_schema", request.template_schema)
            print("system_prompt", system_prompt)

            # 调用智谱AI API
            response = self.client.chat.completions.create(
                model="glm-4.5",
                response_format={ "type": "json_object" },
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": request.content
                    }
                ]
            )
            
            # 解析响应
            if response.choices and len(response.choices) > 0:
                ai_response = response.choices[0].message.content
                logger.info(f"LLM响应: {ai_response}")
                
                # 解析JSON
                try:
                    json_data = json.loads(ai_response)
                    
                    # 转换中文字段名为英文字段名
                    converted_data = self._convert_chinese_fields(json_data)
                    
                    # 使用Pydantic模型验证数据
                    return WeeklyReport(**converted_data)
                except json.JSONDecodeError as e:
                    logger.error(f"JSON解析失败: {e}")
                    logger.info("JSON解析失败，使用演示数据")
                    return get_demo_weekly_report()
                except Exception as e:
                    logger.error(f"数据验证失败: {e}")
                    logger.info("数据验证失败，使用演示数据")
                    return get_demo_weekly_report()
            else:
                logger.warning("LLM未返回有效响应，使用演示数据")
                return get_demo_weekly_report()
                
        except Exception as e:
            logger.error(f"LLM服务调用失败: {str(e)}")
            logger.info("LLM调用失败，使用演示数据")
            return get_demo_weekly_report()

# 全局LLM服务实例
llm_service = LLMService()