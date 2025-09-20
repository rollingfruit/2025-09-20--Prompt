from zai import ZhipuAiClient

client = ZhipuAiClient(api_key="e9758036617a410093a6b6cd580ad21f.22AK2HeTuB2Y6cgh")

# 基础 JSON 模式
response = client.chat.completions.create(
    model="glm-4.5",
    messages=[
        {
            "role": "user",
            "content": "请分析这句话的情感：'今天天气真好，心情很愉快！'"
        }
    ],
    response_format={
        "type": "json_object"
    }
)

import json
result = json.loads(response.choices[0].message.content)
print(result)