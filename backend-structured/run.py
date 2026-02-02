import os
from app import create_app
from config.logger import setup_logging

# Get environment (default to development)
env = os.getenv('FLASK_ENV', 'development')

# Create Flask app
app = create_app(env)
logger = setup_logging(app.config['LOG_LEVEL'])

@app.shell_context_processor
def make_shell_context():
    """Context for flask shell"""
    return {'app': app}

if __name__ == '__main__':
    logger.info(f"Starting Flask server in {env} mode on port 5000...")
    app.run(debug=app.config['DEBUG'], port=5000, host='0.0.0.0')
