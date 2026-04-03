"""
用户Agent - 使用LLM模拟真实用户行为
"""
import json
from openai import OpenAI


class UserAgent:
    """模拟真实用户的LLM Agent"""

    def __init__(self, task_goal):
        self.task_goal = task_goal
        self.client = OpenAI(
            api_key="sk-ptqHOAZWI7fCmKCR2152C6F8E55945C997E0B925248eC8Da",
            base_url="https://api.ai-gaochao.cn/v1"
        )
        self.user_info = self._generate_user_profile()

    def _generate_user_profile(self):
        """根据任务生成用户画像和需求"""
        prompt = f"""你是一个真实用户，有以下需求：{self.task_goal}

请生成你的详细信息（JSON格式）：
{{
  "intent": "具体意图",
  "details": {{"关键信息": "值"}},
  "personality": "性格特点（如：健谈/简洁/犹豫不决等）"
}}"""

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        return json.loads(response.choices[0].message.content)

    def respond(self, assistant_question, conversation_history):
        """根据助手的问题生成用户回复"""
        prompt = f"""你是一个真实用户（不是助手！），性格：{self.user_info.get('personality', '正常')}

你的需求：{self.task_goal}
你的详细信息：{json.dumps(self.user_info['details'], ensure_ascii=False)}

对话历史：
{json.dumps(conversation_history, ensure_ascii=False)}

助手问题：{assistant_question}

重要：
1. 你是用户，不是助手，不要说"我无法帮您"这类话
2. 只回答助手的问题，提供你的需求信息
3. 像真人一样自然回答，不要一次性说完所有信息
4. 如果助手问的问题你已经说过了，可以简单重复或补充细节

请回答："""

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content
