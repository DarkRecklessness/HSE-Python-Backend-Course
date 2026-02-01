from flask import Flask
from flask import jsonify
from flask import request
from controllers import operation
from dotenv import dotenv_values

app = Flask(__name__)


@app.route("/")
def server_info():
    return "My server"

@app.route("/author")
def author():
    author = {
        "name": "Denis",
        "course": 2,
        "age": 18,
    }
    return jsonify(author)

@app.route("/sum")
def runner():
    a = request.args.get('a', type=int)
    b = request.args.get('b', type=int)
    return jsonify({'sum': operation(a, b)})

def get_port() -> int:
    config = dotenv_values(".env")
    if "PORT" in config:
        return config["PORT"]
    return 5000


if __name__ == "__main__":
    app.run(debug=True, port=get_port())