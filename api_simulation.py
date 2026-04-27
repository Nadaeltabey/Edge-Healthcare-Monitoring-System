from flask import Flask, jsonify
import random

app = Flask(__name__)

@app.route('/data')
def get_data():
    return jsonify({
        "heart_rate": random.randint(60, 120),
        "status": "OK"
    })

if __name__ == "__main__":
    app.run(debug=True)
