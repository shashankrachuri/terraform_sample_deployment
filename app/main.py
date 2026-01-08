from flask import Flask
import os

app = Flask(__name__)

@app.get("/")
def home():
    return {"status": "ok", "message": "Hello from Azure App Service!"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
