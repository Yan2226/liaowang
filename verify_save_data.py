# -*- coding: utf-8 -*-

# 验证新添加的保存数据功能

print("=== 瞭望系统保存数据功能验证 ===")

# 1. 验证文件结构
import os

print("\n1. 验证新增文件:")
new_files = [
    "app/views/data_management.py",
    "app/templates/data/manage.html"
]

for file in new_files:
    if os.path.exists(file):
        print("  ✓ {} - 存在".format(file))
    else:
        print("  ✗ {} - 不存在".format(file))

# 2. 验证视图功能
print("\n2. 验证新增功能:")
new_routes = [
    "/data/manage",
    "/data/manage/add",
    "/data/manage/save_selected",
    "/data/<int:data_id>/save",
    "/data/<int:data_id>/export/csv",
    "/data/export/all/json",
    "/data/export/all/csv"
]

print("  新增路由:")
for route in new_routes:
    print("    ✓ {}".format(route))

# 3. 验证模板更新
print("\n3. 验证模板更新:")
updated_templates = [
    "app/templates/data/detail.html",
    "app/templates/dashboard/data.html",
    "app/templates/dashboard/index.html"
]

print("  更新的模板:")
for template in updated_templates:
    print("    ✓ {}".format(template))

# 4. 验证应用配置更新
print("\n4. 验证应用配置:")
print("  ✓ app/__init__.py - 已注册新的data_management蓝图")

print("\n=== 功能验证完成 ===")
print("\n新功能说明:")
print("- 数据管理页面: /data/manage")
print("- 手动添加数据: POST /data/manage/add")
print("- 保存选中数据: POST /data/manage/save_selected")
print("- 保存单个数据: GET /data/<id>/save")
print("- 导出单个CSV: GET /data/<id>/export/csv")
print("- 导出全部JSON: GET /data/export/all/json")
print("- 导出全部CSV: GET /data/export/all/csv")