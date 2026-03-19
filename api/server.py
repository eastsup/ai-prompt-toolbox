#!/usr/bin/env python3
"""
AI提示词工具箱 - API 服务
用途：提供提示词优化的 REST API
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

# 提示词模板库
PROMPT_TEMPLATES = {
    "writing": [
        {"name": "文章续写", "template": "请根据以下内容续写文章，保持风格一致：\n\n{input}"},
        {"name": "摘要提炼", "template": "请用100字精炼概括以下内容的核心要点：\n\n{input}"},
        {"name": "风格改写", "template": "请将以下内容改写成{target_style}风格：\n\n{input}"}
    ],
    "coding": [
        {"name": "代码解释", "template": "请详细解释以下代码的功能和工作原理：\n\n```{language}\n{code}\n```"},
        {"name": "代码审查", "template": "请审查以下代码并指出潜在问题和改进建议：\n\n```{language}\n{code}\n```"},
        {"name": "Bug修复", "template": "请分析并修复以下代码中的Bug：\n\n```{language}\n{code}\n```"}
    ],
    "data": [
        {"name": "数据可视化建议", "template": "针对以下数据集，推荐最合适的数据可视化方式：\n{input}"},
        {"name": "统计分析", "template": "请对以下数据进行统计分析并给出解读：\n{input}"}
    ],
    "marketing": [
        {"name": "产品文案", "template": "请为{product}撰写吸引人的产品介绍文案，突出以下卖点：\n{features}"},
        {"name": "社交媒体", "template": "请为{topic}撰写一条吸引人的社交媒体帖子："},
        {"name": "广告语", "template": "请为{product}创作3条有创意的广告语："}
    ]
}

@app.route('/api/templates', methods=['GET'])
def get_templates():
    """获取所有提示词模板"""
    return jsonify(PROMPT_TEMPLATES)

@app.route('/api/templates/<category>', methods=['GET'])
def get_category_templates(category):
    """获取指定分类的模板"""
    if category in PROMPT_TEMPLATES:
        return jsonify(PROMPT_TEMPLATES[category])
    return jsonify({"error": "Category not found"}), 404

@app.route('/api/optimize', methods=['POST'])
def optimize_prompt():
    """优化提示词（这里需要接入AI API）"""
    data = request.json
    original = data.get('prompt', '')
    
    # 这里可以接入实际的 AI API 进行优化
    # 例如：OpenAI、Claude 等
    optimized = f"""【优化后的提示词】
{original}

改进建议：
1. 添加明确的角色设定
2. 明确输出格式要求
3. 添加约束条件"""
    
    return jsonify({
        "original": original,
        "optimized": optimized,
        "suggestions": [
            "添加具体的场景描述",
            "明确输出格式",
            "指定角色或视角"
        ]
    })

@app.route('/api/generate', methods=['POST'])
def generate_prompt():
    """根据场景生成提示词"""
    data = request.json
    category = data.get('category', 'writing')
    description = data.get('description', '')
    
    templates = PROMPT_TEMPLATES.get(category, [])
    if templates:
        template = templates[0]['template']
        generated = template.format(input=description) if '{input}' in template else template
        return jsonify({
            "category": category,
            "description": description,
            "generated": generated
        })
    
    return jsonify({"error": "生成失败"}), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    print("🚀 AI提示词工具箱 API 服务启动中...")
    print("📍 服务地址: http://localhost:5000")
    print("📚 API文档:")
    print("   - GET  /api/templates - 获取所有模板")
    print("   - GET  /api/templates/<category> - 获取分类模板")
    print("   - POST /api/optimize - 优化提示词")
    print("   - POST /api/generate - 生成提示词")
    app.run(debug=True, host='0.0.0.0', port=5000)
