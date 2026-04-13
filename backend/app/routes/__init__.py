from flask import Blueprint

# 创建蓝图
auth_bp = Blueprint("auth", __name__)
category_bp = Blueprint("category", __name__)
knowledge_bp = Blueprint("knowledge", __name__)
upload_bp = Blueprint("upload", __name__)

# 导入路由视图（必须在蓝图创建后）
from app.routes import auth_routes, category_routes, knowledge_routes, upload_routes