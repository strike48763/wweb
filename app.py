from flask import Flask, render_template

# 建立 Flask App
app = Flask(__name__)


# 首頁：把 templates/index.html 送出去
@app.route("/")
def index():
    # 這裡會自動去 ./templates/index.html
    return render_template("index.html")


if __name__ == "__main__":
    # debug=True 方便開發，port=5000 跟前面 ngrok 教學對得上
    app.run(host="0.0.0.0", port=5000, debug=True)
