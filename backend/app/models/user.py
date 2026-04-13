from app import db
from datetime import datetime


class User(db.Model):
    """用户表模型"""
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True, comment="用户ID")
    username = db.Column(db.String(50), unique=True, nullable=False, comment="用户名")
    password_hash = db.Column(db.String(255), nullable=False, comment="密码哈希")
    email = db.Column(db.String(100), unique=True, nullable=False, comment="邮箱")
    status = db.Column(db.SmallInteger, default=1, comment="状态：1-正常，0-禁用")
    last_login_at = db.Column(db.DateTime, nullable=True, comment="最后登录时间")
    created_at = db.Column(db.DateTime, default=datetime.now, comment="创建时间")
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    # 关联关系（用户-分类、用户-知识、用户-标签）
    categories = db.relationship("Category", backref="user", lazy=True, cascade="all, delete-orphan")
    knowledges = db.relationship("Knowledge", backref="user", lazy=True, cascade="all, delete-orphan")
    tags = db.relationship("Tag", backref="user", lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        """模型转字典（用于接口返回）"""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "status": self.status,
            "last_login_at": self.last_login_at.strftime("%Y-%m-%d %H:%M:%S") if self.last_login_at else None,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M:%S")
        }