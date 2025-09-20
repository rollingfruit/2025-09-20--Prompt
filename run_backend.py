#!/usr/bin/env python3
"""
后端服务启动脚本
"""

import os
import sys
import subprocess

def main():
    """启动后端服务"""
    # 检查是否在正确的目录
    if not os.path.exists("backend"):
        print("❌ 错误：未找到backend目录")
        print("请在项目根目录运行此脚本")
        sys.exit(1)
    
    # 检查是否安装了依赖
    try:
        import fastapi
        import uvicorn
        import pydantic
    except ImportError:
        print("❌ 错误：缺少依赖包")
        print("请先运行: pip install -r backend/requirements.txt")
        sys.exit(1)
    
    # 检查环境变量
    if not os.getenv("ZHIPU_API_KEY"):
        print("⚠️  警告：未设置ZHIPU_API_KEY环境变量")
        print("后端服务将启动，但LLM功能将无法使用")
        print("请设置: export ZHIPU_API_KEY='your_api_key'")
        print("")
    
    print("🚀 启动AI周报生成器后端服务...")
    print("📍 服务地址: http://localhost:8000")
    print("📖 API文档: http://localhost:8000/docs")
    print("❤️  健康检查: http://localhost:8000/health")
    print("")
    print("按 Ctrl+C 停止服务")
    print("-" * 50)
    
    try:
        # 启动服务
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "backend.main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n🛑 服务已停止")
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()