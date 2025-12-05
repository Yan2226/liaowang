import requests

# 测试搜索功能
try:
    # 测试带关键词的搜索
    response = requests.get('http://localhost:5000/search?q=新闻')
    print(f"关键词搜索: {response.status_code}")
    
    # 测试空关键词搜索
    response = requests.get('http://localhost:5000/search')
    print(f"空搜索: {response.status_code}")
    
except Exception as e:
    print(f"搜索测试失败: {e}")

print("搜索功能测试完成")