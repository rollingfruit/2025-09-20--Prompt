#!/usr/bin/env python3
"""
调试前后端连接问题
"""

import requests
import json
from datetime import datetime

def test_backend_endpoints():
    """测试后端各个端点"""
    base_url = "http://localhost:8000"
    
    print("🔍 测试后端连接...")
    print(f"后端地址: {base_url}")
    print("-" * 50)
    
    # 测试健康检查
    try:
        print("1. 测试健康检查端点...")
        response = requests.get(f"{base_url}/health", timeout=5)
        print(f"   状态码: {response.status_code}")
        print(f"   响应: {response.json()}")
        print("   ✅ 健康检查正常")
    except Exception as e:
        print(f"   ❌ 健康检查失败: {e}")
        return False
    
    # 测试根路径
    try:
        print("\n2. 测试根路径...")
        response = requests.get(f"{base_url}/", timeout=5)
        print(f"   状态码: {response.status_code}")
        print(f"   响应: {response.json()}")
        print("   ✅ 根路径正常")
    except Exception as e:
        print(f"   ❌ 根路径失败: {e}")
    
    # 测试生成端点（模拟请求）
    try:
        print("\n3. 测试生成端点（无API Key）...")
        test_data = {
            "content": "这周完成了用户认证模块开发，参加了3次会议。",
            "template_schema": None
        }
        
        response = requests.post(
            f"{base_url}/api/generate/markdown",
            json=test_data,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        print(f"   状态码: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"   成功: {result['success']}")
            if not result['success']:
                print(f"   错误: {result.get('error', 'Unknown error')}")
        else:
            print(f"   响应: {response.text}")
            
    except Exception as e:
        print(f"   ❌ 生成端点失败: {e}")
    
    return True

def test_frontend_connection():
    """测试从前端角度的连接"""
    print("\n🌐 模拟前端连接测试...")
    print("-" * 50)
    
    try:
        # 模拟浏览器请求
        headers = {
            'Origin': 'http://localhost:3000',
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        
        response = requests.get(
            "http://localhost:8000/health",
            headers=headers,
            timeout=5
        )
        
        print(f"状态码: {response.status_code}")
        print(f"响应头: {dict(response.headers)}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            print("✅ 前端连接测试成功")
            return True
        else:
            print("❌ 前端连接测试失败")
            return False
            
    except Exception as e:
        print(f"❌ 前端连接异常: {e}")
        return False

def main():
    """主函数"""
    print("🚀 AI周报生成器连接诊断工具")
    print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # 测试后端
    backend_ok = test_backend_endpoints()
    
    # 测试前端连接
    frontend_ok = test_frontend_connection()
    
    print("\n" + "=" * 60)
    print("📋 诊断总结:")
    print(f"后端服务: {'✅ 正常' if backend_ok else '❌ 异常'}")
    print(f"前端连接: {'✅ 正常' if frontend_ok else '❌ 异常'}")
    
    if backend_ok and frontend_ok:
        print("\n🎉 连接诊断通过！")
        print("💡 建议检查前端JavaScript控制台是否有错误信息")
    else:
        print("\n🔧 需要修复的问题:")
        if not backend_ok:
            print("  - 后端服务异常，请检查启动日志")
        if not frontend_ok:
            print("  - 前端连接异常，可能是CORS或网络问题")

if __name__ == "__main__":
    main()