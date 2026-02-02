from flask import Blueprint, request, jsonify
from app.services.scoring_service import ScoringService
import logging

bp = Blueprint('resume', __name__, url_prefix='/api')
logger = logging.getLogger('resume_scorer')

@bp.route('/job-roles', methods=['GET'])
def get_job_roles():
    """Get list of available job roles"""
    try:
        roles = ScoringService.get_job_roles()
        logger.info(f"Retrieved {len(roles)} job roles")
        return jsonify({
            'success': True,
            'roles': roles
        }), 200
    except Exception as e:
        logger.error(f"Error fetching job roles: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/score-resume', methods=['POST'])
def score_resume():
    """Score a resume against a selected job role"""
    try:
        data = request.get_json()
        
        if not data:
            logger.warning("Empty request body received")
            return jsonify({
                'success': False,
                'error': 'Request body is required'
            }), 400
        
        resume_text = data.get('resume_text', '').strip()
        job_role = data.get('job_role', '').strip()
        
        # Validation
        if not resume_text:
            logger.warning("Resume text not provided")
            return jsonify({
                'success': False,
                'error': 'Resume text is required'
            }), 400
        
        if not job_role:
            logger.warning("Job role not provided")
            return jsonify({
                'success': False,
                'error': 'Job role is required'
            }), 400
        
        # Calculate score
        result = ScoringService.calculate_score(resume_text, job_role)
        
        if not result['success']:
            logger.warning(f"Scoring failed for role '{job_role}': {result.get('error')}")
            return jsonify(result), 400
        
        logger.info(f"Successfully scored resume for role '{job_role}' with score {result['score']}")
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error scoring resume: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': 'An error occurred while processing your request'
        }), 500

@bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200
