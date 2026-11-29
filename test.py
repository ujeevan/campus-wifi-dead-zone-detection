
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Campus Wi-Fi Dead Zone Detection System!"

if __name__ == "__main__":
    app.run(debug=True)
