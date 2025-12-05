import requests
import json

# 测试保存单个数据功能
try:
    # 首先需要登录获取session
    session = requests.Session()
    
    # 测试访问数据管理页面
    response = requests.get('http://localhost:5000/data/manage')
    print(f"数据管理页面访问: {response.status_code}")
    
    # 测试保存数据功能
    response = requests.get('http://localhost:5000/data/1/save')
    print(f"保存单个数据: {response.status_code}")
    
    # 测试导出CSV功能
    response = requests.get('http://localhost:5000/data/1/export/csv')
    print(f"导出单个数据CSV: {response.status_code}")
    
    # 测试导出所有数据JSON功能
    response = requests.get('http://localhost:5000/data/export/all/json')
    print(f"导出所有数据JSON: {response.status_code}")
    
    # 测试导出所有数据CSV功能
    response = requests.get('http://localhost:5000/data/export/all/csv')
    print(f"导出所有数据CSV: {response.status_code}")
    
except Exception as e:
    print(f"保存数据功能测试失败: {e}")

print("保存数据功能测试完成")