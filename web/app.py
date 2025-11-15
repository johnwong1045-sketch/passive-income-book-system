#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask Web应用 - 睡后版税区
"""

import sys
import os

# 添加父目录到路径以导入模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request, jsonify
from topic_analyzer import TopicAnalyzer
from content_generator import ContentGenerator
import json

app = Flask(__name__)

# 全局变量存储状态
analyzer = None
generator = None
current_topic = None
current_outline = None

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze_market():
    """API: 分析市场趋势"""
    global analyzer
    try:
        data = request.get_json()
        api_key = data.get('api_key', '')
        
        analyzer = TopicAnalyzer(api_key if api_key else None)
        trends = analyzer.analyze_market_trends()
        
        return jsonify({
            'success': True,
            'data': trends
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/topics', methods=['GET'])
def get_topics():
    """API: 获取推荐选题"""
    global analyzer
    try:
        if not analyzer:
            analyzer = TopicAnalyzer()
        
        topics = analyzer.recommend_topics(5)
        
        return jsonify({
            'success': True,
            'data': topics
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/outline', methods=['POST'])
def generate_outline():
    """API: 生成书籍大纲"""
    global generator, current_topic, current_outline
    try:
        data = request.get_json()
        topic_id = data.get('topic_id')
        api_key = data.get('api_key', '')
        
        # 获取选题
        if not analyzer:
            return jsonify({
                'success': False,
                'error': '请先分析市场趋势'
            }), 400
        
        topics = analyzer.recommend_topics(5)
        current_topic = next((t for t in topics if t['topic_id'] == topic_id), None)
        
        if not current_topic:
            return jsonify({
                'success': False,
                'error': '选题不存在'
            }), 404
        
        # 生成大纲
        generator = ContentGenerator(api_key if api_key else None)
        current_outline = generator.generate_outline(current_topic, num_chapters=10)
        
        return jsonify({
            'success': True,
            'data': current_outline
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/chapter', methods=['POST'])
def generate_chapter():
    """API: 生成样章"""
    global current_outline
    try:
        if not current_outline:
            return jsonify({
                'success': False,
                'error': '请先生成大纲'
            }), 400
        
        data = request.get_json()
        chapter_num = data.get('chapter_num', 1)
        
        chapter_content = generator.generate_sample_chapter(current_outline, chapter_num)
        
        return jsonify({
            'success': True,
            'data': {
                'chapter_number': chapter_num,
                'content': chapter_content,
                'word_count': len(chapter_content.split())
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/preview', methods=['GET'])
def get_preview():
    """API: 获取书籍预览"""
    global current_outline, current_topic
    try:
        if not current_outline or not current_topic:
            return jsonify({
                'success': False,
                'error': '请先完成前面的步骤'
            }), 400
        
        preview = {
            'topic': current_topic,
            'outline': current_outline,
            'stats': {
                'total_chapters': current_outline['structure']['total_chapters'],
                'estimated_word_count': current_outline['structure']['estimated_word_count'],
                'estimated_pages': current_outline['book_info']['estimated_pages'],
                'target_audience': current_outline['book_info']['target_audience']
            }
        }
        
        return jsonify({
            'success': True,
            'data': preview
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/business-analysis', methods=['POST'])
def business_analysis():
    """API: 商业化分析"""
    try:
        data = request.get_json()
        topic_data = data.get('topic', {})
        
        # 计算成本和收益
        ai_cost = 850  # AI生成基础成本
        editing_cost = 1200  # 人工编辑
        design_cost = 350  # 封面设计
        total_cost = ai_cost + editing_cost + design_cost
        
        # 定价策略
        ebook_price = 14.99
        paperback_price = 24.99
        
        # Amazon版税
        ebook_royalty = ebook_price * 0.70
        paperback_royalty = paperback_price * 0.35
        
        # 回本计算
        breakeven_ebook = int(total_cost / ebook_royalty) + 1
        breakeven_mixed = int(total_cost / ((ebook_royalty + paperback_royalty) / 2)) + 1
        
        # 市场潜力
        market_potential = topic_data.get('market_potential', {})
        monthly_sales_low = 120
        monthly_sales_high = 280
        
        # 年收益预估
        monthly_revenue_low = monthly_sales_low * ebook_royalty
        monthly_revenue_high = monthly_sales_high * ebook_royalty
        yearly_revenue_low = monthly_revenue_low * 12
        yearly_revenue_high = monthly_revenue_high * 12
        
        analysis = {
            'cost_breakdown': {
                'ai_generation': ai_cost,
                'human_editing': editing_cost,
                'cover_design': design_cost,
                'total': total_cost
            },
            'pricing_strategy': {
                'ebook': ebook_price,
                'paperback': paperback_price,
                'ebook_royalty': round(ebook_royalty, 2),
                'paperback_royalty': round(paperback_royalty, 2)
            },
            'breakeven_analysis': {
                'ebook_only': breakeven_ebook,
                'mixed_format': breakeven_mixed,
                'estimated_months_to_breakeven': '3-6'
            },
            'revenue_projection': {
                'monthly': {
                    'low': round(monthly_revenue_low, 2),
                    'high': round(monthly_revenue_high, 2)
                },
                'yearly': {
                    'low': round(yearly_revenue_low, 2),
                    'high': round(yearly_revenue_high, 2)
                }
            },
            'roi_analysis': {
                'first_year_roi_low': f"{round((yearly_revenue_low - total_cost) / total_cost * 100, 1)}%",
                'first_year_roi_high': f"{round((yearly_revenue_high - total_cost) / total_cost * 100, 1)}%",
                'payback_period': '3-6 months'
            }
        }
        
        return jsonify({
            'success': True,
            'data': analysis
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """健康检查端点"""
    return jsonify({
        'status': 'healthy',
        'service': 'passive-income-book-system'
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
