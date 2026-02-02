import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [resumeText, setResumeText] = useState('');
  const [jobRole, setJobRole] = useState('');
  const [jobRoles, setJobRoles] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [result, setResult] = useState(null);

  // Fetch available job roles on mount
  useEffect(() => {
    const fetchJobRoles = async () => {
      try {
        const response = await axios.get('/api/job-roles');
        if (response.data.success) {
          setJobRoles(response.data.roles);
          if (response.data.roles.length > 0) {
            setJobRole(response.data.roles[0]);
          }
        }
      } catch (err) {
        console.error('Error fetching job roles:', err);
        setError('Failed to load job roles');
      }
    };

    fetchJobRoles();
  }, []);

  const handleScoreResume = async () => {
    if (!resumeText.trim()) {
      setError('Please enter your resume text');
      return;
    }

    if (!jobRole.trim()) {
      setError('Please select a job role');
      return;
    }

    setLoading(true);
    setError('');
    setResult(null);

    try {
      const response = await axios.post('/api/score-resume', {
        resume_text: resumeText,
        job_role: jobRole,
      });

      if (response.data.success) {
        setResult(response.data);
      } else {
        setError(response.data.error || 'Failed to score resume');
      }
    } catch (err) {
      console.error('Error:', err);
      setError(err.response?.data?.error || 'An error occurred while scoring the resume');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <header className="header">
        <h1>Resume Screening & Scoring Tool</h1>
        <p>Evaluate your resume against job requirements</p>
      </header>

      <div className="main-content">
        <div className="input-section">
          <div className="form-group">
            <label htmlFor="resume">Resume Text *</label>
            <textarea
              id="resume"
              className="textarea"
              placeholder="Paste your resume text here..."
              value={resumeText}
              onChange={(e) => setResumeText(e.target.value)}
              rows="12"
            />
          </div>

          <div className="form-group">
            <label htmlFor="job-role">Job Role *</label>
            <select
              id="job-role"
              className="select"
              value={jobRole}
              onChange={(e) => setJobRole(e.target.value)}
            >
              <option value="">-- Select a job role --</option>
              {jobRoles.map((role) => (
                <option key={role} value={role}>
                  {role}
                </option>
              ))}
            </select>
          </div>

          <button
            className="btn-submit"
            onClick={handleScoreResume}
            disabled={loading}
          >
            {loading ? 'Scoring...' : 'Score Resume'}
          </button>

          {error && <div className="error-message">{error}</div>}
        </div>

        {result && (
          <div className="results-section">
            <div className="score-card">
              <div className="score-display">
                <div className="score-value">{result.score}</div>
                <div className="score-label">Relevance Score</div>
                <div className="score-bar">
                  <div
                    className="score-fill"
                    style={{ width: `${result.score}%` }}
                  ></div>
                </div>
                <div className="score-percentage">{result.score.toFixed(1)}% Match</div>
              </div>

              <div className="keyword-summary">
                <div className="summary-item">
                  <span className="label">Keywords Matched:</span>
                  <span className="value">{result.matched_count} / {result.total_keywords}</span>
                </div>
                <div className="summary-item">
                  <span className="label">Missing Keywords:</span>
                  <span className="value">{result.missing_count}</span>
                </div>
              </div>
            </div>

            <div className="keywords-section">
              <div className="keywords-subsection">
                <h3 className="section-title matched">✓ Matched Keywords</h3>
                <div className="keywords-list">
                  {result.matched_keywords.length > 0 ? (
                    result.matched_keywords.map((keyword) => (
                      <span key={keyword} className="keyword matched-keyword">
                        {keyword}
                      </span>
                    ))
                  ) : (
                    <p className="no-keywords">No keywords matched</p>
                  )}
                </div>
              </div>

              <div className="keywords-subsection">
                <h3 className="section-title missing">✗ Missing Keywords</h3>
                {result.high_priority_missing.length > 0 && (
                  <div className="priority-group">
                    <p className="priority-label">High Priority (Critical):</p>
                    <div className="keywords-list">
                      {result.high_priority_missing.map((keyword) => (
                        <span key={keyword} className="keyword high-priority">
                          {keyword}
                        </span>
                      ))}
                    </div>
                  </div>
                )}

                {result.medium_priority_missing.length > 0 && (
                  <div className="priority-group">
                    <p className="priority-label">Medium Priority:</p>
                    <div className="keywords-list">
                      {result.medium_priority_missing.map((keyword) => (
                        <span key={keyword} className="keyword medium-priority">
                          {keyword}
                        </span>
                      ))}
                    </div>
                  </div>
                )}

                {result.missing_keywords.length === 0 && (
                  <p className="no-keywords">No missing keywords! Excellent match.</p>
                )}
              </div>
            </div>

            <button
              className="btn-reset"
              onClick={() => {
                setResumeText('');
                setResult(null);
              }}
            >
              Score Another Resume
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
