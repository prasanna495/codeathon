from dataclasses import dataclass, asdict
from typing import List, Dict, Optional

@dataclass
class ScoringResult:
    """Data class for scoring results"""
    success: bool
    score: Optional[float] = None
    matched_keywords: Optional[List[str]] = None
    matched_count: Optional[int] = None
    total_keywords: Optional[int] = None
    missing_keywords: Optional[List[str]] = None
    missing_count: Optional[int] = None
    high_priority_missing: Optional[List[str]] = None
    medium_priority_missing: Optional[List[str]] = None
    score_breakdown: Optional[Dict] = None
    error: Optional[str] = None
    
    def to_dict(self):
        """Convert to dictionary"""
        return asdict(self)
