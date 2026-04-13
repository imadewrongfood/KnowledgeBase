import requests
from flask import current_app


class LLMService:
    @staticmethod
    def get_text_summary(text):
        """调用大模型获取文本摘要"""
        # 示例：通义千问轻量版API调用（可替换为讯飞星火）
        api_key = current_app.config["LLM_API_KEY"]
        api_url = current_app.config["LLM_API_URL"]

        if not api_key:
            return "未配置大模型API Key", False

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        # 通义千问请求体（按需调整prompt）
        data = {
            "model": "qwen-turbo",  # 轻量版模型
            "input": {
                "messages": [
                    {
                        "role": "user",
                        "content": f"请简要总结以下文本，控制在200字以内：\n{text}"
                    }
                ]
            },
            "parameters": {
                "temperature": 0.7,
                "max_tokens": 200
            }
        }

        try:
            response = requests.post(api_url, json=data, headers=headers, timeout=30)
            response.raise_for_status()  # 抛出HTTP错误
            result = response.json()
            # 解析返回结果（不同大模型返回格式不同，需适配）
            summary = result["output"]["choices"][0]["message"]["content"]
            return summary, True
        except Exception as e:
            return f"摘要生成失败：{str(e)}", False

    @staticmethod
    def semantic_understanding(text):
        """调用大模型进行语义理解（示例）"""
        # 可参考上面的摘要接口，调整prompt实现语义理解
        api_key = current_app.config["LLM_API_KEY"]
        if not api_key:
            return "未配置大模型API Key", False

        # 此处仅为示例，需根据实际大模型API调整
        return f"语义理解结果：文本核心主题为XXX（需对接真实API）", True