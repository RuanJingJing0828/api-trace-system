"""
多轮对话演示 - 模拟复杂任务的多轮交互
"""
from dynamic_api_library import DynamicAPILibrary
from multi_turn_llm import MultiTurnLLM
from conversation_manager import ConversationManager


def simulate_user_response(question, turn):
    """模拟用户回答（实际场景中由真实用户输入）"""
    # 根据轮次逐步提供信息
    responses = [
        "我想从北京去上海",
        "明天出发",
        "2个人",
        "经济舱就行"
    ]

    if turn - 1 < len(responses):
        return responses[turn - 1]
    return "就这些了"


def demo():
    library = DynamicAPILibrary("dynamic_api_library.json")
    llm = MultiTurnLLM(library)

    # 复杂任务：订机票
    print("=== 多轮对话演示：订机票 ===\n")

    conversation = ConversationManager()
    conversation.add_message("user", "我想订机票")

    turn = 1
    max_turns = 5

    while turn <= max_turns:
        print(f"\n--- 第 {turn} 轮对话 ---")

        result = llm.analyze_and_respond(conversation)

        if result["status"] == "ready":
            print(f"✓ 信息收集完成！")
            print(f"API调用: {result['api_call']}")
            break

        question = result["question"]
        print(f"助手: {question}")

        user_answer = simulate_user_response(question, turn)
        print(f"用户: {user_answer}")

        conversation.add_message("assistant", question)
        conversation.add_message("user", user_answer)

        turn += 1

    print(f"\n总共进行了 {turn} 轮对话")


if __name__ == "__main__":
    demo()
