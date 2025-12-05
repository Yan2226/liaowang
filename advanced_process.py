#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
增强版数据处理脚本
提供更多数据分析和清洗功能
"""

import sys
import os
import re
import jieba
import jieba.analyse
from collections import Counter
import numpy as np
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from app.controllers.data_processor import processor
from app.models.data import RawData, ProcessedData

class AdvancedDataProcessor:
    def __init__(self):
        pass
    
    def extract_keywords_tfidf(self, text, top_k=10):
        """使用TF-IDF算法提取关键词"""
        if not text:
            return ""
        
        # 使用jieba的TF-IDF方法提取关键词
        keywords = jieba.analyse.extract_tags(text, topK=top_k)
        return ",".join(keywords)
    
    def calculate_sentiment_score(self, text):
        """简单的情感分析（基于词典的方法）"""
        if not text:
            return 0.0
        
        # 简单的情感词典（实际应用中应该使用更完整的情感词典）
        positive_words = ['好', '优秀', '棒', '赞', '喜欢', '高兴', '满意', '成功', '进步', '发展']
        negative_words = ['坏', '差', '糟糕', '讨厌', '难过', '失望', '失败', '问题', '困难', '危机']
        
        pos_count = sum(1 for word in positive_words if word in text)
        neg_count = sum(1 for word in negative_words if word in text)
        
        # 计算情感得分 (-1 到 1)
        if pos_count + neg_count == 0:
            return 0.0
            
        return (pos_count - neg_count) / (pos_count + neg_count)
    
    def analyze_text_statistics(self, text):
        """分析文本统计信息"""
        if not text:
            return {}
        
        # 基本统计
        char_count = len(text)
        word_count = len(jieba.lcut(text))
        
        # 句子数（简单估算）
        sentence_count = len(re.split(r'[。！？；;!?]+', text)) - 1
        
        return {
            'char_count': char_count,
            'word_count': word_count,
            'sentence_count': sentence_count
        }
    
    def process_with_advanced_features(self, raw_data_id):
        """使用高级功能处理数据"""
        with app.app_context():
            raw_data = RawData.query.get(raw_data_id)
            if not raw_data:
                return False
                
            # 清理内容
            cleaned_content = processor.clean_text(raw_data.content)
            
            # 提取关键词（TF-IDF方法）
            keywords = self.extract_keywords_tfidf(cleaned_content)
            
            # 计算情感得分
            sentiment_score = self.calculate_sentiment_score(cleaned_content)
            
            # 检查是否已存在处理后的数据
            processed_data = ProcessedData.query.filter_by(raw_data_id=raw_data_id).first()
            
            if processed_data:
                # 更新现有记录
                processed_data.title = raw_data.title
                processed_data.cleaned_content = cleaned_content
                processed_data.keywords = keywords
                processed_data.sentiment_score = sentiment_score
            else:
                # 创建新记录
                processed_data = ProcessedData(
                    raw_data_id=raw_data.id,
                    title=raw_data.title,
                    cleaned_content=cleaned_content,
                    keywords=keywords,
                    sentiment_score=sentiment_score
                )
                db.session.add(processed_data)
            
            # 标记为已处理
            raw_data.processed = True
            db.session.commit()
            
            return True
    
    def batch_process_advanced(self, limit=100):
        """批量处理数据（高级功能）"""
        with app.app_context():
            raw_data_list = RawData.query.filter_by(processed=False).limit(limit).all()
            
            processed_count = 0
            for raw_data in raw_data_list:
                if self.process_with_advanced_features(raw_data.id):
                    processed_count += 1
                    
            return processed_count

# 全局实例
advanced_processor = AdvancedDataProcessor()

if __name__ == '__main__':
    # 测试高级处理功能
    print("开始高级数据处理...")
    processed = advanced_processor.batch_process_advanced()
    print(f"处理完成，共处理 {processed} 条数据")