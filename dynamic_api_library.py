"""
动态API库 - 在交互过程中动态构建和维护API定义
"""
import json
from datetime import datetime


class DynamicAPILibrary:
    """动态维护API库"""

    def __init__(self, storage_path="api_library.json"):
        self.storage_path = storage_path
        self.apis = self._load()

    def _load(self):
        """加载已有API库"""
        try:
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def save(self):
        """保存API库"""
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(self.apis, f, ensure_ascii=False, indent=2)

    def find_similar(self, intent_description):
        """查找相似的API"""
        # 简化版：关键词匹配
        for api_name, api_spec in self.apis.items():
            if any(word in api_spec['description'] for word in intent_description.split()):
                return api_name, api_spec
        return None, None

    def add_or_update(self, api_name, description, params, example_query):
        """添加或更新API"""
        if api_name in self.apis:
            # 合并参数
            existing_params = set(self.apis[api_name]['params'])
            new_params = existing_params.union(set(params))
            self.apis[api_name]['params'] = list(new_params)
            self.apis[api_name]['examples'].append(example_query)
        else:
            # 新建API
            self.apis[api_name] = {
                "description": description,
                "params": params,
                "examples": [example_query],
                "created_at": datetime.now().isoformat()
            }
        self.save()

    def get_all(self):
        """获取所有API"""
        return self.apis
