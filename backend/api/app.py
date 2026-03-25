from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/plugins', methods=['GET'])
def get_plugins():
    return jsonify({'plugins': []})

if __name__ == '__main__':
    app.run(debug=True)