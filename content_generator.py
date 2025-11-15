#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
内容生成模块 - Content Generator
基于选定选题生成完整书籍大纲和样章
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class ContentGenerator:
    """书籍内容生成器"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化生成器
        
        Args:
            api_key: OpenAI API密钥（可选）
        """
        self.api_key = api_key
        self.use_mock = not api_key
        
    def generate_outline(self, topic: Dict, num_chapters: int = 10) -> Dict:
        """
        生成书籍大纲
        
        Args:
            topic: 选题信息
            num_chapters: 章节数量
            
        Returns:
            完整大纲
        """
        if self.use_mock:
            return self._get_mock_outline(topic, num_chapters)
        
        return self._generate_outline_with_ai(topic, num_chapters)
    
    def generate_sample_chapter(self, outline: Dict, chapter_num: int = 1) -> str:
        """
        生成样章
        
        Args:
            outline: 书籍大纲
            chapter_num: 章节编号
            
        Returns:
            样章内容（Markdown格式）
        """
        if self.use_mock:
            return self._get_mock_chapter(outline, chapter_num)
        
        return self._generate_chapter_with_ai(outline, chapter_num)
    
    def _get_mock_outline(self, topic: Dict, num_chapters: int) -> Dict:
        """获取模拟大纲"""
        book_title = topic.get('title', 'Untitled Book')
        
        return {
            "book_info": {
                "title": book_title,
                "subtitle": topic.get('subtitle', ''),
                "target_audience": topic.get('target_audience', 'General readers'),
                "estimated_pages": "280-320",
                "reading_level": "Intermediate to Advanced",
                "writing_style": "Engaging narrative with practical examples"
            },
            "structure": {
                "total_chapters": num_chapters,
                "estimated_word_count": "60,000-70,000",
                "chapter_length": "6,000-7,000 words per chapter"
            },
            "chapters": [
                {
                    "chapter_number": 1,
                    "title": "The Hidden Forces Behind Every Decision",
                    "subtitle": "Understanding the Psychology of Choice",
                    "key_points": [
                        "The dual-process theory: System 1 vs System 2 thinking",
                        "How emotions override logic in decision-making",
                        "The role of cognitive biases in consumer behavior",
                        "Real-world case study: Apple's product launch strategy"
                    ],
                    "learning_outcomes": [
                        "Identify the psychological triggers in purchasing decisions",
                        "Understand how brands manipulate perception",
                        "Apply these insights to ethical marketing"
                    ],
                    "estimated_word_count": 6500
                },
                {
                    "chapter_number": 2,
                    "title": "The Scarcity Principle",
                    "subtitle": "Why Limited Availability Drives Demand",
                    "key_points": [
                        "The psychology of FOMO (Fear of Missing Out)",
                        "Creating perceived scarcity in digital products",
                        "Cultural variations in scarcity responses",
                        "Case study: Supreme's drop model success"
                    ],
                    "learning_outcomes": [
                        "Design scarcity-based marketing campaigns",
                        "Avoid unethical manipulation tactics",
                        "Measure the effectiveness of urgency signals"
                    ],
                    "estimated_word_count": 6200
                },
                {
                    "chapter_number": 3,
                    "title": "Social Proof and the Herd Mentality",
                    "subtitle": "How Others Influence What We Buy",
                    "key_points": [
                        "Types of social proof: expert, celebrity, user, wisdom of crowds",
                        "The neuroscience behind conformity",
                        "Building authentic social proof for your brand",
                        "Case study: Amazon's review system psychology"
                    ],
                    "learning_outcomes": [
                        "Leverage social proof ethically",
                        "Identify fake vs authentic social signals",
                        "Build community-driven marketing strategies"
                    ],
                    "estimated_word_count": 6800
                },
                {
                    "chapter_number": 4,
                    "title": "The Anchoring Effect",
                    "subtitle": "How First Impressions Set the Stage",
                    "key_points": [
                        "Price anchoring in retail and online stores",
                        "Cognitive anchoring beyond pricing",
                        "Setting effective reference points",
                        "Case study: Real estate pricing strategies"
                    ],
                    "learning_outcomes": [
                        "Set strategic price anchors",
                        "Frame comparisons to your advantage",
                        "Understand competitive positioning"
                    ],
                    "estimated_word_count": 6400
                },
                {
                    "chapter_number": 5,
                    "title": "The Power of Storytelling",
                    "subtitle": "Why Narratives Sell Better Than Facts",
                    "key_points": [
                        "Neurological response to stories vs data",
                        "The hero's journey in brand marketing",
                        "Building emotional connections through narrative",
                        "Case study: Nike's 'Just Do It' campaign evolution"
                    ],
                    "learning_outcomes": [
                        "Craft compelling brand stories",
                        "Use narrative structures in content marketing",
                        "Connect products to customer aspirations"
                    ],
                    "estimated_word_count": 7000
                },
                {
                    "chapter_number": 6,
                    "title": "Reciprocity in Modern Commerce",
                    "subtitle": "The Give-and-Take That Drives Loyalty",
                    "key_points": [
                        "The reciprocity principle in psychology",
                        "Free samples, trials, and gated content",
                        "Building long-term customer relationships",
                        "Case study: Costco's sample strategy"
                    ],
                    "learning_outcomes": [
                        "Design effective freemium models",
                        "Create value-first marketing funnels",
                        "Build reciprocal customer relationships"
                    ],
                    "estimated_word_count": 6300
                },
                {
                    "chapter_number": 7,
                    "title": "Authority and Trust",
                    "subtitle": "Why Expertise Matters in Persuasion",
                    "key_points": [
                        "Building authority in your niche",
                        "Visual symbols of expertise and credibility",
                        "The role of certifications and endorsements",
                        "Case study: How doctors became Coca-Cola marketers"
                    ],
                    "learning_outcomes": [
                        "Establish thought leadership",
                        "Leverage expert positioning",
                        "Build credibility without credentials"
                    ],
                    "estimated_word_count": 6600
                },
                {
                    "chapter_number": 8,
                    "title": "The Consistency Trap",
                    "subtitle": "How Small Commitments Lead to Big Sales",
                    "key_points": [
                        "Commitment and consistency bias",
                        "The foot-in-the-door technique",
                        "Progressive disclosure in user onboarding",
                        "Case study: Subscription model psychology"
                    ],
                    "learning_outcomes": [
                        "Design multi-step conversion funnels",
                        "Use micro-commitments effectively",
                        "Reduce customer churn through consistency"
                    ],
                    "estimated_word_count": 6500
                },
                {
                    "chapter_number": 9,
                    "title": "Neuromarketing in the Digital Age",
                    "subtitle": "Technology Meets Psychology",
                    "key_points": [
                        "Eye-tracking and attention heatmaps",
                        "The psychology of color and design",
                        "AI-powered personalization",
                        "Case study: Netflix's recommendation algorithm"
                    ],
                    "learning_outcomes": [
                        "Apply neuromarketing insights to digital products",
                        "Optimize user interfaces for conversion",
                        "Balance personalization with privacy"
                    ],
                    "estimated_word_count": 6900
                },
                {
                    "chapter_number": 10,
                    "title": "Ethical Influence",
                    "subtitle": "Building Sustainable Success",
                    "key_points": [
                        "The dark side of manipulation",
                        "Long-term vs short-term persuasion tactics",
                        "Building brands people trust",
                        "Framework for ethical marketing decisions"
                    ],
                    "learning_outcomes": [
                        "Navigate ethical dilemmas in marketing",
                        "Build sustainable competitive advantages",
                        "Create win-win customer relationships"
                    ],
                    "estimated_word_count": 6700
                }
            ],
            "appendices": [
                {
                    "title": "Recommended Reading List",
                    "description": "20 essential books on psychology, marketing, and influence"
                },
                {
                    "title": "Practical Exercises",
                    "description": "Worksheets for applying each chapter's principles"
                },
                {
                    "title": "Case Study Index",
                    "description": "Quick reference for all real-world examples"
                }
            ]
        }
    
    def _get_mock_chapter(self, outline: Dict, chapter_num: int) -> str:
        """获取模拟样章"""
        chapter = outline['chapters'][chapter_num - 1]
        
        return f"""# Chapter {chapter_num}: {chapter['title']}
## {chapter['subtitle']}

**Learning Objectives:**
{chr(10).join(f"- {outcome}" for outcome in chapter['learning_outcomes'])}

---

## Introduction

Every day, millions of people make purchasing decisions that seem completely rational to them. They believe they're in control, weighing pros and cons, comparing prices, and making logical choices. But what if I told you that most of these decisions are made long before conscious thought enters the picture?

Consider this: A woman walks into a coffee shop, glances at the menu, and orders a grande caramel macchiato without much thought. She thinks she's chosen it because she likes the taste. But the reality is far more complex. The music playing in the background, the smell of roasted beans, the strategic placement of the pastry display, the friendly barista's smile, and even the font on the menu board – all of these elements have subtly influenced her decision in ways she'll never realize.

This is the hidden world of consumer psychology, where understanding human nature becomes the ultimate competitive advantage.

## The Dual-Process Theory: Your Brain's Two Systems

In 2002, psychologist Daniel Kahneman won the Nobel Prize in Economics for his work on decision-making. His groundbreaking research revealed that our brains operate using two distinct systems:

**System 1: The Automatic Pilot**
- Fast, intuitive, and emotional
- Operates unconsciously
- Requires little effort
- Prone to biases and errors
- Responsible for about 95% of our decisions

**System 2: The Analytical Thinker**
- Slow, deliberate, and logical
- Requires conscious effort
- Energy-intensive
- More accurate but easily exhausted
- Only kicks in when System 1 encounters difficulty

Here's the crucial insight: System 1 is the dominant force in consumer behavior. When someone claims they "carefully considered" a purchase, they're usually rationalizing a decision System 1 already made.

### Real-World Application: Apple's Genius Move

Apple understood this principle better than most. When they designed their retail stores, they didn't just create places to sell products – they engineered experiences that speak directly to System 1.

Walk into any Apple Store, and notice:
- The minimalist design reduces cognitive load
- Products are unboxed and touchable (tactile engagement)
- The Genius Bar name leverages authority bias
- Blue-shirted employees appear helpful, not pushy
- Natural materials (wood, glass) create warmth
- Open spaces feel less threatening than traditional retail

By the time your System 2 (analytical mind) starts considering whether you need that new iPhone, System 1 has already decided based on the emotional experience. System 2's job becomes finding justifications: "I need a better camera for work" or "My current phone is slowing down."

## The Emotion-Logic Paradox

Traditional economics assumed humans were rational actors making logical decisions. The reality couldn't be more different. Neuroscientist Antonio Damasio's research on patients with damage to emotion-processing brain regions revealed something shocking: these patients couldn't make decisions at all.

Without emotions, they became paralyzed by endless analysis. They could logically evaluate options but couldn't choose between them. This led to a profound realization: **Emotions don't interfere with decision-making; they enable it.**

### The Four Emotional Drivers

Research by Harvard professor Gerald Zaltman found that 95% of purchase decisions are subconscious, driven by four core emotional needs:

1. **The Need to Belong**
   - Drives brand loyalty and community purchases
   - Example: Harley-Davidson owners tattooing the logo on their bodies

2. **The Need for Security**
   - Fuels insurance, warranty, and premium product sales
   - Example: Volvo's entire brand positioning

3. **The Need for Achievement**
   - Powers luxury goods and status symbols
   - Example: Rolex's "A crown for every achievement" messaging

4. **The Need for Freedom**
   - Motivates experiences and lifestyle products
   - Example: Airbnb's "Belong anywhere" campaign

Successful brands don't sell products; they sell emotional fulfillment disguised as products.

## Cognitive Biases: The Shortcuts That Trick Us

Our brains evolved to make quick decisions in life-or-death situations. These mental shortcuts (heuristics) helped our ancestors survive but create predictable biases in modern consumer contexts.

### The Availability Bias

We overestimate the likelihood of events we can easily recall. This is why:
- News coverage of plane crashes makes people fear flying despite statistics
- Viral product reviews disproportionately influence purchasing
- Recent experiences heavily weight future choices

**Marketing Application:** Create memorable, shareable experiences. Tesla doesn't advertise; they create viral moments (like launching a car into space).

### The Confirmation Bias

We seek information that confirms our existing beliefs and ignore contradicting evidence.

**Marketing Application:** Position your product as validating your customer's self-image. Patagonia's environmental activism attracts customers who see themselves as eco-conscious, reinforcing their identity with every purchase.

### The Halo Effect

One positive trait creates an overall positive impression. This is why:
- Attractive people are perceived as more competent
- Well-designed packaging suggests quality products
- Premium pricing signals superior value

**Marketing Application:** Invest heavily in your strongest brand attribute. Once established, customers will assume excellence across all dimensions.

## Putting It Into Practice: A Framework

Understanding psychology is worthless without application. Here's a practical framework for ethical influence:

**Step 1: Identify the Core Emotion**
What does your customer truly want? Not what your product does, but what it makes them feel.

**Step 2: Remove Friction for System 1**
Make the instinctive "yes" as easy as possible:
- Simplify choices (3 options maximum)
- Use social proof prominently
- Create urgency authentically
- Design for mobile-first impulse

**Step 3: Satisfy System 2's Need for Justification**
Provide logical reasons they can tell themselves and others:
- Detailed specifications
- Comparison charts
- Money-back guarantees
- Expert endorsements

**Step 4: Build Post-Purchase Confidence**
Reduce cognitive dissonance (buyer's remorse):
- Onboarding sequences
- Thank you messages
- Community building
- Continued value delivery

## Key Takeaways

1. Most purchasing decisions happen unconsciously through System 1 thinking
2. Emotions enable decision-making; they don't hinder it
3. Cognitive biases create predictable patterns you can ethically leverage
4. Successful marketing speaks to both the emotional and rational mind
5. Long-term success requires genuine value, not manipulation

## Reflection Questions

- What emotions drive purchasing in your industry?
- How can you reduce cognitive friction in your customer journey?
- Which cognitive biases are most relevant to your target audience?
- Where might you be accidentally triggering negative emotional responses?

---

**Next Chapter Preview:** In Chapter 2, we'll explore the Scarcity Principle – why limited availability drives demand and how to use urgency ethically in your marketing.

---

*Word Count: 1,094 words*
*Estimated Reading Time: 8-10 minutes*
"""
    
    def _generate_outline_with_ai(self, topic: Dict, num_chapters: int) -> Dict:
        """使用AI生成大纲"""
        # TODO: 实现真实API调用
        print("⚠️ 真实AI大纲生成功能需要配置API密钥")
        return self._get_mock_outline(topic, num_chapters)
    
    def _generate_chapter_with_ai(self, outline: Dict, chapter_num: int) -> str:
        """使用AI生成章节"""
        # TODO: 实现真实API调用
        print("⚠️ 真实AI章节生成功能需要配置API密钥")
        return self._get_mock_chapter(outline, chapter_num)
    
    def save_outline(self, outline: Dict, output_dir: str = "output") -> str:
        """保存大纲到文件"""
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, "book_outline.json")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(outline, f, indent=2, ensure_ascii=False)
        
        return output_file
    
    def save_chapter(self, content: str, chapter_num: int, output_dir: str = "output") -> str:
        """保存章节到文件"""
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, f"chapter_{chapter_num}_sample.md")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return output_file


def main():
    """命令行测试入口"""
    print("=== 内容生成工具 ===\n")
    
    # 模拟选题
    mock_topic = {
        "title": "The Psychology Behind Consumer Choices",
        "subtitle": "Why People Buy What They Don't Need",
        "target_audience": "Marketers, Business Owners, Sales Professionals"
    }
    
    # 创建生成器
    generator = ContentGenerator()
    
    # 生成大纲
    print("📝 正在生成书籍大纲...")
    outline = generator.generate_outline(mock_topic, num_chapters=10)
    print(f"✅ 已生成 {outline['structure']['total_chapters']} 章大纲")
    print(f"   预计字数: {outline['structure']['estimated_word_count']}\n")
    
    # 生成样章
    print("✍️  正在生成第1章样章...")
    chapter = generator.generate_sample_chapter(outline, chapter_num=1)
    word_count = len(chapter.split())
    print(f"✅ 样章已生成 ({word_count} words)\n")
    
    # 保存文件
    print("💾 保存文件...")
    outline_file = generator.save_outline(outline)
    chapter_file = generator.save_chapter(chapter, 1)
    print(f"✅ 大纲: {outline_file}")
    print(f"✅ 样章: {chapter_file}")


if __name__ == "__main__":
    main()
