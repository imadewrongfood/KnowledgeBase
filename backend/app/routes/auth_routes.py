from flask import request
from app.routes import auth_bp
from app.services.auth_service import AuthService
from app.utils.response import fail

@auth_bp.route("/register", methods=["POST"])
def register():
    """用户注册接口"""
    data = request.get_json()
    # 校验参数
    username = data.get("username")
    password = data.get("password")
    email = data.get("email")
    if not all([username, password, email]):
        return fail(msg="用户名、密码、邮箱不能为空")
    # 调用注册服务
    return AuthService.register(username, password, email)

@auth_bp.route("/login", methods=["POST"])
def login():
    """用户登录接口"""
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    if not all([username, password]):
        return fail(msg="用户名和密码不能为空")
    # 调用登录服务
    return AuthService.login(username, password)