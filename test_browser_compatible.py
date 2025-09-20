#!/usr/bin/env python3
"""
浏览器兼容性测试
创建一个简化的HTML测试页面
"""

def create_test_page():
    """创建测试页面"""
    html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>JS语法测试</title>
</head>
<body>
    <h1>JavaScript语法测试</h1>
    <div id="result"></div>
    <button onclick="testMarkdown()">测试Markdown转换</button>
    
    <script>
        function testMarkdown() {
            const result = document.getElementById('result');
            result.innerHTML = '';
            
            try {
                // 测试有问题的正则表达式
                let markdown = "# 标题\\n\\n**粗体文本**\\n\\n- 列表项1\\n- 列表项2";
                
                let html = markdown
                    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
                    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
                    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
                    .replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>')
                    .replace(/^\\* (.*$)/gim, '<li>$1</li>')
                    .replace(/^- (.*$)/gim, '<li>$1</li>')
                    .replace(/\\n\\n/g, '</p><p>')
                    .replace(/\\n/g, '<br>');
                
                // 包装列表项
                html = html.replace(/((<li>.*<\\/li>\\s*)+)/g, '<ul>$1</ul>');
                
                result.innerHTML = '<div style="color: green;">测试成功!</div><div>' + html + '</div>';
                
            } catch (error) {
                result.innerHTML = '<div style="color: red;">错误: ' + error.message + '</div>';
                console.error('详细错误:', error);
            }
        }
    </script>
</body>
</html>'''
    
    with open('test_js_syntax.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ 测试页面已创建: test_js_syntax.html")
    print("💡 请在浏览器中打开此文件进行测试")

def create_fixed_test():
    """创建修复版本的测试"""
    html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>修复版JS测试</title>
</head>
<body>
    <h1>修复版JavaScript测试</h1>
    <div id="result"></div>
    <button onclick="testMarkdown()">测试Markdown转换</button>
    
    <script>
        function testMarkdown() {
            const result = document.getElementById('result');
            result.innerHTML = '';
            
            try {
                // 使用正确的正则表达式
                let markdown = "# 标题\\n\\n**粗体文本**\\n\\n- 列表项1\\n- 列表项2";
                
                let html = markdown
                    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
                    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
                    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
                    .replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>')
                    .replace(/^\\* (.*$)/gim, '<li>$1</li>')
                    .replace(/^- (.*$)/gim, '<li>$1</li>')
                    .replace(/\\n\\n/g, '</p><p>')
                    .replace(/\\n/g, '<br>');
                
                // 修复：正确的正则表达式
                html = html.replace(/((<li>.*<\\/li>\\s*)+)/g, '<ul>$1</ul>');
                
                result.innerHTML = '<div style="color: green;">修复版测试成功!</div><div>' + html + '</div>';
                
            } catch (error) {
                result.innerHTML = '<div style="color: red;">错误: ' + error.message + '</div>';
                console.error('详细错误:', error);
            }
        }
    </script>
</body>
</html>'''
    
    with open('test_js_fixed.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ 修复版测试页面已创建: test_js_fixed.html")

def main():
    """主函数"""
    print("🧪 创建浏览器兼容性测试页面")
    print("=" * 40)
    
    create_test_page()
    create_fixed_test()
    
    print("\n📋 测试步骤:")
    print("1. 用浏览器打开 test_js_syntax.html")
    print("2. 点击按钮，查看控制台错误")
    print("3. 用浏览器打开 test_js_fixed.html")
    print("4. 对比两个版本的效果")

if __name__ == "__main__":
    main()