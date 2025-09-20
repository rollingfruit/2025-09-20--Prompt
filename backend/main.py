#!/usr/bin/env python3
"""
FastAPI后端服务主文件
模块化AI周报生成器
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
import uvicorn
import logging
import os

from .models import GenerateRequest, GenerateResponse
from .llm_service import llm_service
from .markdown_generator import MarkdownGenerator
from .word_export import word_export_service

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title="AI周报生成器",
    description="模块化AI周报生成器后端API",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """根路径欢迎页面"""
    return {
        "message": "欢迎使用AI周报生成器API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {
        "status": "healthy",
        "service": "ai-weekly-report-generator",
        "timestamp": "2024-01-01T00:00:00Z"
    }

@app.post("/api/generate/markdown", response_model=GenerateResponse)
async def generate_markdown(request: GenerateRequest):
    """
    生成Markdown格式的周报
    
    Args:
        request: 包含原始文本和可选模板的请求
        
    Returns:
        GenerateResponse: 包含生成结果的响应
    """
    try:
        logger.info(f"收到生成请求: 内容长度={len(request.content)}")
        
        # 调用LLM服务生成周报
        weekly_report = await llm_service.generate_weekly_report(request)
        
        # 生成Markdown
        markdown_content = MarkdownGenerator.generate_markdown(weekly_report)
        
        logger.info("周报生成成功")
        return GenerateResponse(
            success=True,
            data=weekly_report,
            markdown=markdown_content
        )
        
    except Exception as e:
        logger.error(f"生成周报失败: {str(e)}")
        return GenerateResponse(
            success=False,
            error=str(e)
        )

@app.post("/api/export/word")
async def export_word(request: GenerateRequest):
    """
    导出Word格式的周报
    
    Args:
        request: 包含原始文本和可选模板的请求
        
    Returns:
        FileResponse: Word文档文件
    """
    try:
        logger.info(f"收到Word导出请求: 内容长度={len(request.content)}")
        
        # 调用LLM服务生成周报
        weekly_report = await llm_service.generate_weekly_report(request)
        
        # 导出为Word文档
        word_file_path = word_export_service.export_to_word(weekly_report)
        
        # 返回文件
        filename = os.path.basename(word_file_path)
        logger.info(f"Word导出成功: {filename}")
        
        return FileResponse(
            path=word_file_path,
            filename=filename,
            media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        )
        
    except Exception as e:
        logger.error(f"Word导出失败: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """全局异常处理"""
    logger.error(f"未处理的异常: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "内部服务器错误"}
    )

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )