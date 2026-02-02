import re
from collections import defaultdict

class ScoringService:
    """Service for resume scoring and keyword matching"""
    
    # Job role keyword database
    JOB_KEYWORDS = {
        'Software Engineer': {
            'keywords': ['python', 'javascript', 'java', 'c++', 'react', 'node.js', 'git', 'sql', 'api', 'restful', 'microservices', 'docker', 'kubernetes', 'agile', 'scrum'],
            'weight': {
                'high': ['python', 'javascript', 'java', 'react', 'node.js'],
                'medium': ['sql', 'api', 'git', 'docker']
            }
        },
        'Data Scientist': {
            'keywords': ['python', 'r', 'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'pandas', 'numpy', 'sql', 'tableau', 'power bi', 'statistical analysis', 'data visualization', 'analytics', 'spark'],
            'weight': {
                'high': ['python', 'machine learning', 'tensorflow', 'pytorch', 'pandas'],
                'medium': ['sql', 'tableau', 'analytics', 'spark']
            }
        },
        'Product Manager': {
            'keywords': ['product strategy', 'roadmap', 'user research', 'metrics', 'analytics', 'wireframing', 'agile', 'stakeholder management', 'market analysis', 'feature prioritization', 'business', 'communication', 'leadership', 'cross-functional'],
            'weight': {
                'high': ['product strategy', 'roadmap', 'user research', 'metrics'],
                'medium': ['analytics', 'agile', 'communication', 'leadership']
            }
        },
        'UX Designer': {
            'keywords': ['figma', 'adobe xd', 'sketch', 'wireframing', 'prototyping', 'user research', 'usability testing', 'css', 'html', 'javascript', 'design thinking', 'information architecture', 'accessibility', 'ui design'],
            'weight': {
                'high': ['figma', 'wireframing', 'user research', 'prototyping'],
                'medium': ['css', 'html', 'usability testing', 'accessibility']
            }
        },
        'DevOps Engineer': {
            'keywords': ['docker', 'kubernetes', 'ci/cd', 'jenkins', 'git', 'linux', 'aws', 'azure', 'gcp', 'terraform', 'ansible', 'monitoring', 'logging', 'python', 'bash'],
            'weight': {
                'high': ['docker', 'kubernetes', 'ci/cd', 'jenkins'],
                'medium': ['aws', 'linux', 'terraform', 'monitoring']
            }
        },
        'Frontend Developer': {
            'keywords': ['react', 'vue', 'angular', 'javascript', 'typescript', 'html', 'css', 'responsive design', 'redux', 'webpack', 'git', 'api', 'accessibility', 'performance'],
            'weight': {
                'high': ['react', 'javascript', 'html', 'css'],
                'medium': ['typescript', 'redux', 'webpack', 'api']
            }
        },
        'Backend Developer': {
            'keywords': ['python', 'java', 'node.js', 'c#', 'golang', 'sql', 'nosql', 'microservices', 'api', 'rest', 'graphql', 'docker', 'git', 'testing'],
            'weight': {
                'high': ['python', 'java', 'node.js', 'sql'],
                'medium': ['microservices', 'api', 'docker', 'testing']
            }
        },
        'Business Analyst': {
            'keywords': ['requirements gathering', 'documentation', 'process improvement', 'business analysis', 'sql', 'excel', 'analytics', 'communication', 'stakeholder management', 'bpmn', 'uml', 'data modeling', 'testing'],
            'weight': {
                'high': ['requirements gathering', 'business analysis', 'documentation'],
                'medium': ['sql', 'analytics', 'communication', 'stakeholder management']
            }
        }
    }
    
    @staticmethod
    def normalize_text(text):
        """Convert text to lowercase and remove special characters"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    @classmethod
    def extract_keywords(cls, resume_text, keywords_list):
        """Extract matched keywords from resume text"""
        normalized_resume = cls.normalize_text(resume_text)
        resume_words = set(normalized_resume.split())
        
        matched_keywords = []
        for keyword in keywords_list:
            keyword_normalized = cls.normalize_text(keyword)
            keyword_words = set(keyword_normalized.split())
            
            # Check if all words in the keyword are present in the resume
            if keyword_words.issubset(resume_words):
                matched_keywords.append(keyword)
        
        return matched_keywords
    
    @classmethod
    def calculate_score(cls, resume_text, job_role):
        """Calculate resume score against a job role"""
        
        # Validate job role
        if job_role not in cls.JOB_KEYWORDS:
            available_roles = ', '.join(list(cls.JOB_KEYWORDS.keys()))
            return {
                'success': False,
                'error': f"Job role '{job_role}' not found. Available roles: {available_roles}"
            }
        
        # Get job data
        job_data = cls.JOB_KEYWORDS[job_role]
        all_keywords = job_data['keywords']
        weight_data = job_data.get('weight', {})
        
        # Extract matched keywords
        matched = cls.extract_keywords(resume_text, all_keywords)
        matched_set = set(matched)
        
        # Calculate base score
        total_score = (len(matched) / len(all_keywords)) * 100 if all_keywords else 0
        
        # Identify missing keywords
        missing = [kw for kw in all_keywords if kw not in matched_set]
        
        # Categorize missing keywords by importance
        high_priority_missing = [kw for kw in missing if kw in weight_data.get('high', [])]
        medium_priority_missing = [kw for kw in missing if kw in weight_data.get('medium', [])]
        
        # Calculate final score with weight adjustment
        high_count = len([kw for kw in matched if kw in weight_data.get('high', [])])
        high_total = len(weight_data.get('high', []))
        
        if high_total > 0:
            high_score_weight = (high_count / high_total) * 30
        else:
            high_score_weight = 0
        
        final_score = (total_score * 0.7) + high_score_weight
        final_score = min(100, max(0, final_score))
        
        return {
            'success': True,
            'score': round(final_score, 2),
            'matched_keywords': sorted(matched),
            'matched_count': len(matched),
            'total_keywords': len(all_keywords),
            'missing_keywords': sorted(missing),
            'missing_count': len(missing),
            'high_priority_missing': sorted(high_priority_missing),
            'medium_priority_missing': sorted(medium_priority_missing),
            'score_breakdown': {
                'base_score': round(total_score, 2),
                'high_priority_bonus': round(high_score_weight, 2),
                'final_score': round(final_score, 2)
            }
        }
    
    @classmethod
    def get_job_roles(cls):
        """Return list of available job roles"""
        return sorted(list(cls.JOB_KEYWORDS.keys()))
