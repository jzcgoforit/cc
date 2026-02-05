from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string(open('templates/index.html', encoding='utf-8').read())

if __name__ == '__main__':
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    print("🌹 暧昧的浪漫服务器启动中...")
    print("💕 访问地址: http://localhost:8809")
    print("💖 享受这份浪漫吧...")
    app.run(host='0.0.0.0', port=8809, debug=False)