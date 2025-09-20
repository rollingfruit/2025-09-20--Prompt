#!/usr/bin/env python3
"""
JavaScript语法检查器
"""

import re

def check_js_file(filepath):
    """检查JavaScript文件的语法问题"""
    print(f"🔍 检查文件: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    issues = []
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        # 检查正则表达式语法
        regex_patterns = re.findall(r'/[^/\n]+/[gimuy]*', line)
        for pattern in regex_patterns:
            # 检查是否有无效的转义
            if '\\\\' in pattern and not line.strip().startswith('//'):
                issues.append(f"行 {i}: 可能的转义问题: {pattern}")
            
            # 检查标志位
            if pattern.endswith('/g,') or pattern.endswith('/gi,') or pattern.endswith('/gim,'):
                issues.append(f"行 {i}: 正则表达式标志后不应有逗号: {pattern}")
    
    # 检查括号匹配
    open_parens = content.count('(')
    close_parens = content.count(')')
    if open_parens != close_parens:
        issues.append(f"括号不匹配: 开括号 {open_parens}, 闭括号 {close_parens}")
    
    # 检查花括号匹配
    open_braces = content.count('{')
    close_braces = content.count('}')
    if open_braces != close_braces:
        issues.append(f"花括号不匹配: 开花括号 {open_braces}, 闭花括号 {close_braces}")
    
    # 检查方括号匹配
    open_brackets = content.count('[')
    close_brackets = content.count(']')
    if open_brackets != close_brackets:
        issues.append(f"方括号不匹配: 开方括号 {open_brackets}, 闭方括号 {close_brackets}")
    
    return issues

def main():
    """主函数"""
    print("📝 JavaScript语法详细检查")
    print("=" * 40)
    
    js_files = [
        "frontend/app.js",
        "frontend/template-builder.js"
    ]
    
    all_issues = []
    
    for js_file in js_files:
        try:
            issues = check_js_file(js_file)
            all_issues.extend(issues)
            
            if issues:
                print(f"❌ {js_file}: 发现 {len(issues)} 个问题")
                for issue in issues:
                    print(f"  - {issue}")
            else:
                print(f"✅ {js_file}: 语法检查通过")
        except FileNotFoundError:
            print(f"⚠️  文件不存在: {js_file}")
        except Exception as e:
            print(f"❌ 检查失败 {js_file}: {e}")
    
    print("\n" + "=" * 40)
    if all_issues:
        print(f"📋 总计发现 {len(all_issues)} 个问题")
        print("🔧 建议:")
        print("  1. 检查正则表达式的转义")
        print("  2. 确保括号配对正确")
        print("  3. 在浏览器开发者工具中查看详细错误")
    else:
        print("🎉 所有JavaScript文件语法检查通过！")

if __name__ == "__main__":
    main()