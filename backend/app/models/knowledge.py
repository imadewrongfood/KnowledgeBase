from app import db
from datetime import datetime

# 知识-标签关联表（多对多）
knowledge_tags = db.Table(
    "knowledge_tags",
    db.Column("knowledge_id", db.Integer, db.ForeignKey("knowledge.knowledge_id"), primary_key=True),
    db.Column("tag_id", db.Integer, db.ForeignKey("tags.tag_id"), primary_key=True),
    db.Column("created_at", db.DateTime, default=datetime.now, comment="关联时间")
)


class Knowledge(db.Model):
    """知识内容表模型"""
    __tablename__ = "knowledge"

    knowledge_id = db.Column(db.Integer, primary_key=True, autoincrement=True, comment="知识ID")
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False, comment="所属用户ID")
    category_id = db.Column(db.Integer, db.ForeignKey("categories.category_id"), nullable=True, comment="所属分类ID")
    title = db.Column(db.String(255), nullable=False, comment="知识标题")
    content = db.Column(db.Text, nullable=True, comment="知识内容")
    is_deleted = db.Column(db.SmallInteger, default=0, comment="软删除：0-未删，1-已删")
    created_at = db.Column(db.DateTime, default=datetime.now, comment="创建时间")
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    # 关联标签、附件
    tags = db.relationship("Tag", secondary=knowledge_tags, backref="knowledges", lazy=True)
    attachments = db.relationship("Attachment", backref="knowledge", lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        """模型转字典（含标签、附件）"""
        return {
            "knowledge_id": self.knowledge_id,
            "title": self.title,
            "category": self.category.category_name if self.category else None,
            "category_id": self.category_id,
            "content": self.content,
            "createTime": self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "tags": [tag.tag_name for tag in self.tags],
            "attachments": [attachment.to_dict() for attachment in self.attachments]
        }


class Tag(db.Model):
    """标签表模型"""
    __tablename__ = "tags"

    tag_id = db.Column(db.Integer, primary_key=True, autoincrement=True, comment="标签ID")
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False, comment="所属用户ID")
    tag_name = db.Column(db.String(50), nullable=False, comment="标签名称")
    is_deleted = db.Column(db.SmallInteger, default=0, comment="软删除：0-未删，1-已删")
    created_at = db.Column(db.DateTime, default=datetime.now, comment="创建时间")
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    def to_dict(self):
        return {"tag_id": self.tag_id, "tag_name": self.tag_name}


class Attachment(db.Model):
    """附件表模型"""
    __tablename__ = "attachments"

    attachment_id = db.Column(db.Integer, primary_key=True, autoincrement=True, comment="附件ID")
    knowledge_id = db.Column(db.Integer, db.ForeignKey("knowledge.knowledge_id"), nullable=False, comment="所属知识ID")
    file_name = db.Column(db.String(255), nullable=False, comment="原始文件名")
    file_type = db.Column(db.String(50), nullable=False, comment="文件类型")
    file_path = db.Column(db.String(255), nullable=False, comment="文件路径")
    file_size = db.Column(db.BigInteger, nullable=False, comment="文件大小（字节）")
    is_deleted = db.Column(db.SmallInteger, default=0, comment="软删除：0-未删，1-已删")
    upload_at = db.Column(db.DateTime, default=datetime.now, comment="上传时间")

    def to_dict(self):
        """模型转字典（和你的假数据对齐）"""
        return {
            "name": self.file_name,
            "type": self.file_type.split("/")[-1] if "/" in self.file_type else self.file_type,
            "size": self.file_size,
            "path": self.file_path,
            "upload_at": self.upload_at.strftime("%Y-%m-%d %H:%M:%S")
        }