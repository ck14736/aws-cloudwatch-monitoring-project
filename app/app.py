from flask import Flask, request
import logging

app = Flask(__name__)

logging.basicConfig(filename="app.log", level=logging.INFO)

@app.route("/")
def home():
    return "Welcome to CloudWatch Demo App!"

@app.route("/transaction", methods=["POST"])
def transaction():
    data = request.json
    if not data or "amount" not in data:
        logging.error("Transaction failed: Missing amount")
        return {"status": "failed"}, 400
    logging.info(f"Transaction success: {data['amount']}")
    return {"status": "success"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
