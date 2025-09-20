/**
 * AI周报生成器前端脚本
 * 处理用户交互、API调用和页面渲染
 */

class WeeklyReportApp {
    constructor() {
        this.apiBaseUrl = 'http://localhost:8000';
        this.currentReportData = null;
        this.currentTemplate = null;
        this.init();
    }

    init() {
        this.bindEvents();
        this.checkApiStatus();
        this.checkForCustomTemplate();
    }

    bindEvents() {
        const form = document.getElementById('generateForm');
        const exportPdfBtn = document.getElementById('exportPdfBtn');
        const exportWordBtn = document.getElementById('exportWordBtn');
        const loadTemplateBtn = document.getElementById('loadTemplateBtn');

        form.addEventListener('submit', (e) => this.handleGenerate(e));
        exportPdfBtn.addEventListener('click', () => this.exportToPdf());
        exportWordBtn.addEventListener('click', () => this.exportToWord());
        loadTemplateBtn.addEventListener('click', () => this.loadCustomTemplate());
    }

    async checkApiStatus() {
        const statusElement = document.getElementById('apiStatus');
        
        try {
            const response = await fetch(`${this.apiBaseUrl}/health`);
            if (response.ok) {
                statusElement.textContent = '正常';
                statusElement.className = 'text-green-600';
            } else {
                statusElement.textContent = '异常';
                statusElement.className = 'text-red-600';
            }
        } catch (error) {
            statusElement.textContent = '离线';
            statusElement.className = 'text-red-600';
            console.error('API状态检查失败:', error);
        }
    }

