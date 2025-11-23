import requests

# 测试翻译功能
print("=== Test /translate ===")
response = requests.post("http://127.0.0.1:5000/translate", json={"text": "This is a professional translation example."})
# print(response.text)
print(response.json())

# 测试提取专业词汇功能
print("\n=== Test /extract_vocabulary ===")
response = requests.post("http://127.0.0.1:5000/extract_vocabulary", json={"text": "This is a professional translation example."})
print(response.json())

# 测试导出Word文档功能
print("\n=== Test /export_word ===")
response = requests.post("http://127.0.0.1:5000/export_word", json={
    "text": "这是一个专业的翻译示例。",
    "vocabulary": ["专业", "翻译", "示例"]
})
print(response.json())