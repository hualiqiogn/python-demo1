import os
from dotenv import load_dotenv

# 加载项目根目录下的 .env 文件
load_dotenv()

class Config:
    """项目配置类"""
    # 从环境变量读取，如果没找到则抛出明确错误
    API_KEY: str = os.getenv("LLM_API_KEY")
    BASE_URL: str = os.getenv("LLM_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1")
    MODEL_NAME: str = os.getenv("LLM_MODEL", "qwen-max")

    @classmethod
    def validate(cls):
        if not cls.API_KEY:
            raise ValueError("❌ 错误：未找到 LLM_API_KEY。请检查 .env 文件是否配置正确！")

# 初始化时自动校验
Config.validate()
