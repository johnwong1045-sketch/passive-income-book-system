#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
市场趋势分析模块 - Topic Analyzer
分析当前Amazon KDP市场趋势，推荐5个高潜力选题
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class TopicAnalyzer:
    """市场趋势分析器"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化分析器
        
        Args:
            api_key: OpenAI API密钥（可选，不提供则使用模拟数据）
        """
        self.api_key = api_key
        self.use_mock = not api_key  # 如果没有API密钥，使用模拟数据
        
    def analyze_market_trends(self) -> Dict:
        """
        分析市场趋势
        
        Returns:
            包含市场分析结果的字典
        """
        if self.use_mock:
            return self._get_mock_trends()
        
        # 真实API调用逻辑（需要OpenAI API）
        return self._analyze_with_ai()
    
    def recommend_topics(self, num_topics: int = 5) -> List[Dict]:
        """
        推荐高潜力选题
        
        Args:
            num_topics: 推荐选题数量
            
        Returns:
            选题列表
        """
        if self.use_mock:
            return self._get_mock_topics()[:num_topics]
        
        # 真实AI推荐逻辑
        return self._recommend_with_ai(num_topics)
    
    def _get_mock_trends(self) -> Dict:
        """获取模拟市场趋势数据"""
        return {
            "market_overview": {
                "total_market_size": "$28,000,000,000",
                "growth_rate": "4.2%",
                "hot_categories": [
                    "商业心理学",
                    "个人成长",
                    "财务自由",
                    "营销策略",
                    "领导力"
                ],
                "analysis_date": datetime.now().strftime("%Y-%m-%d")
            },
            "trending_keywords": [
                {"keyword": "human psychology", "monthly_searches": 25000, "competition": "medium"},
                {"keyword": "business strategy", "monthly_searches": 18500, "competition": "high"},
                {"keyword": "passive income", "monthly_searches": 22000, "competition": "medium"},
                {"keyword": "persuasion techniques", "monthly_searches": 15000, "competition": "low"},
                {"keyword": "consumer behavior", "monthly_searches": 12000, "competition": "medium"}
            ],
            "competitor_analysis": {
                "top_sellers": [
                    {"title": "Influence: The Psychology of Persuasion", "rating": 4.7, "reviews": 15234},
                    {"title": "Thinking, Fast and Slow", "rating": 4.6, "reviews": 12891},
                    {"title": "Pre-suasion", "rating": 4.5, "reviews": 8456}
                ],
                "price_range": "$9.99 - $19.99",
                "average_length": "250-350 pages"
            }
        }
    
    def _get_mock_topics(self) -> List[Dict]:
        """获取模拟推荐选题"""
        return [
            {
                "topic_id": 1,
                "title": "The Psychology Behind Consumer Choices",
                "subtitle": "Why People Buy What They Don't Need",
                "category": "Business Psychology",
                "target_audience": "Marketers, Business Owners, Sales Professionals",
                "market_potential": {
                    "demand_score": 8.5,
                    "competition_score": 6.2,
                    "profit_potential": "$15,000 - $35,000/year",
                    "estimated_sales": "150-300 copies/month"
                },
                "key_angles": [
                    "Hidden psychological triggers in purchasing decisions",
                    "Case studies from successful brands",
                    "Practical frameworks for influencing behavior",
                    "Cultural differences in consumer psychology"
                ],
                "recommended_source_books": [
                    "《懂人性就是会赚钱》",
                    "《这就是人性》",
                    "《影响力》（中文版）"
                ],
                "differentiation_strategy": "Focus on practical, actionable strategies with Chinese business case studies adapted for Western audiences"
            },
            {
                "topic_id": 2,
                "title": "Hidden Patterns: Understanding Human Nature for Business Success",
                "subtitle": "Ancient Wisdom Meets Modern Psychology",
                "category": "Business Strategy",
                "target_audience": "Entrepreneurs, Team Leaders, HR Professionals",
                "market_potential": {
                    "demand_score": 7.8,
                    "competition_score": 5.5,
                    "profit_potential": "$12,000 - $28,000/year",
                    "estimated_sales": "120-250 copies/month"
                },
                "key_angles": [
                    "Universal human behavioral patterns across cultures",
                    "Building trust through understanding human nature",
                    "Team management based on personality insights",
                    "Negotiation strategies rooted in psychology"
                ],
                "recommended_source_books": [
                    "《这就是人性》",
                    "《底层逻辑》",
                    "《人性的弱点》（中文版）"
                ],
                "differentiation_strategy": "Bridge Eastern and Western psychological perspectives with unique cross-cultural insights"
            },
            {
                "topic_id": 3,
                "title": "The Micro-Habit Revolution",
                "subtitle": "Small Changes That Create Massive Wealth",
                "category": "Personal Finance",
                "target_audience": "Young Professionals, Side Hustlers, Aspiring Entrepreneurs",
                "market_potential": {
                    "demand_score": 9.2,
                    "competition_score": 7.8,
                    "profit_potential": "$18,000 - $42,000/year",
                    "estimated_sales": "200-400 copies/month"
                },
                "key_angles": [
                    "Behavioral economics for personal finance",
                    "Building wealth through systematic habits",
                    "Psychological barriers to saving and investing",
                    "Automation strategies for financial freedom"
                ],
                "recommended_source_books": [
                    "《底层逻辑》",
                    "《掌控习惯》（中文版）",
                    "《财富自由之路》"
                ],
                "differentiation_strategy": "Combine habit formation science with practical financial strategies, targeting millennials and Gen Z"
            },
            {
                "topic_id": 4,
                "title": "Influence Without Authority",
                "subtitle": "The New Science of Persuasion in Digital Age",
                "category": "Leadership & Influence",
                "target_audience": "Middle Managers, Project Leads, Freelancers",
                "market_potential": {
                    "demand_score": 8.0,
                    "competition_score": 6.8,
                    "profit_potential": "$14,000 - $32,000/year",
                    "estimated_sales": "140-280 copies/month"
                },
                "key_angles": [
                    "Building influence in flat organizations",
                    "Digital-age persuasion techniques",
                    "Cross-cultural communication strategies",
                    "Ethical influence and long-term relationships"
                ],
                "recommended_source_books": [
                    "《影响力》（中文版）",
                    "《关键对话》（中文版）",
                    "《非暴力沟通》（中文版）"
                ],
                "differentiation_strategy": "Focus on modern workplace dynamics and remote team management with proven frameworks"
            },
            {
                "topic_id": 5,
                "title": "The Pattern Thinker",
                "subtitle": "How to See Opportunities Others Miss",
                "category": "Critical Thinking & Strategy",
                "target_audience": "Entrepreneurs, Investors, Business Analysts",
                "market_potential": {
                    "demand_score": 7.5,
                    "competition_score": 5.0,
                    "profit_potential": "$11,000 - $25,000/year",
                    "estimated_sales": "110-220 copies/month"
                },
                "key_angles": [
                    "Mental models for business decision-making",
                    "Pattern recognition in market trends",
                    "Systems thinking for entrepreneurs",
                    "Case studies from successful innovators"
                ],
                "recommended_source_books": [
                    "《底层逻辑》",
                    "《穷查理宝典》（中文版）",
                    "《思考，快与慢》（中文版）"
                ],
                "differentiation_strategy": "Unique focus on pattern recognition with visual frameworks and practical exercises"
            }
        ]
    
    def _analyze_with_ai(self) -> Dict:
        """使用真实AI进行市场分析"""
        # TODO: 实现真实OpenAI API调用
        print("⚠️ 真实AI分析功能需要配置API密钥")
        return self._get_mock_trends()
    
    def _recommend_with_ai(self, num_topics: int) -> List[Dict]:
        """使用真实AI推荐选题"""
        # TODO: 实现真实OpenAI API调用
        print("⚠️ 真实AI推荐功能需要配置API密钥")
        return self._get_mock_topics()[:num_topics]
    
    def save_analysis(self, output_dir: str = "output") -> str:
        """
        保存分析结果到文件
        
        Args:
            output_dir: 输出目录
            
        Returns:
            保存的文件路径
        """
        os.makedirs(output_dir, exist_ok=True)
        
        analysis = {
            "market_trends": self.analyze_market_trends(),
            "recommended_topics": self.recommend_topics(5),
            "generated_at": datetime.now().isoformat()
        }
        
        output_file = os.path.join(output_dir, "topic_analysis.json")
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(analysis, f, indent=2, ensure_ascii=False)
        
        return output_file


def main():
    """命令行测试入口"""
    print("=== 市场趋势分析工具 ===\n")
    
    # 创建分析器（使用模拟数据）
    analyzer = TopicAnalyzer()
    
    # 运行分析
    print("📊 正在分析市场趋势...")
    trends = analyzer.analyze_market_trends()
    print(f"✅ 市场规模: {trends['market_overview']['total_market_size']}")
    print(f"✅ 增长率: {trends['market_overview']['growth_rate']}\n")
    
    print("🎯 正在推荐高潜力选题...")
    topics = analyzer.recommend_topics(5)
    for i, topic in enumerate(topics, 1):
        print(f"\n【选题 {i}】{topic['title']}")
        print(f"  副标题: {topic['subtitle']}")
        print(f"  需求评分: {topic['market_potential']['demand_score']}/10")
        print(f"  预估收益: {topic['market_potential']['profit_potential']}")
    
    # 保存结果
    print("\n💾 保存分析结果...")
    output_file = analyzer.save_analysis()
    print(f"✅ 已保存到: {output_file}")


if __name__ == "__main__":
    main()
