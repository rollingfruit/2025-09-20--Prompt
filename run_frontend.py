#!/usr/bin/env python3
"""
前端服务启动脚本
"""

import os
import sys
import http.server
import socketserver
import webbrowser
from threading import Timer

def main():
    """启动前端服务"""
    # 检查是否在正确的目录
    if not os.path.exists("frontend"):
        print("❌ 错误：未找到frontend目录")
        print("请在项目根目录运行此脚本")
        sys.exit(1)
    
    # 切换到frontend目录
    os.chdir("frontend")
    
    PORT = 3000
    Handler = http.server.SimpleHTTPRequestHandler
    
    print("🎨 启动AI周报生成器前端服务...")
    print(f"📍 服务地址: http://localhost:{PORT}")
    print(f"🏠 主页面: http://localhost:{PORT}/index.html")
    print(f"🎨 模板构建器: http://localhost:{PORT}/template-builder.html")
    print("")
    print("按 Ctrl+C 停止服务")
    print("-" * 50)
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            # 2秒后自动打开浏览器
            def open_browser():
                webbrowser.open(f"http://localhost:{PORT}/index.html")
            
            Timer(2.0, open_browser).start()
            
            print(f"✅ 前端服务运行在端口 {PORT}")
            print("🌐 浏览器将在2秒后自动打开...")
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 服务已停止")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ 端口 {PORT} 已被占用")
            print("请确保没有其他服务在使用此端口")
        else:
            print(f"❌ 启动失败: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()