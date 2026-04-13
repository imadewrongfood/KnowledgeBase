from flask import request
from app.routes import knowledge_bp
from app.models.knowledge import Knowledge, Tag, Attachment
from app.services.auth_service import AuthService
from app.services.llm_service import LLMService
from app import db
from app.utils.response import success, fail, unauthorized


# 复用路由守卫
def check_token():
    token = request.headers.get("Authorization")
    if not token:
        return unauthorized()
    if token.startswith("Bearer "):
        token = token[7:]
    user = AuthService.verify_token(token)
    if not user:
        return unauthorized()
    return user


@knowledge_bp.route("/list", methods=["GET"])
def get_knowledge_list():
    """获取知识列表（可按分类筛选）"""
    user = check_token()
    if isinstance(user, tuple):
        return user

    # 获取筛选参数
    category_id = request.args.get("category_id")
    # 构建查询条件
    query = Knowledge.query.filter_by(user_id=user.user_id, is_deleted=0)
    if category_id:
        query = query.filter_by(category_id=category_id)

    knowledges = query.order_by(Knowledge.created_at.desc()).all()
    data = [k.to_dict() for k in knowledges]
    return success(data=data, msg="获取知识列表成功")


@knowledge_bp.route("/detail/<int:knowledge_id>", methods=["GET"])
def get_knowledge_detail(knowledge_id):
    """获取知识详情"""
    user = check_token()
    if isinstance(user, tuple):
        return user

    knowledge = Knowledge.query.filter_by(
        knowledge_id=knowledge_id,
        user_id=user.user_id,
        is_deleted=0
    ).first()
    if not knowledge:
        return fail(msg="知识不存在或已删除")

    return success(data=knowledge.to_dict(), msg="获取知识详情成功")


@knowledge_bp.route("/create", methods=["POST"])
def create_knowledge():
    """创建知识（手动输入）"""
    user = check_token()
    if isinstance(user, tuple):
        return user

    data = request.get_json()
    title = data.get("title")
    category_id = data.get("category_id")
    content = data.get("content")
    tags = data.get("tags", [])  # 标签列表，如["Vue3", "前端"]

    if not title:
        return fail(msg="知识标题不能为空")

    # 创建知识
    knowledge = Knowledge(
        user_id=user.user_id,
        category_id=category_id,
        title=title,
        content=content
    )
    db.session.add(knowledge)
    db.session.flush()  # 先获取knowledge_id，用于关联标签

    # 处理标签
    for tag_name in tags:
        if not tag_name:
            continue
        # 查找/创建标签（同一用户标签名唯一）
        tag = Tag.query.filter_by(user_id=user.user_id, tag_name=tag_name, is_deleted=0).first()
        if not tag:
            tag = Tag(user_id=user.user_id, tag_name=tag_name)
            db.session.add(tag)
        # 关联标签
        knowledge.tags.append(tag)

    db.session.commit()

    return success(data=knowledge.to_dict(), msg="知识创建成功")


@knowledge_bp.route("/summary/<int:knowledge_id>", methods=["GET"])
def get_knowledge_summary(knowledge_id):
    """获取知识摘要（调用大模型）"""
    user = check_token()
    if isinstance(user, tuple):
        return user

    knowledge = Knowledge.query.filter_by(
        knowledge_id=knowledge_id,
        user_id=user.user_id,
        is_deleted=0
    ).first()
    if not knowledge or not knowledge.content:
        return fail(msg="知识内容为空，无法生成摘要")

    # 调用大模型生成摘要
    summary, success_flag = LLMService.get_text_summary(knowledge.content)
    if not success_flag:
        return fail(msg=summary)

    return success(data={"summary": summary}, msg="摘要生成成功")

# 可扩展：编辑、删除、搜索知识接口