from flask import Flask, render_template_string, request, redirect, url_for, jsonify
import qrcode
import io
import base64
import time
import os

app = Flask(__name__)

# دیتابیس ساده (در حافظه) برای ذخیره نشست‌ها
sessions = {}

# HTML صفحه‌ای که کاربر بعد از اسکن QR می‌بیند (Loading Page)
LOADING_PAGE = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WhatsApp Web</title>
    <style>
        body {
            background-color: #f0f2f5;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            font-family: Arial, sans-serif;
        }
        .container {
            text-align: center;
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
        h2 { color: #075e54; }
        p { color: #666; }
        .loader {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #075e54;
            border-radius: 50%;
            width: 30px;
            height: 30px;
            animation: spin 1s linear infinite;
            margin: 20px auto;
        }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    </style>
</head>
<body>
    <div class="container">
        <h2>WhatsApp Web</h2>
        <p>در حال اتصال...</p>
        <div class="loader"></div>
        <p>لطفاً صبر کنید.</p>
    </div>
    <script>
        // ارسال اطلاعات دستگاه به سرور پس از لود شدن صفحه
        fetch('/info', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                userAgent: navigator.userAgent,
                timestamp: new Date().toISOString()
            })
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(LOADING_PAGE)

@app.route('/info', methods=['POST'])
def get_info():
    data = request.json
    # اینجا می‌توانید اطلاعات را در فایل یا دیتابیس ذخیره کنید
    print(f"User Info: {data}")
    return "OK"

@app.route('/admin')
def admin_panel():
    # نمایش لیست نشست‌های فعال
    return f"""
    <h1>پنل ادمین</h1>
    <table border="1">
        <tr><th>ID</th><th>User Agent</th><th>Time</th><th>Action</th></tr>
        {% for sid, data in sessions.items() %}
        <tr>
            <td>{{ sid }}</td>
            <td>{{ data['userAgent'] }}</td>
            <td>{{ data['timestamp'] }}</td>
            <td><button onclick="killSession('{{ sid }}')">قطع دسترسی</button></td>
        </tr>
        {% endfor %}
    </table>
    <script>
        function killSession(sid) {
            fetch('/kill/' + sid, {method: 'POST'});
        }
    </script>
    """

@app.route('/kill/<sid>', methods=['POST'])
def kill_session(sid):
    if sid in sessions:
        del sessions[sid]
        return "Killed"
    return "Not Found"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)