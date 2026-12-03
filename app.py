from flask import Flask
 
app = Flask(__name__)
 
@app.route("/")
def index():
    return "Обновлённый текст. Hello, PaaS! Лабораторная работа №2. Студент: Красовский А.И."
 
if __name__ == "__main__":
    app.run()
