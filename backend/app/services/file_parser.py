import docx
import PyPDF2
from PIL import Image
import os


class FileParser:
    @staticmethod
    def parse_txt(file_path):
        """解析TXT文件"""
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def parse_docx(file_path):
        """解析Word文档"""
        doc = docx.Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text

    @staticmethod
    def parse_pdf(file_path):
        """解析PDF文档"""
        text = ""
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() or ""
        return text

    @staticmethod
    def parse_image(file_path):
        """解析图片（仅获取基本信息，OCR需额外对接API）"""
        try:
            with Image.open(file_path) as img:
                return f"图片信息：格式={img.format}，尺寸={img.size}，模式={img.mode}"
        except Exception as e:
            return f"图片解析失败：{str(e)}"

    @staticmethod
    def parse_file(file_path):
        """统一文件解析入口"""
        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".txt":
            return FileParser.parse_txt(file_path)
        elif ext == ".docx":
            return FileParser.parse_docx(file_path)
        elif ext == ".pdf":
            return FileParser.parse_pdf(file_path)
        elif ext in [".jpg", ".jpeg", ".png", ".gif"]:
            return FileParser.parse_image(file_path)
        else:
            return f"不支持的文件类型：{ext}"