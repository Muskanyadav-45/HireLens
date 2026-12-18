# AI Resume & Job Description Analyzer

A Streamlit web app that compares a resume (PDF) with a job description using Google Gemini.

**Problem:** Candidates often cannot tell how well their resume fits a job.
**Objective:** Give evidence-based feedback on fit, skill gaps and preparation.

## Features
Match score estimate, matching and missing skills with reasons, project relevance, resume suggestions, interview tips, clear error messages.

## Tech stack
Python 3.10+, Streamlit, Google Gemini (`google-genai`), PyPDF2, python-dotenv

## Architecture
    PDF -> resume_parser.py -> text --+
                                      +-> prompts.py -> analyzer.py -> Gemini -> JSON -> app.py
    Job description ------------------+

## Setup
1. Get a free key: open https://aistudio.google.com, sign in, click **Get API key**, create one.
2. In the project folder:

        python -m venv venv
        venv\Scripts\activate          # Windows (Mac/Linux: source venv/bin/activate)
        pip install -r requirements.txt
        copy .env.example .env          # Mac/Linux: cp .env.example .env

3. Put your key in `.env`, then run `streamlit run app.py`.

## Testing checklist (use samples/test_data.txt)
| Test | Expected |
|---|---|
| Resume 1 + JD | Python, NLP, GenAI listed as missing |
| Resume 2 + JD | Python and NLP matched; lower gap list |
| No file / empty JD | Error message |
| Image-only PDF | "No readable text" |
| Wrong key | "Invalid API key" |
| Wi-Fi off | "Network error" |

## Upload to GitHub
Create an empty repo named `ai-resume-jd-analyzer`, then:

    git init
    git add .
    git status          # confirm .env is NOT listed
    git commit -m "Add AI resume and JD analyzer"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/ai-resume-jd-analyzer.git
    git push -u origin main

Repo description: *Streamlit + Gemini app that compares a resume with a job description.*

## Screenshots
Add yours here after running the app.

## Limitations and future work
Text PDFs only; scores can vary between runs; AI can make mistakes. Later: OCR, DOCX support, downloadable report.
