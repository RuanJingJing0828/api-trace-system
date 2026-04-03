"""
智能多轮对话演示 - 使用LLM模拟真实用户
"""
from dynamic_api_library import DynamicAPILibrary
from multi_turn_llm import MultiTurnLLM
from conversation_manager import ConversationManager
from user_agent import UserAgent


def demo_intelligent():
    library = DynamicAPILibrary("dynamic_api_library.json")
    assistant_llm = MultiTurnLLM(library)

    # 定义复杂任务
    tasks = [
        "我想订一张从北京到上海的机票，明天出发，2个人，经济舱",
        "帮我找一家深圳的湖南菜餐厅，人均100左右，要有包间",
        "我要租车，下周在杭州用3天，SUV类型"
    ]

    for task_idx, task in enumerate(tasks, 1):
        print(f"\n{'='*60}")
        print(f"任务 {task_idx}: {task}")
        print('='*60)

        # 创建用户Agent
        user = UserAgent(task)
        print(f"\n[用户画像] {user.user_info}\n")

        conversation = ConversationManager()
        conversation.add_message("user", task)

        turn = 1
        max_turns = 6

        while turn <= max_turns:
            print(f"\n--- 第 {turn} 轮 ---")

            result = assistant_llm.analyze_and_respond(conversation)

            if result["status"] == "ready":
                print(f"✓ 信息收集完成！")
                print(f"动作: {result.get('action', 'unknown')}")
                print(f"API: {result['api_name']}")
                print(f"参数: {result['params']}")
                break

            question = result["question"]
            print(f"助手: {question}")

            # 用户Agent生成回复
            user_answer = user.respond(question, conversation.get_history())
            print(f"用户: {user_answer}")

            conversation.add_message("assistant", question)
            conversation.add_message("user", user_answer)

            turn += 1

        if turn > max_turns:
            print(f"\n⚠ 达到最大轮次限制")

        print(f"\n总轮次: {turn}")


if __name__ == "__main__":
    demo_intelligent()
