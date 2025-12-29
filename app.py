import os
import google.generativeai as genai
from flask import Flask, render_template_string, request

app = Flask(__name__)

# --- 設定區 (修改版) ---
# 改成從環境變數讀取 Key，如果找不到(例如在本地跑)，就用後面那個字串(記得填入你剛才成功的Key)
API_KEY = os.environ.get("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)
# 使用目前最新的穩定版
model = genai.GenerativeModel('gemini-2.5-flash')

# --- 以下內容保持不變 ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI 旅遊助手</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; line-height: 1.6; }
        input { width: 80%; padding: 10px; }
        button { padding: 10px; background: #4285f4; color: white; border: none; cursor: pointer; }
        .result { background: #f4f4f4; padding: 15px; margin-top: 20px; border-radius: 8px; white-space: pre-wrap; }
    </style>
</head>
<body>
    <h2>🌍 我的 AI 旅遊助手</h2>
    <form method="POST">
        <input type="text" name="user_input" placeholder="例如：我想去京都，請推薦 3 個景點與交通方式" required>
        <button type="submit">詢問 AI</button>
    </form>

    {% if response %}
    <div class="result">
        <strong>AI 建議：</strong><br>{{ response }}
    </div>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    ai_response = ""
    if request.method == 'POST':
        user_query = request.form.get('user_input')
        try:
            response = model.generate_content(user_query)
            ai_response = response.text
        except Exception as e:
            ai_response = f"發生錯誤，請檢查 API Key 或網路連線。\n錯誤訊息: {e}"
    
    return render_template_string(HTML_TEMPLATE, response=ai_response)

if __name__ == '__main__':
    app.run(debug=True)