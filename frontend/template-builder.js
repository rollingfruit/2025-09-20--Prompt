/**
 * 模板构建器JavaScript
 * 实现可视化模板设计功能
 */

class TemplateBuilder {
    constructor() {
        this.sections = [];
        this.currentEditingIndex = -1;
        this.sortable = null;
        this.init();
    }

    init() {
        this.bindEvents();
        this.initDefaultSections();
        this.updateSchemaPreview();
        this.initSortable();
    }

    bindEvents() {
        // 添加章节按钮
        document.getElementById('addSectionBtn').addEventListener('click', () => {
            this.openSectionModal();
        });

        // 模态框相关
        document.getElementById('closeSectionModal').addEventListener('click', () => {
            this.closeSectionModal();
        });

        document.getElementById('cancelSectionEdit').addEventListener('click', () => {
            this.closeSectionModal();
        });

        document.getElementById('sectionForm').addEventListener('submit', (e) => {
            this.handleSectionSave(e);
        });

        // 模板信息变更
        document.getElementById('templateName').addEventListener('input', () => {
            this.updateSchemaPreview();
        });

        document.getElementById('templateVersion').addEventListener('input', () => {
            this.updateSchemaPreview();
        });

        // 功能按钮
        document.getElementById('copySchemaBtn').addEventListener('click', () => {
            this.copySchema();
        });

        document.getElementById('exportSchemaBtn').addEventListener('click', () => {
            this.exportSchema();
        });

        document.getElementById('testTemplateBtn').addEventListener('click', () => {
            this.testTemplate();
        });
    }

    initDefaultSections() {
        // 添加默认章节
        this.sections = [
            {
                id: 'completed_tasks',
                title: '本周完成任务',
                type: 'tasks',
                format: 'list',
                required: true,
                order: 0,
                properties: {
                    item_properties: [
                        { field: 'task', title: '任务描述', type: 'text', required: true },
                        { field: 'impact', title: '业务影响', type: 'text', required: true },
                        { field: 'details', title: '技术细节', type: 'text', required: false }
                    ],
                    max_items: 10
                }
            },
            {
                id: 'next_week_plan',
                title: '下周工作计划',
                type: 'planning',
                format: 'list',
                required: true,
                order: 1,
                properties: {
                    item_properties: [
                        { field: 'task', title: '计划任务', type: 'text', required: true },
                        { field: 'priority', title: '优先级', type: 'priority', required: true },
                        { field: 'deadline', title: '截止时间', type: 'date', required: false }
                    ],
                    enable_priority: true,
                    max_items: 8
                }
            }
        ];
        this.renderSections();
    }

    initSortable() {
        const container = document.getElementById('sectionsContainer');
        this.sortable = Sortable.create(container, {
            handle: '.drag-handle',
            animation: 150,
            ghostClass: 'sortable-ghost',
            onEnd: (evt) => {
                // 更新章节顺序
                const oldIndex = evt.oldIndex;
                const newIndex = evt.newIndex;
                
                const movedSection = this.sections.splice(oldIndex, 1)[0];
                this.sections.splice(newIndex, 0, movedSection);
                
                // 更新order属性
                this.sections.forEach((section, index) => {
                    section.order = index;
                });
                
                this.updateSchemaPreview();
            }
        });
    }

    renderSections() {
        const container = document.getElementById('sectionsContainer');
        container.innerHTML = '';

        this.sections.forEach((section, index) => {
            const sectionCard = this.createSectionCard(section, index);
            container.appendChild(sectionCard);
        });
    }

