from flask import request
from app.routes import upload_bp
from app.services.auth_service import AuthService
from app.services.file_parser import FileParser
from app.models.knowledge import Knowledge, Attachment
from app.utils.file_helper import save_uploaded_file
from app.utils.response import success, fail, unauthorized
from app import db
import os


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


@upload_bp.route("/file", methods=["POST"])
def upload_file():
    """文件上传接口（关联到知识）"""
    user = check_token()
    if isinstance(user, tuple):
        return user

    # 检查是否有文件
    if "file" not in request.files:
        return fail(msg="未上传文件")
    file = request.files["file"]
    if file.filename == "":
        return fail(msg="文件名不能为空")

    # 获取关联的知识ID（可选，也可先上传再关联）
    knowledge_id = request.form.get("knowledge_id")
    if knowledge_id:
        knowledge = Knowledge.query.filter_by(
            knowledge_id=knowledge_id,
            user_id=user.user_id,
            is_deleted=0
        ).first()
        if not knowledge:
            return fail(msg="关联的知识不存在")
    else:
        knowledge = None

    try:
        # 判断文件类型，保存到对应目录
        ext = file.filename.rsplit('.', 1)[1].lower()
        if ext in ["jpg", "jpeg", "png", "gif"]:
            file_type = "images"
        else:
            file_type = "documents"

        # 保存文件
        file_path = save_uploaded_file(file, file_type)
        # 解析文件内容
        full_file_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), file_path)
        file_content = FileParser.parse_file(full_file_path)

        # 创建附件记录
        attachment = Attachment(
            knowledge_id=knowledge_id if knowledge else None,
            file_name=file.filename,
            file_type=ext,
            file_path=file_path,
            file_size=os.path.getsize(full_file_path)
        )
        db.session.add(attachment)
        db.session.commit()

        return success(data={
            "attachment": attachment.to_dict(),
            "file_content": file_content  # 返回解析后的文件内容
        }, msg="文件上传成功")
    except ValueError as e:
        return fail(msg=str(e))
    except Exception as e:
        return fail(msg=f"文件上传失败：{str(e)}")