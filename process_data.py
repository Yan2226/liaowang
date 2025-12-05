#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据处理脚本
用于处理和清洗收集到的原始数据
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app
from app.controllers.data_processor import processor
from app.models.data import RawData

def process_all_data():
    """处理所有未处理的数据"""
    with app.app_context():
        unprocessed_count = RawData.query.filter_by(processed=False).count()
        print(f"找到 {unprocessed_count} 条未处理的数据")
        
        if unprocessed_count > 0:
            processed_count = processor.batch_process()
            print(f"成功处理 {processed_count} 条数据")
        else:
            print("没有需要处理的数据")

if __name__ == '__main__':
    process_all_data()