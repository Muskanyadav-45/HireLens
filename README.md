# HireLens: AI Resume & Job Description Analyzer

HireLens is a Generative AI web app that compares a resume with a job description and shows skill matches, skill gaps and ways to improve. It is built with Python, Streamlit and Google Gemini.

## Problem Statement
Students and job seekers often cannot tell how well their resume fits a particular job, or which skills they should work on.

## Objective
To give clear, evidence-based feedback on resume fit, missing skills and interview preparation.

## Features
- Upload a resume in PDF format
- Paste any job description
- AI-estimated job match score (0–100)
- Matching skills, marked as explicit or inferred, with evidence
- Missing or underrepresented skills, with reasons
- Relevant projects, strengths and areas to improve
- Resume suggestions and interview preparation tips
- Friendly error messages for invalid input and API problems

> The match score is an AI-generated estimate, not an actual recruitment or ATS score.

## Tech Stack
| Part | Technology |
|---|---|
| Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini API (`google-genai`) |
| PDF processing | PyPDF2 |
| Validation | Pydantic |
| Configuration | python-dotenv |

## Architecture
```
Resume PDF → resume_parser.py ─┐
                               ├→ prompts.py → analyzer.py → Gemini → app.py
Job Description ───────────────┘
```

## Project Structure
```
├── app.py              # Streamlit UI and dashboard
├── analyzer.py         # Gemini API call and error handling
├── prompts.py          # Prompt instructions
├── resume_parser.py    # PDF text extraction
├── requirements.txt
├── .env.example
├── assets/style.css
├── .streamlit/config.toml
└── samples/test_data.txt
```

## Installation
```bash
git clone https://github.com/YOUR_USERNAME/HireLens.git
cd HireLens
python -m venv venv
venv\Scripts\activate        # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env       # Mac/Linux: cp .env.example .env
```

## API Key Configuration
Create a free key at [Google AI Studio](https://aistudio.google.com) and add it to `.env`:
```
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-3.8-flash
```

## Run
```bash
streamlit run app.py
```

## Privacy
The app does not save uploaded resumes. Resume text is sent to the Google Gemini API, and free-tier data may be used by Google to improve its products. Remove personal contact details before uploading.

## Limitations
- Works only with text-based PDFs
- Results can vary between runs
- AI output can contain mistakes

## Future Enhancements
- OCR for scanned resumes
- DOCX support
- Downloadable analysis report
