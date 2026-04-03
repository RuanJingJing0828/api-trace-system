# 动态API发现系统

## 核心思想

通过用户与系统的交互，**动态发现、抽象和维护API库**，而不是预先定义API。

## 系统架构

```
用户查询 → LLM分析 → 判断(复用/创建) → 提取参数 → 更新API库
```

## 核心组件

### 1. DynamicAPILibrary (动态API库)
- 维护动态增长的API知识库
- 支持API的增加、更新、查询
- 持久化存储到JSON文件

### 2. LLMAPIAbstractor (LLM驱动的抽象器)
- 使用GPT-4分析用户查询
- 判断是否复用已有API或创建新API
- 自动提取参数
- 更新API库

### 3. APIValidator (验证器)
- 验证生成的API调用是否合法
- 检查参数完整性和类型

## 工作流程示例

**第1次交互：**
```
用户: "查北京天气"
→ API库为空
→ LLM创建新API: get_weather
→ 参数: {location: "北京"}
→ API库: [get_weather]
```

**第2次交互：**
```
用户: "上海明天会下雨吗"
→ LLM判断: 复用get_weather
→ 扩展参数: {location: "上海", time: "明天"}
→ API库: [get_weather(location, time)]
```

**第3次交互：**
```
用户: "翻译hello"
→ LLM判断: 需要新API
→ 创建: translate
→ API库: [get_weather, translate]
```

## 运行

```bash
# 设置OpenAI API Key
export OPENAI_API_KEY="your-key"

# 运行演示
python demo_dynamic.py
```

## 优势

- API从零开始，随交互增长
- 自动发现用户真实需求
- 参数动态扩展
- 积累可复用的API知识库
