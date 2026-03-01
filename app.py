from flask import Flask, jsonify, render_template
from log_engine import LogEngine

app = Flask(__name__)
engine = LogEngine()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/stats')
def stats():
    return jsonify(engine.get_stats())

if __name__ == '__main__':
    print("[*] Starting Log Sentinel Portfolio Demo...")
    engine.start()
    app.run(debug=False, port=5000, host="0.0.0.0")
