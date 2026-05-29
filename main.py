from chat_bot import ChatBot
import sys


def main():
    print("=" * 40)
    print("🤖 欢迎使用 LLM Starter Kit (输入 'exit' 退出, 'clear' 清空记忆)")
    print("=" * 40)

    bot = ChatBot(system_prompt="你是一个资深 Python 导师，回答请尽量简明扼要。")

    while True:
        try:
            user_input = input("\n🧑 你: ").strip()

            if not user_input:
                continue
            if user_input.lower() == 'exit':
                print("👋 再见！祝你 AI 开发之旅愉快！")
                sys.exit(0)
            if user_input.lower() == 'clear':
                bot.clear_history()
                print("🧹 对话记忆已清空。")
                continue

            print("🤖 AI: ", end="", flush=True)
            for chunk in bot.chat_stream(user_input):
                print(chunk, end="", flush=True)
            print()  # 换行

        except KeyboardInterrupt:
            print("\n👋 检测到强制退出，再见！")
            sys.exit(0)


if __name__ == "__main__":
    main()
