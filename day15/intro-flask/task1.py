
from flask import Flask

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return "Welcome to the homepage!"

# Contact Page
@app.route("/contact")
def contact():
    return "Contact us at support@example.com"

# Help Page
@app.route("/help")
def help():
    return "This is the help page. How can we support you?"

# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)
