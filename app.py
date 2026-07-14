from flask import Flask

app = Flask(__name__)

@app.route('/')
@app.route('/')
def home():

    return "Welcome to the Flask App!"

    return "Hello World!"
@app.route('/login')
def login():
    return "User Login Page"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)