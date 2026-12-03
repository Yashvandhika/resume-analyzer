# 📄 Resume Analyzer & Skill Gap Finder

Compares a resume with a job description, shows matching keywords, missing skills, and learning links.

- **Live demo (static, GitHub Pages):** serve the `docs/` folder
- **Full Python version:** Flask + scikit-learn + pypdf

## Run the Flask version
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py                 # open http://127.0.0.1:5000
```
## How it works
1. Extract text from PDF (pypdf / pdf.js)
2. Find known skills with whole-word NLP matching (`data/skills.json`)
3. Compare skills in resume vs job description
4. Score with TF-IDF cosine similarity and recommend learning resources

Add more skills by editing `make_skills.py` and running it.
