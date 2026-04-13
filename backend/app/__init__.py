from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os
from config import config_map

# 初始化数据库ORM
db = SQLAlchemy()


def create_app(config_name="dev"):
    """创建Flask应用实例"""
    app = Flask(__name__)

    # 加载配置
    config_class = config_map.get(config_name, config_map["dev"])
    app.config.from_object(config_class)

    # 初始化数据库
    db.init_app(app)

    # 解决跨域（前后端分离必备）
    CORS(app, supports_credentials=True)

    # 创建上传目录（如果不存在）
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(os.path.join(app.config["UPLOAD_FOLDER"], "images"), exist_ok=True)
    os.makedirs(os.path.join(app.config["UPLOAD_FOLDER"], "documents"), exist_ok=True)

    # 注册路由蓝图
    from app.routes import auth_bp, category_bp, knowledge_bp, upload_bp
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(category_bp, url_prefix="/api/category")
    app.register_blueprint(knowledge_bp, url_prefix="/api/knowledge")
    app.register_blueprint(upload_bp, url_prefix="/api/upload")

    # 应用启动时创建数据库表（仅开发环境，生产环境建议用迁移工具）
    with app.app_context():
        db.create_all()

    return app