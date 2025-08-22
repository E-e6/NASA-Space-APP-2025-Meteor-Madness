from flask import Flask, jsonify, request
from orbit import get_asteroid_position

app = Flask(__name__)

@app.route('/')
def home():
    return "Impactor-2025 API Running"

@app.route('/api/impact_energy', methods=['POST'])
def impact_energy():
    data = request.get_json()
    mass = data.get('mass')
    velocity = data.get('velocity')
    if not mass or not velocity:
        return jsonify({'error': 'Mass and velocity required'}), 400
    energy = 0.5 * mass * velocity ** 2
    return jsonify({'energy_joules': energy})

@app.route('/api/asteroid_position', methods=['GET'])
def asteroid_position():
    pos = get_asteroid_position()
    return jsonify(pos)

if __name__ == '__main__':
    app.run(debug=True)
