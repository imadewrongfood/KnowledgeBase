from flask import request
from app.routes import category_bp
from app.models.category import Category
from app.services.auth_service import AuthService
from app import db
from app.utils.response import success, fail, unauthorized


# 路由守卫：验证Token
def check_token():
    token = request.headers.get("Authorization")
    if not token:
        return unauthorized()
    # 去掉Bearer前缀（如果有）
    if token.startswith("Bearer "):
        token = token[7:]
    user = AuthService.verify_token(token)
    if not user:
        return unauthorized()
    return user


@category_bp.route("/list", methods=["GET"])
def get_category_list():
    """获取分类列表（树形结构）"""
    # 验证Token
    user = check_token()
    if isinstance(user, tuple):  # 返回了响应对象
        return user

    # 查询当前用户的顶级分类（parent_id=None）
    categories = Category.query.filter_by(
        user_id=user.user_id,
        parent_id=None,
        is_deleted=0
    ).order_by(Category.sort_order).all()

    # 转树形结构
    data = [cat.to_dict() for cat in categories]
    return success(data=data, msg="获取分类列表成功")


@category_bp.route("/create", methods=["POST"])
def create_category():
    """创建分类"""
    user = check_token()
    if isinstance(user, tuple):
        return user

    data = request.get_json()
    category_name = data.get("category_name")
    parent_id = data.get("parent_id")  # 可选，顶级分类为None
    sort_order = data.get("sort_order", 0)

    if not category_name:
        return fail(msg="分类名称不能为空")

    # 检查父分类是否存在（如果有）
    if parent_id:
        parent_cat = Category.query.filter_by(
            category_id=parent_id,
            user_id=user.user_id,
            is_deleted=0
        ).first()
        if not parent_cat:
            return fail(msg="父分类不存在")

    # 创建分类
    category = Category(
        user_id=user.user_id,
        parent_id=parent_id,
        category_name=category_name,
        sort_order=sort_order
    )
    db.session.add(category)
    db.session.commit()

    return success(data=category.to_dict(), msg="分类创建成功")

# 可扩展：编辑、删除分类接口（类似上述逻辑）