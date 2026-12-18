from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>容器化 Web 应用</h1>
    <p>姓名：谭玮杰</p>
    <p>学号：202310010995</p>
    <p>一句话：把代码装进盒子，让它在哪都能跑。</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
