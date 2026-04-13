import jwt
from datetime import datetime, timedelta
from flask import current_app
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from app.models.user import User
from app.utils.response import fail, success, unauthorized


class AuthService:
    @staticmethod
    def register(username, password, email):
        """用户注册"""
        # 检查用户名/邮箱是否已存在
        if User.query.filter_by(username=username).first():
            return fail(msg="用户名已存在")
        if User.query.filter_by(email=email).first():
            return fail(msg="邮箱已存在")

        # 密码哈希（不可逆）
        password_hash = generate_password_hash(password, method="pbkdf2:sha256")
        # 创建用户
        user = User(
            username=username,
            password_hash=password_hash,
            email=email
        )
        db.session.add(user)
        db.session.commit()

        return success(data=user.to_dict(), msg="注册成功")

    @staticmethod
    def login(username, password):
        """用户登录（签发Token）"""
        # 查找用户
        user = User.query.filter_by(username=username).first()
        if not user:
            return fail(msg="用户名或密码错误")
        if user.status == 0:
            return fail(msg="账号已禁用")
        # 验证密码
        if not check_password_hash(user.password_hash, password):
            return fail(msg="用户名或密码错误")

        # 更新最后登录时间
        user.last_login_at = datetime.now()
        db.session.commit()

        # 签发Token
        token = jwt.encode(
            {
                "user_id": user.user_id,
                "exp": datetime.utcnow() + current_app.config["JWT_ACCESS_TOKEN_EXPIRES"]
            },
            current_app.config["JWT_SECRET_KEY"],
            algorithm="HS256"
        )

        return success(data={
            "token": token,
            "user_info": user.to_dict()
        }, msg="登录成功")

    @staticmethod
    def verify_token(token):
        """验证Token"""
        try:
            # 解码Token
            payload = jwt.decode(
                token,
                current_app.config["JWT_SECRET_KEY"],
                algorithms=["HS256"]
            )
            user_id = payload.get("user_id")
            # 检查用户是否存在
            user = User.query.get(user_id)
            if not user or user.status == 0:
                return None
            return user
        except jwt.ExpiredSignatureError:
            # Token过期
            return None
        except Exception:
            # 其他错误（Token无效）
            return None