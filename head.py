from openai import OpenAI
import requests
url = 'http://localhost:11434/api/generate'
def ai(ask, character_name):
    character_card = card(character_name)
    memory = memory_read(character_name)
    with open(f'api.txt', 'r', encoding='utf-8') as f:
        api = f.read()
        f.close()
    client = OpenAI(
        api_key=api,
        base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": f"你的设定是：{character_card},以下是之前的对话总结(不要完全相信)：{memory}"},
            {"role": "user", "content": f"{ask}"},
        ],
        max_tokens=1000,
        temperature=0.7,
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )
    answer = response.choices[0].message.content
    thinking = response.choices[0].message.reasoning_content
    print("\n********\n"+thinking+"\n********\n")
    memory_write(character_name, answer, ask)
    return answer
def card(character):
    with open(f'character_message/{character}/{character}.txt', 'r',encoding='utf-8') as f:
        return f.read()
def memory_write(character,memorys,ask):
    question = f'请将以下对话历史总结为关键信息（保留第一人称视角），保留重要事实、决策：{memorys}总结（尽可能简洁，保留关键信息，少用‘认为’等绝对性词语）：'
    data = {
        'model': 'qwen2.5:7b',
        'prompt': question,
        'stream': False
    }
    response = requests.post(url=url, json=data)
    answer = str(response.json().get('response'))
    with open(f'character_message/{character}/{character}_memory.txt', 'a',encoding='utf-8') as f:
        f.write('\n用户：\n')
        f.write(ask)
        f.write('\n你:\n')
        f.write(answer)
def memory_read(character):
    with open(f'character_message/{character}/{character}_memory.txt', 'r',encoding='utf-8') as f:
        return f.read()