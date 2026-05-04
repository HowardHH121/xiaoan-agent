# 小安健康助手 - 医药 AI Agent API
# 继续测试医药 Agent
import requests

# 测试
def test_medical_ai():
    print("=== 测试小安医药 Agent ===\n")
    
    # 测试基础对话
    print("[测试1] 简单问候")
    resp = requests.post("http://localhost:8000/api/ai/chat", json={
        "message": "你好"
    })
    print(f"回复: {resp.json()['response'][:80]}...\n")
    
    # 测试药品相关问题
    print("[测试2] 药品相关问题")
    resp = requests.post("http://localhost:8000/api/ai/chat", json={
        "message": "阿司匹林应该什么时候服用？"
    })
    print(f"回复: {resp.json()['response'][:100]}...\n")
    
    # 测试带上下文的对话
    print("[测试3] 带用户数据的对话")
    resp = requests.post("http://localhost:8000/api/ai/chat/context", json={
        "message": "我的服药情况怎么样？",
        "compliance_rate": 85,
        "medications": [{"name": "阿司匹林"}, {"name": "维生素D"}]
    })
    print(f"回复: {resp.json()['response'][:100]}...")

if __name__ == "__main__":
    test_medical_ai()