import sys
sys.stdout.reconfigure(encoding='utf-8')

import requests
from dotenv import load_dotenv
import os

# 2. 加载.env文件里的API密钥
load_dotenv("xiaoan.env")
API_KEY = os.getenv("DEEPSEEK_API_KEY")

# 检查 API Key 是否加载成功
if not API_KEY:
    raise ValueError("未找到 DEEPSEEK_API_KEY，请在 .env 文件中配置")

# 3. DeepSeek API 固定配置
API_URL = "https://api.deepseek.com/chat/completions"
REQUEST_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}

# 4. 对话请求参数
request_data = {
    "model": "deepseek-reasoner",  # deepseek-reasoner: 推理模型, deepseek-chat: 对话模型
    "messages": [
        {"role": "system", "content": "你是一个专业的AI助手，回答精准、简洁、易懂"},
        {"role": "user", "content": "给我的全新Python项目写一个hello world示例"}
    ],
    "temperature": 0.7,  # 0=最严谨固定，1=最发散创意，代码/问答建议0.3-0.7
    "max_tokens": 2048,  # 单次回答最大长度
    "stream": False  # 关闭流式输出，如需打字机效果设为True
}

# 5. 发起API请求+异常处理
if __name__ == "__main__":
    try:
        response = requests.post(url=API_URL, headers=REQUEST_HEADERS, json=request_data)
        # 处理返回结果
        if response.status_code == 200:
            result = response.json()
            print("===== AI回复内容 =====")
            print(result["choices"][0]["message"]["content"])
        else:
            print(f"调用失败，错误码：{response.status_code}")
            print(f"错误详情：{response.text}")
    except Exception as e:
        print(f"程序运行出错：{str(e)}")