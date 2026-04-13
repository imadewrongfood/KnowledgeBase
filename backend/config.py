import os
from datetime import timedelta
from dotenv import load_dotenv

# 加载.env环境变量（可选，敏感信息放.env，不上传代码库）
load_dotenv()


class Config:
    """基础配置类"""
    # Flask配置
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-123456")  # 替换为随机字符串
    DEBUG = os.getenv("DEBUG", "True") == "True"

    # SQLite配置 (本地文件数据库，无需额外服务)
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URI",
        "sqlite:///knowledgebase.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # 关闭不必要的警告

    # JWT配置
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret-key-654321")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)  # Token有效期7天

    # 大模型API配置（以通义千问为例，可替换为讯飞星火）
    LLM_API_KEY = os.getenv("LLM_API_KEY", "大模型API Key")
    LLM_API_URL = os.getenv("LLM_API_URL",
                            "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation")

    # 文件上传配置
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 最大上传50MB
    ALLOWED_EXTENSIONS = {
        "txt", "pdf", "docx", "jpg", "jpeg", "png", "gif"  # 允许的文件类型
    }


# 不同环境配置（开发/生产）
class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
    # 生产环境建议关闭DEBUG，配置更安全的SECRET_KEY


# 配置映射
config_map = {
    "dev": DevelopmentConfig,
    "prod": ProductionConfig
}