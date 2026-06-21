import requests
url = 'http://localhost:11434/api/generate'
with open('test.txt','r',encoding='utf-8') as f:
    g = f.read()
    f.close()
data = {
    'model': 'qwen2.5:7b',
    'prompt': f'"请将以下对话历史总结为关键信息，保留重要事实、决策：{g}总结（尽可能简洁，保留关键信息）：',
    'stream': False
}
response = requests.post(url=url, json=data)
print(response.json().get('response'))