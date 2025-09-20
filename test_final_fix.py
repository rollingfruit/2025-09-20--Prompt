#!/usr/bin/env python3
"""
最终修复测试脚本
"""

import requests
import json
import os
import re
from dotenv import load_dotenv

def test_api_key_loading():
    """测试API Key加载"""
    load_dotenv()
    api_key = os.getenv("ZHIPU_API_KEY")
    
    print("🔑 API Key测试:")
    if api_key:
        print(f"✅ API Key已加载: {api_key[:8]}...")
        return True
    else:
        print("❌ API Key未找到")
        return False

def test_backend_with_real_api():
    """测试真实API调用"""
    print("\n🤖 测试真实AI生成:")
    
    test_data = {
        "content": "这周完成了API优化工作，性能提升了50%。参加了两次技术评审会议。下周计划开发新的用户界面模块。",
        "template_schema": None
    }
    
    try:
        response = requests.post(
            "http://localhost:8000/api/generate/markdown",
            json=test_data,
            timeout=30  # 增加超时时间，因为真实API调用需要更长时间
        )
        
        print(f"状态码: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"成功: {result['success']}")
            if result['success']:
                print(f"Markdown长度: {len(result.get('markdown', ''))} 字符")
                
                # 检查是否是真实AI生成的内容
                if result.get('data') and result['data'].get('completed_tasks'):
                    first_task = result['data']['completed_tasks'][0]['task']
                    if 'API优化' in first_task or '性能提升' in first_task:
                        print("✅ 真实AI生成内容确认")
                        return True
                    else:
                        print("⚠️  可能使用了演示数据")
                        return False
            else:
                print(f"错误: {result.get('error', 'Unknown error')}")
        else:
            print(f"HTTP错误: {response.text}")
            
    except Exception as e:
        print(f"❌ 请求异常: {e}")
        
    return False

def test_frontend_js_syntax():
    """测试前端JS语法"""
    print("\n📝 检查前端JavaScript语法:")
    
    try:
        with open("frontend/app.js", "r", encoding="utf-8") as f:
            content = f.read()
        
        # 检查一些可能的语法问题
        issues = []
        
        # 检查正则表达式
        if "\\\\n" in content:
            issues.append("发现双反斜杠转义问题")
        
        # 检查真正的正则表达式语法错误（这是误报，删除这个检查）
        # 正则表达式后面跟逗号是完全正常的JavaScript语法
        
        # 检查未闭合的正则表达式
        if re.search(r'/[^/\n]*$/m', content):
            issues.append("发现未闭合的正则表达式")
            
        if issues:
            print("❌ 发现语法问题:")
            for issue in issues:
                print(f"  - {issue}")
            return False
        else:
            print("✅ JavaScript语法检查通过")
            return True
            
    except Exception as e:
        print(f"❌ 文件读取失败: {e}")
        return False

def main():
    """主函数"""
    print("🔧 最终修复验证测试")
    print("=" * 50)
    
    # 测试API Key加载
    api_key_ok = test_api_key_loading()
    
    # 测试前端JS语法
    js_syntax_ok = test_frontend_js_syntax()
    
    # 测试后端API
    if api_key_ok:
        api_test_ok = test_backend_with_real_api()
    else:
        api_test_ok = False
        print("⚠️  跳过API测试，因为API Key未设置")
    
    # 总结
    print("\n" + "=" * 50)
    print("📋 修复验证总结:")
    print(f"API Key配置: {'✅ 正常' if api_key_ok else '❌ 异常'}")
    print(f"前端JS语法: {'✅ 正常' if js_syntax_ok else '❌ 异常'}")
    print(f"真实AI生成: {'✅ 正常' if api_test_ok else '❌ 异常'}")
    
    if api_key_ok and js_syntax_ok:
        print("\n🎉 修复验证成功！")
        if api_test_ok:
            print("✨ 真实AI功能正常工作")
        else:
            print("💡 请重启后端服务以使用真实AI功能")
    else:
        print("\n🔧 还需要解决以下问题:")
        if not api_key_ok:
            print("  - 检查.env文件和API Key配置")
        if not js_syntax_ok:
            print("  - 修复前端JavaScript语法错误")

if __name__ == "__main__":
    main()