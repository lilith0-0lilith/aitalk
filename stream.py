import os
from openai import OpenAI

with open(f'api.txt', 'r', encoding='utf-8') as f:
    api = f.read()
    f.close()
# 初始化客户端（请将 YOUR_API_KEY 替换为真实密钥，或通过环境变量设置）
client = OpenAI(
    api_key=api,
    base_url="https://api.deepseek.com")

# 发起流式请求
response = client.chat.completions.create(
    model="deepseek-v4-pro",          # 或其他支持流式的模型
    messages=[
        {"role": "system", "content": "你是一个乐于助人的助手。"},
        {"role": "user", "content": "用中文写一段关于人工智能的诗。"}
    ],
    stream=True,                  # 开启流式输出
)

print("开始接收流式响应：")
for chunk in response:
    # 每个 chunk 是一个 ChatCompletionChunk 对象
    delta = chunk.choices[0].delta if chunk.choices else None
    if delta and delta.content:
        print(delta.content, end="", flush=True)  # 逐字打印，不换行

# print("\n\n流式输出结束。")