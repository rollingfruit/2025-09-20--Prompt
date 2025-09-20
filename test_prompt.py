#!/usr/bin/env python3
"""
测试脚本：验证核心Prompt和JSON Schema
运行前请设置环境变量：export ZHIPU_API_KEY="your_api_key"
"""

import json
import os
import requests


def test_zhipu_api():
    """测试智谱AI API调用"""
    api_key = os.getenv("ZHIPU_API_KEY")
    if not api_key:
        print("错误：请设置环境变量 ZHIPU_API_KEY")
        return False
    
    # 读取system prompt
    with open("prompts/system_prompt.txt", "r", encoding="utf-8") as f:
        system_prompt = f.read()
    
    # 测试用例文本
    test_text = """
    这周主要完成了用户认证模块的开发，包括登录注册功能，花了大概30个小时。
    参加了3次项目会议。遇到了数据库连接超时的问题，通过优化连接池配置解决了。
    下周计划完成支付模块的API开发，还要修复一些已知的bug，预计下周五完成。
    另外还要参加技术分享会。学习了新的React Hooks用法。
    """
    
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "glm-4",
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user", 
                "content": test_text
            }
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.7
    }
    
    try:
        print("正在调用智谱AI API...")
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        if "choices" in result and len(result["choices"]) > 0:
            ai_response = result["choices"][0]["message"]["content"]
            print("AI响应:")
            print(ai_response)
            
            # 验证JSON格式
            try:
                parsed_json = json.loads(ai_response)
                print("\n✅ JSON格式验证通过")
                
                # 验证必需字段
                required_fields = ["completed_tasks", "next_week_plan"]
                for field in required_fields:
                    if field not in parsed_json:
                        print(f"❌ 缺少必需字段: {field}")
                        return False
                
                print("✅ 必需字段验证通过")
                
                # 保存测试结果
                with open("test_output.json", "w", encoding="utf-8") as f:
                    json.dump(parsed_json, f, ensure_ascii=False, indent=2)
                print("✅ 测试结果已保存到 test_output.json")
                
                return True
                
            except json.JSONDecodeError as e:
                print(f"❌ JSON解析失败: {e}")
                return False
        else:
            print("❌ API响应格式异常")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ API调用失败: {e}")
        return False


def create_curl_command():
    """生成cURL命令用于手动测试"""
    api_key = os.getenv("ZHIPU_API_KEY", "YOUR_API_KEY")
    
    with open("prompts/system_prompt.txt", "r", encoding="utf-8") as f:
        system_prompt = f.read().replace('"', '\\"').replace('\n', '\\n')
    
    test_text = "这周主要完成了用户认证模块的开发，包括登录注册功能，花了大概30个小时。参加了3次项目会议。"
    
    curl_command = f'''curl -X POST "https://open.bigmodel.cn/api/paas/v4/chat/completions" \\
  -H "Authorization: Bearer {api_key}" \\
  -H "Content-Type: application/json" \\
  -d '{{
    "model": "glm-4",
    "messages": [
      {{
        "role": "system",
        "content": "{system_prompt}"
      }},
      {{
        "role": "user",
        "content": "{test_text}"
      }}
    ],
    "response_format": {{"type": "json_object"}},
    "temperature": 0.7
  }}'
'''
    
    with open("test_curl.sh", "w", encoding="utf-8") as f:
        f.write("#!/bin/bash\n")
        f.write("# 智谱AI API测试cURL命令\n")
        f.write("# 使用前请设置: export ZHIPU_API_KEY=\"your_api_key\"\n\n")
        f.write(curl_command)
    
    print("✅ cURL测试命令已生成到 test_curl.sh")
    print("使用方法: chmod +x test_curl.sh && ./test_curl.sh")


if __name__ == "__main__":
    print("=== 智谱AI Prompt验证测试 ===\n")
    
    # 生成cURL命令
    create_curl_command()
    
    # 如果有API Key，直接测试
    if os.getenv("ZHIPU_API_KEY"):
        success = test_zhipu_api()
        if success:
            print("\n🎉 Prompt验证测试完成！")
        else:
            print("\n❌ 测试失败，请检查配置")
    else:
        print("\n⚠️  未设置ZHIPU_API_KEY，已生成cURL测试命令")
        print("请设置API Key后重新运行：export ZHIPU_API_KEY=\"your_api_key\"")