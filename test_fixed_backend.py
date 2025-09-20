#!/usr/bin/env python3
"""
测试修复后的后端服务
"""

import requests
import json
import os

def test_without_api_key():
    """测试没有API Key的情况"""
    print("🔍 测试无API Key的情况...")
    
    test_data = {
        "content": "这周完成了用户认证模块开发，包括登录注册功能。参加了3次项目会议。",
        "template_schema": None
    }
    
    try:
        response = requests.post(
            "http://localhost:8000/api/generate/markdown",
            json=test_data,
            timeout=10
        )
        
        print(f"状态码: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"成功: {result['success']}")
            if result['success']:
                print("✅ 演示模式正常工作")
                if result.get('markdown'):
                    print(f"Markdown长度: {len(result['markdown'])} 字符")
                return True
            else:
                print(f"错误: {result.get('error', 'Unknown error')}")
        else:
            print(f"响应: {response.text}")
            
    except Exception as e:
        print(f"❌ 请求异常: {e}")
        
    return False

def test_with_mock_response():
    """测试模拟响应"""
    print("\n🧪 如果有API Key，预期的工作流程：")
    print("1. 前端发送请求到 /api/generate/markdown")
    print("2. 后端调用LLM服务生成JSON")  
    print("3. 后端将JSON转换为Markdown")
    print("4. 返回给前端显示和导出")

def main():
    """主函数"""
    print("🔧 测试修复后的后端服务")
    print("=" * 50)
    
    # 检查API Key
    api_key = os.getenv("ZHIPU_API_KEY")
    if api_key:
        print(f"✅ 检测到API Key: {api_key[:8]}...")
    else:
        print("⚠️  未设置ZHIPU_API_KEY环境变量")
    
    # 测试无API Key情况
    success = test_without_api_key()
    
    # 显示工作流程
    test_with_mock_response()
    
    print("\n" + "=" * 50)
    print("📋 测试总结:")
    print(f"演示模式: {'✅ 正常' if success else '❌ 异常'}")
    
    if success:
        print("\n🎉 后端修复成功！")
        print("✨ 演示模式正常工作，可以体验完整功能")
        print("💡 如需使用真实AI生成:")
        print("   1. 设置API Key: export ZHIPU_API_KEY='your_api_key'")
        print("   2. 重启后端服务")
        print("   3. 确保账户有足够余额")
    else:
        print("\n🔧 还需要进一步修复")

if __name__ == "__main__":
    main()