"""
多轮对话管理器 - 处理需要多轮交互才能完成的复杂任务
"""


class ConversationManager:
    """管理多轮对话状态"""

    def __init__(self):
        self.history = []
        self.context = {}
        self.missing_params = []

    def add_message(self, role, content):
        """添加对话消息"""
        self.history.append({"role": role, "content": content})

    def update_context(self, key, value):
        """更新对话上下文"""
        self.context[key] = value

    def get_history(self):
        """获取对话历史"""
        return self.history

    def is_complete(self):
        """判断是否收集到足够信息"""
        return len(self.missing_params) == 0
