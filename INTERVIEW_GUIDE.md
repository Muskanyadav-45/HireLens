# Interview guide

**Introduction:** "I built a web app that compares a resume with a job description. It extracts text from the PDF, sends both to Google Gemini with strict rules, and shows the match, skill gaps and suggestions in Streamlit."

**Problem:** Manual comparison is slow and subjective.
**Why GenAI:** Keyword matching misses meaning; an LLM can connect a project to a skill.
**LLM:** A model trained on large amounts of text that predicts the next token, so it can read and write language.
**Prompt engineering:** Writing clear instructions, rules and output format to get reliable answers.
**Gemini API:** My code sends a request with a key, model name, instructions and input; Google runs the model and returns a response.
**PDF extraction:** PyPDF2 reads the text layer of each page. Scanned pages are images, so they have none.
**Workflow:** upload -> extract -> build prompt -> call Gemini -> validate JSON -> display.
**Challenges and solutions:** messy free-text output (JSON schema); invented skills (evidence rules); API failures (error handling).
**Limitations / future:** see README.

## Key functions
- `extract_text`: PDF to text, rejects unreadable files.
- `build_prompt`: wraps resume and JD in labelled tags.
- `analyze`: calls Gemini, validates the reply, turns errors into messages.
- `show_results`: draws the dashboard.

## 15 questions
1. **What is Generative AI?** AI that creates new content such as text or images.
2. **Why Gemini Flash?** It is fast and has a free tier.
3. **What is a token?** A small piece of text the model processes.
4. **What is hallucination?** A confident but false answer.
5. **How do you reduce it?** Ask for evidence, forbid invention, and let the user verify.
6. **What is a system instruction?** Rules that guide the model's behaviour, kept separate from user data.
7. **What is structured output?** Forcing the reply into a JSON schema.
8. **Why Pydantic?** It defines the schema and validates the reply.
9. **How is the score calculated?** The LLM estimates it; it is not a fixed formula.
10. **Did you train a model?** No, I used a pretrained model through an API.
11. **What is prompt injection?** Text in the input trying to override instructions. I tell the model to treat input as data; this lowers risk but does not remove it.
12. **How is the key protected?** It is in `.env`, which Git ignores.
13. **Do you store resumes?** The app does not save them, but the text goes to Google.
14. **Why Streamlit?** It builds web UIs using only Python.
15. **How would you improve accuracy?** Test on labelled resume-JD pairs and refine the prompt.
