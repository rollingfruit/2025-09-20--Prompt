"""
数据模型定义
使用Pydantic进行强类型数据验证
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum

class Priority(str, Enum):
    """任务优先级枚举"""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class CompletedTask(BaseModel):
    """已完成任务模型"""
    task: str = Field(..., description="任务描述")
    impact: str = Field(..., description="业务影响或成果")
    details: Optional[str] = Field(None, description="技术细节或备注")

class NextWeekTask(BaseModel):
    """下周计划任务模型"""
    task: str = Field(..., description="计划任务")
    priority: Priority = Field(..., description="任务优先级")
    deadline: Optional[str] = Field(None, description="预计完成时间")

class Challenge(BaseModel):
    """挑战模型"""
    issue: str = Field(..., description="遇到的挑战描述")
    resolution: Optional[str] = Field(None, description="解决方案或计划")

class Metrics(BaseModel):
    """关键指标模型"""
    tasks_completed: Optional[int] = Field(None, description="完成任务数量")
    hours_worked: Optional[float] = Field(None, description="工作小时数")
    meetings_attended: Optional[int] = Field(None, description="参加会议数量")

class WeeklyReport(BaseModel):
    """周报模型"""
    completed_tasks: List[CompletedTask] = Field(..., description="已完成任务列表")
    next_week_plan: List[NextWeekTask] = Field(..., description="下周计划列表")
    challenges: Optional[List[Challenge]] = Field(default=[], description="遇到的挑战")
    achievements: Optional[List[str]] = Field(default=[], description="主要成就")
    learning: Optional[List[str]] = Field(default=[], description="学习和成长")
    metrics: Optional[Metrics] = Field(None, description="关键指标")

class GenerateRequest(BaseModel):
    """生成请求模型"""
    content: str = Field(..., description="原始文本内容")
    template_schema: Optional[Dict[str, Any]] = Field(None, description="可选的模板结构")

class GenerateResponse(BaseModel):
    """生成响应模型"""
    success: bool = Field(..., description="是否成功")
    data: Optional[WeeklyReport] = Field(None, description="生成的周报数据")
    markdown: Optional[str] = Field(None, description="Markdown格式内容")
    error: Optional[str] = Field(None, description="错误信息")