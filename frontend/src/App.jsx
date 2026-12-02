


import { useState } from "react";
import { matchResumePDF } from "./services/api";
import "./App.css";

function App() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    setError("");
    setResult(null);

    if (!resume) {
      setError("Please upload your PDF resume.");
      return;
    }

    if (!jobDescription.trim()) {
      setError("Please enter a job description.");
      return;
    }

    try {
      setLoading(true);

      const data = await matchResumePDF(resume, jobDescription);
      setResult(data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Something went wrong. Please check your backend server."
      );
    } finally {
      setLoading(false);
    }
  };

  const matchingResult = result?.matching_result;
  const resumeInfo = result?.resume_information;
  const education = resumeInfo?.education;
  const experience = resumeInfo?.experience;
  const nlpInfo = result?.nlp_information;

  return (
    <div className="app">
      <header className="header">
        <h1>AI Resume Matcher</h1>
        <p>
          Match your resume with job requirements using AI and NLP
        </p>
      </header>

      <main className="container">
        <form onSubmit={handleSubmit}>
          {/* Resume Upload */}
          <section className="card">
            <h2>Upload Your Resume</h2>

            <div className="upload-box">
              <input
                type="file"
                accept=".pdf,application/pdf"
                onChange={(e) => {
                  setResume(e.target.files?.[0] || null);
                  setResult(null);
                  setError("");
                }}
              />

              {resume && (
                <p className="file-name">
                  Selected: {resume.name}
                </p>
              )}
            </div>
          </section>

          {/* Job Description */}
          <section className="card">
            <h2>Job Description</h2>

            <textarea
              placeholder="Paste the complete job description here..."
              value={jobDescription}
              onChange={(e) => {
                setJobDescription(e.target.value);
                setResult(null);
                setError("");
              }}
              rows="9"
            />
          </section>

          {/* Error */}
          {error && (
            <div className="error">
              {error}
            </div>
          )}

          {/* Submit */}
          <button type="submit" disabled={loading}>
            {loading ? "Analyzing Resume..." : "Analyze Resume"}
          </button>
        </form>

        {/* RESULTS */}
        {matchingResult && (
          <section className="result-card">
            <h2>Resume Analysis Result</h2>

            {result.filename && (
              <p className="file-name">
                Analyzed File: {result.filename}
              </p>
            )}

            {/* Keyword Matching Score */}
            <div className="score-box">
              <h3>Keyword Matching Score</h3>

              <div className="score">
                {matchingResult.matching_score ?? 0}%
              </div>

              <p className="score-label">
                Based on matched technical skills
              </p>

              <div className="progress">
                <div
                  className="progress-fill"
                  style={{
                    width: `${Math.min(
                      100,
                      Math.max(0, matchingResult.matching_score || 0)
                    )}%`
                  }}
                />
              </div>
            </div>

            {/* Semantic AI Score */}
            <div className="score-box">
              <h3>Semantic Similarity Score</h3>

              <div className="semantic-score">
                {result.semantic_similarity_score ?? 0}%
              </div>

              <p className="score-label">
                AI-based comparison of resume and job description meaning
              </p>

              <div className="progress">
                <div
                  className="semantic-progress-fill"
                  style={{
                    width: `${Math.min(
                      100,
                      Math.max(0, result.semantic_similarity_score || 0)
                    )}%`
                  }}
                />
              </div>
            </div>

            {/* Matching Skills */}
            <div className="skill-section">
              <div>
                <h3>Matched Skills</h3>

                {matchingResult.matched_skills?.length > 0 ? (
                  <ul>
                    {matchingResult.matched_skills.map((skill) => (
                      <li key={skill}>{skill}</li>
                    ))}
                  </ul>
                ) : (
                  <p>No matched skills found.</p>
                )}
              </div>

              <div>
                <h3>Missing Skills</h3>

                {matchingResult.missing_skills?.length > 0 ? (
                  <ul>
                    {matchingResult.missing_skills.map((skill) => (
                      <li key={skill}>{skill}</li>
                    ))}
                  </ul>
                ) : (
                  <p>No missing skills found.</p>
                )}
              </div>
            </div>

            {/* Additional Skills */}
            <div className="extra-skills">
              <h3>Additional Resume Skills</h3>

              <p>
                {matchingResult.extra_skills?.join(", ") || "None"}
              </p>
            </div>

            {/* Education Information */}
            <div className="card">
              <h2>Education Information</h2>

              <h3>Detected Degrees</h3>

              {education?.degrees?.length > 0 ? (
                <ul>
                  {education.degrees.map((degree) => (
                    <li key={degree}>{degree}</li>
                  ))}
                </ul>
              ) : (
                <p>No degree detected.</p>
              )}

              <h3>Fields of Study</h3>

              {education?.fields_of_study?.length > 0 ? (
                <ul>
                  {education.fields_of_study.map((field) => (
                    <li key={field}>{field}</li>
                  ))}
                </ul>
              ) : (
                <p>No field of study detected.</p>
              )}
            </div>

            {/* Experience Information */}
            <div className="card">
              <h2>Experience Information</h2>

              <h3>Years of Experience</h3>

              {experience?.years_of_experience != null ? (
                <p>
                  {experience.years_of_experience} years
                </p>
              ) : (
                <p>Experience could not be detected from the resume.</p>
              )}
            </div>

            {/* NLP Analysis */}
            <div className="card">
              <h2>NLP Analysis</h2>

              <p>
                Text processing and named entity extraction
                performed using spaCy.
              </p>

              <h3>Extracted Nouns</h3>

              {nlpInfo?.nouns?.length > 0 ? (
                <p>
                  {nlpInfo.nouns.slice(0, 20).join(", ")}
                </p>
              ) : (
                <p>No nouns detected.</p>
              )}

              <h3>Proper Nouns</h3>

              {nlpInfo?.proper_nouns?.length > 0 ? (
                <p>
                  {nlpInfo.proper_nouns.slice(0, 20).join(", ")}
                </p>
              ) : (
                <p>No proper nouns detected.</p>
              )}

              <h3>Named Entities</h3>

              {resumeInfo?.entities?.length > 0 ? (
                <ul>
                  {resumeInfo.entities.slice(0, 20).map((entity, index) => (
                    <li key={`${entity.text}-${index}`}>
                      <strong>{entity.text}</strong> — {entity.label}
                    </li>
                  ))}
                </ul>
              ) : (
                <p>No named entities detected.</p>
              )}

              <h3>Processed Tokens</h3>

              {nlpInfo?.tokens?.length > 0 ? (
                <p>
                  {nlpInfo.tokens.slice(0, 30).join(", ")}
                </p>
              ) : (
                <p>No tokens available.</p>
              )}
            </div>

            {/* Analysis Message */}
            <div className="extra-skills">
              <p>
                {result.message || "Resume analysis completed successfully."}
              </p>
            </div>
          </section>
        )}
      </main>

      <footer>
        AI Resume & Job Matching System
      </footer>
    </div>
  );
}

export default App;