    async handleGenerate(event) {
        event.preventDefault();
        
        const content = document.getElementById('contentInput').value.trim();
        if (!content) {
            this.showError('请输入工作内容');
            return;
        }

        this.setLoading(true);
        this.hideError();

        try {
            const response = await fetch(`${this.apiBaseUrl}/api/generate/markdown`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    content: content,
                    template_schema: this.currentTemplate // 使用当前加载的模板
                })
            });

            const result = await response.json();
            
            if (result.success && result.markdown) {
                this.currentReportData = result.data;
                this.displayMarkdown(result.markdown);
                this.enableExport();
                
                // 检查是否为演示模式
                this.checkDemoMode(result);
            } else {
                this.showError(result.error || '生成失败，请重试');
            }

        } catch (error) {
            console.error('生成失败:', error);
            this.showError('网络错误，请检查后端服务是否正常运行');
        } finally {
            this.setLoading(false);
        }
    }

    displayMarkdown(markdown) {
        const emptyState = document.getElementById('emptyState');
        const previewElement = document.getElementById('markdownPreview');
        
        // 隐藏空状态，显示预览
        emptyState.classList.add('hidden');
        previewElement.classList.remove('hidden');
        
        // 将Markdown转换为HTML显示
        previewElement.innerHTML = this.markdownToHtml(markdown);
    }

    markdownToHtml(markdown) {
        // 安全的Markdown转HTML实现
        let html = markdown;
        
        try {
            // 标题
            html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
            html = html.replace(/^## (.*$)/gim, '<h2>$1</h2>');
            html = html.replace(/^# (.*$)/gim, '<h1>$1</h1>');
            
            // 粗体
            html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
            
            // 列表
            html = html.replace(/^\* (.*$)/gim, '<li>$1</li>');
            html = html.replace(/^- (.*$)/gim, '<li>$1</li>');
            
            // 表格 (简化处理)
            html = html.replace(/\|(.*?)\|/g, function(match, content) {
                const cells = content.split('|').map(function(cell) {
                    return cell.trim();
                });
                return '<tr>' + cells.map(function(cell) {
                    return '<td>' + cell + '</td>';
                }).join('') + '</tr>';
            });
            
            // 水平线
            html = html.replace(/^---$/gim, '<hr>');
            
            // 段落和换行
            html = html.replace(/\n\n/g, '</p><p>');
            html = html.replace(/\n/g, '<br>');

            // 包装列表项 - 使用更安全的方法
            const listItemRegex = new RegExp('((<li>.*</li>\\s*)+)', 'g');
            html = html.replace(listItemRegex, '<ul>$1</ul>');
            
            // 包装表格行 - 使用更安全的方法
            const tableRowRegex = new RegExp('((<tr>.*</tr>\\s*)+)', 'g');
            html = html.replace(tableRowRegex, '<table>$1</table>');
            
            // 包装段落
            if (!html.includes('<p>')) {
                html = '<p>' + html + '</p>';
            }
            
        } catch (error) {
            console.error('Markdown转换错误:', error);
            // 如果转换失败，返回原始文本的HTML转义版本
            html = markdown.replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/\n/g, '<br>');
        }

        return html;
    }

    async exportToPdf() {
        if (!this.currentReportData) {
            this.showError('没有可导出的报告数据');
            return;
        }

        try {
            // 动态加载jsPDF和html2canvas
            await this.loadPdfLibraries();
            
            const previewElement = document.getElementById('markdownPreview');
            
            // 使用html2canvas截图
            const canvas = await html2canvas(previewElement, {
                scale: 2,
                useCORS: true,
                allowTaint: true
            });
            
            const imgData = canvas.toDataURL('image/png');
            
            // 创建PDF
            const { jsPDF } = window.jspdf;
            const pdf = new jsPDF();
            
            const imgWidth = 210;
            const pageHeight = 295;
            const imgHeight = (canvas.height * imgWidth) / canvas.width;
            let heightLeft = imgHeight;
            
            let position = 0;
            
            pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight);
            heightLeft -= pageHeight;
            
            while (heightLeft >= 0) {
                position = heightLeft - imgHeight;
                pdf.addPage();
                pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight);
                heightLeft -= pageHeight;
            }
            
            // 下载PDF
            const today = new Date().toISOString().split('T')[0];
            pdf.save(`工作周报_${today}.pdf`);
            
        } catch (error) {
            console.error('PDF导出失败:', error);
            this.showError('PDF导出失败，请重试');
        }
    }

    async loadPdfLibraries() {
        // 加载 jsPDF
        if (!window.jspdf) {
            await this.loadScript('https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js');
        }
        
        // 加载 html2canvas
        if (!window.html2canvas) {
            await this.loadScript('https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js');
        }
    }

    loadScript(src) {
        return new Promise((resolve, reject) => {
            const script = document.createElement('script');
            script.src = src;
            script.onload = resolve;
            script.onerror = reject;
            document.head.appendChild(script);
        });
    }

    setLoading(isLoading) {
        const btn = document.getElementById('generateBtn');
        const btnText = document.getElementById('generateBtnText');
        const spinner = document.getElementById('loadingSpinner');
        
        if (isLoading) {
            btn.disabled = true;
            btnText.textContent = '生成中...';
            spinner.classList.remove('hidden');
        } else {
            btn.disabled = false;
            btnText.textContent = '🚀 生成周报';
            spinner.classList.add('hidden');
        }
    }

    enableExport() {
        const exportPdfBtn = document.getElementById('exportPdfBtn');
        const exportWordBtn = document.getElementById('exportWordBtn');
        exportPdfBtn.disabled = false;
        exportWordBtn.disabled = false;
    }

    showError(message) {
        const errorElement = document.getElementById('errorMessage');
        const errorText = document.getElementById('errorText');
        
        errorText.textContent = message;
        errorElement.classList.remove('hidden');
        
        // 3秒后自动隐藏
        setTimeout(() => {
            this.hideError();
        }, 5000);
    }

    hideError() {
        const errorElement = document.getElementById('errorMessage');
        errorElement.classList.add('hidden');
    }

    checkForCustomTemplate() {
        const savedTemplate = localStorage.getItem('customTemplate');
        if (savedTemplate) {
            try {
                this.currentTemplate = JSON.parse(savedTemplate);
                this.showTemplateLoadedMessage();
            } catch (error) {
                console.error('加载自定义模板失败:', error);
                localStorage.removeItem('customTemplate');
            }
        }
    }

    loadCustomTemplate() {
        const input = document.createElement('input');
        input.type = 'file';
        input.accept = '.json';
        input.onchange = (event) => {
            const file = event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    try {
                        const template = JSON.parse(e.target.result);
                        this.currentTemplate = template;
                        localStorage.setItem('customTemplate', JSON.stringify(template));
                        this.showTemplateLoadedMessage();
                    } catch (error) {
                        alert('模板文件格式错误，请检查JSON格式');
                        console.error('模板解析失败:', error);
                    }
                };
                reader.readAsText(file);
            }
        };
        input.click();
    }

    showTemplateLoadedMessage() {
        if (this.currentTemplate) {
            const templateName = this.currentTemplate.template_name || '未命名模板';
            const message = `✅ 已加载自定义模板: ${templateName}`;
            
            // 创建临时提示消息
            const notification = document.createElement('div');
            notification.className = 'fixed top-4 right-4 bg-green-100 border border-green-300 text-green-700 px-4 py-2 rounded-md shadow-lg z-50';
            notification.textContent = message;
            document.body.appendChild(notification);
            
            // 3秒后移除
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 3000);
        }
    }

    checkDemoMode(result) {
        const demoNotice = document.getElementById('demoModeNotice');
        
        // 简单检查：如果返回的数据包含特定的演示数据特征，显示提示
        if (result.data && result.data.completed_tasks) {
            const firstTask = result.data.completed_tasks[0];
            if (firstTask && firstTask.task && firstTask.task.includes('用户认证模块开发')) {
                // 这很可能是演示数据
                demoNotice.classList.remove('hidden');
            } else {
                demoNotice.classList.add('hidden');
            }
        }
    }

    async exportToWord() {
        if (!this.currentReportData) {
            this.showError('没有可导出的报告数据');
            return;
        }

        try {
            const contentInput = document.getElementById('contentInput');
            const content = contentInput.value.trim();
            
            if (!content) {
                this.showError('请先生成周报');
                return;
            }

            // 调用后端Word导出API
            const response = await fetch(`${this.apiBaseUrl}/api/export/word`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    content: content,
                    template_schema: this.currentTemplate
                })
            });

            if (response.ok) {
                // 获取文件数据
                const blob = await response.blob();
                
                // 从响应头获取文件名，如果没有则使用默认名称
                const contentDisposition = response.headers.get('content-disposition');
                let filename = 'weekly_report.docx';
                
                if (contentDisposition) {
                    const filenameMatch = contentDisposition.match(/filename="(.+)"/);
                    if (filenameMatch) {
                        filename = filenameMatch[1];
                    }
                } else {
                    // 生成带时间戳的文件名
                    const today = new Date().toISOString().split('T')[0];
                    filename = `工作周报_${today}.docx`;
                }
                
                // 创建下载链接
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = filename;
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                window.URL.revokeObjectURL(url);
                
            } else {
                const errorData = await response.json();
                this.showError(`Word导出失败: ${errorData.detail || '未知错误'}`);
            }

        } catch (error) {
            console.error('Word导出失败:', error);
            this.showError('Word导出失败，请检查后端服务是否正常运行');
        }
    }
}

// 页面加载完成后初始化应用
document.addEventListener('DOMContentLoaded', () => {
    new WeeklyReportApp();
});