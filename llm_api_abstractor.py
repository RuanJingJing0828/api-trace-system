"""
LLM驱动的API抽象器 - 从用户对话中动态发现和抽象API
"""
import os
from openai import OpenAI


class LLMAPIAbstractor:
    """使用LLM从对话中抽象API"""

    def __init__(self, api_library, api_key=None, base_url=None):
        self.library = api_library
        self.client = OpenAI(
            api_key=api_key or "sk-ptqHOAZWI7fCmKCR2152C6F8E55945C997E0B925248eC8Da",
            base_url=base_url or "https://api.ai-gaochao.cn/v1"
        )

    def analyze_query(self, user_query):
        """分析用户查询，判断需要什么API"""
        existing_apis = self.library.get_all()

        prompt = f"""分析用户查询，判断需要调用什么API。

已有API库：
{existing_apis}

用户查询：{user_query}

任务：
1. 判断是否可以复用已有API（如果功能相似）
2. 如果不能复用，设计新的API
3. 提取所需参数

输出JSON格式：
{{
  "action": "reuse" 或 "create",
  "api_name": "API名称",
  "description": "API功能描述",
  "params": {{"参数名": "参数值"}},
  "reasoning": "判断理由"
}}"""

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        import json
        result = json.loads(response.choices[0].message.content)

        # 更新API库
        if result['action'] == 'create':
            self.library.add_or_update(
                result['api_name'],
                result['description'],
                list(result['params'].keys()),
                user_query
            )

        return result
