from flask import Flask, render_template, request, jsonify, redirect
import time

app = Flask(__name__)

# دیتابیس حافظه‌ای
users_data = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/collect', methods=['POST'])
def collect_info():
    data = request.json
    
    # دریافت آدرس IP واقعی کاربر
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    
    data['ip'] = ip
    data['time'] = time.strftime("%Y-%m-%d %H:%M:%S")
    users_data.append(data)
    
    print(f"New victim: {data}")
    return "OK", 200

@app.route('/admin')
def admin_panel():
    html = "<h1>پنل ادمین - WhatsApp Phish</h1>"
    html += '<table border="1" style="border-collapse: collapse; width: 100%; padding: 10px;">'
    html += '<tr><th>ID</th><th>IP Address</th><th>User Agent</th><th>Time</th></tr>'
    
    for i, user in enumerate(users_data):
        html += f"""
        <tr>
            <td>{i+1}</td>
            <td>{user.get('ip', 'N/A')}</td>
            <td>{user.get('userAgent', 'N/A')}</td>
            <td>{user.get('time', 'N/A')}</td>
        </tr>
        """
    
    html += "</table>"
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)