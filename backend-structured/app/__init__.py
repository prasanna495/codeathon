"""App factory and initialization"""
from flask import Flask
from flask_cors import CORS
import os

def create_app(config_name='development'):
    """Application factory"""
    
    # Create Flask app
    app = Flask(__name__)
    
    # Load configuration
    from config.config import config
    app.config.from_object(config[config_name])
    
    # Setup logging
    from config.logger import setup_logging
    logger = setup_logging(app.config['LOG_LEVEL'])
    
    # Enable CORS
    CORS(app)
    
    # Register blueprints
    from app.routes.resume_routes import bp as resume_bp
    app.register_blueprint(resume_bp)
    
    # Log startup
    logger.info(f"Application started in {config_name} mode")
    
    return app
