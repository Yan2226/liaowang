import os
import sys
from app import app, db
from app.utils.helpers import init_database

def main():
    # 初始化数据库
    with app.app_context():
        init_database()
    
    # 启动应用
    app.run(host='0.0.0.0', port=5000, debug=True)

if __name__ == '__main__':
    main()