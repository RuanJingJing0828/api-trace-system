"""
动态API发现系统演示
"""
from dynamic_api_library import DynamicAPILibrary
from llm_api_abstractor import LLMAPIAbstractor


def demo():
    # 初始化空的API库
    library = DynamicAPILibrary("dynamic_api_library.json")
    abstractor = LLMAPIAbstractor(library)

    # 模拟用户交互场景
    queries = [
        "帮我查一下北京今天的天气",
        "上海明天会下雨吗？",
        "把'hello world'翻译成中文",
        "深圳这周末天气怎么样？",
        "推荐一下深圳好吃的湖南菜有哪些"
    ]

    print("=== 动态API发现演示 ===\n")

    for i, query in enumerate(queries, 1):
        print(f"[查询 {i}] {query}")

        result = abstractor.analyze_query(query)

        print(f"  动作: {result['action']}")
        print(f"  API: {result['api_name']}")
        print(f"  参数: {result['params']}")
        print(f"  理由: {result['reasoning']}\n")

    print("\n=== 最终API库 ===")
    for name, spec in library.get_all().items():
        print(f"\n{name}:")
        print(f"  描述: {spec['description']}")
        print(f"  参数: {spec['params']}")
        print(f"  示例: {spec['examples']}")


if __name__ == "__main__":
    demo()
