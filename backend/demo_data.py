"""
演示数据模块
当API不可用时提供模拟数据
"""

from .models import WeeklyReport, CompletedTask, NextWeekTask, Challenge, Metrics, Priority

def get_demo_weekly_report() -> WeeklyReport:
    """获取演示用的周报数据"""
    return WeeklyReport(
        completed_tasks=[
            CompletedTask(
                task="完成用户认证模块开发",
                impact="提升系统安全性，支持多种登录方式",
                details="实现了JWT token认证、OAuth2集成、密码加密存储"
            ),
            CompletedTask(
                task="优化数据库查询性能",
                impact="查询响应时间降低60%",
                details="添加索引、重构复杂查询、实现查询缓存"
            ),
            CompletedTask(
                task="参加团队技术分享会",
                impact="提升团队技术水平",
                details="分享了React Hooks最佳实践"
            )
        ],
        next_week_plan=[
            NextWeekTask(
                task="开发支付模块API",
                priority=Priority.HIGH,
                deadline="2024-01-15"
            ),
            NextWeekTask(
                task="编写API文档",
                priority=Priority.MEDIUM,
                deadline="2024-01-18"
            ),
            NextWeekTask(
                task="代码review和重构",
                priority=Priority.LOW,
                deadline="2024-01-20"
            )
        ],
        challenges=[
            Challenge(
                issue="数据库连接超时问题",
                resolution="优化连接池配置，增加连接超时重试机制"
            )
        ],
        achievements=[
            "成功完成用户认证系统重构",
            "团队代码review效率提升30%",
            "获得客户好评反馈"
        ],
        learning=[
            "学习了Redis高级特性和缓存策略",
            "掌握了Docker容器化部署技能",
            "深入理解了微服务架构设计"
        ],
        metrics=Metrics(
            tasks_completed=5,
            hours_worked=40.0,
            meetings_attended=8
        )
    )

def should_use_demo_mode(api_key: str = None) -> bool:
    """判断是否应该使用演示模式"""
    if not api_key:
        return True
    
    # 可以添加其他条件，比如测试模式等
    return False