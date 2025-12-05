#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据收集脚本
用于从不同数据源收集数据
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from app.controllers.data_collector import collector
from app.models.data import DataSource

def collect_all_sources():
    """收集所有数据源的数据"""
    with app.app_context():
        sources = DataSource.query.all()
        print(f"找到 {len(sources)} 个数据源")
        
        for source in sources:
            print(f"正在收集数据源: {source.name} ({source.source_type})")
            
            if source.source_type == 'RSS':
                success = collector.collect_from_rss(source.id)
            elif source.source_type == 'Web':
                success = collector.collect_from_web(source.id)
            elif source.source_type == 'API':
                success = collector.collect_from_api(source.id)
            else:
                print(f"不支持的数据源类型: {source.source_type}")
                continue
                
            if success:
                print(f"  ✓ 成功收集数据源: {source.name}")
            else:
                print(f"  ✗ 收集数据源失败: {source.name}")

if __name__ == '__main__':
    collect_all_sources()