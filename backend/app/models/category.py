from app import db
from datetime import datetime


class Category(db.Model):
    """分类/文件夹表模型"""
    __tablename__ = "categories"

    category_id = db.Column(db.Integer, primary_key=True, autoincrement=True, comment="分类ID")
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False, comment="所属用户ID")
    parent_id = db.Column(db.Integer, db.ForeignKey("categories.category_id"), nullable=True, comment="父分类ID")
    category_name = db.Column(db.String(100), nullable=False, comment="分类名称")
    sort_order = db.Column(db.Integer, default=0, comment="排序序号")
    is_deleted = db.Column(db.SmallInteger, default=0, comment="软删除：0-未删，1-已删")
    created_at = db.Column(db.DateTime, default=datetime.now, comment="创建时间")
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    # 自关联（子分类）
    children = db.relationship("Category", backref=db.backref("parent", remote_side=[category_id]), lazy=True)
    # 关联知识
    knowledges = db.relationship("Knowledge", backref="category", lazy=True)

    def to_dict(self):
        """模型转字典（含子分类）"""
        return {
            "id": self.category_id,  # 前端用id，和你的假数据对齐
            "label": self.category_name,  # 前端用label，和你的假数据对齐
            "parent_id": self.parent_id,
            "sort_order": self.sort_order,
            "children": [child.to_dict() for child in self.children if not child.is_deleted]
        }