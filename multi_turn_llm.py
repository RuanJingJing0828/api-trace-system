"""
多轮对话LLM处理器 - 处理需要多轮交互的复杂查询
"""
import json
from openai import OpenAI
from conversation_manager import ConversationManager


class MultiTurnLLM:
    """处理多轮对话的LLM"""

    def __init__(self, api_library):
        self.library = api_library
        self.client = OpenAI(
            api_key="sk-ptqHOAZWI7fCmKCR2152C6F8E55945C997E0B925248eC8Da",
            base_url="https://api.ai-gaochao.cn/v1"
        )

    def analyze_and_respond(self, conversation):
        """分析对话并决定下一步"""
        prompt = f"""你是一个API调用助手。分析对话历史，判断是否需要更多信息。

对话历史：
{json.dumps(conversation.get_history(), ensure_ascii=False)}

已有API库：
{json.dumps(self.library.get_all(), ensure_ascii=False)}

任务：
1. 判断用户需求是否可以用已有API处理（复用）
2. 如果没有合适的API，设计新的API（创建）
3. 判断是否有足够信息构造API调用
4. 如果信息不够，生成问题询问用户

输出JSON：
{{
  "action": "reuse" 或 "create",
  "api_name": "API名称",
  "api_description": "API功能描述（如果是create）",
  "status": "need_more_info" 或 "ready",
  "question": "需要问用户的问题（如果need_more_info）",
  "params": {{"参数名": "参数值或null"}},
  "missing_params": ["缺少的参数列表"]
}}"""

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        result = json.loads(response.choices[0].message.content)
        conversation.missing_params = result.get("missing_params", [])

        # 如果是创建新API，添加到库中
        if result.get("action") == "create" and result.get("status") == "ready":
            self.library.add_or_update(
                result["api_name"],
                result.get("api_description", ""),
                list(result["params"].keys()),
                conversation.get_history()[0]["content"]  # 用户的初始需求
            )

        return result
