import requests
import json

# 测试基本连接
try:
    response = requests.get('http://localhost:5000/')
    print(f"主页访问: {response.status_code}")
except Exception as e:
    print(f"主页访问失败: {e}")

# 测试登录页面
try:
    response = requests.get('http://localhost:5000/login')
    print(f"登录页访问: {response.status_code}")
except Exception as e:
    print(f"登录页访问失败: {e}")

# 测试注册页面
try:
    response = requests.get('http://localhost:5000/register')
    print(f"注册页访问: {response.status_code}")
except Exception as e:
    print(f"注册页访问失败: {e}")

print("测试完成")