from app import create_app

# 创建应用实例
app = create_app(config_name="dev")

if __name__ == "__main__":
    # 启动Flask服务
    app.run(
        host="0.0.0.0",  # 允许外部访问
        port=5000,       # 端口
        debug=True       # 开发环境开启DEBUG
    )