    createSectionCard(section, index) {
        const card = document.createElement('div');
        card.className = 'section-card bg-gray-50 border border-gray-200 rounded-lg p-4';
        
        // 格式化类型和格式显示
        const typeLabels = {
            'tasks': '任务相关',
            'planning': '计划规划',
            'challenges': '挑战问题',
            'achievements': '成就成果',
            'learning': '学习成长',
            'metrics': '指标数据',
            'custom': '自定义'
        };
        
        const formatLabels = {
            'list': '列表',
            'table': '表格',
            'paragraph': '段落',
            'key_value': '键值对'
        };

        card.innerHTML = `
            <div class="flex items-start justify-between">
                <div class="flex items-start space-x-3 flex-1">
                    <div class="drag-handle text-gray-400 hover:text-gray-600 cursor-grab mt-1">
                        ⋮⋮
                    </div>
                    <div class="flex-1">
                        <div class="flex items-center space-x-2 mb-2">
                            <h3 class="text-lg font-medium text-gray-800">${section.title}</h3>
                            ${section.required ? '<span class="bg-red-100 text-red-800 text-xs px-2 py-1 rounded-full">必需</span>' : ''}
                        </div>
                        <div class="flex flex-wrap gap-2 text-sm text-gray-600">
                            <span class="bg-blue-100 text-blue-800 px-2 py-1 rounded">
                                ${typeLabels[section.type] || section.type}
                            </span>
                            <span class="bg-green-100 text-green-800 px-2 py-1 rounded">
                                ${formatLabels[section.format] || section.format}
                            </span>
                            <span class="bg-gray-100 text-gray-800 px-2 py-1 rounded">
                                ID: ${section.id}
                            </span>
                        </div>
                    </div>
                </div>
                <div class="flex space-x-2 ml-4">
                    <button 
                        class="edit-section-btn text-blue-600 hover:text-blue-800 p-1"
                        data-index="${index}"
                        title="编辑"
                    >
                        ✏️
                    </button>
                    <button 
                        class="delete-section-btn text-red-600 hover:text-red-800 p-1"
                        data-index="${index}"
                        title="删除"
                    >
                        🗑️
                    </button>
                </div>
            </div>
        `;

        // 绑定编辑和删除事件
        card.querySelector('.edit-section-btn').addEventListener('click', (e) => {
            const index = parseInt(e.target.dataset.index);
            this.editSection(index);
        });

        card.querySelector('.delete-section-btn').addEventListener('click', (e) => {
            const index = parseInt(e.target.dataset.index);
            this.deleteSection(index);
        });

        return card;
    }

    openSectionModal(sectionIndex = -1) {
        this.currentEditingIndex = sectionIndex;
        const modal = document.getElementById('sectionModal');
        const form = document.getElementById('sectionForm');

        if (sectionIndex >= 0) {
            // 编辑模式
            const section = this.sections[sectionIndex];
            document.getElementById('sectionTitle').value = section.title;
            document.getElementById('sectionType').value = section.type;
            document.getElementById('sectionFormat').value = section.format;
            document.getElementById('sectionRequired').checked = section.required;
        } else {
            // 新建模式
            form.reset();
        }

        modal.classList.remove('hidden');
    }

    closeSectionModal() {
        const modal = document.getElementById('sectionModal');
        modal.classList.add('hidden');
        this.currentEditingIndex = -1;
    }

    handleSectionSave(event) {
        event.preventDefault();

        const title = document.getElementById('sectionTitle').value.trim();
        const type = document.getElementById('sectionType').value;
        const format = document.getElementById('sectionFormat').value;
        const required = document.getElementById('sectionRequired').checked;

        if (!title) {
            alert('请输入章节标题');
            return;
        }

        // 生成ID
        const id = this.generateSectionId(title, type);

        const sectionData = {
            id: id,
            title: title,
            type: type,
            format: format,
            required: required,
            order: this.currentEditingIndex >= 0 ? this.sections[this.currentEditingIndex].order : this.sections.length,
            properties: this.generateDefaultProperties(type, format)
        };

        if (this.currentEditingIndex >= 0) {
            // 编辑模式
            this.sections[this.currentEditingIndex] = sectionData;
        } else {
            // 新建模式
            this.sections.push(sectionData);
        }

        this.renderSections();
        this.updateSchemaPreview();
        this.closeSectionModal();
    }

    generateSectionId(title, type) {
        // 简单的ID生成逻辑
        const base = title.replace(/[^a-zA-Z0-9\u4e00-\u9fa5]/g, '_').toLowerCase();
        const suffix = type === 'custom' ? '_custom' : '';
        return base + suffix;
    }

    generateDefaultProperties(type, format) {
        const properties = {};

        if (format === 'list') {
            properties.item_properties = this.getDefaultItemProperties(type);
            properties.max_items = 10;
        } else if (format === 'table') {
            properties.columns = this.getDefaultColumns(type);
            properties.max_items = 8;
        }

        if (type === 'planning') {
            properties.enable_priority = true;
        }

        return properties;
    }

