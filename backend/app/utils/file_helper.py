import os
import uuid
from flask import current_app


def allowed_file(filename):
    """检查文件扩展名是否允许"""
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]


def generate_unique_filename(filename):
    """生成唯一文件名（避免重复）"""
    ext = filename.rsplit('.', 1)[1].lower()
    unique_name = str(uuid.uuid4()) + "." + ext
    return unique_name


def save_uploaded_file(file, file_type):
    """
    保存上传的文件
    :param file: Flask上传的文件对象
    :param file_type: 文件类型（images/documents）
    :return: 文件保存路径（相对路径）
    """
    if not allowed_file(file.filename):
        raise ValueError("不支持的文件类型")

    # 生成唯一文件名
    filename = generate_unique_filename(file.filename)
    # 拼接保存路径
    save_dir = os.path.join(current_app.config["UPLOAD_FOLDER"], file_type)
    file_path = os.path.join(save_dir, filename)
    # 保存文件
    file.save(file_path)

    # 返回相对路径（便于存储到数据库）
    return os.path.join("uploads", file_type, filename)