from flask import Flask, request, jsonify
import spacy
from docx import Document
import requests
import os
from volcenginesdkarkruntime import Ark

app = Flask(__name__)
# =====================
# 初始化 Ark Client
# =====================

os.environ["ARK_API_KEY"] = "YOUR_KEY"
api_key = os.getenv('ARK_API_KEY')

client = Ark(
    base_url='https://ark.cn-beijing.volces.com/api/v3',
    api_key=api_key,
)

# =====================
# 封装翻译函数
# =====================

def translate(text):
    try:
        response = client.responses.create(
            model="doubao-seed-1-6-251015",
            input=f"请把以下句子翻译成英文：{text}"
        )
        # 提取翻译内容
        translated = response.output[1].content[0].text
        return translated
    except Exception as e:
        return f"Error: {str(e)}"

# =========================
# 词汇提取（spaCy）
# =========================
nlp = spacy.load("en_core_web_sm")

def extract_vocabulary(text):
    doc = nlp(text)
    vocabulary = [token.text for token in doc 
                  if token.pos_ in ["NOUN", "PROPN", "ADJ"]]
    return vocabulary


# =========================
# 导出 Word 文档
# =========================
def export_to_word(text, vocabulary):
    doc = Document()
    doc.add_heading("Translation Result", 0)
    doc.add_paragraph(text)

    doc.add_heading("Extracted Vocabulary", 1)
    for word in vocabulary:
        doc.add_paragraph(word)

    doc.save("output.docx")
    return "Word document exported successfully."


# =========================
# API 路由
# =========================
@app.route("/translate", methods=["POST"])
def api_translate():
    data = request.get_json()
    text = data.get("text", "")

    if not text:
        return jsonify({"error": "text is required"}), 400

    translated = translate(text)
    return jsonify({"translated_text": translated})


@app.route("/extract_vocabulary", methods=["POST"])
def api_extract():
    text = request.json.get("text", "")
    vocabulary = extract_vocabulary(text)
    return jsonify({"vocabulary": vocabulary})


@app.route("/export_word", methods=["POST"])
def api_export():
    data = request.json
    text = data.get("text", "")
    vocabulary = data.get("vocabulary", [])
    msg = export_to_word(text, vocabulary)
    return jsonify({"message": msg})


if __name__ == "__main__":
    app.run(debug=True)