    getDefaultItemProperties(type) {
        const commonProps = [
            { field: 'item', title: '内容', type: 'text', required: true }
        ];

        switch (type) {
            case 'tasks':
                return [
                    { field: 'task', title: '任务描述', type: 'text', required: true },
                    { field: 'impact', title: '业务影响', type: 'text', required: true },
                    { field: 'details', title: '技术细节', type: 'text', required: false }
                ];
            case 'planning':
                return [
                    { field: 'task', title: '计划任务', type: 'text', required: true },
                    { field: 'priority', title: '优先级', type: 'priority', required: true },
                    { field: 'deadline', title: '截止时间', type: 'date', required: false }
                ];
            case 'challenges':
                return [
                    { field: 'issue', title: '挑战描述', type: 'text', required: true },
                    { field: 'resolution', title: '解决方案', type: 'text', required: false }
                ];
            default:
                return commonProps;
        }
    }

    getDefaultColumns(type) {
        switch (type) {
            case 'tasks':
                return [
                    { field: 'task', title: '任务', type: 'text' },
                    { field: 'impact', title: '影响', type: 'text' },
                    { field: 'status', title: '状态', type: 'status' }
                ];
            case 'planning':
                return [
                    { field: 'task', title: '任务', type: 'text' },
                    { field: 'priority', title: '优先级', type: 'priority' },
                    { field: 'deadline', title: '截止时间', type: 'date' }
                ];
            default:
                return [
                    { field: 'item', title: '项目', type: 'text' },
                    { field: 'value', title: '值', type: 'text' }
                ];
        }
    }

    editSection(index) {
        this.openSectionModal(index);
    }

    deleteSection(index) {
        if (confirm('确定要删除这个章节吗？')) {
            this.sections.splice(index, 1);
            
            // 重新排序
            this.sections.forEach((section, i) => {
                section.order = i;
            });
            
            this.renderSections();
            this.updateSchemaPreview();
        }
    }

    updateSchemaPreview() {
        const schema = this.generateTemplateSchema();
        const preview = document.getElementById('schemaPreview');
        preview.textContent = JSON.stringify(schema, null, 2);
    }

    generateTemplateSchema() {
        const templateName = document.getElementById('templateName').value || '未命名模板';
        const version = document.getElementById('templateVersion').value || '1.0.0';

        return {
            template_name: templateName,
            version: version,
            sections: this.sections.map(section => ({
                id: section.id,
                title: section.title,
                type: section.type,
                format: section.format,
                required: section.required,
                order: section.order,
                properties: section.properties
            })),
            output_format: {
                style: 'professional',
                include_metrics: true,
                include_timestamp: true
            }
        };
    }

    copySchema() {
        const schema = this.generateTemplateSchema();
        const schemaText = JSON.stringify(schema, null, 2);
        
        navigator.clipboard.writeText(schemaText).then(() => {
            alert('Schema已复制到剪贴板！');
        }).catch(() => {
            // 降级方案
            const textarea = document.createElement('textarea');
            textarea.value = schemaText;
            document.body.appendChild(textarea);
            textarea.select();
            document.execCommand('copy');
            document.body.removeChild(textarea);
            alert('Schema已复制到剪贴板！');
        });
    }

    exportSchema() {
        const schema = this.generateTemplateSchema();
        const schemaText = JSON.stringify(schema, null, 2);
        
        const blob = new Blob([schemaText], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        
        const a = document.createElement('a');
        a.href = url;
        a.download = `${schema.template_name.replace(/[^a-zA-Z0-9]/g, '_')}_template.json`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        
        URL.revokeObjectURL(url);
    }

    testTemplate() {
        const schema = this.generateTemplateSchema();
        
        // 保存到localStorage，供主页面使用
        localStorage.setItem('customTemplate', JSON.stringify(schema));
        
        // 跳转到主页面并提示
        const newWindow = window.open('index.html', '_blank');
        
        setTimeout(() => {
            alert('自定义模板已保存，请在主页面测试生成效果！');
        }, 500);
    }
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    new TemplateBuilder();
});