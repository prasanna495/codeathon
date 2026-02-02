from flask import Flask, request, jsonify
from flask_cors import CORS
from scoring import calculate_score, get_job_roles
import logging

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/api/job-roles', methods=['GET'])
def get_roles():
    """Get list of available job roles"""
    try:
        roles = get_job_roles()
        return jsonify({'success': True, 'roles': roles})
    except Exception as e:
        logger.error(f"Error fetching job roles: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/score-resume', methods=['POST'])
def score_resume():
    """Score a resume against a selected job role"""
    try:
        data = request.json
        resume_text = data.get('resume_text', '').strip()
        job_role = data.get('job_role', '').strip()
        
        if not resume_text:
            return jsonify({'success': False, 'error': 'Resume text is required'}), 400
        
        if not job_role:
            return jsonify({'success': False, 'error': 'Job role is required'}), 400
        
        result = calculate_score(resume_text, job_role)
        
        if not result['success']:
            return jsonify(result), 400
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error scoring resume: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
