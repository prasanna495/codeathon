# Resume Screening Backend - Structured Version

Professional, scalable backend structure for the Resume Screening & Scoring Tool.

## Project Structure

```
backend-structured/
├── app/
│   ├── __init__.py              # Application factory
│   ├── models/                  # Data models
│   │   ├── __init__.py
│   │   └── scoring_model.py     # Scoring result dataclass
│   ├── routes/                  # API endpoints
│   │   ├── __init__.py
│   │   └── resume_routes.py     # Resume scoring routes
│   ├── services/                # Business logic
│   │   ├── __init__.py
│   │   └── scoring_service.py   # Scoring algorithm
│   └── utils/                   # Utilities
│       └── __init__.py
├── config/
│   ├── __init__.py
│   ├── config.py                # Configuration classes
│   └── logger.py                # Logging setup
├── tests/
│   └── test_routes.py           # Unit tests
├── logs/                        # Log files (auto-created)
├── run.py                       # Entry point
├── requirements.txt             # Dependencies
├── .env                         # Environment variables
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
Edit `.env` if needed (optional for development)

### 4. Run Application
```bash
python run.py
```

Server runs on `http://localhost:5000`

## API Endpoints

### GET /api/health
Health check endpoint
- **Response**: `{ "status": "healthy" }`

### GET /api/job-roles
Get available job roles
- **Response**:
```json
{
  "success": true,
  "roles": ["Software Engineer", "Data Scientist", ...]
}
```

### POST /api/score-resume
Score a resume against a job role
- **Request**:
```json
{
  "resume_text": "Your resume text here",
  "job_role": "Software Engineer"
}
```
- **Response**:
```json
{
  "success": true,
  "score": 75.5,
  "matched_keywords": ["python", "javascript", ...],
  "matched_count": 10,
  "total_keywords": 15,
  "missing_keywords": ["docker", ...],
  "high_priority_missing": ["docker"],
  "medium_priority_missing": []
}
```

## Running Tests

```bash
pip install pytest
pytest tests/
```

## Architecture

### Blueprints
- **resume**: Contains all resume scoring endpoints
- URL prefix: `/api`

### Services
- **ScoringService**: Core business logic for keyword matching and scoring

### Models
- **ScoringResult**: Data class for structured API responses

### Configuration
- **Development**: Debug enabled, detailed logging
- **Production**: Debug disabled, standard logging
- **Testing**: Test database, verbose output

## Logging

Logs are stored in `logs/` directory with rotation:
- File size limit: 10MB
- Backup count: 5 files
- Format: `YYYY-MM-DD HH:MM:SS - logger - LEVEL - message`

## Features

✅ Modular architecture with separation of concerns  
✅ Blueprint-based routing  
✅ Comprehensive logging with rotation  
✅ Configuration management (dev/prod/test)  
✅ Data validation and error handling  
✅ Unit tests included  
✅ CORS enabled  
✅ Environment variable support  

## Extending

### Add New Job Role
Edit `app/services/scoring_service.py` and add to `JOB_KEYWORDS`

### Add New Endpoint
Create route in `app/routes/resume_routes.py`

### Add New Service
Create service file in `app/services/` and import in routes

## Dependencies

- Flask 2.3.3
- Flask-CORS 4.0.0
- python-dotenv 1.0.0
- Werkzeug 2.3.7

## Environment Variables

- `FLASK_ENV`: Environment mode (development/production/testing)
- `FLASK_APP`: Flask application file
- `LOG_LEVEL`: Logging level (DEBUG/INFO/WARNING/ERROR)
- `SECRET_KEY`: Secret key for sessions/security
