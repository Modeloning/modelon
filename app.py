from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Сайт успешно обновлён через Vercel. Студент: Чебан М.И."

if __name__ == "__main__":
    app.run()