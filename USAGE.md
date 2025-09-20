# 🚀 AI周报生成器使用指南

## 快速启动

### 1. 启动后端服务
```bash
python run_backend.py
```
后端将在 `http://localhost:8000` 启动

### 2. 启动前端服务
```bash
python run_frontend.py
```
前端将在 `http://localhost:3000` 启动并自动打开浏览器

## 🎯 使用方法

### 基础功能
1. 在左侧文本框输入工作内容
2. 点击"生成周报"按钮
3. 查看右侧生成的周报预览
4. 选择导出PDF或Word格式

### 示例输入文本
```
这周主要完成了用户认证模块的开发，包括登录注册功能，花了大概30个小时。
参加了3次项目会议。遇到了数据库连接超时的问题，通过优化连接池配置解决了。
下周计划完成支付模块的API开发，还要修复一些已知的bug，预计下周五完成。
另外还要参加技术分享会。学习了新的React Hooks用法。
```

## 🎨 自定义模板

### 使用模板构建器
1. 点击"模板构建器"链接
2. 设置模板名称和版本
3. 添加自定义章节：
   - 设置章节标题
   - 选择章节类型（任务/计划/挑战等）
   - 选择显示格式（列表/表格/段落）
   - 标记是否为必需章节
4. 拖拽调整章节顺序
5. 点击"测试模板"验证效果

### 模板导入导出
- **导出**：点击"导出文件"保存模板为JSON
- **导入**：在主页面点击"加载自定义模板"选择文件

## 🔧 两种工作模式

### 演示模式 (当前默认)
- 无需API Key
- 使用预设的演示数据
- 可以体验完整的UI和导出功能
- 界面会显示"演示模式"提示

### AI生成模式 
设置智谱AI API Key后启用：
```bash
export ZHIPU_API_KEY="your_api_key_here"
python run_backend.py
```
- 使用真实的GLM-4模型生成内容
- 支持自定义模板和动态Prompt
- 需要API余额支持

## 📄 导出功能

### PDF导出（客户端）
- 基于当前网页内容截图生成
- 支持完整的样式和格式
- 文件名自动包含日期

### Word导出（服务端）
- 使用Pandoc转换为.docx格式
- 支持表格、列表等复杂格式
- 可使用自定义Word模板

## 🛠️ API接口

### 主要端点
- `GET /health` - 服务健康检查
- `GET /docs` - API文档（Swagger UI）
- `POST /api/generate/markdown` - 生成Markdown周报
- `POST /api/export/word` - 导出Word文档

### 请求示例
```bash
curl -X POST "http://localhost:8000/api/generate/markdown" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "工作内容描述...",
    "template_schema": null
  }'
```

## 🐛 故障排除

### 前端无法连接后端
1. 确认后端服务正在运行（`http://localhost:8000/health`）
2. 检查防火墙设置
3. 查看浏览器控制台错误信息

### Word导出失败
1. 确认已安装Pandoc：`pandoc --version`
2. 检查后端日志中的详细错误信息
3. 确保有足够的磁盘空间

### AI生成不工作
1. 检查API Key是否正确设置
2. 确认智谱AI账户余额充足
3. 查看后端日志了解具体错误

## 📝 开发说明

### 项目结构
```
├── backend/           # FastAPI后端
├── frontend/          # Vanilla JS前端
├── schemas/           # JSON Schema定义
├── prompts/           # AI提示词模板
└── templates/         # 文档模板
```

### 扩展开发
- 添加新的章节类型：修改 `schemas/template_schema.json`
- 自定义样式：编辑 `frontend/index.html` 的CSS
- 新增导出格式：扩展 `backend/word_export.py`

## 🤝 支持

遇到问题？
1. 查看本文档的故障排除部分
2. 运行 `python debug_connection.py` 诊断连接
3. 查看后端和前端的日志输出
4. 提交Issue到GitHub仓库

---
🎉 **开始使用**: 运行两个启动脚本即可体验完整功能！