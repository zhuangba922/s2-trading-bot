"""
CS2饰品交易分析机器人 - 启动脚本
"""
from app import create_app, socketio
import os

app = create_app()

if __name__ == '__main__':
    print("=" * 60)
    print("CS2饰品交易分析机器人")
    print("=" * 60)
    print("功能:")
    print("  1. 大盘走势分析 - 判断今天/当前小时是否是买点")
    print("  2. 热门饰品推荐 - 自动筛选走势良好的饰品")
    print("  3. 饰品智能分析 - 搜索任意饰品获取买卖点建议")
    print("=" * 60)
    print("访问地址: http://localhost:5000")
    print("=" * 60)
    
    # 生产环境使用 gunicorn，开发环境使用 socketio
    port = int(os.environ.get('PORT', 5000))
    socketio.run(app, host='0.0.0.0', port=port, debug=True)
else:
    # 生产环境导出 app
    application = app
