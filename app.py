from flask import Flask, request, jsonify
from flask_cors import CORS
from core_logic import generate_idea

app = Flask(__name__)
# Enable CORS for local development (Live Server suele usar 5500 o similar)
CORS(app)

@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    
    problem = data.get('problem', '')
    industry = data.get('industry', 'Tech')
    target = data.get('target', 'General Public')
    tech = data.get('tech', 'Artificial Intelligence')
    market = data.get('market', 'Global')
    
    try:
        idea = generate_idea(problem, industry, target, tech, market)
        return jsonify(idea)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
