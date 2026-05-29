from openai import OpenAI, APIError
from config import Config
from typing import Generator


class ChatBot:
    """大模型对话机器人封装"""

    def __init__(self, system_prompt: str = "你是一个乐于助人的AI助手。"):
        self.client = OpenAI(api_key=Config.API_KEY, base_url=Config.BASE_URL)
        # 维护对话历史，实现多轮对话记忆
        self.history = [{"role": "system", "content": system_prompt}]

    def chat_stream(self, user_input: str) -> Generator[str, None, None]:
        """
        流式对话接口
        :param user_input: 用户输入
        :yield: 逐字返回的 AI 回复
        """
        self.history.append({"role": "user", "content": user_input})

        try:
            response = self.client.chat.completions.create(
                model=Config.MODEL_NAME,
                messages=self.history,
                stream=True,
                temperature=0.7
            )

            full_response = ""
            for chunk in response:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    full_response += content
                    yield content

            # 对话结束后，将 AI 的完整回复加入历史记录
            self.history.append({"role": "assistant", "content": full_response})

        except APIError as e:
            yield f"\n❌ API 请求失败: {e.message}"
        except Exception as e:
            yield f"\n❌ 发生未知错误: {str(e)}"

    def clear_history(self):
        """清空对话历史（保留 system prompt）"""
        self.history = [self.history[0]]
