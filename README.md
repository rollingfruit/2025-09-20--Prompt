# 🤖 AI周报生成器

一个基于大语言模型的智能周报生成系统，支持自定义模板和多格式导出。

## ✨ 特性

- **🎯 智能内容解析**: 使用智谱AI GLM-4模型将无序文本转换为结构化周报
- **🎨 可视化模板构建**: 拖拽式界面设计自定义周报模板  
- **📄 多格式导出**: 支持PDF和Word格式导出
- **🔧 动态Prompt生成**: 根据模板自动构建LLM提示词
- **📱 响应式设计**: 适配各种屏幕尺寸
- **⚡ 实时预览**: 即时查看生成效果

## 🛠️ 技术架构

### 前端
- **Vanilla JavaScript** - 轻量级前端框架
- **Tailwind CSS** - 原子化CSS框架
- **SortableJS** - 拖拽排序功能
- **jsPDF + html2canvas** - 客户端PDF生成

### 后端  
- **FastAPI** - 现代化Python Web框架
- **Pydantic** - 数据验证和序列化
- **智谱AI GLM-4** - 大语言模型服务
- **Pandoc** - 文档格式转换

### 核心功能
- **结构化契约**: 严格的JSON Schema数据验证
- **微服务架构**: 模块化设计，易于扩展
- **动态模板**: 支持运行时模板配置

## 📁 项目结构

```
├── backend/                # 后端服务
│   ├── main.py            # FastAPI主应用
│   ├── models.py          # 数据模型定义  
│   ├── llm_service.py     # LLM服务集成
│   ├── markdown_generator.py  # Markdown生成器
│   ├── word_export.py     # Word导出服务
│   └── requirements.txt   # Python依赖
├── frontend/              # 前端应用
│   ├── index.html         # 主页面
│   ├── app.js            # 主应用逻辑
│   ├── template-builder.html  # 模板构建器
│   └── template-builder.js    # 模板构建逻辑
├── schemas/               # JSON Schema定义
│   ├── weekly_report_schema.json  # 周报数据结构
│   └── template_schema.json       # 模板配置结构
├── prompts/               # 提示词模板
│   └── system_prompt.txt  # 系统提示词
├── run_backend.py         # 后端启动脚本
├── run_frontend.py        # 前端启动脚本
└── test_prompt.py         # Prompt验证脚本
```

## 🚀 快速开始

### 环境要求

- Python 3.9 ok
- Node.js (可选，用于开发)
- Pandoc (用于Word导出)


```记录
(base) ➜  2025-09-20测试Prompt python3.9 -m venv venv
(base) ➜  2025-09-20测试Prompt source venv/bin/activate
(venv) (base) ➜  2025-09-20测试Prompt python -V
Python 3.9.16
(venv) (base) ➜  2025-09-20测试Prompt pip install -r backend/requirements.txt
```

### 安装依赖

1. **安装Python依赖**
```bash
pip install -r backend/requirements.txt
```

2. **安装Pandoc** (用于Word导出)
```bash
# macOS
brew install pandoc

# Ubuntu/Debian  
sudo apt-get install pandoc

# Windows
# 从 https://pandoc.org/installing.html 下载安装包
```

3. **配置API密钥**
```bash
export ZHIPU_API_KEY="your_zhipu_api_key"
```

### 启动服务

1. **启动后端服务**
```bash
python run_backend.py
```
后端服务将在 `http://localhost:8000` 启动

2. **启动前端服务**
```bash
python run_frontend.py  
```
前端服务将在 `http://localhost:3000` 启动并自动打开浏览器

### 验证安装

运行测试脚本验证核心功能：
```bash
python test_prompt.py    # 验证Prompt功能
python test_pandoc.py    # 验证Word转换功能
```

## 📖 使用指南

### 基础使用

1. **输入工作内容**: 在左侧文本框输入本周工作内容
2. **生成周报**: 点击"生成周报"按钮，AI将自动解析并生成结构化周报
3. **预览结果**: 在右侧查看生成的Markdown格式周报
4. **导出文档**: 选择PDF或Word格式导出

### 自定义模板

1. **打开模板构建器**: 点击"模板构建器"链接
2. **设计模板结构**: 
   - 添加自定义章节
   - 设置章节类型和格式
   - 拖拽调整章节顺序
3. **测试模板**: 点击"测试模板"验证效果
4. **应用模板**: 返回主页面，模板将自动应用

### 高级功能

- **模板导出**: 将自定义模板保存为JSON文件
- **模板导入**: 加载已保存的模板文件
- **批量处理**: 使用API端点进行批量周报生成

## 🔧 API文档

### 核心端点

- `GET /health` - 健康检查
- `POST /api/generate/markdown` - 生成Markdown周报
- `POST /api/export/word` - 导出Word文档

### 请求格式

```json
{
  "content": "工作内容文本",
  "template_schema": {
    "template_name": "自定义模板",
    "sections": [...]
  }
}
```

### 响应格式

```json
{
  "success": true,
  "data": {
    "completed_tasks": [...],
    "next_week_plan": [...],
    ...
  },
  "markdown": "# 工作周报\\n..."
}
```

完整API文档可在 `http://localhost:8000/docs` 查看。

## 🎯 开发路线图

### ✅ 已完成功能

- [x] 核心LLM集成与Prompt工程
- [x] 基础周报生成功能
- [x] PDF客户端导出
- [x] 可视化模板构建器
- [x] 动态Prompt生成
- [x] Word服务端导出

### 🚧 进行中

- [ ] 模板样式自定义
- [ ] 用户管理系统
- [ ] 历史周报管理

### 📋 计划中

- [ ] 多语言支持
- [ ] 团队协作功能
- [ ] 数据分析面板
- [ ] 移动端适配
- [ ] Docker部署支持

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [智谱AI](https://zhipuai.cn/) - 提供GLM-4大语言模型服务
- [FastAPI](https://fastapi.tiangolo.com/) - 现代化Python Web框架
- [Tailwind CSS](https://tailwindcss.com/) - 原子化CSS框架
- [Pandoc](https://pandoc.org/) - 通用文档转换工具

---

📧 **联系我们**: 如有问题或建议，请提交 Issue 或 Pull Request。

🎉 **开始使用**: `python run_backend.py && python run_frontend.py`